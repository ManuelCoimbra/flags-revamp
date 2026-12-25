"""Report how far each glyph is from its source SVG (mean channel difference, 0-255)."""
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
    d = abs(a - b)[8:92, 8:int(widths[c]) - 8]
    res.append((d.mean(), c))
res.sort(reverse=True)
print(" ".join(f"{c}:{d:.1f}" for d, c in res))
bad = [c for d, c in res if d > float(sys.argv[2] if len(sys.argv) > 2 else 31)]
print("over limit:", bad)
sys.exit(bool(bad))
