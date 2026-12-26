#!/usr/bin/env python3
"""Write source/overseas/XX.json, the borders for the map of the overseas towns, from the files of source/overseas/README.md.

Usage: limits_overseas.py folder, with those files and mapshaper (node_modules/.bin/mapshaper) in it. Needs shapely.
The municipality of today in which a town lies carries its code; the others are only land. Each country has its own scale.
"""
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

from shapely.geometry import LineString, Point, mapping, shape
from shapely.ops import polygonize, unary_union

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "source/overseas"
SIZE = 40000  # the longer side of a country on the map
FILES = {"AO": "AGO_ADM2", "CV": "CPV_ADM1", "GW": "GNB_ADM2", "MZ": "MOZ_ADM2", "ST": "STP_ADM2", "TL": "TLS_ADM2"}
DILI = {"Cristo Rei", "Dom Aleixo", "Nain Feto", "Vera Cruz", "Metinaro"}
MACAU = {5758868: "MO-ILHA", 5758869: "MO-ILHA", 9506156: "MO-NDEU", 9506168: "MO-NDEU", 12107627: "MO-NDEU", 12107628: "MO-NDEU", 12107629: "MO-NDEU"}


def features(folder, name):
    return [(f["properties"]["shapeName"], shape(f["geometry"]).buffer(0)) for f in json.loads((folder / f"{name}.geojson").read_text())["features"]]


def macau(folder):
    """The land of the two old municipalities: what is inside both the coast and their parishes, and the newer land beside them."""
    coast, parishes = [], {"MO-NDEU": [], "MO-ILHA": []}
    for e in json.loads((folder / "macau.json").read_text())["elements"]:
        if e["type"] == "way":
            coast.append(LineString([(p["lon"], p["lat"]) for p in e["geometry"]]))
        elif e["id"] in MACAU:
            ways = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e["members"] if m["type"] == "way" and m["role"] == "outer"]
            parishes[MACAU[e["id"]]] += polygonize(unary_union(ways))
    town = unary_union(parishes["MO-NDEU"])
    islands = [p for p in polygonize(unary_union(coast)) if p.area > 1e-6]
    isle = unary_union([p for p in islands if p.centroid.y < 22.180])
    edges = [(a, b) for way in coast for a, b in zip(way.coords, way.coords[1:])]  # each has land on its left

    def dry(face):
        p = face.representative_point()
        near = min(edges, key=lambda e: LineString(e).distance(p))
        (ax, ay), (bx, by) = near
        return (bx - ax) * (p.y - ay) - (by - ay) * (p.x - ax) > 0
    town = unary_union([f for f in polygonize(unary_union(coast + [town.boundary])) if town.contains(f.representative_point()) and dry(f)])
    return [("MO-NDEU", unary_union([town] + [p for p in islands if p.centroid.y > 22.180])), ("MO-ILHA", isle.difference(town))]


def shapes(folder, country, places):
    if country == "MO":
        return macau(folder)
    if country == "IN":
        states = dict(features(folder, "IND_ADM1"))
        daman = max(next(g for n, g in states.items() if n.startswith("Dadra")).geoms, key=lambda p: p.contains(Point(72.840, 20.420)) or p.distance(Point(72.840, 20.420)) < .02)
        diu = min(next(g for n, g in states.items() if n.startswith("Dadra")).geoms, key=lambda p: p.distance(Point(70.940, 20.720)))
        return [("IN-GOAX", states["Goa"]), ("IN-DAMA", daman), ("IN-DIUU", diu)]
    land = features(folder, FILES[country])
    if country == "TL":
        land = [("Dili", unary_union([g for n, g in land if n in DILI]))] + [(n, g) for n, g in land if n not in DILI]
    if country == "AO":  # two towns in one municipality, or a municipality that is newer than this file: by commune
        for name, old in (("Lombe (N'sosso)", None), ("Massangano", None), ("Viana", None)):
            part = next(g for n, g in features(folder, "AGO_ADM3") if n == name)
            land = [(name, part)] + [(n, g.difference(part)) for n, g in land]
    out = {}
    for code, (y, x) in places.items():
        if code[:2] == country:
            i = min(range(len(land)), key=lambda i: land[i][1].distance(Point(x, y)))
            assert i not in out, (code, out[i], land[i][0])
            assert land[i][1].distance(Point(x, y)) < .03, (code, land[i][0])
            out[i] = code
            print(code, land[i][0], sep=": ", end="; ")
    return [(out.get(i, ""), g) for i, (_, g) in enumerate(land)]


def lines(folder, found, size):
    """Shapes of one scale as [[code, polygons]] and the lines that these are made of, `size` units wide or high."""
    west, south, east, north = unary_union([g for _, g in found]).bounds
    narrow = math.cos(math.radians((south + north) / 2))
    k = size / max((east - west) * narrow, north - south)
    with tempfile.TemporaryDirectory() as tmp:
        source, made = Path(tmp) / "in.json", Path(tmp) / "out.json"

        def flat(c):
            return [flat(p) for p in c] if isinstance(c[0], (list, tuple)) else [(c[0] - west) * narrow * k, (north - c[1]) * k]
        source.write_text(json.dumps({"type": "FeatureCollection", "features": [
            {"type": "Feature", "properties": {"code": c}, "geometry": {"type": m["type"], "coordinates": flat(m["coordinates"])}}
            for c, g in found for m in [mapping(g)]]}))
        subprocess.run([str(folder / "node_modules/.bin/mapshaper"), str(source), "snap", "-simplify", "visvalingam", "weighted", "keep-shapes", f"interval={SIZE / 1000}",
                        "-clean", "-filter-islands", "min-vertices=3", "-o", str(made), "format=topojson", "no-quantization"], check=True, capture_output=True)
        topology = json.loads(made.read_text())
    arcs = [[(round(x), round(y)) for x, y in arc] for arc in topology["arcs"]]
    kept = []
    for s in next(iter(topology["objects"].values()))["geometries"]:
        if s.get("arcs"):
            kept.append([s["properties"]["code"], [s["arcs"]] if s["type"] == "Polygon" else s["arcs"]])
    return arcs, kept


def main(folder):
    places = json.loads((OUT / "places.json").read_text())
    for country in ("AO", "CV", "GW", "IN", "MO", "MZ", "ST", "TL"):
        found = shapes(folder, country, places)
        parts = [(found, SIZE, 0)] if country != "IN" else [(found[:1], SIZE * .62, 0), (found[1:2], SIZE * .34, SIZE * .6), (found[2:], SIZE * .34, SIZE)]
        arcs, land = [], []
        for group, size, left in parts:
            more, kept = lines(folder, group, size)
            first = len(arcs)
            for arc in more:
                points = [(round(x + left), y) for x, y in arc]
                points = [p for i, p in enumerate(points) if not i or p != points[i - 1] or i == len(points) - 1]
                arcs.append([v for i, (x, y) in enumerate(points) for v in ((x, y) if not i else (x - points[i - 1][0], y - points[i - 1][1]))])
            move = lambda a: [move(b) for b in a] if isinstance(a, list) else a + first if a >= 0 else a - first
            land += [[code, move(polygons)] for code, polygons in kept]
        want = {c for c in places if c[:2] == country} | ({"IN-GOAX", "IN-DAMA", "IN-DIUU"} if country == "IN" else {"MO-NDEU", "MO-ILHA"} if country == "MO" else set())
        assert {c for c, _ in land if c} == want, want ^ {c for c, _ in land if c}
        path = OUT / f"{country}.json"
        path.write_text(json.dumps({"arcs": arcs, "land": land}, separators=(",", ":")) + "\n")
        print(f"\n{country}: {len(land)} shapes, {len(want)} towns, {sum(map(len, arcs)) // 2} points, {path.stat().st_size} bytes")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
