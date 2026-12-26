#!/usr/bin/env python3
"""Make dist/FlagsRevampTowns.ttf from towns/: a font of its own, as Flags Revamp has no room for more glyphs.

A town is typed like a region (black flag, tags, cancel tag), with the number that its country's statistics office gives
it: Setúbal is pt1512. Unicode does not list these, so other fonts show a black flag, and so does Flags Revamp:
where both are named, this one has to come first. It gives up a sequence that it does not know, so that the other gets it.
"""
import json
import multiprocessing
import string
from pathlib import Path

import pathops
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

from build import BOTTOM, SIDE, TOP, cached

ROOT = Path(__file__).resolve().parent
FAMILY, VERSION = "Flags Revamp Towns", "0.100"
CANCEL = 0xE007F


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
    for (r, g, b, _), glyph, _ in layers:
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


def main():
    towns = json.loads((ROOT / "towns.json").read_text())
    cache = ROOT / ".cache"
    cache.mkdir(exist_ok=True)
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
    layers, colours, shared, rules = {}, [], {}, []
    codes = sorted(towns, key=lambda c: (-len(c), c))  # the longest first: a parish starts like its municipality
    with multiprocessing.Pool() as pool:
        art = pool.map(cached, [(ROOT / "towns" / f"{code}.svg", cache) for code in codes], chunksize=1)
    for code, result in zip(codes, art):
        if isinstance(result, str):
            raise SystemExit(result)
        width, shapes = result
        name, advance = code.replace("-", ""), round(width) + 2 * SIDE
        glyphs[name], wide[name], layers[name] = black_and_white(shapes, advance), advance, []
        for i, (colour, glyph, _) in enumerate(shapes):
            if colour not in colours:
                colours.append(colour)
            key = advance, tuple(glyph.coordinates), tuple(glyph.endPtsOfContours), bytes(glyph.flags)
            if key not in shared:
                shared[key] = f"{name}.{i}"
                glyphs[shared[key]], wide[shared[key]] = glyph, advance
            layers[name].append((shared[key], colours.index(colour)))
        rules.append(f"sub flag {' '.join(f'tag.{c}' for c in tags(code))} cancel by {name};")
    font = FontBuilder(2048, isTTF=True)
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap(cmap)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics({g: (w, getattr(font.font["glyf"][g], "xMin", 0) or 0) for g, w in wide.items()})
    font.setupHorizontalHeader(ascent=2189, descent=-600)  # as in Flags Revamp, so that lines stay as high
    font.setupOS2(version=4, sTypoAscender=2189, sTypoDescender=-600, sTypoLineGap=0, usWinAscent=2189, usWinDescent=600, fsType=0, fsSelection=0xC0, achVendID="    ")
    font.setupPost()
    ours = "Copyright (c) 2026, the Flags Revamp authors. Letters from Belleza, Copyright (c) 2012, Eduardo Tunni, with Reserved Font Name Belleza"
    font.setupNameTable({"copyright": ours, "familyName": FAMILY, "styleName": "Regular", "uniqueFontIdentifier": f"{FAMILY}:{VERSION}", "fullName": FAMILY,
                         "version": f"Version {VERSION}", "psName": FAMILY.replace(" ", ""), "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1.",
                         "licenseInfoURL": "https://openfontlicense.org"})
    font.setupCOLR(layers, version=0)
    font.setupCPAL([[tuple(v / 255 for v in c) for c in colours]])
    # A sequence of another font: the missing glyph makes programs look for it there
    glyph_classes = "@tags = [" + " ".join(f"tag.{c}" for c in letters) + "];"
    addOpenTypeFeaturesFromString(font.font, f"""languagesystem DFLT dflt; languagesystem latn dflt;
        {glyph_classes}
        lookup towns {{ {' '.join(rules)} }} towns;
        lookup missing {{ sub flag by .notdef; }} missing;
        feature ccmp {{ lookup towns; sub flag' lookup missing @tags; }} ccmp;""")
    out = ROOT / "dist/FlagsRevampTowns.ttf"
    font.font["head"].fontRevision = float(VERSION)
    font.save(out)
    print(out.name, out.stat().st_size, "bytes,", len(glyphs), "glyphs,", len(colours), "colours,", {k: len(v) for k, v in layers.items()})


if __name__ == "__main__":
    main()
