"""Cutting and joining shapes, checked.

skia-pathops keeps curves but sometimes returns a wrong shape without an error: holes filled, pieces missing.
Clipper is dependable but knows only straight lines. So both do each operation, and where the areas disagree,
Clipper's shape is used, with curves as many short lines.
"""
import math

import pathops
import pyclipper
from picosvg import svg_pathops

OPS = {pathops.PathOp.UNION: pyclipper.CT_UNION, pathops.PathOp.INTERSECTION: pyclipper.CT_INTERSECTION,
       pathops.PathOp.DIFFERENCE: pyclipper.CT_DIFFERENCE}


class Flatten:
    """A pen that turns curves into lines, none further from the curve than the tolerance."""

    def __init__(self, tolerance):
        self.tolerance, self.contours = tolerance, []

    def moveTo(self, p):
        self.contours.append([p])

    def lineTo(self, p):
        self.contours[-1].append(p)

    def curve(self, points):
        # The distance from a Bezier curve to n even chords is at most (d (d - 1) / 8) * M / n^2.
        degree = len(points) - 1
        bend = max(math.hypot(a[0] - 2 * b[0] + c[0], a[1] - 2 * b[1] + c[1])
                   for a, b, c in zip(points, points[1:], points[2:]))
        n = min(200, max(1, math.ceil(math.sqrt(degree * (degree - 1) / 8 * bend / self.tolerance))))
        for i in range(1, n + 1):
            row = points
            while len(row) > 1:
                row = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for a, b in zip(row, row[1:])]
            self.contours[-1].append(row[0])

    def curveTo(self, *points):
        self.curve([self.contours[-1][-1], *points])

    def qCurveTo(self, *points):
        if points[-1] is None:  # a closed contour whose corners are all implied, halfway between its points
            (x0, y0), (x1, y1) = points[0], points[-2]
            points = (*points[:-1], ((x0 + x1) / 2, (y0 + y1) / 2))
            self.moveTo(points[-1])
        for i, p in enumerate(points[:-1]):
            q = points[i + 1]
            end = q if i == len(points) - 2 else ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            self.curve([self.contours[-1][-1], p, end])

    def closePath(self):
        pass

    endPath = closePath


def with_clipper(op, paths, size, scale):
    clip = pyclipper.Pyclipper()
    fills = []
    for path, role in zip(paths, (pyclipper.PT_SUBJECT, pyclipper.PT_CLIP)):
        pen = Flatten(size / 20000)
        path.draw(pen)
        fills.append(pyclipper.PFT_EVENODD if path.fillType == pathops.FillType.EVEN_ODD else pyclipper.PFT_NONZERO)
        for contour in pen.contours:
            points = [(round(x * scale), round(y * scale)) for x, y in contour]
            if len(points) > 2:
                try:
                    clip.AddPath(points, role, True)
                except pyclipper.ClipperException:  # no area at all
                    pass
    return [[(x / scale, y / scale) for x, y in c] for c in clip.Execute(OPS[op], fills[0], fills[-1])]


def combine(op, a, b=None):
    """The union, intersection or difference of two paths, or one path without overlaps."""
    paths = [p for p in (a, b) if p is not None]
    corners = [abs(v) for p in paths if any(True for _ in p.contours) for v in p.bounds]
    size = max(corners, default=0)
    if not size:
        return pathops.Path()
    for bits in (29, 26, 23, 20):  # Clipper counts in whole numbers, and seldom fails the same way at two scales
        try:
            solid = with_clipper(op, paths, size, 2 ** bits / size)
            break
        except pyclipper.ClipperException:
            continue
    else:  # seen once, on a speck
        solid = None
    area = sum(map(pyclipper.Area, solid or []))
    around = sum(math.dist(p, q) for c in solid or [] for p, q in zip(c, c[1:] + c[:1]))

    try:
        if b is None:
            result = pathops.Path(a)
            result.simplify(fix_winding=True)
        else:
            result = pathops.op(a, b, op, fix_winding=True)
        if solid is None or abs(abs(result.area) - area) <= .002 * area + around * size / 10000:
            return result
    except pathops.PathOpsError:
        if solid is None:
            raise
    result = pathops.Path()
    pen = result.getPen()
    for contour in solid:
        pen.moveTo(contour[0])
        for p in contour[1:]:
            pen.lineTo(p)
        pen.closePath()
    return result


def _do_pathop(op, commands, fill_rules):
    if not commands:
        return iter(())
    path = svg_pathops.skia_path(commands[0], fill_rules[0])
    if len(commands) == 1:
        path = combine(pathops.PathOp.UNION, path)
    for cmds, rule in zip(commands[1:], fill_rules[1:]):
        path = combine(op, path, svg_pathops.skia_path(cmds, rule))
    return svg_pathops.svg_commands(path)


def remove_overlaps(commands, fill_rule):
    path = svg_pathops.skia_path(commands, fill_rule)
    if fill_rule == "evenodd":
        path = combine(pathops.PathOp.UNION, path)
    return svg_pathops.svg_commands(path)


def stroke(commands, cap, join, width, miterlimit, tolerance, dash_array=(), dash_offset=0.0):
    if width <= 0:  # nothing to see, but skia-pathops would fill the shape
        return iter(())
    path = svg_pathops.skia_path(commands, "nonzero")
    if any(True for _ in path.contours):  # some drawings count in millions, and shrink them in a transform
        tolerance = max(tolerance, max(map(abs, path.bounds)) / 50000)
    path.stroke(width, svg_pathops._SVG_TO_SKIA_LINE_CAP[cap], svg_pathops._SVG_TO_SKIA_LINE_JOIN[join],
                miterlimit, dash_array, dash_offset)
    path.convertConicsToQuads(tolerance)
    return svg_pathops.svg_commands(path)  # overlaps are fine: everything here fills by the nonzero rule


# picosvg calls these through the module.
svg_pathops._do_pathop, svg_pathops.remove_overlaps, svg_pathops.stroke = _do_pathop, remove_overlaps, stroke
