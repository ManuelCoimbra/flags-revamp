"""Parishes of Setúbal, Lisbon and Porto that became parishes again in 2025, with the arms they had before. See parishes.py."""
from parishes_03 import *

T = {}


def stork_on_nest():
    """A white stork with red legs and bill on a nest of gold twigs. 52 wide, 76 high."""
    nest = "".join(path(f"M{x - w} {y}L{x + w} {y + t}", line=K, width=2.600) + path(f"M{x - w} {y}L{x + w} {y + t}", line=G, width=1.700) for x, y, w, t in ((-14, 27, 10, -3), (12, 26, 11, 4), (0, 29, 16, 2), (-10, 33, 13, 3), (12, 34, 12, -4), (2, 37, 13, 1), (-6, 30, 9, -5), (6, 32, 10, 5), (-14, 31, 9, 4), (15, 30, 9, -3), (0, 34, 12, -2)))
    legs = path("M4 6L3 28M2 6L-5 14L2 20", line=K, width=2.800) + path("M4 6L3 28M2 6L-5 14L2 20", line=R, width=1.800)
    body = piece(S, [(-9, -36), (-4, -38), (0, -34), (-1, -26), (-3, -18)], [(-3, -18), (4, -16), (13, -8), (16, 2)], [(16, 2), (10, 8), (2, 8), (-5, 2)], [(-5, 2), (-9, -8), (-6, -20), (-6, -28), (-9, -36)], width=.65)
    wing = piece(K, [(4, -8), (12, -6), (17, 2), (20, 14)], [(20, 14), (14, 10), (8, 6), (4, -8)], width=.4) + strokes([(8, -2), (13, 4), (17, 10)], [(6, -4), (11, 4), (14, 8)], line=S, width=.6)
    return legs + nest + body + wing + strokes([(-2, -12), (4, -10), (8, -2)], width=.5) + path("M-9 -36L-25 -28L-8.500 -32z", R, width=.5) + circle(-5.500, -34.500, .8, K)


T["150110"] = lambda: arms("w", B, 3, "SANTA SUSANA - ALCÁCER DO SAL", (turned(f'<g transform="rotate(180)">{sword(S, S)}</g>', -112), 50, 19, None, 66), (turned(palm(G, 68, 13, 10), -66), 50, 19, None, 68), (stork_on_nest(), 50, 73, 76))


def dominican_cross():
    """Four arms that end in lilies, in black and white halves. 54 wide."""
    half = lambda f_, s: path(f"M0 0H{s * 3}V-15H{s * 5}V-18H{s * 3}C{s * 5} -23 {s * 11} -24 {s * 11} -19C{s * 13} -26 {s * 5} -29 {s * 3} -24C{s * 3} -26 {s * 1.5} -28 0 -29z", f_, S if f_ == K else K, .5)
    return "".join(turned(half(K, 1) + half(S, -1), a) for a in (0, 90, 180, 270))


def garland_with_poppies():
    """Half of a wreath: a green stem with ears of wheat and three red poppies. 34 wide, 76 high."""
    out = tube([(20, 36), (6, 28), (-6, 12), (-10, -6), (-6, -22)], [2, 1.700, 1.500, 1.200, .8], V, .4)[0]
    for x, y, a in ((-6, -22, 20), (-10, -8, -24), (-10, -10, 40), (-6, 12, -45), (4, 26, -72), (-8, 4, 30)):
        out += group(turned(c.ear(V, stalk=6, beard=6, n=6), a), x, y, .72)
    for x, y in ((-14, -6), (-12, 12), (10, 30)):
        out += circle(x, y, 4, R) + f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{K}" stroke-width=".5"/>' + path(f"M{x - 3.500} {y - 1}Q{x} {y + 2} {x + 3.500} {y - 1}", width=.45) + circle(x, y, 1.100, K)
    return out


T["150914"] = lambda: arms("r", G, 3, "S. DOMINGOS - SANTIAGO DO CACÉM", *pair(garland_with_poppies(), 21, 40, 74), (dominican_cross(), 50, 36, 58), rect(-2, 83, 104, 42, K, .6), *(bar(91 + 5.5 * i, 5.500, (S, B)[i % 2], 1.800, 5) for i in range(5)))


def oak_with_white_nuts():
    """Three gold leaves and two white acorns with gold cups. 40 wide, 36 high."""
    out = "".join(oak_leaf(0, 2, a, 1.35, G) for a in (-78, 0, 78)) + path("M0 2V14", line=G, width=1.700)
    return out + "".join(turned(path("M-2.800 0C-2.800 5 -1 7 0 8C1 7 2.800 5 2.800 0z", S, width=.45) + path("M-3.300 .5C-3 -3 3 -3 3.300 .5z", G, width=.45), 180 - 25 * s, s * 5, 0) for s in (-1, 1))


def five_ears_corded():
    """Five gold ears tied with a white cord. 62 wide, 60 high."""
    out = "".join(turned(c.ear(G, stalk=22, beard=4, n=9), a, 0, 14) for a in (-44, 44, -22, 22, 0)) + path("M0 14L-10 28M0 14L-4 30M0 14L4 30M0 14L10 28", line=G, width=1.500)
    cord = "M0 13C-8 8 -14 20 -22 14C-28 9 -30 6 -28 12C-26 18 -20 10 -18 16M0 13C8 8 14 20 22 14C28 9 30 6 28 12C26 18 20 10 18 16M-4 11L4 16M4 11L-4 16"
    return out + path(cord, line=K, width=2.400) + path(cord, line=S, width=1.600)


T["150915"] = lambda: arms("y", R, 3, "VALE DE ÁGUA", *pair(oak_with_white_nuts(), 21, 18, 27), (five_ears_corded(), 50, 53, 56), tide(88, [S, B, S], 3.200, 3), folds="looped")


def little_castle_with_shield():
    """A gold tower, black windows, a small blue shield with white points on it. 24 wide, 32 high."""
    out = path("M-9 16L-8 -5H8L9 16z", G, width=.65) + path("M-10 -4V-12H-6V-9H-2V-12H2V-9H6V-12H10V-4z", G, width=.6) + path("M-5 -9V-17H-2.500V-15H2.500V-17H5V-9z", G, width=.55) + rect(-6, -1, 3, 4, K, .3) + rect(3, -1, 3, 4, K, .3)
    return out + path("M-3.500 5H3.500V10C3.500 13 1 14 0 15C-1 14 -3.500 13 -3.500 10z", B, width=.45) + "".join(circle(x, y, .8, S) for x, y in ((-1.700, 7), (1.700, 7), (0, 9.500), (-1.300, 11.500), (1.300, 11.500)))


def knight_of_paio_pires():
    import horses
    return horses.rider(S, S, rear=True)


T["151009"] = lambda: arms("r", R, 3, "FREGUESIA DE ALDEIA DE PAIO PIRES", *pair(little_castle_with_shield(), 15, 17, 26), (knight_of_paio_pires(), 50, 52, 74), tide(97, [S, B, S, B], 2.600, 3), border=(G, [(crucible(), 12, 12, 17), (M(crucible()), 88, 12, 17), (bunch(P, V), 10.500, 66, 19), (bunch(P, V), 89.500, 66, 19), (bunch(P, V), 50, 110, 19)], 20, 21, 60))


def adze():
    """A red adze: a blade with a curved handle. 34 wide, 34 high."""
    return path("M-4 -16L6 -17L12 -12L-6 9L-17 8z", R, width=.65) + path("M9 -15C19 -8 17 8 6 17L2 14C11 6 12 -4 5 -10z", R, width=.65) + path("M-1 -11L-10 5M5 -13L9 -10", width=.5)


def shuttle_with_thread():
    """A red boat-shaped shuttle, slanting, with its thread. 34 wide, 38 high."""
    thread = "M-12 -8C-18 -20 2 -10 8 -19M10 6C22 4 20 18 8 15C4 14 0 12 -2 12"
    out = path(thread, line=K, width=2.400) + path(thread, line=R, width=1.500)
    return out + turned(path("M0 -21C9 -12 9 12 0 21C-9 12 -9 -12 0 -21z", R, width=.7) + path("M0 -13C4 -7 4 7 0 13C-4 7 -4 -7 0 -13z", R, width=.6) + path("M0 -9V9", width=.6), 38)


def orange_tuft():
    """Green leaves with five oranges. 34 wide, 34 high."""
    r = random.Random(2)
    out = "".join(d.leaf(6 * math.sin(math.radians(a)), -6 * math.cos(math.radians(a)), a - 90 + r.uniform(-12, 12), 12, 5, V, .45) for a in range(0, 360, 24)) + "".join(d.leaf(0, 0, a, 9, 5, V, .45) for a in range(0, 360, 45))
    return out + "".join(circle(x, y, 3.600, "#f07a1c") + f'<circle cx="{x}" cy="{y}" r="3.600" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((-7, -7), (6, -8), (0, 1), (-8, 7), (7, 8)))


def nine_points():
    """Three by three fields, the corners and the middle blue with two wavy white bars."""
    out = ""
    for i in range(3):
        for j in range(3):
            x, y = j * 33.333, i * 36
            if (i + j) % 2 == 0:
                out += rect(x, y, 33.334, 36 if i < 2 else 54, B, .5)
                for k in (10, 25):
                    pts = [(x + 33.333 * t / 16, y + k + 1.500 * math.sin(math.tau * 2 * t / 16)) for t in range(17)]
                    out += path("M" + "L".join(f"{a:.1f} {b - 3:.1f}" for a, b in pts) + "L" + "L".join(f"{a:.1f} {b + 3:.1f}" for a, b in pts[::-1]) + "z", S, width=.5)
    return out + path("M33.333 -2V124M66.667 -2V124M-2 36H102M-2 72H102", width=.7)


T["151008"] = lambda: arms("g", S, 3, "ARRENTELA", nine_points(), (adze(), 50, 18, 29), *pair(orange_tuft(), 16.500, 54, 30), (shuttle_with_thread(), 50, 91, 31), folds="looped")


def palm_of_seixal():
    """A date palm with a brown scaly trunk and roots. 56 wide, 70 high."""
    brown = "#8a4f1d"
    out = path("M-3.500 0L-2.500 -42H2.500L3.500 0z", brown, width=.6) + "".join(path(f"M-3 {y}L0 {y - 3}L3 {y}", width=.6) for y in range(-2, -40, -4)) + "".join(path(f"M0 -1L{s * a} {b}", line=brown, width=1.700) for s in (-1, 1) for a, b in ((11, 3), (6, 6)))
    return out + "".join(turned(palm(V, 27, 9, 8), a, 0, -42) for a in (-118, -90, -62, -32, -4, 26, 58, 88, 116))


def pebbles():
    """Banks of white pebbles between black, at both sides and at the foot."""
    r, out = random.Random(8), path("M-2 78C14 77 20 84 26 96C32 106 42 108 50 108C58 108 68 106 74 96C80 84 86 77 102 78V126H-2z", K, width=.5)
    from shapely.geometry import Point, Polygon
    zone = Polygon([(-2, 80), (12, 80), (20, 87), (26, 100), (38, 108), (62, 108), (74, 100), (80, 87), (88, 80), (102, 80), (102, 126), (-2, 126)])
    for i in range(12):
        for j in range(27):
            x, y = -1 + j * 4 + (i % 2) * 2 + r.uniform(-.4, .4), 81 + i * 3.600 + r.uniform(-.4, .4)
            if zone.contains(Point(x, y)):
                out += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r.uniform(1.4, 1.9):.1f}" ry="{r.uniform(1.1, 1.5):.1f}" fill="{S}"/>'
    return out


T["151010"] = lambda: arms("p", S, 3, "FREGUESIA DO SEIXAL", (palm_of_seixal(), 50, 41, 76), *pair(lyre(P), 19, 54, 31), tide(83, [B, S, B], 2.600, 3), pebbles())
