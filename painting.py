"""Turning pictures into COLR version 0 layers: solid shapes, one glyph each, painted in order."""
import math

import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib.tables.ttProgram import Program

import shapes

MIN_AREA = 4  # smallest contour kept, by its box in square units: 2 by 2, on a flag 1800 high
CURVE_ERROR = 0.4
COLOUR_MERGE = 5  # largest per-channel difference treated as the same colour


def scales(m):
    """The least and greatest stretch of an affine transform."""
    a, b, c, d = m[:4]
    e, f = math.hypot(a + d, b - c), math.hypot(a - d, b + c)
    return max(1e-9, abs(e - f) / 2), (e + f) / 2


def close(a, b):
    return a[3] == b[3] and max(abs(x - y) for x, y in zip(a, b)) <= COLOUR_MERGE


def visible(contour):
    """Not a speck. (Its own area would not tell: that is zero for a contour that crosses itself.)"""
    x0, y0, x1, y1 = contour.bounds
    return (x1 - x0) * (y1 - y0) >= MIN_AREA


def gradient(stops, step, place, line=None, circles=None):
    """A function that splits a path into [(colour, path)] of solid colours.

    stops: [(offset, rgba)] in order. step: the colour change between two pieces. place: an affine transform.
    line: (x0, y0, x1, y1), or circles: (x0, y0, r0, x1, y1, r1).
    Each piece is painted over a part of the one before, so that no seams show between them."""

    def colour(t):
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t < t1:
                return tuple(round(a + (b - a) * (t - t0) / (t1 - t0)) for a, b in zip(c0, c1))
        return stops[0][1] if t < stops[0][0] else stops[-1][1]

    edges = {stops[0][0]}  # where the colour changes, from the start to the end
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        n = max(1, -(-max(abs(a - b) for a, b in zip(c0, c1)) // step))
        edges.update(t0 + (t1 - t0) * i / n for i in range(n + 1))
    edges = sorted(edges)
    steps = [(edges[-1], stops[-1][1])]  # (up to here, this colour), from the end to the start
    steps += [(t1, colour((t0 + t1) / 2)) for t0, t1 in reversed(list(zip(edges, edges[1:])))]
    steps.append((edges[0], stops[0][1]))

    def region(t):
        """The part of the plane where the gradient is before t."""
        path = pathops.Path()
        pen = TransformPen(path.getPen(), tuple(place))
        if line:
            x, y, x1, y1 = line
            dx, dy = x1 - x, y1 - y
            far = 40000 / max(1e-9, math.hypot(dx, dy) * min(scales(place)))
            corners = [(t, -far), (t, far), (t - far, far), (t - far, -far)]
            points = [(x + dx * u - dy * v, y + dy * u + dx * v) for u, v in corners]
            pen.moveTo(points[0])
            for q in points[1:]:
                pen.lineTo(q)
        else:
            x0, y0, r0, x1, y1, r1 = circles
            cx, cy, r = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r0 + (r1 - r0) * t
            k = .5522847 * r
            pen.moveTo((cx + r, cy))
            pen.curveTo((cx + r, cy + k), (cx + k, cy + r), (cx, cy + r))
            pen.curveTo((cx - k, cy + r), (cx - r, cy + k), (cx - r, cy))
            pen.curveTo((cx - r, cy - k), (cx - k, cy - r), (cx, cy - r))
            pen.curveTo((cx + k, cy - r), (cx + r, cy - k), (cx + r, cy))
        pen.closePath()
        return path

    usable = lambda t: not (circles and circles[2] + (circles[5] - circles[2]) * t <= 0)
    clear = any(c[3] < 255 for _, c in steps)
    # See-through steps must not simply overlap. If each is less see-through than the one around it, thinner paint
    # that adds up to the right colour does it. Otherwise they are cut apart, which can leave faint seams.
    inward = added_up([c for _, c in steps]) if clear else None
    outward = added_up([c for _, c in reversed(steps)]) if clear and not inward else None

    def split(shape):
        empty = lambda p: not any(True for _ in p.contours)
        if outward:
            pieces = [(outward[0], shape)]
            for (t, _), c in zip(reversed(steps[1:]), outward[1:]):
                pieces.append((c, shapes.combine(pathops.PathOp.DIFFERENCE, shape, region(t)) if usable(t) else shape))
            return [(c, p) for c, p in pieces if not empty(p)]
        if inward:
            pieces = [(inward[0], shape)]
            for (t, _), c in zip(steps[1:], inward[1:]):
                if usable(t):
                    pieces.append((c, shapes.combine(pathops.PathOp.INTERSECTION, shape, region(t))))
            return [(c, p) for c, p in pieces if not empty(p)]
        # Each step reaches under the next one, but not further: many smooth edges on top of each other look jagged.
        areas = [None] + [region(t) for t, _ in steps[1:] if usable(t)]
        reach = 1 if clear else 2
        pieces = []
        for i, area in enumerate(areas):
            piece = shapes.combine(pathops.PathOp.INTERSECTION, shape, area) if area else shape
            if i + reach < len(areas) and not empty(piece):
                piece = shapes.combine(pathops.PathOp.DIFFERENCE, piece, areas[i + reach])
            pieces.append((steps[i][1], piece))
        return [(c, p) for c, p in pieces if not empty(p)]
    return split


def added_up(colours):
    """Colours that give these when each is painted over all before it, or None if there are none."""
    out, below = [], (0, 0, 0, 0)
    for c in colours:
        a, b = c[3] / 255, below[3] / 255
        if a < b:
            return None
        alpha = (a - b) / (1 - b) if b < 1 else 1
        if alpha * 255 < .5:
            if max(abs(x - y) for x, y in zip(c, below)) > 12 and a:
                return None
            out.append((*c[:3], 0))
            continue
        mixed = [(x * a - y * b * (1 - alpha)) / alpha for x, y in zip(c[:3], below)]
        if min(mixed) < -12 or max(mixed) > 267:
            return None
        out.append((*(min(255, max(0, round(x))) for x in mixed), round(alpha * 255)))
        below = c
    return out


def flattened(pieces, alpha):
    """[(colour, path)] as a group that is see-through as a whole: what is covered inside it does not shine through."""
    kept = []
    for colour, path in pieces:
        if kept and colour[3] == 255 and close(kept[-1][0], colour):  # steps too fine to see
            outside = shapes.combine(pathops.PathOp.DIFFERENCE, path, kept[-1][1])
            if abs(outside.area) <= .005 * abs(path.area):
                continue
        kept.append((colour, path))
    result = []
    for i, (colour, path) in enumerate(kept):
        for over, cover in kept[i + 1:]:
            b, c = path.bounds, cover.bounds
            if over[3] == 255 and b[0] < c[2] and c[0] < b[2] and b[1] < c[3] and c[1] < b[3]:
                path = shapes.combine(pathops.PathOp.DIFFERENCE, path, cover)
                if not any(True for _ in path.contours):
                    break
        else:
            result.append(((*colour[:3], round(colour[3] * alpha)), path))
    return result


class Stack:
    """Shapes painted in order, in as few layers as they allow."""

    def __init__(self):
        self.layers = []  # [colour, [paths], [bounds]]

    def add(self, colour, p):
        # Join the lowest reachable layer of this colour: a path may move down past layers that it does not
        # touch. Paths that may overlap stay apart, because uniting them is where skia-pathops goes wrong.
        b = p.bounds
        touches = lambda layer: any(b[0] <= o[2] and o[0] <= b[2] and b[1] <= o[3] and o[1] <= b[3] for o in layer[2])
        target = None
        for layer in reversed(self.layers):
            if touches(layer):
                break
            if close(layer[0], colour):
                target = layer
        if target:
            target[1].append(p); target[2].append(b)
        else:
            self.layers.append([colour, [p], [b]])

    def glyphs(self, place):
        """[(rgba, glyph, svg path)] with every point moved by an affine transform."""
        out = []
        for colour, paths, _ in self.layers:
            kept = pathops.Path()
            for contour in (c for p in paths for c in p.contours):
                if visible(contour):
                    contour.draw(kept.getPen())
            ttpen = TTGlyphPen(None)
            kept.draw(TransformPen(Cu2QuPen(ttpen, CURVE_ERROR, all_quadratic=True), place))
            glyph = ttpen.glyph()
            if not glyph.numberOfContours:
                continue
            glyph.coordinates.toInt()
            glyph.program = Program(); glyph.program.fromBytecode(b"")
            svgpen = SVGPathPen(None)
            glyph.draw(svgpen, None)
            out.append((colour, glyph, svgpen.getCommands()))
        return out
