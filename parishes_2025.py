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


def torn_galleon():
    """A black ship to the left on a rock, its red sails in rags. 78 wide, 60 high."""
    out = path("M-14 14L-10 -24M12 14L20 -30M-36 8L-46 0M30 8L34 -6M-24 -16L4 -26M-22 -2L4 -10M8 -18L32 -30M8 -4L34 -16", line=K, width=2)
    rag = lambda x, y, k=1, a=0: f'<g transform="translate({x} {y}) rotate({a}) scale({k})">' + piece(R, [(-13, 0), (0, -4), (13, -4)], [(13, -4), (10, 0), (14, 3)], [(14, 3), (6, 3), (7, 8)], [(7, 8), (0, 5), (-4, 10)], [(-4, 10), (-4, 5), (-12, 7)], [(-12, 7), (-8, 3), (-13, 0)], width=.5) + strokes([(-9, 2), (-2, 1), (6, 0)], width=.45) + "</g>"
    out += rag(-10, -20, .9, -18) + rag(-9, -5, 1, -14) + rag(20, -24, .9, -22) + rag(21, -9, 1, -18) + rag(35, 0, .55, -20)
    out += piece(K, [(-38, 8), (-26, 12), (-6, 15), (14, 14), (20, 9), (38, 6)], [(38, 6), (36, 14), (29, 24)], [(29, 24), (6, 29), (-14, 28)], [(-14, 28), (-28, 20), (-38, 8)], width=.5)
    out += strokes([(-32, 14), (-10, 20), (12, 20), (33, 14)], line=G, width=1) + "".join(circle(x, 17.500 - abs(x - 14) * .05, 1, G) for x in (0, 7, 14, 21, 27))
    return out + piece(K, [(-40, 30), (-34, 24), (-28, 25), (-22, 21), (-14, 26), (-6, 31)], [(-6, 31), (-40, 30)], width=.5)


T["110815"] = lambda: arms("b", S, 3, "ATALAIA - LOURINHÃ", *pair(sails(B, K), 18, 21, 32), (torn_galleon(), 50, 64, None, 82), tide(90, [V, S, V], 3, 3), (big_fish(R), 36, 101, None, 17), (big_fish(R), 67, 101, None, 17))


def laurel_spray():
    """A white twig of laurel that bends to the upper left, gold berries. 34 wide, 60 high."""
    pts = [(30, 28), (16, 22), (0, 8), (-10, -8), (-14, -30)]
    way, out = figures.soft(pts, 6), tube(pts, [3, 2.600, 2, 1.500, .8], S, .5)[0]
    for i in range(6, len(way), 3):
        (x0, y0), (x, y) = way[i - 1], way[i]
        a = math.degrees(math.atan2(y - y0, x - x0))
        out += d.leaf(x, y, a - 34, 14, 4.400, S, .45) + d.leaf(x, y, a + 34, 14, 4.400, S, .45)
    return out + d.leaf(*way[-1], a, 11, 4, S, .45) + "".join(circle(x, y, 2.200, G) + f'<circle cx="{x}" cy="{y}" r="2.200" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((-3, -2), (-14, -12), (-9, -24), (10, 13), (-16, -2)))


T["110816"] = lambda: arms("y", R, 3, "FREGUESIA DE LOURINHÃ", (laurel_spray(), 41, 41, 66), (M(laurel_spray()), 59, 41, 66), (shell(G), 50, 21, 28), *pair(lis(G), 17, 76, 23), tide(88, [S, V, S, V, S], 2.400, 4))


def bishop_of_almargem():
    """A purple mitre on a cross and a crosier, crossed. 76 wide, 44 high."""
    cross = path("M-1 42V-34H1V42z", P, width=.5) + path("M-2 -34V-40H-8V-44H-2V-50H2V-44H8V-40H2V-34z", P, width=.6)
    return turned(cross, -48) + turned(group(crosier(P), 0, 42), 48) + group(mitre(P, P), 0, 4, 1.150)


def potato_bush():
    """Green leaves on spreading stalks, red roots with tubers. 84 wide, 54 high."""
    out = "".join(path(p, line=V, width=1.500) for p in ("M0 6L0 -16", "M0 4C-12 0 -26 4 -40 -4", "M0 4C12 0 26 4 40 -4", "M0 2C-8 -6 -18 -10 -26 -12", "M0 2C8 -6 18 -10 26 -12"))
    for x, y in ((0, -18), (-7, -10), (7, -10), (-40, -5), (-32, 2), (-31, -6), (-22, 3), (-26, -13), (-18, -8), (-12, 0), (40, -5), (32, 2), (31, -6), (22, 3), (26, -13), (18, -8), (12, 0)):
        out += "".join(d.leaf(x, y, a, 6, 4.200, V, .4) for a in (-90, -20, 200, 45, 135))
    for x, y, a in ((-30, 18, 65), (-19, 22, 40), (-8, 27, 14), (4, 28, -5), (15, 24, -32), (28, 19, -62)):
        out += path(f"M0 7Q{x * .4} {y * .4 + 4} {x} {y}", line=R, width=1.500) + turned(path("M0 -4C3 -4 4 2 2 5C0 7 -3 6 -3 2C-3.500 -1 -2 -4 0 -4z", R, width=.5), a, x, y)
    return out


T["111129"] = lambda: arms("g", G, 3, "ALMARGEM DO BISPO", (bishop_of_almargem(), 50, 26, None, 66), bar(60, 18, R, 0, 1), (potato_bush(), 50, 90, None, 80))


def almond_tree():
    """A green round crown with gold almonds on a black trunk. 64 wide, 48 high."""
    out = path("M-3 22C-2 14 -2 8 -3 0H3C2 8 2 14 3 22L10 25L2 24L0 26L-2 24L-10 25z", K, width=.4)
    return out + f'<ellipse cx="0" cy="-8" rx="32" ry="14.500" fill="{V}" stroke="{K}" stroke-width=".7"/>' + path("".join(f"M{x} {y}q1.500 -2 3 0" for x, y in ((-26, -8), (-20, -14), (-12, -3), (-4, -12), (6, -16), (12, -4), (20, -12), (24, -5), (-16, -8), (2, -3), (-8, -18), (14, -10))), width=.5) + "".join(turned(path("M0 -2.200C1.700 -1 1.500 1.500 0 2.200C-1.500 1.500 -1.700 -1 0 -2.200z", G, width=.4), 25 * (i % 5) - 50, x, y) for i, (x, y) in enumerate(((-24, -11), (-17, -17), (-10, -10), (-20, -4), (-8, -2), (-2, -18), (0, -8), (8, -11), (4, 1), (13, -17), (18, -7), (25, -10), (12, 0), (-14, 1))))


T["111133"] = lambda: arms("Q gy", S, 4, "FREGUESIA DE QUELUZ", *((d.quina(few=True), x, 19, 22) for x in (21, 50, 79)), (almond_tree(), 50, 57, 44), (c.crescent(R, 90), 13, 66, 22), (c.crescent(R, -90), 87, 66, 22), tide(84, [B, S, B, S, B, S], 2.400, 4))


def lamb_with_banner():
    """The lamb of Saint John: it holds a white flag on a gold staff with a cross. 40 wide, 40 high."""
    staff = path("M-14 14L10 -24", line=K, width=2.600) + path("M-14 14L10 -24", line=G, width=1.700) + path("M5 -24L13 -19", line=G, width=1.700)
    flag = piece(S, [(7, -18), (14, -14), (20, -4), (19, 9)], [(19, 9), (15, 4), (11, 6)], [(11, 6), (10, -4), (3, -11)], [(3, -11), (7, -18)], width=.55) + strokes([(6, -14), (12, -8), (15, 3)], line=R, width=1)
    out = path("M-7 4L-10 14M-3 5L-3 16M8 5L8 16M12 4L14 16", line=K, width=3.200) + path("M-7 4L-14 9L-13 13M-3 5L-3 16M8 5L8 16M12 4L14 16", line=S, width=2.200)
    out += piece(S, [(-9, -4), (-2, -6), (8, -6), (15, -2)], [(15, -2), (16, 3), (11, 7)], [(11, 7), (0, 7), (-8, 6)], [(-8, 6), (-11, 1), (-9, -4)], width=.6) + piece(S, [(-8, 2), (-11, -6), (-12, -12)], [(-12, -12), (-17, -9), (-19, -11)], [(-19, -11), (-16, -16), (-10, -17), (-5, -10), (-4, 0)], [(-4, 0), (-8, 2)], width=.6)
    return staff + flag + out + piece(S, [(-10, -15), (-5, -15), (-4, -11)], [(-4, -11), (-8, -12), (-10, -15)], width=.45) + circle(-14.500, -13, .7, K)


def lamb_on_red():
    return circle(0, 0, 27, R) + f'<circle r="25.500" fill="none" stroke="{G}" stroke-width="3"/><circle r="27" fill="none" stroke="{K}" stroke-width=".7"/><circle r="24" fill="none" stroke="{K}" stroke-width=".5"/>' + group(lamb_with_banner(), 0, 2)


def bound_sheaf(fill=G):
    """A sheaf tied with red: a fan of ears above, straight stalks below. 26 wide, 30 high."""
    out = "".join(turned(path("M-1 4L-1.600 -10C-1.600 -14 0 -17 0 -17C0 -17 1.600 -14 1.600 -10L1 4z", fill, width=.45), a, 0, 2) for a in (-48, 48, -36, 36, -24, 24, -12, 12, 0)) + path("M-3 1L-8 14L-4 13L-2 15L0 13L2 15L4 13L8 14L3 1z", fill, width=.5) + path("M-3 4L-4.500 13M0 4V13M3 4L4.500 13", width=.4)
    return out + path("M-4 0H4V3.500H-4z", R, width=.45) + path("M-3 2C-9 -2 -12 6 -13 1M3 2C9 -2 12 6 13 1", line=R, width=1.500)


T["111134"] = lambda: arms("y", V, 3, "SÃO JOÃO DAS LAMPAS", (wheel_with_teeth(G, 16), 18, 21, 29), (bound_sheaf(), 82, 20, 28), (lamb_on_red(), 50, 50, 54), (stone_bridge([(0, 18, 15)], 25, 7, S, K, 6), 50, 89, None, 104), tide(97, [S, B, V, S], 2.200, 4))


def head_of_the_baptist():
    """The head of a man with long black hair and a beard. 34 wide, 44 high."""
    skin = "#f3cda8"
    out = piece(K, [(-6, -20), (4, -22), (13, -17), (16, -6), (17, 6), (13, 12)], [(13, 12), (0, 14), (-13, 12)], [(-13, 12), (-18, 5), (-15, -6), (-13, -16), (-6, -20)], width=.4)
    out += piece(skin, [(-6, 8), (-6, 16), (-11, 20)], [(-11, 20), (0, 23), (11, 20)], [(11, 20), (6, 16), (6, 8)], [(6, 8), (-6, 8)], width=.5)
    out += piece(skin, [(-9, -10), (-4, -14), (4, -14), (9, -10)], [(9, -10), (9.500, 0), (6, 9), (0, 14)], [(0, 14), (-6, 9), (-9.500, 0), (-9, -10)], width=.5)
    out += piece(K, [(-9, 0), (-5, 4), (-3, 3.500), (0, 4.500), (3, 3.500), (5, 4), (9, 0)], [(9, 0), (8, 10), (0, 17)], [(0, 17), (-8, 10), (-9, 0)], width=.3)
    return out + path("M-3 7Q0 5.800 3 7Q0 9 -3 7z", "#c4574a", width=.3) + strokes([(-6.500, -6.500), (-4, -7.500), (-1.800, -6.500)], [(1.800, -6.500), (4, -7.500), (6.500, -6.500)], [(.5, -5), (1.300, 1), (-.8, 1.600)], width=.8) + circle(-4, -4.300, 1.100, K) + circle(4, -4.300, 1.100, K)


T["111135"] = lambda: arms("r", G, 4, "TERRUGEM - SINTRA", (bound_sheaf(V), 18, 19, 28), (bunch(P, V), 82, 19, 28), (circle(0, 0, 27, R) + f'<circle r="27" fill="none" stroke="{K}" stroke-width=".7"/>' + group(head_of_the_baptist(), 0, 1), 50, 56, 56), tide(92, [B, S, B, S], 2.600, 3))


def wavy_chevron(offset, broad, fill, amp=1.600):
    """One strip of a chevron with waves; offset moves it down."""
    pts = []
    for i in range(61):
        t = i / 60
        x, y = (-4 + 54 * t, 92 - 50 * t)
        w = amp * math.sin(math.tau * 4 * t)
        pts.append((x - w * .5, y - w))
    for i in range(1, 61):
        t = i / 60
        x, y = (50 + 54 * t, 42 + 50 * t)
        w = amp * math.sin(math.tau * 4 * (1 - t))
        pts.append((x + w * .5, y - w))
    return path("M" + "L".join(f"{x:.1f} {y + offset:.1f}" for x, y in pts) + "L" + "L".join(f"{x:.1f} {y + offset + broad:.1f}" for x, y in pts[::-1]) + "z", fill, width=.7)


def cask_with_red():
    """A gold cask that stands, its hoops red. 26 wide, 36 high."""
    out = path("M-10 -18H10C14 -8 14 8 10 18H-10C-14 8 -14 -8 -10 -18z", G, width=.7) + path("M-5 -18C-7 -6 -7 6 -5 18M0 -18V18M5 -18C7 -6 7 6 5 18", width=.5)
    return out + "".join(path(f"M{-w} {y}H{w}V{y + 3.500}H{-w}z", R, width=.45) for y, w in ((-17, 10.500), (-9, 12.500), (5.500, 12.500), (13.500, 10.500))) + circle(0, 0, 1.400, K)


T["111328"] = lambda: arms("w", P, 3, "DOIS PORTOS", *pair(cask_with_red(), 19, 23, 30), wavy_chevron(0, 8, S), wavy_chevron(8, 8, B), wavy_chevron(16, 8, S), (white_engine(), 56, 95, None, 55), folds="looped")


def white_engine():
    from parishes import locomotive
    black = locomotive()
    return black.replace(f'fill="{K}"', 'fill="#x"').replace(f'"{S}"', f'"{K}"').replace("#x", S)


def fountain_with_jets():
    """A white fountain with two basins, thin jets from the top. 40 wide, 46 high."""
    out = path("".join(f"M0 -12C{x} -26 {x * 2.2:.1f} -20 {x * 2.4:.1f} -4" for x in (-2.500, -5, 2.500, 5)), line=S, width=1)
    return out + path("M-10 -5H10C8 -1 4 0 2 1V8H-2V1C-4 0 -8 -1 -10 -5z", S, width=.6) + rect(-1.500, -13, 3, 8, S, .5) + path("M-20 6H20V8C17 14 8 16 0 16C-8 16 -17 14 -20 8z", S, width=.65) + path("M-3 16H3L4 24H7V27H-7V24H-4z", S, width=.55) + path("M-18 9.500H18", width=.45)


T["111329"] = lambda: arms("y", B, 3, "MACEIRA - TORRES VEDRAS", (c.sun(G, 16), 50, 26, 40), bar(54, 7.500, S, 2.600, 3), bar(61.500, 7.500, V, 2.600, 3), bar(69, 7.500, S, 2.600, 3), (fountain_with_jets(), 50, 95, 42))


def ears_of_runa():
    """Two pairs of gold ears that cross, with blades, tied with a white ribbon. 88 wide, 60 high."""
    out = "".join(turned(c.ear(G, stalk=44, beard=5, n=7), s * a, 0, 26) for s in (-1, 1) for a in (62, 40)) + "".join(piece(G, [(s * 2, 24), (s * 14, 6), (s * 12, -14)], [(s * 12, -14), (s * 18, 6), (s * 4, 26)], width=.5) + path(f"M{s * -2} 24L{s * 30} 34L{s * 4} 27z", G, width=.5) for s in (-1, 1))
    return out + "".join(piece(S, [(0, 22), (s * 10, 17), (s * 18, 22), (s * 26, 20)], [(s * 26, 20), (s * 24, 25), (s * 16, 26)], [(s * 16, 26), (s * 8, 22), (0, 26)], width=.5) for s in (-1, 1)) + rect(-3.500, 21, 7, 5.500, S, .5)


T["111330"] = lambda: arms("w", V, 3, "RUNA", (ears_of_runa(), 50, 42, None, 90), (bunch(P, G), 50, 21, 31), (stone_bridge([(0, 24, 17)], 28, 9, S, K, 7), 50, 86, None, 104), tide(97, [S, B, S], 2.200, 4))


def red_tiara():
    """A papal tiara with three crowns and its two ribbons. 58 wide, 38 high."""
    out = "".join(piece(R, [(s * 6, 9), (s * 14, 13), (s * 20, 8), (s * 27, 10)], [(s * 27, 10), (s * 29, 18)], [(s * 29, 18), (s * 24, 19)], [(s * 24, 19), (s * 23, 13), (s * 15, 18), (s * 6, 14)], width=.55) for s in (-1, 1))
    out += piece(R, [(-11, 12), (-12, 0), (-7, -12), (0, -15)], [(0, -15), (7, -12), (12, 0), (11, 12)], [(11, 12), (0, 14), (-11, 12)], width=.7)
    for y, w in ((-7, 9), (1, 12.500), (9, 12.500)):
        out += path(f"M{-w} {y}Q0 {y + 3} {w} {y}V{y - 2}" + "".join(f"L{w - w * 2 * (i + .5) / 5:.1f} {y - 5}L{w - w * 2 * (i + 1) / 5:.1f} {y - 1}" for i in range(5)) + "z", R, width=.55)
    return out + path("M-1 -15V-17.500H-3V-19.500H-1V-22H1V-19.500H3V-17.500H1V-15z", R, width=.5)


def maize_with_white_cob():
    """A green maize plant with one white cob at its top. 26 wide, 34 high."""
    out = tube([(0, 16), (0, -4)], [2.600, 2], V, .5)[0]
    for s, y, x, up in ((-1, 12, 11, 5), (1, 13, 12, 4), (-1, 6, 10, -4), (1, 5, 11, -5)):
        out += piece(V, [(0, y), (s * x * .4, up), (s * x * .8, up - 1), (s * (x + 1), up + 11)], [(s * (x + 1), up + 11), (s * x * .7, up + 5), (s * x * .4, y - 2), (0, y + 3)], width=.5)
    return out + f'<g transform="translate(0 -9) scale(.62)">{cob(S, V)}</g>'


T["130742"] = lambda: arms("b", G, 3, "PAÇOS DE GAIOLO", (red_tiara(), 50, 21, 38), *((maize_with_white_cob(), x, 56, 31) for x in (18, 50, 82)), mound(80, 100, K), path("M22 82C40 80 58 84 56 88C52 92 40 88 42 92C46 96 58 94 64 100C70 104 78 104 84 106M60 94C68 94 72 92 78 96", line=S, width=1.800), tide(97, [S, B, S, B], 2.400, 3))


def red_tower_of_penha():
    """A slender red tower on a broader foot, white joints, door and slit. 28 wide, 54 high."""
    out = path("M-11 -14V-27H-7V-23H-4V-27H4V-23H7V-27H11V-14L9 -11V2H-9V-11z", R, width=.7) + path("M-12 2H12L13 6V27H-13V6z", R, width=.7)
    out += path("".join(f"M{-w} {y}H{w}" for y, w in ((-19, 11), (-14, 11), (-9, 9), (-4, 9), (1, 9), (7, 13), (12, 13), (17, 13), (22, 13))) + "".join(f"M{x} {y}v5" for i, y in enumerate((-19, -14, -9, -4)) for x in ((-5, 5) if i % 2 else (-7, 0, 7))) + "".join(f"M{x} {y}v5" for i, y in enumerate((7, 12, 17, 22)) for x in ((-9, 9) if i % 2 else (-6, 6))), line=S, width=.6)
    return out + path("M-4 27V17C-4 11 4 11 4 17V27z", S, width=.6) + rect(-1.200, -11, 2.400, 7, S, .45)


def hill_with_spiral():
    spiral = "M" + "L".join(f"{50 + (1.2 + a / 90) * math.cos(math.radians(a)):.1f} {82 + (1.2 + a / 90) * math.sin(math.radians(a)):.1f}" for a in range(0, 990, 15))
    return mound(77, 98, K, 10, 32) + mound(77, 98, K, 90, 32) + path("M2 122C22 96 34 66 42 61H58C66 66 78 96 98 122z", K, S, .5) + path(spiral, line=S, width=1.900)


T["130743"] = lambda: arms("b", S, 3, "PENHA LONGA", hill_with_spiral(), (red_tower_of_penha(), 50, 33, 54), tide(92, [S, B, S, B, S], 2.600, 3), folds="looped")
T["130815"] = lambda: arms("Q wg", V, 4, "CUSTÓIAS - MATOSINHOS", (cross_of_malta(S), 50, 24, 33), *pair(shell(G), 17, 24, 25), (stone_bridge([(0, 24, 20)], 32, 13, S, K, 8), 50, 74, None, 104), tide(92, [S, B, S], 2.600, 3))


def stone_mallet():
    """A white square mallet that stands on its handle. 18 wide, 30 high."""
    return path("M-1.600 -4H1.600V15H-1.600z", S, width=.55) + path("M-9 -14L6 -15L9 -12V-6L-6 -4L-9 -7z", S, width=.65) + path("M-6 -4V-11L9 -12M-6 -11L-9 -14", width=.5)


T["130816"] = lambda: arms("Q wg", V, 4, "GUIFÕES", *pair(cob(G, G), 18, 21, 35), (stone_mallet(), 50, 34, 31), (stone_bridge([(0, 21, 24)], 34, 11, S, K, 8), 50, 81, None, 104))


def obelisk(fill=B, foot=7, high=46):
    """A slender pillar with a point, on a stepped foot; joints. """
    t = -high / 2
    out = path(f"M0 {t}L2.300 {t + 4}L4 {-t - 10}H-4L-2.300 {t + 4}z", fill, width=.6) + path(f"M-{foot * .75:.1f} {-t - 10}H{foot * .75:.1f}V{-t - 3}H{foot}V{-t}H-{foot}V{-t - 3}H-{foot * .75:.1f}z", fill, width=.6)
    return out + path(f"M-2.300 {t + 4}H2.300" + "".join(f"M{-2.3 - i * .28:.1f} {t + 4 + i * (high - 14) / 6:.1f}H{2.3 + i * .28:.1f}" for i in range(1, 6)), width=.45)


def plough_of_lavra():
    """A white plough with black lines, its beam and chain to the left. 74 wide, 28 high."""
    out = piece(S, [(-36, -8), (-20, -10), (-4, -4), (6, 4)], [(6, 4), (2, 6)], [(2, 6), (-6, 0), (-20, -6), (-36, -5)], [(-36, -5), (-36, -8)], width=.6) + path("M-37 -12H-33V-2H-37z", S, width=.5)
    out += "".join(piece(S, [(4, 4), (14, -2), (24, -10), (36, -13 + e)], [(36, -13 + e), (36, -10 + e)], [(36, -10 + e), (24, -6), (14, 4), (8, 8)], [(8, 8), (4, 4)], width=.55) for e in (0, 5))
    out += path("M-22 13L-8 6L6 1L14 7L8 12z", S, width=.65) + path("M-22 13L-14 9H2L8 12z", K, S, .4)
    return out + link_chain([(-34, -3), (-24, 3), (-10, 1)], 9, S)


def two_oared_boat():
    """A red fishing boat, white lines, two oars over its stern. 74 wide, 28 high."""
    out = "".join(turned(path("M-24 -1H4V-3.500C10 -5 16 -4 18 0C16 4 10 5 4 3.500V1H-24z", R, K, .55), a, x, y) for a, x, y in ((-28, 20, -3), (-22, 22, 1)))
    out += piece(R, [(-37, -12), (-26, -3), (-8, 1), (10, 1), (30, -1)], [(30, -1), (26, 10)], [(26, 10), (0, 12), (-24, 11)], [(-24, 11), (-31, 2), (-37, -12)], width=.7)
    return out + strokes([(-31, -3), (-18, 4), (4, 6), (28, 4)], [(-28, 3), (-14, 8), (6, 9), (27, 7)], line=S, width=.9)


T["130817"] = lambda: arms("Q gw", S, 4, "LAVRA", chief(B, 33), (plough_of_lavra(), 50, 17, 26), (obelisk(B, 6.500, 44), 50, 57, 44), (two_oared_boat(), 52, 83, 30), tide(95, [V, S, V, S], 2.600, 3))


def tall_lighthouse():
    """A white ribbed lighthouse, its lantern gold, on a red foot. 18 wide, 78 high."""
    out = path("M-4.500 -29H4.500L7 32H-7z", S, width=.65) + path("".join(f"M{-4.6 - i * .16:.1f} {-25 + i * 3.8:.1f}Q0 {-23.5 + i * 3.8:.1f} {4.6 + i * .16:.1f} {-25 + i * 3.8:.1f}" for i in range(15)), width=.45)
    out += path("M-9 32H9L10 39H-10z", R, width=.65) + path("M-6.500 -31H6.500V-28.500H-6.500z", S, width=.5) + path("M-3.500 -36.500H3.500V-31H-3.500z", G, width=.5) + path("M-4 -36.500C-3 -39.500 3 -39.500 4 -36.500z", S, width=.5)
    return out + path("M0 -38.500V-41", width=.8)


T["130818"] = lambda: arms("Q gw", B, 4, "LEÇA DA PALMEIRA", mound(80, 102, G), (tall_lighthouse(), 50, 45, 82), *pair(overseas_anchor(), 19, 53, 40), tide(95, [V, S, V, S], 2.600, 3))


def overseas_anchor():
    """A gold anchor with a white rope round it. 26 wide, 40 high."""
    cord = "M0 -16C10 -12 8 -6 0 -4C-8 -2 -8 4 0 6C6 8 6 14 1 17"
    return group(anchor(G), 0, 0, 1.250) + path(cord, line=K, width=2.200) + path(cord, line=S, width=1.300)


def wall_of_leca():
    """White masonry from side to side with pointed battlements and three slits."""
    out = path("M-4 48" + "".join(f"V48H{x - 5}V41L{x} 37.500L{x + 5} 41V48" for x in (10, 30, 50, 70, 90)) + "H104V104H-4z", S, width=.7)
    rows = range(54, 100, 7)
    return out + path("M-4 48H104" + "".join(f"M-4 {y}H104" for y in rows) + "".join(f"M{x} {y}v-7" for i, y in enumerate(rows) for x in range(-2 + i % 2 * 7, 102, 14)), width=.5) + "".join(rect(x - 2.600, 60, 5.200, 12, K, .4) for x in (13, 50, 87))


T["130819"] = lambda: arms("w", R, 4, "LEÇA DO BAILIO", wall_of_leca(), (cross_of_malta(S), 50, 19, 30), tide(88, [B, S, B], 3.600, 2.500))


def arch_of_matosinhos():
    """The white arch on two pairs of pillars, a cross on top, a gold cross in its opening. 48 wide, 74 high."""
    out = "".join(path(f"M{s * 11} 33H{s * 24}V29H{s * 22}V-10H{s * 24}V-14H{s * 11}V-10H{s * 13}V29H{s * 11}z", S, width=.65) + path(f"M{s * 17.5} 29V-10M{s * 11} 29H{s * 24}M{s * 11} -10H{s * 24}", width=.5) + path(f"M{s * 16} -14H{s * 22}V-20L{s * 19} -25L{s * 16} -20z", S, width=.55) for s in (-1, 1))
    out += path("M-17 -14C-17 -36 17 -36 17 -14H11C11 2 11 -8 11 -8C11 -20 -11 -20 -11 -8V-14z", S, width=.65) + path("M-14 -14C-14 -30 14 -30 14 -14", width=.5) + path("M-4 -29H4V-32H-4z", S, width=.5) + path("M-.8 -32V-37H-3V-38.500H-.8V-41H.8V-38.500H3V-37H.8V-32z", K, width=.3)
    return out + path("M-1.300 17V6H-6V3.400H-1.300V-2H1.300V3.400H6V6H1.300V17z", G, width=.5)


T["130820"] = lambda: arms("w", V, 3, "FREGUESIA DE MATOSINHOS", (arch_of_matosinhos(), 50, 45, 78), *pair(anchor(G), 15, 57, 36), tide(91, [S, V, S, B, S], 2.200, 3.500))


def purple_obelisk():
    """A purple pillar of stacked blocks on a high stepped foot. 38 wide, 84 high."""
    out = path("M-19 42H19V39H8L6 33V20H9V17H-9V20H-6V33L-8 39H-19z", P, width=.6)
    for i, y in enumerate((17, 7, -3, -13, -23)):
        out += path(f"M{-6 + i * .7:.1f} {y}L{-5 + i * .7:.1f} {y - 8}H{5 - i * .7:.1f}L{6 - i * .7:.1f} {y}z", P, width=.55) + (rect(-4.5 + i * .6, y - 10, 9 - i * 1.2, 2, P, .45))
    return out + path("M-2.300 -33L0 -42L2.300 -33z", P, width=.55) + path("M-6 33H6M-6 20H6", width=.5)


def red_bell():
    """A red bell with gold lines and a gold clapper. 26 wide, 36 high."""
    return circle(0, 15.500, 2.700, G) + f'<circle cx="0" cy="15.500" r="2.700" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M-3 -11C-5 -19 5 -19 3 -11", line=K, width=3.400) + path("M-3 -11C-5 -19 5 -19 3 -11", line=R, width=2.200) + piece(R, [(-6, -11), (-7, 0), (-9, 8), (-13, 13)], [(-13, 13), (13, 13)], [(13, 13), (9, 8), (7, 0), (6, -11)], [(6, -11), (0, -13), (-6, -11)], width=.65) + path("M-9.300 8.500H9.300M-6.500 -7H6.500", line=G, width=.9)


T["130821"] = lambda: arms("Q gw", S, 4, "PERAFITA - MATOSINHOS", (purple_obelisk(), 50, 50, 84), *pair(red_bell(), 17, 63, 38), bar(97, 6, V, 2.600, 3), bar(109, 6, V, 2.600, 3))


def fountain_wall():
    """A blue wall of ashlar with a gable, a cross and two pinnacles; water from seven spouts. 60 wide, 56 high."""
    out = path("M-28 24V-8H28V24z", B, width=.7) + path("M-30 -8H30V-11H-30z", B, width=.55) + piece(B, [(-19, -11), (-17, -17), (-12, -13), (-7, -14), (-6, -19)], [(-6, -19), (0, -22), (6, -19)], [(6, -19), (7, -14), (12, -13), (17, -17), (19, -11)], [(19, -11), (-19, -11)], width=.55)
    out += path("M-1 -20V-27H-3.500V-29H-1V-32H1V-29H3.500V-27H1V-20z", B, width=.45) + "".join(path(f"M{s * 27 - 2.500} -11V-17L{s * 27} -24L{s * 27 + 2.500} -17V-11z", B, width=.5) for s in (-1, 1))
    out += path("".join(f"M-28 {y}H28" for y in range(-4, 24, 4)) + "".join(f"M{x} {y}v-4" for i, y in enumerate(range(-4, 25, 4)) for x in range(-24 + i % 2 * 4, 28, 8)), width=.4) + rect(-6, 8, 12, 5, B, .5)
    return out + "".join(path(f"M{x} 18C{x + 2.5} 19 {x + 2} 24 {x + 2.500} 27", line=K, width=1.900) + path(f"M{x} 18C{x + 2.5} 19 {x + 2} 24 {x + 2.500} 27", line=S, width=1.100) for x in range(-24, 25, 8))


def leafy_orle():
    """A garland of single green leaves that follows the edge of the shield."""
    line = "M12 13H88V72C88 96 70 107 50 112C30 107 12 96 12 72z"
    out = path(line, line=V, width=1.200)
    spots = [(x, 13, 0) for x in range(16, 88, 9)] + [(88, y, 90) for y in range(20, 76, 10)] + [(87, 84, 100), (82, 94, 125), (73, 102, 145), (62, 108, 158)]
    spots += [(12, y, 90) for y in range(20, 76, 10)] + [(13, 84, 80), (18, 94, 55), (27, 102, 35), (38, 108, 22)]
    for x, y, a in spots:
        if y == 13:
            out += d.leaf(x + (4 if x < 50 else -4), 17, -125 if x < 50 else -55, 16, 7, V, .5)
        else:
            out += d.leaf(x + (-3 if x > 50 else 3), y + 7, (-52 if x > 50 else -128) + (0 if y < 80 else (y - 80) * (-.6 if x > 50 else .6)), 17, 7, V, .5)
    return out


T["130824"] = lambda: arms("G gw", S, 5, "SENHORA DA HORA", leafy_orle(), (fountain_wall(), 50, 53, 58))


def staff_and_kettle():
    """A gold crook that stands in a gold kettle whose handle it carries. 24 wide, 88 high."""
    way = "M0 44V-26C0 -34 6 -32 6 -38C6 -45 -8 -45 -8 -36"
    out = path("M-9 -2C-15 -22 15 -22 9 -2", line=K, width=2.800) + path("M-9 -2C-15 -22 15 -22 9 -2", line=G, width=1.700)
    out += path(way, line=K, width=4) + path(way, line=G, width=2.700)
    return out + piece(G, [(-9, -2), (-6, 3), (-11, 8), (-9, 15), (0, 18)], [(0, 18), (9, 15), (11, 8), (6, 3), (9, -2)], [(9, -2), (0, -.5), (-9, -2)], width=.7) + f'<ellipse cx="0" cy="-2" rx="9" ry="2" fill="{G}" stroke="{K}" stroke-width=".6"/>' + path("M-7 3H7", width=.5)


T["130823"] = lambda: arms("G wg", R, 5, "CIDADE DE S. MAMEDE DE INFESTA", mound(68, 100, K), tide(93, [S, B, S, B, S], 2, 4), *pair(cross_of_malta(S), 18, 20, 28), (staff_and_kettle(), 50, 45, 82))


def carding_wheel():
    """A white wheel that lies flat with pegs on its rim, on an upright axle. 90 wide, 52 high."""
    out = rect(-4, -26, 8, 52, S, .65)
    rim = f'<ellipse cx="0" cy="0" rx="41" ry="13.500" fill="none" stroke="{K}" stroke-width="7"/><ellipse cx="0" cy="0" rx="41" ry="13.500" fill="none" stroke="{S}" stroke-width="5.600"/>'
    out += path("M-39 0L39 0M-24 -11L24 11M24 -11L-24 11", line=K, width=3) + path("M-39 0L39 0M-24 -11L24 11M24 -11L-24 11", line=S, width=1.800) + rim
    pegs = "".join(f"M{41 * math.cos(math.radians(a)):.1f} {13.5 * math.sin(math.radians(a)) - 2:.1f}v-5.500" for a in range(0, 360, 15))
    return out + path(pegs, line=K, width=2.100) + path(pegs, line=S, width=1.100) + rect(-4, -26, 8, 24, S, .65) + path("M-4 -23H4M-4 23H4", width=.5)


T["130920"] = lambda: arms("w", R, 3, "ARREIGADA", (crossed_keys(G, S, S, 66), 50, 23, None, 84), (carding_wheel(), 50, 66, None, 82), bar(96, 6, S, 2.400, 4), bar(102, 6, B, 2.400, 4), bar(108, 6, S, 2.400, 4), folds="looped")


def torn_mantle():
    """A purple mantle torn in two halves that hang from the sides and meet below. 90 wide, 72 high."""
    half = piece(P, [(0, 30), (-18, 28), (-28, 12), (-36, -36)], [(-36, -36), (-44, 0)], [(-44, 0), (-41, 2)], [(-41, 2), (-42, 8)], [(-42, 8), (-37, 10)], [(-37, 10), (-37, 16)], [(-37, 16), (-31, 18)], [(-31, 18), (-29, 24)], [(-29, 24), (-22, 26)], [(-22, 26), (-18, 32)], [(-18, 32), (-9, 33)], [(-9, 33), (0, 36)], [(0, 36), (0, 30)], width=.65) + strokes([(-37, -20), (-36, 2), (-24, 22)], [(-34, 2), (-26, 16), (-14, 28)], line=S, width=.6)
    return half + M(half)


def black_dagger():
    """A black sword, its point down. 14 wide, 72 high."""
    return path("M-3 -22H3V20L0 36L-3 20z", K, S, .5) + path("M0 -20V24", line=S, width=.7) + path("M-8 -26H8V-22H-8z", K, S, .4) + rect(-1.500, -34, 3, 8, K, .3) + circle(0, -35, 2.500, K)


T["131507"] = lambda: arms("b", S, 4, "CAMPO - VALONGO", (torn_mantle(), 50, 61, None, 84), (black_dagger(), 50, 38, 68), *pair(c.ear(V, stalk=14, beard=7, n=6), 37, 42, 44), *pair(path("M-4 -8H4V-5.500H-4zM-3 -5.500H3L6 8H-6z", B, width=.6), 14, 14, 16), bar(99, 6, B, 2.600, 2.500), bar(111, 6, B, 2.600, 2.500))
T["131508"] = lambda: arms("Q gw", S, 4, "SOBRADO - VALONGO", (path("M-24 -14C-27 24 27 24 24 -14C20 13 -20 13 -24 -14z", B, width=.7), 50, 38, 36), (c.rose(R, G, V), 50, 25, 36), *pair(c.ear(V, stalk=20, beard=14, n=8), 14, 40, 62), mound(76, 98, V, 14, 34), mound(76, 98, V, 86, 34), mound(66, 104, V, 50, 40))



def crossed_rake_and_hoe():
    """A black rake and a black hoe on blue handles, crossed. 90 wide, 34 high."""
    rod = path("M-1.500 -44H1.500V44H-1.500z", B, S, .5)
    rake = turned(M(rod + path("M-3 -46H3V-32H-3z", B, S, .5) + "".join(path(f"M3 {-45 + i * 2.6}C9 {-45 + i * 2.6} 14 {-44 + i * 2.6} 17 {-41 + i * 2.6}L16 {-40 + i * 2.6}C12 {-42.500 + i * 2.6} 8 {-43 + i * 2.6} 3 {-43.500 + i * 2.6}z", K, S, .3) for i in range(6))), -70)
    hoe = turned(M(rod + path("M-2.500 -46H2.500V-37H-2.500zM-3 -45L-19 -42L-20 -31L-3 -36z", K, S, .5)), 70)
    return hoe + M(M(rake))


def blue_anchor_red_rope():
    cord = "M0 -16C10 -12 8 -6 0 -4C-8 -2 -8 4 0 6C6 8 6 14 1 17"
    return group(anchor(B), 0, 0, 1.250) + path(cord, line=K, width=2.300) + path(cord, line=R, width=1.500)


T["131316"] = lambda: arms("b", S, 3, "AGUÇADOURA", (crossed_rake_and_hoe(), 50, 23, None, 80), (blue_anchor_red_rope(), 50, 64, 46), tide(91, [V, S, V, S], 2.600, 3))


def black_crook_red_gourd():
    """A black crook that opens to the left, a red gourd tied to it. 22 wide, 86 high."""
    way = "M3 43V-26C3 -40 -9 -44 -10 -33"
    out = path(way, line=K, width=4.400)
    return out + path("M1 -28L6 -26M1 -24C6 -20 8 -22 9 -16", line=R, width=1.500) + circle(9, -13, 3.500, R) + circle(10, -5.500, 5.500, R) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width=".55"/>' for x, y, r in ((9, -13, 3.500), (10, -5.500, 5.500)))


def sphere_on_green():
    """A gold armillary sphere, green behind. 34 wide."""
    out = circle(0, 0, 15.500, V)
    out += "".join(path(f"M{-w} {y}H{w}", line=K, width=2.900) + path(f"M{-w} {y}H{w}", line=G, width=1.800) for y, w in ((-9, 12.500), (-4.500, 14.700), (0, 15.500), (4.500, 14.700), (9, 12.500)))
    out += path("M-12.500 -10.500L-10 -13L12.500 10.500L10 13z", G, width=.55)
    return out + f'<circle r="15.500" fill="none" stroke="{K}" stroke-width="3.600"/><circle r="15.500" fill="none" stroke="{G}" stroke-width="2.400"/>' + "".join(circle(x, y, 1.500, G) for x, y in ((0, -18), (0, 18)))


T["131317"] = lambda: arms("g", G, 3, "AMORIM", (black_crook_red_gourd(), 50, 45, 82), *pair(sphere_on_green(), 21, 54, 38), (red_plough_with_chain(), 50, 101, None, 58), folds="looped")


def oak_twig_red_acorns():
    """A green oak twig with three red acorns. 30 wide, 36 high."""
    out = "".join(tube(p, [2, 1.700, 1.200], V, .45)[0] for p in ([(4, 18), (1, 6), (0, -10)], [(3, 12), (-6, 4), (-11, -6)], [(3, 10), (8, 2), (12, -6)]))
    out += "".join(oak_leaf(x, y, a, k) for x, y, a, k in ((1, 10, -80, .8), (3, 12, 85, .85), (0, 0, -45, .75), (2, 0, 50, .75), (5, 16, 120, .7), (-8, 0, -95, .65)))
    return out + "".join(path(f"M{x - 2.800} {y}C{x - 3} {y - 5} {x - 1} {y - 7} {x} {y - 8}C{x + 1} {y - 7} {x + 3} {y - 5} {x + 2.800} {y}z", R, width=.5) + path(f"M{x - 3.300} {y}C{x - 3} {y + 3} {x + 3} {y + 3} {x + 3.300} {y}z", V, width=.5) for x, y in ((0, -11), (-12, -7), (13, -7)))


def black_aqueduct():
    """A black aqueduct with five arches and white joints. From side to side."""
    out = path("M-4 82H104V126H-4z", K, width=.3) + "".join(path(f"M{x - 6.500} 126V96C{x - 6.500} 86 {x + 6.500} 86 {x + 6.500} 96V126z", G, S, .6) for x in (12, 31, 50, 69, 88))
    lines = "M-4 85.500H104" + "".join(f"M{x} 82v3.500" for x in range(0, 104, 6)) + "".join(f"M{x - 2.500} {y}H{x + 2.500}" for x in (2.500, 21.500, 40.500, 59.500, 78.500, 97.500) for y in range(93, 124, 4))
    return out + path(lines, line=S, width=.6)


T["131318"] = lambda: arms("b", G, 3, "ARGIVAI", (recoloured(balance_on_sword(B, B), S, B), 50, 27, None, 54), *pair(oak_twig_red_acorns(), 22, 62, 36), black_aqueduct(), folds="looped")


def white_wooden_plough():
    """A white plough with one long handle, its beam to the left. 74 wide, 26 high."""
    out = piece(S, [(-34, -4), (-18, -3), (0, 1), (14, 5)], [(14, 5), (12, 8)], [(12, 8), (-4, 4), (-20, 0), (-34, -1)], [(-34, -1), (-34, -4)], width=.6)
    out += path("M-37 -8H-33V4H-37z", K, S, .4) + path("M-33 2C-30 9 -22 7 -24 1", line=S, width=1.300)
    return out + piece(S, [(8, 8), (18, -2), (26, -10), (38, -11)], [(38, -11), (38, -8)], [(38, -8), (28, -7), (20, 2), (12, 11)], [(12, 11), (8, 8)], width=.6) + path("M-18 14L-6 7L8 5L12 9L6 14z", S, width=.65) + path("M-14 13L6 11M-4 6V-3M-1 6V-3", width=.55)


T["131321"] = lambda: arms("w", B, 3, "NAVAIS - PÓVOA DE VARZIM", (orb(), 50, 21, 36), (white_wooden_plough(), 50, 60, None, 78), (fountain(), 50, 96, 30))


def red_loom():
    """A red loom with its rug of blue, white and red. 58 wide, 44 high."""
    rug = "".join(rect(x, 4, 2.400, 14, col, .3) for x, col in zip([-12 + i * 2.4 for i in range(10)], (B, S, R, S, B, B, S, R, S, B)))
    out = rug + path("".join(f"M{-11 + i * 2.4:.1f} 18v3" for i in range(10)), line=K, width=.7) + path("M-22 -18L-18 -16V2M22 -18L18 -16V2", line=K, width=2.600) + path("M-22 -18L-18 -16V2M22 -18L18 -16V2", line=R, width=1.600)
    out += path("M-26 -20H26V-16.500H-26zM-20 1H20V4.500H-20z", R, width=.6) + path("M-15 -13H15V-1H-15z", "none", K, .5) + path("".join(f"M{x} -16V1" for x in range(-12, 13, 3)), width=.4)
    return out + "".join(path(f"M{s * 27} -21H{s * 23.500}V21H{s * 27}z", R, width=.6) + path(f"M{s * 29} 2H{s * 18}V5.500H{s * 29}zM{s * 19} 5L{s * 17} 21H{s * 14}L{s * 16} 5z", R, width=.5) for s in (-1, 1))


T["131323"] = lambda: arms("b", G, 3, "TERROSO", (fountain(), 50, 20, 27), (red_loom(), 50, 57, None, 60), path("M-4 86H4V91H14V86H22V91H32V86H40V91H50V86H60V91H68V86H78V91H86V86H96V91H104V126H-4z", K, width=.4), path("".join(f"M-4 {y}H104" for y in range(96, 124, 5)) + "".join(f"M{x} {y}v-5" for i, y in enumerate(range(96, 124, 5)) for x in range(-1 + i % 2 * 5, 104, 10)), line=S, width=.8), folds="looped")
T["131638"] = lambda: arms("y", V, 3, "ARCOS - VILA DO CONDE", (balance_on_sword(), 50, 37, None, 74), (stone_bridge([(-37, 11, 15), (0, 17, 21), (37, 11, 15)], 31, 8, S, K, 5), 50, 84, None, 104), tide(97, [S, B, S], 2.800, 3))


def red_spinning_wheel():
    """A red spinning wheel on its bench. 56 wide, 60 high."""
    out = path("M-27 18L22 12V16L-27 22zM-21 21L-25 32H-22L-18 21zM13 18L16 29H19L16 17zM19 17L23 28H26L22 16zM-21 -2H-18V18H-21zM-23 -3H-15V0H-23zM5 -9H8V14H5z", R, width=.55)
    out += "".join(turned(rect(-.9, -17, 1.800, 34, R, .4), a, 6, -11) for a in range(0, 180, 30))
    return out + f'<circle cx="6" cy="-11" r="17" fill="none" stroke="{K}" stroke-width="5"/><circle cx="6" cy="-11" r="17" fill="none" stroke="{R}" stroke-width="3.700"/>' + circle(6, -11, 3.500, R) + f'<circle cx="6" cy="-11" r="3.500" fill="none" stroke="{K}" stroke-width=".5"/>'


def green_cane():
    """A green reed with roots and long leaves. 34 wide, 92 high."""
    out = tube([(0, 38), (-1, 10), (0, -16), (-2, -38)], [3, 2.600, 2.200, 1.200], V, .5)[0] + "".join(tube([(0, 37), (a * .5, 41), (a, e)], [2, 1.400, .6], V, .4)[0] for a, e in ((-13, 45), (-6, 48), (6, 48), (13, 44)))
    for s, y, x, up in ((1, 14, 15, 6), (-1, 6, 16, -4), (1, -4, 17, -10), (-1, -10, 14, -20), (1, -18, 15, -28), (-1, -24, 11, -34), (1, -30, 9, -42)):
        out += piece(V, [(-.5, y), (s * x * .5, up - 2), (s * x, up + 6)], [(s * x, up + 6), (s * x * .5, up + 3), (-.5, y + 5)], width=.5)
    return out + path("M-2 28H2M-2 18H1.500M-2.500 0H1M-2 -12H1.500", width=.5)


T["131639"] = lambda: arms("Q rw", S, 3, "CANIDELO - VILA DO CONDE", (red_spinning_wheel(), 50, 55, 54), (green_cane(), 17, 51, 90), (M(green_cane()), 83, 51, 90))


def wavy_bend(offset, broad, fill, amp=1.800, waves=6):
    """A stripe from the upper left to the lower right; offset moves it to the upper right."""
    pts = []
    for i in range(121):
        t = i / 120
        x, y = -10 + 120 * t, -14 + 138 * t
        w = offset + amp * math.sin(math.tau * waves * t)
        pts.append((x + w * .755, y - w * .656))
    low = [(x - broad * .755, y + broad * .656) for x, y in pts]
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts + low[::-1]) + "z", fill, width=.6)


def deep_mill_wheel():
    """A gold mill wheel seen half from the side. 40 wide, 38 high."""
    out = path("M4 -18.500H-6C-24 -18.500 -24 18.500 -6 18.500H4z", G, width=.7) + path("".join(f"M{-6 - 13.5 * math.sin(math.radians(a)):.1f} {-18.5 * math.cos(math.radians(a)):.1f}h9" for a in range(15, 180, 15)), width=.8)
    out += f'<ellipse cx="4" cy="0" rx="14.500" ry="18.500" fill="{G}" stroke="{K}" stroke-width=".8"/><ellipse cx="4" cy="0" rx="11" ry="14.500" fill="{B}" stroke="{K}" stroke-width=".7"/>'
    out += "".join(path(f"M4 0L{4 + 11 * math.cos(math.radians(a)):.1f} {14.5 * math.sin(math.radians(a)):.1f}", line=K, width=3) + path(f"M4 0L{4 + 11 * math.cos(math.radians(a)):.1f} {14.5 * math.sin(math.radians(a)):.1f}", line=G, width=1.900) for a in range(0, 360, 60))
    return out + circle(4, 0, 3.600, G) + f'<circle cx="4" cy="0" r="3.600" fill="none" stroke="{K}" stroke-width=".6"/>'


T["131640"] = lambda: arms("y", B, 3, "FORNELO - VILA DO CONDE", *(wavy_bend(o, 6, col, 1.700, 7) for o, col in ((15, S), (9, B), (3, S), (-3, B), (-9, S))), (gold_tree_with_white_leaves(), 78, 29, 48), (deep_mill_wheel(), 29, 84, 40))


def gold_arrow_down():
    """A thick gold arrow, its point down, with feathers. 16 wide, 90 high."""
    return path("M-1.800 -34H1.800V34H-1.800z", G, width=.6) + path("M0 46L-9 33L-1.800 34H1.800L9 33z", G, width=.65) + "".join(path(f"M0 {y}L{s * 7} {y - 6}V{y - 12}L0 {y - 6}z", G, width=.5) for s in (-1, 1) for y in (-22, -28, -34))


T["131641"] = lambda: arms("w", B, 3, "MALTA", (cross_of_malta(S), 50, 23, 33), (turned(gold_arrow_down(), 42), 50, 60, None, 78), (turned(gold_arrow_down(), -42), 50, 60, None, 78), folds="looped")
T["131642"] = lambda: arms("Q wb", S, 3, "RETORTA - VILA DO CONDE", wavy_bend(12, 24, B, 3, 3), (cob(V, V), 80, 28, 36), (water_wheel(R), 24, 78, 33))


def romanesque_front():
    """A white doorway of rough stones, its arch in rings, the door black. 48 wide, 44 high."""
    out = path("M-24 22V2H-21V-6H-18V-13H-13V-18H-6V-21H6V-18H13V-13H18V-6H21V2H24V22z", S, width=.7)
    out += path("M-24 12H24M-22 2H-15M22 2H15M-20 -6H-14M20 -6H14M-18 12V22M18 12V22M-20 2V12M20 2V12", width=.5) + "".join(path(f"M{-r} 22V2C{-r} {-r * 1.25:.1f} {r} {-r * 1.25:.1f} {r} 2V22", width=.6) for r in (15, 11.500, 8))
    out += path("".join(f"M{8 * math.cos(math.radians(a)):.1f} {2 - 8 * math.sin(math.radians(a)):.1f}L{15 * math.cos(math.radians(a)):.1f} {2 - 14.6 * math.sin(math.radians(a)):.1f}" for a in range(15, 180, 15)), width=.4)
    return out + path("M-5.500 22V3H5.500V22z", K, width=.5)


def white_hoe():
    """A white hoe on a gold handle; it leans to the left. Drawn upright: 20 wide, 88 high."""
    return path("M-1.600 -40H1.600V44H-1.600z", G, width=.55) + path("M-2.600 -44H2.600V-39H-2.600z", G, width=.5) + path("M-2.500 -39H2.500V-32H-2.500zM-2.500 -38L-17 -34C-20 -33 -22 -27 -22 -22L-3 -32z", S, width=.6)


T["131643"] = lambda: arms("w", V, 3, "RIO MAU - VILA DO CONDE", (romanesque_front(), 50, 28, None, 50), (turned(white_hoe(), 62), 50, 70, None, 84), (M(turned(white_hoe(), 62)), 50, 70, None, 84), tide(91, [S, B, S, B], 2.400, 3))


def raven_with_gold():
    """A black raven edged with gold on its feet, to the left. """
    return swapped(figures.raven(), S, G).replace(f'stroke="{K}"', f'stroke="{G}"')


T["131644"] = lambda: arms("y", R, 3, "TOUGUES - VILA DO CONDE", (M(raven_with_gold()), 50, 23, 38), (recoloured(thick_millstone(), "#x", K), 50, 65, 38), *pair(recoloured(tall_maize(), S, G).replace(f'"{V}"', f'"{S}"'), 18, 60, 60), tide(94, [S, B, S], 2.400, 3))


def crosier_with_cloth():
    """A gold crosier, a white cloth tied below its crook. 34 wide, 100 high."""
    out = group(crosier(G), 0, 42, 1.120)
    return out + piece(S, [(-2, -14), (-10, -10), (-15, 2)], [(-15, 2), (-9, 2), (-4, -4), (0, -8)], [(0, -8), (-2, -14)], width=.6) + piece(S, [(-1, -14), (4, -4), (4, 12), (11, 18)], [(11, 18), (17, 10)], [(17, 10), (12, 6), (8, -4), (3, -14)], [(3, -14), (-1, -14)], width=.6) + rect(-3.500, -15, 7, 5, S, .5)


T["131645"] = lambda: arms("y", P, 3, "VAIRÃO", (crosier_with_cloth(), 50, 58, 104), *pair(cob(G, S), 18, 57, 38), folds="looped")


# Vila Nova de Gaia: parishes again since 2025
def red_yarn_winder():
    """A red yarn winder: a frame that turns on a post over a round tray. 46 wide, 66 high."""
    out = path("M-2 14H2V24H-2z", R, width=.55) + path("M-11 22C-11 19 11 19 11 22V29C11 33 -11 33 -11 29z", R, width=.65) + path("M-11 22C-8 25 8 25 11 22M-11 26C-8 29 8 29 11 26", width=.5)
    out += path("M0 -31V12", line=K, width=2) + path("M0 -31V12", line=R, width=1.200)
    for p in ("M-22 -22L22 -28", "M-20 -27L22 -20", "M-22 14L23 4", "M-22 3L23 13"):
        out += path(p, line=K, width=3) + path(p, line=R, width=2)
    return out + "".join(path(f"M{x - 1} {y}H{x + 1}V{y + 38}H{x - 1}z", R, width=.5) for x, y in ((-20, -26), (20, -28), (-13, -25), (14, -23))) + circle(0, -32, 1.800, R)


def black_fort_with_red():
    """A black tower that widens to its foot, its door red. 24 wide, 22 high."""
    return path("M-10 -11H-6V-8H-3V-11H3V-8H6V-11H10V-5L12 11H-12L-10 -5z", K, S, .4) + path("M-10 -4H10", line=S, width=.6) + path("M-3 11V4C-3 -1 3 -1 3 4V11z", R, width=.4)


T["131732"] = lambda: arms("Q rw", G, 3, "CRESTUMA", (red_yarn_winder(), 50, 53, 58), (black_fort_with_red(), 18, 18, 22), (d.quina(), 83, 19, 28), bar(91, 7, B, 2.600, 3), bar(105, 7, B, 2.600, 3), folds="looped")
T["131735"] = lambda: arms("Q rw", S, 4, "LEVER", (cross_of_christ(), 50, 20, 30), *pair(bunch(P, V), 17, 22, 29), (M(big_fish(B)), 27, 65, None, 38), (big_fish(B), 73, 65, None, 38), tide(88, [B, S, B, S], 3, 2.500))


def olive_with_black():
    """A green olive tree on its roots, long thin leaves, black fruit. 38 wide, 60 high."""
    out = tube([(0, 24), (1, 10), (0, 0)], [6, 5, 5], V, .55)[0] + "".join(tube([(0, 22), (s * 6, 25), (s * 11, e)], [3, 2, .7], V, .45)[0] for s in (-1, 1) for e in (24, 29))
    leaves = fruit = ""
    for pts in ([(0, 2), (-8, -6), (-14, -20)], [(0, 2), (8, -6), (14, -20)], [(0, 0), (-2, -14), (-5, -28)], [(0, 0), (3, -14), (5, -28)], [(0, 4), (-10, 0), (-17, -6)], [(0, 4), (10, 0), (17, -6)]):
        out += tube(pts, [3, 2, .8], V, .45)[0]
        way = figures.soft(pts, 7)
        for i in range(4, len(way), 2):
            (x0, y0), (x, y) = way[i - 1], way[i]
            a = math.degrees(math.atan2(y - y0, x - x0))
            leaves += "".join(d.leaf(x, y, a + t, 7.500, 1.900, V, .4) for t in (-40, 40))
        leaves += d.leaf(*way[-1], a, 8, 2, V, .4)
        fruit += circle(way[9][0] + 1.500, way[9][1] + 2, 1.400, K)
    return out + leaves + fruit


T["131737"] = lambda: arms("g", S, 3, "OLIVAL - VILA NOVA DE GAIA", (lis(B), 50, 21, 34), *pair(olive_with_black(), 25, 54, 60), bar(90, 5, B, 2.400, 3), bar(101, 5, B, 2.400, 3))
T["131739"] = lambda: arms("b", G, 3, "PEROSINHO", path("M-4 90L8 84L14 86L22 78L30 79L38 74L62 74L70 79L78 78L86 86L92 84L104 90V126H-4z", V, width=.6), circle(50, 62, 24, G) + path("M28 72C36 90 64 90 72 72", width=.6), (blue_globe_with_gold(True), 50, 52, 60), (d.quina(), 18, 20, 24), (c.rose(R, R, R), 80, 20, 27))


def stone_askew(fill=B):
    """A millstone in blue that leans, seen half from the side. 34 wide, 34 high."""
    return turned(f'<ellipse cx="2.500" cy="1.500" rx="11" ry="18" fill="{fill}" stroke="{K}" stroke-width=".7"/><ellipse cx="-1" cy="-.5" rx="11" ry="18" fill="{fill}" stroke="{K}" stroke-width=".7"/><ellipse cx="-1" cy="-.5" rx="1.500" ry="2.500" fill="{S}" stroke="{K}" stroke-width=".5"/>', 38)


def cobs_like_a_fan():
    """Three gold cobs in green husks like a fan, a red ribbon. 58 wide, 44 high."""
    out = "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.9)">{cob(G, V)}</g>' for x, y, a in ((-15, 2, -58), (15, 2, 58), (0, -8, 0)))
    return out + path("M0 8V24", line=K, width=2.800) + path("M0 8V24", line=V, width=1.800) + path("M-16 15C-8 10 -4 15 0 13C4 15 8 10 16 15M0 13L-9 20M0 13L9 20", line=R, width=1.700)


T["131740"] = lambda: arms("g", S, 3, "SANDIM - VILA NOVA DE GAIA", (stone_askew(), 26, 26, 31), (wheel_with_teeth(R, 18), 74, 26, 31), (cobs_like_a_fan(), 50, 61, None, 58), tide(84, [B, S, B, S], 3, 2.500))


def gold_rabelo():
    """The gold boat of the Douro with one white sail, two white casks and its long oar. 74 wide, 76 high."""
    out = path("M4 34V-38", line=K, width=3) + path("M4 34V-38", line=G, width=1.900) + path("M-20 -26L30 -33", line=K, width=2.600) + path("M-20 -26L30 -33", line=G, width=1.600)
    out += path("M-30 22L-18 -25M36 26L28 -32M4 -38L-18 -27M4 -38L28 -33", line=G, width=.8)
    out += piece(S, [(-18, -25), (4, -27), (27, -31)], [(27, -31), (18, -12), (20, 12)], [(20, 12), (6, 8), (-10, 15)], [(-10, 15), (-17, -4), (-18, -25)], width=.65) + strokes([(-8, -26), (-10, -6), (-4, 11)], [(14, -29), (8, -10), (10, 9)], width=.45)
    out += f'<g transform="translate(-9 22) rotate(90) scale(.42)">{tun(K, S)}</g><g transform="translate(6 23) rotate(90) scale(.42)">{tun(K, S)}</g>'
    out += piece(G, [(-40, 14), (-26, 25), (0, 29), (24, 26), (36, 14)], [(36, 14), (30, 32), (14, 39)], [(14, 39), (-14, 39), (-32, 30), (-40, 14)], width=.7) + strokes([(-34, 22), (-10, 33), (16, 32), (33, 20)], width=.5)
    return out + path("M18 14L42 36", line=K, width=2.600) + path("M18 14L42 36", line=G, width=1.700) + path("M38 30L46 38L43 41L36 33z", G, width=.55)


T["131741"] = lambda: arms("y", B, 3, "VILA NOVA DE GAIA - SANTA MARINHA", tide(93, [S, B, S, B], 2.400, 3), (gold_rabelo(), 50, 67, 74), (c.horn(G, K), 22, 18, None, 30), (c.crescent(G, 0), 80, 19, 24))


def cherries():
    """A green twig: two leaves above, four red cherries on stalks. 44 wide, 40 high."""
    out = path("M-4 -6L-18 6M-3 -5L-6 10M-2 -5L6 9M0 -5L17 5M-14 -18C-10 -10 -6 -7 -2 -6", line=V, width=1.400)
    out += d.leaf(-3, -6, -115, 15, 6, V, .55) + d.leaf(-1, -6, -20, 20, 6, V, .55) + path("M-3 -6L-9 -17M-1 -6L16 -12", width=.45)
    return out + "".join(circle(x, y, 5, R) + f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{K}" stroke-width=".6"/>' + path(f"M{x - 2.500} {y - 1.500}q.5 -1.500 2 -1.700", line=S, width=.7) for x, y in ((-18, 9), (-6, 14), (6, 13), (18, 9)))


def cob_with_long_leaves():
    """A gold cob upright between long green leaves that bend out. 46 wide, 40 high."""
    out = "".join(piece(V, [(0, 12), (s * x * .5, y - 8), (s * x, y)], [(s * x, y), (s * x * .5, y - 2), (0, 18)], width=.55) for s in (-1, 1) for x, y in ((23, 13), (20, -2), (12, -12)))
    return out + f'<g transform="translate(0 -3) scale(.95)">{cob(G, V)}</g>'


T["131743"] = lambda: arms("r", S, 3, "SEIXEZELO", wavy_bend(8, 24, B, 3, 3), (cherries(), 76, 23, None, 40), (cob_with_long_leaves(), 27, 79, None, 46))


def gold_harp():
    """A gold harp. 20 wide, 32 high."""
    out = path("".join(f"M{x} {-10 + i}V{10 - i * 3}" for i, x in enumerate((-4, -1, 2, 5))), line=G, width=.7)
    return out + piece(G, [(-9, -14), (-2, -9), (5, -14), (10, -11)], [(10, -11), (8, -8), (2, -7), (-7, -10)], [(-7, -10), (-9, -14)], width=.55) + path("M-9 -14H-6V14H-9z", G, width=.55) + piece(G, [(9, -11), (6, 2), (-3, 14)], [(-3, 14), (-7, 14)], [(-7, 14), (3, 1), (6, -9)], [(6, -9), (9, -11)], width=.55) + path("M-10 13H-3V16H-10z", G, width=.5)


T["131744"] = lambda: arms("w", P, 3, "SERMONDE", (turned(slim_key(G), -38) + M(turned(slim_key(G), -38)), 50, 18, 26), (fountain_with_basins(), 50, 53, 42), *pair(cob(G, G), 17, 53, 27), (gold_harp(), 50, 92, 28))
T["131745"] = lambda: arms("w", R, 3, "SERZEDO - VILA NOVA DE GAIA", (open_royal_crown(G), 50, 18, None, 50), *((cob(G, G), x, 54, 30) for x in (19, 50, 81)), (wheel_with_teeth(S, 20), 50, 91, 36))


def broad_key(fill):
    """A strong key, its bit above to the left, its bow a ring with pearls. 20 wide, 84 high."""
    out = path("M-2.200 -40H2.200V22H-2.200z", fill, width=.6) + path("M-2.200 -40H-13V-35H-8V-32H-13V-28H-8V-25H-13V-21H-2.200z", fill, width=.6)
    return out + f'<circle cy="31" r="8.500" fill="none" stroke="{K}" stroke-width="4.600"/><circle cy="31" r="8.500" fill="none" stroke="{fill}" stroke-width="3.300"/>' + "".join(circle(9 * math.cos(math.radians(a)), 31 + 9 * math.sin(math.radians(a)), 1.500, fill) for a in range(0, 360, 60))


T["131742"] = lambda: arms("w", B, 3, "S. PEDRO DA AFURADA", (turned(M(broad_key(G)), 44), 50, 35, None, 62), (turned(broad_key(S), -44), 50, 35, None, 62), path("M44 31L56 39M56 31L44 39M45 32C36 26 34 40 45 38M55 32C64 26 66 40 55 38M47 38L42 46M53 38L58 46", line=R, width=1.900), bar(75, 7, S, 2.600, 2.500), bar(84, 11, B, 2.600, 2.500), bar(94, 7, S, 2.600, 2.500), bar(102, 11, V, 2.600, 2.500), bar(113, 9, S, 2.600, 2.500), (big_fish(S), 36, 86, None, 16), (big_fish(S), 66, 86, None, 16), (big_fish(S), 50, 103.500, None, 18))


def lamb_on_open_book():
    """A white lamb on an open white book, a gold crook in its paw. 60 wide, 62 high."""
    book = path("M-30 28L-22 14H22L30 28C16 25 6 26 2 30H-2C-6 26 -16 25 -30 28z", S, width=.65) + path("M0 15V29M-24 17C-14 15 -6 17 0 21C6 17 14 15 24 17M-26 21C-14 18 -6 21 0 25C6 21 14 18 26 21", width=.45)
    way = "M-12 20L4 -24C8 -33 -4 -34 -4 -27"
    crook = path(way, line=K, width=2.800) + path(way, line=G, width=1.800)
    lamb = path("M-10 4L-14 12L-10 18M-5 6V20M9 6V20M14 4L15 19", line=K, width=3.600) + path("M-10 4L-14 12L-10 18M-5 6V20M9 6V20M14 4L15 19", line=S, width=2.500)
    lamb += piece(S, [(-9, -7), (2, -8), (12, -8), (17, -3)], [(17, -3), (18, 4), (12, 9)], [(12, 9), (0, 8), (-9, 8)], [(-9, 8), (-13, 1), (-9, -7)], width=.65) + piece(S, [(17, -4), (21, 0), (19, 6)], [(19, 6), (16, 2), (17, -4)], width=.5)
    lamb += piece(S, [(-8, 2), (-13, -6), (-13, -13)], [(-13, -13), (-18, -10), (-21, -12)], [(-21, -12), (-18, -18), (-11, -20), (-5, -12), (-3, -2)], [(-3, -2), (-8, 2)], width=.65) + piece(S, [(-10, -17), (-5, -17), (-3, -12)], [(-3, -12), (-7, -13), (-10, -17)], width=.45) + circle(-15.500, -14.500, .8, K)
    return book + lamb + crook + strokes(*([(x, y), (x + 1.500, y + 1.500), (x + 3, y)] for x, y in ((-7, -4), (-2, -5), (4, -5), (9, -5), (-5, 0), (1, 0), (7, 0), (12, 0), (-3, 4), (4, 4), (10, 4), (-9, -10))), width=.45)


T["131747"] = lambda: arms("w", B, 3, "VILAR DO PARAÍSO", (lamb_on_open_book(), 50, 50, 62), *pair(shell(G), 17, 19, 27), (shell(G), 50, 97, 27))
