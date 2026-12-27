#!/usr/bin/env python3
"""Write source/caop/limits.json and parishes.json, the borders for the map, from the simplified files of source/caop/README.md.

Usage: limits.py folder, with c.json (mainland), a.json and o.json (Azores), m.json (Madeira) in it: the municipalities,
and pc.json and so on: the parishes that these were joined from, so that both have the same lines.
Everything has one scale: the islands are only moved closer, into frames.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UNIT = 40  # metres
# Each frame: file, the part of it (west, south, east, north, in km), and where its top left corner goes (km from the mainland's)
FRAMES = {
    "mainland": ("c", (-125, -305, 167, 280), (0, 0)),
    "azores-west": ("o", (636, 4350, 676, 4406), (-184, 180)),
    "azores-east": ("a", (595, 4080, 684, 4204), (-134, 180)),
    "azores-middle": ("a", (330, 4240, 505, 4336), (-220, 316)),
    "madeira": ("m", (281, 3585, 387, 3671), (-150, 432)),
    "selvagens": ("m", (281, 3305, 425, 3345), (-190, 530)),
}


def write(folder, before, name_of_code, about, count, out):
    arcs, towns, frames = [], {}, {}
    for frame, (name, (west, south, east, north), (left, top)) in FRAMES.items():
        topology = json.loads((folder / f"{before}{name}.json").read_text())
        inside = [all(west * 1000 <= x <= east * 1000 and south * 1000 <= y <= north * 1000 for x, y in arc) for arc in topology["arcs"]]
        number = {}
        for i, arc in enumerate(topology["arcs"]):
            if inside[i]:
                number[i] = len(arcs)
                points = [(round((x / 1000 - west + left) * 1000 / UNIT), round((north - y / 1000 + top) * 1000 / UNIT)) for x, y in arc]
                points = [p for k, p in enumerate(points) if not k or p != points[k - 1] or k == len(points) - 1]
                arcs.append([v for k, p in enumerate(points) for v in (p if not k else (p[0] - points[k - 1][0], p[1] - points[k - 1][1]))])
        frames[frame] = [round(v * 1000 / UNIT) for v in (left, top, east - west, north - south)]
        for shape in next(iter(topology["objects"].values()))["geometries"]:
            polygons = [shape["arcs"]] if shape["type"] == "Polygon" else shape["arcs"]
            here = [[[number[i] if i >= 0 else ~number[~i] for i in ring] for ring in polygon] for polygon in polygons if (polygon[0][0] if polygon[0][0] >= 0 else ~polygon[0][0]) in number]
            if here:
                known = shape["properties"]
                towns.setdefault("PT-" + known[name_of_code], [known[about], []])[1] += here
    assert len(towns) == count, len(towns)
    out = ROOT / "source/caop" / out
    out.write_text(json.dumps({"unit": UNIT, "frames": frames, "arcs": arcs, "towns": dict(sorted(towns.items()))}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(out.name, out.stat().st_size, "bytes,", len(arcs), "lines,", sum(map(len, arcs)) // 2, "points")


if __name__ == "__main__":
    write(Path(sys.argv[1]), "", "dtmn", "distrito_ilha", 308, "limits.json")
    write(Path(sys.argv[1]), "p", "dtmnfr", "designacao_simplificada", 3259, "parishes.json")
