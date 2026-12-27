"""Outlines with fewer points, for a smaller font: neighbouring curves become one where that stays within a tolerance."""
import multiprocessing
from array import array
from math import hypot

from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program

LONGEST = 24  # segments that can become one
FURTHEST = 16000  # a control point beyond this may not fit in the font


def segments(points, on):
    """The [(start, control or None, end)] of a closed TrueType contour."""
    full = []
    for i, point in enumerate(points):
        full.append((point, on[i]))
        j = (i + 1) % len(points)
        if not on[i] and not on[j]:
            full.append((((point[0] + points[j][0]) / 2, (point[1] + points[j][1]) / 2), True))
    first = next(i for i, p in enumerate(full) if p[1])
    full = full[first:] + full[:first] + [full[first]]
    out, i = [], 0
    while i < len(full) - 1:
        if full[i + 1][1]:
            out.append((full[i][0], None, full[i + 1][0]))
            i += 1
        else:
            out.append((full[i][0], full[i + 1][0], full[i + 2][0]))
            i += 2
    return [s for s in out if s[0] != s[2] or s[1]]


def at(segment, t):
    a, c, b = segment
    if c is None:
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    u = 1 - t
    return u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c[1] + t * t * b[1]


def directions(segment):
    """Where a segment heads at its start and at its end."""
    a, c, b = segment
    if c is None or c in (a, b):
        return ((b[0] - a[0], b[1] - a[1]),) * 2
    return (c[0] - a[0], c[1] - a[1]), (b[0] - c[0], b[1] - c[1])


def distance(p, a, b):
    """From a point to the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = dx * dx + dy * dy
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / length)) if length else 0
    return hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def near(p, line, tolerance):
    return any(distance(p, a, b) <= tolerance for a, b in zip(line, line[1:]))


def joined(run, points, tolerance):
    """One segment in place of a run of them that goes through these points, or None."""
    a, b = run[0][0], run[-1][2]
    if all(distance(p, a, b) <= tolerance for p in points):
        dx, dy = b[0] - a[0], b[1] - a[1]
        furthest = None
        for x, y in points:  # a line that turns back is not the same
            along = x * dx + y * dy
            if furthest is not None and along < furthest - tolerance * hypot(dx, dy):
                break
            furthest = along if furthest is None else max(furthest, along)
        else:
            return a, None, b
    # The curve with the same directions at its ends
    u, v = directions(run[0])[0], directions(run[-1])[1]
    cross, lengths = u[0] * v[1] - u[1] * v[0], hypot(*u) * hypot(*v)
    if not lengths or abs(cross) < .02 * lengths or u[0] * v[0] + u[1] * v[1] < -.5 * lengths:
        return None
    w = b[0] - a[0], b[1] - a[1]
    s, t = (w[0] * v[1] - w[1] * v[0]) / cross, (u[0] * w[1] - u[1] * w[0]) / cross
    if s <= 0 or t <= 0:
        return None
    control = round(a[0] + u[0] * s), round(a[1] + u[1] * s)
    if max(map(abs, control)) > FURTHEST:
        return None
    line = [at((a, control, b), i / 8) for i in range(9)]
    if all(near(p, line, tolerance) for p in points) and all(near(p, points, tolerance) for p in line[1:-1]):
        return a, control, b
    return None


def contour(points, on, tolerance):
    """The points of a contour and whether each is on the curve, or None if nothing is left of it."""
    parts = segments(points, on) if any(on) else []
    if len(parts) < 3:
        return points, on

    def straight(i):
        u, v = directions(parts[i - 1])[1], directions(parts[i])[0]
        lengths = hypot(*u) * hypot(*v)
        return (u[0] * v[0] + u[1] * v[1]) / lengths if lengths else 1
    first = min(range(len(parts)), key=straight)  # the sharpest corner, so that no smooth part is cut there
    parts = parts[first:] + parts[:first]
    out, i = [], 0
    while i < len(parts):
        best, taken, misses = parts[i], 1, 0
        samples = [parts[i][0]] + [at(parts[i], t) for t in (.25, .5, .75, 1)]
        for j in range(2, min(LONGEST, len(parts) - i) + 1):
            part = parts[i + j - 1]
            samples = samples + [at(part, t) for t in ((.25, .5, .75, 1) if part[1] else (.5, 1))]
            if j == len(parts):
                break  # never the whole contour
            new = joined(parts[i:i + j], samples, tolerance)
            if new:
                best, taken, misses = new, j, 0
            else:
                misses += 1
                if misses > 2:
                    break
        out.append(best)
        i += taken
    points, on = [], []
    for i, (a, c, _) in enumerate(out):
        before = out[i - 1][1]
        # A point halfway between two control points goes without saying
        if not (before and c and max(abs((before[k] + c[k]) / 2 - a[k]) for k in (0, 1)) <= 1):
            points.append((round(a[0]), round(a[1])))
            on.append(True)
        if c:
            points.append((round(c[0]), round(c[1])))
            on.append(False)
    return None if len(points) < 3 and all(on) else (points, on)


def thickness(points):
    """About how thick a shape is, as if it were a long line."""
    pairs = list(zip(points, points[1:] + points[:1]))
    around = sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in pairs)
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in pairs)) / around if around else 0


def slim(glyph, tolerance):
    """The glyph with outlines that moved by up to the tolerance, or less on thin lines, which would break up."""
    points, on, ends, start = [], [], [], 0
    for end in glyph.endPtsOfContours:
        shape = [tuple(p) for p in glyph.coordinates[start:end + 1]]
        result = contour(shape, [bool(f & 1) for f in glyph.flags[start:end + 1]], min(tolerance, thickness(shape) / 8))
        start = end + 1
        if result:
            points += result[0]
            on += result[1]
            ends.append(len(points) - 1)
    new = Glyph()
    new.numberOfContours = len(ends)
    if ends:
        new.coordinates, new.flags, new.endPtsOfContours = GlyphCoordinates(points), array("B", map(int, on)), ends
        new.program = Program()
        new.program.fromBytecode(b"")
    return new


def work(name):
    glyph = GLYF[name]
    return name, slim(glyph, TOLERANCE(name)) if glyph.numberOfContours > 0 else None


def slim_font(font, tolerance):
    """Slim every glyph of a font; `tolerance` gives the one of a glyph name."""
    global GLYF, TOLERANCE
    GLYF, TOLERANCE = font["glyf"], tolerance
    with multiprocessing.get_context("fork").Pool() as pool:
        for name, glyph in pool.imap_unordered(work, font.getGlyphOrder(), 64):
            if glyph is not None and glyph.numberOfContours > 0:
                glyph.recalcBounds(GLYF)
                GLYF.glyphs[name] = glyph
                font["hmtx"][name] = font["hmtx"][name][0], glyph.xMin
