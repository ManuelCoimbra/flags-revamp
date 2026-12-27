"""Check that text in every script is shaped exactly as in the original Noto font.

    python tests/test_text.py [Bold|Italic|BoldItalic]
"""
import json, random, re, sys
from pathlib import Path
import uharfbuzz as hb
from fontTools import unicodedata as ud
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import text_font  # noqa: E402
from build import sequence  # noqa: E402

UPEM = 2048
# Each source is rounded from 1000 units. In an outline two such roundings add up: accent and letter, or both edges.
TOLERANCE = [0] + [3] * 4 + [4] * 4  # cluster, advances and offsets, outline


def load(path):
    font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
    font.scale = (UPEM, UPEM)
    return font


def shape(font, text, script=None):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    if script:
        buf.script = script
    hb.shape(font, buf)
    out = []
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        e = font.get_glyph_extents(i.codepoint)
        out.append((i.cluster, p.x_advance, p.y_advance, p.x_offset, p.y_offset, e.x_bearing, e.y_bearing, e.width, e.height))
    return out


def valid(font, text):
    counts = []
    for flag in (hb.BufferFlags.DEFAULT, hb.BufferFlags.DO_NOT_INSERT_DOTTED_CIRCLE):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.flags = flag
        hb.shape(font, buf)
        counts.append([i.codepoint for i in buf.glyph_infos])
    return counts[0] == counts[1]


def same(a, b):
    return len(a) == len(b) and all(all(abs(p - q) <= t for p, q, t in zip(x, y, TOLERANCE)) for x, y in zip(a, b))


STYLE = sys.argv[1] if len(sys.argv) > 1 else "Regular"
new = load(ROOT / f"dist/FlagsRevamp{'' if STYLE == 'Regular' else '-' + STYLE}.ttf")
flag = "".join(map(chr, sequence("KE")))
ohio = "".join(map(chr, sequence("US-OH")))
failed = 0
rng = random.Random(1)
names = json.loads((ROOT / "tests/names.json").read_text("utf-8"))
for path in text_font.sources(STYLE):
    source = load(path)
    by_script = {}
    for cp in TTFont(path).getBestCmap():
        by_script.setdefault(ud.script(cp), []).append(chr(cp))
    main = path.stem.startswith("NotoSans-")
    scripts = [s for s in by_script if s not in ("Zyyy", "Zinh", "Zzzz") and not (main and s == "Deva") and (main or s not in ("Latn", "Grek", "Cyrl"))]
    if path.stem.startswith("NotoSansThaana-"):
        scripts = ["Thaa"]  # its Arabic digits come from Noto Sans Arabic
    for s in scripts:
        chars = sorted(by_script[s])
        if len(chars) < 15:
            continue
        samples = chars + ["".join(rng.choices(chars, k=rng.randint(2, 6))) for _ in range(1500)]
        joiners = ["\u200d"] * 4 + ["\u200c"]  # in the middle of words, where they change the shapes
        samples += ["".join(c + rng.choice(["", *joiners]) for c in rng.choices(chars, k=5)) for _ in range(500)]
        halant = [c for c in chars if ud.combining(c) == 9]
        if halant:  # consonant + virama + joiner + consonant, as in Sinhala "Sri"
            letters = [c for c in chars if ud.category(c) == "Lo"]
            samples += [a + halant[0] + j + b for a in letters for b in letters for j in ("", "\u200d", "\u200c")]
        samples += names.get(s, [])
        # A stray mark gets a dotted circle, which all scripts share here: leave such invalid text out.
        samples = [t for t in samples if valid(source, t)]
        if s == "Knda":  # known difference: a joiner before anything but a consonant, which is not a spelling
            samples = [t for t in samples if not re.search("\u200d[^\u0c95-\u0cb9\u0cde]", t)]
        bad = [t for t in samples if not same(shape(source, t), shape(new, t))]
        # Flags work in the middle of a run of this script.
        for f in (flag, ohio):
            alone = shape(new, f)
            assert len(alone) == 1
            mixed = shape(new, chars[0] + f + chars[0], s)
            if not any(g[5:] == alone[0][5:] for g in mixed):
                bad.append(f"flag in {s}")
        real = [t for t in bad if t in names.get(s, []) or len(t) == 1 or t.startswith("flag")]
        print(f"{s} {path.stem}: {len(samples)} strings, {len(bad)} differ", real[:5], [ascii(b) for b in bad[:2]])
        failed += len(bad)
sys.exit(bool(failed))
