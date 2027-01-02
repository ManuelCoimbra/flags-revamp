#!/usr/bin/env python3
"""Make dist/FlagsRevampTowns.ttf from towns/, dist/FlagsRevampOverseasTowns.ttf from towns-overseas/, and dist/FlagsRevampRegions.ttf from regions/: fonts of their own, as Flags Revamp has no room for more glyphs.

A town is typed like a region (black flag, tags, cancel tag), with the number that its country's statistics office gives
it: Setúbal is pt1512. The towns of the former colonies have four letters of their name of then: Nova Lisboa is aonlis. Unicode does not list these, so other fonts show a black flag, and so does Flags Revamp:
where both are named, this one has to come first. It gives up a sequence that it does not know, so that the other gets it.
Names of folders after the command make only their fonts.
"""
import hashlib
import inspect
import json
import multiprocessing
import pickle
import string
import sys
from pathlib import Path

import pathops
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.colorLib import builder
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables.otTables import PaintFormat
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from picosvg.svg_transform import Affine2D
from shapely import LineString

import colr
from build import BOTTOM, SIDE, TOP, convert, rgba
from metals import SHEEN

ROOT = Path(__file__).resolve().parent
FAMILY, VERSION = "Flags Revamp Towns", "0.100"
CANCEL = 0xE007F
WEB = ROOT / "dist/towns"


def tags(code):
    return code.replace("-", "").lower()


def sequence(code):
    return "\U0001F3F4" + "".join(chr(0xE0000 + ord(c)) for c in tags(code)) + chr(CANCEL)


def box(x0, y0, x1, y1):
    out = pathops.Path()
    pen = out.getPen()
    pen.moveTo((x0, y0)); pen.lineTo((x0, y1)); pen.lineTo((x1, y1)); pen.lineTo((x1, y0)); pen.closePath()
    return out


def drawn(glyph):
    out = pathops.Path()
    glyph.draw(out.getPen(), None)
    return out


def black_and_white(layers, advance):
    """What programs without colour show: the dark parts, in a frame."""
    ink = pathops.Path()
    for colour, glyph in layers:
        r, g, b, _ = rgba(colour[0], 1) if isinstance(colour[0], str) else colour
        dark = .299 * r + .587 * g + .114 * b < 128
        ink = pathops.op(ink, drawn(glyph), pathops.PathOp.UNION if dark else pathops.PathOp.DIFFERENCE)
    outer, inner = (box(SIDE + n, BOTTOM + n, advance - SIDE - n, TOP - n) for n in (0, 40))
    ink = pathops.op(ink, pathops.op(outer, inner, pathops.PathOp.DIFFERENCE), pathops.PathOp.UNION)
    return outline(ink)


def outline(shape):
    pen = TTGlyphPen(None)
    shape.draw(Cu2QuPen(pen, 1, reverse_direction=True))
    return pen.glyph()


def polygon(*contours):
    pen = TTGlyphPen(None)
    for points in contours:
        pen.moveTo(points[0]); [pen.lineTo(p) for p in points[1:]]; pen.closePath()
    return pen.glyph()


MARK = 254  # the opacity of a colour that stands for a gradient


def town(path):
    """(width, [((r, g, b, opacity) or (metal, x0, x1), glyph)]): the shapes of a town, with their gradients left whole."""
    metals = []

    def split(root):
        found = {}
        for el in root.iter("{*}linearGradient"):
            place = Affine2D.fromstring(el.get("gradientTransform", ""))
            ends = [place.map_point((float(el.get(f"x{i}")), float(el.get(f"y{i}")))) for i in (1, 2)]
            assert abs(ends[0].y - ends[1].y) < 1, "metal shines from left to right"
            first = el.find("{*}stop").get("stop-color")
            metal = next(m for m, stops in SHEEN.items() if stops[0][1] == first)
            key = metal, round(ends[0].x + SIDE), round(ends[1].x + SIDE)
            if key not in metals:
                metals.append(key)
            i = metals.index(key)
            found[el.get("id")] = lambda p, i=i: [((6 * (i % 40), 6 * (i // 40), 0, 255), p)]
        return {k: (lambda p, g=g: [((*c[:3], MARK), q) for c, q in g(p)]) for k, g in found.items()}

    width, shapes = convert(path, split)
    return width, [(metals[c[0] // 6 + 40 * (c[1] // 6)] if c[3] == MARK else c, glyph) for c, glyph, _ in shapes]


def patient(shapes, advance):
    """black_and_white, also where pathops cannot cut two shapes at once: then one of them moves by a unit, and what still fails is left out."""
    try:
        return black_and_white(shapes, advance)
    except pathops.PathOpsError:
        pass
    ink = pathops.Path()
    for colour, glyph in shapes:
        r, g, b, _ = rgba(colour[0], 1) if isinstance(colour[0], str) else colour
        dark = .299 * r + .587 * g + .114 * b < 128
        for d in (0, 1, -1, 2):
            moved = pathops.Path()
            glyph.draw(TransformPen(moved.getPen(), (1, 0, 0, 1, d, d)), None)
            try:
                ink = pathops.op(ink, moved, pathops.PathOp.UNION if dark else pathops.PathOp.DIFFERENCE)
                break
            except pathops.PathOpsError:
                continue
    outer, inner = (box(SIDE + n, BOTTOM + n, advance - SIDE - n, TOP - n) for n in (0, 40))
    return outline(pathops.op(ink, pathops.op(outer, inner, pathops.PathOp.DIFFERENCE), pathops.PathOp.UNION))


def cached(path):
    """The shapes of a town and its form without colour, or what they were before for the same drawing and the same program."""
    key = hashlib.sha256(b"".join([path.read_bytes(), *(inspect.getsource(f).encode() for f in (town, black_and_white, outline, box, drawn)), repr(SHEEN).encode(), (ROOT / "build.py").read_bytes()])).hexdigest()
    kept = ROOT / ".cache" / f"town-{key[:32]}"
    if kept.exists():
        return pickle.loads(kept.read_bytes())
    width, shapes = town(path)
    heavy = sum(len(g.coordinates) for _, g in shapes) > 40000  # without colour, a coarser outline will do; the finer one takes minutes
    plain = thinner((width, shapes, TTGlyphPen(None).glyph()), least=20, off=2)[1] if heavy else shapes
    for off in (0, 1, 2, 3):  # where the outlines cannot be joined as they are, coarser ones can
        try:
            art = thinner((width, plain, TTGlyphPen(None).glyph()), 0, 20, off)[1] if off else plain
            result = width, shapes, patient(art, round(width) + 2 * SIDE)
            break
        except pathops.PathOpsError:
            if off == 3:
                raise
    kept.parent.mkdir(exist_ok=True)
    kept.write_bytes(pickle.dumps(result))
    return result


def thinner(art, most=9000, least=6, off=.5):
    """The same flag with fewer points where its picture has far more than can be seen: the outlines stay within half a unit
    (a flag is some 1,400 high), and specks smaller than 6 units go. Coarser outlines, and flags without this trouble, stay as they are."""
    width, shapes, plain = art
    if sum(len(g.coordinates) for _, g in shapes) < most:
        return art

    def thin(glyph, least=least):
        pen, start = TTGlyphPen(None), 0
        for end in glyph.endPtsOfContours:
            points, on, start = [tuple(p) for p in glyph.coordinates[start:end + 1]], glyph.flags[start:end + 1], end + 1
            xs, ys = [p[0] for p in points], [p[1] for p in points]
            if max(max(xs) - min(xs), max(ys) - min(ys)) < least:
                continue
            line, n = [], len(points)
            for i, p in enumerate(points):  # the points on the outline, and those that a curve only comes near
                a, b = points[i - 1], points[(i + 1) % n]
                if on[i] & 1:
                    line.append(p)
                else:
                    a = a if on[i - 1] & 1 else ((a[0] + p[0]) / 2, (a[1] + p[1]) / 2)
                    b = b if on[(i + 1) % n] & 1 else ((b[0] + p[0]) / 2, (b[1] + p[1]) / 2)
                    line += [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * p[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * p[1] + t * t * b[1]) for t in (0, .25, .5, .75)]
            line = [(round(x), round(y)) for x, y in LineString(line + line[:1]).simplify(off).coords][:-1]
            line = [p for i, p in enumerate(line) if p != line[i - 1]]
            if 3 <= len(line) < .8 * n:
                pen.moveTo(line[0]); [pen.lineTo(p) for p in line[1:]]; pen.closePath()
            else:
                one = type(glyph)()
                one.numberOfContours, one.coordinates, one.flags, one.endPtsOfContours = 1, GlyphCoordinates(points), on, [n - 1]
                one.draw(pen, None)
        return pen.glyph()

    shapes = [(c, thin(g)) for c, g in shapes]
    return width, [(c, g) for c, g in shapes if g.numberOfContours], thin(plain) if plain.numberOfContours else plain


def make(art, family):
    """A font of the towns in art, {code: what cached() gives}, longest codes first."""
    glyphs = {".notdef": polygon([(100, 0), (100, 1400), (900, 1400), (900, 0)], [(200, 100), (800, 100), (800, 1300), (200, 1300)]),
              "space": TTGlyphPen(None).glyph(),
              "flag": polygon([(150, -300), (150, 1700), (250, 1700), (250, -300)], [(250, 500), (250, 1650), (1900, 1650), (1900, 500)])}
    wide = {".notdef": 1000, "space": 600, "flag": 2000}
    letters = string.digits + string.ascii_lowercase
    cmap = {0x20: "space", 0x1F3F4: "flag", CANCEL: "cancel"}
    for char in letters:
        cmap[0xE0000 + ord(char)] = f"tag.{char}"
    for name in [f"tag.{c}" for c in letters] + ["cancel"]:
        glyphs[name], wide[name] = TTGlyphPen(None).glyph(), 0
    layers, paints, colours, shared, rules = {}, {}, [], {}, []

    def number(colour):
        if colour not in colours:
            colours.append(colour)
        return colours.index(colour)

    for code, result in art.items():
        width, shapes, plain = result
        name, advance = code.replace("-", ""), round(width) + 2 * SIDE
        glyphs[name], wide[name], layers[name] = plain, advance, []
        paints[name] = []
        for i, (colour, glyph) in enumerate(shapes):
            metal = colour if isinstance(colour[0], str) else None
            colour = number(rgba(metal[0], 1) if metal else colour)
            key = advance, tuple(glyph.coordinates), tuple(glyph.endPtsOfContours), bytes(glyph.flags)
            if key not in shared:
                shared[key] = f"{name}.{i}"
                glyphs[shared[key]], wide[shared[key]] = glyph, advance
            layers[name].append((shared[key], colour))
            if metal:  # new software gets the sheen, other software one colour
                _, x0, x1 = metal
                fill = {"Format": PaintFormat.PaintLinearGradient, "x0": x0, "y0": 0, "x1": x1, "y1": 0, "x2": x0, "y2": 100,
                        "ColorLine": {"Extend": "pad", "ColorStop": [{"StopOffset": at, "PaletteIndex": number(rgba(c, 1)), "Alpha": 1.0} for at, c in SHEEN[metal[0]]]}}
            else:
                fill = {"Format": PaintFormat.PaintSolid, "PaletteIndex": colour, "Alpha": 1.0}
            paints[name].append({"Format": PaintFormat.PaintGlyph, "Glyph": shared[key], "Paint": fill})
        rules.append(f"sub flag {' '.join(f'tag.{c}' for c in tags(code))} cancel by {name};")
    font = FontBuilder(2048, isTTF=True)
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap(cmap)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics({g: (w, getattr(font.font["glyf"][g], "xMin", 0) or 0) for g, w in wide.items()})
    font.setupHorizontalHeader(ascent=2189, descent=-600)  # as in Flags Revamp, so that lines stay as high
    font.setupOS2(version=4, sTypoAscender=2189, sTypoDescender=-600, sTypoLineGap=0, usWinAscent=2189, usWinDescent=600, fsType=0, fsSelection=0xC0, achVendID="    ")
    font.setupPost()
    ours = "Copyright (c) 2026, the Flags Revamp authors. Letters from Belleza, Copyright (c) 2012, Eduardo Tunni, with Reserved Font Name Belleza, Cinzel, Copyright 2020 The Cinzel Project Authors, and Libre Bodoni, Copyright 2012 The Libre Bodoni Project Authors"
    font.setupNameTable({"copyright": ours, "familyName": family, "styleName": "Regular", "uniqueFontIdentifier": f"{family}:{VERSION}", "fullName": family,
                         "version": f"Version {VERSION}", "psName": family.replace(" ", ""), "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                         "licenseInfoURL": "https://openfontlicense.org"})
    order = font.font.getReverseGlyphMap(rebuild=True)
    boxes = {name: (SIDE, BOTTOM, wide[name] - SIDE, TOP) for name in paints}
    font.font["COLR"] = builder.buildCOLR({n: {"Format": PaintFormat.PaintColrLayers, "Layers": p} for n, p in paints.items()}, version=1, glyphMap=order, clipBoxes=boxes)
    colr.share(font.font["COLR"].table, layers, order)
    font.setupCPAL([[tuple(v / 255 for v in c) for c in colours]])
    # A sequence of another font: the missing glyph makes programs look for it there
    glyph_classes = "@tags = [" + " ".join(f"tag.{c}" for c in letters) + "];"
    addOpenTypeFeaturesFromString(font.font, f"""languagesystem DFLT dflt; languagesystem latn dflt;
        {glyph_classes}
        lookup towns {{ {' '.join(rules)} }} towns;
        lookup missing {{ sub flag by .notdef; }} missing;
        feature ccmp {{ lookup towns; sub flag' lookup missing @tags; }} ccmp;""")
    font.font["head"].fontRevision = float(VERSION)
    font.font["head"].created = font.font["head"].modified = 3880915200  # 24 December 2026 in seconds from 1904: the same flags give the same file
    font.font.recalcTimestamp = False
    return font.font, f"{len(glyphs)} glyphs, {len(colours)} colours"


def save(family, art):
    """A whole font for computers."""
    font, size = make(art, family)
    out = ROOT / f"dist/{family.replace(' ', '')}.ttf"
    font.save(out)
    return size, out.stat().st_size


def part(job):
    """One district for the web: a page fetches those that it shows."""
    family, district, art = job
    font, _ = make(art, f"{family} {district}")
    font.flavor = "woff2"
    font.save(WEB / f"{district}.woff2")


# The font, its list, its drawings, and how much of a code names the part of it that a page can fetch
FONTS = ((FAMILY, "towns.json", "towns", 5), ("Flags Revamp Overseas Towns", "overseas.json", "towns-overseas", 2), ("Flags Revamp Regions", "regions.json", "regions", 2),
         ("Flags Revamp Parishes", "parishes.json", "parishes", 7))


# A font holds 65,535 layers of colour, those of some 700 parishes. Their districts stay in these fonts, however many are drawn
PARISHES = {"Minho": ("03", "16"), "Porto": ("01", "13"), "Viseu": ("17", "18"), "Guarda": ("04", "09"), "Centre": ("05", "06", "10", "14"),
            "South": ("02", "07", "08", "11", "12", "15"), "Islands": ("31", "32", "41", "42", "43", "44", "45", "46", "47", "48", "49")}


def parish_family(code):
    """The name of the font that has a parish: Flags Revamp Parishes South for PT-151103."""
    return "Flags Revamp Parishes " + next(name for name, districts in PARISHES.items() if code[3:5] in districts)


def main():
    WEB.mkdir(exist_ok=True)
    with multiprocessing.Pool() as pool:
        for family, names, folder, n in FONTS:
            if sys.argv[1:] and folder not in sys.argv[1:]:
                continue
            listed = json.loads((ROOT / names).read_text())
            codes = sorted(listed, key=lambda c: (-len(c), c))  # the longest first: a parish starts like its municipality
            art = dict(zip(codes, pool.map(cached, [ROOT / folder / f"{code}.svg" for code in codes], chunksize=1)))
            if folder == "regions":  # pictures of others; the towns are our own drawings
                art = dict(zip(art, pool.map(thinner, art.values(), chunksize=1)))
            starts = {c[:n] for c in codes}
            # a former colony has one file on the web, for its old towns and its regions of today
            others = sorted((p for p in ROOT.glob(f"{dict(regions='towns-overseas', **{'towns-overseas': 'regions'}).get(folder, '-')}/*.svg") if p.stem[:n] in starts), key=lambda p: (-len(p.stem), p.stem))
            other = dict(zip([p.stem for p in others], pool.map(cached, others, chunksize=1)))
            if folder != "regions":
                other = dict(zip(other, pool.map(thinner, other.values(), chunksize=1)))
            whole = dict(sorted((other | art).items(), key=lambda a: (-len(a[0]), a[0])))
            parts = pool.map_async(part, [(FAMILY if names != "regions.json" else family, d, {c: a for c, a in whole.items() if c[:n] == d}) for d in sorted(starts)], chunksize=1)
            wholes = {}
            for code in codes:
                if isinstance(listed, dict) and isinstance(listed[code], dict) and listed[code].get("map_only"):
                    continue
                wholes.setdefault(parish_family(code) if folder == "parishes" else family, {})[code] = art[code]
            for name, (size, bytes_) in zip(wholes, pool.starmap(save, [(name, some) for name, some in wholes.items()], chunksize=1)):
                print(name.replace(" ", "") + ".ttf", len(wholes[name]), "flags,", bytes_, "bytes,", size)
            parts.get()
    print("dist/towns/", sum(p.stat().st_size for p in WEB.iterdir()), "bytes")


if __name__ == "__main__":
    main()
