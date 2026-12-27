"""Check sequences, fallbacks, naming, and that the original font's glyphs are untouched, but for the redrawn flags."""
import json, sys
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import colr  # noqa: E402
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
drawn = colr.layers(new)[0]
assert not any(d.startswith("\ufeff") for d in svg.values()), "Pango and Cairo show nothing of a line with such a glyph"
seen = {}
for code in flags:
    gids = shape(sequence(code))
    assert len(gids) == 1, (code, gids)
    name = new.getGlyphName(gids[0])
    layers = drawn[name]
    assert layers and svg[gids[0]].count("<path") == len(layers), code
    assert all(l.colorID < len(new["CPAL"].palettes[0]) for l in layers), code
    assert all(new["hmtx"][l.name][0] == new["hmtx"][name][0] or flags[code].get("same_as") for l in layers), code
    assert new["glyf"][name].numberOfContours >= 8 or flags[code].get("redrawn"), code  # section 3 checks those
    seen[code] = name
assert shape(sequence("KE") + sequence("US-OH") + sequence("UG")) == [new.getGlyphID(seen[c]) for c in ("KE", "US-OH", "UG")]

# 2. All ISO 3166-1 codes and the other emoji regions are now covered.
iso = set((ROOT / "tests/regions.txt").read_text().split())
assert len(iso) == 259
missing = [c for c in iso if len(shape(sequence(c))) != 1]
assert not missing, missing

# 3. The original font's flags and symbols are unchanged. (Its ASCII gave way to Noto Sans.)
before = lookup_glyphs(old)[1]
char = {g: cp for cp, g in old.getBestCmap().items()}
order_old, order_new = old.getGlyphOrder(), new.getGlyphOrder()
redrawn = {before[tuple(old.getBestCmap()[c] for c in sequence(k))] for k, f in flags.items() if f.get("redrawn")}
assert len(redrawn) == sum(1 for f in flags.values() if f.get("redrawn"))


def outline(font, g):  # saving corrects rounding in the stored bounding boxes, so compare the points
    points, ends, on_curve = font["glyf"][g].getCoordinates(font["glyf"])
    return list(points), list(ends), [f & 1 for f in on_curve], font["hmtx"][g]


# By glyph number: the fonts store no glyph names. Flags that were redrawn in another width have a new waving flag, too.
wider = []
used = {l.name for g, found in old["COLR"].ColorLayers.items() if g not in redrawn for l in found} | set(char)
parts = {l.name for g in redrawn for l in old["COLR"].ColorLayers[g]} - used  # these glyphs have new shapes
# Characters that Noto's took the place of can have new shapes, too: no text leads to them, and no flag is made of them.
new_chars = new.getBestCmap()
replaced = {g for g in char if g not in old["COLR"].ColorLayers and g not in {l.name for v in old["COLR"].ColorLayers.values() for l in v}
            and all(order_old.index(g) != new.getGlyphID(new_chars[c]) for c, name in old.getBestCmap().items() if name == g)}
assert all(cp < 0x2600 or 0xFE00 <= cp <= 0xFE0F for cp, g in old.getBestCmap().items() if g in replaced)
for i, g in enumerate(order_old):
    if g not in parts and g not in replaced and outline(old, g) != outline(new, order_new[i]):
        assert g in redrawn, g
        wider.append(g)
assert len(wider) == 3, wider  # Argentina, Arizona and Northern Ireland
layers = lambda f, found: [(f.getGlyphID(l.name), l.colorID) for l in found]
assert all(layers(old, old["COLR"].ColorLayers[g]) == layers(new, drawn[order_new[old.getGlyphID(g)]]) for g in old["COLR"].ColorLayers if g not in redrawn)
assert all(layers(old, old["COLR"].ColorLayers[g]) != layers(new, drawn[order_new[old.getGlyphID(g)]]) for g in redrawn)
assert new["CPAL"].palettes[0][:len(old["CPAL"].palettes[0])] == old["CPAL"].palettes[0]
oldsvg = {d.startGlyphID: d.data for d in old["SVG "].docList}
assert all(svg[k] == v.lstrip("\ufeff") for k, v in oldsvg.items() if order_old[k] not in redrawn)  # Pango cannot read what begins with this

# 4. Private Use Area edition.
p_old, p_new = (TTFont(ROOT / p) for p in ("source/BabelStoneFlagsPUA.ttf", "dist/FlagsRevampPUA.ttf"))
text_chars = lambda cp: cp < 0x2600 or 0xFE00 <= cp <= 0xFE0F
assert all(p_new.getGlyphID(p_new.getBestCmap()[k]) == p_old.getGlyphID(v)
           for k, v in p_old.getBestCmap().items() if not text_chars(k))
assert set(p_old.getBestCmap()) <= set(p_new.getBestCmap())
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
print(f"ok: {len(flags) - len(redrawn)} added, {len(redrawn)} redrawn, {len(before)} original sequences unchanged, {len(order_new)} glyphs")
