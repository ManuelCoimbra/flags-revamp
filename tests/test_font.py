"""Check sequences, fallbacks, naming, and that the original font's glyphs are untouched."""
import json, sys
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build import lookup_glyphs, sequence, pua  # noqa: E402

flags = json.loads((ROOT / "flags.json").read_text())
old, new = TTFont(ROOT / "source/BabelStoneFlags.ttf"), TTFont(ROOT / "dist/FlagsRevamp.ttf")
face = hb.Face(hb.Blob.from_file_path(str(ROOT / "dist/FlagsRevamp.ttf")))
hbfont = hb.Font(face)


def shape(text, font=hbfont):
    buf = hb.Buffer(); buf.add_codepoints(text); buf.guess_segment_properties()
    hb.shape(font, buf)
    return [i.codepoint for i in buf.glyph_infos]


# 1. Every added sequence gives one glyph, in colour, of the right width, in all tables.
svg = {d.startGlyphID: d.data for d in new["SVG "].docList}
seen = {}
for code in flags:
    gids = shape(sequence(code))
    assert len(gids) == 1, (code, gids)
    name = new.getGlyphName(gids[0])
    layers = new["COLR"].ColorLayers[name]
    assert layers and svg[gids[0]].count("<path") == len(layers), code
    assert all(l.colorID < len(new["CPAL"].palettes[0]) for l in layers), code
    assert all(new["hmtx"][l.name][0] == new["hmtx"][name][0] or flags[code].get("same_as") for l in layers), code
    assert new["glyf"][name].numberOfContours >= 8, code
    seen[code] = name
assert shape(sequence("KE") + sequence("US-OH") + sequence("UG")) == [new.getGlyphID(seen[c]) for c in ("KE", "US-OH", "UG")]

# 2. All ISO 3166-1 codes and the other emoji regions are now covered.
iso = set((ROOT / "tests/regions.txt").read_text().split())
assert len(iso) == 259
missing = [c for c in iso if len(shape(sequence(c))) != 1]
assert not missing, missing

# 3. What the original font had is unchanged.
before, after = lookup_glyphs(old)[1], lookup_glyphs(new)[1]
order_old, order_new = old.getGlyphOrder(), new.getGlyphOrder()
assert order_new[:len(order_old)] == order_old
assert all(after[k] == v for k, v in before.items())
def outline(font, g):  # saving corrects rounding in the stored bounding boxes, so compare the points
    points, ends, on_curve = font["glyf"][g].getCoordinates(font["glyf"])
    return list(points), list(ends), [f & 1 for f in on_curve]


for g in order_old:
    assert outline(old, g) == outline(new, g) and old["hmtx"][g] == new["hmtx"][g], g
pairs = lambda f, g: [(l.name, l.colorID) for l in f["COLR"].ColorLayers[g]]
assert all(pairs(old, g) == pairs(new, g) for g in old["COLR"].ColorLayers)
assert new["CPAL"].palettes[0][:len(old["CPAL"].palettes[0])] == old["CPAL"].palettes[0]
oldsvg = {d.startGlyphID: d.data for d in old["SVG "].docList}
assert all(svg[k] == v for k, v in oldsvg.items())

# 4. Private Use Area edition.
p_old, p_new = (TTFont(ROOT / p) for p in ("source/BabelStoneFlagsPUA.ttf", "dist/FlagsRevampPUA.ttf"))
assert all(p_new.getBestCmap()[k] == v for k, v in p_old.getBestCmap().items())
listed = {l.split("\t")[2]: int(l.split("\t")[0].lstrip("\ufeff")[2:], 16)
          for l in (ROOT / "dist/PUA_Mappings.txt").read_text("utf-8").splitlines() if "U+" in l}
for code, f in flags.items():
    if not f.get("same_glyph"):
        g = p_new.getBestCmap()[listed[code.replace("-", "_")]]
        assert p_new["COLR"].ColorLayers[g], code

# 5. The licence reserves the name "BabelStone".
for f in [new, p_new, TTFont(ROOT / "dist/FlagsRevamp.woff2")]:
    for r in f["name"].names:
        assert r.nameID not in (1, 4, 6, 16) or "babelstone" not in str(r).lower()
print(f"ok: {len(flags)} added, {len(before)} original sequences unchanged, {len(order_new)} glyphs")
