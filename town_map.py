#!/usr/bin/env python3
"""Write what dist/map.html shows: dist/map.js (borders, names and the colours of the flags) and dist/map-arms.webp;
and the same for dist/map-overseas.html: dist/map-overseas.js and dist/map-overseas.webp.

The arms are pictures here, without the cloth, so that they fit inside each municipality. The whole flag that a click
shows comes from the font. Needs Node.js and Playwright's Chromium for the pictures.
"""
import json
import math
import re
import subprocess
import tempfile
from pathlib import Path

import draw_towns
import overseas
import portugal

ROOT = Path(__file__).resolve().parent
CELL, COLUMNS = (112, 136), 20
CROP = (182, 14, 386, 469)  # of the drawing: the arms with the crown and scroll
MONTHS = "January February March April May June July August September October November December".split()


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


def centre(rings):
    """The point of a shape that is furthest from its border, and how far that is."""
    edges = [(a, b) for ring in rings for a, b in zip(ring, ring[1:])]

    def room(x, y):
        inside, near = False, math.inf
        for (ax, ay), (bx, by) in edges:
            if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
                inside = not inside
            dx, dy = bx - ax, by - ay
            t = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy or 1)))
            # the arms are taller than they are wide
            near = min(near, math.hypot((ax + t * dx - x) * 1.200, ay + t * dy - y))
        return near if inside else -near
    xs, ys = [p[0] for r in rings for p in r], [p[1] for r in rings for p in r]
    step = max(max(xs) - min(xs), max(ys) - min(ys)) / 14
    best = max((room(x * step + min(xs), y * step + min(ys)), x * step + min(xs), y * step + min(ys)) for x in range(15) for y in range(15))
    while step > 2:
        step /= 2
        best = max([best] + [(room(best[1] + i * step, best[2] + j * step), best[1] + i * step, best[2] + j * step) for i in (-1, 0, 1) for j in (-1, 0, 1)])
    return [round(best[1]), round(best[2]), round(best[0])]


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


def points_of(arcs):
    lines = []
    for arc in arcs:
        x = y = 0
        points = []
        for dx, dy in zip(arc[::2], arc[1::2]):
            x, y = x + dx, y + dy
            points.append((x, y))
        lines.append(points)
    return lambda ring: [p for n, i in enumerate(ring) for p in (lines[i] if i >= 0 else lines[~i][::-1])[bool(n):]]


def largest(polygons, join):
    return max(polygons, key=lambda p: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(join(p[0]), join(p[0])[1:]))))


def picture(code, art, box=CROP):
    x, y, w, h = box
    art = re.sub(r'(id="|url\(#|href="#)([\w-]+)', rf"\g<1>p{code}\g<2>", art)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{CELL[0]}" height="{CELL[1]}" viewBox="{x} {y} {w} {h}">{art}</svg>'


def sheet(pages, path):
    with tempfile.TemporaryDirectory() as tmp:
        for i, svg in enumerate(pages):
            (Path(tmp) / f"{i}.svg").write_text(svg, "utf-8")
        subprocess.run(["node", str(ROOT / "town_map.js"), tmp, str(len(pages)), str(COLUMNS), *map(str, CELL), str(path)], check=True)


def colonies():
    names = json.loads((ROOT / "overseas.json").read_text())
    countries = ["AO", "CV", "GW", "MZ", "ST", "IN", "MO", "TL"]
    arcs, land, rows, pages = [], [], [], []
    for d, country in enumerate(countries):
        limits, first = json.loads((ROOT / f"source/overseas/{country}.json").read_text()), len(arcs)
        join = points_of(limits["arcs"])
        arcs += limits["arcs"]
        move = lambda a: [move(b) for b in a] if isinstance(a, list) else a + first if a >= 0 else a - first
        for code, polygons in limits["land"]:
            if not code:
                land.append([d, move(polygons)])
                continue
            flag, art = overseas_parts(overseas.T[code])
            town = names[code]
            middle = centre([join(r) for r in largest(polygons, join)])
            rows.append([code, town["name"], d, flag, middle, move(polygons), source(town["description"]), *([town["today"]] if town["today"] != town["name"] else [])])
            pages.append(picture(code, art, (75, -115, 600, 729) if country == "MO" else CROP))
    assert {r[0] for r in rows} == {c for c, t in names.items() if t["kind"] != "territory"}
    sheet(pages, ROOT / "dist/map-overseas.webp")
    data = {"cell": CELL, "columns": COLUMNS, "sheet": "map-overseas.webp", "countries": countries, "frames": {}, "arcs": arcs, "land": land, "towns": rows}
    (ROOT / "dist/map-overseas.js").write_text(
        "// Written by town_map.py. Borders, simplified, each country at its own scale: source/overseas/README.md names their makers and licences.\n"
        "// Those of Cabo Verde, Guinea-Bissau, Macau, and São Tomé and Príncipe are (c) OpenStreetMap contributors, under the ODbL 1.0.\n"
        "// A town: code, name, country, flag, [middle x, y, room], shapes, [paper, number, series, date, supplement] of the description, name today.\nconst MAP = "
        + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", "utf-8")
    print(len(rows), "towns,", *(f"{p} {(ROOT / 'dist' / p).stat().st_size}" for p in ("map-overseas.js", "map-overseas.webp")))


def main():
    limits = json.loads((ROOT / "source/caop/limits.json").read_text())
    names = json.loads((ROOT / "towns.json").read_text())
    draw = {f"PT-{c}": d for c, d in portugal.T.items()} | {c: d for c, d in draw_towns.TOWNS.items() if len(c) == 7}
    assert set(draw) == set(limits["towns"])
    join = points_of(limits["arcs"])
    rows, pages = [], []
    districts = sorted({t[0] for c, t in limits["towns"].items() if c < "PT-3"}) + [i for i in dict.fromkeys(t[0] for c, t in limits["towns"].items() if c > "PT-3")]
    for code, (district, polygons) in limits["towns"].items():
        cloth, art = flag_parts(draw[code])
        rows.append([code[3:], names[code]["name"], districts.index(district), cloth, centre([join(r) for r in largest(polygons, join)]), polygons, source(names[code]["description"])])
        pages.append(picture(code[3:], art))
    sheet(pages, ROOT / "dist/map-arms.webp")
    data = {"cell": CELL, "columns": COLUMNS, "unit": limits["unit"], "frames": limits["frames"], "districts": districts, "arcs": limits["arcs"], "towns": rows}
    (ROOT / "dist/map.js").write_text(
        "// Written by town_map.py. Borders: Direção-Geral do Território, CAOP 2025, CC BY 4.0, simplified; the islands are moved closer.\n"
        "// A town: code, name, district, flag, [middle x, y, room], shapes, [paper, number, series, date] of the description of its arms.\nconst MAP = "
        + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", "utf-8")
    print(len(rows), "towns,", *(f"{p} {(ROOT / 'dist' / p).stat().st_size}" for p in ("map.js", "map-arms.webp")))


if __name__ == "__main__":
    main()
    colonies()
