"""Check that every emoji gives its own colour glyph, in any script and spelling, and that flags still work."""
import sys
import zipfile
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import colr as tables  # noqa: E402
import emoji  # noqa: E402
from build import lookup_glyphs  # noqa: E402

path = ROOT / "dist" / (sys.argv[1] if len(sys.argv) > 1 else "FlagsRevamp.ttf")  # or the file of another style
font = TTFont(path)
hbfont, order = hb.Font(hb.Face(hb.Blob.from_file_path(str(path)))), font.getGlyphOrder()
(colr, new), cmap = tables.layers(font), font.getBestCmap()


def shape(text, script=None):
    buf = hb.Buffer(); buf.add_codepoints(list(text)); buf.guess_segment_properties()
    if script:
        buf.script = script
    buf.flags |= hb.BufferFlags.REMOVE_DEFAULT_IGNORABLES
    hb.shape(hbfont, buf)
    return [order[i.codepoint] for i in buf.glyph_infos]


wanted, tones, bad, glyph_of = emoji.wanted(), emoji.tones(), [], {}
for sequence, (full, name, *_) in (wanted | tones).items():
    glyph_of[sequence] = shape(full)
    if len(glyph_of[sequence]) != 1 or glyph_of[sequence][0] not in colr:
        bad.append((name, glyph_of[sequence]))
assert not bad, bad[:20]

# Different emojis look different, except where the source has one picture for two.
drawing = zipfile.ZipFile(emoji.COLOUR)
look = lambda g: tuple((l.name, l.colorID) for l in colr[g])
ours, theirs = {}, {}
for sequence, (full, name) in wanted.items():
    ours.setdefault(look(glyph_of[sequence][0]), set()).add(name)
    theirs.setdefault(drawing.read(emoji.file_name(sequence) + ".svg"), set()).add(name)
same = [v for v in theirs.values() if len(v) > 1]
assert [v for v in ours.values() if len(v) > 1] == same, (ours, same)
print("one picture:", *(" = ".join(sorted(v)) for v in same), sep="\n  ")

# A skin tone is the same shapes in other colours, and software that knows only COLR version 0 shows it, or yellow.
old_layers = font["COLR"]._decompileColorLayersV0(font["COLR"].table)
kept = {}
for sequence, (_, name, yellow) in tones.items():
    (g,), (y,) = glyph_of[sequence], glyph_of[yellow]
    assert [l.name for l in colr[g]] == [l.name for l in colr[y]] and look(g) != look(y), name
    assert [(l.name, l.colorID) for l in old_layers[g]] == list(look(y if g in new else g)), name
    kept.setdefault(look(g), set()).add(sequence)
double = [v for v in kept.values() if len(v) > 1 and (0x1F3C2, emoji.TONES[0]) not in v]  # the snowboarder shows no skin
assert not double, [[tones[s][1] for s in v] for v in double]

# Every spelling in Unicode's list, alone and next to each other.
text_first = {s[0] for s, (full, _) in wanted.items() if len(s) == 1 and len(full) == 2 and cmap[s[0]] not in colr}
count = 0
for sequence, status, group, name in emoji.listed():
    bare = emoji.bare(sequence)
    if bare not in tones:
        bare = emoji.PAIRS.get(bare, bare)
    if bare not in glyph_of:
        assert group == "Flags", name
        continue
    count += 1
    got = shape(sequence)
    if len(sequence) == 1 and sequence[0] in text_first:
        assert len(got) == 1 and got[0] not in colr, (name, got)
        continue
    assert got == glyph_of[bare], (name, sequence, got)
    for script in ("Latn", "Arab", "Deva", "Khmr", "Tibt", "Hang"):
        assert sorted(shape((*sequence, *sequence), script)) == glyph_of[bare] * 2, (name, script)
assert len(shape(map(ord, "0123456789#*"))) == 12 and not {*shape(map(ord, "0123456789#*"))} & set(colr)

# The original's flag sequences still give the original's glyphs.
old = TTFont(ROOT / "source/BabelStoneFlags.ttf")
char = {g: c for c, g in old.getBestCmap().items()}
sequences = lookup_glyphs(old)[1]
for seq, g in sequences.items():
    text = [char[c] for c in seq]
    full = [x for c in text for x in ((c, 0xFE0F) if c in (0x1F3F3, 0x2620, 0x26A7) else (c,))]
    assert shape(text) == shape(full) == [order[old.getGlyphID(g)]], text
print(f"ok: {len(wanted)} emojis, {len(tones)} with skin tones ({len(new)} in COLR version 1), {count} spellings, {len(sequences)} original sequences, {len(order)} glyphs; "
      f"text unless asked: {''.join(map(chr, sorted(text_first)))}")
