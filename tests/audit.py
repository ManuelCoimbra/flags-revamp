"""Compare every flag's shapes with its source at 1080 pixels high, and picture the worst place of each.

    python3 tests/audit.py OUT_DIR [CODE ...]

Fails on any flag not listed in KNOWN whose worst place is over the limit. OUT_DIR/sheet.png shows source and result
side by side for the 40 worst: look at it, because a small wrong shape can score like many thin lines.
"""
import json, subprocess, sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build

OUT = Path(sys.argv[1]).resolve()
LIMIT, BLOCK, CUT = 15, 8, 220
KNOWN = {"NI": 40, "FK": 26}  # waves and rigging about as thin as the font's grid


def convert(code):
    width, layers = build.convert(ROOT / f"flags/{code}.svg")
    paths = "".join(f'<path d="{d}" fill="rgb{c[:3]}" fill-opacity="{c[3] / 255}"/>' for c, _, d in layers)
    (OUT / f"{code}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{build.SIDE} {-build.TOP} {width} {build.HEIGHT}" '
        f'width="{width}" height="{build.HEIGHT}"><g transform="scale(1 -1)">{paths}</g></svg>')
    return code, width


def score(code):
    a, b = (np.asarray(Image.open(OUT / f"{code}.{k}.png").convert("RGB")).astype(np.float32) for k in "ab")
    h, w = a.shape[0] // BLOCK, a.shape[1] // BLOCK
    blocks = lambda x: x[:h * BLOCK, :w * BLOCK].reshape(h, BLOCK, w, BLOCK, 3).mean((1, 3))
    d = abs(blocks(a) - blocks(b)).max(2)
    d[[0, -1]] = d[:, [0, -1]] = 0  # the flag's own edge
    near = np.pad(d, 2)
    near = sum(near[i:i + h, j:j + w] for i in range(5) for j in range(5)) / 25
    y, x = np.unravel_index(near.argmax(), near.shape)
    return float(near.max()), code, int(x * BLOCK), int(y * BLOCK)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    codes = sys.argv[2:] or sorted(p.stem for p in (ROOT / "flags").glob("*.svg"))
    with Pool() as pool:
        (OUT / "w.json").write_text(json.dumps(dict(pool.imap_unordered(convert, codes, 1))))
        subprocess.run(["node", ROOT / "tests/audit.js", OUT], check=True)
        results = sorted(pool.map(score, codes), reverse=True)
    sheet = Image.new("RGB", (1800, 2400), "#444")
    draw = ImageDraw.Draw(sheet)
    for i, (value, code, x, y) in enumerate(results[:40]):
        left, top = i % 4 * 450, i // 4 * 240
        for k, kind in enumerate("ab"):
            box = (x - CUT // 2, y - CUT // 2, x + CUT // 2, y + CUT // 2)
            sheet.paste(Image.open(OUT / f"{code}.{kind}.png").convert("RGB").crop(box), (left + k * 222, top + 16))
        draw.text((left + 4, top + 2), f"{code} {value:.0f}", fill="white")
    sheet.save(OUT / "sheet.png")
    print(" ".join(f"{c}:{v:.1f}" for v, c, _, _ in results[:40]))
    over = [c for v, c, _, _ in results if v > KNOWN.get(c, LIMIT)]
    print(f"{len(results)} flags, over the limit: {over}")
    sys.exit(bool(over))
