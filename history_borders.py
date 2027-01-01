#!/usr/bin/env python3
"""Write dist/atlas/history.js: the states of Europe, each with its borders of the time and its flag, for the timeline.

Usage: history_borders.py FOLDER. The borders are those of OpenHistoricalMap, which gives them to the public domain (CC0);
FOLDER keeps what is downloaded. Needs shapely and mapshaper. A state is kept if it was there on 1 July of some year since
1640. Borders are cut at the coast of the map of the world, since many states go on into the sea there. Where a state is
given only as the sum of its parts, it has the outline of its nearest date. FLAGS says which flag flew over each state
from which year; where there is none, the state is plain, with its name.
"""
import glob
import json
import math
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Polygon, mapping, shape
from shapely.ops import polygonize, polylabel, unary_union

ROOT = Path(__file__).resolve().parent
SERVICE = "https://overpass-api.openhistoricalmap.org/api/interpreter"
PER, KM = 1000, 111.2
LANGUAGES = ("en", "pt", "pt-BR", "es", "ca", "eu")
BIG = re.compile(r"Russi|Soviet|RSFSR|Ottoman|^France|^French (Republic|Fourth|Fifth)|Netherlands|^(Kingdom of )?Denmark|^Norway|United Kingdom|^Spain|^Sweden|^Muscov")

ROYAL_PT = [(1640, "XH-A"), (1816, "XH-B"), (1826, "XH-A"), (1830, "XH-C"), (1911, "PT")]
RUSSIA = [(1696, "RU"), (1858, "XH-RUB"), (1883, "RU")]
AUSTRIA = [(1640, "XH-HAB")]


def always(code):
    return [(1640, code)]


# The first that a name matches. A state with no line here, or before its first year, is plain
FLAGS = [(re.compile(name), spans) for name, spans in (
    (r"^Tsardom of Russia$|^Russian Empire$|^Russian Republic$", RUSSIA),
    (r"Soviet Union|^Russian Soviet Federative", always("SU")),
    (r"^Russia$", always("RU")),
    (r"^Ottoman Empire$|Turkey|^Türkiye$", [(1844, "TR")]),
    (r"^Swed", always("SE")),
    (r"^Denmark", always("DK")),
    (r"^Norway$", always("NO")),
    (r"^Kingdom of Iceland$|^Iceland$", [(1640, "DK"), (1918, "IS")]),
    (r"^Kingdom of England$", always("GB-ENG")),
    (r"^Kingdom of Scotland$", always("GB-SCT")),
    (r"^Commonwealth|^Kingdom of Great Britain$", always("XH-GBU")),
    (r"^United Kingdom of Portugal|^Kingdom of Portugal$|^Portugal$", ROYAL_PT),
    (r"^United Kingdom|^Crown Colony|British|^Gibraltar$|^Akrotiri|^Cyprus Protectorate", always("GB")),
    (r"^Irish Free State$|^Ireland$", always("IE")),
    (r"^Isle of Man$", [(1932, "IM")]),
    (r"^Spain$", [(1640, "XH-ESB"), (1785, "ES"), (1931, "XH-ESR"), (1939, "ES")]),
    (r"^Kingdom of France$", [(1640, "XH-FRK"), (1790, "FR"), (1815, "XH-FRK"), (1830, "FR")]),
    (r"^French |^French$|^France$|^Second French Empire$", always("FR")),
    (r"^Republic of the Seven United", [(1640, "XH-NLO"), (1652, "NL")]),
    (r"^Batavian|^Kingdom of Holland$|Netherlands", always("NL")),
    (r"^Belgium$", always("BE")),
    (r"^Luxembourg$", [(1845, "LU")]),
    (r"^Helvetic Republic$", always("XH-CHH")),
    (r"^Swiss Confederation$|^Switzerland$", [(1848, "CH")]),
    (r"^North German Confederation$", always("XH-DEK")),
    (r"^German Reich$", [(1871, "XH-DEK"), (1919, "DE"), (1933, "XH-DEK"), (1935, None)]),
    (r"^(West )?Germany$", always("DE")),
    (r"^East Germany$", [(1949, "DE"), (1959, None)]),
    (r"^Austria-Hungary$|^Austrian Empire$|^Transylvania$|^Military Frontier$|Slavonia|Galicia|^Bukovina$|^Banat", AUSTRIA),
    (r"^Austria$", always("AT")),
    (r"^Kingdom of Hungary$", [(1699, "XH-HAB"), (1848, "HU")]),
    (r"Hungar", always("HU")),
    (r"^Croatia$", [(1699, "XH-HAB"), (1918, "HR")]),
    (r"^Czech", always("CZ")),
    (r"^Slovakia$", always("SK")),
    (r"^Poland$", always("PL")),
    (r"^Italy$", [(1861, "XH-ITK"), (1946, "IT")]),
    (r"^Monaco$", [(1881, "MC")]),
    (r"^Andorra$", [(1866, "AD")]),
    (r"^Liechtenstein$", [(1937, "LI")]),
    (r"^San Marino$", [(1862, "SM")]),
    (r"^Vatican", always("VA")),
    (r"^Malta$", always("MT")),
    (r"Knights Hospitaller|Order of Malta", always("XH-MTK")),
    (r"^Cyprus$", always("CY")),
    (r"Greece$", always("GR")),
    (r"Democratic Federal Yugoslavia|^FPR of|^SFR of", always("YU")),
    (r"Serbs, Croats|^Kingdom of Yugoslavia$|^Yugoslavia$|^Serbia and Montenegro$", always("XH-YUK")),
    (r"^Serbia$", always("RS")),
    (r"^Montenegro$", always("ME")),
    (r"^Bosnia", [(1998, "BA")]),
    (r"^Slovenia$", always("SI")),
    (r"Macedonia", [(1996, "MK")]),
    (r"^Kosovo$", always("XK")),
    (r"Albania(n Kingdom| *$)|^Albanian", always("AL")),
    (r"Romania", always("RO")),
    (r"Bulgaria", always("BG")),
    (r"^Estonia$", always("EE")),
    (r"^Latvia$", always("LV")),
    (r"^Lithuania$", always("LT")),
    (r"^Belarusian People", always("XH-BYW")),
    (r"^Belarus$", [(1991, "XH-BYW"), (1995, "BY")]),
    (r"^Ukraine$", always("UA")),
    (r"^Moldova$", always("MD")),
    (r"^Finland$", always("FI")),
    (r"^Georgia$", [(2004, "GE")]),
    (r"^Armenia$", always("AM")),
    (r"^Azerbaijan$", always("AZ")),
)]
# The rules of the map for a land that some states have: Russia's flag is bent with the globe, and so on
LIKE = ((r"Russi|Soviet", "RU"), (r"France|French", "FR"), (r"United Kingdom|Great Britain", "GB"), (r"Netherlands", "NL"), (r"^Norway$", "NO"), (r"^Spain$", "ES"))
# The kinds of state that FLAGS and the names above go by; these are left out: they are no states
NOT_STATES = re.compile(r"^Boundary|^Граница")

# {(name, last year of an outline): the year it goes on to}
GAPS = {("Portugal", 1950): 1975}


def ask(query):
    request = urllib.request.Request(SERVICE, urllib.parse.urlencode({"data": query}).encode(), {"User-Agent": "flag-fetch/1.0"})
    answer = json.load(urllib.request.urlopen(request, timeout=240))
    assert "remark" not in answer, answer["remark"]
    return answer["elements"]


def date(text, missing):
    m = re.match(r"(-?\d{1,4})(?:-(\d\d))?(?:-(\d\d))?", text or "")
    return int(m[1]) + ((int(m[2] or 1) - 1) * 31 + int(m[3] or 1) - 1) / 372 if m else missing


def named(tags, language="en"):
    return tags.get(f"name:{language}") or tags.get(f"name:{language[:2]}") or tags.get("name:en") or tags.get("name")


def states(folder):
    """[{id, tags, y0, y1}]: the states of Europe, with the first and the last year each was there on 1 July."""
    path = folder / "tags.json"
    if not path.exists():
        path.write_text(json.dumps(ask('[out:json][timeout:170];rel["boundary"="administrative"]["admin_level"="2"](34,-25,72,45);out tags bb;')))
    keep = []
    for e in json.loads(path.read_text()):
        tags, b = e["tags"], e.get("bounds")
        if not b or not named(tags) or NOT_STATES.search(named(tags)):
            continue
        west, east = b["minlon"], b["maxlon"] + (360 if b["maxlon"] < b["minlon"] else 0)  # Russia goes on past 180
        start, end = date(tags.get("start_date"), -9999), date(tags.get("end_date"), 9999)
        years = [y for y in range(1640, 2028) if start <= y + .5 < end]
        inside = 34 <= (b["minlat"] + b["maxlat"]) / 2 <= 75 and -26 <= (west + east) / 2 <= 60
        if years and (inside or BIG.search(named(tags)) and west < 45 and east > -10 and b["maxlat"] > 40):
            keep.append({"id": e["id"], "tags": tags, "y0": years[0], "y1": years[-1]})
    for s in keep:  # years that are missing there, though the state was the same
        s["y1"] = GAPS.get((named(s["tags"]), s["y1"]), s["y1"])
    return keep


def outlines(folder, keep):
    """{id: its outline}, from the ways that the states share, each made simpler once."""
    have = {e["id"] for f in glob.glob(str(folder / "geo-*.json")) for e in json.loads(Path(f).read_text()) if e["type"] == "relation"}
    want = [s["id"] for s in keep if s["id"] not in have]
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
                simpler = line.simplify(.01 if line.is_ring else .02)
                ways[e["id"]] = simpler if len(simpler.coords) > 1 else line
            elif e["type"] == "relation":
                relations[e["id"]] = e
    found = {}
    for s in keep:
        parts = {"outer": [], "inner": []}
        for m in relations[s["id"]]["members"]:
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
    data = json.loads((ROOT / "source/borders/world.json").read_text())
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


def middle(geometry):
    """[degrees east, north, km from there to the border] of the point of the largest part that is furthest from its border."""
    big = max(getattr(geometry, "geoms", [geometry]), key=lambda p: p.area)
    narrow = math.cos(math.radians(big.centroid.y)) * 1.2
    flat = affinity.scale(big, narrow * KM, KM, origin=(0, 0)).buffer(0)
    flat = max(getattr(flat, "geoms", [flat]), key=lambda p: p.area)
    point = polylabel(flat, max(1, math.sqrt(flat.area) / 200))
    return [round(point.x / narrow / KM, 4), round(point.y / KM, 4), round(flat.exterior.distance(point), 2)]


def main(folder):
    folder.mkdir(parents=True, exist_ok=True)
    keep = states(folder)
    found = outlines(folder, keep)
    ground, features = land(), []
    for s in keep:
        if s["id"] not in found:
            print("no outline:", named(s["tags"]), s["y0"], s["y1"])
            continue
        cut = found[s["id"]].buffer(0).intersection(ground)
        polygons = [p for p in getattr(cut, "geoms", [cut]) if p.geom_type == "Polygon" and not p.is_empty]
        if polygons:
            largest = max(p.area for p in polygons)
            features.append({"type": "Feature", "properties": {"id": s["id"]}, "geometry": mapping(MultiPolygon([p for p in polygons if p.area > .02 or p.area == largest]))})
    cuts = {f["properties"]["id"]: f["geometry"] for f in features}
    print(len(features), "states cut at the coast", flush=True)
    source, result = folder / "cut.geojson", folder / "topology.json"
    source.write_text(json.dumps({"type": "FeatureCollection", "features": features}))
    subprocess.run([str(ROOT / "node_modules/.bin/mapshaper") if (ROOT / "node_modules").exists() else "mapshaper", str(source), "snap",
                    "-simplify", "interval=5000", "keep-shapes", "-o", "format=topojson", "no-quantization", "force", str(result)], check=True)
    topology = json.loads(result.read_text())
    arcs = []
    for arc in topology["arcs"]:
        points = [(round(x * PER), round(y * PER)) for x, y in arc]
        points = [p for i, p in enumerate(points) if not i or p != points[i - 1] or len(points) == 2]
        arcs.append([v for i, p in enumerate(points) for v in (p if not i else (p[0] - points[i - 1][0], p[1] - points[i - 1][1]))])
    (geometries,) = (o["geometries"] for o in topology["objects"].values())
    of = {g["properties"]["id"]: [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] for g in geometries if g.get("type")}
    out = []
    # the largest first: a state inside another is drawn on top of it
    for s in sorted(keep, key=lambda s: -(found[s["id"]].area if s["id"] in found else 0)):
        if s["id"] not in of:
            continue
        name = named(s["tags"])
        spans = next((spans for pattern, spans in FLAGS if pattern.search(name)), [])
        like = next((code for pattern, code in LIKE if re.search(pattern, name)), "")
        cut = shape(cuts[s["id"]])
        out.append([s["y0"], s["y1"], [named(s["tags"], l) for l in LANGUAGES], spans, like, of[s["id"]], middle(cut)])
    text = json.dumps({"per": PER, "arcs": arcs, "states": out}, ensure_ascii=False, separators=(",", ":"))
    (ROOT / "dist/atlas/history.js").write_text(f"ATLAS.history({text});\n", "utf-8")
    codes = sorted({code for *_, spans, _, _, _ in out for _, code in spans if code})
    print(len(out), "states,", sum(not row[3] for row in out), "with no flag;", len(text), "bytes")
    print("flags:", *codes)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
