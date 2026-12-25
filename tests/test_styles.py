"""Check that the styles form one family, and that they differ in text only."""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import colr  # noqa: E402
from build import STYLES  # noqa: E402

fonts = {s: TTFont(ROOT / f"dist/FlagsRevamp{'' if s == 'Regular' else '-' + s}.ttf") for s in STYLES}
regular = fonts["Regular"]


def outline(font, name):
    points, ends, on_curve = font["glyf"][name].getCoordinates(font["glyf"])
    return list(points), list(ends), [f & 1 for f in on_curve], font["hmtx"][name][0]


def stored(font, name):
    """The glyph as in the file: much faster than reading its points, and equal for equal glyphs."""
    glyph = font["glyf"].glyphs[name]
    if glyph.isComposite():  # made of another glyph, which has another number in each style
        glyph = font["glyf"][name]
        return [(c.x, c.y, stored(font, c.glyphName)) for c in glyph.components], font["hmtx"][name]
    return getattr(glyph, "data", None) or outline(font, name), font["hmtx"][name]


def pictures(font):
    """Every colour picture, in glyph order: the same in all styles."""
    drawn, order = colr.layers(font)[0], font.getGlyphOrder()
    for name in order:
        if name in drawn:
            yield stored(font, name), [(l.colorID, stored(font, l.name)) for l in drawn[name]]


for style, font in fonts.items():
    bold, italic = "Bold" in style, "Italic" in style
    name, os2 = font["name"], font["OS/2"]
    assert (name.getDebugName(1), name.getDebugName(2).replace(" ", "")) == ("Flags Revamp", style)
    assert os2.usWeightClass == (700 if bold else 400)
    assert (bool(os2.fsSelection & 32), bool(os2.fsSelection & 1), bool(os2.fsSelection & 64)) == (
        bold, italic, style == "Regular")
    assert font["head"].macStyle == bold + 2 * italic
    assert (font["post"].italicAngle < 0) == italic
    assert [getattr(font["hhea"], k) for k in ("ascent", "descent", "lineGap")] == [
        getattr(regular["hhea"], k) for k in ("ascent", "descent", "lineGap")], "lines would jump"
    lost = set(regular.getBestCmap()) ^ set(font.getBestCmap())
    assert len({f["name"].getDebugName(i) for f in fonts.values() for i in (4, 6)}) == 2 * len(fonts)
    print(style, len(font.getGlyphOrder()), "glyphs; characters not in both this and Regular:",
          [f"{c:04X}" for c in sorted(lost)])
    assert not lost
    if style != "Regular":
        for x, y in zip(pictures(regular), pictures(font), strict=True):
            assert x == y
        differ = [c for c in "aZ5\u0416\u03a9" if outline(font, font.getBestCmap()[ord(c)]) == outline(
            regular, regular.getBestCmap()[ord(c)])]
        assert not differ, differ
print("ok")
