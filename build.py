#!/usr/bin/env python3
"""Add the flags in flags/ to BabelStone Flags and write the result to dist/.

Each SVG is flattened to solid-colour layers (COLR/CPAL), gets a monochrome
fallback glyph assembled from the original font's own flag and letters, and is
reached through the same character sequences the original font uses.
"""
import argparse, copy, hashlib, inspect, json, multiprocessing, os, pickle, re
from pathlib import Path

import pathops
from fontTools.misc.transform import Transform
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables.C_O_L_R_ import LayerRecord
from fontTools.ttLib.tables.C_P_A_L_ import Color
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program
from lxml import etree
from picosvg.svg import SVG

ROOT = Path(__file__).resolve().parent
FAMILY = "Flags Revamp"
VERSION = "1.000"

# The original font's flag box: 1800 units high, 100 units of space each side.
BOTTOM, TOP, SIDE = -100, 1700, 100
HEIGHT = TOP - BOTTOM
MIN_AREA = 40     # square units; about 1/35 of a pixel at 48px
CURVE_ERROR = 1.0
COLOUR_MERGE = 5  # largest per-channel difference treated as the same colour


# ---------------------------------------------------------------- SVG -> layers

def inline_css(root):
    """Move simple stylesheet rules (.class, #id, tag) into style attributes."""
    rules = []
    for el in list(root.iter("{*}style")):
        css = re.sub(r"/\*.*?\*/", "", "".join(el.itertext()), flags=re.S)
        for selectors, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            for sel in selectors.split(","):
                sel = sel.strip()
                if not re.fullmatch(r"[.#]?[\w-]+", sel):
                    raise ValueError(f"unsupported selector {sel!r}")
                rules.append(({".": 1, "#": 2}.get(sel[0], 0), sel, body.strip().strip(";")))
        el.getparent().remove(el)
    rules.sort(key=lambda r: r[0])
    for el in root.iter("{*}*") if rules else ():
        names = {etree.QName(el).localname, "#" + el.get("id", "")} | {"." + c for c in el.get("class", "").split()}
        found = [body for _, sel, body in rules if sel in names]
        if found:
            el.set("style", ";".join(found + [el.get("style", "")]).strip(";"))


def normalised_svg(path):
    """Return the SVG rescaled so that the flag is 1800 units high."""
    text = path.read_bytes()
    # picosvg takes plain numbers only.
    text = re.sub(rb"""(?<=[:"'\s])(-?[\d.]+(?:e-?\d+)?)px(?=[;"'\s,])""", rb"\1", text)
    text = re.sub(rb"""(?<=[:"'\s])(-?[\d.]+)pt(?=[;"'\s,])""", lambda m: b"%g" % (float(m[1]) * 4 / 3), text)
    parser = etree.XMLParser(resolve_entities="internal", no_network=True, remove_comments=True, remove_pis=True)
    root = etree.fromstring(text, parser)
    inline_css(root)
    num = lambda s: float(re.match(r"\s*([\d.eE+-]+)", s).group(1))
    if root.get("viewBox"):
        x, y, w, h = map(float, re.split(r"[\s,]+", root.get("viewBox").strip()))
    else:
        x, y, w, h = 0, 0, num(root.get("width")), num(root.get("height"))
    # The declared size holds the flag's proportions.
    if root.get("width") and root.get("height") and "%" not in root.get("width"):
        ratio = num(root.get("width")) / num(root.get("height"))
    else:
        ratio = w / h
    if abs(ratio / (w / h) - 1) > .02 and root.get("preserveAspectRatio") != "none":
        ratio = w / h
    sy = HEIGHT / h
    sx = HEIGHT * ratio / w
    group = etree.Element("{http://www.w3.org/2000/svg}g")
    group.set("transform", f"matrix({sx} 0 0 {sy} {-x * sx} {-y * sy})")
    for key in list(root.attrib):  # presentation attributes set on the root
        if key in ("style", "opacity") or key.startswith(("fill", "stroke")):
            group.set(key, root.attrib.pop(key))
    for child in list(root):
        if child.tag == "{http://www.w3.org/2000/svg}defs" or etree.QName(child).localname == "style":
            continue
        group.append(child)
    root.append(group)
    for key in ("width", "height", "x", "y", "preserveAspectRatio"):
        root.attrib.pop(key, None)
    width = round(HEIGHT * ratio)
    root.set("viewBox", f"0 0 {width} {HEIGHT}")
    return etree.tostring(root).decode(), width


def rgba(value, opacity):
    value = value.strip().lower()
    named = {"black": "#000", "white": "#fff", "red": "#f00", "blue": "#00f", "green": "#008000",
             "yellow": "#ff0", "gold": "#ffd700", "gray": "#808080", "grey": "#808080", "navy": "#000080",
             "none": None, "maroon": "#800000", "silver": "#c0c0c0", "orange": "#ffa500", "lime": "#0f0",
             "brown": "#a52a2a", "purple": "#800080", "olive": "#808000", "currentcolor": "#000"}
    value = named.get(value, value)
    if value is None:
        return None
    if value.startswith("rgb"):
        parts = re.findall(r"[\d.]+%?", value)[:3]
        c = [round(float(p[:-1]) * 2.55) if p.endswith("%") else int(float(p)) for p in parts]
    elif re.fullmatch(r"#[0-9a-f]{3}", value):
        c = [int(ch * 2, 16) for ch in value[1:]]
    elif re.fullmatch(r"#[0-9a-f]{6}", value):
        c = [int(value[i:i + 2], 16) for i in (1, 3, 5)]
    else:
        raise ValueError(f"unknown colour {value!r}")
    return (*c, round(255 * opacity))


def gradient_colours(root):
    """Average each gradient to one colour: COLR version 0 has only solid fills."""
    ns = "{http://www.w3.org/2000/svg}"
    result = {}
    for el in root.iter(ns + "linearGradient", ns + "radialGradient"):
        stops = []
        for stop in el.iter(ns + "stop"):
            style = dict(p.split(":", 1) for p in stop.get("style", "").replace(" ", "").split(";") if ":" in p)
            get = lambda k, d: style.get(k, stop.get(k, d))
            c = rgba(get("stop-color", "#000"), float(get("stop-opacity", 1)))
            stops.append(c)
        if stops:
            result[el.get("id")] = tuple(round(sum(c[i] for c in stops) / len(stops)) for i in range(4))
    return result


def close(a, b):
    return a[3] == b[3] and max(abs(x - y) for x, y in zip(a, b)) <= COLOUR_MERGE


def convert(path):
    """Return (flag width, [(rgba, glyph, svg path)])."""
    text, width = normalised_svg(path)
    pico = SVG.fromstring(text).topicosvg(ndigits=2, allow_text=True)
    root = pico.toetree()
    gradients = gradient_colours(root)
    box = pathops.Path()
    pen = box.getPen()
    pen.moveTo((0, 0)); pen.lineTo((width, 0)); pen.lineTo((width, HEIGHT)); pen.lineTo((0, HEIGHT)); pen.closePath()

    layers = []  # [colour, [paths], [bounds]]
    for shape in pico.shapes():
        ref = re.match(r"url\(#(.+?)\)", shape.fill)
        opacity = shape.opacity * shape.fill_opacity
        if ref:
            c = gradients.get(ref.group(1))
            colour = c and (*c[:3], round(c[3] * opacity))
        else:
            colour = rgba(shape.fill, opacity)
        if not colour or colour[3] < 6:
            continue
        p = pathops.Path()
        parse_path(shape.as_path().d, p.getPen())
        p = pathops.op(p, box, pathops.PathOp.INTERSECTION, fix_winding=True)
        if abs(p.area) < MIN_AREA:
            continue
        b = p.bounds
        # Join the lowest reachable layer of this colour: a path may move down
        # past layers that it does not touch.
        target = None
        for layer in reversed(layers):
            if close(layer[0], colour) and colour[3] == 255:
                target = layer
                break
            if any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for o in layer[2]):
                break
        if target:
            target[1].append(p); target[2].append(b)
        else:
            layers.append([colour, [p], [b]])

    out = []
    place = Transform(1, 0, 0, -1, SIDE, TOP)
    for colour, paths, _ in layers:
        merged = paths[0]
        if len(paths) > 1:
            merged = pathops.Path()
            try:
                pathops.union([c for p in paths for c in p.contours], merged.getPen())
            except pathops.PathOpsError:
                # Every path has the same winding by now, so together they fill the same area.
                merged = pathops.Path()
                for p in paths:
                    p.draw(merged.getPen())
        kept = pathops.Path()
        for contour in merged.contours:
            if abs(contour.area) >= MIN_AREA / 2:
                contour.draw(kept.getPen())
        ttpen = TTGlyphPen(None)
        kept.draw(TransformPen(Cu2QuPen(ttpen, CURVE_ERROR, all_quadratic=True), place))
        glyph = ttpen.glyph()
        if not glyph.numberOfContours:
            continue
        glyph.coordinates.toInt()
        glyph.program = Program(); glyph.program.fromBytecode(b"")
        svgpen = SVGPathPen(None)
        glyph.draw(svgpen, None)
        out.append((colour, glyph, svgpen.getCommands()))
    return width, out


CONVERSION = "".join(
    [inspect.getsource(f) for f in (inline_css, normalised_svg, rgba, gradient_colours, close, convert)]
    + [repr((BOTTOM, TOP, SIDE, MIN_AREA, CURVE_ERROR, COLOUR_MERGE))]).encode()


def cached(job):
    path, cache = job
    key = hashlib.sha256(path.read_bytes() + CONVERSION).hexdigest()
    hit = cache / key
    if hit.exists():
        return pickle.loads(hit.read_bytes())
    try:
        result = convert(path)
    except Exception as error:
        return f"{path.name}: {error!r}"
    hit.write_bytes(pickle.dumps(result))
    return result


# ------------------------------------------------------- monochrome fallbacks

class Fallback:
    """Builds waving-flag glyphs from the parts of the original ones."""

    def __init__(self, font, countries):
        self.glyf, self.hmtx = font["glyf"], font["hmtx"]
        self.letters = {}
        for code, name in countries.items():
            frame, letters = self.split(name)
            if code == "ES":
                self.frame = frame
            for char, contours in zip(code, letters):
                if char in self.letters or not contours:
                    continue
                xs = [x for pts, _ in contours for x, _ in pts]
                base = 852 if contours is letters[0] else 362
                mid = (min(xs) + max(xs)) / 2
                self.letters[char] = [([(x - mid, y - base) for x, y in pts], fl) for pts, fl in contours]

    def split(self, name):
        coords, ends, flags = self.glyf[name].getCoordinates(self.glyf)
        contours, start = [], 0
        for end in ends:
            contours.append((list(coords[start:end + 1]), list(flags[start:end + 1])))
            start = end + 1
        left = min((c for c in contours if len(c[0]) == 33 and min(y for _, y in c[0]) == -282), default=None,
                   key=lambda c: 0)
        if not left:
            return None, ([], [])
        xs = [x for x, _ in left[0]]
        mid = (min(xs) + max(xs)) / 2
        frame, first, second = [], [], []
        for pts, fl in contours:
            x0, x1 = min(x for x, _ in pts), max(x for x, _ in pts)
            y0, y1 = min(y for _, y in pts), max(y for _, y in pts)
            if y1 - y0 > 900 or (len(pts) == 7 and y0 in (456, 457)):
                frame.append(([(x - mid, y) for x, y in pts], fl))
            elif len(pts) == 4 and y1 - y0 == 100 and x1 - x0 in (100, 101):
                pass  # the two dots that carry the width
            else:
                (first if (x0 + x1) / 2 < mid + 80 else second).append((pts, fl))
        return frame, (first, second)

    def make(self, country, sub, advance):
        mid = advance / 2
        contours = [([(x + mid, y) for x, y in p], f) for p, f in self.frame]
        for x in (SIDE, advance - SIDE - 100):
            contours.append(([(x, 750), (x, 850), (x + 100, 850), (x + 100, 750)], [1] * 4))

        def put(char, centre, base, height=1):
            for p, f in self.letters[char]:
                contours.append(([(x + centre, y * height + base) for x, y in p], f))
        put(country[0], mid - 315, 852)
        put(country[1], mid + 481, 362)
        if sub:
            widths = [max(x for p, _ in self.letters[c] for x, _ in p) * 2 for c in sub]
            x = mid + 80 - (sum(widths) + 90 * (len(sub) - 1)) / 2
            for char, w in zip(sub, widths):
                put(char, x + w / 2, -272, .6)
                x += w + 90
        glyph = Glyph()
        glyph.numberOfContours = len(contours)
        glyph.coordinates = GlyphCoordinates([(round(x), round(y)) for p, _ in contours for x, y in p])
        glyph.flags = bytearray(f & 1 for _, fl in contours for f in fl)
        ends, n = [], -1
        for p, _ in contours:
            n += len(p); ends.append(n)
        glyph.endPtsOfContours = ends
        glyph.program = Program(); glyph.program.fromBytecode(b"")
        return glyph


# ---------------------------------------------------------------- font assembly

RI = lambda c: f"u{0x1F1E6 + ord(c) - 65:X}"
TAG = lambda c: f"uE{ord(c):04X}"


def sequence(code):
    """Code points for 'KE' (regional indicators) or 'US-OH' (tag sequence)."""
    if "-" not in code:
        return [0x1F1E6 + ord(c) - 65 for c in code]
    return [0x1F3F4] + [0xE0000 + ord(c) for c in code.replace("-", "").lower()] + [0xE007F]


def pua(code, extra):
    if "-" in code:
        return extra[code]
    return 0xE000 + 26 * (ord(code[0]) - 65) + ord(code[1]) - 65


def lookup_glyphs(font):
    cmap, table = font.getBestCmap(), {}
    for lookup in font["GSUB"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            for first, ligs in st.ligatures.items():
                for lig in ligs:
                    table[(first, *lig.Component)] = lig.LigGlyph
    return cmap, table


class Builder:
    def __init__(self, source):
        self.font = TTFont(source)
        self.order = self.font.getGlyphOrder()
        self.colr, self.palettes = self.font["COLR"].ColorLayers, self.font["CPAL"].palettes
        self.colours = {}
        for i, c in enumerate(self.palettes[0]):
            self.colours.setdefault((c.red, c.green, c.blue, c.alpha), i)
        self.docs = {}
        self.has_svg = "SVG " in self.font

    def colour(self, c):
        if c not in self.colours:
            self.colours[c] = len(self.palettes[0])
            for p in self.palettes:
                p.append(Color(red=c[0], green=c[1], blue=c[2], alpha=c[3]))
        return self.colours[c]

    def add_glyph(self, name, glyph, advance):
        glyf = self.font["glyf"]
        glyph.recalcBounds(glyf)
        glyf.glyphs[name] = glyph
        self.order.append(name)
        self.font["hmtx"][name] = (advance, glyph.xMin)

    def finish(self, family, out):
        font, order = self.font, self.order
        font.setGlyphOrder(order)
        font["glyf"].glyphOrder = order
        font["glyf"]._reverseGlyphOrder = {}
        font["CPAL"].numPaletteEntries = len(self.palettes[0])
        if self.has_svg:
            for name, layers in self.docs.items():
                gid = font.getGlyphID(name)
                paths = "".join(
                    f'<path d="{d}" fill="#{c[0]:02X}{c[1]:02X}{c[2]:02X}"'
                    + (f' fill-opacity="{c[3] / 255:.3f}"' if c[3] < 255 else "") + "/>" for c, d in layers)
                font["SVG "].docList.append(type(font["SVG "].docList[0])(
                    f'<svg version="1.1" xmlns="http://www.w3.org/2000/svg" id="glyph{gid}">'
                    f'<g transform="scale(1,-1)">{paths}</g></svg>', gid, gid, True))
        name = font["name"]
        ps = family.replace(" ", "")
        original = name.getDebugName(5)
        for rec in list(name.names):
            new = {1: family, 3: f"{family}:{VERSION}", 4: family, 6: ps, 16: family,
                   5: f"Version {VERSION}; based on BabelStone Flags {original.replace('Version ', '')}",
                   7: "", 8: "", 11: "", 12: ""}.get(rec.nameID)
            if new == "":
                name.names.remove(rec)
            elif new:
                rec.string = new
            elif rec.nameID == 10:
                rec.string = str(rec).replace("BabelStone Flags", family)
        font["head"].fontRevision = float(VERSION)
        out.parent.mkdir(exist_ok=True)
        font.save(out)
        font.close()
        for flavor in ("woff2", "woff"):
            web = TTFont(out)
            web.flavor = flavor
            if "SVG " in web:  # browsers use COLR; the SVG copy would triple the download
                del web["SVG "]
            web.save(out.with_suffix("." + flavor))


def build(source, family, out, flags, art, extra, mapped):
    b = Builder(source)
    font = b.font
    cmap = font.getBestCmap()
    ligs = None
    if mapped:
        existing = lambda code: cmap[pua(code, extra)]
        two = {}
        for i in range(676):
            code = chr(65 + i // 26) + chr(65 + i % 26)
            if 0xE000 + i in cmap:
                two[code] = cmap[0xE000 + i]
    else:
        ligs = lookup_glyphs(font)[1]
        existing = lambda code: ligs[tuple(cmap[c] for c in sequence(code))]
        two = {}
        rev = {cmap[0x1F1E6 + i]: chr(65 + i) for i in range(26)}
        for seq, g in ligs.items():
            if len(seq) == 2 and seq[0] in rev:
                two[rev[seq[0]] + rev[seq[1]]] = g
    fallback = Fallback(font, two)
    have = set() if mapped else {seq for seq in ligs}
    made = {}
    for code, flag in flags.items():
        if mapped:
            if pua(code, extra) in cmap:
                raise SystemExit(f"{code} is already in {source.name}")
        elif tuple(cmap[c] for c in sequence(code)) in have:
            raise SystemExit(f"{code} is already in {source.name}")
        base = "flag_" + code.replace("-", "_")
        same = flag.get("same_as")
        if same and flag.get("same_glyph"):
            made[code] = made.get(same) or existing(same)
            continue
        if same:
            origin = made.get(same) or existing(same)
            advance = font["hmtx"][origin][0]
            layers, docs = b.colr[origin], b.docs.get(origin)
            if docs is None and b.has_svg:
                gid = font.getGlyphID(origin)
                old = next(d for d in font["SVG "].docList if d.startGlyphID == gid)
                docs = [((*[int(h[i:i + 2], 16) for i in (0, 2, 4)], 255), d)
                        for d, h in re.findall(r'<path d="([^"]*)" fill="#(\w{6})"/>', old.data)]
                assert len(docs) == old.data.count("<path")
        else:
            width, shapes = art[code]
            advance = width + 2 * SIDE
            layers = []
            docs = [(c, d) for c, _, d in shapes]
            for i, (c, glyph, _) in enumerate(shapes):
                name = f"{base}.{i}"
                b.add_glyph(name, copy.deepcopy(glyph), advance)
                rec = LayerRecord(name, b.colour(c))
                layers.append(rec)
        country, _, sub = code.partition("-")
        b.add_glyph(base, fallback.make(country, sub, advance), advance)
        b.colr[base] = layers
        b.docs[base] = docs
        made[code] = base

    if mapped:
        for table in font["cmap"].tables:
            if table.isUnicode():
                for code, name in made.items():
                    table.cmap[pua(code, extra)] = name
    else:
        for code, name in made.items():
            first, *rest = [cmap[c] for c in sequence(code)]
            st = next(s for lk in font["GSUB"].table.LookupList.Lookup for s in lk.SubTable
                      if any(l.Component[0].startswith("uE00") for l in s.ligatures.get(first, []))
                      or ("-" not in code and any(k.startswith("u1F1") for k in s.ligatures)))
            lig = otTables.Ligature()
            lig.Component, lig.CompCount, lig.LigGlyph = rest, len(rest) + 1, name
            st.ligatures.setdefault(first, []).append(lig)
        for lk in font["GSUB"].table.LookupList.Lookup:
            for s in lk.SubTable:
                for v in s.ligatures.values():
                    v.sort(key=lambda l: -len(l.Component))
    b.finish(family, out)
    return made


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="convert the artwork and report, without writing fonts")
    args = ap.parse_args()
    flags = json.loads((ROOT / "flags.json").read_text())
    cache = ROOT / ".cache"
    cache.mkdir(exist_ok=True)
    drawn = [c for c, f in flags.items() if "same_as" not in f]
    # Most expensive first, so that the workers finish together.
    drawn.sort(key=lambda c: -(ROOT / "flags" / f"{c}.svg").stat().st_size)
    with multiprocessing.Pool() as pool:
        art = dict(zip(drawn, pool.map(cached, [(ROOT / "flags" / f"{c}.svg", cache) for c in drawn], chunksize=1)))
    failed = [a for a in art.values() if isinstance(a, str)]
    if failed:
        raise SystemExit("\n".join(failed))
    if args.check:
        for c in sorted(art, key=lambda c: -len(art[c][1])):
            w, l = art[c]
            print(c, f"width {w}", f"{len(l)} layers", f"{sum(len(g.coordinates) for _, g, _ in l)} points")
        return
    # First free code point after each country's block; Germany's has no room, so it continues at E440.
    extra, nxt = {}, {"US": 0xE40D, "CA": 0xE333, "CH": 0xE349, "DE": 0xE440}
    for code, f in flags.items():
        if "-" in code and not f.get("same_glyph"):
            extra[code] = nxt[code[:2]]
            nxt[code[:2]] += 1
    build(ROOT / "source/BabelStoneFlags.ttf", FAMILY, ROOT / "dist/FlagsRevamp.ttf", flags, art, extra, False)
    solo = {c: f for c, f in flags.items() if not f.get("same_glyph")}
    build(ROOT / "source/BabelStoneFlagsPUA.ttf", FAMILY + " PUA", ROOT / "dist/FlagsRevampPUA.ttf", solo, art, extra, True)
    (ROOT / "dist/PUA_Mappings.txt").write_text(
        (ROOT / "source/Flag_PUA_Mappings.txt").read_text("utf-8-sig").rstrip("\n") + "\n\n# Added by Flags Revamp\n"
        + "".join(f"U+{pua(c, extra):04X}\t\t{c.replace('-', '_')}\t{''.join(map(chr, sequence(c)))}\n" for c in solo), "utf-8")
    for p in sorted((ROOT / "dist").iterdir()):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
