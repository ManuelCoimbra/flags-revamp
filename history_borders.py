#!/usr/bin/env python3
"""Write dist/atlas/history.js and history-old.js: the states of the world since 1640, and those from 3000 BC until then, each with its
borders of the time and its flag, for the timeline. They are two files so that a phone fetches the older one only when it is asked for.

Usage: history_borders.py FOLDER. The borders are those of OpenHistoricalMap, which gives them to the public domain (CC0);
FOLDER keeps what is downloaded. Needs shapely and mapshaper. A state is kept if it was there on 1 July of some year since
3000 BC; the year -50 is 50 BC. Borders are cut at the coast of the map of the world, since many states go on into the sea there. Where a state is
given only as the sum of its parts, it has the outline of its nearest date. history_flags.py says which flag flew over each state
from which year; where there is none, the state is plain, with its name.
"""
import glob
import json
import math
import multiprocessing
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from shapely import STRtree, affinity
from shapely.geometry import LineString, MultiPolygon, Polygon, mapping, shape
from shapely.ops import polygonize, polylabel, unary_union

from history_flags import FLAGS, LIKE, MORE, NAMES, NOT_STATES

ROOT = Path(__file__).resolve().parent
SERVICE = "https://overpass-api.openhistoricalmap.org/api/interpreter"
PER, KM = 1000, 111.2
FINE = 1200  # metres: as fine as the coasts of world-fine.json, which they meet
FIRST, HALF, LAST = -3000, 1640, 2027  # the second is where the newer file begins
LANGUAGES = ("en", "pt", "pt-BR", "es", "ca", "eu")

# The towns of these lands have arms from about 1935 on: until the land was Portugal's no more, the map shows it from its own file, with its towns,
# and not from here. The years are those with Portugal there on 1 July.
# Goa, Daman and Diu are too small for that: they are states like the others
ARMS = {"AO": [[1935, 1975]], "CV": [[1935, 1975]], "GW": [[1935, 1973]], "MO": [[1935, 1999]], "MZ": [[1935, 1974]], "ST": [[1935, 1975]], "TL": [[1935, 1942], [1946, 1975]]}
OVERSEAS = re.compile(r"^(Portuguese (Angola|Cape Verde|Guinea|Macau|São Tomé and Príncipe|Timor)|(Colony|Province) of Mozambique)$")

# {(name, last year of an outline): the year it goes on to}
GAPS = {("Portugal", 1950): 1975, ("Kingdom of Portugal", 1198): 1248}
# {(name, first year of an outline): the year it is taken back to}: the south was won by 1249
BACK = {("Kingdom of Portugal", 1297): 1249}


def ask(query):
    request = urllib.request.Request(SERVICE, urllib.parse.urlencode({"data": query}).encode(), {"User-Agent": "flag-fetch/1.0"})
    answer = json.load(urllib.request.urlopen(request, timeout=240))
    assert "remark" not in answer, answer["remark"]
    return answer["elements"]


def date(text, missing):
    m = re.match(r"(-?\d{1,4})(?:-(\d\d))?(?:-(\d\d))?", text or "")
    return int(m[1]) + ((int(m[2] or 1) - 1) * 31 + int(m[3] or 1) - 1) / 372 if m else missing


def named(tags, language="en"):
    name = raw(tags, language)
    return name and re.sub(r" \([-\d– ]+\)$", "", NAMES.get(name, name))


def raw(tags, language):
    return tags.get(f"name:{language}") or tags.get(f"name:{language[:2]}") or tags.get("name:en") or tags.get("name")


def today():
    """{the English name of a country of today: {language: its name}}, for the states that the service names in English alone."""
    read = lambda l: json.loads(re.search(r"NAMES = (.*);", (ROOT / f"dist/atlas/names-{l}.js").read_text("utf-8"))[1])
    names = {l: read(l) for l in LANGUAGES}
    return {name: {l: names[l].get(code, name) for l in LANGUAGES} for code, name in names["en"].items() if len(code) == 2}


def states(folder):
    """[{id, tags, y0, y1}]: the states, with the first and the last year each was there on 1 July."""
    path = folder / "tags.json"
    if not path.exists():
        path.write_text(json.dumps(ask('[out:json][timeout:170];rel["boundary"="administrative"]["admin_level"="2"];out tags bb;')))
    keep = []
    for e in json.loads(path.read_text()):
        tags, b = e["tags"], e.get("bounds")
        if not b or not named(tags) or NOT_STATES.search(named(tags)):
            continue
        start, end = date(tags.get("start_date"), -9999), date(tags.get("end_date"), 9999)
        years = [y for y in range(FIRST, LAST + 1) if start <= y + .5 < end]
        if years:
            keep.append({"id": e["id"], "tags": tags, "y0": years[0], "y1": years[-1]})
    for s in keep:  # years that are missing there, though the state was the same
        s["y1"] = GAPS.get((named(s["tags"]), s["y1"]), s["y1"])
        s["y0"] = BACK.get((named(s["tags"]), s["y0"]), s["y0"])
    begins = {(named(s["tags"]), s["y0"]) for s in keep}
    for s in keep:  # an outline until "1300" and the next one from "1301": the year between is no gap
        for more in (1, 2):
            if (named(s["tags"]), s["y1"] + 1 + more) in begins and (named(s["tags"]), s["y1"] + 1) not in begins:
                s["y1"] += more
    for name, like, y0, y1 in MORE:
        twin = next(s for s in keep if named(s["tags"]) == like)
        keep.append({"id": -len(keep), "as": twin["id"], "tags": {"name": name}, "y0": y0, "y1": y1})
    return keep


def outlines(folder, keep):
    """{id: its outline}, from the ways that the states share, each made simpler once."""
    have = {e["id"] for f in glob.glob(str(folder / "geo-*.json")) for e in json.loads(Path(f).read_text()) if e["type"] == "relation"}
    want = [s["id"] for s in keep if s["id"] > 0 and s["id"] not in have]
    for i in range(0, len(want), 40):
        elements = ask(f"[out:json][timeout:170];rel(id:{','.join(map(str, want[i:i + 40]))});out body;way(r);out geom;")
        (folder / f"geo-{want[i]}.json").write_text(json.dumps(elements))
        print(f"downloaded {min(i + 40, len(want))} of {len(want)}", flush=True)
        time.sleep(5)
    ways, relations = {}, {}
    for f in sorted(glob.glob(str(folder / "geo-*.json"))):
        for e in json.loads(Path(f).read_text()):
            if e["type"] == "way" and e["id"] not in ways and len(e.get("geometry", [])) > 1:
                line = LineString([(p["lon"], p["lat"]) for p in e["geometry"]])
                simpler = line.simplify(.002 if line.is_ring else .004)
                ways[e["id"]] = simpler if len(simpler.coords) > 1 else line
            elif e["type"] == "relation":
                relations[e["id"]] = e
    found = {}
    for s in keep:
        parts = {"outer": [], "inner": []}
        for m in relations[s.get("as", s["id"])]["members"]:
            if m["type"] == "way" and m["ref"] in ways:
                parts["inner" if m.get("role") == "inner" else "outer"].append(ways[m["ref"]])
        outer, inner = (unary_union(list(polygonize(unary_union(lines)))) if lines else Polygon() for lines in parts.values())
        if not inner.is_empty:
            outer = outer.difference(inner)
        if not outer.is_empty:
            found[s["id"]] = outer
    for s in keep:
        near = [o for o in keep if named(o["tags"]) == named(s["tags"]) and o["id"] in found]
        if s["id"] not in found and near:
            found[s["id"]] = found[min(near, key=lambda o: abs(o["y0"] - s["y0"]))["id"]]
    return found


def land():
    """All the land of the map of the world."""
    data = json.loads((ROOT / "source/borders/world-fine.json").read_text())
    lines = []
    for arc in data["arcs"]:
        x = y = 0
        line = []
        for dx, dy in zip(arc[::2], arc[1::2]):
            x, y = x + dx, y + dy
            line.append((x / data["per"], y / data["per"]))
        lines.append(line)
    ring = lambda r: [p for i in r for p in (lines[i] if i >= 0 else lines[~i][::-1])]
    return unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for _, _, polygons, *_ in data["parts"] for p in polygons if len(ring(p[0])) > 3])


def ready():
    global GROUND
    parts = list(getattr(land(), "geoms", []))
    GROUND = STRtree(parts), parts


def at_coast(item):
    """(id, its outline cut at the coast), against the lands near it alone."""
    (key, outline), (tree, parts) = item, GROUND
    outline = outline.buffer(0)
    return key, unary_union([outline.intersection(parts[i]) for i in tree.query(outline, "intersects")])


def middle(geometry):
    """[degrees east, north, km from there to the border] of the point of the largest part that is furthest from its border."""
    big = max(getattr(geometry, "geoms", [geometry]), key=lambda p: p.area)
    narrow = math.cos(math.radians(big.centroid.y)) * 1.2
    flat = affinity.scale(big, narrow * KM, KM, origin=(0, 0)).buffer(0)
    flat = max(getattr(flat, "geoms", [flat]), key=lambda p: p.area)
    point = polylabel(flat, max(1, math.sqrt(flat.area) / 200))
    return [round(point.x / narrow / KM, 4), round(point.y / KM, 4), round(flat.exterior.distance(point), 2)]


def write(name_, folder, keep, features, found, cuts):
    """One file of the timeline, with the states of `keep`."""
    mine = {s["id"] for s in keep}
    source, result = folder / "cut.geojson", folder / "topology.json"
    source.write_text(json.dumps({"type": "FeatureCollection", "features": [f for f in features if f["properties"]["id"] in mine]}))
    subprocess.run([str(ROOT / "node_modules/.bin/mapshaper") if (ROOT / "node_modules").exists() else "mapshaper", str(source), "snap",
                    "-simplify", f"interval={FINE}", "keep-shapes", "-o", "format=topojson", "no-quantization", "force", str(result)], check=True)
    topology = json.loads(result.read_text())
    arcs = []
    for arc in topology["arcs"]:
        points = [(round(x * PER), round(y * PER)) for x, y in arc]
        points = [p for i, p in enumerate(points) if not i or p != points[i - 1] or len(points) == 2]
        arcs.append([v for i, p in enumerate(points) for v in (p if not i else (p[0] - points[i - 1][0], p[1] - points[i - 1][1]))])
    (geometries,) = (o["geometries"] for o in topology["objects"].values())
    of = {g["properties"]["id"]: [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] for g in geometries if g.get("type")}
    out, modern = [], today()
    # the largest first: a state inside another is drawn on top of it
    for s in sorted(keep, key=lambda s: -(found[s["id"]].area if s["id"] in found else 0)):
        if s["id"] not in of:
            continue
        name = named(s["tags"])
        spans = next((spans for pattern, spans in FLAGS if pattern.search(name)), [])
        like = next((code for pattern, code in LIKE if re.search(pattern, name)), "")
        cut = shape(cuts[s["id"]])
        polygons, last = of[s["id"]], s["y1"]
        if OVERSEAS.search(name):
            last = min(last, 1934) if name != "Portuguese Timor" or s["y0"] < 1935 else 0
            if last < s["y0"]:
                continue
        elif name == "Portugal" and s["y0"] >= 1951:  # its provinces overseas come from their own files
            europe = [i for i, p in enumerate(cut.geoms) if p.centroid.y > 30]
            polygons, cut = [polygons[i] for i in europe], MultiPolygon([cut.geoms[i] for i in europe])
        names = [named(s["tags"], l) if f"name:{l}" in s["tags"] else modern.get(name, {}).get(l) or named(s["tags"], l) for l in LANGUAGES]
        out.append([s["y0"], last, names if len(set(names)) > 1 else names[:1], [x for i, x in enumerate(spans) if x[0] <= last and (i + 1 == len(spans) or spans[i + 1][0] > s["y0"])], like, polygons, middle(cut)])
    text = json.dumps({"name": name_, "per": PER, "arms": ARMS, "arcs": arcs, "states": out}, ensure_ascii=False, separators=(",", ":"))
    (ROOT / f"dist/atlas/{name_}.js").write_text(f"ATLAS.history({text});\n", "utf-8")
    codes = sorted({code for *_, spans, _, _, _ in out for _, code in spans if code})
    print(name_ + ":", len(out), "states,", sum(not row[3] for row in out), "with no flag;", len(text), "bytes")
    print("flags:", *codes)



def main(folder):
    folder.mkdir(parents=True, exist_ok=True)
    keep = states(folder)
    found = outlines(folder, keep)
    features = []
    with multiprocessing.Pool(3, initializer=ready) as pool:
        cuts_at_coast = dict(pool.imap_unordered(at_coast, found.items(), 20))
    for s in keep:
        if s["id"] not in found:
            print("no outline:", named(s["tags"]), s["y0"], s["y1"])
            continue
        cut = cuts_at_coast[s["id"]]
        polygons = [p for p in getattr(cut, "geoms", [cut]) if p.geom_type == "Polygon" and not p.is_empty]
        if polygons:
            largest = max(p.area for p in polygons)
            features.append({"type": "Feature", "properties": {"id": s["id"]}, "geometry": mapping(MultiPolygon([p for p in polygons if p.area > min(.02, largest * .008)]))})
    cuts = {f["properties"]["id"]: f["geometry"] for f in features}
    print(len(features), "states cut at the coast", flush=True)
    write("history", folder, [{**s, "y0": max(HALF, s["y0"])} for s in keep if s["y1"] >= HALF], features, found, cuts)
    write("history-old", folder, [{**s, "y1": min(HALF - 1, s["y1"])} for s in keep if s["y0"] < HALF], features, found, cuts)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
