#!/usr/bin/env python3
"""Check the two fonts of towns and the font of further regions: every town, its code, and that they leave other flags to other fonts."""
import json
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.colorLib.unbuilder import unbuildColrV1
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build_towns import PARISHES, parish_family, sequence



def check(name, listed, folder, kinds, strangers, lengths, simple=False, only=lambda code: True):
    path, towns = ROOT / f"dist/{name}.ttf", {c: t for c, t in json.loads((ROOT / listed).read_text()).items() if only(c)}
    font = TTFont(path)
    shaper = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
    order = font.getGlyphOrder()
    table = font["COLR"].table
    records = table.LayerRecordArray.LayerRecord
    flat = {r.BaseGlyph: [(l.LayerGlyph, l.PaletteIndex) for l in records[r.FirstLayerIndex:r.FirstLayerIndex + r.NumLayers]] for r in table.BaseGlyphRecordArray.BaseGlyphRecord}
    new = {n: [p["Glyph"] for p in v.get("Layers", [v])] for n, v in unbuildColrV1(table.LayerList, table.BaseGlyphList).items()}  # a flag of one colour has no list of layers

    def shape(text):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(shaper, buffer)
        return [order[i.codepoint] for i in buffer.glyph_infos]

    for code, town in towns.items():
        glyph = code.replace("-", "")
        if isinstance(town, dict) and town.get("map_only"):
            assert glyph not in order, f"{code} is for the map alone"
            continue
        assert shape(sequence(code)) == [glyph], (code, shape(sequence(code)))
        assert shape(sequence(code) * 2) == [glyph, glyph], code
        assert len(flat[glyph]) > (0 if simple else 20), code
        assert new[glyph] == [g for g, _ in flat[glyph]], code  # both versions draw the same shapes
        assert font["glyf"][glyph].numberOfContours > (0 if simple else 5), code
        assert (ROOT / folder / f"{code}.svg").exists(), code
        if simple:  # drawn here after a law, or a picture that is free for all; the UK Flag Registry calls its pictures free to reuse
            assert town.get("drawing") == "ours" and town["description"] or town["licence"] in ("Public domain", "CC0") and town["source"].startswith(("https://upload.wikimedia.org/", "https://commons.wikimedia.org/wiki/File:") if "commons" in town else "https://") or town["licence"] == "Free to reuse" and town["source"].startswith("https://flaginstitute.org/flags/"), code
            continue
        assert town["description"], code
        assert town["kind"] in kinds and len(code) == lengths.get(town["kind"], 7), code
    for code in strangers:  # not in this font: a missing glyph somewhere
        assert ".notdef" in shape(sequence(code)), code
    assert shape("\U0001F3F4") == ["flag"]
    for style in ("", "-Bold", "Only"):
        other = TTFont(ROOT / f"dist/FlagsRevamp{style}.ttf")
        assert (other["hhea"].ascent, other["hhea"].descent) == (font["hhea"].ascent, font["hhea"].descent), style
    print(name, len(towns), "towns,", len(order), "glyphs: all checks passed")


check("FlagsRevampTowns", "towns.json", "towns", {"municipality"}, ("PT-151103", "PT-20", "PT-30", "PT-15", "PT-1599", "GB-ENG", "US-TX", "AO-NLIS"), {})
parishes = sorted(json.loads((ROOT / "parishes.json").read_text()))
fonts = {parish_family(c): c for c in parishes}  # and one of its parishes
assert sorted(d for some in PARISHES.values() for d in some) == sorted({p.stem[3:5] for p in (ROOT / "towns").glob("PT-*.svg")}), "every district is in one font"
assert {p.stem for p in (ROOT / "dist").glob("FlagsRevampParishes*.ttf")} == {n.replace(" ", "") for n in fonts}
for family in fonts:
    others = tuple(c for name, c in fonts.items() if name != family)
    check(family.replace(" ", ""), "parishes.json", "parishes", {"parish"}, ("PT-1511", "PT-15", "PT-151199", "GB-ENG", *others), {"parish": 9}, only=lambda c: parish_family(c) == family)
check("FlagsRevampOverseasTowns", "overseas.json", "towns-overseas", {"city", "town", "village", "territory"}, ("AO-LUA", "AO-ZZZZ", "MZ-L", "MZ", "PT-1512", "GB-ENG"), {"city": 7})
check("FlagsRevampRegions", "regions.json", "regions", None, ("NL-FR", "IT-25", "IT", "NL", "GB-ENG", "PT-1512"), {}, simple=True)
