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
