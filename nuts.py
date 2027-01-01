#!/usr/bin/env python3
"""The NUTS I, II and III regions of Portugal for the map: dist/atlas/nuts.js.

    python nuts.py FOLDER

FOLDER has nuts1.geojson, nuts2.geojson and nuts3.geojson in longitude and latitude, made from the
CAOP 2025 of the Direção-Geral do Território (CC BY 4.0). Borders are simplified to about 200 m,
together, so that neighbours still meet; islets too small to see are left out."""
import json, sys
from pathlib import Path
import shapely

out = {}
for level in (1, 2, 3):
    features = json.loads(Path(sys.argv[1], f"nuts{level}.geojson").read_text("utf-8"))["features"]
    shapes = shapely.coverage_simplify([shapely.from_geojson(json.dumps(f["geometry"])) for f in features], .002)
    out[level] = []
    for f, shape in zip(features, shapes):
        polygons = [p for p in getattr(shape, "geoms", [shape]) if p.area > 2e-5]
        rings = [[[round(x, 4), round(y, 4)] for x, y in p.exterior.coords[:-1]] for p in sorted(polygons, key=lambda p: -p.area)]
        out[level].append([f["properties"]["codigo"], f["properties"][f"nuts{level}"], rings])
Path(__file__).with_name("dist").joinpath("atlas", "nuts.js").write_text(
    "// NUTS of Portugal. CAOP 2025 © Direção-Geral do Território, CC BY 4.0\nvar NUTS = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n", "utf-8")
