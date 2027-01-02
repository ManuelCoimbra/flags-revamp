#!/usr/bin/env python3
"""Write dist/FlagsRevampScripts.ttf: the writing systems that Flags Revamp has no room for, from living ones such as Javanese
and Syriac to those of old, such as Egyptian hieroglyphs and runes.

A font holds 65,535 glyphs, and Flags Revamp is full. The sources are in source/noto-more/. Two are not among them: SignWriting needs
37,886 glyphs, a font of its own, and the rules of Duployan shorthand are as large as those of all others together. Chinese, Japanese and Korean need several, too.
"""
import tempfile
from multiprocessing import Pool
from pathlib import Path

from fontTools import merge, subset
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables

import text_font
from build import FAMILY, ROOT, VERSION

SOURCE = ROOT / "source/noto-more"
OUT = ROOT / "dist/FlagsRevampScripts.ttf"
# The basic letters, digits and signs, so that a text in another script can have them
BASIC = {*range(0x20, 0x7F), *range(0xA0, 0x250), *range(0x2010, 0x2028), *range(0x2030, 0x205F), 0x20AC, 0x25CC}
BRAILLE = set(range(0x2800, 0x2900))


def sources():
    """Noto Sans first: it wins shared characters."""
    return [text_font.NOTO / "NotoSans-Regular.ttf", *sorted(SOURCE.glob("*.ttf"))]


def part(i, path, out):
    text_font.prepare(path, out, i == 0, BASIC if i == 0 else BRAILLE if "Symbols2" in path.name else None)
    text_font.name_joiners(out)
    return out


def long(lookup, tag):
    """Give a lookup's subtables 32-bit offsets."""
    kind = {"GSUB": 7, "GPOS": 9}[tag]
    if lookup.SubTable[0].__class__.LookupType == kind:
        return
    wrapped = []
    for sub in lookup.SubTable:
        ext = otTables.lookupTypes[tag][kind]()
        ext.Format, ext.ExtSubTable = 1, sub
        wrapped.append(ext)
    lookup.SubTable, lookup.LookupType = wrapped, kind


def main():
    with tempfile.TemporaryDirectory() as tmp:
        with Pool() as pool:
            parts = pool.starmap(part, [(i, path, f"{tmp}/{i:03}.ttf") for i, path in enumerate(sources())])
        font = merge.Merger().merge(parts)
        text_font.unify_joiners(font)
        sub = subset.Subsetter(text_font.OPTIONS)
        sub.populate(unicodes=font.getBestCmap())
        sub.subset(font)
    for tag in ("GSUB", "GPOS"):  # far offsets from the start; finding out which need them takes many attempts
        for lookup in font[tag].table.LookupList.Lookup:
            long(lookup, tag)
    main = TTFont(sources()[0])
    scale = text_font.UPEM / main["head"].unitsPerEm
    up, down = round(main["hhea"].ascent * scale), round(main["hhea"].descent * scale)
    os2, hhea = font["OS/2"], font["hhea"]
    hhea.ascent, hhea.descent, hhea.lineGap = os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = up, down, 0
    os2.usWinAscent, os2.usWinDescent = max(up, font["head"].yMax), max(-down, -font["head"].yMin)
    os2.version = max(os2.version, 4)
    os2.fsSelection = os2.fsSelection & ~0b1100001 | 1 << 6 | 1 << 7
    os2.recalcUnicodeRanges(font)
    family = FAMILY + " Scripts"
    keep = {13: main["name"].getDebugName(13), 14: main["name"].getDebugName(14),
            0: "Copyright 2022 The Noto Project Authors (https://github.com/notofonts)", 1: family, 2: "Regular",
            3: f"{family}:{VERSION}", 4: family, 5: f"Version {VERSION}", 6: family.replace(" ", ""),
            10: "The writing systems that Flags Revamp has no room for, merged from the Noto fonts."}
    font["name"].names = []
    for number, text in sorted(keep.items()):
        font["name"].setName(text, number, 3, 1, 0x409)
    font["head"].fontRevision = float(VERSION)
    font["head"].macStyle = 0
    font.recalcTimestamp = False
    font.cfg["fontTools.ttLib.tables.otBase:USE_HARFBUZZ_REPACKER"] = False  # with so many rules it takes longer than all the rest
    font.save(OUT)
    print(OUT.name, OUT.stat().st_size, len(font.getGlyphOrder()), "glyphs", len(font.getBestCmap()), "characters")
    font.flavor = "woff2"
    font.save(OUT.with_suffix(".woff2"))
    print(OUT.with_suffix(".woff2").stat().st_size)


if __name__ == "__main__":
    main()
