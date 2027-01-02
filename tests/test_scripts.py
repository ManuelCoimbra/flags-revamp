"""Check that each writing system of Flags Revamp Scripts is shaped as in its Noto font, and that the font is complete.

    python tests/test_scripts.py [PART/PARTS]
"""
import random
import sys
from pathlib import Path

from fontTools import unicodedata as ud
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]
import more_fonts  # noqa: E402
from shaping import load, same, shape, valid  # noqa: E402

part, parts = map(int, sys.argv[1].split("/")) if len(sys.argv) > 1 else (1, 1)
path = more_fonts.OUT
font, has = load(path), TTFont(path).getBestCmap()
assert len(TTFont(path).getGlyphOrder()) < 65535 and path.stat().st_size < 32 << 20
failed, seen = 0, set()
for n, source_path in enumerate(more_fonts.sources()[1:]):
    source, by_script = load(source_path), {}
    for cp in TTFont(source_path).getBestCmap():
        by_script.setdefault(ud.script(cp), []).append(chr(cp))
    if "Symbols2" in source_path.name:
        by_script = {"Brai": by_script["Brai"]}
    scripts = {s: sorted(chars) for s, chars in by_script.items() if s not in ("Zyyy", "Zinh", "Zzzz", "Latn", "Grek", "Cyrl", "Arab")}
    for s, chars in scripts.items():
        if s in seen or len(chars) < 8 and len(scripts) > 1:  # a few signs borrowed from another script, or a second font for the same
            continue
        seen.add(s)
        lost = [c for c in chars if ord(c) not in has]
        assert not lost, (s, lost[:5])
        if n % parts != part - 1:
            continue
        rng = random.Random(1)
        samples = chars[:3000] + ["".join(rng.choices(chars, k=rng.randint(2, 6))) for _ in range(600)]
        samples = [t for t in samples if valid(source, t) and valid(font, t)]  # a stray mark gets a dotted circle where a font has one
        bad = [t for t in samples if not same(shape(source, t), shape(font, t))]
        if bad:
            print(f"{s} {source_path.stem}: {len(samples)} strings, {len(bad)} differ", [ascii(t) for t in bad[:3]])
        failed += len(bad)
assert len(seen) > 110, len(seen)
text = "The quick brown fox, 0123456789 (\u00e1\u00e7\u00f5) \u201cSim\u201d"
assert same(shape(load(more_fonts.sources()[0]), text), shape(font, text))
print(len(seen), "writing systems,", failed, "differ")
sys.exit(bool(failed))
