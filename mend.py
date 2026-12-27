#!/usr/bin/env python3
"""Mend the sun of Kyrgyzstan: a gap between two bars on its right is filled in the source font.

The missing gap is the mirror image of one on the left, which is there. Run on every font and on the map's
list of flags; what is mended already is left alone.
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates

ROOT = Path(__file__).resolve().parent
# the gap on the left, and the two beside it that tell the glyph apart: (points, box) in the source's units
LEFT, PAIR = (12, (1338, 650, 1518, 903)), ((13, (1309, 730, 1464, 973)), (9, (1736, 730, 1888, 973)))
MIDDLE = 3199.5  # twice the middle of the sun


def contours(glyph, table):
    points, ends, flags = glyph.getCoordinates(table)
    start = 0
    for end in ends:
        part = list(points[start:end + 1])
        xs, ys = zip(*part)
        yield (len(part), (min(xs), min(ys), max(xs), max(ys))), part, list(flags[start:end + 1])
        start = end + 1


def like(a, b):
    return a[0] == b[0] and all(abs(x - y) <= 2 for x, y in zip(a[1], b[1]))


def mend(path):
    font = TTFont(path)
    if "glyf" not in font:
        return 0
    table, mended = font["glyf"], 0
    for name in font.getGlyphOrder():
        glyph = table[name]
        if glyph.isComposite() or glyph.numberOfContours < 16:
            continue
        parts = list(contours(glyph, table))
        if not all(any(like(key, want) for key, _, _ in parts) for want in (LEFT, *PAIR)):
            continue
        n, (x0, y0, x1, y1) = LEFT
        if any(like(key, (n, (MIDDLE - x1, y0, MIDDLE - x0, y1))) for key, _, _ in parts):
            continue
        _, part, flags = next(p for p in parts if like(p[0], LEFT))
        twin = [(round(MIDDLE - x), y) for x, y in part[::-1]]  # backwards: it turns the same way as the other
        points, ends, all_flags = glyph.getCoordinates(table)
        glyph.coordinates = GlyphCoordinates(list(points) + twin)
        glyph.flags = bytearray(all_flags) + bytearray(flags[::-1])
        glyph.endPtsOfContours = list(ends) + [len(points) + len(twin) - 1]
        glyph.numberOfContours += 1
        glyph.recalcBounds(table)
        mended += 1
    if mended:
        font.recalcTimestamp = False
        font.save(path)
    return mended


if __name__ == "__main__":
    for path in sys.argv[1:] or [*ROOT.glob("source/BabelStone*.ttf"), *ROOT.glob("dist/**/*.ttf"), *ROOT.glob("dist/**/*.woff2")]:
        found = mend(Path(path))
        if found:
            print(found, Path(path).resolve().relative_to(ROOT))
