#!/usr/bin/env python3
"""Check dist/FlagsRevampTowns.ttf: every town, its number, and that it leaves other flags to other fonts."""
import json
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.colorLib.unbuilder import unbuildColrV1
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build_towns import sequence

path = ROOT / "dist/FlagsRevampTowns.ttf"
font, towns = TTFont(path), json.loads((ROOT / "towns.json").read_text())
shaper = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
order = font.getGlyphOrder()
table = font["COLR"].table
records = table.LayerRecordArray.LayerRecord
flat = {r.BaseGlyph: [(l.LayerGlyph, l.PaletteIndex) for l in records[r.FirstLayerIndex:r.FirstLayerIndex + r.NumLayers]] for r in table.BaseGlyphRecordArray.BaseGlyphRecord}
new = {n: [p["Glyph"] for p in v["Layers"]] for n, v in unbuildColrV1(table.LayerList, table.BaseGlyphList).items()}


def shape(text):
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(shaper, buffer)
    return [order[i.codepoint] for i in buffer.glyph_infos]


for code, town in towns.items():
    name = code.replace("-", "")
    assert shape(sequence(code)) == [name], (code, shape(sequence(code)))
    assert shape(sequence(code) * 2) == [name, name], code
    assert len(flat[name]) > 20, code
    assert new[name] == [g for g, _ in flat[name]], code  # both versions draw the same shapes
    assert font["glyf"][name].numberOfContours > 5, code
    assert (ROOT / "towns" / f"{code}.svg").exists() and town["description"], code
    assert len(code) == {"municipality": 7, "parish": 9}[town["kind"]], code
cmap = font.getBestCmap()
known = {c.replace("-", "").lower() for c in towns}
for code in ("PT-20", "PT-30", "PT-15", "PT-1501", "GB-ENG", "US-TX"):  # not ours: a missing glyph somewhere
    text = sequence(code)
    assert ".notdef" in shape(text), code
assert shape("\U0001F3F4") == ["flag"]
for style in ("", "-Bold", "Only"):
    other = TTFont(ROOT / f"dist/FlagsRevamp{style}.ttf")
    assert (other["hhea"].ascent, other["hhea"].descent) == (font["hhea"].ascent, font["hhea"].descent), style
print(len(towns), "towns,", len(order), "glyphs: all checks passed")
