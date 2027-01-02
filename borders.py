#!/usr/bin/env python3
"""Write source/borders/XX.json, the shapes for the map, from the files that source/borders/README.md names.

Usage: borders.py FOLDER [XX ...], with those files in it and mapshaper (node_modules/.bin/mapshaper). Needs shapely.
`world` has the countries; each other file has a country's parts, and their parts: [code, code of what it is part of,
polygons, name if nothing else gives it]. A line is a list of steps in degrees east and north, times `per`.
"""
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

from shapely.geometry import LineString, Point, box, mapping, shape
from shapely.ops import polygonize, unary_union

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "source/borders"
PAST = {"AO", "CV", "GW", "IN", "MO", "MZ", "ST", "TL"}  # their towns of colonial times are apart, in XX-past.json: old and new do not mix
# Countries whose first-level parts in Natural Earth are those of today, and its older codes
NATURAL = ("AD AE AG AL AM AR AU BA BB BG BJ BN BO BT BY BZ CF CL CM CN CO CR CU DJ DK DM EC EG ER FJ FM GA GD GE GM GY HN HR HT IL IN JM JO JP KG KM KR KW LI LS LT "
           "HU MH MN MT MX MY NE NG NI NO NR NZ PE PW PY RO RU RW SA SE SG SK SM SN SR SS SV SY SZ TG TO TR UA UY UZ VC VE VU WF WS ZM ZW").split()
CODES = {"IN-UT": "IN-UK", "IN-OR": "IN-OD", "IN-CT": "IN-CG", "IN-TG": "IN-TS", "MX-DIF": "MX-CMX"} | {  # joined or numbered anew since
    "NO-01": "NO-31", "NO-02": "NO-32", "NO-06": "NO-33", "NO-07": "NO-39", "NO-08": "NO-40", "NO-19": "NO-55", "NO-20": "NO-56", "NO-04": "NO-34", "NO-05": "NO-34", "NO-09": "NO-42", "NO-10": "NO-42", "NO-12": "NO-46", "NO-14": "NO-46", "NO-16": "NO-50", "NO-17": "NO-50", "NO-21": "~"} | {  # towns that are apart from their counties in ISO 3166-2 only
    "HU-BC": "HU-BE", "HU-DE": "HU-HB", "HU-DU": "HU-FE", "HU-EG": "HU-HE", "HU-ED": "HU-PE", "HU-ER": "HU-PE", "HU-GY": "HU-GS", "HU-HV": "HU-CS", "HU-KM": "HU-BK", "HU-KV": "HU-SO", "HU-MI": "HU-BZ", "HU-NK": "HU-ZA", "HU-NY": "HU-SZ", "HU-PS": "HU-BA", "HU-SD": "HU-CS", "HU-SF": "HU-FE", "HU-SH": "HU-VA", "HU-SK": "HU-JN", "HU-SN": "HU-GS", "HU-SS": "HU-TO", "HU-ST": "HU-NO", "HU-TB": "HU-KE", "HU-VM": "HU-VE", "HU-ZE": "HU-ZA"}
SEA = {"AO", "CG", "DZ", "ID", "LY", "MG", "MM", "MR", "MZ", "NA", "OM", "PA", "PH", "SD", "ST", "TL", "TT"}  # whose parts reach far out into the sea there
GEO = json.loads((OUT / "codes.json").read_text())  # of other countries, from geoBoundaries: {country: {name there: code}}
FILES = {"AO": "AGO_ADM2", "CV": "CPV_ADM1", "GW": "GNB_ADM2", "MZ": "MOZ_ADM2", "ST": "STP_ADM2", "TL": "TLS_ADM2"}
DILI = {"Cristo Rei", "Dom Aleixo", "Nain Feto", "Vera Cruz", "Metinaro"}
MACAU = {5758868: "MO-ILHA", 5758869: "MO-ILHA", 9506156: "MO-NDEU", 9506168: "MO-NDEU", 12107627: "MO-NDEU", 12107628: "MO-NDEU", 12107629: "MO-NDEU"}
# Natural Earth draws these apart; ISO 3166 counts them as part of another country, or of none
PART_OF = {"Somaliland": "SO", "Northern Cyprus": "CY", "Cyprus No Mans Area": "CY", "US Naval Base Guantanamo Bay": "CU"}
OF_THEIR_OWN = {"French Guiana": "GF", "Guadeloupe": "GP", "Martinique": "MQ", "Mayotte": "YT", "Réunion": "RE", "Caribbean Netherlands": "BQ", "Svalbard": "SJ", "Jan Mayen": "SJ", "Bouvet Island": "BV",
                "Christmas Island": "CX", "Cocos (Keeling) Islands": "CC", "Tokelau": "TK", "Ascension": "AC", "Tristan da Cunha": "TA", "Diego Garcia Naval Support Facility": "DG"}
SARK = Point(-2.361, 49.433).buffer(.020)  # too small for Natural Earth: only its place
IRELAND = {"IE-C": {"IE-G", "IE-MO", "IE-SO", "IE-RN", "IE-LM"}, "IE-U": {"IE-DL", "IE-CN", "IE-MN"}, "IE-M": {"IE-CO", "IE-KY", "IE-LK", "IE-CE", "IE-TA", "IE-WD"}}
SPAIN = {"Andalucía": "AN", "Aragón": "AR", "Asturias": "AS", "Canary Is.": "CN", "Cantabria": "CB", "Castilla y León": "CL", "Castilla-La Mancha": "CM", "Cataluña": "CT", "Ceuta": "CE", "Melilla": "ML",
         "Extremadura": "EX", "Foral de Navarra": "NC", "Galicia": "GA", "Islas Baleares": "IB", "La Rioja": "RI", "Madrid": "MD", "Murcia": "MC", "País Vasco": "PV", "Valenciana": "VC"}
# Those of ISO 3166-2 where a county of today has the same name, else X and two letters, as others do for the counties of Wales
COUNTIES = {"Aberdeenshire": "ABD", "Banffshire": "XBA", "Bedfordshire": "XBD", "Berkshire": "XBE", "Berwickshire": "XBW", "Buckinghamshire": "BKM", "Cambridgeshire": "CAM", "Cardiganshire": "CGN", "Cheshire": "XCH", "Cumberland": "XCU", "Derbyshire": "DBY", "Durham": "DUR", "East Lothian": "ELN", "Essex": "ESS", "Glamorgan": "XGL", "Gloucestershire": "GLS", "Hampshire": "HAM", "Herefordshire": "HEF", "Hertfordshire": "HRT", "Huntingdonshire": "XHU", "Kent": "KEN", "Lancashire": "LAN", "Leicestershire": "LEC", "Lincolnshire": "LIN", "Middlesex": "XMI", "Morayshire": "MRY", "Norfolk": "NFK", "Northamptonshire": "NTH", "Nottinghamshire": "NTT", "Oxfordshire": "OXF", "Rutland": "RUT", "Shropshire": "SHR", "Somerset": "SOM", "Staffordshire": "STS", "Suffolk": "SFK", "Sussex": "XSX", "Sutherland": "XSU", "Warwickshire": "WAR", "Westmorland": "XWE", "Wiltshire": "WIL", "Worcestershire": "WOR", "Yorkshire": "XYK",
            "Anglesey": "AGY", "Brecknockshire": "XBR", "Caernarfonshire": "XCR", "Caithness": "XCA", "Cornwall": "CON", "Devon": "DEV", "Dorset": "DOR", "Flintshire": "FLN", "Kirkcudbrightshire": "XKD", "Merionethshire": "XME", "Merioneth": "XME",
            "Monmouthshire": "MON", "Northumberland": "NBL", "Orkney": "ORK", "Pembrokeshire": "PEM", "Shetland": "ZET", "Surrey": "SRY"}
NATIONS = {"England": "GB-ENG", "Scotland": "GB-SCT", "Wales": "GB-WLS", "Northern Ireland": "GB-NIR"}
# The claims to Antarctica, degrees east from where to where; all of them reach the pole. Three overlap: each gets a third of what they claim
# together, every third inside its own claim (Chile 90-53 W, Argentina 74-25 W, the United Kingdom 80-20 W)
CLAIMS = {"AQ-XNO": [(-20, 45)], "AQ-XAU": [(45, 136), (142, 160)], "AQ-XFR": [(136, 142)], "AQ-XNZ": [(160, 180), (-180, -150)], "AQ-XMB": [(-150, -90)],
          "AQ-XCL": [(-90, -66.667)], "AQ-XAR": [(-66.667, -43.333)], "AQ-XGB": [(-43.333, -20)]}
PETER = Point(-90.580, -68.800)  # an island of Norway's
KM = 111.200


def read(folder, name):
    return json.loads((folder / f"{name}.geojson").read_text())["features"]


def features(folder, name):
    return [(f["properties"]["shapeName"], shape(f["geometry"]).buffer(0)) for f in read(folder, name)]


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


def towns(folder, country, places):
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
    return [(out.get(i, ""), g) for i, (_, g) in enumerate(land)]



def biggest(over, places):
    """The one of places [(name, shape)] with the most of a shape in it."""
    return max(places, key=lambda p: p[1].intersection(over).area)[0]


def world(folder):
    found = {}
    for f in read(folder, "ne_10m_admin_0_countries"):
        about = f["properties"]
        code = PART_OF.get(about["ADMIN"], about["ISO_A2_EH"])
        found.setdefault(code if code != "-99" else "", []).append(shape(f["geometry"]).buffer(0))
    for f in read(folder, "ne_10m_admin_1_states_provinces"):  # Crimea is Ukraine's for the United Nations
        if f["properties"]["iso_3166_2"] in ("UA-43", "UA-40"):
            part = shape(f["geometry"]).buffer(.003)
            found["RU"] = [g.difference(part) for g in found["RU"]]
            found["UA"].append(part)
    found = {c: unary_union(g) for c, g in found.items()}
    for f in read(folder, "ne_10m_admin_0_disputed_areas"):  # and the Golan Heights are Syria's
        if f["properties"]["BRK_NAME"] in ("Golan Heights", "UNDOF Zone", "Shebaa Farms"):
            part = shape(f["geometry"]).buffer(.003)
            found["IL"], found["SY"] = found["IL"].difference(part), unary_union([found["SY"], part])
    apart = {}
    for f in read(folder, "ne_10m_admin_0_map_subunits"):
        code = OF_THEIR_OWN.get(f["properties"]["SUBUNIT"])
        if code:
            apart.setdefault(code, []).append(shape(f["geometry"]).buffer(0))
    for code, parts in apart.items():
        part = unary_union(parts)
        near = part.buffer(.050)
        found = {c: g.difference(near) if c != code and g.intersects(near) else g for c, g in found.items()}
        found[code] = part
    found["CQ"] = SARK
    return [(c, "", tidy(g, 60)) for c, g in sorted(found.items()) if not g.is_empty]


def tidy(g, least):
    """Without islands smaller than this many square kilometres, but with the largest ones."""
    parts = sorted(getattr(g, "geoms", [g]), key=lambda p: -p.area)
    size = lambda p: p.area * KM ** 2 * math.cos(math.radians(p.centroid.y))
    return unary_union(parts[:3] + [p for p in parts[3:] if size(p) > least])


def provinces(folder, country, key):
    """Parts of a country from Natural Earth's provinces: joined where key gives them the same code."""
    out = {}
    for f in read(folder, "ne_10m_admin_1_states_provinces"):
        about = f["properties"]
        if about["iso_a2"] == country and (code := key(about)):
            code, *name = code if isinstance(code, tuple) else (code,)
            out.setdefault(code, ([], name))[0].append(shape(f["geometry"]).buffer(.0002))
    return [(code, "", unary_union(parts), *name) for code, (parts, name) in sorted(out.items())]


def britain(folder):
    nations = {n: unary_union([shape(f["geometry"]).buffer(0) for f in read(folder, "ne_10m_admin_0_map_subunits") if f["properties"]["SUBUNIT"] == n]) for n in NATIONS}
    out = [(code, "", None) for code in NATIONS.values()]
    for f in read(folder, "counties"):
        name, g = f["properties"]["NAME"], shape(f["geometry"]).buffer(0)
        code = COUNTIES.get(name)
        out.append((f"GB-{code}" if code else f"GB.{f['properties']['HCS_CODE']}", NATIONS[biggest(g, nations.items())], tidy(g, 3), *([name] if not code or code[0] == "X" and code not in ("XBR", "XCR", "XCA", "XKD", "XME") else [])))
    assert sum("." not in c for c, *_ in out) == 62, [c for c, *_ in out if "." not in c]
    return out


def former_colony(folder, country, places):
    found = towns(folder, country, places)
    if country == "IN":
        whole = next(shape(f["geometry"]).buffer(0) for f in read(folder, "ne_10m_admin_0_countries") if f["properties"]["ISO_A2_EH"] == "IN")
        found = [("", tidy(whole, 60).difference(unary_union([g for _, g in found]).buffer(.010)))] + found
    if country not in ("AO", "MZ"):
        return [(c, "", g) for c, g in found]
    parts = provinces(folder, country, lambda p: (p["iso_3166_2"], p["name"]))
    where = [(code, g) for code, _, g, _ in parts]
    return [(code, "", None, name) for code, _, _, name in parts] + [(c, biggest(g, where), g) for c, g in found]


def natural(country):
    """Which of a country's parts of today each of Natural Earth's belongs to; None for what has no code, such as some islands."""
    def key(about):
        code, name = about["iso_3166_2"], about["name"]
        if about["region"] == "Repuplika Srpska" and code != "BA-BRC":
            return "BA-SRP"
        if code == "HR-12" and shape_at(about, 17.68, 45.33):  # Požega-Slavonia, which has its neighbour's code there
            return "HR-11"
        code = {("CO-CUN", "Bogota"): "CO-DC", ("PE-LIM", "Lima Province"): "PE-LMA"}.get((code, name), CODES.get(code, code))
        return code if "~" not in code and code[:2] == country else None
    return key


def shape_at(about, x, y):
    return about["latitude"] is not None and math.hypot(about["longitude"] - x, about["latitude"] - y) < .200


def regions(folder, country):
    found = provinces(folder, country, natural(country))
    if country == "UA":  # Crimea and Sevastopol, as the United Nations see them
        found += [(c, "", g) for c, _, g in provinces(folder, "RU", lambda p: p["iso_3166_2"] if p["iso_3166_2"][:2] == "UA" else None)]
    return [(c, p, tidy(g, 8)) for c, p, g in found]


def survey(folder, country):
    """Parts from geoBoundaries, cut at the coast of Natural Earth, which the map of the world has: many of them go on into the sea."""
    codes = GEO[country]
    found = {}
    for f in read(folder, f"geo/{country}"):
        code = codes[f["properties"]["shapeName"]]
        if code:
            found[code] = unary_union([found[code], shape(f["geometry"]).buffer(0)]) if code in found else shape(f["geometry"]).buffer(0)
    land = unary_union([shape(f["geometry"]).buffer(0) for f in read(folder, "ne_10m_admin_0_countries") if PART_OF.get(f["properties"]["ADMIN"], f["properties"]["ISO_A2_EH"]) == country])
    if country == "MA":  # Western Sahara is a place of its own here
        found = {c: g.intersection(land) for c, g in found.items() if c != "MA-12"}
    return [(c, "", tidy(g, 8)) for c, g in sorted(fill(found, land, country in SEA).items())]


def fill(found, land, sea):
    """Every part cut to the land, and land that none has given to the nearest. Islands that Natural Earth does not have stay as they are."""
    out = {}
    for code, g in found.items():
        dry = g.intersection(land)
        out[code] = dry if dry.area > (0 if sea else .250) * g.area else g
    left = land.difference(unary_union(list(out.values())).buffer(1e-6))
    extra = {}
    for piece in getattr(left, "geoms", [left]):
        if piece.area > 1e-7:
            near = piece.buffer(.005)
            sharing = [(near.intersection(g).area, c) for c, g in out.items() if g.intersects(near)]
            code = max(sharing)[1] if sharing else min((g.distance(piece), c) for c, g in out.items())[1]
            if sharing or out[code].distance(piece) < .300:
                extra.setdefault(code, []).append(piece.buffer(1e-6))
    return {c: unary_union([g, *extra.get(c, [])]) for c, g in out.items()}


def antarctica(folder):
    ice = next(shape(f["geometry"]).buffer(0) for f in read(folder, "ne_10m_admin_0_countries") if f["properties"]["ISO_A2_EH"] == "AQ")
    island = next(p for p in ice.geoms if p.distance(PETER) < .100)
    out = {c: tidy(ice.difference(island).intersection(unary_union([box(w, -90, e, -60) for w, e in parts])), 60) for c, parts in CLAIMS.items()}
    return [(c, "", unary_union([g, island]) if c == "AQ-XNO" else g) for c, g in out.items()]


def shapes(folder, code, places):
    iso = lambda p: p["iso_3166_2"]
    if code in ("world", "world-fine"):
        return world(folder)
    if code == "AQ":
        return antarctica(folder)
    if code == "GB":
        return britain(folder)
    if code.endswith("-past"):
        return former_colony(folder, code[:2], places)
    if code in NATURAL:
        return regions(folder, code)
    if code in GEO:
        return survey(folder, code)
    keys = {
        "BE": lambda p: "BE-" + {"Flemish": "VLG", "Walloon": "WAL"}.get(p["region"], "BRU"),
        "ES": lambda p: "ES-" + SPAIN[p["region"]],
        "FR": lambda p: p["region_cod"].strip().replace("COR", "20R") if p["geonunit"] == "France" or p["region"] == "Corse" else None,
        "IE": lambda p: next((k for k, v in IRELAND.items() if iso(p) in v), "IE-L"),
        "IQ": lambda p: "IQ-KR" if p["region"] == "Kurdistan" else "IQ-KI" if iso(p) == "IQ-TS" else iso(p),
        "IT": lambda p: p["region_cod"],
        "NL": lambda p: None if "BQ" in iso(p) else iso(p),
        "BQ": lambda p: iso(p),
    }
    if code == "BQ":
        islands = provinces(folder, "NL", iso)
        return [("BQ-" + {"1": "BO", "2": "SA", "3": "SE"}[c[-1]], "", g) for c, _, g in islands if "BQ" in c]
    return [(c, p, tidy(g, 8), *n) for c, p, g, *n in provinces(folder, code, keys.get(code, iso))]


def write(folder, code, found, places):
    """Simplify the shapes together, so that neighbours keep the same border, and write them."""
    solid = [f for f in found if f[2] is not None]
    west, south, east, north = unary_union([max(getattr(f[2], "geoms", [f[2]]), key=lambda p: p.area) for f in solid]).bounds
    across = max((east - west) * math.cos(math.radians((south + north) / 2)), north - south) * KM  # km
    # about a pixel when the country fills a large screen and is brought closer twice
    interval, per = (4000, 500) if code == "world" else (FINE, 1000) if code == "world-fine" else (max(60, across * 1000 / 3200), 10 ** min(5, max(3, round(math.log10(400000 / across)))))
    with tempfile.TemporaryDirectory() as tmp:
        source, made = Path(tmp) / "in.json", Path(tmp) / "out.json"
        source.write_text(json.dumps({"type": "FeatureCollection", "features": [
            {"type": "Feature", "properties": {"n": n}, "geometry": mapping(f[2])} for n, f in enumerate(found) if f[2] is not None]}))
        subprocess.run([str(folder / "node_modules/.bin/mapshaper"), str(source), "snap", "-simplify", "visvalingam", "weighted", "keep-shapes", f"interval={interval}",
                        "-clean", "-o", str(made), "format=topojson", "no-quantization"], check=True, capture_output=True)
        topology = json.loads(made.read_text())
    arcs = []
    for arc in topology["arcs"]:
        points = [(round(x * per), round(y * per)) for x, y in arc]
        points = [p for i, p in enumerate(points) if not i or p != points[i - 1] or i == len(points) - 1]
        arcs.append([v for i, (x, y) in enumerate(points) for v in ((x, y) if not i else (x - points[i - 1][0], y - points[i - 1][1]))])
    kept = {s["properties"]["n"]: [s["arcs"]] if s["type"] == "Polygon" else s["arcs"] for s in next(iter(topology["objects"].values()))["geometries"] if s.get("arcs")}
    assert set(kept) == {n for n, f in enumerate(found) if f[2] is not None and (f[0] or n in kept)}, [found[n][0] for n, f in enumerate(found) if f[2] is not None and f[0] and n not in kept]
    path = OUT / f"{code}.json"
    path.write_text(json.dumps({"per": per, "arcs": arcs, "parts": [[c, p, kept.get(n, []), *name] for n, (c, p, g, *name) in enumerate(found) if c or n in kept]}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"{code}: {len(found)} parts, {sum(map(len, arcs)) // 2} points, {path.stat().st_size} bytes")


FINE = 1200  # metres, for the map of the world when it is brought closer, and for the timeline
ALL = ["world", "world-fine", "AQ", "AT", "BE", "BQ", "BR", "CA", "CH", "DE", "ES", "FR", "GB", "IE", "IQ", "IT", "NL", "US", *NATURAL, *GEO, *(f"{c}-past" for c in sorted(PAST))]


def main(folder, codes):
    places = json.loads((OUT / "places.json").read_text())
    for code in codes or ALL:
        found = shapes(folder, code, places)
        assert not {c for c in places if code == f"{c[:2]}-past"} - {f[0] for f in found}
        write(folder, code, found, places)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2:])
