"""Compare every emoji as a browser draws it with the picture it was traced from.

    python3 tests/audit_emoji.py OUT_DIR

Fetches the pictures that are not there yet. Fails if one is over the limit. OUT_DIR/worst.png shows both, side by side, for the 60 worst: look at it, and at the
sheets OUT_DIR/b*.png, which have all of them.
"""
import json, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import emoji
import trace_emojis

OUT = Path(sys.argv[1]).resolve()
CELL, COLUMNS, PAGE, BLOCK = 240, 10, 60, 6
LIMIT = 37  # with 18 colours for each, some difference is certain: this only catches what got worse

OUT.mkdir(parents=True, exist_ok=True)
every = emoji.wanted() | emoji.tones()
wanted = [("".join(map(chr, full)), name) for full, name, *_ in every.values()]
em = 2048
(OUT / "emojis.json").write_text(json.dumps(
    {"cell": CELL, "columns": COLUMNS, "page": PAGE, "list": [t for t, _ in wanted],
     "pictures": [str(trace_emojis.picture(s)) for s in every],
     "size": emoji.SIZE / em, "left": emoji.LEFT / em, "top": (emoji.SIZE + emoji.BOTTOM) / em}))
subprocess.run(["node", ROOT / "tests/audit_emoji.js", OUT], check=True)
results = []
for page in range(-(-len(wanted) // PAGE)):
    sheets = [Image.open(OUT / f"{k}{page}.png").convert("RGB") for k in "ab"]
    a, b = (np.asarray(s).astype(np.float32) for s in sheets)
    for i, (_, name) in enumerate(wanted[page * PAGE:(page + 1) * PAGE]):
        x, y = i % COLUMNS * CELL, i // COLUMNS * CELL
        n = CELL // BLOCK
        blocks = lambda s: s[y:y + CELL, x:x + CELL].reshape(n, BLOCK, n, BLOCK, 3).mean((1, 3))
        assert blocks(a).std() > 1, f"{name} is empty in the source"
        d = np.pad(abs(blocks(a) - blocks(b)).max(2), 1)
        near = sum(d[r:r + n, c:c + n] for r in range(3) for c in range(3)) / 9
        results.append((float(near.max()), name, [s.crop((x, y, x + CELL, y + CELL)) for s in sheets]))
results.sort(key=lambda r: -r[0])
worst = Image.new("RGB", (6 * 330, 10 * 180), "#444")
draw = ImageDraw.Draw(worst)
for i, (value, name, pair) in enumerate(results[:60]):
    left, top = i % 6 * 330, i // 6 * 180
    for k, picture in enumerate(pair):
        worst.paste(picture.resize((162, 162)), (left + k * 163, top + 14))
    draw.text((left + 2, top + 1), f"{value:.0f} {name}"[:52], fill="white")
worst.save(OUT / "worst.png")
print(" | ".join(f"{n}: {v:.1f}" for v, n, _ in results[:20]))
over = [n for v, n, _ in results if v > LIMIT]
print(f"{len(results)} emojis, over the limit: {over}")
sys.exit(bool(over))
