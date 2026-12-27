"""Report how far each glyph is from its source SVG (largest channel difference, 0-255).

Both are averaged over blocks of 8 pixels first, so that thin edges between pixels do not count,
and wrong or missing areas do."""
import json, sys
import numpy as np
from PIL import Image
out = sys.argv[1]
drawn, widths = json.load(open(out + "/drawn.json"))
res = []
for i, c in enumerate(drawn):
    n, k = divmod(i, 60)
    x, y = k % 6 * 256, k // 6 * 120
    a, b = (np.asarray(Image.open(f"{out}/{m}{n}.png").convert("RGB"), float)[y:y + 100, x:x + 250] for m in ("font", "svg"))
    d = (a - b)[8:88, 8:8 + (int(widths[c]) - 16) // 8 * 8]
    blocks = d.reshape(10, 8, -1, 8, 3).mean(axis=(1, 3))
    res.append((abs(blocks).max(), c))
res.sort(reverse=True)
print(" ".join(f"{c}:{d:.1f}" for d, c in res))
bad = [c for d, c in res if d > float(sys.argv[2] if len(sys.argv) > 2 else 60)]
print("over limit:", bad)
sys.exit(bool(bad))
