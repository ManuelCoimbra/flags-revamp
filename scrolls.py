"""The four ways in which the scroll with the motto lies around a shield, drawn as a ribbon with folds.

For a shield 100 wide whose top is on y = 0, around x = 0. Each is drawn for the right half and mirrored.
"""
import math
import re

from draw_flags import f, group, path

INK, FOLD = "#16161a", "#3c404a"
EDGE, FINE = 1.35, .42


def spline(points, start=True):
    """A soft curve through all points."""
    p = [points[0], *points, points[-1]]
    d = f"M{f(p[1][0])} {f(p[1][1])}" if start else ""
    for a, b, c, e in zip(p, p[1:], p[2:], p[3:]):
        d += (f"C{f(b[0] + (c[0] - a[0]) / 6)} {f(b[1] + (c[1] - a[1]) / 6)} {f(c[0] - (e[0] - b[0]) / 6)} {f(c[1] - (e[1] - b[1]) / 6)} {f(c[0])} {f(c[1])}")
    return d


def piece(fill, *edges, width=EDGE):
    """A closed shape: every edge is a soft curve, and there is a corner where one ends and the next begins."""
    d, last = "", None
    for edge in edges:
        d += spline(edge if last is None or last == edge[0] else [last, *edge], last is None)
        last = edge[-1]
    return path(d + "z", fill, INK, width)


def strokes(*lines, width=FINE):
    return path("".join(map(spline, lines)), line=FOLD, width=width, more=' stroke-linecap="round"')


def hatch(crease, first, last, n=7, bow=.12):
    """Fine lines that run from a crease into the cloth; `first` and `last` are the lines at its two ends, as vectors."""
    lengths = [0]
    for a, b in zip(crease, crease[1:]):
        lengths.append(lengths[-1] + math.dist(a, b))
    out = []
    for i in range(n):
        t = (i + .7) / (n + .4)
        at, k = t * lengths[-1], 0
        while lengths[k + 1] < at:
            k += 1
        u = (at - lengths[k]) / (lengths[k + 1] - lengths[k])
        x, y = (crease[k][j] + (crease[k + 1][j] - crease[k][j]) * u for j in (0, 1))
        long = (.62, 1, .78, .95, .66)[i % 5]
        dx, dy = ((first[j] + (last[j] - first[j]) * t) * long for j in (0, 1))
        out.append([(x + dx * .06, y + dy * .06), (x + dx * .5 - dy * bow, y + dy * .5 + dx * bow), (x + dx, y + dy)])
    return strokes(*out)


def ring(cy, r, a, b, ripple=0, step=4):
    """Points along the lower part of a circle around 0, cy, from an angle to another; with small steps, as cloth has."""
    n = max(2, round(abs(b - a) / step))
    out = []
    for i in range(n + 1):
        t = a + (b - a) * i / n
        out.append((t, r))
    if ripple:
        out = []
        folds = [-84, -61, -36, -11, 11, 36, 61, 84]
        t = a
        while t <= b + .01:
            near = min(folds, key=lambda v: abs(v - t))
            d = t - near
            s = 1 if near > 0 else -1
            out.append((t, r + ripple * math.exp(-abs(d) / 5) * (1 if d * s > 0 else -1) * min(1, abs(d) / 1.2)))
            t += 1.2 if abs(d) < 7 else 3
        out.append((b, r))
    return [(q * math.sin(math.radians(t)), cy + q * math.cos(math.radians(t))) for t, q in out]


def one_cloth(out):
    """The same pieces with a heavy line around all of them together, and hairlines where one lies on another."""
    heavy, fine = f'stroke-width="{EDGE}"', f'stroke-width="{FINE}"'
    around_ = re.sub(r'<path [^>]*fill="none"[^>]*/>', "", out).replace(heavy, f'stroke-width="{2 * EDGE - FINE:.2f}"')
    return around_ + out.replace(heavy, fine)


def both(out):
    return out + group(out, 0, 0, -1, 1)


def mirrored(points):
    return [(-x, y) for x, y in reversed(points)]


def around(fill, broad=False):
    """Along the foot of the shield; its ends fold outwards, come back and curl up beside it."""
    r = 77 if broad else 74.5
    k = r / 74.5
    tip = piece(fill, [(67.4, 26), (67.8, 22), (65, 19.8)], [(65, 19.8), (62.4, 20), (59.4, 21.4)], [(59.4, 21.4), (61.8, 18.4), (62.2, 14.8), (59.4, 11.8), (55, 11.6), (51.4, 14.6), (50.6, 19), (52, 22.8), (55.6, 25.4)],
                [(55.6, 25.4), (57, 28)], [(57, 28), (62, 28.6), (67.4, 26)])
    tip += strokes([(59.4, 21.4), (56, 23), (53, 22.4), (51.4, 19.6)], [(66.6, 22.6), (62.6, 22.6), (59.6, 24.2)], [(66, 24.6), (62, 24.6), (59, 25.8)])
    flap = piece(fill, [(63, 45.6), (67, 45.8), (69.4, 43), (72, 40.6), (75.4, 41.4), (79.5, 44.6), (84.5, 45.2), (89.4, 45.8), (92, 47.6), (91.6, 53), (92.8, 59), (92, 64.4), (89.4, 66), (84, 65.8), (79.5, 69.6), (75, 71.6), (70, 70)],
                 [(70, 70), (74, 62), (73.8, 56), (72.4, 50.6)], [(72.4, 50.6), (68.6, 49.8), (64, 51)])
    flap += strokes([(72.6, 41), (74.2, 45.2), (72.6, 50.4)], [(68.8, 44), (70, 47), (69.2, 49.8)], [(75, 41.8), (76.2, 47), (75.8, 55), (74, 62)],
                    *[[(x, y), (x + .7, y + 2.6), (x + .3, y + 5 + e)] for x, y, e in ((78.2, 46.2, 0), (80.8, 47, 1.4), (83.4, 47.2, .4), (86, 47.4, 1.2), (88.6, 47.6, 0))],
                    *[[(x, y), (x + .6, y - 2.4), (x + .2, y - 4.4 - e)] for x, y, e in ((78.2, 68, 1.2), (80.8, 66, 0), (83.6, 64, 1.4), (86.4, 63.8, .2), (89, 63.8, 1))])
    back = piece(fill, [(67.4, 25.4), (71, 28.8), (74, 32.2), (73.8, 35), (70.6, 37.8), (67.8, 40.6), (68, 44), (67, 48.6), (63.8, 52)], [(63.8, 52), (60.4, 51.8), (58, 49)],
                 [(58, 49), (57, 44.8), (58, 41), (56.2, 37), (53.8, 33.8), (54.4, 30.8), (56.6, 27.6)], [(56.6, 27.6), (60.6, 27.8), (64.4, 27.2), (67.4, 25.4)])
    back += hatch([(55, 30.4), (54.2, 33.6), (56, 36.6), (57.8, 40.4), (57.2, 44.6), (57.8, 48.6)], (9, 1), (6.4, -1.4), 8, -.14)
    crease = [(53.6, 63.5), (57.5, 61.6), (62, 60), (66, 56.2), (69.6, 54.6), (72.6, 56.6), (74 * k, 61.5), (r, 68)]
    inner, outer = ring(68, 54, -87, 87, .8), ring(68, r, -87, 87, 1)
    band = piece(fill, mirrored(crease), inner, crease, outer[::-1])
    marks = hatch(crease[:5], (1.5, 9), (1.5, 11), 9, .1) + strokes([(69.6, 54.6), (71.4, 60), (72.6, 65.5), (73.6, 70)], [(67.4, 56), (69.6, 60.5), (70.6, 64.5)])
    return one_cloth(both(tip + flap + back) + band) + both(marks)


def looped(fill):
    """Along the foot, then up in two loops, with a forked tail beside the shield."""
    tail = piece(fill, [(76, 53), (71, 44.5), (66.6, 38), (65.2, 31), (66.4, 24), (71, 15)], [(71, 15), (66, 18.8), (62.2, 24), (59.8, 31)], [(59.8, 31), (57.6, 24), (54.6, 19), (50.6, 15)],
                 [(50.6, 15), (53.2, 24), (54, 33), (57, 42.5), (62.5, 53)])
    loop = piece(fill, [(74, 50.8), (79.6, 53.6), (81.8, 60), (79.6, 67.4), (74.5, 72), (68.4, 72.6)], [(68.4, 72.6), (66.6, 67), (67.8, 61), (71.4, 56.6), (74, 50.8)])
    loop += hatch([(79.4, 55), (80.8, 60), (79, 66), (74.6, 70.6)], (-6, 1), (-4.4, -4), 7, .12)
    up = piece(fill, [(74, 50.8), (65.5, 50.6), (58, 52), (52.8, 57), (51.4, 65), (54, 76), (59, 91)], [(59, 91), (66, 100), (72, 101.4), (75, 105), (74.4, 111), (68, 114.2), (59.5, 116), (53, 121)],
               [(53, 121), (54.6, 127), (57.8, 130.6), (65, 130), (73.4, 123), (79, 111), (78.8, 99), (73.4, 86), (68.4, 74), (66.6, 67), (67.8, 61), (71.4, 56.6), (74, 50.8)])
    up += hatch([(74.6, 104), (75, 108.5), (72.6, 112)], (-5.4, .8), (-5, -2.4), 5, .12) + hatch([(54, 122.5), (56, 127.5), (59.6, 129.8)], (5.8, -1.6), (6.4, -5), 6, -.14)
    edge = [(34, 112), (46, 102.4), (55, 94), (61.5, 89.2), (68, 88), (72.4, 92.6), (73.6, 101)]
    curl = [(73.6, 101), (68.6, 100.6), (63, 104.6), (57.6, 111.4), (52, 120.6)]
    under = ring(68, 74.5, 38, 0)
    top = ring(68, 53, 0, 14)
    band = piece(fill, mirrored(edge) + [(-x, y) for x, y in top[::-1]][:-1] + top + edge, curl, under[1:] + mirrored(under)[1:], mirrored(curl))
    marks = hatch([(73, 97), (70.6, 91), (65.6, 88.8)], (-3.6, 5), (-6.5, 5.6), 5, .1)
    return one_cloth(both(tail + loop + up) + band) + both(marks)


def long(fill, middle):
    """In three pieces around a collar: down the left, below, and up the right."""
    cy, r0, r1 = 70, 80, 98.5
    tail = piece(fill, [(76, 9), (77.4, 3.6), (82, .4), (88, 0), (94, 4), (98, 11.6), (103, 18.6), (113, 22)], [(113, 22), (109, 26.6), (104, 27.8), (98.4, 24.6)],
                 [(98.4, 24.6), (100.6, 29), (106, 33)], [(106, 33), (100, 34.6), (94.6, 32), (90.6, 24.4), (87, 18), (82, 15.6)])
    tail += hatch([(78, 4), (81, 6.4), (82.6, 11), (82.4, 15)], (6, -2.2), (5.6, 1.6), 6, -.12)
    crease = [(77, 4), (74, 6.6), (73, 11.6), (71.4, 15.6), (67.6, 19), (66, 24), (68.2, 29)]
    end = [(18.6, 145.6), (15.8, 149), (17, 155), (21.6, 159.6), (25.6, 163.6)]
    band = piece(fill, [(77, 4), (80.6, 9.6), (84.4, 16.4), (87.6, 24)] + ring(cy, r1, 116, 17), end[::-1], ring(cy, r0, 15, 113) + [(68.2, 29)], crease[::-1])
    band += hatch(crease[1:6], (4.6, 8), (7.4, 6), 7, .1) + hatch(end[1:], (7, -2.4), (6, -3), 4, .12)
    if middle == "wavy":
        top = [(0, 181.6), (7, 180.6), (12.6, 175), (17.4, 168), (23, 163), (27, 158)]
        side = [(27, 158), (32, 165), (38, 167.6), (41.6, 172), (40.8, 178), (37, 183), (35.4, 189.6)]
        foot = [(35.4, 189.6), (29, 191), (22, 197), (14, 198.4), (7, 201.6), (0, 202.4)]
        under = piece(fill, mirrored(top)[:-1] + top, side, foot + mirrored(foot)[1:], mirrored(side))
        lines = hatch(side[2:6], (-7, 1), (-7, 3.6), 6, -.12) + strokes([(27, 160), (28.6, 166), (33, 171), (35, 177)], [(24.4, 163), (26, 168), (29.6, 172.6)])
        return one_cloth(under + both(lines) + both(tail + band))
    top = [(0, 179.4), (13, 178), (27, 172.6), (39, 164.6), (47, 157)]
    side = [(47, 157), (51.4, 155), (55.2, 158.6), (56.2, 166), (55.4, 174)]
    foot = [(55.4, 174), (42, 185.6), (28, 193), (13, 197.2), (0, 198)]
    under = piece(fill, mirrored(top)[:-1] + top, side, foot + mirrored(foot)[1:], mirrored(side))
    link = piece(fill, [(34, 147), (31.4, 153), (32, 159), (36.6, 163), (43, 162.4), (50, 158)], [(50, 158), (54.6, 160)], [(54.6, 160), (54.4, 153.4), (50, 149.4), (44.6, 151), (40, 154), (36, 152)])
    link += strokes([(33.2, 157), (37, 160), (42.6, 159.6)], [(34, 154.6), (38, 157.6), (43, 157)])
    return one_cloth(both(link) + under + both(hatch(side[1:4], (-6, 6), (-6.5, 4), 6, .1)) + both(tail_of_two_turns(fill) + band_of_two_turns(fill, cy, r0, r1)))


def low(fill):
    """In one piece under a collar: it turns inwards at both ends, and leaves in a swallow's tail beside it."""
    cy, r0, r1 = 83, 77, 92
    tail = piece(fill, [(49, 113), (58, 116), (67, 112), (71, 104), (66, 96), (56, 90), (49, 84), (47, 76), (50, 70), (57, 68)], [(57, 68), (65, 71), (74, 74), (83, 72), (87, 66)],
                 [(87, 66), (92, 76), (93, 86), (91, 96)], [(91, 96), (86, 88), (79, 83), (71, 81), (64, 80)], [(64, 80), (72, 86), (80, 94), (81, 106), (76, 117), (66, 124), (55, 124)], [(55, 124), (49, 113)])
    tail += hatch([(71, 104), (66, 96), (56, 90), (49, 84)], (7, -1), (6, -5), 7, .1) + hatch([(53, 114), (58, 116), (65, 113)], (1, 7), (4, 6), 5, .1)
    end = [(54, 124), (60, 121), (66, 119), (72, 119), (78, 123)]
    band = piece(fill, mirrored(end), ring(cy, r0, -45, 45), end, ring(cy, r1, 62, -62))
    return one_cloth(both(tail) + band) + both(hatch(end[1:4], (1, 6), (4, 6), 6, .1))


def tail_of_two_turns(fill):
    under = piece(fill, [(77, -7), (87, -5.6), (93.6, .4), (95, 8), (91.6, 14.6), (84, 17.4), (76, 15.4), (69.4, 9)], [(69.4, 9), (73.4, 4.6), (79, 6.4), (84, 7.4), (85.6, 3), (83, -2.4), (77, -7)])
    front = piece(fill, [(69.4, 9), (76, 14), (85, 17.6), (95, 22.4), (102, 31), (103.8, 41), (102.6, 48), (99, 51.6), (94.4, 50), (90.6, 46), (87.4, 41), (83, 32.6), (77, 26.6), (70.4, 23)], [(70.4, 23), (68.8, 16), (69.4, 9)])
    return under + strokes([(83.4, 14.6), (77, 12.4), (72.4, 8)], [(82, 11.6), (77, 9.8), (73.4, 7)]) + front + hatch([(69.6, 11), (69.4, 16), (70.6, 22)], (6.6, 4), (6.6, 4), 5, .1) + hatch([(103.4, 44), (101.4, 49.6), (97, 51)], (-3, -8), (-4, -8), 5, .1)


def band_of_two_turns(fill, cy, r0, r1):
    crease = [(94.8, 50), (93.6, 42), (91.6, 34), (88, 28.8), (83, 29), (79, 33.6), (74.4, 37), (72.4, 42), (74, 49)]
    end = [(36.4, 141.4), (33.4, 144.4), (33.2, 150), (36.4, 155), (41, 158)]
    return piece(fill, [(94.8, 50), (96.8, 56)] + ring(cy, r1, 98, 27), end[::-1], ring(cy, r0, 27, 101) + [(74, 49)], crease[::-1]) \
        + hatch(crease[2:8], (2, 9), (6.4, 6.6), 8, .1) + hatch(end[1:], (7, -2.4), (6, -3), 4, .12)
