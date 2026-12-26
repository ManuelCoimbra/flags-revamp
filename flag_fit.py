"""Take the flags of the font apart, so that the map can fit them to a country without stretching what is on them.

The cloth is every shape that reaches the edge of the flag: stripes, triangles, crosses, cantons. It can take any
proportions, as a banner does. The charges are all the others: stars, arms, seals, letters. They keep their own
proportions, and the largest moves to where the land has most room. Only the outline of a charge is written here; the
map cuts its picture out of the flag in the font.
"""
import math
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from shapely.geometry import MultiPoint, Polygon, box
from shapely.ops import unary_union

FONT = Path(__file__).parent / "dist/FlagsRevamp.ttf"
# Crosses whose arms have to stay equally thick
CROSS = set("GB NO SE DK FI IS FO AX SJ BV GE DO GG GB-ENG GB-ORK GB-ZET GB-PEM GB-DEV GB-CON GB-XCA GB-NBL IT-42 CH DM".split())
WHOLE = {"NP", "IT-34"}  # not a rectangle; ornaments from edge to edge


def flat(value):
    """The contours of a glyph as lists of points."""
    out = []
    for op, args in value:
        if op == "moveTo":
            out.append([args[0]])
        elif op == "lineTo":
            out[-1].append(args[0])
        elif op == "qCurveTo":
            points = list(args)
            if points[-1] is None:  # a contour of curves only
                points = points[:-1]
                points.append(((points[0][0] + points[-1][0]) / 2, (points[0][1] + points[-1][1]) / 2))
                out.append([points[-1]])
            start = out[-1][-1]
            for i, control in enumerate(points[:-1]):
                end = points[-1] if i == len(points) - 2 else ((control[0] + points[i + 1][0]) / 2, (control[1] + points[i + 1][1]) / 2)
                out[-1] += [tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(start, control, end)) for t in (.25, .5, .75, 1)]
                start = end
    return [c for c in out if len(c) > 2]


def flags(rows, path=FONT):
    """{code: [box in thousandths of the letters' size, cloth, charges, main]} for (text, code) of flags."""
    font = TTFont(path)
    shaper, order, glyphs, em = hb.Font(hb.Face(hb.Blob.from_file_path(str(path)))), font.getGlyphOrder(), font.getGlyphSet(), font["head"].unitsPerEm
    table, palette = font["COLR"].table, font["CPAL"].palettes[0]
    layers = {r.BaseGlyph: table.LayerRecordArray.LayerRecord[r.FirstLayerIndex:r.FirstLayerIndex + r.NumLayers] for r in table.BaseGlyphRecordArray.BaseGlyphRecord}
    out = {}
    for text, code in rows:
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(shaper, buffer)
        names = [order[i.codepoint] for i in buffer.glyph_infos]
        assert len(names) == 1, code
        pieces = []
        for layer in layers[names[0]]:
            pen = DecomposingRecordingPen(glyphs)
            glyphs[layer.LayerGlyph].draw(pen)
            colour = palette[layer.PaletteIndex]
            pieces += [("#%02x%02x%02x" % (colour.red, colour.green, colour.blue), [(x * 1000 / em, y * 1000 / em) for x, y in c]) for c in flat(pen.value)]
        out[code] = apart(code, pieces)
    return out


def apart(code, pieces):
    xs, ys = [p[0] for _, c in pieces for p in c], [p[1] for _, c in pieces for p in c]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    w, h, near = x1 - x0, y1 - y0, .006 * (y1 - y0)
    size = [round(v) for v in (x0, y0, x1, y1)]
    if code in WHOLE:
        return [size]
    if code == "GL":  # the disc has the colours of the cloth the other way round, and stays round
        white, red = "#ffffff", next(c for c, _ in pieces if c != "#ffffff")
        across, down = round(w), round(h)
        disc = [round(v) for n in range(48) for v in (w * 7 / 18 + h / 3 * math.cos(n * math.pi / 24), h / 2 + h / 3 * math.sin(n * math.pi / 24))]
        band = lambda a, b: [0, a, across, a, across, b, 0, b]
        return [size, "axis", [[white, band(0, down)], [red, band(round(h / 2), down)]], [disc], [min(disc[::2]), min(disc[1::2]), max(disc[::2]), max(disc[1::2])]]
    cloth, inside = [], []
    for colour, points in pieces:
        points = [(x - x0, y1 - y) for x, y in points]
        px, py = [p[0] for p in points], [p[1] for p in points]
        b = min(px), min(py), max(px), max(py)
        plain = len(points) < 7 and b[2] - b[0] > .7 * w and b[3] - b[1] > .7 * h and Polygon(points).buffer(0).area > .97 * (b[2] - b[0]) * (b[3] - b[1])
        if plain or b[0] < near or b[1] < near or b[2] > w - near or b[3] > h - near:
            cloth.append((colour, [(0 if x < near else w if x > w - near else x, 0 if y < near else h if y > h - near else y) for x, y in points]))
        else:
            inside.append(Polygon(points).buffer(0))
    if sum(len(c) for _, c in cloth) > 700:  # too detailed to change
        return [size]
    # Shapes that touch or nearly touch are one charge
    groups = []
    joined = unary_union([p.buffer(.022 * h) for p in inside if not p.is_empty])
    for part in getattr(joined, "geoms", [joined]):
        if not part.is_empty:
            own = unary_union([p for p in inside if not p.is_empty and part.contains(p.representative_point())])
            line = own.buffer(.022 * h).buffer(-.018 * h)
            groups.append(unary_union([Polygon(p.exterior).simplify(.0035 * h) for p in getattr(line, "geoms", [line])]))
    out = []
    for colour, points in cloth:
        line = Polygon(points).simplify(.0015 * h) if len(points) > 12 else None
        out.append([colour, [round(v) for p in (line.exterior.coords[:-1] if line and line.geom_type == "Polygon" and not line.is_empty else points) for v in p]])
    axis = all(abs(c[i] - c[i - 2]) < 2 or abs(c[i + 1] - c[i - 1]) < 2 for _, c in out for i in range(0, len(c), 2))
    charges = [[round(v) for p in part.exterior.coords[:-1] for v in p] for g in groups for part in getattr(g, "geoms", [g])]
    # The main charge: all of them together on a plain cloth, else a large one or one in the middle
    main, kind = None, "axis" if axis else "free"
    colours = {c for c, _ in out}
    if groups and len(colours) == 1:
        # an ornament along a whole side stays there: Kazakhstan's
        side = lambda b: b[3] - b[1] > .7 * h and b[2] - b[0] < .3 * w or b[2] - b[0] > .7 * w and b[3] - b[1] < .3 * h
        main, kind = box(*unary_union([g for g in groups if not side(g.bounds)] or groups).bounds), "plain"
    elif groups:
        big = max(groups, key=lambda g: g.area)
        m = big.centroid
        if big.area > .5 * sum(g.area for g in groups) and (abs(m.x / w - .5) < .17 or big.area > .16 * w * h) and big.area > .008 * w * h:
            main = big
    b = [round(v) for v in main.bounds] if main else 0
    return [size, kind + ("+" if code in CROSS else ""), out, charges, b]
