#!/usr/bin/env python3
"""Write what dist/map.html shows, dist/atlas/ and the sheets of arms: dist/map-arms.webp and dist/map-overseas.webp.

The borders come from source/borders and source/caop, in degrees; map-view.js projects them. Flags of countries and
regions come from the font. The arms of towns are pictures here, without the cloth, so that they fit inside each
municipality; the whole flag that a click shows comes from the font. Needs Node.js and Playwright's Chromium for the
pictures, and shapely. --no-sheets leaves those out.
"""
import hashlib
import json
import math
import multiprocessing
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.ops import polylabel, unary_union

import draw_towns
import flag_fit
import overseas
import parishes
import picker
import portugal
from build_towns import sequence
from limits import FRAMES, UNIT

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".cache"
OUT, KM = ROOT / "dist/atlas", 111.200
ROWS = [json.loads(line.rstrip(",\n")) for line in (ROOT / "dist/picker.js").read_text("utf-8").splitlines() if line.startswith('["')]
REGIONS = json.loads((ROOT / "regions.json").read_text())  # those with their flag in Flags Revamp Regions
# The world and its parts, by their number for the United Nations. What the map shows of each at first: degrees west, south, east, north
VIEWS = {"001": [], "150": [-24, 34.500, 42, 71.500], "002": [-19, -36, 52, 38], "142": [26, -11, 146, 60], "019": [-168, -56, -34, 72], "009": [111, -48, 180, 12]}
ENGLISH = {"001": "World", "150": "Europe", "002": "Africa", "142": "Asia", "019": "Americas", "009": "Oceania"}
# Former colonies, and the last year of Portugal's rule: their towns' arms are of those days, and the map never shows them as today's
PAST = {"AO": 1975, "CV": 1975, "GW": 1974, "IN": 1961, "MO": 1999, "MZ": 1975, "ST": 1975, "TL": 1975}
WITHIN = {
    "150": "AD AL AM AT AX AZ BA BE BG BY CH CQ CY CZ DE DK EE ES FI FO FR GB GE GG GI GR HR HU IE IM IS IT JE LI LT LU LV MC MD ME MK MT NL NO PL PT RO RS RU SE SI SJ SK SM TR UA VA XK",
    "002": "AC AO BF BI BJ BW CD CF CG CI CM CV DJ DZ EG EH ER ET GA GH GM GN GQ GW IO DG KE KM LR LS LY MA MG ML MR MU MW MZ NA NE NG RE RW SC SD SH SL SN SO SS ST SZ TA TD TG TN TZ UG YT ZA ZM ZW",
    "142": "AE AF AM AZ BD BH BN BT CN CY GE HK ID IL IN IQ IR JO JP KG KH KP KR KW KZ LA LB LK MM MN MO MV MY NP OM PH PK PS QA RU SA SG SY TH TJ TL TM TR TW UZ VN YE",
    "019": "AG AI AR AW BB BL BM BO BQ BR BS BZ CA CL CO CR CU CW DM DO EC FK GD GF GL GP GS GT GY HN HT JM KN KY LC MF MQ MS MX NI PA PE PM PR PY SR SV SX TC TT US UY VC VE VG VI",
    "009": "AS AU CC CK CX FJ FM GU KI MH MP NC NF NR NU NZ PF PG PN PW SB TK TO TV UM VU WF WS"}
ENGLISH_PARTS = picker.subdivisions("en")
NEWER = json.loads((ROOT / "source/borders/names.json").read_text("utf-8"))  # parts that Unicode's names do not have yet, or have under a code that means another now
CELL, COLUMNS = (112, 136), 20
CROP = (182, 14, 386, 469)  # of the drawing: the arms with the crown and scroll
MONTHS = "January February March April May June July August September October November December".split()


# Lands that cross the borders of states, each shown whole as a place of its own: what of the world its map shows at first.
# Their parts are in source/borders/XL.json and XB.json, written by lands.py. A part wears the flag of the region or state it is in
LANDS = {"XL": [-2.300, 37.800, 9.100, 43], "XB": [-3.600, 41.800, -.600, 43.600]}


def flag_parts(draw):
    """(kind, first colour, second colour) of a flag and its arms alone."""
    cloth = []
    real = {(m, n): getattr(m, n) for m in (draw_towns, portugal) for n in ("gyronny", "quarterly") if hasattr(m, n)}

    def note(kind):
        def field(a, b, old=False):
            cloth[:] = [kind, *((b, a) if old else (a, b))]
            return ""
        return field
    try:
        for (module, name) in real:
            setattr(module, name, note(name[0].upper()))
        art = draw()
    finally:
        for (module, name), function in real.items():
            setattr(module, name, function)
    if not cloth:
        cell = re.match(r'<path d="M0 0h750v500h-750z" fill="(#\w+)"/>', art)
        assert cell, art[:120]
        cloth, art = ["P", cell[1]], art[cell.end():]
        sides = re.match(r'<path d="M0 0H750L0 500H750z" fill="(#\w+)"[^>]*/>', art)  # Lagos
        if sides:
            cloth, art = ["X", cloth[1], sides[1]], art[sides.end():]
    return cloth, art


def overseas_parts(draw):
    """(kind, its colours) of a flag of overseas.py and its arms alone."""
    noted, real = [], portugal.cloth

    def note(text):
        kind, _, colours = text.partition(" ")
        colours = [portugal.SHADES[c] for c in colours or kind]
        noted[:] = ["G", *colours[::-1]] if kind == "g" else [kind if " " in text else "P", *colours]
        return ""
    portugal.cloth = overseas.cloth = note
    try:
        return noted, draw()
    finally:
        portugal.cloth = overseas.cloth = real


def source(text):
    """The publication, in parts that every language can put together: [paper, number, series, year-month-day, supplement]."""
    if text.startswith("A later change"):
        return "later"
    supplement = re.search(r", (\d+)\w\w supplement", text)
    if supplement:
        return source(text.replace(supplement[0], "")) + [supplement[1]]
    text = re.sub(r" and \d+(?=, )| and \d+ \w+(?= \d{4}$)", "", text)  # the first of two
    found = re.fullmatch(r"(?:Portaria (\S+), )?(.+?)(?: ([\dA-Z/-]+))?(?:, (\d)\w\w series ?([A-Z]?))?, (\d+) (\w+) (\d{4})", text)
    if not found:
        return None
    _, paper, number, series, half, day, month, year = found.groups()
    return [paper, number or "", (series or "") + (half or ""), f"{year}-{MONTHS.index(month) + 1:02}-{int(day):02}"]


def lines_of(data):
    """The rings of a part's polygons in degrees, from the lines of its file."""
    lines = []
    for arc in data["arcs"]:
        x = y = 0
        points = []
        for dx, dy in zip(arc[::2], arc[1::2]):
            x, y = x + dx, y + dy
            points.append((x / data["per"], y / data["per"]))
        lines.append(points)
    return lambda ring: [p for n, i in enumerate(ring) for p in (lines[i] if i >= 0 else lines[~i][::-1])[bool(n):]]


def middle(shapes, wide=1.200):
    """The point of the largest shape that is furthest from its border: [degrees east, north, how far that is in km]. Arms are taller than wide."""
    big = max((p for s in shapes for p in getattr(s, "geoms", [s]) if p.geom_type == "Polygon"), key=lambda p: p.area)
    narrow = math.cos(math.radians(big.centroid.y)) * wide
    flat = affinity.scale(big, narrow * KM, KM, origin=(0, 0)).buffer(0)
    flat = max(getattr(flat, "geoms", [flat]), key=lambda p: p.area)
    point = polylabel(flat, max(.050, math.sqrt(flat.area) / 200))
    return [round(point.x / narrow / KM, 4), round(point.y / KM, 4), round(flat.exterior.distance(point), 2)]


def picture(code, art, box=CROP, size=1):
    x, y, w, h = box
    art = re.sub(r'(id="|url\(#|href="#)([\w-]+)', rf"\g<1>p{code}\g<2>", art)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{CELL[0] * size}" height="{CELL[1] * size}" viewBox="{x} {y} {w} {h}">{art}</svg>'


def sheet(pages, path, columns=COLUMNS, size=1):
    """Draw the pages in one picture, if they or the way to draw them changed since the last time."""
    mark = CACHE / f"sheet-{path.stem}"
    now = hashlib.sha256(repr([pages, columns, size, CELL, (ROOT / "atlas_sheet.js").read_text("utf-8")]).encode()).hexdigest()
    if path.exists() and mark.exists() and mark.read_text() == now + hashlib.sha256(path.read_bytes()).hexdigest():
        return
    with tempfile.TemporaryDirectory() as tmp:
        for i, svg in enumerate(pages):
            (Path(tmp) / f"{i}.svg").write_text(svg, "utf-8")
        subprocess.run(["node", str(ROOT / "atlas_sheet.js"), tmp, str(len(pages)), str(columns), *(str(v * size) for v in CELL), str(path)], check=True)
    CACHE.mkdir(exist_ok=True)
    mark.write_text(now + hashlib.sha256(path.read_bytes()).hexdigest())


# ---------------------------------------------------------------- Portugal, whose borders have a file of their own

TM = {"mainland": (-8.133108, 39.668258, 1, 0, 0), "azores-west": (-33, 0, .9996, 500000, 0), "azores-middle": (-27, 0, .9996, 500000, 0), "azores-east": (-27, 0, .9996, 500000, 0),
      "madeira": (-15, 0, .9996, 500000, 0), "selvagens": (-15, 0, .9996, 500000, 0)}


def degrees(east, north, lon0, lat0, k, fe, fn):
    """Back from a transverse Mercator projection of the ellipsoid GRS80, by Krüger's series."""
    a, n = 6378137, (1 / 298.257222101) / (2 - 1 / 298.257222101)
    A = a / (1 + n) * (1 + n * n / 4 + n ** 4 / 64)
    al = (n / 2 - 2 * n * n / 3 + 5 * n ** 3 / 16, 13 * n * n / 48 - 3 * n ** 3 / 5, 61 * n ** 3 / 240)
    be = (n / 2 - 2 * n * n / 3 + 37 * n ** 3 / 96, n * n / 48 + n ** 3 / 15, 17 * n ** 3 / 480)
    e = 2 * math.sqrt(n) / (1 + n)
    t = math.sinh(math.atanh(math.sin(math.radians(lat0))) - e * math.atanh(e * math.sin(math.radians(lat0))))
    x0 = math.atan(t)
    xi0 = x0 + sum(v * math.sin(2 * (j + 1) * x0) for j, v in enumerate(al))
    xi, eta = (north - fn) / (k * A) + xi0, (east - fe) / (k * A)
    x = xi - sum(v * math.sin(2 * (j + 1) * xi) * math.cosh(2 * (j + 1) * eta) for j, v in enumerate(be))
    y = eta - sum(v * math.cos(2 * (j + 1) * xi) * math.sinh(2 * (j + 1) * eta) for j, v in enumerate(be))
    conformal = math.asin(math.sin(x) / math.cosh(y))
    lat, s = conformal, math.atanh(math.sin(conformal))
    for _ in range(6):
        lat = math.asin(math.tanh(s + e * math.atanh(e * math.sin(lat))))
    return lon0 + math.degrees(math.atan2(math.sinh(y), math.cos(x))), math.degrees(lat)


def caop(name):
    """The borders of a file of source/caop in degrees."""
    limits, per = json.loads((ROOT / "source/caop" / name).read_text()), 4000
    arcs = []
    for arc in limits["arcs"]:
        x = y = 0
        points = []
        for dx, dy in zip(arc[::2], arc[1::2]):
            x, y = x + dx, y + dy
            points.append((x, y))
        frame = next(n for n, (l, t, w, h) in list(limits["frames"].items())[::-1] if l - 1 <= points[0][0] <= l + w + 1 and t - 1 <= points[0][1] <= t + h + 1)
        _, (west, _, _, north), (left, top) = FRAMES[frame]
        out = []
        for x, y in points:
            lon, lat = degrees((x * UNIT / 1000 - left + west) * 1000, (north + top - y * UNIT / 1000) * 1000, *TM[frame])
            out.append((round(lon * per), round(lat * per)))
        arcs.append([v for i, p in enumerate(out) for v in (p if not i else (p[0] - out[i - 1][0], p[1] - out[i - 1][1]))])
    return per, arcs, limits["towns"]


def portuguese():
    """Portugal, with districts and islands between the country and its municipalities."""
    per, arcs, limits = caop("limits.json")
    groups, towns = {}, []
    for code, (district, polygons) in limits.items():
        if code < "PT-3":
            group = code[:5]
            groups[group] = [group, "", [], district]
        else:
            region = "PT-30" if code < "PT-4" else "PT-20"
            groups.setdefault(region, [region, "", []])
            group = f"PT.{code[3:5]}"
            groups[group] = [group, region, [], district]
        towns.append([code, group, polygons])
    return {"per": per, "arcs": arcs, "parts": [*groups.values(), *towns]}


def parish_files():
    """{district or island: its parishes}, each a file that the map fetches when one of the municipalities in it opens."""
    per, arcs, limits = caop("parishes.json")
    files = {}
    for code, (name, polygons) in limits.items():
        file = files.setdefault(code[:5], {"per": per, "arcs": [], "parts": [], "number": {}})
        mine = lambda i: file["number"].setdefault(i, len(file["number"]))
        file["parts"].append([code, code[:7], [[[mine(i) if i >= 0 else ~mine(~i) for i in ring] for ring in p] for p in polygons], name])
    for file in files.values():
        file["arcs"] = [arcs[i] for i in file.pop("number")]
    return files


def land_files():
    """{part of the Catalan or Basque lands: its municipalities}, each a file that the map fetches when one of its comarques opens, or the part itself."""
    files = {}
    for land in LANDS:
        data = json.loads((ROOT / f"source/lands/towns-{land}.json").read_text("utf-8"))
        for code, up, polygons, name, part in data["parts"]:
            file = files.setdefault(part, {"per": data["per"], "arcs": [], "parts": [], "number": {}})
            mine = lambda i: file["number"].setdefault(i, len(file["number"]))
            file["parts"].append([code, up, [[[mine(i) if i >= 0 else ~mine(~i) for i in ring] for ring in p] for p in polygons], name])
        for part in {row[4] for row in data["parts"]}:
            files[part]["arcs"] = [data["arcs"][i] for i in files[part].pop("number")]
    return files


# ---------------------------------------------------------------- names

def flags_of_font():
    """{code: its flag taken apart, see flag_fit.py}. Kept in .cache, since it takes half a minute."""
    mark = hashlib.sha256(b"".join((ROOT / f).read_bytes() for f in ("dist/FlagsRevamp.ttf", "dist/FlagsRevampRegions.ttf", "flag_fit.py"))).hexdigest()[:16]
    cache = ROOT / f".cache/fit-{mark}.json"
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        for old in cache.parent.glob("fit-*.json"):
            old.unlink()
        regions, alone = ROOT / "dist/FlagsRevampRegions.ttf", [c for c in REGIONS if REGIONS[c].get("map_only")]  # those are in the font of the page alone
        jobs = [([(r[0], r[3]) for r in ROWS if r[2] in ("Countries", "Regions") and r[3]], flag_fit.FONT)]
        jobs += [([(sequence(c), c) for c in REGIONS if c not in alone][i::4], regions) for i in range(4)] + [([(sequence(c), c)], ROOT / f"dist/towns/{c[:2]}.woff2") for c in alone]
        with multiprocessing.Pool(4) as pool:
            found = {c: box for part in pool.starmap(flag_fit.flags, jobs, 1) for c, box in part.items()}
        cache.write_text(json.dumps({c: found[c] for rows, _ in jobs[:1] for _, c in rows} | {c: found[c] for c in REGIONS}))
    return json.loads(cache.read_text())


HISTORY = (*sorted(p.stem for p in (ROOT / "regions").glob("XH-*.svg")), "UN", "SU", "YU")  # the other flags of the timeline, see history.py

# Places whose flag has another code. French Guiana: the flag that its council adopted in 2010, where the emoji GF is the flag of France.
# The claims to Antarctica: the flag of their country, or of the province or territory they belong to there; Marie Byrd Land is nobody's
WEARS = {"GF": "FR-973", "MQ": "FR-972", "AQ-XNO": "NO", "AQ-XAU": "AU", "AQ-XNZ": "NZ", "AQ-XFR": "TF", "AQ-XCL": "CL-MA", "AQ-XAR": "AR-V",
         "XL-CT": "ES-CT", "XL-VC": "ES-VC", "XL-IB": "ES-IB", "XL-AD": "AD", "XL-CN": "ES-CT", "XL-FR": "ES-AR", "XB-PV": "ES-PV", "XB-NC": "ES-NC", "XB-LA": "FR-XLA", "XB-NB": "FR-XNB", "XB-ZU": "FR-XSO"}


def names_in(lang, codes):
    """{code: name} for the codes of the map in a language of the website, where one is known."""
    own = json.loads((ROOT / f"translations/names-{lang}.json").read_text("utf-8")) if lang in picker.TRANSLATED else {}
    parts, lands = picker.subdivisions({"pt-BR": "pt"}.get(lang, lang)), picker.territories(lang) if lang != "en" else {}
    out = {}
    local = {}
    if lang in picker.TRANSLATED:
        text = (ROOT / f"dist/names-{lang}.js").read_text("utf-8")
        local = json.loads(re.sub(r",\s*\}$", "}", text[text.index("{"):text.rindex("}") + 1]))
    known = {code: (text, name, pt, more) for text, name, group, code, pt, _, *more in ROWS if group in ("Countries", "Regions")}
    for code in codes:
        if code in known:
            text, name, pt, more = known[code]
            out[code] = {"en": name, "pt": pt, "pt-BR": more[1] if len(more) > 1 else pt}.get(lang) or local.get(text, [name])[0]
        elif newer := NEWER["every language"].get(code) or NEWER.get(lang, {}).get(code):
            out[code] = newer
        elif "-" in code and (found := parts.get(NEWER["code in Unicode"].get(code, code).replace("-", ""))):
            out[code] = picker.clean(lang, found)
        elif "-" in code and lang != "en" and (found := ENGLISH_PARTS.get(NEWER["code in Unicode"].get(code, code).replace("-", ""))):
            out[code] = picker.clean("en", found)
    for code in VIEWS:
        out[code] = lands[code] if lands else ENGLISH[code]
    return out


def write(name, text):
    (OUT / name).write_text(text, "utf-8")


def compact(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def main():
    OUT.mkdir(exist_ok=True)
    sources = (ROOT / "source/borders/README.md").read_text("utf-8")
    write("borders.txt", "Where the borders of the map come from. All were simplified, and some joined or cut.\n\n" + sources[sources.index("| File"):sources.index("\n\n`codes.json`")].replace(".json`", ".js`") + "\n\nWithout a line here: Natural Earth, public domain.\n")
    boxes = flags_of_font()
    towns = {c: t | {"font": "Flags Revamp Towns"} for c, t in json.loads((ROOT / "towns.json").read_text()).items()} | json.loads((ROOT / "overseas.json").read_text())
    draw = {f"PT-{c}": d for c, d in portugal.T.items()} | {c: d for c, d in draw_towns.TOWNS.items() if len(c) == 7} | {c: d for c, d in overseas.T.items() if towns[c]["kind"] != "territory"}
    files = {p.stem: json.loads(p.read_text()) for p in sorted((ROOT / "source/borders").glob("*.json")) if p.stem not in ("places", "codes", "names")} | {"PT": portuguese()}
    for c in PAST:  # today's provinces are not those of colonial times: the towns are parts of the colony itself
        files[f"{c}-past"]["parts"] = [[code if code in towns else "", "", polygons, *(name if code in towns else [])] for code, _, polygons, *name in files[f"{c}-past"]["parts"] if polygons]
    local = parish_files() | (nearby := land_files())
    towns |= json.loads((ROOT / "parishes.json").read_text())
    draw |= {f"PT-{c}": d for c, d in parishes.everything().items()}
    files |= local
    pages, tree, drawn, inner = {"PT": [], "": []}, [], set(), {}
    middles = {}
    for country in sorted(files, key=lambda c: (not c.startswith("world"), c)):
        data, base = files[country], country[:2]
        whole = "" if base == "wo" else f"{base}~" if country.endswith("-past") else country  # what the parts are parts of
        ring = lines_of(data)
        shape_of = {}
        rows = []
        for code, parent, polygons, *name in data["parts"]:
            if polygons:
                solid = []
                for p in polygons:
                    rings = [r for r in map(ring, p) if len(r) > 3]
                    if rings:
                        solid.append(Polygon(rings[0], rings[1:]).buffer(0))
                solid = [s for s in solid if not s.is_empty]
                shape_of[code] = solid
                shape_of.setdefault(parent, []).extend(solid) if parent else None
                up = next((r[1] for r in data["parts"] if r[0] == parent), "") if parent else ""
                shape_of.setdefault(up, []).extend(solid) if up else None
        for code, parent, polygons, *name in data["parts"]:
            mid = middle([unary_union(shape_of[code])] if not polygons else shape_of[code]) if code and shape_of.get(code) else [0, 0, 0]
            if country == "world":
                middles[code] = mid
            elif country == "world-fine" and code in middles and any(s.covers(Point(middles[code][:2])) for s in shape_of.get(code) or []):
                mid = middles[code]  # so names and flags stay where they are when this file comes
            row = [code, parent, polygons, mid]
            flag = WEARS.get(code, code) if code.startswith("X") else code
            main = boxes[flag][4] if flag in boxes and code != "AQ" and len(boxes[flag]) > 1 else 0
            if main and shape_of.get(code):  # where the land has most room for something with these proportions
                row.append(middle([unary_union(shape_of[code])] if not polygons else shape_of[code], (main[3] - main[1]) / (main[2] - main[0])))
            if code in draw:
                known, pile = towns[code], pages.setdefault(code[:7] if country in local else country if base == "PT" else "", [])
                cloth, art = flag_parts(draw[code]) if base == "PT" else overseas_parts(draw[code])
                row += [cloth, len(pile), source(known["description"])]
                pile.append(picture(code[3:] if base == "PT" else code, art, (75, -115, 600, 729) if base == "MO" else CROP, 2 if country in local else 1))
                drawn.add(code)
            rows.append(row + name if country in local else row)
            if code and country != "world-fine":  # the same lands once more, for a closer look
                known = towns.get(code)
                if country in local:
                    inner.setdefault(parent, []).append([code if country in nearby else code[7:], name[0]])
                    continue
                tree.append([code, parent or whole, known["name"] if known else name[0] if name else 0, *([known["today"]] if known and known.get("today", known["name"]) != known["name"] else [])])
        if country == "PT":  # districts have no flags: they wear the one of their capital, which has the same name
            for row in rows:
                if re.fullmatch(r"PT-\d\d", row[0]) and row[0] < "PT-20":
                    name = next(p[3] for p in data["parts"] if p[0] == row[0])
                    capital, = [r for r in rows if r[1] == row[0] and towns[r[0]]["name"] == name]
                    row += [*capital[4:7], capital[0]]
        write(f"{country}.js", f"ATLAS.got({json.dumps(country.removesuffix('-fine'))}, " + compact({"per": data["per"], "arcs": data["arcs"], "parts": rows, **({"sheet": "map-arms.webp" if country == "PT" else "map-overseas.webp"} if any(len(r) > 4 for r in rows) and country not in local else {})}) + ");\n")
    assert drawn == set(draw), drawn ^ set(draw)
    tree += [[c, "", 0] for c in LANDS]
    codes = [t[0] for t in tree]
    assert len(set(codes)) == len(codes)
    lands = {c for c, up, *_ in tree if not up and c not in LANDS}
    within = {c for v in WITHIN.values() for c in v.split()}
    assert within <= lands and lands - within == {"AQ", "BV", "HM", "TF"}, (within - lands, lands - within)
    more = {c: [k for k, t in towns.items() if t["kind"] == "territory" and k[:2] == c] for c in {k[:2] for k, t in towns.items() if t["kind"] == "territory"}}
    shown = {c for c in codes if c in boxes}
    print("flags without a place on the map:", *sorted(set(boxes) - shown))
    head = {"tree": tree, "flags": {c: boxes[c] for c in dict.fromkeys([*codes, *WEARS.values(), *HISTORY]) if c in boxes}, "apart": sorted(set(REGIONS) & (shown | set(WEARS.values()) | set(HISTORY))), "files": sorted(set(files) - {"world", "world-fine"} - set(local)), "wears": WEARS, "past": PAST, "more": dict(sorted(more.items())), "cell": CELL, "columns": COLUMNS, "views": VIEWS, "within": {k: v.split() for k, v in WITHIN.items()}, "lands": LANDS}
    head["inner"] = {c: len(p) for c, p in inner.items()}
    head["views"] = {**VIEWS, "past": [-30, -32, 132, 32]}
    assert set(PAST) == set(more)
    write("tree.js", "// Written by atlas.py. Every place on the map: code, what it is part of, name, name today. Then the box of each flag in the font.\nconst TREE = " + compact(head) + ";\n")
    write("parishes.js", "// Written by atlas.py. The names of the parishes of Portugal, from CAOP 2025 (Direção-Geral do Território, CC BY 4.0): by municipality.\nATLAS.parishes(" + compact({c: p for c, p in inner.items() if c[:2] == "PT"}) + ");\n// The municipalities of the Catalan and Basque lands, from their own registers: see borders.txt.\nATLAS.parishes(" + compact({c: p for c, p in inner.items() if c[:2] != "PT"}) + ");\n")
    for lang in ("en", "pt", "pt-BR", *picker.TRANSLATED):
        names = names_in(lang, codes)
        lost = [c for c, _, name, *_ in tree if not name and c not in names]
        assert not lost, (lang, lost)
        write(f"names-{lang}.js", "// Written by atlas.py. Names: Unicode CLDR (Unicode License).\nconst NAMES = " + compact(names) + ";\n")
    if "--no-sheets" not in sys.argv:
        (ROOT / "dist/arms").mkdir(exist_ok=True)
        with ThreadPoolExecutor(3) as pool:  # those of the parishes are larger, since they are seen from nearer
            list(pool.map(lambda p: sheet(p[1], ROOT / f"dist/arms/{p[0]}.webp", 5, 2) if len(p[0]) > 2 else sheet(p[1], ROOT / f"dist/{'map-arms' if p[0] else 'map-overseas'}.webp"), pages.items()))
    print(len(tree), "places,", len(shown), "flags,", sum(p.stat().st_size for p in OUT.iterdir()), "bytes in dist/atlas")


if __name__ == "__main__":
    main()
