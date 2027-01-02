#!/usr/bin/env python3
"""Write source/borders/XL.json and XB.json: the Catalan and the Basque lands, each whole, across the borders of states.
And source/lands/towns-XL.json and towns-XB.json: the municipalities in each of their parts, with the same lines.

Usage: lands.py FOLDER, with these files in it and mapshaper (node_modules/.bin/mapshaper). Needs shapely.
es3.geojson, it3.geojson: geoBoundaries ESP and ITA ADM3. ip.geojson, po.geojson: the communes of the Communauté
d'agglomération du Pays Basque (200067106) and of the department 66, from geo.api.gouv.fr. source/lands/iparralde.txt has the communes of the three provinces in France,
as the French Wikipedia lists them. source/lands/franja.txt
has the municipalities of Aragon where Catalan is spoken, by province, as the Catalan Wikipedia lists them.
source/lands/comarques.txt has the comarques, comarcas and merindades with their municipalities (part: code: name: codes of the INE), from Wikidata.
"""
import difflib
import json
import subprocess
import sys
import tempfile
import unicodedata
from collections import namedtuple
from pathlib import Path

from shapely.geometry import Polygon, mapping, shape
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "source/borders"
PER, DETAIL = 10000, 60  # DETAIL in metres
Town = namedtuple("Town", "code name shape")  # without a code: land that is no municipality


def read(folder, name):
    return json.loads((folder / f"{name}.geojson").read_text())["features"]


def bare(name):
    return "".join(c for c in unicodedata.normalize("NFD", name.lower()) if c.isalnum())


def town(feature):
    """One municipality. Names such as "Ametlla de Mar, L'" begin with their article again."""
    about = feature["properties"]
    if "nom" in about:
        return Town(about["code"], about["nom"], shape(feature["geometry"]))
    forms = []
    for form in about["shapeName"].split("/"):
        name, comma, article = form.strip().rpartition(", ")
        forms.append(form.strip() if not comma or len(article) > 3 else article + ("" if article.endswith("'") else " ") + name)
    return Town(about["source_shapeID"], "/".join(f[0].upper() + f[1:] for f in forms), shape(feature["geometry"]))


def franja(towns):
    """The codes of the municipalities listed, found by name within their province."""
    codes = set()
    for line in (ROOT / "source/lands/franja.txt").read_text("utf-8").split("\n"):
        if not line:
            continue
        province, names = line.split(":")
        here = {f["properties"]["source_shapeID"]: f["properties"]["shapeName"] for f in towns if f["properties"]["source_shapeID"].startswith(province)}
        for want in names.split("|"):
            score = lambda code: max(difflib.SequenceMatcher(None, bare(want), bare(x.removesuffix(", La"))).ratio() for x in here[code].split("/"))
            best = max(here, key=score)
            assert score(best) > .95 and best not in codes, (want, here[best])
            codes.add(best)
    return codes


def iparralde(folder):
    """{code of a province: its communes}, among those of the community of the Pays Basque."""
    towns = {bare(f["properties"]["nom"]): town(f) for f in read(folder, "ip")}
    of = {}
    for line in (ROOT / "source/lands/iparralde.txt").read_text("utf-8").split("\n"):
        if line:
            code, names = line.split(":")
            of[code] = [towns.pop(bare(n)) for n in names.split("|") if bare(n) in towns]  # a few are outside the community
    assert not towns, set(towns)
    return of


def andorra():
    """All of it, from the parishes that the map has already."""
    data = json.loads((OUT / "AD.json").read_text())
    lines = []
    for arc in data["arcs"]:
        x = y = 0
        line = []
        for dx, dy in zip(arc[::2], arc[1::2]):
            x, y = x + dx, y + dy
            line.append((x / data["per"], y / data["per"]))
        lines.append(line)
    ring = lambda r: [p for i in r for p in (lines[i] if i >= 0 else lines[~i][::-1])]
    return [Town("", "", Polygon(ring(p[0]), [ring(r) for r in p[1:]]).buffer(0)) for _, _, polygons, *_ in data["parts"] for p in polygons]


def lands(folder):
    """{file: [(code, name, shapes)]}"""
    es, it = read(folder, "es3"), read(folder, "it3")
    strip = franja(es)
    north = iparralde(folder)

    def of(*provinces):
        return [town(f) for f in es if f["properties"]["source_shapeID"][:2] in provinces]

    return {
        "XL": [("XL-CT", "Catalonia", of("08", "17", "25", "43")), ("XL-VC", "Valencia", of("03", "12", "46")), ("XL-IB", "Balearic Islands", of("07")),
               ("XL-AD", "Andorra", andorra()), ("XL-CN", "Northern Catalonia", [town(f) for f in read(folder, "po")]),
               ("XL-FR", "La Franja", [town(f) for f in es if f["properties"]["source_shapeID"] in strip]),
               ("XL-AL", "Alghero", [Town("", "", shape(f["geometry"])) for f in it if f["properties"]["shapeName"] == "Alghero"])],
        "XB": [("XB-PV", "Basque Autonomous Community", of("01", "20", "48")), ("XB-NC", "Navarre", of("31")),
               ("XB-LA", "Labourd", north["XB-LA"]), ("XB-NB", "Lower Navarre", north["XB-NB"]), ("XB-ZU", "Soule", north["XB-ZU"])]}


def comarques(folder):
    """{part: [(code, name, shapes)]}, each municipality in one of them."""
    of, towns = {}, {f["properties"]["source_shapeID"]: town(f) for f in read(folder, "es3")}
    for line in (ROOT / "source/lands/comarques.txt").read_text("utf-8").split("\n"):
        if line:
            part, code, name, here = line.split(":")
            of.setdefault(part, []).append((code, name, [towns.pop(t) for t in here.split()]))
    every = [(code, unary_union([t.shape.buffer(0) for t in shapes]), shapes) for rows in of.values() for code, _, shapes in rows]
    about = unary_union([whole for _, whole, _ in every]).buffer(.1)
    spain = unary_union([s.buffer(.0002) for s in [t.shape for t in (*towns.values(), *(t for *_, shapes in every for t in shapes))] if s.intersects(about)])
    for hole in [Polygon(ring) for part in getattr(spain, "geoms", [spain]) for ring in part.interiors]:
        # Land of no municipality, such as the Bardenas Reales and the sierras of Urbasa and Andía: with the comarca that has most of its border
        long, code, shapes = max(((hole.exterior.intersection(whole.buffer(.0006)).length, code, shapes) for code, whole, shapes in every if whole.distance(hole) < .001),
                                 key=lambda t: t[:2], default=(0, "", []))
        if hole.area > 5e-5 and long > hole.length * .4:
            print("no municipality:", round(hole.area * 9100, 1), "km²,", code)
            shapes.append(Town("", "", hole.buffer(.0003)))
    return of


def compact(topology, keys):
    """The lines of a topology in steps of 1/PER of a degree, and {code: polygons} of its shapes."""
    arcs = []
    for arc in topology["arcs"]:
        points = [(round(x * PER), round(y * PER)) for x, y in arc]
        arcs.append([v for i, p in enumerate(points) for v in (p if not i else (p[0] - points[i - 1][0], p[1] - points[i - 1][1]))])
    (geometries,) = (o["geometries"] for o in topology["objects"].values())
    return arcs, {g["properties"][keys]: [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] for g in geometries if g.get("arcs")}


def main(folder):
    inner = comarques(Path(folder))
    dump = lambda data: json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    for file, parts in lands(Path(folder)).items():
        features, names = [], {}
        for part, _, towns in parts:  # what a part with comarques has must be what they have together
            assert part not in inner or unary_union([t.shape for *_, here in inner[part] for t in here]).buffer(.001).covers(unary_union([t.shape for t in towns])), part
        for part, leaf, towns in [(p[0], leaf[0], leaf[2]) for p in parts for leaf in inner.get(p[0], [p])]:
            assert towns, leaf
            for n, t in enumerate(towns):
                key = f"{file}.{t.code}" if t.code else f"{leaf} {n}"
                if t.code:
                    names[key] = (part, leaf, t.name)
                features.append({"type": "Feature", "properties": {"town": key, "leaf": leaf}, "geometry": mapping(t.shape.buffer(0))})
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "in.geojson"
            source.write_text(json.dumps({"type": "FeatureCollection", "features": features}))
            # Simplified once, so that a comarca has the same lines as the municipalities in it. Gaps between neighbours from different sources are closed
            subprocess.run([str(ROOT / "node_modules/.bin/mapshaper") if (ROOT / "node_modules").exists() else "mapshaper", str(source), "snap",
                            "-simplify", f"interval={DETAIL}", "keep-shapes", "-clean", "gap-fill-area=2km2", "-dissolve", "leaf", "+", "name=leaves",
                            "-o", "target=in", "format=topojson", "no-quantization", str(Path(tmp) / "towns.json"),
                            "-o", "target=leaves", "format=topojson", "no-quantization", str(Path(tmp) / "leaves.json")], check=True)
            (arcs, of), (lines, each) = (compact(json.loads((Path(tmp) / f"{n}.json").read_text()), k) for n, k in (("leaves", "leaf"), ("towns", "town")))
        rows = [row for code, name, _ in parts for row in
                ([[code, "", [], name], *([c, code, of[c], n] for c, n, _ in inner[code])] if code in inner else [[code, "", of[code], name]])]
        (OUT / f"{file}.json").write_text(dump({"per": PER, "arcs": arcs, "parts": rows}))
        assert set(names) <= set(each), set(names) - set(each)
        (ROOT / f"source/lands/towns-{file}.json").write_text(dump({"per": PER, "arcs": lines, "parts": [[code, leaf, each[code], name, part] for code, (part, leaf, name) in sorted(names.items())]}))
        print(file, len(rows), "parts", (OUT / f"{file}.json").stat().st_size, "bytes;", len(names), "municipalities", (ROOT / f"source/lands/towns-{file}.json").stat().st_size, "bytes")


if __name__ == "__main__":
    main(sys.argv[1])
