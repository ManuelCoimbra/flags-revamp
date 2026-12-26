#!/usr/bin/env python3
"""Fourteen more towns of the former colonies: seven in Angola, six in the north of Mozambique, and Diu.

Drawn from the words of the law, like those in overseas.py, which takes them in.
"""
import math

import figures as fig
from draw_flags import circle, f, group, path, rect
from draw_towns import quina, quinas
from portugal import B, G, K, M, R, S, V, arms, pair, robed, waves
from tropics import *

T = {}
five = lambda: quina(few=True)


def bees(high, rows, odd=(0, 36, 64, 100), even=(18, 50, 82)):
    return [(bee(), x, y, high) for j, y in enumerate(rows) for x in (odd if j % 2 else even)]


# ---------------------------------------------------------------- Angola

def heart(fill=R):
    """It leans to its point, below on the right. 26 wide, 26 high."""
    return path("M3 14C-1 9 -13 4 -13 -4C-13 -11 -5 -13.500 -1 -7.500C1 -13.500 11 -13 12.500 -5.500C14 3 5 6 3 14z", fill, width=.6)


def ribbon(points, broad, fill=S):
    """A leaf that lies in waves like a ribbon, with veins along it."""
    line = fig.soft(points)
    n = len(line)
    edge = [[], [], [], []]
    for i, (x, y) in enumerate(line):
        a, b = line[max(i - 1, 0)], line[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        long = math.hypot(dx, dy) or 1
        t = i / (n - 1)
        w = broad / 2 * (.55 + 1.200 * t if t < .45 else 1.090 - .5 * (t - .45))
        for e, k in zip(edge, (1, .34, -.34, -1)):
            e.append((x - dy / long * w * k, y + dx / long * w * k))
    draw = lambda e: "M" + "L".join(f"{f(x)} {f(y)}" for x, y in e)
    # the end is torn, as those of the plant are
    a, b = edge[0][-1], edge[3][-1]
    dx, dy = line[-1][0] - line[-2][0], line[-1][1] - line[-2][1]
    long = math.hypot(dx, dy) or 1
    dx, dy = dx / long, dy / long
    torn = [(a[0] + dx * 2.500, a[1] + dy * 2.500), (a[0] * .62 + b[0] * .38 - dx, a[1] * .62 + b[1] * .38 - dy), (a[0] * .4 + b[0] * .6 + dx * 2, a[1] * .4 + b[1] * .6 + dy * 2)]
    return path(draw(edge[0] + torn + edge[3][::-1]) + "z", fill, width=.55) + path(draw(edge[1][2:-3]) + draw(edge[2][2:-3]), line=ink(fill), width=.3)


def welwitschia(fill=S, bloom=G):
    """The plant of the desert, seen from above: ten long leaves in waves, and its cones in the middle. 70 wide, 80 high."""
    half = [([(2, -2), (5, -17), (6, -31), (14, -35), (19, -26), (25, -23), (28, -31), (33, -36)], 6.500),
            ([(3, -1), (12, -11), (21, -15), (29, -10), (26, -2), (31, 4), (33, 12)], 6),
            ([(3, 1), (13, 1), (21, 6), (19, 14), (25, 19), (31, 23)], 6),
            ([(3, 2), (8, 11), (17, 15), (22, 22), (16, 28), (19, 34), (25, 37)], 6),
            ([(1, 3), (2, 14), (9, 21), (7, 29), (2, 33), (6, 41)], 6)]
    out = ""
    for points, broad in half:
        for s in (-1, 1):
            out += ribbon([(s * x, y) for x, y in points], broad, fill)
    for a in (0, 58, 122, 180, 238, 302):
        x, y = 7.600 * math.sin(math.radians(a)), -7.600 * math.cos(math.radians(a))
        out += path(f"M0 0L{f(x)} {f(y)}", line=K, width=1.500) + path(f"M0 0L{f(x)} {f(y)}", line=bloom, width=.9)
        out += turned("".join(circle(u, v, 1.450, bloom, .35, K) for u, v in ((-1.500, 1.200), (1.500, 1.200), (-2, -1.200), (2, -1.200), (0, -.3), (-1, -3), (1, -3), (0, -5))), a, x * 1.150, y * 1.150)
    return out + "".join(circle(2.300 * math.cos(math.radians(a)), 2.300 * math.sin(math.radians(a)), 1.500, bloom, .35, K) for a in range(0, 360, 60)) + circle(0, 0, 1.500, bloom, .35, K)


def tunny(fill=B):
    """A fish that leaps with its head down on the left, its tail thrown up to the right. 44 wide, 44 high."""
    out = piece(fill, [(-20, 22), (-21, 12), (-17, 0), (-8, -7), (3, -9), (9, -14)], [(9, -14), (5, -18), (3, -25)], [(3, -25), (10, -22), (14, -17)], [(14, -17), (19, -18), (26, -23)], [(26, -23), (22, -14), (14, -11)],
                [(14, -11), (9, -5), (0, 0), (-6, 7), (-10, 15)], [(-10, 15), (-11, 19), (-15, 23)], [(-15, 23), (-16.500, 19), (-20, 22)], width=.6)
    out += piece(fill, [(-15, -3), (-15, -12), (-10, -19)], [(-10, -19), (-8, -13), (-3, -8.500)], [(-3, -8.500), (-15, -3)], width=.5) + piece(fill, [(-6, 5), (0, 8), (3, 15)], [(3, 15), (-4, 14), (-9, 11)], [(-9, 11), (-6, 5)], width=.5) + piece(fill, [(1, 0), (5, 1), (8, 5)], [(8, 5), (3, 5), (-2, 2)], [(-2, 2), (1, 0)], width=.45)
    line = light(fill)
    out += strokes([(-20.500, 13), (-15.500, 11.500), (-10.500, 14)], [(-16, 6), (-9, -1.500), (2, -5), (9, -11)], [(-10, -15), (-8, -9)], [(6, -21), (11, -14.500)], [(21, -18.500), (13, -13.500)], line=line, width=.5)
    return out + circle(-16.500, 15, 1.300, S, .4, K) + circle(-16.500, 15, .5, K)


def ploughshare(fill=G):
    """The iron plough with two handles, a share, a beam, and a small wheel before it. 78 wide, 46 high."""
    out = path("M-38 -22L-34.500 -22.500L-13 3L-17 6zM-31 -22L-27.500 -22.500L-8 1L-12 4z", fill, width=.7)
    out += path("M-39 -23Q-36.500 -26 -33.500 -22.500L-36 -20.500zM-32 -23Q-29.500 -26 -26.500 -22.500L-29 -20.500z", fill, width=.6)
    out += path("M-14 1C-4 -2 4 2 12 1C17 0 19 -3 25 -3H37V.5H26C21 .8 19 4.500 12 5C3 5.500 -3 2 -12 5z", fill, width=.7)
    out += path("M-20 5C-19 -1 -11 -2 -8 3C-6 8 -3 13 2 17H-13C-18 15 -21 10 -20 5z", fill, width=.7) + path("M-18 6C-14 4 -10 7 -9 16M-11 1C-8 6 -5 12 -1 16", line=ink(fill), width=.45)
    out += path("M9 -6H12.500V8L10.500 13L9 8z", fill, width=.6) + path("M27 -8H30.500V14H27z", fill, width=.6) + rect(24, -7, 14, 2.600, fill, .5) + rect(24, 3, 14, 2.600, fill, .5)
    wheel_ = circle(0, 0, 6, "none", 3, K) + circle(0, 0, 6, "none", 1.900, fill) + path("M-5 0H5M0 -5V5", line=K, width=1.400) + path("M-5 0H5M0 -5V5", line=fill, width=.8)
    return out + group(wheel_, 29, 15) + circle(29, 15, 1.700, fill, .5, K)


def cotton_branch(leaf_=G, boll=S):
    """A branch of the cotton bush with leaves of five lobes and a white boll at its end. Upright, 90 high."""
    lobes = path("M0 0C-6 -1 -13 1 -15 -3C-11 -5 -8 -5 -6 -7C-11 -10 -12 -14 -12 -18C-8 -16 -5 -14 -3.500 -11C-3 -17 -1 -21 1 -24C3 -20 4 -16 3.500 -11C6 -14 9 -16 12.500 -17C12 -13 10 -9 6 -7C9 -5 12 -4 15 -1C10 1 5 0 0 0z", leaf_, width=.6) + path("M0 -1L1 -19M0 -1L-9 -14M0 -1L9.500 -13M0 -1L-11 -3M0 -1L11 -1.500", line=ink(leaf_), width=.4)
    out = path("M0 45C2 25 -2 5 1 -25", line=K, width=3) + path("M0 45C2 25 -2 5 1 -25", line=leaf_, width=1.900)
    for x, y, a in ((1, 26, 74), (0, 19, -70), (0, 1, 72), (0, -4, -66)):
        dx, dy = 7 * math.sin(math.radians(a)), -7 * math.cos(math.radians(a))
        out += path(f"M{x} {y}L{f(x + dx)} {f(y + dy)}", line=K, width=1.900) + path(f"M{x} {y}L{f(x + dx)} {f(y + dy)}", line=leaf_, width=1.100) + turned(group(lobes, 0, 0, .82), a, x + dx, y + dy)
    return out + group(cotton(boll, leaf_), 1, -35, .92)


def black_lion(fill=K, line=S):
    """The face of a lion from the front in a ragged mane. 40 wide, 44 high."""
    n, points = 46, []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = (1 if i % 2 else .88) + .05 * math.sin(5 * a)
        points.append((19.500 * r * math.sin(a), (22 if math.cos(a) < 0 else 19.500) * r * -math.cos(a)))
    out = path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in points) + "z", fill, width=.6)
    for s in (-1, 1):
        out += path(f"M{s * 8} -15C{s * 8} -21 {s * 15} -23 {s * 16} -17C{s * 16.500} -13 {s * 14} -11 {s * 12} -10z", fill, line, .5)
        out += strokes([(s * 6, -14), (s * 9, -8), (s * 11.500, 0)], [(s * 13, -8), (s * 16, 0), (s * 14, 9)], [(s * 11, 3), (s * 12, 10), (s * 8, 17)], [(s * 15.500, 3), (s * 14, 12)], [(s * 3, -17), (s * 5, -12)], [(s * 6, 13), (s * 5, 18)], line=line, width=.55)
        out += path(f"M{s * 2.800} -4.500C{s * 4.500} -7 {s * 7.500} -7 {s * 9} -5.500C{s * 7} -3.300 {s * 4.500} -3 {s * 2.800} -4.500z", line, width=.3) + circle(s * 5.800, -5, 1, K)
        out += strokes([(s * 2, -7), (s * 5, -9.500), (s * 9.500, -8)], [(s * 1.800, -3), (s * 2.300, 2), (s * 3, 4)], [(s * .3, 8), (s * 3, 10.500), (s * 7, 8.500)], line=line, width=.6)
    return out + path("M-3.200 3.500H3.200L0 7z", fill, line, .6) + path("M0 7V9M-2 13Q0 14.500 2 13", line=line, width=.6)


def hunting_horn(fill=R):
    """A bent horn, its bell at the left, that hangs from a tied cord. 36 wide, 26 high."""
    rope_ = [[(-8, 3), (-2, -3), (3, -9), (1, -13), (-3, -11), (-2, -6), (6, -2), (13, 1)]]
    out = "".join(path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(p)), line=c, width=w) for p in rope_ for c, w in ((K, 2.200), (fill, 1.200)))
    out += path("M-5 -1.500L-1.500 -4L2 -1.500L-1.500 0zM7 -6L10 -8L12 -5L9 -3z", fill, width=.4)
    out += piece(fill, [(-17, -2), (-9, 3), (1, 5), (11, 1), (14.500, -4)], [(14.500, -4), (17.500, -3)], [(17.500, -3), (16, 5), (6, 12), (-6, 12), (-17, 5)], [(-17, 5), (-17, -2)], width=.6)
    out += path("M10.500 1.500L14 6.500M8.500 3L11.500 8.500M-9 3L-10 9M-6.500 4L-7.500 11", line=K, width=.6)
    return out + f'<g transform="translate(-17 1.500) rotate(-8)"><ellipse rx="1.900" ry="4" fill="#7c0d14" stroke="{K}" stroke-width=".6"/></g>' + path("M14 -4.500L18 -3.600L18.400 -5.600L14.300 -6.400z", fill, width=.5)


def grenade(fill=G):
    """A great round shell with a fan of many flames. 62 wide, 80 high."""
    out = ""
    for row, (n, spread, long, broad) in enumerate(((13, 74, 45, 7), (10, 58, 36, 7), (7, 38, 27, 6.500))):
        for i in range(n):
            a = -spread + 2 * spread * i / (n - 1)
            l, s = long * (1 - .13 * abs(a) / 74) * (1 if i % 2 == 0 else .86), (-1) ** (i + row)
            out += turned(path(f"M{-broad * .22} 0C{-broad * .75} {f(-l * .3)} {f(-broad * .1 + s * 2)} {f(-l * .6)} {f(s * 2.600)} {f(-l)}C{f(broad * .55 + s * 1.500)} {f(-l * .72)} {f(broad * .85)} {f(-l * .32)} {broad * .22} 0z", fill, width=.55) + path(f"M0 -3Q{f(s * -.8)} {f(-l * .5)} {f(s * 1.700)} {f(-l * .8)}", line=ink(fill), width=.35), a, a * .045, 0)
    out += path("M-4.500 -3H4.500L4 6H-4z", fill, width=.6) + rect(-5.500, -4.500, 11, 3, fill, .6)
    return out + circle(0, 20, 16.500, fill, .8) + path("M-11 26C-7 33 5 34 11 27", line=ink(fill), width=.5)


def castle_of_malanje():
    """Three towers behind a wall with a slanting foot, the one in the middle much higher. 62 wide, 66 high."""
    out = "".join(turret(x, -20, -43, 15, S, K, 3, windows=((.4, 4, 8),)) for x in (-21, 21)) + turret(0, -20, -64, 17, S, K, 4, windows=((.45, 4.500, 9),))
    return out + turret(0, 0, -23, 58, S, K, 10, slant=2, gates=((14, 14),))


T["AO-MALA"] = lambda: arms("G wg", V, 5, "CIDADE DE MALANGE", *[(bee(), x, y, 17) for x, y in ((50, 9), (35, 27), (65, 27), (9, 45), (28, 48), (72, 48), (91, 45), (13, 67), (87, 67), (8, 88), (92, 88), (20, 104), (80, 104), (40, 111), (60, 111))],
                            *pair(elephant_head(), 16, 21, 34), (castle_of_malanje(), 50, 63, 66))
T["AO-HCAR"] = lambda: arms("Q wb", S, 5, "NÃO FAÇO MAIS PORQUE NÃO POSSO", *[path(f"M{f(i * 200 / 11)} -2h{f(100 / 11)}v126h{f(-100 / 11)}z", B, width=.4) for i in range(6)])
T["AO-LUSO"] = lambda: arms("Q wb", S, 5, "CIDADE DO LUSO", path("M35 -2H65V45H102V75H65V124H35V75H-2V45H35z", B, width=.7), (heart(), 18, 23, 24))
T["AO-MOCA"] = lambda: arms("G wg", S, 5, "CIDADE DE MOÇÂMEDES", rect(50, 0, 50, 61, R) + rect(0, 61, 50, 63, R) + waves(98, 6.500, [V, S, V, S, V], 2.200, 4), rect(0, 61, 50, 63, R) + path("M50 0V122M0 61H100", width=.8), *[(five(), x, y, 15.500) for x, y in ((25, 12), (25, 30), (25, 48), (9.500, 30), (40.500, 30))],
                            (turned(sugar_cane(G, G, G), -42), 76, 31, 52), (turned(cotton_branch(), 42), 76, 31, 56), (ploughshare(), 25.500, 88, None, 44), (tint(dhow(V, V)), 75, 83, 38))
T["AO-PALE"] = lambda: arms("G gy", R, 5, "CIDADE DE PORTO ALEXANDRE", (welwitschia(), 50, 58, 112, 94), border=(S, [(tint(anchor(K), gold=K), 50, 10.500, 19), (tint(anchor(K), gold=K), 10, 57, 19), (tint(anchor(K), gold=K), 90, 57, 19), (tint(anchor(K), gold=K), 50, 111, 19),
                            (tunny(), 15, 20, 31), (M(tunny()), 85, 20, 31), (turned(tunny(), -50), 20, 91, 30), (turned(M(tunny()), 50), 80, 91, 30)], 19, 22, 62))
T["AO-SPIN"] = lambda: arms("r", B, 5, "CIDADE DE SERPA PINTO", *bees(19, (42, 60, 78, 96, 114)), chief(G, 32), (black_lion(), 50, 16, 28), *pair(hunting_horn(), 19, 17, 19))
T["AO-TSOU"] = lambda: arms("Q wb", R, 4, "VILA DE TEIXEIRA DE SOUSA", (grenade(), 50, 59, 112, 130), border=(S, [(five(), 11, 11, 17), (five(), 50, 11, 17), (five(), 89, 11, 17), (five(), 10.500, 55, 17), (five(), 89.500, 55, 17), (turned(five(), -40), 21, 98, 17), (turned(five(), 40), 79, 98, 17)], 18, 20.500, 64))


# ---------------------------------------------------------------- Mozambique

def saint_john():
    """The Baptist in red over the skin of a camel, one arm raised, a thin cross in the other. 34 wide, 66 high."""
    silver = lambda *lines: strokes(*lines, line=S, width=.7)
    out = group(halo(8, G), 0, -53) + path("M10 -60V-1M6.500 -56H13.500", line=K, width=1.900) + path("M10 -60V-1M6.500 -56H13.500", line=G, width=1.100)
    for s in (-1, 1):  # the bare feet
        out += path(f"M{s * 3 - 2} -7H{s * 3 + 1.500}L{s * 3 + 1.800} -1.500L{s * 3 + 1.200} .8H{s * 3 - 2.800}z", SKIN, width=.45)
    out += piece(SKIN, [(-6, -43), (-11, -46), (-13, -53)], [(-13, -53), (-13.500, -58), (-12, -61), (-11.200, -57)], [(-11.200, -57), (-10, -53), (-8, -48.500), (-4, -41)], [(-4, -41), (-6, -43)], width=.45)
    out += piece(R, [(-4, -44), (-9, -42), (-10, -36)], [(-10, -36), (-8, -31), (-9, -20), (-10, -7)], [(-10, -7), (-4, -4.500), (2, -6), (8, -4)], [(8, -4), (11.500, -9), (11, -20), (13, -30), (9, -41), (4, -44)], [(4, -44), (0, -42), (-4, -44)], width=.6)
    out += piece(R, [(5, -44), (11, -40), (15, -29), (13, -13), (11, -5)], [(11, -5), (5, -12), (-4, -16), (-9, -23)], [(-9, -23), (-3, -28), (3, -35), (5, -44)], width=.55)
    out += silver([(-10, -7.500), (-4, -5), (2, -6.500), (8, -4.500)], [(4.800, -43.500), (3, -35), (-3, -28), (-8.700, -23)]) + strokes([(9, -38), (9, -28), (3, -21)], [(12, -30), (10, -20), (5, -15)], [(-5, -38), (-4, -32)], [(-5, -15), (-6, -8)], [(1, -13), (0, -8)], [(6, -10), (6, -6)], line=light(R), width=.45)
    out += piece(SKIN, [(4, -33), (8, -34.500), (11.500, -34)], [(11.500, -34), (11.500, -31.500), (7, -30.500), (4, -33)], width=.4)
    out += fig.face(0, -52.500, 1.050) + piece("#1d130c", [(-5.500, -46), (-5.200, -55), (0, -60), (5.200, -55), (5.500, -46)], [(5.500, -46), (3.200, -51), (2, -56), (-2, -56), (-3.200, -51), (-5.500, -46)], width=.35)
    return out + piece("#1d130c", [(-3.200, -52), (-1.500, -49.800), (1.500, -49.800), (3.200, -52)], [(3.200, -52), (2.700, -47), (0, -43.500), (-2.700, -47), (-3.200, -52)], width=.35) + strokes([(-.9, -48.900), (0, -48.600), (.9, -48.900)], line="#b4323a", width=.5)


def fort_of_ibo():
    """A broad low wall that slants, with a tower on it. 74 wide, 54 high."""
    out = turret(0, -19, -43, 23, G, R, 4, windows=((.45, 5, 8),))
    return out + turret(0, 0, -21, 58, G, R, 9, slant=7, gates=((10, 12),))


def carved_figure(fill=K, line="#8d929b"):
    """A Makonde carving in dark wood: a head in profile with a high round brow, on a post with a foot. 26 wide, 62 high."""
    out = path("M-12 0V-7H-8.500L-6.500 -11V-14H8V-11L10 -7H13V0z", fill, line, .5) + path("M-5.500 -14L-4 -36H6.500L7.500 -14z", fill, line, .5)
    out += path("M6.500 -35C12 -38 14.500 -44 13.500 -51C12.500 -58 6 -62 -.5 -61.500C-6 -61 -9 -57.500 -10 -53C-10.500 -51 -10 -49.500 -11 -47.500C-12 -45.700 -13.500 -44.500 -13 -43.500C-12.700 -42.700 -11.500 -42.800 -11.300 -42.300C-11 -41.500 -13 -41 -12.800 -40C-12.600 -39.200 -11.500 -39.300 -11.500 -38.700C-11.500 -38 -12.500 -37.600 -12 -36.800C-11 -35 -8.500 -35.500 -6.500 -36C-5 -36 -4 -35 -3 -33.500z", fill, line, .5)
    out += path("M-9.500 -48.500Q-7.500 -50 -5.500 -48.500Q-7.500 -47.500 -9.500 -48.500z", line, width=.2) + strokes([(-10, -51), (-7.500, -52.300), (-4.500, -51)], [(3, -48), (5.500, -50), (6.500, -46.500), (4, -44)], [(-6, -44), (-4, -42.500), (-4.500, -40)], [(-4.500, -57), (3, -58.500), (9, -54)], [(1, -30), (1, -17)], [(-10, -3.500), (11, -3.500)], line=line, width=.55)
    return out


def boll(leaf_=V, stalk=G):
    """A wide open boll in long green leaves, on a short gold stalk. 40 wide, 52 high."""
    out = path("M0 16C1 20 -1 23 3 26", line=K, width=3.600) + path("M0 16C1 20 -1 23 3 26", line=stalk, width=2.400)
    tufts = [(-12, -6, 6.500), (12, -6, 6.500), (-8, -14, 6.500), (8, -14, 6.500), (0, -18, 6.500), (-6, -2, 7), (6, -2, 7), (0, -9, 8)]
    out += "".join(circle(x, y, r + .6, K) for x, y, r in tufts) + "".join(circle(x, y, r, S) for x, y, r in tufts)
    out += path("M-14 -9q3 -2 5 1M14 -9q-3 -2 -5 1M-9 -17q3 -1 4 2M9 -17q-3 -1 -4 2M-3 -20q3 -2 6 0M-4 -12q4 -3 8 0M-9 -4q3 -2 5 1M9 -4q-3 -2 -5 1", line="#8a9099", width=.5)
    for a, long in ((-62, 21), (62, 21), (-36, 20), (36, 20), (-13, 18), (13, 18)):
        out += turned(path(f"M-1 1C-5.500 -5 -4 -13 0 {-long}C4 -13 5.500 -5 1 1z", leaf_, "#d5e8d5", .5) + path(f"M0 -1V{-long * .72}", line="#d5e8d5", width=.4), a, 0, 16)
    return out


def chevron(fill=G):
    return path("M-2 78L50 27L102 78V104L50 57L-2 104z", fill, width=.7)


def long_sword():
    """An old sword, its point up. 26 wide, 100 high."""
    out = path("M-3 30V-44L0 -51L3 -44V30z", S, width=.6) + path("M0 28V-45", line="#8a9099", width=.7)
    out += path("M-13 27C-13 30 -10 31 -8 29.500H8C10 31 13 30 13 27C15 29 14.500 34 11 34C9 34 8.500 33 7.500 33H-7.500C-8.500 33 -9 34 -11 34C-14.500 34 -15 29 -13 27z", G, width=.6)
    return out + path("M-2 33.500H2L2.500 45H-2.500z", G, width=.55) + path("M-2.200 36.500H2.200M-2.300 39.500H2.300M-2.400 42.500H2.400", line="#3d3000", width=.45) + circle(0, 48, 3.300, G, .6, K)


def corded_anchor():
    """In black, its stock bound in gold, a gold ring and a gold rope around it. 60 wide, 78 high."""
    out = path("M-3.500 -24H3.500L4 34H-4z", K, S, .4) + path("M0 48C-17 45 -26 33 -28.500 18L-34 27L-33 5L-15 19L-21 19.500C-16 28 -10 31 -3.500 31H3.500C10 31 16 28 21 19.500L15 19L33 5L34 27L28.500 18C26 33 17 45 0 48z", K, S, .4)
    out += rect(-15, -21, 30, 5, K, .4, S) + "".join(rect(x, -21.800, 3.500, 6.600, G, .5) for x in (-16.500, -7, 3.500, 13)) + circle(0, -29.500, 5.500, "none", 3.600, K) + circle(0, -29.500, 5.500, "none", 2.300, G)
    line = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft([(-4, -31), (-13, -27), (-17, -16), (-9, -7), (4, -3), (13, 4), (11, 14), (2, 19), (-3, 25)]))
    return out + path(line, line=K, width=3.800) + path(line, line=G, width=2.700) + f'<path d="{line}" fill="none" stroke="#3d3000" stroke-width="2.700" stroke-dasharray=".5 1.700"/>'


T["MZ-IBOO"] = lambda: arms("Q wr", V, 4, "VILA DO IBO", waves(100, 5.500, [S, V, S], 2.500, 2.500), (fort_of_ibo(), 50, 78, 43, 80), (saint_john(), 50, 31, 54))
T["MZ-MACO"] = lambda: arms("4 ryyb", K, 4, "VILA DE MACOMIA", rect(50, 0, 50, 122, S) + path("M50 0V122", width=.8), (husk(), 25, 57, 44), (turned(crescent(R), 0), 75, 57, None, 38))
T["MZ-MUED"] = lambda: arms("Q kw", R, 4, "VILA DE MUEDA", rect(50, 0, 50, 122, S) + path("M50 0V122", width=.8), (long_sword(), 26, 57, 100), path("M71.500 7H78.500V17H86V24H78.500V45H71.500V24H64V17H71.500z", B, width=.6), (carved_figure(), 74, 79, 54))
T["MZ-MOCI"] = lambda: arms("y", V, 4, "VILA DE MOCÍMBOA DA PRAIA", chevron(), *pair(whelk(), 19, 25, 40), (whelk(), 50, 95, 40))
T["MZ-MONT"] = lambda: arms("G wg", K, 5, "CIDADE DE MONTEPUEZ", *pair(boll(), 25, 32, 46), (boll(), 50, 86, 46))
T["MZ-PAME"] = lambda: arms("G wk", S, 5, "CIDADE DE PORTO AMÉLIA", chief(B, 33), *[(lis(), x, 17, 26) for x in (18, 50, 82)], (corded_anchor(), 50, 78, 80))


# ---------------------------------------------------------------- Diu

def castle_of_diu():
    """Three towers behind a wall; the one in the middle is higher and bears the five shields."""
    out = "".join(turret(x, -20, -40, 13, G, R, 3, windows=((.4, 3.500, 8),)) for x in (-20, 20)) + turret(0, -20, -55, 14, G, R, 3)
    out += turret(0, 0, -21, 50, G, R, 9, gates=((9, 12),))
    return out + "".join(slot(x, -6, 3, 7, R) for x in (-18, 18)) + "".join(group(five(), x, y, .25) for x, y in ((0, -45), (0, -38), (0, -31), (-4.700, -38), (4.700, -38)))


T["IN-DIUU"] = lambda: arms("y", V, 5, "ILUSTRE EM CERCOS E BATALHAS", waves(88, 6, [S, V, S, V, S], 2.500, 3), (castle_of_diu(), 50, 60, 58), *[(crescent(S), x, 20, None, 22) for x in (23, 77)], metal=G)
