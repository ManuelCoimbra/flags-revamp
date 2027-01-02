#!/usr/bin/env python3
"""Write dist/regions.js, the home page's list of the region flags that are in Flags Revamp Regions: code and name."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
regions = json.loads((ROOT / "regions.json").read_text(encoding="utf-8"))
pairs = [[code, regions[code]["name"]] for code in sorted(regions) if not regions[code].get("map_only")]  # one is for the timeline of the map alone
(ROOT / "dist" / "regions.js").write_text("const MORE = " + json.dumps(pairs, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
print(len(pairs), "regions")
