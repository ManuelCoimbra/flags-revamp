"""Check dist/web/ in a browser: every page looks as with the whole fonts, and fetches only the files it needs.

    python3 tests/test_web.py OUT_DIR
"""
import json, re, subprocess, sys
from html import unescape
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import emoji, web
from build import lookup_glyphs, sequence
from fontTools import unicodedata as ud
from fontTools.ttLib import TTFont

OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
text = lambda s: "".join(f"&#x{ord(c) if isinstance(c, str) else c:X};" for c in s)
cells = lambda items, size: f'<div style="font-size:{size}px;line-height:1.5">' + " ".join(
    f'<span style="display:inline-block">{text(i)}</span>' for i in items) + "</div>"

old = TTFont(ROOT / "source/BabelStoneFlags.ttf")
char = {g: c for c, g in old.getBestCmap().items()}
flags = [[char[c] for c in s] for s in lookup_glyphs(old)[1]] + [
    sequence(c) for c in json.loads((ROOT / "flags.json").read_text())]
emojis = [full for full, _ in emoji.wanted().values()]
toned = [full for full, *_ in emoji.tones().values()]
spellings = [s for s, *_ in emoji.listed()]
names = [n for group in json.loads((ROOT / "tests/names.json").read_text("utf-8")).values() for n in group]
characters = [chr(c) for c in TTFont(ROOT / "dist/FlagsRevamp.ttf", lazy=True).getBestCmap()
              if ud.category(chr(c))[0] in "LNPS" and c not in range(0x1F1E6, 0x1F200)]
marks = ["e\u0301", "\u0436\u0301", "\u03b1\u0304", "\u25cc\u093e", "\u0915\u0964", "\u0995\u0965", "1\ufe0f\u20e3 1 1"]
styles = {"regular": "", "bold": "font-weight:700", "italic": "font-style:italic",
          "bolditalic": "font-weight:700;font-style:italic"}
pages = {"flags": cells(flags, 48), "emojis": cells(emojis, 40), "tones": cells(toned, 40), "spellings": cells(spellings, 24),
         "names": cells(names, 24)}
for style, css in styles.items():
    pages[f"text-{style}"] = f'<div style="{css}">{cells(marks + names[:400] + flags[:20] + emojis[::60], 24)}</div>'
for i in range(0, len(characters), 4000):
    pages[f"characters-{i // 4000}"] = cells(characters[i:i + 4000], 24)
pages = {n: {"html": h, "compare": True} for n, h in pages.items()}

slices = web.picture_slices()
file_of = lambda c: next(n for n, chars in slices.items() if ord(c) in chars)
# What a page fetches: the files it needs, and few others. Browsers nearly always fetch the Latin file too, to measure lines with its
# space; where no sign of the text is in it, they may do without it.
expected = {
    "Hello, world 123 #*": ["latin-regular"],
    "São Tomé €5 © 2026": ["latin-regular"],
    "\U0001F1F5\U0001F1F9 Portugal": ["flags", "latin-regular"],
    text(sequence("US-OH")) + " Ohio": ["flags-regions", "latin-regular"],
    "Nice \U0001F600\u2764\ufe0f": ["emoji-pairs", "emoji-smileys", "latin-regular"],
    "Rare \U0001F920": [file_of("\U0001F920"), "latin-regular"],
    "OK \U0001F44D\U0001F3FD \U0001F525": ["emoji-hands", "latin-regular"],
    "\U0001F469\u200d\U0001F680": ["emoji-joined", "emoji-pairs", "latin-regular", "sinhala-regular"],
    "Україна": ["cyrillic-regular", "latin-regular"],
    "Ελλάδα": ["greek-regular", "latin-regular"],
    "भारत": ["devanagari-regular", "latin-regular"],
    "<b>مرحبا</b>": ["arabic-bold", "latin-bold", "latin-regular"],
    "ශ්\u200dරී ලංකාව": ["latin-regular", "sinhala-regular"],
    "\u2764\ufe0f\u200d\U0001F525": ["emoji-hands", "emoji-pairs", "latin-regular", "sinhala-regular"],
    "\U0001F3F3\ufe0f\u200d\U0001F308": ["emoji-joined", "emoji-pairs", "latin-regular", "sinhala-regular"],
    "\u00a9\ufe0f \u00a9 1\ufe0f\u20e3": ["latin-regular"],
    "\u2714\ufe0f": [file_of("\u2714"), "latin-regular"],
    "\u2600\ufe0f \U0001F33B": [file_of("\U0001F33B"), file_of("\u2600"), "latin-regular"],
    "<i>Hello</i> <i>\U0001F1F5\U0001F1F9</i> \U0001F1F5\U0001F1F9": ["flags", "latin-italic", "latin-regular"],
}
for i, html in enumerate(expected):
    pages[f"fetch-{i}"] = {"html": f"<p>{html}</p>", "compare": False}
(OUT / "pages.json").write_text(json.dumps(pages))
subprocess.run(["node", ROOT / "tests/test_web.js", OUT], check=True)
got = json.loads((OUT / "got.json").read_text())

ranges = re.search(r"latin-regular\.woff2[^}]*unicode-range: ([^;]+);", (web.OUT / "flags-revamp.css").read_text())[1].split(", ")
LATIN = {c for a, _, b in (x[2:].partition("-") for x in ranges) for c in range(int(a, 16), int(b or a, 16) + 1)}
failed = 0
for name, page in pages.items():
    if page["compare"]:
        a, b = (np.asarray(Image.open(OUT / f"{name}.{k}.png").convert("RGB")).astype(int) for k in ("whole", "web"))
        same = a.shape == b.shape
        wrong = int((abs(a - b).max(2) > 40).sum()) if same else -1
        print(f"{name}: {a.shape[1]}x{a.shape[0]}, {wrong} pixels differ" if same else f"{name}: {a.shape} {b.shape}")
        # Letters of two files, such as the first two of "Česko", lose their kerning. These pages have some.
        failed += not 0 <= wrong <= (60 if name.startswith(("names", "text")) else 0)
for i, (html, files) in enumerate(expected.items()):
    found = sorted(f.removesuffix(".woff2") for f, _ in got[f"fetch-{i}"])
    size = sum(n for _, n in got[f"fetch-{i}"]) // 1024
    latin = any(c in LATIN for c in map(ord, unescape(re.sub("<[^>]+>", "", html))))
    good = found == files or not latin and set(found) <= set(files) and all(f.startswith("latin-") for f in set(files) - set(found))
    print("ok " if good else "BAD", f"{size} KB", found, "" if found == files else f"expected {files}")
    failed += not good
total = sum(f.stat().st_size for f in web.OUT.iterdir())
print(f"{len(list(web.OUT.iterdir()))} files, {total // 1024} KB")
sys.exit(bool(failed))
