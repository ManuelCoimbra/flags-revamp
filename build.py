#!/usr/bin/env python3
"""Add the flags in flags/ to BabelStone Flags and write the result to dist/.

Each SVG is flattened to solid-colour layers (COLR/CPAL), gets a monochrome
fallback glyph assembled from the original font's own flag and letters, and is
reached through the same character sequences the original font uses.
"""
import argparse, copy, hashlib, inspect, json, multiprocessing, os, pickle, re
from pathlib import Path

import pathops
from fontTools import subset
from fontTools.misc.transform import Transform
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables.C_O_L_R_ import LayerRecord
from fontTools.ttLib.tables.C_P_A_L_ import Color
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program
from lxml import etree
from picosvg.svg import SVG
from picosvg.svg_transform import Affine2D

import colr
import emoji
import mono_font
import painting
import shapes
import text_font
from slim import slim_font

ROOT = Path(__file__).resolve().parent
FAMILY = "Flags Revamp"
STYLES = ("Regular", "Bold", "Italic", "BoldItalic")
VERSION = "2.300"

# The original font's flag box: 1800 units high, 100 units of space each side.
BOTTOM, TOP, SIDE = -100, 1700, 100
HEIGHT = TOP - BOTTOM
GRADIENT_STEP = 14  # colour change between two steps of a gradient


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


def expand_uses(root):
    """Put a copy in place of each <use>, which then inherits from the <use> and not from the original's parents."""
    svg, link = "{http://www.w3.org/2000/svg}", "{http://www.w3.org/1999/xlink}href"
    for _ in range(20):  # a copy can hold further uses
        by_id = {el.get("id"): el for el in root.iter() if el.get("id")}
        uses = [u for u in root.iter(svg + "use") if not any(a.tag == svg + "clipPath" for a in u.iterancestors())]
        for use in uses:
            target = by_id.get((use.get("href") or use.get(link) or "").lstrip("#"))
            group = etree.Element(svg + "g")
            for key, value in use.attrib.items():
                if key not in ("x", "y", "width", "height", "href", link, "id", "transform"):
                    group.set(key, value)
            shift = f"translate({use.get('x', 0)} {use.get('y', 0)})" if use.get("x") or use.get("y") else ""
            group.set("transform", f"{use.get('transform', '')} {shift}".strip() or "translate(0 0)")
            if target is not None:
                if target.tag == svg + "symbol":
                    raise ValueError("symbols are not supported")
                copied = copy.deepcopy(target)
                copied.tail = None
                for el in copied.iter():
                    el.attrib.pop("id", None)
                group.append(copied)
            group.tail = use.tail
            if use.get("id"):
                group.set("id", use.get("id"))
            use.getparent().replace(use, group)
        if not uses:
            return


def normalised_svg(path):
    """Return the SVG rescaled so that the flag is 1800 units high."""
    text = path.read_bytes()
    # picosvg takes plain numbers only.
    text = re.sub(rb"""(?<=[:"'\s])(-?[\d.]+(?:e-?\d+)?)px(?=[;"'\s,])""", rb"\1", text)
    # In a transform, numbers may touch: rotate(18 0-7).
    text = re.sub(rb"""(?<=ransform=")[^"]*""", lambda m: re.sub(rb"(?<=[\d.])(?=-)", b" ", m[0]), text)
    text = re.sub(rb"""(?<=[:"'\s])(-?[\d.]+)pt(?=[;"'\s,])""", lambda m: b"%g" % (float(m[1]) * 4 / 3), text)
    parser = etree.XMLParser(resolve_entities="internal", no_network=True, remove_comments=True, remove_pis=True)
    root = etree.fromstring(text, parser)
    inline_css(root)
    expand_uses(root)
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
    for el in root.iter("{*}rect", "{*}circle", "{*}ellipse", "{*}line", "{*}image"):
        for key, whole in (("x", w), ("width", w), ("cx", w), ("y", h), ("height", h), ("cy", h)):
            if el.get(key, "").endswith("%"):
                el.set(key, f"{float(el.get(key)[:-1]) / 100 * whole:g}")
    for el in root.iter("{*}linearGradient", "{*}radialGradient", "{*}use"):
        if el.get("href"):
            el.set("{http://www.w3.org/1999/xlink}href", el.attrib.pop("href"))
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


def gradients_of(root):
    """{id: function that splits a path into [(colour, path)]}"""
    ns = "{http://www.w3.org/2000/svg}"

    def reader(el):
        stops = []
        for stop in el.iter(ns + "stop"):
            style = dict(p.split(":", 1) for p in stop.get("style", "").replace(" ", "").split(";") if ":" in p)
            get = lambda k, d: style.get(k, stop.get(k, d))
            offset = stop.get("offset", "0").strip()
            offset = float(offset[:-1]) / 100 if offset.endswith("%") else float(offset)
            offset = max(min(offset, 1), stops[-1][0] if stops else 0)
            stops.append((offset, rgba(get("stop-color", "#000"), float(get("stop-opacity", 1)))))
        if not stops:
            return None
        place = Affine2D.fromstring(el.get("gradientTransform", ""))
        get = lambda k, d=0: float(el.get(k, d))
        if el.tag == ns + "linearGradient":
            return painting.gradient(stops, GRADIENT_STEP, place, line=(get("x1"), get("y1"), get("x2"), get("y2")))
        cx, cy = get("cx"), get("cy")
        return painting.gradient(stops, GRADIENT_STEP, place,
                               circles=(get("fx", cx), get("fy", cy), 0, cx, cy, get("r")))

    found = {el.get("id"): reader(el) for el in root.iter(ns + "linearGradient", ns + "radialGradient")}
    return {k: v for k, v in found.items() if v}


def convert(path, split=None):
    """Return (flag width, [(rgba, glyph, svg path)]). `split` reads the gradients, in place of gradients_of."""
    text, width = normalised_svg(path)
    pico = SVG.fromstring(text).topicosvg(ndigits=2, allow_text=True)
    root = pico.toetree()
    gradients = (split or gradients_of)(root)
    box = pathops.Path()
    pen = box.getPen()
    pen.moveTo((0, 0)); pen.lineTo((width, 0)); pen.lineTo((width, HEIGHT)); pen.lineTo((0, HEIGHT)); pen.closePath()

    stack = painting.Stack()
    for shape in pico.shapes():
        ref = re.match(r"url\(#(.+?)\)", shape.fill)
        opacity = shape.opacity * shape.fill_opacity
        if ref and ref.group(1) not in gradients:
            continue
        p = pathops.Path()
        parse_path(shape.as_path().d, p.getPen())
        b = p.bounds
        if b[0] < -1 or b[1] < -1 or b[2] > width + 1 or b[3] > HEIGHT + 1:
            p = shapes.combine(pathops.PathOp.INTERSECTION, p, box)
        if not any(map(painting.visible, p.contours)):
            continue
        if ref:
            pieces = [((*c[:3], round(c[3] * opacity)), q) for c, q in gradients[ref.group(1)](p)]
        else:
            pieces = [(rgba(shape.fill, opacity), p)]
        for colour, p in pieces:
            if colour[3]:
                stack.add(colour, p)

    return width, stack.glyphs(Transform(1, 0, 0, -1, SIDE, TOP))


CONVERSION = Path(shapes.__file__).read_bytes() + Path(painting.__file__).read_bytes() + "".join(
    [inspect.getsource(f) for f in (inline_css, expand_uses, normalised_svg, rgba, gradients_of, convert)]
    + [repr((BOTTOM, TOP, SIDE, GRADIENT_STEP))]).encode()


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

    def __init__(self, font, countries, digits):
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

        # Digits come from the small ones below the letters of Austria's states.
        for char, name in digits.items():
            coords, ends, flags = self.glyf[name].getCoordinates(self.glyf)
            starts = [0] + [e + 1 for e in ends]
            parts = [(coords[i:e + 1], list(flags[i:e + 1])) for i, e in zip(starts, ends)]
            parts = [(pts, fl) for pts, fl in parts if max(y for _, y in pts) < 150]
            xs = [x for pts, _ in parts for x, _ in pts]
            mid = (min(xs) + max(xs)) / 2
            self.letters[char] = [([(x - mid, (y + 272) / .6) for x, y in pts], fl) for pts, fl in parts]
        self.letters["0"] = [([(x * .9, y) for x, y in pts], fl) for pts, fl in self.letters["O"]]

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


# Flags that Unicode has no sequence for. Plane 16 is private, and icon fonts leave it alone.
PRIVATE = {"XL-LEV": 0x10F000}


def sequence(code):
    """Code points for 'KE' (regional indicators) or 'US-OH' (tag sequence)."""
    if code in PRIVATE:
        return [PRIVATE[code]]
    if "-" not in code:
        return [0x1F1E6 + ord(c) - 65 for c in code]
    return [0x1F3F4] + [0xE0000 + ord(c) for c in code.replace("-", "").lower()] + [0xE007F]


def pua(code, extra):
    if code in PRIVATE:
        return PRIVATE[code]
    if "-" in code:
        return extra[code]
    return 0xE000 + 26 * (ord(code[0]) - 65) + ord(code[1]) - 65


def lookup_glyphs(font):
    cmap, table = font.getBestCmap(), {}
    for lookup in font["GSUB"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            st = getattr(st, "ExtSubTable", st)
            for first, ligs in getattr(st, "ligatures", {}).items():
                for lig in ligs:
                    table[(first, *lig.Component)] = lig.LigGlyph
    return cmap, table


class Builder:
    def __init__(self, source, style, mono=False):
        self.font, self.style, self.mono = TTFont(source), style, mono
        if mono or style != "Regular":  # for a few old programs; it would double each of these files
            del self.font["SVG "]
        self.order = self.font.getGlyphOrder()
        self.colr, self.palettes = self.font["COLR"].ColorLayers, self.font["CPAL"].palettes
        self.colours, self.toned = {}, {}
        for i, c in enumerate(self.palettes[0]):
            self.colours.setdefault((c.red, c.green, c.blue, c.alpha), i)
        self.shared, self.free = {}, []  # {shape: glyph} of our flags, and glyphs whose shapes are gone
        self.docs, self.characters = {}, set(self.font.getBestCmap().values())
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

    def add_layers(self, base, shapes, advance, free=()):
        layers, free = [], list(free)
        for i, (c, glyph, _) in enumerate(shapes):
            key = advance, tuple(glyph.coordinates), tuple(glyph.endPtsOfContours), bytes(glyph.flags)
            if key not in self.shared:
                name, glyph = f"{base}.{i}", copy.deepcopy(glyph)
                if free:
                    name = free.pop(0)
                    glyph.recalcBounds(self.font["glyf"])
                    self.font["glyf"].glyphs[name] = glyph
                    self.font["hmtx"][name] = (advance, glyph.xMin)
                else:
                    self.add_glyph(name, glyph, advance)
                self.shared[key] = name
            layers.append(LayerRecord(self.shared[key], self.colour(c)))
        self.free += free
        return layers

    def reuse_replaced(self, new):
        """Take the original's characters that the text of the Noto fonts replaces for new shapes."""
        kept = set(self.colr) | {l.name for layers in self.colr.values() for l in layers} | {self.order[0]}
        texts = set()
        for code, name in self.font.getBestCmap().items():
            (texts if code in new and self.from_noto(code) else kept).add(name)
        for lookup in self.font["GSUB"].table.LookupList.Lookup:
            for sub in lookup.SubTable:
                for ligatures in sub.ligatures.values():
                    kept.update(l.LigGlyph for l in ligatures)
        self.free += [name for name in self.order if name in texts - kept]

    @staticmethod
    def from_noto(code):
        return code < 0x2600 or 0xFE00 <= code <= 0xFE0F

    def taken(self):
        """The glyphs that can take new shapes; what is left of them comes back."""
        free, self.free = self.free, []
        return free

    def redraw(self, name, base, width, shapes, waving):
        """Give a flag of the original font other layers, and its waving flag without colour the new width."""
        font, advance = self.font, width + 2 * SIDE
        if abs(advance - font["hmtx"][name][0]) > 2:
            waving.recalcBounds(font["glyf"])
            font["glyf"].glyphs[name] = waving
            font["hmtx"][name] = (advance, waving.xMin)
        advance = font["hmtx"][name][0]
        # The old layers' glyphs take the new shapes, as a font has room for only 65,535.
        former = {layer.name for layer in self.colr.pop(name)}
        free = sorted(former - {layer.name for found in self.colr.values() for layer in found} - self.characters)
        self.colr[name] = self.add_layers(base, shapes, advance, free)
        if self.has_svg:
            gid = font.getGlyphID(name)
            font["SVG "].docList = [d for d in font["SVG "].docList if d.startGlyphID != gid]
        self.docs[name] = [(c, d) for c, _, d in shapes]
        return name

    def add_text(self, text):
        """Replace the original's ASCII with the merged Noto fonts, layout rules included."""
        font, prefix = self.font, "text."
        text.setGlyphOrder([prefix + n for n in text.getGlyphOrder()])  # before any table is read
        for name in text.getGlyphOrder()[1:]:
            glyph = text["glyf"][name]
            glyph.expand(text["glyf"])
            self.font["glyf"].glyphs[name] = glyph
            self.order.append(name)
            font["hmtx"][name] = text["hmtx"][name]

        # The original keeps its symbols; text, joiners and variation selectors come from Noto.
        old, new = font.getBestCmap(), text.getBestCmap()
        chars = {cp: g for cp, g in new.items()
                 if cp not in old or self.mono or self.from_noto(cp)}
        merged = {**old, **chars}
        table = font["cmap"]
        table.tables = []
        for fmt, encoding, limit in ((4, 1, 0xFFFF), (12, 10, 0x10FFFF)):
            for platform, enc in ((0, 3 if fmt == 4 else 4), (3, encoding)):
                t = CmapSubtable.newSubtable(fmt)
                t.platformID, t.platEncID, t.language = platform, enc, 0
                if fmt == 12:
                    t.reserved = 0
                t.cmap = {cp: g for cp, g in merged.items() if cp <= limit}
                table.tables.append(t)
        table.tables.sort(key=lambda t: (t.platformID, t.platEncID))

        flag_lookups = self.flag_lookups = font["GSUB"].table.LookupList.Lookup if "GSUB" in font else []
        self.replace_components({old[cp]: g for cp, g in chars.items() if cp in old})
        for tag in ("GSUB", "GPOS", "GDEF"):
            text[tag].table  # decompile with the new names
            text[tag].ensureDecompiled(recurse=True)
            font[tag] = text[tag]
        if flag_lookups:
            self.attach(font["GSUB"].table, flag_lookups)

        # Noto Sans's line spacing; the original's cuts off accents on capitals.
        main = TTFont(mono_font.main(self.style) if self.mono else text_font.sources(self.style)[0])
        scale = font["head"].unitsPerEm / main["head"].unitsPerEm
        up, down = round(main["hhea"].ascent * scale), round(main["hhea"].descent * scale)
        hhea, os2 = font["hhea"], font["OS/2"]
        hhea.ascent, hhea.descent, hhea.lineGap = up, down, 0
        os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = up, down, 0
        os2.usWinAscent, os2.usWinDescent = up, -down
        os2.version = max(os2.version, 4)
        os2.fsSelection |= 1 << 7  # use the typographic metrics
        os2.sxHeight, os2.sCapHeight = (round(getattr(main["OS/2"], k) * scale) for k in ("sxHeight", "sCapHeight"))
        os2.recalcUnicodeRanges(font)
        os2.recalcCodePageRanges(font)
        bold, italic = "Bold" in self.style, "Italic" in self.style
        os2.usWeightClass = 700 if bold else 400
        os2.fsSelection = os2.fsSelection & ~0b1100001 | italic | bold << 5 | (not bold and not italic) << 6
        font["head"].macStyle = bold | italic << 1
        font["post"].italicAngle = main["post"].italicAngle
        for k in ("caretSlopeRise", "caretSlopeRun"):
            setattr(hhea, k, getattr(main["hhea"], k))

    def replace_components(self, moved):
        """Let the flag sequences use other glyphs for their characters."""
        for lookup in self.flag_lookups:
            for st in lookup.SubTable:
                for ligs in st.ligatures.values():
                    for lig in ligs:
                        lig.Component = [moved.get(c, c) for c in lig.Component]
                assert not moved.keys() & st.ligatures.keys()

    def spell_out(self, forms, cmap):
        """Let the flag sequences have variation selectors, which not all software skips."""
        selector = cmap[emoji.VS16]
        for lookup in self.flag_lookups:
            for st in lookup.SubTable:
                for first, ligs in st.ligatures.items():
                    if first != cmap[0x1F3F3] and first != cmap[0x1F3F4]:
                        continue
                    for lig in list(ligs):
                        if lig.Component[0] != cmap[emoji.ZWJ]:
                            continue
                        middle, last = lig.Component[:-1], lig.Component[-1]
                        ends = [[last], [last, selector]] + ([[forms[last]]] if last in forms else [])
                        for start in ([], [selector]):
                            for end in ends:
                                extra = otTables.Ligature()
                                extra.Component, extra.LigGlyph = start + middle + end, lig.LigGlyph
                                extra.CompCount = len(extra.Component) + 1
                                if extra.Component != lig.Component:
                                    ligs.append(extra)
                    ligs.sort(key=lambda lig: -len(lig.Component))

    def add_emojis(self, drawings):
        """Add {sequence: (advance, plain glyph, [(rgba, glyph)], {toned sequence: [rgba]})}, sharing equal shapes."""
        font, same, glyphs, forms = self.font, {}, {}, {}
        plain = TTFont(emoji.PLAIN)

        def fallback(name, source, advance):
            glyph = copy.deepcopy(plain["glyf"][source])
            glyph.expand(plain["glyf"])
            if glyph.isComposite():
                parts, pen = DecomposingRecordingPen(plain.getGlyphSet()), TTGlyphPen(None)
                plain.getGlyphSet()[source].draw(parts)
                parts.replay(pen)
                glyph = pen.glyph()
            glyph.program = Program(); glyph.program.fromBytecode(b"")
            if glyph.numberOfContours:
                glyph.coordinates.translate(((advance - plain["hmtx"][source][0]) // 2, 0))
            self.add_glyph(name, glyph, advance)

        for sequence, (advance, source, shapes_, others) in drawings.items():
            name = "emoji." + "_".join(f"{c:X}" for c in sequence)
            layers = []
            for i, (colour, glyph) in enumerate(shapes_):
                key = advance, tuple(glyph.coordinates), tuple(glyph.endPtsOfContours), bytes(glyph.flags)
                if key not in same:
                    same[key] = f"{name}.{i}"
                    self.add_glyph(same[key], copy.deepcopy(glyph), advance)
                layers.append(LayerRecord(same[key], self.colour(colour)))
            fallback(name, source, advance)
            self.colr[name] = layers  # and no SVG copy, which would more than double the font
            glyphs[sequence] = name
            for toned, colours in others.items():
                glyphs[toned] = "emoji." + "_".join(f"{c:X}" for c in toned)
                forms[toned] = name, [LayerRecord(l.name, self.colour(c)) for l, c in zip(layers, colours, strict=True)]
        # Those that most people use first come first, as long as there is room for them in version 0: single
        # characters, then other single people, then couples.
        room = colr.LIMIT - sum(map(len, self.colr.values()))
        for toned in sorted(forms, key=lambda s: (sum(c in emoji.TONES for c in s), len(s))):
            name, layers = forms[toned]
            outline = TTGlyphPen(font["glyf"].glyphs)
            outline.addComponent(name, (1, 0, 0, 1, 0, 0))
            self.add_glyph(glyphs[toned], outline.glyph(), emoji.ADVANCE)
            room -= len(layers)
            if room >= 0:
                self.colr[glyphs[toned]] = layers
            else:
                self.colr[glyphs[toned]] = self.colr[name]
                self.toned[glyphs[toned]] = layers

        old, chars = dict(font.getBestCmap()), {}
        for (first, *rest), name in glyphs.items():
            # A character that is text by default stays text, if there is a glyph for that.
            if not rest and (first not in old or old[first] in self.colr):
                chars[first] = name
        fallback("emoji.keycap", plain.getBestCmap()[emoji.KEYCAP], advance)
        chars[emoji.KEYCAP] = "emoji.keycap"
        for table in font["cmap"].tables:
            table.cmap.update({c: g for c, g in chars.items() if table.format == 12 or c <= 0xFFFF})
        self.replace_components({old[c]: g for c, g in chars.items() if c in old})

        # Text characters with an emoji form: browsers look for it in this table. The flags know both forms.
        forms = {s[0]: g for s, g in glyphs.items() if len(s) == 1 and s[0] not in chars}
        table = CmapSubtable.newSubtable(14)
        table.platformID, table.platEncID, table.language, table.cmap = 0, 5, 0xFF, {}
        table.uvsDict = {emoji.VS16: sorted(forms.items())}
        font["cmap"].tables.append(table)
        font["cmap"].tables.sort(key=lambda t: (t.platformID, t.platEncID))
        self.spell_out({old[c]: g for c, g in forms.items()}, font.getBestCmap())
        self.attach(font["GSUB"].table, emoji.lookups(font.getBestCmap(), glyphs))
        font["OS/2"].recalcUnicodeRanges(font)

    @staticmethod
    def attach(gsub, lookups):
        """Run the flag lookups in every script and language.

        They go in ccmp, and in rlig because some scripts apply ccmp to one
        syllable at a time, which would keep the two halves of a flag apart.
        """
        first = len(gsub.LookupList.Lookup)
        gsub.LookupList.Lookup.extend(lookups)
        gsub.LookupList.LookupCount = len(gsub.LookupList.Lookup)
        ours = list(range(first, first + len(lookups)))
        records = gsub.FeatureList.FeatureRecord
        for script in gsub.ScriptList.ScriptRecord:
            if script.Script.DefaultLangSys is None:
                lang = otTables.DefaultLangSys()
                lang.LookupOrder, lang.ReqFeatureIndex = None, 0xFFFF
                lang.FeatureIndex, lang.FeatureCount = [], 0
                script.Script.DefaultLangSys = lang
        langs = [lang for s in gsub.ScriptList.ScriptRecord
                 for lang in [s.Script.DefaultLangSys] + [r.LangSys for r in s.Script.LangSysRecord]]
        for tag in ("ccmp", "rlig"):
            fresh = otTables.FeatureRecord()
            fresh.FeatureTag = tag
            fresh.Feature = otTables.Feature()
            fresh.Feature.FeatureParams, fresh.Feature.LookupListIndex = None, list(ours)
            fresh.Feature.LookupCount = len(ours)
            records.append(fresh)
            new = len(records) - 1
            for lang in langs:
                found = [i for i in lang.FeatureIndex if records[i].FeatureTag == tag]
                for i in found:
                    feature = records[i].Feature
                    if first not in feature.LookupListIndex:
                        feature.LookupListIndex = feature.LookupListIndex + ours
                        feature.LookupCount = len(feature.LookupListIndex)
                if not found:
                    lang.FeatureIndex = lang.FeatureIndex + [new]
                    lang.FeatureCount = len(lang.FeatureIndex)
        # Feature records have to be sorted by tag.
        rank = sorted(range(len(records)), key=lambda i: records[i].FeatureTag)
        position = {old: new for new, old in enumerate(rank)}
        gsub.FeatureList.FeatureRecord = [records[i] for i in rank]
        gsub.FeatureList.FeatureCount = len(records)
        for lang in langs:
            lang.FeatureIndex = sorted(position[i] for i in lang.FeatureIndex)
            if lang.ReqFeatureIndex != 0xFFFF:
                lang.ReqFeatureIndex = position[lang.ReqFeatureIndex]

    def into_cells(self):
        """Make every flag and emoji two cells wide, and the letters that flags are made of one."""
        font, glyf, cmap = self.font, self.font["glyf"], self.font.getBestCmap()
        letters = {cmap[c] for c in range(0x1F1E6, 0x1F200)}
        layers = lambda name: {l.name for l in self.colr[name]}
        done = {}  # the layers of flags and emojis of the same width can be shared
        for name in self.colr:
            old = font["hmtx"][name][0]
            new = mono_font.CELL if name in letters else mono_font.WIDE
            k = min(1, new / old)
            box = mono_font.MIDDLE - k * (emoji.BOTTOM + emoji.SIZE / 2 if old == emoji.ADVANCE and name.startswith("emoji.") else (TOP + BOTTOM) / 2)
            for part in {name, *layers(name)}:
                if part in done:
                    assert done[part] == (old, new) or part not in self.colr, (name, part)
                    continue
                done[part] = old, new
                glyph = glyf.glyphs[part]
                glyph.expand(glyf)
                if glyph.numberOfContours > 0:
                    glyph.coordinates.scale((k, k))
                    glyph.coordinates.translate(((new - k * old) / 2, box))
                    glyph.coordinates.toInt()
                    glyph.recalcBounds(glyf)
        for name, (old, new) in done.items():
            glyf.glyphs[name].recalcBounds(glyf)
            font["hmtx"][name] = (new, getattr(glyf.glyphs[name], "xMin", 0))
        # The rest of the original's signs, and what it drew without colour
        for name in {*cmap.values(), ".notdef", *(n for n, (width, _) in font["hmtx"].metrics.items() if width == 2048)} - done.keys():
            if font["hmtx"][name][0] not in (0, mono_font.CELL):
                old, glyph = font["hmtx"][name][0], glyf.glyphs[name]
                glyph.expand(glyf)
                new = mono_font.WIDE if name == "emoji.keycap" else mono_font.CELL
                k = min(1, new / old)
                if glyph.numberOfContours > 0:
                    glyph.coordinates.scale((k, k))
                    glyph.coordinates.translate(((new - k * old) / 2, mono_font.MIDDLE * (1 - k)))
                    glyph.coordinates.toInt()
                    glyph.recalcBounds(glyf)
                font["hmtx"][name] = (new, getattr(glyph, "xMin", 0))
        font["post"].isFixedPitch = 1
        font["OS/2"].panose.bProportion = 9  # programs list the fonts for code by these two
        font["OS/2"].panose.bFamilyType = 2
        font["OS/2"].xAvgCharWidth = mono_font.CELL  # the Windows console makes its cells this wide

    def finish(self, family, out, text, emojis):
        self.add_text(text)
        if emojis:
            self.add_emojis(emojis)
        if self.mono:
            self.into_cells()
        font, order = self.font, self.order
        font.setGlyphOrder(order)
        font["glyf"].glyphOrder = order
        font["glyf"]._reverseGlyphOrder = {}
        font["CPAL"].numPaletteEntries = len(self.palettes[0])
        assert len(order) < 0xFFFF and len(self.palettes[0]) < 0xFFFF, (len(order), len(self.palettes[0]))
        if self.toned:
            box = (0, mono_font.DOWN, mono_font.WIDE, mono_font.UP) if self.mono else (emoji.LEFT, emoji.BOTTOM, emoji.LEFT + emoji.SIZE, emoji.BOTTOM + emoji.SIZE)
            colr.add(font, self.toned, box)
        if self.has_svg:
            for doc in font["SVG "].docList:
                doc.data = doc.data.lstrip("\ufeff")  # Pango and Cairo show nothing of a line that has one
            for name, layers in self.docs.items():
                gid = font.getGlyphID(name)
                paths = "".join(
                    f'<path d="{d}" fill="#{c[0]:02X}{c[1]:02X}{c[2]:02X}"'
                    + (f' fill-opacity="{c[3] / 255:.3f}"' if c[3] < 255 else "") + "/>" for c, d in layers)
                font["SVG "].docList.append(type(font["SVG "].docList[0])(
                    f'<svg version="1.1" xmlns="http://www.w3.org/2000/svg" id="glyph{gid}">'
                    f'<g transform="scale(1,-1)">{paths}</g></svg>', gid, gid, True))
            font["SVG "].docList.sort(key=lambda d: d.startGlyphID)
        name = font["name"]
        ps = family.replace(" ", "")
        style = self.style.replace("BoldItalic", "Bold Italic")
        full = family
        if style != "Regular":
            full, ps = f"{family} {style}", f"{ps}-{self.style}"
        original = name.getDebugName(5)
        for rec in list(name.names):
            new = {1: family, 2: style, 3: f"{full}:{VERSION}", 4: full, 6: ps, 16: family, 17: style,
                   5: f"Version {VERSION}; based on BabelStone Flags {original.replace('Version ', '')}",
                   7: "", 8: "", 11: "", 12: ""}.get(rec.nameID)
            if new == "":
                name.names.remove(rec)
            elif new:
                rec.string = new
            elif rec.nameID == 10:
                rec.string = str(rec).replace("BabelStone Flags", family) + " Text is from the Noto fonts."
                if emojis:
                    rec.string += " Emojis are traced from Google's Noto 3D."
            elif rec.nameID == 0:
                rec.string = str(rec) + ". Text: Copyright 2022 The Noto Project Authors (https://github.com/notofonts)"
                if emojis:
                    rec.string += ". Emojis: Copyright 2013-2026 Google LLC (https://github.com/googlefonts/noto-emoji)"
        font["head"].fontRevision = float(VERSION)
        out.parent.mkdir(exist_ok=True)
        font.save(out)
        font.close()
        if self.mono:  # main makes it smaller; and programs for code do not read web formats
            return
        for flavor in ("woff2", "woff") if self.style == "Regular" else ("woff2",):
            web = TTFont(out)
            web.flavor = flavor
            if "SVG " in web:  # browsers use COLR; the SVG copy would triple the download
                del web["SVG "]
            web.save(out.with_suffix("." + flavor))


def build(source, family, out, flags, art, extra, mapped, emojis, style, mono=False):
    b = Builder(source, style, mono)
    font = b.font
    cmap = font.getBestCmap()
    ligs = None
    if mapped:
        listed = {l.split("\t")[2]: int(l.split("\t")[0][2:], 16) for l in
                  (ROOT / "source/Flag_PUA_Mappings.txt").read_text("utf-8-sig").splitlines() if l.startswith("U+")}
        existing = lambda code: cmap[listed[code.replace("-", "_")]]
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
    words = mono_font.text if mono else text_font.text_font
    text = words(ROOT / ".cache", style)
    if not mapped:
        b.reuse_replaced(words(ROOT / ".cache", style).getBestCmap())
    fallback = Fallback(font, two, {str(i): existing(f"AT-{i}") for i in range(1, 10)})
    have = set() if mapped else {seq for seq in ligs}
    made = {}
    for code, flag in flags.items():
        if mapped:
            if not flag.get("redrawn") and pua(code, extra) in cmap:
                raise SystemExit(f"{code} is already in {source.name}")
        elif code not in PRIVATE and not flag.get("redrawn") and tuple(cmap[c] for c in sequence(code)) in have:
            raise SystemExit(f"{code} is already in {source.name}")
        base = "flag_" + code.replace("-", "_")
        if flag.get("redrawn"):  # the original's glyph, with new pictures
            made[code] = b.redraw(existing(code), base, *art[code], fallback.make(code[:2], code[3:], art[code][0] + 2 * SIDE))
            continue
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
            docs = [(c, d) for c, _, d in shapes]
            layers = b.add_layers(base, shapes, advance, b.taken())
        country, _, sub = code.partition("-")
        b.add_glyph(base, fallback.make(country, sub, advance), advance)
        b.colr[base] = layers
        b.docs[base] = docs
        made[code] = base

    if mapped:
        for table in font["cmap"].tables:
            if table.isUnicode():
                for code, name in made.items():
                    if flags[code].get("redrawn"):
                        continue
                    table.cmap[pua(code, extra)] = name
    else:
        for code, name in made.items():
            if flags[code].get("redrawn"):
                continue
            if code in PRIVATE:  # add_text spreads this to the right tables
                for table in font["cmap"].tables:
                    if table.isUnicode():
                        table.cmap[PRIVATE[code]] = name
                continue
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
    b.finish(family, out, text, emojis)


def without_text(source, out, name, emojis=False):
    """An edition without text, for programs that add it to their own fonts: the flags, or the emojis, too."""
    font = TTFont(source)
    del font["SVG "]
    options = subset.Options(layout_features=["ccmp"], hinting=False, notdef_outline=True, name_IDs=["*"])
    # The signs that ZWJ sequences (pirate, rainbow, transgender, Aboriginal flags) are made of come along.
    keep = [*range(0x1F1E6, 0x1F200), 0x1F3F3, 0x1F3F4, *range(0xE0020, 0xE0080),
            0x200D, 0xFE0F, 0x2620, 0x26A7, 0x1F308, 0x1F998, *PRIVATE.values()]
    if emojis:  # with the digits that keycaps are made of
        keep += set().union(*emoji.wanted(), *(tone[0] for tone in emoji.tones().values()))
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=keep)
    subsetter.subset(font)
    if emojis:
        # Not visible up to about 100 pixels; the arms on the flags have finer lines than the emojis
        slim_font(font, lambda glyph: 8 if font["hmtx"][glyph][0] == emoji.ADVANCE else 3)
    family = f"{FAMILY} {name}"
    for rec in font["name"].names:
        if rec.nameID in (1, 3, 4, 6, 16):
            rec.string = str(rec).replace(FAMILY.replace(" ", ""), family.replace(" ", "")).replace(FAMILY, family)
    font.save(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="convert the artwork and report, without writing fonts")
    ap.add_argument("--pictures", metavar="FILE", type=Path, help="only write the flags and emojis, without text, to FILE")
    args = ap.parse_args()
    if args.pictures:
        without_text(ROOT / "dist/FlagsRevamp.ttf", args.pictures, "Pictures", emojis=True)
        return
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
    extra, nxt = {}, {"US": 0xE40D, "CA": 0xE333, "CH": 0xE349, "DE": 0xE440, "BR": 0xE500, "ES": 0xE540, "IT": 0xE560, "PT": 0xE580}
    for code, f in flags.items():
        if "-" in code and code not in PRIVATE and not f.get("same_glyph") and not f.get("redrawn"):
            extra[code] = nxt[code[:2]]
            nxt[code[:2]] += 1
    drawings = emoji.drawings(cache)
    jobs = [(ROOT / "source/BabelStoneFlags.ttf", FAMILY,
             ROOT / f"dist/FlagsRevamp{'' if style == 'Regular' else '-' + style}.ttf",
             flags, art, extra, False, drawings, style) for style in STYLES]
    jobs += [(ROOT / "source/BabelStoneFlags.ttf", FAMILY + " Mono", ROOT / f"dist/FlagsRevampMono{'' if style == 'Regular' else '-' + style}.ttf",
              flags, art, extra, False, drawings, style, True) for style in ("Regular", "Bold")]
    solo = {c: f for c, f in flags.items() if not f.get("same_glyph")}
    jobs.append((ROOT / "source/BabelStoneFlagsPUA.ttf", FAMILY + " PUA", ROOT / "dist/FlagsRevampPUA.ttf",
                 solo, art, extra, True, None, "Regular"))
    with multiprocessing.Pool(min(len(jobs), os.cpu_count())) as pool:
        pool.starmap(text_font.make, [(cache, style) for style in STYLES], chunksize=1)
    with multiprocessing.Pool(min(len(jobs), os.cpu_count())) as pool:
        pool.starmap(build, jobs, chunksize=1)
    for path in sorted((ROOT / "dist").glob("FlagsRevampMono*.ttf")):
        font = TTFont(path)
        slim_font(font, lambda glyph: 8)  # not visible at the sizes of code
        font.save(path)
    without_text(ROOT / "dist/FlagsRevamp.ttf", ROOT / "dist/FlagsRevampOnly.ttf", "Only")
    (ROOT / "dist/PUA_Mappings.txt").write_text(
        (ROOT / "source/Flag_PUA_Mappings.txt").read_text("utf-8-sig").rstrip("\n") + "\n\n# Added by Flags Revamp\n"
        + "".join(f"U+{pua(c, extra):04X}\t\t{c.replace('-', '_')}\t{''.join(map(chr, sequence(c)))}\n" for c, f in solo.items() if not f.get("redrawn")), "utf-8")
    for p in sorted((ROOT / "dist").iterdir()):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
