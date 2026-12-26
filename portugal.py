"""The municipalities of Portugal: for each the flag, the field, the towers of its crown, the scroll, and what is on the shield.

Places are in hundredths of the width of the shield. A charge is (picture, x, y, height), or (picture, x, y, height, width)
for a box it has to fit; text without a place covers the whole shield.
"""
import math
import random
import re

import draw_towns as d
import figures as fig
from charges import *
from horses import bull, rider
from draw_flags import circle, f, group, path, rect
from draw_towns import Arms, gyronny, quarterly, quina, quinas, santiago
from metals import GOLD, SILVER

T = {}
SHADES = {"y": GOLD, "w": "#fff", "r": RED, "b": BLUE, "g": GREEN, "p": PURPLE, "k": BLACK, "o": "#f07a14"}
S, G, R, B, V, P, K = SILVER, GOLD, RED, BLUE, GREEN, PURPLE, BLACK
M = flipped


def cloth(text):
    """G yg: eight wedges, yellow and green. g: in the older wording. Q: quarters. X: yellow at the sides. 4 abcd: four quarters. y: one colour."""
    kind, _, two = text.partition(" ")
    if kind == "4":
        return "".join(rect(375 * (i % 2), 250 * (i // 2), 375, 250, SHADES[c]) for i, c in enumerate(two))
    if not two:
        return rect(0, 0, 750, 500, SHADES[kind])
    a, b = (SHADES[c] for c in two)
    if kind == "X":
        return rect(0, 0, 750, 500, a) + path("M0 0H750L0 500H750z", b, width=0)
    return quarterly(a, b) if kind == "Q" else gyronny(a, b, kind == "g")


def lay(a, items):
    for item in items:
        if isinstance(item, str):
            a.add(item, span=(0, 100))
        else:
            a.put(*item)
    return a


def arms(flag, field, towers, motto, *items, border=None, **more):
    """border: (its colour, its charges); then the items are on the smaller shield inside it."""
    a = Arms(field, towers, motto, **more)
    if border:
        fill, charges, *box = border
        lay(a.border(fill, charges, field, *box), items)
    else:
        lay(a, items)
    return cloth(flag) + a.draw()


def around(charge, high, places=AROUND):
    return [(charge, x, y, high) for x, y in places]


def alternate(one, two, high, high2=None, places=(0, 2, 5, 6)):
    """In a border: one in the corners, the other between them."""
    return [(one, *AROUND[i], high) if i in places else (two, *AROUND[i], high2 or high) for i in range(8)]


def pair(charge, x, y, high, mirror=True):
    return (charge, x, y, high), (M(charge) if mirror else charge, 100 - x, y, high)


def band(*colours, wide=26):
    """A wavy bend from the top left corner."""
    out, step = "", wide / len(colours)
    for i, colour in enumerate(colours):
        y = -wide / 2 + i * step
        out += path(ripple(y, 2.600, 3, -20, 160) + ripple(y + step, 2.600, 3, -20, 160, False, True) + "z", colour, width=.4)
    return out


# ---------------------------------------------------------------- Aveiro

T["0101"] = lambda: arms("G yg", S, 5, "ÁGUEDA", *pair(bunch(G, V), 23, 16, 28), (wheel(R), 50, 15, 27), *pair(fir(V, BLACK, V), 26, 58, 54), bar(93, 5.500, B), bar(103, 5.500, B), folds="looped")
T["0102"] = lambda: arms("G yp", G, 5, "MUNICÍPIO DE ALBERGARIA-A-VELHA", plain_cross(B, broad=25, y=44), border=(K, around(rose(G, R), 20)))


def vine_of_anadia():
    out = tube([(0, 60), (.5, 45), (0, 30), (-1, 18)], [6, 5, 4.500, 4], S, .5)[0]
    for s in (-1, 1):
        out += tube([(s * -1, 20), (s * 6, 10), (s * 16, -3), (s * 5, -13), (s * -6, -22)], [4, 3.400, 2.800, 2.200, 1.400], S, .45)[0] + tube([(s * 15, -3), (s * 25, 0), (s * 28, 8), (s * 28, 17)], [2.400, 2, 1.600, 1.300], S, .4)[0]
        out += tube([(s * 1, 57), (s * 8, 62), (s * 20, 66)], [4, 2.200, .5], S, .4)[0] + tube([(s * .5, 58), (s * 4, 65), (s * 8, 72)], [3, 1.800, .5], S, .4)[0]
        out += path(f"M{s * 28} 8C{s * 36} 0 {s * 42} 5 {s * 38} 10C{s * 35} 13 {s * 33} 9 {s * 36} 8M{s * 12} 5C{s * 3} 2 {s * 1} 8 {s * 5} 10C{s * 8} 11 {s * 8} 7 {s * 6} 7", line=S, width=1.200)
        out += turned(group(vine_leaf(V), 0, 0, 1.900), s * 25, s * 27, -4) + turned(group(vine_leaf(V), 0, 0, 1.300), s * -20, s * 5, -15) + group(bunch(P, V, 0, S, False), s * 28, 28, .92)
    return out


T["0103"] = lambda: arms("G wp", K, 5, "ANADIA", (vine_of_anadia(), 50, 58, 104))


def mafalda():
    return robed(S, S, S, crown=G, nimbus=G, bust=True, trim=None)


T["0104"] = lambda: arms("y", B, 4, "AROUCA", bars(86, 121, [S, B, S, B, S]), (garland(fill=G, fruit=G, tie=G, spread=44, high=34), 50, 63, 52, 94), (mafalda(), 50, 58, 42),
                         rect(0, 0, 100, 34, S) + rect(0, 11, 100, 11.500, R) + "".join(rect(x - 7, 0, 14, 34, R) for x in (22, 50, 78)) + path("M0 34H100", width=1), *[(lis(), x, 17, 24) for x in (22, 50, 78)])
T["0105"] = lambda: arms("G wr", V, 5, "AVEIRO", (eagle(S, R, R, breast=group(quinas(.78), 0, 0)), 50, 51, 98, 96), (sun(), 14, 60, 23), (moon(), 85, 60, 20), collar=True, folds="low", ink=R)
T["0106"] = lambda: arms("b", S, 4, "CONCELHO DE CASTELO DE PAIVA", *[bar(y, 6.500, B) for y in (9, 25, 82, 98)], rect(0, 35, 100, 38, K, .6), (tower(G, R), 50, 54, 32), *[(group(turned(pomegranate(G, R, down=True), t), x + s * 12, 63, .5) + group(bunch(G, G), x, 54, .8), x, 54, 30) for x, s, t in ((21, -1, 30), (79, 1, -30))])


def espinho():
    """Two dolphins with their heads down, whose bodies cross twice; the tails rise to the corners."""
    line = [(-15, 30), (-3, 35), (9, 30), (16.500, 15), (13.500, -3), (2, -15), (-13, -22), (-26, -28), (-31, -37), (-27, -44)]
    body, (a, b) = tube(line, [25, 24, 22, 18.500, 14.500, 10, 7, 5.200, 4, 3.200], G, .6)
    # the tail: three leaves that curl
    tail = piece(G, [(-28.500, -42), (-36, -43), (-42, -49), (-46, -50)], [(-46, -50), (-39, -54), (-31, -51), (-26, -44)], [(-26, -44), (-28.500, -42)], width=.5)
    tail += piece(G, [(-28, -44), (-31, -50), (-29, -56), (-31, -61)], [(-31, -61), (-22, -57), (-20, -50), (-25, -43)], [(-25, -43), (-28, -44)], width=.5)
    tail += piece(G, [(-28, -44), (-24, -46), (-19, -44), (-15, -46)], [(-15, -46), (-16, -39), (-21, -36), (-27, -40)], [(-27, -40), (-28, -44)], width=.5)
    tail += strokes([(-28, -44), (-35, -48), (-41, -50.500)], [(-27, -45), (-25, -51), (-27, -57)], [(-26, -43), (-21, -41), (-17, -43)], line="#3d3000", width=.4)
    back_ = strokes([(b[i][0] * .72 + a[i][0] * .28, b[i][1] * .72 + a[i][1] * .28) for i in range(6, 50, 4)], line="#3d3000", width=.5)
    scale = "".join(path("".join(f"M{f(a[i][0] * t + b[i][0] * (1 - t) - 1.500)} {f(a[i][1] * t + b[i][1] * (1 - t))}q1.500 1.900 3 0" for t in ((.9, .68, .46) if i % 4 else (.8, .57))), line="#3d3000", width=.4) for i in range(6, 24, 2))
    # the head: a high brow, thick lips wide open, and fins like leaves below
    fins = piece(G, [(-22, 45), (-29, 48), (-33, 54), (-39, 55)], [(-39, 55), (-34, 59), (-27, 57), (-22, 53)], [(-22, 53), (-17, 46), (-22, 45)], width=.5)
    fins += piece(G, [(-17, 45), (-19, 53), (-15, 58), (-17, 64)], [(-17, 64), (-9, 60), (-7, 52), (-9, 45)], [(-9, 45), (-17, 45)], width=.5) + strokes([(-20, 48), (-27, 53), (-34, 56)], [(-13, 47), (-13, 54), (-14, 60)], line="#3d3000", width=.4)
    mouth = path("M-22 38C-28 33 -36 31 -43 33L-42 43C-34 45 -28 43 -22 40z", K, width=.4)
    jaw = piece(G, [(-20, 38), (-27, 41), (-34, 41), (-39, 38.500), (-43, 40)], [(-43, 40), (-45, 43.500), (-42, 46.500), (-37, 46)], [(-37, 46), (-35, 49.500), (-28, 49.500), (-24, 47)], [(-24, 47), (-13, 49), (-6, 44)], [(-6, 44), (-10, 36), (-20, 38)], width=.6)
    brow = piece(G, [(-4, 25), (-9, 17), (-18, 13), (-28, 13.500), (-34, 19), (-37, 23), (-43, 22), (-48, 25)], [(-48, 25), (-50, 30), (-47, 34.500), (-42, 34)], [(-42, 34), (-39, 31), (-32, 31), (-26, 34), (-20, 40)], [(-20, 40), (-9, 44)], [(-9, 44), (0, 42), (-4, 25)], width=0)
    brow += strokes([(-9, 17), (-18, 13), (-28, 13.500), (-34, 19), (-37, 23), (-43, 22), (-48, 25), (-50, 30), (-47, 34.500), (-42, 34)], [(-42, 34), (-39, 31), (-32, 31), (-26, 34), (-20, 40)], width=.7)
    head = fins + mouth + jaw + brow + strokes([(-46, 28), (-41, 27), (-34, 27), (-27, 29.500), (-22, 34)], [(-19, 40.500), (-15.500, 38), (-15, 34)], [(-41, 43), (-35, 44), (-28, 44.500)], [(-30, 17), (-26, 16), (-22, 17)], line="#3d3000", width=.5)
    head += path("M-27 21.500Q-23.500 18.500 -20 21.500Q-23.500 24 -27 21.500z", K, width=.3) + strokes([(-28.500, 20), (-24, 17.500), (-18.500, 20)], width=.6)
    # the gill, and a few scales where the head becomes the body
    head += strokes([(-11, 20), (-8, 26), (-9, 33), (-13, 39)], [(-8.500, 21), (-5.500, 27), (-6.500, 34)], line="#3d3000", width=.5)
    one = tail + body + scale + back_ + head
    return arms("G yg", S, 5, "CIDADE DE ESPINHO", bars(-9, 118, [V, S] * 6 + [V]), (M(one) + one, 50, 56, 102))


T["0107"] = espinho


def estarreja():
    river = "M-6 0C14 0 20 26 42 40C64 52 74 78 92 96L88 122L76 122C74 92 56 78 38 62C22 48 16 28 -6 14z"
    out = path("M-8 -14C10 -6 8 -10 20 -8C40 8 34 22 52 34C76 50 80 64 104 78V122H78C74 96 62 84 42 70C18 54 26 38 -8 18z", S, width=.5) + path("M-8 -10C20 -4 24 6 32 20C42 40 76 46 104 90V122H88C78 96 66 80 46 64C24 48 22 24 -8 10z", B, width=.5)
    herring = [(M(turned(trout(), -36)), x, y, 27) for x, y in ((20, 17), (47, 45), (74, 77))]
    herring = [(turned(trout(), 48), x, y, 27) for x, y in ((21, 17), (48, 45), (75, 76))]
    spike = ear(G, 6, 5, None, 6) + "".join(path(f"M0 -2C{s * 3} -8 {s * 7} -8 {s * 10} -3C{s * 6} -4.500 {s * 3} -3 0 0z", V, width=.4) for s in (-1, 1))
    return arms("G yb", K, 5, "ESTARREJA", out, *herring, *[(spike, x, y, 21) for x, y in ((65, 16), (87, 16), (87, 48), (14, 62), (26, 90), (50, 101))])


T["0108"] = estarreja


def castle_of_feira():
    """A square keep with cones on its corners and the highest in the middle; in front a lower wall with the gate."""
    cone_ = lambda x, y, w, h: path(f"M{x - w} {y}L{x} {y - h}L{x + w} {y}z", S, width=.6) + path(f"M{x} {y - h}V{y - h - 3}", width=.6)
    out = turret(0, -30, -60, 11, S, R, 4, windows=((.55, 2, 5),)) + cone_(0, -59, 6.500, 17)
    for x in (-17, 13):
        out += turret(x, -20, -52, 9, S, R, 4) + cone_(x, -51, 5.500, 15)
    out += path("M-24 0V-46" + teeth(-24, 20, -46, 9, 2.600) + "V0z", S, width=.7) + courses(-24, 20, -46, 0, S, avoid=((-14, -36, 12, -26),)) + "".join(slot(x, -31, 2.800, 6, R, True) for x in (-12, -8, 6, 10))
    for x in (-26, 22):
        out += turret(x, 0, -50, 10, S, R, 4, windows=((.7, 1.800, 5),)) + cone_(x, -49, 6, 17)
    out += path("M-6 0V-19" + teeth(-6, 40, -19, 9, 2.400) + "V0z", S, width=.7) + courses(-6, 40, -19, 0, S, avoid=((4, -15, 16, 1),)) + gate(10, 0, 8, 13, R, True, S)
    return out + turret(38, 0, -27, 8, S, R, 3, windows=((.55, 1.600, 4),)) + turret(-6, 0, -25, 7, S, R, 3)


CLOUD = "M-16 6C-21 6 -21 0 -16.500 0C-17 -5 -10 -6 -8.500 -2.500C-6 -6 1 -6 2.500 -2.500C5 -6 12 -5 11.500 -.5C17 -2 18.500 6 13 6z"
T["0109"] = lambda: arms("G rw", B, 5, "SANTA MARIA DA FEIRA", (castle_of_feira(), 50, 72, 78, 82), (halo(15, G, 20), 50, 17, 36, 30), (robed(R, B, child=True, crown=G), 50, 19, 34), (path(CLOUD, S, width=.6), 50, 36, 8))


def galley():
    out = path("M-4 -10V-50", line=BLACK, width=2.200) + path("M-20 -40L16 -48M-4 -50L-20 -40M-4 -50L16 -48M-4 -50L18 -14M-4 -50L-26 -12", line=BLACK, width=.9)
    out += piece(P, [(-20, -40), (-26, -30), (-24, -18), (-12, -10)], [(-12, -10), (-10, -20), (-2, -26), (12, -28), (18, -26)], [(18, -26), (14, -38), (16, -48)], [(16, -48), (-20, -40)], width=.6) + strokes([(-10, -42), (-14, -30), (-14, -16)], [(2, -45), (0, -34), (4, -28)], line="#c79fd6", width=.5)
    out += piece(K, [(-40, -14), (-30, -7), (-10, -5), (18, -6), (32, -14), (36, -22)], [(36, -22), (33, -6), (26, 2), (6, 5), (-18, 5), (-32, 0), (-40, -14)], width=.6)
    out += path("M-42 -18L-37 -15L-38 -11L-43 -16zM-36 -12C-24 -5 0 -4 18 -6L19 -3C0 -1 -24 -2 -34 -8zM16 -6V-14C18 -19 30 -19 31 -12L30 -8zM35 -21C34 -28 40 -28 38 -33C42 -30 41 -25 38 -20z", G, width=.45)
    return out + path("".join(f"M{x} -1L{x + 7} 9" for x in range(-22, 20, 6)), line=BLACK, width=1.900) + path("".join(f"M{x} -1L{x + 7} 9" for x in range(-22, 20, 6)), line=G, width=1.100)


T["0110"] = lambda: arms("G wp", S, 5, "MUNICÍPIO DE ÍLHAVO", *[(tint(shell(P)), x, 12, 17) for x in (20, 50, 80)], bars(80, 118, [V, S, V, S, V, S]), (galley(), 50, 53, 62))
T["0111"] = lambda: arms("g", S, 5, "MEALHADA", (tree(roots=False, w=66, h=28, high=36, thick=5, shape="flat"), 50, 48, 90), *pair(bunch(), 26, 65, 31), ground(88, EARTH))


def murtosa():
    a = Arms(G, 4, "MUNICÍPIO DA MURTOSA").add(rect(0, 0, 100, 122, G), span=(0, 100)).add(netting(R, 15, .9), span=(0, 100))
    small = a.border("none", [], S, 18, 19, 64)
    lay(small, [(gull(), 24, 20, 23), (gull(), 73, 20, 23), (gull(), 50, 47, 23), bar(74, 15, V, 4, 2), bar(98, 15, B, 4, 2), *[(trout(), x, y, 9) for x, y in ((28, 73), (76, 74), (28, 98), (72, 98))]])
    return cloth("r") + a.draw()


T["0112"] = murtosa


def azemeis():
    wall = path("M30 122V72" + teeth(30, 74, 72, 7, 3) + "V122z", S, width=.7) + courses(30, 74, 72, 122, S, 4.200, 8, avoid=((39, 82, 65, 122),))
    out = wall + "".join(path(f"M{a} 122V44" + teeth(a, b, 44, 5, 3) + "V122z", S, width=.7) + courses(a, b, 44, 122, S, 4.200, 8, avoid=((m - 7, 53, m + 7, 69),)) + "".join(gate(x, 67, 5, 11, R, True) for x in (m - 3, m + 3)) for a, b, m in ((0, 31, 16), (74, 100, 88)))
    return gate(52, 109, 22, 28, R, True, S) + "", out


def oliveira_de_azemeis():
    door_, wall = azemeis()
    return arms("G wr", B, 5, "OLIVEIRA DE AZEMÉIS", (tree(fruit=G, stem=V, roots=False, w=44, h=36, high=24, n=16, size=1.300), 50, 39, 70), wall + door_, *[(cross_of_christ(), x, 18, 27) for x in (15, 85)], folds="looped")


T["0113"] = oliveira_de_azemeis
T["0114"] = lambda: arms("G pw", P, 5, "OLIVEIRA DO BAIRRO", (tree(V, G, V, w=58, h=34, high=30, thick=8, n=22, size=1.100), 50, 52, 82), (crescent(S, 90), 20, 64, 25), (star(5), 79, 64, 27))
T["0115"] = lambda: arms("G yb", B, 5, "|OVAR|", (tower(G, B, levels=1, w=34, tall=56), 50, 72, 64), (halo(15, G, 18), 50, 18, 34), (robed(S, B, B, child=True, nimbus=G, bust=False), 50, 18, 31), collar=True)


def factory():
    smoke = lambda x, y: path(f"M{x} {y}C{x + 2} {y - 6} {x + 9} {y - 3} {x + 12} {y - 7}C{x + 16} {y - 10} {x + 20} {y - 5} {x + 25} {y - 8}M{x + 1} {y - 1}C{x + 5} {y - 3} {x + 10} {y} {x + 14} {y - 4}C{x + 18} {y - 6} {x + 20} {y - 2} {x + 24} {y - 4}", line="#8a9099", width=.9)
    out = path("M-17 -30L-16 -68H-11L-10 -30zM-4 -38L-3 -76H2L3 -38z", R, width=.7) + path("M-16.600 -64H-10.400M-3.700 -72H2.700", width=.6) + smoke(-14, -69) + smoke(-1, -77)
    out += path("M-14 0V-24L4 -44L22 -28V0z", R, width=.8) + path("M4 -44L12 -20V0M12 -20L22 -28M-14 -24L4 -4V0", width=.6)
    return out + path("M-9 -14h5v7h-5zM-1 -16l5 4v7l-5 -4zM14 -18l5 -3v7l-5 3zM14 -8l5 -2v7h-5zM3 -30l4 6h-6l-3 -4z", S, width=.45)


def sao_joao():
    # Its text speaks of a black bar; the arms in use have it at the top
    word, x = "", 0
    for shape, w in d.outlines("LABOR", 26):
        word += group(path(shape, G, G, 1), x + w / 2, 0)
        x += w + 2.500
    corn = "".join(turned(ear(G, 44, 6, None, 7), a, a * .38, -3 + abs(a) * .1) for a in (-24, 24, -18, 18, -12, 12, -6, 6, 0)) + path("M-6 -20C-2 -18.500 2 -18.500 6 -20V-15C2 -13.500 -2 -13.500 -6 -15z", G, width=.5)
    corn = path("M-7 0L-5 -18L-12 -44H12L5 -18L7 0z", G, width=.6) + corn
    return arms("G wk", S, 5, "CIDADE DE S. JOÃO DA MADEIRA", rect(50, 0, 50, 122, V, .7), (factory(), 26, 76, 86, 48), (corn, 76, 64, 66, 42), rect(0, 0, 100, 23, K, .6), (word, 50, 12, 15))


T["0116"] = sao_joao


def sever():
    river = f'<g transform="rotate(47)">{path(ripple(-11, 3, 3, -20, 170) + ripple(11, 3, 3, -20, 170, False, True) + "z", B, width=.5)}</g>'
    return arms("b", S, 4, "SEVER DO VOUGA", river, *[(M(turned(trout(), -47)), x, y, 28) for x, y in ((20, 22), (47, 52), (75, 81))], (fir(V, G, w=34, tall=44), 79, 25, 44), (tree(fruit=G, w=40, h=24, high=16, thick=3.500, n=9), 20, 76, 42, 36))


T["0117"] = sever


def moliceiro(fill=K, sail=R):
    out = path("M-4 -8V-66", line=BLACK, width=2) + piece(sail, [(-6, -62), (6, -57), (17, -66)], [(17, -66), (15, -46), (20, -28), (24, -14)], [(24, -14), (4, -10), (-20, -8)], [(-20, -8), (-10, -30), (-6, -62)], width=.6) + strokes([(-2, -52), (5, -50), (15, -56)], [(-6, -36), (6, -34), (16, -38)], [(-12, -22), (4, -20), (20, -24)], line="#5a0508", width=.45)
    hull_ = piece(fill, [(-31, -31), (-40, -28), (-45, -19), (-43, -8), (-34, 0), (-16, 5), (10, 5), (30, 1), (42, -8), (45, -20)], [(45, -20), (39, -14), (28, -9), (8, -5), (-14, -5), (-28, -9), (-36, -16), (-37, -24), (-31, -31)], width=.6)
    return out + hull_ + strokes([(-38, -26), (-40, -17), (-34, -7), (-18, -1), (8, -1), (28, -4), (40, -12)], line="#c3c8d0", width=.6) + path("M34 -12L47 3L43 6z", K, width=.6)


def reeds():
    return "".join(turned(ear(V, 22, 8, None, 6), a, a * .3) for a in (-27, 27, -18, 18, -9, 9, 0)) + path("M-4 -12.500H4V-9.500H-4z", V, width=.5)


T["0118"] = lambda: arms("Q yk", G, 4, "VAGOS", *[(reeds(), x, 26, 34) for x in (19, 81)], bars(90, 118, [B, S, B, S]), (moliceiro(), 50, 56, 82, 88))
T["0119"] = lambda: arms("G yk", V, 5, "VALE DE CAMBRA", (beast(G, "cow", G), 50, 50, 70, 92), border=(K, alternate(bunch(P, G), bee(G), 21, 16, places=(0, 2, 5, 6)), 20, 23, 60))

# ---------------------------------------------------------------- Beja

T["0201"] = lambda: arms("Q pw", K, 4, "VILA DE ALJUSTREL", *[(santiago(P, G, blade=46), x, 31, 51) for x in (16, 84)], (crescent(G), 50, 18, 25), (fountain(G), 50, 68, 65))
T["0202"] = lambda: arms("Q yr", K, 4, "VILA DE ALMODÔVAR", (castle(G, R, False, windows=2), 50, 51, 74), border=(S, [(bee(G), 12, 14, 20), (bee(G), 88, 14, 20), (turned(bee(G), 20), 17, 84, 23), (turned(bee(G), -20), 83, 84, 23)] + [(big_acorn(), x, y, 21) for x, y in ((50, 14), (12, 49), (88, 49), (50, 102))]))


def alvito():
    arch = "M27 118A23 21 0 0 1 77 118"
    out = path("M0 122V75" + teeth(0, 100, 75, 16, 3.500) + "V122z", K, width=.6) + path("".join(f"M0 {y}H100" for y in (75.500, 84, 93, 102, 111)) + "".join(f"M{x} {y}v9" for y, off in ((75, 0), (84, 7), (93, 0), (102, 7), (111, 0)) for x in range(4 + off, 100, 14)), line=S, width=1.100)
    out += path("M20 122V112A30 27 0 0 1 80 112V122z", K, width=0) + path("".join(f"M{f(50 + 30 * math.cos(a))} {f(112 - 27 * math.sin(a))}L{f(50 + 25 * math.cos(a))} {f(112 - 22 * math.sin(a))}" for a in (math.pi * i / 9 for i in range(10))) + "M20 112A30 27 0 0 1 80 112", line=S, width=1.100)
    water = path("M25 122V112A25 22 0 0 1 75 112V122z", S, width=.6) + f'<clipPath id="arch"><path d="M25 122V112A25 22 0 0 1 75 112V122z"/></clipPath><g clip-path="url(#arch)">{bar(97, 5, B, 2, 4)}{bar(107, 5, B, 2, 4)}{bar(117, 5, B, 2, 4)}</g>'
    wall = path("M22 66V45" + teeth(22, 78, 45, 11, 3) + "V66z", B, width=.6) + courses(22, 78, 45, 66, B) + "".join(slot(x, 51, 2.500, 4, S) for x in (29, 40, 60, 71)) + gate(50, 66, 6, 12, S)
    wall += "".join(path(f"M{x - 9} 66V37" + teeth(x - 9, x + 9, 37, 5, 3) + "V66z", B, width=.6) + courses(x - 9, x + 9, 37, 66, B) + "".join(slot(x, y, 2.800, 4.500, S) for y in (43, 51, 59)) for x in (14, 86))
    return arms("b", S, 4, "VILA DE ALVITO", wall, out + water, (garland(kind="olive", other=("oak", K), spread=44, high=26), 50, 21, 36, 88))


T["0203"] = alvito
T["0204"] = lambda: arms("Q yb", S, 4, "VILA DE BARRANCOS", (tree(fruit=G, roots=False, w=58, h=28, high=22, thick=9, n=12, size=1.800), 50, 30, 50), rect(0, 54, 100, 68, EARTH, .7), path("".join(f"M{(i * 37) % 96 + 2} {58 + (i * 23) % 26}h2.500" for i in range(26)), width=.5), (beast(G, "boar"), 50, 70, 25), bars(84, 104, [S, B, S], close=False))
T["0205"] = lambda: arms("g rk", G, 5, "CIDADE DE BEJA", *pair(eagle(K), 17, 26, 46), (quinas_of_old(), 50, 16, 27), (ox_head(K), 50, 46, 31), (castle(R, S, False, 3), 50, 82, 39))


def pick_and_wheat():
    return "".join(turned(ear(G, 13, 5, None, 7), s * 62, -s * 9, 6) for s in (-1, 1)) + pickaxe(K)


T["0206"] = lambda: arms("Q wr", S, 4, "MUNICÍPIO DE CASTRO VERDE", (castle(V, R, foot=False, tall=38), 50, 47, 54, 90), (quinas_of_old(), 18, 18, 32), (santiago(R, blade=40), 82, 19, 34), (pick_and_wheat(), 50, 92, 36, 88))
T["0207"] = lambda: arms("Q yp", V, 4, "VILA DE CUBA", (sheaf([ear(G, 46, 16, n=9), ear(G, 40, 14, n=9), branch([(0, 0), (0, -30), (0, -66)], V, S, kind="laurel", first=.55), ear(G, 40, 14, n=9), ear(G, 46, 16, n=9)], R, 15, 26), 50, 53, 104, 86), *pair(bunch(P, G), 17, 72, 40))


def smith():
    """He stands with his hammer up and his tongs in the other hand. 58 high."""
    out = path("M-6 0L-5 -8H-1L-1 0zM1 0L1 -8H5L6 0z", K, width=.3)
    out += tube([(-6, -39), (-11, -33), (-12, -41)], [4.400, 4, 3.200], S, .45)[0] + tube([(6, -39), (11, -34), (14, -42)], [4.400, 4, 3.200], S, .45)[0]
    out += piece(S, [(-7, -41), (-2, -43), (2, -43), (7, -41)], [(7, -41), (6, -24)], [(6, -24), (-6, -24)], [(-6, -24), (-7, -41)], width=.45)
    out += piece(K, [(-4, -40), (4, -40), (5, -30), (7, -5)], [(7, -5), (0, -4), (-7, -5)], [(-7, -5), (-5, -30), (-4, -40)], width=.3) + strokes([(-2, -28), (-3, -8)], [(2, -28), (3, -8)], line="#50535b")
    out += path("M-12 -39L-14 -50M-18 -48.500L-10.500 -51.500", line=K, width=1.500) + path("M-18.500 -46.500l-1.500 -4l4 -1.600l1.500 4z", K, width=.3)
    out += path("M14 -20V-49M14 -49C11 -50 11.500 -54 13 -56M14 -49C17 -50 16.500 -54 15 -56", line=K, width=1.100) + circle(-12.300, -41.500, 1.700, SKIN, .4) + circle(14, -42.500, 1.700, SKIN, .4)
    return out + fig.face(0, -48, .95, hair=K)


T["0208"] = lambda: arms("g", S, 4, "VILA DE FERREIRA DO ALENTEJO", *[(ear(G, 3, 6, None, 6) + turned(blade(9, 2.600, V), -155) + turned(blade(9, 2.600, V), -25), x, 15, 28) for x in (13, 38, 62, 87)], (tower(K, S, False, windows=1, w=28, tall=48), 50, 69, 72), (santiago(R, blade=46), 18, 66, 55), (shell(G), 18, 52, 9), (smith(), 85, 64, 57))
T["0209"] = lambda: arms("Q wr", K, 4, "VILA DE MÉRTOLA", (rider(S, K, True, badge=group(santiago(R, blade=34), 0, -4, .46), mantle=S, edge=G, wild=True, kite=True), 51, 59, 112, 97), *[(hammer(S), x, 9, 13) for x in (12, 23)])


def dead_woman():
    out = piece(S, [(-22, 2), (-10, -5), (4, -6), (18, -3), (28, 0)], [(28, 0), (22, 4), (4, 5), (-12, 5), (-22, 2)], width=.6) + strokes([(-8, -3), (2, -1), (10, 3)], [(0, -5), (8, -1), (18, 2)], [(12, -4), (18, -1), (24, 1)], width=.45)
    out += piece("#4a2a12", [(-22, -5), (-28, -5), (-32, 0), (-30, 5), (-22, 5)], [(-22, 5), (-22, -5)], width=.4) + circle(-24.500, 0, 3.600, SKIN, .45, BLACK) + strokes([(-26, -1), (-25, -.6)], [(-26, 1.600), (-25, 1.300)], width=.45)
    return out + tube([(-14, 2), (-20, 7), (-29, 8)], [3, 2.400, 2], SKIN, .4)[0]


T["0210"] = lambda: arms("G yk", S, 5, "NOTÁVEL VILA DE MOURA\nCIDADE", ground(76, V), (tower(K, G, False, w=32, tall=52), 50, 47, 86), (dead_woman(), 50, 98, 13))
T["0211"] = lambda: arms("Q yg", K, 4, "VILA DE ODEMIRA", (tower(S, R, False), 50, 18, 31), *[(sheaf([ear(G, 20, 7) for _ in range(3)], None, 14, 6), x, 18, 29) for x in (17, 83)], rect(0, 35, 100, 32, S, .6), *[(tree(V, G, K, w=36, h=26, high=16, cork=R, n=8), x, 51, 31) for x in (24, 76)],
                         path(ripple(78, 3) + ripple(101, 3, start=False, back=True) + "z", S, width=.4) + path(ripple(82.500, 3) + ripple(96.500, 3, start=False, back=True) + "z", B, width=.4), *[(trout(), x, y, 10) for x, y in ((20, 89), (50, 88.500), (81, 89))])
T["0212"] = lambda: arms("Q wr", R, 4, "OURIQUE", ground(97, S, 1, light=V), (rider(S, R, hold="upright", tassels=True), 49, 61, 86), (tower(S, R, False), 11, 29, 19), (tower(S, R, False), 89, 29, 19), (sun(visage=False), 11, 11, 15), (crescent(S, -90), 89, 11, 15))
T["0213"] = lambda: arms("G wk", B, 5, "MUNICÍPIO DE SERPA", (castle(S, K), 50, 28, 46), (turned(tint(fig.wyvern(), gold=S), 24), 51, 82, 62, 74))
def vine_around(fruit=P, leaf=V, stem="#7a4a1a"):
    """A vine that climbs around a tower."""
    out = ""
    for line_ in ([(-30, 50), (-34, 36), (-24, 24), (-6, 20), (14, 24), (28, 18), (31, 4), (24, -4)], [(24, -4), (30, -20), (20, -36), (2, -42), (-16, -38), (-30, -44)], [(-24, 24), (-36, 10), (-30, -8), (-34, -26)]):
        out += tube(line_, [3 - 1.800 * i / (len(line_) - 1) for i in range(len(line_))], stem, .45)[0]
    out += path("M30 18C40 14 42 4 34 4C28 5 32 13 36 9M-32 -8C-42 -10 -40 -20 -34 -17", line=stem, width=1)
    out += "".join(turned(group(vine_leaf(leaf), 0, 0, 1.250), a, x, y) for x, y, a in ((-34, 38, -50), (-24, 24, 150), (0, 20, -10), (30, 20, 80), (31, 2, 130), (27, -20, 60), (22, -36, 30), (-30, -44, -60), (-32, -26, 200), (-34, 8, -100), (30, -46, 10)))
    return out + "".join(group(bunch(fruit, leaf, 0, stem, False), x, y, .62) for x, y in ((-12, 34), (13, 38), (-9, -26), (11, -26), (-36, -2), (36, 32)))


T["0214"] = lambda: arms("Q wg", K, 4, "VILA DA VIDIGUEIRA", (tower(S, K), 50, 60, 100), (vine_around(), 50, 58, 108, 92))


# ---------------------------------------------------------------- Braga

T["0301"] = lambda: arms("g", S, 4, "AMARES", (leafy_tree(V, fruit=G, w=74, high=80, long=7.500), 50, 71, 88, 82), *pair(bunch(leaves=2), 17, 17, 27), *pair(cob(), 23, 83, 34))


def barcelos():
    church = path("M-7 0V-19L0 -26L7 -19V0z", S, width=.6) + gate(0, 0, 5, 9, R, True, S) + path("M-7 -19H7M-2.500 -17a2.500 2.500 0 1 0 5 0a2.500 2.500 0 1 0 -5 0", width=.45) + path("M-3.500 -24V-34L0 -38L3.500 -34V-24z", S, width=.5) + gate(0, -27, 3.500, 6, B) + path("M0 -38V-43M-1.500 -41H1.500", width=.7)
    pot = path("M-4 0L-4.600 -10H4.600L4 0z", S, width=.5) + path("M0 -10V-20", width=1.600) + piece(V, [(0, -17), (-7, -22), (-9, -32), (-3, -42), (4, -43), (7, -36), (5, -26), (0, -17)], width=.6) + strokes([(-4, -24), (-1, -30), (2, -38)], [(0, -20), (2, -26), (4, -32)], line=DARK, width=.5)
    house = path("M-20 -8H20L17 -12H-17zM-20 -8L-14 -5H14L20 -8z", G, width=.5) + "".join(path(f"M{x - 5} -12V-20H{x + 5}V-12z", G, width=.5) + path(f"M{x - 6.500} -20L{x} -28L{x + 6.500} -20z", G, width=.5) + slot(x, -15.500, 3.600, 4.200, R) for x in (-13, 0, 13))
    braganca = path("M-12.500 -13.500H12.500C13 -2 9.500 9 0 15.500C-9.500 9 -13 -2 -12.500 -13.500z", R, width=.55) + turned(path("M-2.600 -13V13H2.600V-13zM-13 -2.600H13V2.600H-13z", S, width=0), 42) + "".join(group(path("M-3 -3.200H3V1C3 3 1.500 4 0 4.500C-1.500 4 -3 3 -3 1z", S, R, .8), x, y, .85) for x, y in ((0, 0), (-7.500, -8), (7.500, -8)))
    return arms("G yr", B, 5, "BARCELOS", *[(quinas(1, True), x, 17, 26) for x in (18, 82)], (braganca, 50, 16, 26), (turret(0, 0, -34, 20, S, R, 5, gates=((6, 13),), windows=((.68, 3, 5, (-.25, .25)),)), 16, 54, 33), (house, 50, 41, 17, 40), (bridge(G, 5, 42, 24, pier=2.600), 50, 68, 24, 44), (pot, 76, 52, 36), (church, 90, 53, 37), bars(79, 118, [S, B, S, B, S, B]))


T["0302"] = barcelos
T["0304"] = lambda: arms("Q wp", B, 4, "CABECEIRAS DE BASTO", (horn(S, S), 50, 19, 34, 78), path(ripple(41, 4, 2) + ripple(73, 4, 2, start=False, back=True) + "z", S, width=.8), (horn(S, S), 50, 92, 32, 70), border=(G, around(bunch(leaves=2, tendrils=False), 22), 24, 27, 52))
T["0305"] = lambda: arms("Q wk", S, 4, "CELORICO DE BASTO", (castle(K, S, False, windows=0), 50, 40, 70), *pair(bunch(), 15, 41, 38), path(ripple(83, 5, 2) + ripple(96, 5, 2, start=False, back=True) + "z", B, width=.5), path(ripple(105, 5, 2) + "V122H0z", B, width=.5))


def esposende():
    lady = robed(S, B, None, nimbus=None, hands="open", trim=G, hair=K)
    cloak = piece(B, [(8, -42), (24, -40), (26, -28), (34, -14), (26, -2), (14, -8), (6, -20)], [(6, -20), (8, -42)], width=1) + piece(G, [(8, -42), (24, -40), (26, -28), (34, -14), (26, -2), (14, -8), (6, -20)], [(6, -20), (8, -42)], width=0).replace(f'fill="{GOLD}"', f'fill="none" stroke="{GOLD}" stroke-width="1"')
    cloak += piece(B, [(-7, -42), (-18, -34), (-16, -18), (-14, -6), (-8, -10)], [(-8, -10), (-7, -42)], width=.6)
    return arms("G by", B, 5, "ESPOSENDE", path("M0 104q12 -4 25 0t25 0t25 0t25 0V122H0z", S, width=.5) + path("M22 108q8 -3 16 0M46 112q8 -3 16 0M60 107q8 -3 16 0", width=.4), (turned(cloak + lady, 6), 50, 39, 70), (threemaster(), 46, 93, 33, 62), *[(star(5), x, y, 11) for x, y in ((30, 12), (71, 12), (17, 43), (85, 39), (31, 66))])


T["0306"] = esposende


def besants(n=10, k=1):
    rows = {10: ((-7.500, (-6, 0, 6)), (-2, (-3, 3)), (3.500, (-6, 0, 6)), (9, (-3, 3))), 11: ((-8, (-6, 0, 6)), (-3, (-3, 3)), (2, (-6, 0, 6)), (7, (-3, 3)), (12, (0,)))}[n]
    return group(path("M-11 -13H11C11.500 -2 9.500 8 0 16C-9.500 8 -11.500 -2 -11 -13z", B, width=.6) + "".join(circle(x, y, 1.900, S, .3, BLACK) for y, xs in rows for x in xs), 0, 0, k)


T["0308"] = lambda: arms("G wg", G, 5, "GUIMARÃES", *[(besants(), x, 21, 34) for x in (17, 83)], (garland(spread=44, high=48, long=13, step=8), 50, 73, 72, 92), (robed(R, B, B, child=True, crown=G, hair=K), 50, 41, 72))


def lanhoso():
    wire = "".join(filigree(*box) for box in ((0, 0, 38, 38), (62, 0, 100, 38), (0, 62, 38, 116), (62, 62, 100, 116)))
    return arms("y", R, 4, "VILA DA PÓVOA DE LANHOSO", wire, plain_cross(G, broad=25.500, y=50), plain_cross(B, broad=22.500, y=50), (castle(G, B), 50, 49, 42))


T["0309"] = lanhoso
T["0310"] = lambda: arms("g", S, 4, "TERRAS DE BOURO", (rocks(V, 90, 60, BLACK, 5, flat=.05), 50, 114, 120, 92), (beast("#7a3d14", "deer", "#7a3d14"), 46, 30, 55))


def chestnuts(open_=RED):
    out = "".join(turned(blade(24, 4.600, V, toothed=6), a, 0, 4) for a in (-170, -135, -95, -50, -10, 60, 120))
    return out + "".join(group(burr(G, open_), x, y, k) for x, y, k in ((-9, 2, .9), (4, 6, .9), (11, -6, .95)))


T["0311"] = lambda: arms("Q yk", S, 4, "VIEIRA DO MINHO", *[(tint(shell(K), black=K).replace("#1d0330", G), x, 17, 22) for x in (20, 50, 80)], *pair(turned(ear(V, 14, 4, None, 11), -26), 17, 57, 50), (chestnuts(), 50, 54, 40), (bow(R, 1.600), 50, 80, 17, 60), bar(96, 9, B, 3), bar(112, 9, B, 3))
T["0312"] = lambda: arms("G yg", S, 5, "VILA NOVA DE FAMALICÃO", *[(bunch("#1f8a35", V), x, 17, 31) for x in (27, 73)], rect(0, 35, 100, 31, K, .7), *[(pomegranate(G, R), x, 51, 26) for x in (18, 50, 82)], (bunch("#1f8a35", V), 50, 89, 40))


def poplar():
    out = trunk(50, 3.600, K, True, 1, 14)
    out += group(crown_of_leaves(30, 50, V, DARK, 4, 15, 26), 0, -56) + "".join(path(f"M0 {y}L{s * 8} {y - 9}", line=K, width=1.200) for y, s in ((-36, 1), (-42, -1), (-50, 1), (-56, -1), (-62, 1)))
    out += path("M2 -2C-10 -12 -12 -24 0 -30C14 -36 12 -46 14 -54C16 -72 4 -84 -6 -80M0 -30V-34", line=K, width=1.300) + path(f"M-2 -2V-70", line=K, width=1.500)
    return out + "".join(turned(vine_leaf(V), a, x, y) for x, y, a in ((-10, -20, -80), (13, -40, 70), (14, -58, 60), (-6, -80, -40))) + group(bunch(P, V, 0, K, False), 18, -56, .75) + path("M14 -66C17 -66 18 -65 18 -61", line=K, width=1)


T["0313"] = lambda: arms("g", S, 4, "VILA VERDE", *pair(poplar(), 22, 47, 88), path("M50 39C61 39 66 50 66 63C66 76 61 86 50 86C39 86 35 75 35 63C35 50 40 39 50 39z", R, width=.8) + path("M55 40C64 45 63 80 55 85.500M48 59h4v8h-4z", width=.6), bar(101, 10, B))


def fafe():
    corn = "".join(turned(cob(stalk=2), a, a * .42, abs(a) * .1) for a in (-24, 24, 0))
    return arms("G rw", S, 5, "CIDADE DE FAFE", (corn, 20, 26, 38), (circle(0, 0, 12.500, B, .6) + sun(), 51, 21, 34), (bunch(leaves=2), 84, 24, 29), (wheel(R, cogs=10), 51, 68, 46), *[path(ripple(y, 5, 2) + ripple(y + 8, 5, 2, start=False, back=True) + "z", B, width=.4) for y in (77, 93, 109)])


T["0307"] = fafe


def vizela():
    road = path("M-4 88C20 74 78 72 104 88V122H-4z", S, width=.7) + path("M-4 93C20 79 78 77 104 93M-4 84" + "".join(f"M{x} {f(88 - 13 * (1 - ((x - 50) / 54) ** 2) + 1)}v4.500" for x in range(2, 100, 7)), width=.4)
    holes = "".join(path(f"M{x - r} 112V{y}a{r} {r} 0 0 1 {2 * r} 0V112z", S, width=1.300) + path(f"M{x - r} 112V{y}a{r} {r} 0 0 1 {r} {-r}a{r * .8} {r} 0 0 0 {-r * .75} {r}V112z", K, width=0) for x, y, r in ((23, 97, 9), (54, 95, 12), (84, 98, 6)))
    return arms("G yb", S, 5, "CIDADE DE VIZELA", (statue(), 51, 40, 60), *[(group(quina(few=True), 0, 0, 3), x, 43, 21) for x in (21, 79)], road + holes, (rocks(S, 90, 22, "#5b6169", 7, flat=.6), 50, 122, 38, 96), (rocks(V, 40, 24, BLACK, 4, flat=.4), 56, 128, 66, 50))


T["0314"] = vizela

# ---------------------------------------------------------------- Bragança

T["0401"] = lambda: arms("w", K, 4, "VILA DE ALFÂNDEGA DA FÉ", (tower(S, R, False, w=32, tall=50), 50, 65, 74), *[(turned(bee(G), a), 50 + 38 * math.sin(math.radians(b)), 52 - 40 * math.cos(math.radians(b)), 17) for a, b in ((180, 0), (212, 33), (238, 63), (262, 92), (148, -33), (122, -63), (98, -92))])
T["0402"] = lambda: arms("g yb", R, 5, "CIDADE|DE|BRAGANÇA", (castle(G, B, windows=2, tall=52), 50, 65, 78), (quinas_of_old(1, False), 50, 45, 21), *[(star(5), x, 10, 13) for x in (14, 32, 50, 68, 86)], collar=True)
T["0403"] = lambda: arms("g", S, 4, "VILA DE CARRAZEDA DE ANSIÃES", *[(M(g_) if s < 0 else g_, 50 + s * 21, 40, 76, 58) for s in (-1, 1) for g_ in (turned(ear(V, 34, 24, n=11), 58, 0, 9) + turned(ear(V, 38, 24, n=11), 38, -2, 4),)], *pair(branch([(-6, 6), (10, -14), (16, -40), (20, -54)], V, K), 38, 42, 58), (bunch(leaves=2), 50, 20, 36), *[bar(y, 7.500, B) for y in (81, 93.500, 106)])


def freixo():
    r = random.Random(4)
    out = trunk(60, 10, G, True, 4, 26, 3) + group(crown_of_leaves(94, 32, G, "#8a6a00", 6, 19, 0), 0, -72)
    out += tube([(0, -40), (-10, -58), (-26, -70)], [5, 3.500, 1], G, .5)[0] + tube([(0, -40), (10, -58), (26, -70)], [5, 3.500, 1], G, .5)[0]
    return out + "".join(turned(blade(8, 1.900, V), r.uniform(-60, 60) + (90 if i % 3 == 0 else 0), x - 3, y - 72) for i, (x, y) in enumerate(spots(88, 29, 30, 9)))


T["0404"] = lambda: arms("y", P, 4, "VILA DE FREIXO DE ESPADA À CINTA", (freixo(), 50, 57, 106, 92), *[(quinas(1, True), x, 54, 28) for x in (15, 85)], *[(turned(sword(G, G), 180), x, 67, 58) for x in (35, 65)])


def three_burrs():
    out = path("M0 -20V4", line=V, width=2) + "".join(turned(blade(17, 5, V, toothed=5), a, 0, y) for a, y in ((-150, -10), (-30, -10), (150, 6), (30, 6), (75, 10)))
    return out + "".join(group(burr(G, None), x, y, 1.050) for x, y in ((-9, -2), (9, -4), (1, 11)))


T["0405"] = lambda: arms("G yg", S, 5, "MACEDO DE CAVALEIROS", (three_burrs(), 50, 56, 100, 86), border=(K, [(spur(S), x, y, 18) for x, y in ((13, 12), (50, 12), (87, 12), (13, 45), (87, 45), (14, 77), (86, 77), (35, 97), (65, 97))], 25, 26, 51))
T["0406"] = lambda: arms("g wr", G, 5, "CIDADE DE MIRANDA DO DOURO", (castle(R, S, False, windows=2, tall=50), 50, 58, 72), (crescent(R, 180), 50, 14, 21))
T["0407"] = lambda: arms("G wg", K, 5, "CIDADE|DE|MIRANDELA", (garland(spread=36, high=46, fruit=V), 50, 32, 56, 80), (castle(S, R), 50, 25, 34), (bridge(S, 7, 100, 24, crenels=False, pier=2.500), 50, 71, 24), bars(82, 121, [B, S, B, S, B, S]), collar=True)
T["0408"] = lambda: arms("Q yk", S, 4, "VILA DE MOGADOURO", (castle(K, G, False, windows=1, tall=56), 50, 50, 82), (cross_pattee(), 14, 18, 25), (cross_of_christ(), 86, 18, 25))
T["0409"] = lambda: arms("b", G, 4, "VILA DE TORRE DE MONCORVO", (tower(B, G, False, w=46, tall=54), 50, 51, 94, 70), *pair(fig.raven(), 14, 26, 23))
T["0410"] = lambda: arms("Q yp", V, 4, "VILA FLOR", (iris(), 50, 57, 106, 88))


def palm_of_vimioso():
    out = tube([(0, 0), (1, -20), (0, -84)], [6, 3.600, 1.500], V, .5)[0]
    for i in range(13):
        y, long = -18 - i * 5.300, 25 * math.sin(math.pi * (.32 + .6 * i / 13)) + 3
        for s, a in ((-1, -132), (1, -48)):
            out += turned(blade(long, 2.700, V), a + s * (6 - i * .9), 0, y)
    return out


T["0411"] = lambda: arms("r", S, 4, "VILA DE VIMIOSO", (palm_of_vimioso(), 50, 56, 102), *[(turret(0, 0, -26, 13, R, S, 4, False, 1.500, 5, windows=((.55, 6, 11),)) + path("M-9.500 0V-7H9.500V0z", R, width=.6) + gate(0, 0, 4.500, 5, S), x, y, 27) for x in (17, 83) for y in (19, 47, 75)])
T["0412"] = lambda: arms("Q wk", R, 4, "VILA DE VINHAIS", (tower(S, K, False, w=24, tall=62), 50, 57, 100), *pair(bunch(S, V), 17, 25, 40), *pair(bunch(S, V), 17, 73, 40))

# ---------------------------------------------------------------- Castelo Branco

T["0501"] = lambda: arms("Q gw", R, 4, "VILLA DE BELMONTE", (tower(S, R, False, windows=2, w=40, tall=54, slant=6), 50, 40, 78), crags([(-2, 106), (10, 88), (24, 84), (34, 74), (48, 71), (60, 76), (70, 74), (82, 80), (92, 90), (102, 104)], V, K, 4, 22))


def castelo_branco():
    out = path("M-40 0V-20H40V0z", S, width=.7) + path("M-20 0V-20M-10 0V-20M10 0V-20M20 0V-20", width=.4)
    out += path("M-24 -20V-42H24V-20z" + teeth(-24, -8, -42, 3, 3.500) + teeth(8, 24, -42, 3, 3.500), S, width=.6)
    out += "".join(turret(x, -20, top, 17, S, K, 3, False, 1.600, 5, windows=((.24, 3.600, 7), (.62, 3.600, 7))) for x, top in ((-30, -58), (30, -58), (0, -70)))
    return out + "".join(gate(x, 0, w, h, K) for x, w, h in ((-30, 9, 11), (30, 9, 11), (0, 11, 16)))


T["0502"] = lambda: arms("G kw", R, 5, "CIDADE DE CASTELO BRANCO", (castelo_branco(), 50, 50, 80, 82))


def covilha():
    star_ = path("M" + "L".join(f"{f((31 if i % 2 == 0 else 17.500) * math.sin(math.pi * i / 6))} {f(-(31 if i % 2 == 0 else 17.500) * math.cos(math.pi * i / 6))}" for i in range(12)) + "z", S, width=.7)
    mill = path("M-2 -17H2V-14H-2z", R, width=.4)
    mill = "".join(turned(path("M-2.300 -16.500H2.300V-13H-2.300z", R, width=.4), a) for a in range(0, 360, 36)) + circle(0, 0, 14, "none", 3.200) + circle(0, 0, 14, "none", 2.300, R) + "".join(turned(path("M-.7 -13V-2H.7V-13z", R, width=.3), a) for a in range(0, 360, 36)) + circle(0, 0, 2.600, R, .5)
    return arms("G rw", B, 5, "CIDADE|DA|COVILHÃ", bar(13, 6, S, 2, 3), bar(102, 6, S, 2, 3), (star_, 50, 58, 74), (f'<g transform="scale(.72 1)">{mill}</g>', 50, 58, 38), collar="christ")


T["0503"] = covilha


def slopes(fill=K, light=V):
    left = "M-4 41L6 44L10 41L16 54L20 52L24 66L27 72C27 86 34 92 46 93H54C66 92 73 86 73 74L80 60L84 62L90 46L95 42L104 38V122H-4z"
    marks = "M2 50L8 60L6 74L14 84L10 92L2 86zM12 56L18 68L16 78L22 88L16 90L12 76zM98 48L92 60L94 74L86 86L92 92L99 84zM86 66L82 78L78 88L84 88L88 76zM30 92L44 96L56 95L70 91L62 99L40 99zM6 94L18 95L28 99L14 100zM94 94L82 96L74 100L88 100z"
    return path(left, fill, width=.7) + path(marks, light, width=0)


def fundao():
    wood = trunk(46, 8, K, True, 4, 22, 5)
    crown = group(crown_of_leaves(58, 36, V, K, 8, 11, 40), 0, -54) + "".join(turned(burr(G, None, .28), 0, x, y - 54) for x, y in spots(50, 28, 16, 6))
    return arms("G gw", S, 5, "FUNDÃO", slopes(), (wood + crown, 50, 43, 84, 62), (pears(), 14, 18, 33), (M(pears()), 86, 18, 33), *[path(ripple(y, 3.500, 1.500) + ripple(y + 4.800, 3.500, 1.500, start=False, back=True) + "z", c, width=.4) for y, c in ((94, S), (98.800, B), (103.600, S))])


T["0504"] = fundao


def hill(top, fill=V, dark=K, seed=3):
    """A hill with dark folds; its foot is wider than the shield."""
    r = random.Random(seed)
    out = path(f"M-6 {top + 24}C14 {top + 14} 26 {top} 50 {top}C74 {top} 86 {top + 12} 106 {top + 20}V122H-6z", fill, width=.7)
    marks = ""
    for i in range(16):
        x, y = r.uniform(4, 92), r.uniform(0, 1)
        y = top + 5 + ((x - 50) / 50) ** 2 * 16 + y * 34
        w = r.uniform(7, 15)
        marks += f"M{f(x - w)} {f(y + 3)}C{f(x - w * .4)} {f(y - 3)} {f(x)} {f(y + 1)} {f(x + w * .6)} {f(y - 3)}C{f(x + w * .3)} {f(y + 3)} {f(x)} {f(y + 5)} {f(x - w)} {f(y + 3)}z"
    return out + path(marks, dark, width=0)


T["0505"] = lambda: arms("Q rk", S, 4, "VILA DE IDANHA-A-NOVA", (castle(K, R, False, w=44, tall=58), 50, 38, 64), hill(63), *[path(ripple(y, 5, 1.500) + ripple(y + 5.600, 5, 1.500, start=False, back=True) + "z", c, width=.4) for y, c in ((83, S), (88.600, B), (94.200, S))], (cross_pattee(), 16, 19, 27), (cross_of_christ(), 84, 19, 27))


def oleiros():
    out = path("M0 -28C2 -20 -1 -14 0 -8", line=V, width=1.800) + piece(V, [(-3, -30), (0, -33), (4, -32), (1, -27)], [(1, -27), (-3, -30)], width=.4)
    out += "".join(turned(blade(19, 6, V, toothed=6), a, 0, y) for a, y in ((-165, -6), (-15, -6), (150, 4), (30, 4), (90, 6), (60, 6), (120, 6)))
    return out + "".join(group(burr(G, R), x, y, .95) for x, y in ((-8, -6), (8, -6), (0, 8)))


T["0506"] = lambda: arms("Q yr", B, 4, "VILA DE OLEIROS", (cross_of_malta(), 50, 42, 68), (oleiros(), 50, 36, 54), path(ripple(82, 3, 1.500) + ripple(106, 3, 1.500, start=False, back=True) + "z", S, width=.5), path(ripple(87, 3, 1.500) + ripple(101, 3, 1.500, start=False, back=True) + "z", B, width=.5), *[(M(turned(trout(S), a)), x, 94, 11) for x, a in ((23, -14), (50, 10), (79, 14))])


def penamacor():
    cords = "".join(cord([(17, y), (30, y - 4), (56, y + 13), (76, y + 13), (80, y + 9), (76, y + 4), (56, y + 5), (32, y + 14), (18, y + 14), (15, y + 8), (18, y + 4)]) for y in (33, 47))
    cords += cord([(17, 61), (15, 67), (24, 70), (42, 68), (49, 63), (52, 68), (62, 71), (78, 70), (81, 65), (76, 61), (62, 65), (44, 76), (36, 80)]) + cord([(54, 68), (46, 72), (47, 64), (52, 67), (58, 64), (58, 72), (52, 69), (62, 79)])
    return arms("Q wb", B, 4, "PENAMACOR", (dagger(), 20, 52, 94), (big_key(), 80, 52, 94), cords, (crescent(S), 50, 16, 27))


T["0507"] = penamacor
T["0508"] = lambda: arms("Q yg", S, 4, "VILA DE PROENÇA-A-NOVA", chief(R, 32), (f'<g transform="scale(3.300 1)">{cross_of_malta()}</g>', 50, 16, 24, 88), (leafy_tree(V, fruit=acorn(), w=76, high=66, long=8, thick=9, kind="oak"), 50, 72, 78, 80), path("M36 107C40 103 46 104 46 99H55C55 104 60 103 66 107C60 106 57 107 55 110C52 106 47 107 44 110C43 106 40 106 36 107z", K, width=.4))


def serta():
    way = [(-6, 63), (6, 72), (16, 74), (24, 84), (36, 84), (43, 94), (50, 95), (57, 94), (64, 84), (76, 84), (84, 74), (94, 72), (106, 60)]
    out = "".join(path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(way, 5)), line=c, width=w) + path("M50 93C47 101 54 108 51 122", line=c, width=w) for c, w in ((K, 11.500), (S, 10.600), (K, 4.800), (B, 4)))
    return arms("Q wk", R, 4, "SARTAGO STERNIT SARTAGINE HOSTES\n+VILA DA SERTÃ", out, chief(G, 33), (cross_pattee(), 18, 17, 29), (cross_of_malta(R), 83, 17, 29), (frying_pan(), 50, 16, 28), (tower(S, K, windows=2, w=30, tall=40), 50, 58, 42))


T["0509"] = serta
T["0510"] = lambda: arms("Q yb", S, 4, "VILA DE REI", chief(R, 30), (turned(palm(G, 80, 30, 12), 82), 50, 16, 20, 82), (cross_pattee(), 17, 50, 24), (group(quina(few=True), 0, 0, 3), 50, 50, 24), (cross_of_christ(), 83, 50, 24), *[bar(y, 8, B, 3) for y in (79, 95, 111)])


def rodao():
    out = path("M-9 0V-22H9V0z", R, width=.6) + path("M-9 0H9M-5 0V-20M5 0V-20", width=.4) + gate(0, 0, 6, 9, R, False, R) + circle(-3.500, -15, 1.500, K, 0) + circle(3.500, -15, 1.500, K, 0)
    return out + path("M-10 -22H10V-24.500H-10zM-8.500 -24.500V-29H-6V-27.500H-4V-30H-1.500V-28H1.500V-30H4V-27.500H6V-29H8.500V-24.500z", R, width=.6)


T["0511"] = lambda: arms("Q wr", S, 4, "VILA VELHA DE RÓDÃO", *[(rodao(), x, y, 27) for x, y in ((50, 23), (50, 58), (50, 93), (21, 58), (79, 58))])

# ---------------------------------------------------------------- Coimbra


def arganil():
    crown = path("M-42 -1C-42 -14 -22 -17 0 -17C24 -17 42 -14 42 -1C42 9 26 11 10 13C0 14 -14 14 -24 11C-34 9 -42 7 -42 -1z", K, width=.5)
    green = path("M-36 0C-34 -9 -28 -12 -20 -13L-15 -9L-10 -14L-4 -8L0 -14L6 -9L10 -14L16 -8L22 -13L30 -10L36 -4L33 5L28 2L24 7L18 3L14 9L9 4L3 10L-1 5L-6 9L-10 3L-15 8L-19 3L-24 7L-28 3L-32 5z", V, width=0) + path("M-26 -10L-22 2M-14 -8L-12 3M-3 -8L-4 4M8 -9L10 4M20 -9L22 4", line=K, width=1.800)
    stem = piece("#7a4a14", [(-10, 60), (-5, 50), (-6, 30), (-7, 16), (-19, 4)], [(-19, 4), (-8, 8), (0, 9), (8, 8), (19, 4)], [(19, 4), (7, 16), (5, 32), (4, 50), (11, 60)], [(11, 60), (-10, 60)], width=.6) + strokes([(-3, 56), (-3, 20)], [(2, 54), (2, 24), (0, 14)], [(-12, 8), (-6, 18)], [(12, 8), (5, 18)], width=.45)
    return arms("g", S, 4, "VILA DE ARGANIL", (stem + crown + green, 50, 48, 88), hill(88, V, K, 5), *[(crescent(R), x, 68, 31) for x in (24, 76)])


T["0601"] = arganil


def pine_flat(fill=V, fruit=G, w=72, h=28, high=58, stem=K, seed=3, n=16):
    """A stone pine: a flat bushy crown with cones, a rough trunk with stumps, and roots."""
    r = random.Random(seed)
    edge = []
    for i in range(110):
        a = math.tau * i / 110
        k = 1 if i % 2 else .9
        c, s = math.cos(a), math.sin(a)
        edge.append(((abs(c) ** .6) * math.copysign(w / 2, c) * k, (abs(s) ** .7) * math.copysign(h / 2, s) * k - high))
    out = trunk(high - 6, 4, stem, True, 3, w * .42, seed) + path("".join(f"M0 {f(-y)}l{s * 5} -3" for y, s in ((12, -1), (17, 1), (22, -1), (28, 1), (34, -1), (39, 1))), line=stem, width=1.400)
    out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in edge) + "z", fill, width=.4)
    out += path("".join(f"M{f(x)} {f(y - high)}l{f(r.uniform(-2.500, 2.500))} {f(-r.uniform(1.500, 3))}" for x, y in spots(w * .9, h * .8, 60, seed)), line=DARK, width=.4)
    return out + "".join(group(turned(cone(fruit, 1), r.uniform(-40, 40)), x, y - high, 1.050) for x, y in spots(w * .82, h * .7, n, seed + 4))


T["0602"] = lambda: arms("G yp", S, 5, "CIDADE DE CANTANHEDE", chief(B, 33), *[(lis(), x, 17, 25) for x in (20, 80)], (ring(G, R), 50, 17, 25), (pine_flat(), 50, 73, 78, 72), *pair(bunch(), 25, 78, 37))


def condeixa():
    fruit = path("M0 14V22", line=G, width=1.300) + turned(blade(10, 3.500, G), 20, 0, 18) + turned(blade(10, 3.500, G), 160, 0, 18) + circle(0, 4, 9, S, .6) + piece(R, [(0, -4), (4, 2), (3, 9), (0, 12)], [(0, 12), (-3, 9), (-4, 2), (0, -4)], width=.5) + path("M-3 -5L-3.500 -9L-1 -7L0 -9.500L1 -7L3.500 -9L3 -5z", S, width=.5)
    return arms("Q ry", B, 4, "VILA DE CONDEIXA-A-NOVA", rect(0, 38, 100, 35, S, .7), (turned(palm(G, 80, 30, 11), 76, -36, 8) + turned(palm(G, 80, 30, 11), -76, 36, 8), 50, 19, 33, 94), (basket(), 50, 55, 31, 84), *[(turned(ear(G, 26, 6, None, 8), a), 50 + s * x, 92, 34) for s in (-1, 1) for a, x in ((s * 26, 26), (s * 14, 17))], (fruit, 50, 88, 27), (bow(R), 50, 109, 11))


T["0604"] = condeixa


def fig_leaf():
    return vine_leaf(V) + group(piece(G, [(0, -9.500), (3, -7), (3.600, -3.500), (0, -1), (-3.600, -3.500), (-3, -7), (0, -9.500)], width=.45), 0, 0) + strokes([(-1.300, -7), (-1.500, -3)], [(1.300, -7), (1.500, -3)], width=.3)


T["0605"] = lambda: arms("G gy", B, 5, "CIDADE DA FIGUEIRA DA FOZ", (sun(visage=False), 50, 16, 26), path(ripple(95, 2, 3) + "V122H0z", S, width=.5), bar(101, 6, V, 2), bar(111, 6, S, 2), bar(117, 6, B, 2), (schooner(), 50, 65, 66), border=(S, around(turned(fig_leaf(), 180), 16), 17, 18, 66))


def snowy(x, top, w, foot=122, seed=1):
    r = random.Random(seed)
    out = path(f"M{x - w} {foot}L{x - w} {top + 36}L{x - w * .55} {top + 18}L{x - w * .3} {top + 9}L{x - 3} {top}L{x + 5} {top + 2}L{x + w * .35} {top + 14}L{x + w * .55} {top + 26}L{x + w * .75} {top + 48}L{x + w * .8} {top + 74}L{x + w} {foot}z", K, width=.6)
    out += path(f"M{x - w * .32} {top + 14}L{x - 3} {top + 1}L{x + 5} {top + 3}L{x + w * .33} {top + 16}L{x + 5} {top + 14}L{x + 3} {top + 9}L{x} {top + 18}L{x - 5} {top + 12}L{x - 8} {top + 21}z", S, width=.3)
    marks = ""
    for i in range(20):
        y = r.uniform(top + 24, foot - 6); half = w * min(.75, .35 + (y - top - 20) / 90)
        u, a = x + r.uniform(-half, half * .7), r.uniform(4, 8)
        marks += f"M{f(u)} {f(y - a * 1.300)}L{f(u + a * .7)} {f(y - 1)}L{f(u + a * .3)} {f(y + a)}L{f(u - a * .4)} {f(y + a * 1.500)}L{f(u - a * .6)} {f(y)}z"
    return out + path(marks, V, width=0)


T["0606"] = lambda: arms("Q wg", G, 4, "VILA DE GÓIS", (pine_flat(fruit=G, w=74, h=36, high=44, n=14), 50, 32, 66), (bridge(K, 3, 52, 36, crenels=False), 50, 78, 36, 52), bars(93, 122, [B, S, B, S, B], 2, 2), snowy(10, 37, 28, seed=2), snowy(88, 38, 26, seed=5))


def sheaf_of_wheat(fill=G, tie=V, n=9):
    """Many ears bound in the middle, its foot cut straight. 34 wide, 44 high."""
    out = "".join(path(f"M{f(x * .45)} 0L{f(x * .32)} -13L{f(x)} -30", line=K, width=1.500) + path(f"M{f(x * .45)} 0L{f(x * .32)} -13L{f(x)} -30", line=fill, width=.9) for x in [(-15 + 30 * i / 14) for i in range(15)])
    out += path("M-7 0L-5 -13H5L7 0z", fill, width=.5) + path("M-4 -1L-3 -12M-1.500 -1L-1 -12M1.500 -1L1 -12M4 -1L3 -12", width=.35)
    out += "".join(group(turned(ear(fill, 0, 3, None, 4), (x) * 2), x, -27 - (2 if i % 2 else 0) + abs(x) * .12, .75) for i, x in enumerate([-15 + 30 * i / (n - 1) for i in range(n)]))
    return out + path("M-5.500 -14.500H5.500V-11.500H-5.500z", tie, width=.5)


def lousa():
    way = [(-8, -10), (10, 14), (24, 24), (34, 44), (50, 58), (62, 78), (80, 84), (96, 106), (112, 116)]
    line = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(way, 6))
    mill = "".join(turned(path("M-3 -17.500H3V-13H-3z", G, width=.5), a) for a in range(0, 360, 45)) + circle(0, 0, 14, "none", 4) + circle(0, 0, 14, "none", 3, G) + "".join(turned(path("M-.8 -13V-2H.8V-13z", G, width=.35), a) for a in range(0, 360, 45)) + circle(0, 0, 3, G, .5)
    return arms("Q yb", K, 4, "VILA DA LOUSÃ", *[path(line, line=c, width=w) for c, w in ((K, 28), (S, 27), (K, 9.800), (B, 9))], (f'<g transform="scale(.66 1)">{mill}</g>', 79, 30, 47), (sheaf_of_wheat(), 25, 82, 37))


T["0607"] = lousa


def maize():
    return "".join(turned(cob(G, G, stalk=0), a, a * .55, abs(a) * .12 - 18) for a in (-22, 22, 0)) + "".join(turned(blade(16, 2, G), a, 0, 0) for a in (-150, -30, 30, 150)) + path("M-4 -4L4 4M4 -4L-4 4", line=G, width=1.500) + path("M-5 -2H5V1.500H-5z", G, width=.5)


T["0608"] = lambda: arms("y", K, 4, "VILA DE MIRA", (maize(), 50, 57, 96), border=(V, around(shell(G), 21), 26, 31, 48))


def bust():
    out = piece(S, [(-10, 0), (-11, -6), (-6, -10), (0, -9), (6, -10), (11, -6), (10, 0)], [(10, 0), (5, 1.500), (0, .5), (-5, 1.500), (-10, 0)], width=.5) + strokes([(-6, -8), (-5, 0)], [(-2, -8), (-1, 0)], [(3, -8), (3, 0)], [(7, -8), (7, 0)], width=.4)
    return out + piece("#77706c", [(-7, -13), (-8, -21), (-5, -28), (1, -29), (7, -26), (8, -18), (7, -11)], [(7, -11), (-7, -13)], width=.5) + group(fig.face(0, 0, 1.250), -.5, -18)


def keep(fill, light, bust_="", w=34):
    """A tall square tower with its shadow at the right. 44 wide, 80 high."""
    out = path("M-22 0V-24H22V0z", fill, width=.7) + path("M22 0H25V-23L22 -24zM17 -24H20V-77H17z", K, width=.4) + path("M-18 -24V-72H17V-24z", fill, width=.7)
    out += path("M-20 -72H19V-80H15V-76H10.500V-80H6V-76H1.500V-80H-3V-76H-7.500V-80H-12V-76H-16V-80H-20z", fill, width=.7)
    return out + gate(0, 0, 10, 16, light, False, fill) + "".join(path(f"M{x - 2.600} -57h5.200v8h-5.200z", light, width=.6) for x in (-10, 10)) + group(bust_, 0, -27)


T["0609"] = lambda: arms("r", G, 4, "VILA DE MIRANDA DO CORVO", path(ripple(69, 3, 1.500) + ripple(80, 3, 1.500, start=False, back=True) + "z", B, width=.5), path(ripple(80, 3, 1.500) + ripple(91, 3, 1.500, start=False, back=True) + "z", S, width=.5), path(ripple(91, 3, 1.500) + ripple(102, 3, 1.500, start=False, back=True) + "z", B, width=.5), (keep(R, G, group(bust(), 0, 0, .78)), 51, 47, 82), *[(star(8, R, k=.52), x, 34, 27) for x in (16, 84)])


def montemor():
    out = path("M-26 0V-24H26V0z", G, width=.7) + path("M22 -1h4v-22h-4zM-12 -1h3v-22h-3zM9 -1h3v-22h-3z", K, width=0) + turret(0, -24, -72, 17, G, K, 3, False, 1.800, 7, windows=((.35, 7, 12),))
    out += "".join(turret(x, -24, -58, 12, G, K, 3, False, 1.300, 5, windows=((.45, 5, 11),)) for x in (-19, 19)) + "".join(path(f"M{x} -26v-28h1.800v28z", K, width=0) for x in (-14.500, 6.500, 23))
    return out + gate(0, 0, 9, 18, K) + gate(-18, 0, 7, 13, K) + gate(17, 0, 7, 13, K) + group(besants(10), 0, -66, .46)


T["0610"] = lambda: arms("Q yk", P, 4, "VILA DE MONTEMOR-O-VELHO", (montemor(), 50, 43, 80), *[(lis(), x, 41, 48) for x in (13, 87)], *[path(ripple(y, 3, 1.500) + ripple(y + 5, 3, 1.500, start=False, back=True) + "z", c, width=.45) for y, c in ((88, S), (93, B), (98, S))])


def flowering():
    a = branch([(0, 0), (16, -2), (32, -9), (42, -20)], V, None, "#2c4a1e", "olive", 4, 10, 3)
    b = branch([(3, 0), (16, -10), (28, -18), (30, -30)], V, None, "#2c4a1e", "olive", 4.500, 9, 5)
    return a + b + "".join(group(flower(S, G, .55, x * 9), x, y) for x, y in ((12, -4), (18, -9), (24, -8), (30, -14), (35, -12), (40, -20), (27, -20), (30, -28), (21, -14), (14, -10), (38, -26)))


T["0611"] = lambda: arms("G wp", G, 5, "OLIVEIRA DO HOSPITAL", *pair(bunch(), 16, 22, 34), (path("M-16 -18H16V2C16 13 8 18 0 20C-8 18 -16 13 -16 2z", R, width=.6) + group(cross_of_malta(), 0, 0), 50, 29, 38), *pair(M(flowering()), 25, 64, 33), (bow(R, 1.400), 50, 79, 15), bars(92, 122, [B, S, B], 3, 1.500))
T["0612"] = lambda: arms("Q yb", K, 4, "VILA DE PAMPILHOSA DA SERRA", *[(bee(G), x, 17, 26) for x in (18, 50, 82)], *pair(M(branch([(0, 0), (12, -8), (26, -14), (40, -30)], G, G, long=12, step=4.500) + branch([(4, -2), (14, -16), (22, -28), (26, -42)], G, G, long=12, step=4.500, seed=4)), 28, 57, 50), (bow(R, 1.500), 50, 80, 20), bars(91, 122, [S, B, S], 3, 2))


def penacova():
    out = path("M-31 0V-22H31V0z", S, width=.7) + courses(-31, 31, -22, 0, S, avoid=((-8, -18, 8, 0),)) + gate(0, 0, 11, 16, R, False, S)
    out += "".join(turret(x, -22, top, 15, S, R, 3, gates=((8, 12),)) for x, top in ((-23, -40), (23, -40), (0, -64)))
    return out + group(fig.raven(), -20, -44, 1.050) + group(fig.raven(), 20, -44, -1.050, 1.050)


T["0613"] = lambda: arms("Q bw", B, 4, "PENACOVA", (penacova(), 50, 34, 62), *[(star(7, G), x, 41, 15) for x in (11, 89)], *[(crescent(S, 180), x, 64, 14) for x in (11, 89)], path("M-6 105L29 71L50 92L71 71L106 105V122H-6z", G, width=.8), *[circle(x, 91, 10, B, .7) for x in (27, 73)])


def penela():
    out = turret(0, -36, -68, 21, B, S, 3, windows=((.4, 4.500, 11),), slant=1) + turret(0, 0, -34, 28, B, S, 4, windows=((.45, 4, 9, (-.27, .27)),), slant=1.500) + gate(0, 0, 8, 13, S)
    return out


def three_ears(fill=V, tie=R):
    return "".join(turned(ear(fill, 16, 8, None, 6), a) for a in (-17, 17, 0)) + "".join(path(f"M0 0L{x} 7", line=fill, width=1.500) for x in (-4, 0, 4)) + group(bow(tie, .95), 0, 0)


T["0614"] = lambda: arms("b", S, 4, "PENELA", (penela(), 50, 37, 66), *[(three_ears(), x, 36, 49) for x in (17, 83)], crags([(-2, 106), (8, 90), (20, 74), (32, 67), (50, 63), (70, 66), (82, 78), (92, 92), (102, 106)], K, V, 9, 24, 1.500, 1.300))


def soure():
    wing = piece(G, [(6, -38), (14, -43), (22, -45), (27, -54), (36, -57), (46, -56)], [(46, -56), (47, -40), (44, -22), (42, 2)], [(42, 2), (40, -14), (39, -20)], [(39, -20), (37, 0), (35, 2)], [(35, 2), (34, -20), (32, -24)], [(32, -24), (29, -4), (27, -4)], [(27, -4), (27, -24), (25, -28)], [(25, -28), (22, -14), (20, -14)], [(20, -14), (19, -28), (8, -26)], [(8, -26), (6, -38)], width=.7)
    wing += strokes([(26, -50), (34, -46), (44, -46)], [(25, -44), (34, -40), (45, -40)], [(20, -40), (30, -34), (43, -34)], [(12, -37), (22, -32), (30, -28)], [(12, -32), (18, -30)], [(43, -30), (40, -16)], [(37, -34), (36, -18)], [(30, -34), (29, -20)], width=.4)
    leg = tube([(6, -20), (11, -13), (14, -6)], [8, 6, 4], K, .4)[0] + piece(K, [(8, -12), (14, -13), (20, -10), (24, -14)], [(24, -14), (24, -8), (29, -8)], [(29, -8), (26, -3), (28, 3)], [(28, 3), (23, 0), (22, 8)], [(22, 8), (18, 2), (15, 10)], [(15, 10), (13, 2), (8, 6)], [(8, 6), (10, -4), (8, -12)], width=.3)
    out = group(leg, 0, 0) + group(leg, 0, 0, -1, 1) + wing + group(wing, 0, 0, -1, 1)
    out += piece(G, [(-7, -44), (-9, -30), (-5, -16), (-3, -8)], [(-3, -8), (-4, 8)], [(-4, 8), (-10, 12), (-18, 16), (-12, 21)], [(-12, 21), (-5, 19), (0, 26)], [(0, 26), (5, 19), (12, 21)], [(12, 21), (18, 16), (10, 12), (4, 8)], [(4, 8), (3, -8)], [(3, -8), (5, -16), (9, -30), (7, -44)], [(7, -44), (-7, -44)], width=.7)
    out += piece(K, [(-2, -71), (3, -77), (8, -72), (13, -73)], [(13, -73), (11, -67), (17, -65)], [(17, -65), (12, -60), (17, -56)], [(17, -56), (12, -53), (16, -47)], [(16, -47), (11, -46), (12, -41)], [(12, -41), (6, -42), (4, -52), (-2, -71)], width=.3)
    out += piece(G, [(-7, -42), (-6, -52), (-4, -58)], [(-4, -58), (-8, -60), (-12, -60), (-15, -57)], [(-15, -57), (-17, -61), (-15, -65), (-11, -66)], [(-11, -66), (-6, -71), (1, -72), (6, -66), (6, -54), (8, -42)], [(8, -42), (-7, -42)], width=.7) + path("M-9 -61C-14 -59 -17 -55 -21 -56", line=G, width=1.500) + circle(-4, -66, 1.200, WHITE, .4) + circle(-4, -66, .5, K, 0) + strokes([(-15, -57), (-13, -62), (-8, -63)], [(-2, -60), (0, -50), (-2, -44)], [(3, -62), (4, -50), (3, -44)], [(-4, -36), (0, -30), (4, -36)], [(-4, -26), (0, -20), (4, -26)], [(0, 6), (0, 22)], [(-6, 14), (-2, 10)], [(6, 14), (2, 10)], width=.45)
    return out


T["0615"] = lambda: arms("Q yk", R, 4, "VILA DE SOURE", (soure(), 50, 59, 98, 92), (sun(), 18, 16, 27), (crescent(S, 55), 84, 14, 19))
T["0616"] = lambda: arms("Q gy", K, 4, "VILA DE TÁBUA", *pair(turned(cob(G, S, stalk=3), -32), 30, 32, 38), (branch([(0, 0), (0, -20), (0, -38)], V, G, V, "olive", 5, 12), 50, 28, 48), (bow(R, 1.300), 50, 47, 13, 80), (path("M-6 0C-16 -8 -26 2 -40 -5L-37 1L-41 4C-26 6 -16 0 -6 3zM6 0C16 -8 26 2 40 -5L37 1L41 4C26 6 16 0 6 3z", R, width=.5), 50, 47, 13, 84), bars(84, 122, [B, S, B, S], 3, 3), (bridge(S, 5, 100, 27, crenels=False), 50, 73, 26))


def poiares():
    def pine(seed):
        out = tube([(0, 2), (0, -30), (1, -60), (0, -88)], [6, 5, 4.500, 3.500], K, .3)[0] + path("".join(f"M0 {f(-y)}l{s * 7} -4l{s * 2} -3" for y, s in ((10, -1), (16, 1), (23, -1), (30, 1), (37, -1), (44, 1), (51, -1), (57, 1))), line=K, width=1.200)
        for x, y, w, h in ((0, -88, 38, 17), (-12, -70, 17, 13), (13, -62, 12, 8)):
            out += group(crown_of_leaves(w, h, V, DARK, seed, 11, 14), x, y) + "".join(group(turned(cone(G), 20 * (i % 3 - 1)), u + x, v + y, .8) for i, (u, v) in enumerate(spots(w * .8, h * .7, max(3, w // 3), seed)))
        return out
    roots = "".join(path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(p, 5)), line=K, width=w) for p, w in (([(20, 82), (18, 90), (24, 96), (32, 97), (38, 104), (46, 108), (56, 106), (62, 104)], 3.200), ([(80, 82), (82, 90), (76, 96), (68, 97), (62, 104), (54, 108), (44, 106), (38, 104)], 3.200), ([(18, 86), (10, 88), (4, 84)], 2), ([(82, 86), (90, 88), (96, 84)], 2), ([(26, 96), (30, 88), (36, 86)], 1.500), ([(74, 96), (70, 88), (64, 86)], 1.500), ([(40, 104), (44, 96), (42, 92)], 1.300), ([(60, 104), (56, 96), (58, 92)], 1.300), ([(20, 90), (12, 96)], 1.400), ([(80, 90), (88, 96)], 1.400)))
    return arms("g", S, 4, "VILA NOVA DE POIARES", roots, (pine(3), 21, 47, 84), (M(pine(6)), 79, 47, 84), (bee(G), 50, 14, 22), (swallow(), 48, 44, 27), (M(swallow()), 50, 72, 27))


T["0617"] = poiares

# ---------------------------------------------------------------- Évora

T["0701"] = lambda: arms("Q yk", S, 4, "VILA DO ALANDROAL", (cross_fleury(V, long=20, foot=25, slim=1.700), 50, 56, 106, 94), (castle(G, K), 50, 47, 34), (turned(hobble(), -50), 19, 18, 26), (turned(hobble(), 50), 81, 18, 26), *pair(solid(M(eagle(K, pose="up"))), 24, 82, 38))
T["0702"] = lambda: arms("Q wp", K, 4, "VILA DE ARRAIOLOS", *[(bee(G), x, 14, 22) for x in (18, 50, 82)], *pair(bunch(P, G), 17, 51, 38), (castle(S, P, windows=1, tall=56), 50, 56, 52), path(ripple(89, 4, 1.500) + ripple(108, 4, 1.500, start=False, back=True) + "z", S, width=.5), path(ripple(94.500, 4, 1.500) + ripple(102.500, 4, 1.500, start=False, back=True) + "z", B, width=.5))


def small_oak(fill=V, stem=K):
    return trunk(26, 4.400, stem, False, 3, 13) + path("M-5 0C-3 -4 -2.500 -6 -2 -9H2C2.500 -6 3 -4 5 0z", stem, width=.3) + group(piece(fill, [(-4, -14), (5, -15), (11, -12), (13, -4), (11, 6), (9, 13), (0, 14), (-9, 13), (-12, 4), (-13, -5), (-10, -12), (-4, -14)], width=.6), 0, -34)


def borba():
    return arms("G rw", S, 5, "MUNICÍPIO DE BORBA", ground(83, K, light=V), *[(crescent(R), x, 17, 21) for x in (16, 84)], (cross_fleury(V), 50, 17, 24), (castle(R, S, False, windows=1, w=54, tall=52), 50, 57, 53), *pair(small_oak(), 15, 57, 53), path(ripple(87, 4, 1.500) + ripple(106, 4, 1.500, start=False, back=True) + "z", S, width=.5), path(ripple(91.500, 4, 1.500) + ripple(101.500, 4, 1.500, start=False, back=True) + "z", B, width=.5), (turned(M(trout(S)), 6), 32, 96, 9), (turned(trout(S), -6), 68, 96, 9))


T["0703"] = borba


def lupin(k=1):
    out = tube([(0, 2), (0, -20), (0, -40)], [7, 4, 3], V, .4)[0]
    for a, x, y, long in ((-150, 0, -26, 30), (-30, 0, -26, 30), (-128, 0, -34, 28), (-52, 0, -34, 28), (-108, 0, -38, 26), (-72, 0, -38, 26), (-90, 0, -38, 30)):
        ex, ey = x + long * math.cos(math.radians(a)), y + long * math.sin(math.radians(a))
        out += path(f"M{x} {y}L{f(ex)} {f(ey)}", line=V, width=1.500)
        out += "".join(turned(blade(8.500, 1.900, V), a + s * 48, x + (ex - x) * t, y + (ey - y) * t) for t in (.4, .62, .84) for s in (-1, 1)) + turned(blade(9, 2, V), a, ex, ey)
    return out + "".join(turned(blade(6.500, 1.100, G), 90 + (x > 0) * -14 + 7, x, y) for x, y in ((-23, -36), (-17, -40), (-13, -36), (23, -36), (17, -40), (13, -36), (-9, -44), (9, -44)))


T["0704"] = lambda: arms("g", R, 5, "ESTREMOZ", (tint(arms_of_old(K, R, False), black=K), 50, 18, 27), *[(star(8, G, k=.45), x, 19, 16) for x in (8, 92)], (full_moon(), 26, 19, 18), (sun(), 75, 19, 18), *[(castle(G, K, w=46, tall=62), x, 53, 33) for x in (17, 83)], ground(94, "#6b3410", 2, 4, K), crags([(-2, 97), (18, 96), (34, 88), (46, 81), (54, 81), (64, 88), (80, 96), (102, 97)], "#8a4a12", K, 4, 20), (lupin(), 50, 59, 48, 46), *[(lupin(), x, y, 15) for x, y in ((36, 85), (64, 85), (50, 97))], *pair(block(), 18, 88, 19))


def montemor_novo():
    top = path("M0 -17V-10M-2.200 -14.500H2.200", line=K, width=1.300) + piece(V, [(0, -10), (4, -5), (4, 1), (0, 4), (-4, 1), (-4, -5), (0, -10)], width=.5) + piece(R, [(0, -9), (2, -3), (0, 3)], [(0, 3), (-2, -3), (0, -9)], width=.4)
    walls = path("M-17 0V-17H17V0z", B, width=.6) + courses(-17, 17, -17, 0, B, 3, 5) + "".join(turret(x, -17, t, 8, B, S, 3) for x, t in ((-13, -23), (13, -23), (0, -29))) + gate(0, 0, 6, 11, S)
    return arms("G rw", S, 5, "CIDADE DE MONTEMOR-O-NOVO", path("M-4 63C20 47 80 47 104 63V70H-4z", K, width=.5), (walls + group(top, 0, -36), 50, 28, 48), (crescent(R, 65), 16, 17, 19), (star(16, R, k=.62), 82, 18, 25), bars(86, 122, [B, S, B, S, B, S, B], 2.500, 2), (bridge(S, 3, 100, 27, crenels=False), 50, 75, 27))


T["0706"] = montemor_novo


def spray():
    out = "".join(turned(ear(V, 24, 20, None, 6), a) for a in (-26, 26, -1)) + "".join(turned(ear(V, 20, 16, None, 5), a) for a in (-44, 44))
    return out + "".join(turned(blade(26, 1.500, V), a) for a in (-160, -20)) + "".join(path(f"M0 0L{x} 8", line=V, width=1.500) for x in (-4, 0, 4)) + group(bow(R, 1.100), 0, 0)


T["0707"] = lambda: arms("Q yg", S, 4, "VILA DE MORA", (spray(), 50, 58, 106, 92), border=(K, around(bee(G), 18), 22, 26, 56))


def mourao():
    out = path("M-34 0V-22H34V0z" + teeth(-34, 34, -22, 11, 3), G, width=.7) + courses(-34, 34, -22, 0, G)
    out += "".join(turret(x, -22, t, w, G, K, 3, windows=((.55, 5, 9),)) for x, t, w in ((-20, -52, 14), (20, -52, 14), (0, -61, 15)))
    return out + gate(0, 0, 17, 16, K, True)


T["0708"] = lambda: arms("y", B, 4, "MOURÃO", (sun(), 21, 21, 32), (quinas(1, True), 50, 21, 28), (crescent(S, -90), 77, 21, 25), (mourao(), 50, 67, 62))


def little_tower(fill, light, sharp=False):
    out = turret(0, -13, -26, 10, fill, light, 3, False) + path("M-8 0L-6 -13H6L8 0z", fill, width=.6) + path("M-7.500 -13H7.500V-17.500H5V-15.500H2V-17.500H-2V-15.500H-5V-17.500H-7.500z", fill, width=.5)
    return out + gate(0, 0, 6, 8, light) + gate(0, -19, 2.600, 4, light)


T["0709"] = lambda: arms("r", S, 4, "VILA DE PORTEL", (cross_of_malta(R), 50, 54, 46), *[(little_tower(R, B), x, y, 23) for x, y in ((50, 14), (17, 27), (83, 27), (17, 67), (83, 67), (37, 94), (63, 94))])
T["0710"] = lambda: arms("Q ry", B, 4, "REDONDO", *[(bee(G), x + (0 if j % 2 else 10), 6 + 12.500 * j, 11.500) for j in range(7) for x in (0, 20, 40, 60, 80, 100)], rect(-2, 80, 104, 44, K), (tower(R, G, False, windows=1, w=30, tall=56), 50, 47, 66))


def cork_oak(fill, fruit, stem, bark, w=88, h=30):
    r = random.Random(3)
    out = piece(stem, [(-9, 2), (-7, -20), (-11, -48), (-18, -62)], [(-18, -62), (-9, -58), (-1, -40)], [(-1, -40), (4, -56), (3, -66)], [(3, -66), (9, -66), (9, -42), (6, -20), (8, 2)], [(8, 2), (-9, 2)], width=.5)
    out += path("M-7.600 -14L-7.300 -33H6.300L6 -14z", bark, width=.4) + path("M-4 -15L-3.500 -32M1 -15L1 -32", line=ink(bark), width=.4)
    for p, wd in (([(-6, 0), (-16, 4), (-26, 2), (-34, -6), (-39, -13)], 5), ([(-4, 3), (-12, 10), (-24, 9), (-33, 2)], 4), ([(6, 0), (18, 5), (30, 2), (40, -6), (45, -14)], 5), ([(4, 4), (14, 11), (24, 10), (34, 11)], 4), ([(0, 3), (-4, 11), (-1, 16)], 4), ([(3, 3), (6, 12), (12, 15)], 3)):
        out += tube(p, [wd * k for k in (1, .8, .6, .45, .15)][:len(p)], stem, .3)[0]
    out += rect(-w / 2, -84 - 3, w, h, fill, 0)
    out += "".join(turned(blade(7, 2, fill, DARK), r.uniform(20, 150), -w / 2 + 1 + i * (w - 4) / 21 + (j % 2) * 2, -88 + j * (h - 1) / 7) for j in range(8) for i in range(22))
    return out + "".join(group(turned(acorn(fruit, fill), 180), x, y - 72) for x, y in spots(w * .92, h * .8, 13, 8)) + path("M-9 -59L-15 -74M-12 -64L-20 -70M6 -66L8 -78", line=stem, width=2)


T["0711"] = lambda: arms("G yp", S, 5, "MUNICÍPIO DE REGUENGOS DE MONSARAZ", (cork_oak(V, G, K, R), 50, 55, 100, 88), *pair(bunch(), 18, 58, 32))


def vendas_novas():
    oak_ = leafy_tree(S, stem=S, fruit=acorn(V, S), w=84, high=70, leaves=64, long=9, thick=9, kind="oak", dark="#8a9099")
    return arms("G ry", K, 5, "CIDADE DE VENDAS NOVAS", (oak_, 50, 56, 102, 88), path("M46.400 56L45.700 88H55.300L54 56z", R, width=.5) + path("M49 58L48.800 86M52 58L52 86", width=.35), *[(bomb(), x, 70, 38) for x in (17, 83)])


T["0712"] = vendas_novas


def escutcheon(fill, charge="", high=20):
    out = path("M-14 -16H14V4C14 13 7 18 0 18C-7 18 -14 13 -14 4z", fill, width=.7)
    if charge:
        x0, y0, x1, y1 = d.bounds(charge)
        k = min(high / (y1 - y0), 24 / (x1 - x0))
        out += group(charge, -(x0 + x1) / 2 * k, -(y0 + y1) / 2 * k, k)
    return out


T["0713"] = lambda: arms("Q pb", K, 4, "VIANA DO ALENTEJO", *[(hexagram(), 50, y, 31) for y in (21, 94)], (escutcheon(R, lion(G, R), 29), 50, 58, 36), *[(escutcheon(S, cross_pattee(P, False), 23), x, 58, 28) for x in (17, 83)])


def lady_of_vila_vicosa():
    globe = circle(0, 8, 8, B, .7) + tube([(-9, 10), (-3, 7), (3, 11), (8, 8)], [1, 2, 2, 1.500], S, .4)[0]
    stars = "".join(group(star(5, B, r=1.500), 10.500 * math.sin(math.radians(a)), -55 - 10.500 * math.cos(math.radians(a))) for a in range(-100, 101, 25))
    return globe + path("M-10 -8A10 10 0 1 0 10 -8A11 8 0 0 1 -10 -8z", S, width=.6) + robed(S, B, None, hands="together", hair=K) + stars


T["0714"] = lambda: arms("b", G, 4, "CÂMARA MUNICIPAL DE VILA VIÇOSA", *[(group(quina(few=True), 0, 0, 3), x, 19, 23) for x in (17, 83)], (turned(rect(-19, -3.700, 38, 7.400, R, .6), 30) + turned(rect(-19, -3.700, 38, 7.400, R, .6), -30), 50, 18, 24), (lady_of_vila_vicosa(), 50, 73, 84), *[(tower(R, B, False, windows=0, w=26, tall=44), x, 61, 48) for x in (16, 84)])

# ---------------------------------------------------------------- Faro


def heads(y=20, high=30, x=17, white=False):
    king = head_of_king("#e9ecf0") if white else head_of_king(K)
    return (king, x, y, high), (head_of_moor(), 100 - x, y, high)


T["0801"] = lambda: arms("G yr", S, 5, "CIDADE DE ALBUFEIRA", *heads(18, 29, 15), (solid(eagle(K, pose="up")), 50, 18, 34, 50), (castle(R, G, False, w=74, tall=52), 50, 60, 50, 76), *[bar(y, 7, V, 3, 2) for y in (92, 106)])


def ring_of_olive():
    out = path("M-38 6C-40 -14 -30 -26 0 -26C30 -26 40 -14 38 6C36 22 20 28 0 30C-20 28 -36 22 -38 6z", line=K, width=3.200) + path("M-38 6C-40 -14 -30 -26 0 -26C30 -26 40 -14 38 6C36 22 20 28 0 30C-20 28 -36 22 -38 6z", line=V, width=2.200)
    for i in range(30):
        a = math.tau * i / 30
        x, y = 38.500 * abs(math.cos(a)) ** .75 * math.copysign(1, math.cos(a)), 2 + 28 * abs(math.sin(a)) ** .75 * math.copysign(1, math.sin(a))
        t = math.degrees(math.atan2(28 * math.cos(a), -38 * math.sin(a)))
        out += "".join(turned(blade(9, 2, V), t + s * 50, x, y) for s in (-1, 1))
        if i % 3 == 1:
            out += circle(x, y - (3 if y > 0 else -3), 1.600, K, .3)
    return out


T["0802"] = lambda: arms("Q gw", R, 4, "VILA DE ALCOUTIM", *heads(20, 32, 17), (castle(S, K, windows=1, tall=56), 50, 19, 33), (ring_of_olive(), 50, 73, 68, 90), (letters("ALEO", 14), 50, 72, 14))


def aljezur():
    out = path("M-20 0L-15 -36H15L20 0z", R, width=.7) + courses(-18, 18, -36, 0, R, 4, 7) + path("M-19 -36L-17 -30H17L19 -36V-43H14V-39H8.500V-43H3V-39H-3V-43H-8.500V-39H-14V-43H-19z", R, width=.7)
    out += path("M-13 -39.500L-11 -70H11L13 -39.500z", R, width=.7) + courses(-11, 11, -70, -40, R, 4, 7) + path("M-15 -76V-70L-12 -66H12L15 -70V-76H10V-72H5V-76H-5V-72H-10V-76z", R, width=.7)
    return out + gate(0, 0, 13, 29, B, True, R) + gate(0, -39.500, 9, 24, B, True, R) + "".join(piece(B, [(x, y - 4), (x + 1.700, y), (x, y + 2.500), (x - 1.700, y), (x, y - 4)], width=.4) for x, y in ((-12, -20), (12, -20), (-8, -57), (8, -57)))


T["0803"] = lambda: arms("b", S, 4, "VILA DE ALJEZUR", *heads(23, 36, 18), path("M-4 75C20 80 40 71 60 76C80 80 90 74 104 76V122H-4z", K, width=.5), (aljezur(), 50, 43, 76), *[path(ripple(y, 3.500, 1.500) + ripple(y + 6, 3.500, 1.500, start=False, back=True) + "z", c, width=.4) for y, c in ((86, S), (92, V), (98, S))])
T["0804"] = lambda: arms("Q rk", G, 4, "VILA DE CASTRO MARIM", *heads(19, 32, 16), (turned(key(K, S), 62, -14, -8) + turned(M(key(K, S)), -62, 14, -8), 50, 14, 24, 46), *[(c, x, 54, 24) for c, x in ((cross_pattee(), 17), (cross_of_christ(), 84))], ground(76, V, light=DARK), (castle(R, G, windows=1, w=44, tall=58), 50, 56, 54), bars(87, 122, [S, B, S, B], 3, 1.500))


def almond():
    out = trunk(34, 5, G, True, 3, 14, 2)
    r = random.Random(5)
    lines = [([(0, -20), (0, -50), (0, -84)], 4), ([(0, -26), (-18, -38), (-38, -44)], 3), ([(0, -26), (18, -38), (38, -44)], 3), ([(0, -38), (-14, -52), (-26, -62)], 2.500), ([(0, -38), (14, -52), (26, -62)], 2.500), ([(0, -52), (-10, -64), (-16, -76)], 2), ([(0, -52), (10, -64), (16, -76)], 2), ([(-16, -36), (-28, -32)], 1.600), ([(16, -36), (28, -32)], 1.600)]
    out += "".join(tube(p, [w * (1, .7, .3)[i] for i in range(len(p))], G, .4)[0] for p, w in lines)
    places = []
    for p, w in lines:
        q = fig.soft(p, 4)
        places += [(x + r.uniform(-4, 4), y + r.uniform(-4, 4)) for x, y in q[3:]]
    keep_ = []
    for x, y in places + [(r.uniform(-36, 36), r.uniform(-74, -36)) for _ in range(90)]:
        if (x / 41) ** 2 + ((y + 54) / 33) ** 2 < 1 and y < -30 and all(math.hypot(x - u, y - v) > 6.600 for u, v in keep_):
            keep_.append((x, y))
    out += "".join(turned(blade(6, 1.600, G), r.uniform(0, 360), x, y) for x, y in keep_ for _ in range(2))
    return out + "".join(group(flower(S, G, .8, 17 * i), x, y) for i, (x, y) in enumerate(keep_)) + group(flower(S, G, .8), 0, -87)


T["0806"] = lambda: arms("G yk", B, 5, "LAGOA", (almond(), 50, 57, 92, 84), *heads(20, 30, 15))


def lagos():
    out = path("M-4 88V47H104V88z", G, width=.7) + courses(-4, 104, 47, 88, G, 6, 11, avoid=((34, 58, 66, 90),))
    out += path("M35 52V42H39.500V46H45V42H49V46H51V42H55V46H60.500V42H65V52z", G, width=.6)
    for x in (21, 79):
        out += path(f"M{x - 14.500} 88V13H{x - 9}V18H{x - 3}V13H{x + 3}V18H{x + 9}V13H{x + 14.500}V88z", G, width=.7) + courses(x - 14, x + 14, 20, 88, G, 6, 10, avoid=((x - 4, 26, x + 4, 40), (x - 4, 58, x + 4, 72))) + gate(x, 38, 7.500, 11, K) + gate(x, 70, 7.500, 11, K)
    return out + gate(50, 90, 20, 30, K, True, G)


T["0807"] = lambda: arms("X yb", B, 5, "LAGOS", lagos(), (arms_of_old(G, R, True), 50, 22, 32), bars(90, 122, [V, S, V, S, V, S], 2.500, 2))
T["0808"] = lambda: arms("G wp", K, 5, "MUNICÍPIO DE LOULÉ", *heads(25, 30, 16, True), (tree(V, G, V, False, w=33, h=22, high=16, thick=4), 50, 21, 34), (castle(S, P, windows=1, w=66, tall=68), 50, 67, 66), (santiago(R, blade=44), 50, 62, 36))
T["0809"] = lambda: arms("Q gw", V, 4, "VILA DE MONCHIQUE", *heads(25, 31, 17), (basin(), 50, 61, 90))


def olhao():
    broken = "".join(circle(x, y, 1.700, "none", 1) for x, y in ((0, 0), (3, .6), (6, 0)))
    return arms("y", V, 5, "CIDADE DE OLHÃO DA RESTAURAÇÃO", (lion(G, R), 51, 17, 31), (broken, 38, 8, 3.500), (broken, 39, 22, 3.500), path(ripple(81, 3, 2) + ripple(91, 3, 2, start=False, back=True) + "z", S, width=.5), path(ripple(101, 3, 2) + ripple(110, 3, 2, start=False, back=True) + "z", S, width=.5), (lateen(), 50, 51, 61, 84))


T["0810"] = olhao


def portimao():
    out = path("M-19 0L-14 -56H14L19 0z", S, width=.7) + strokes([(-10, 0), (-8, -56)], [(10, 0), (8, -56)], width=.45)
    out += path("M-14 -56L-19 -63V-74H-14V-70H-9V-74H-4V-70H4V-74H9V-70H14V-74H19V-63L14 -56z", S, width=.7) + strokes([(-19, -63), (19, -63)], [(-8, -63), (-8, -70)], [(8, -63), (8, -70)], width=.45)
    return out + gate(0, 0, 13, 17, V) + gate(0, -24, 7, 10, V) + gate(0, -42, 5, 7, V)


T["0811"] = lambda: arms("G gw", R, 5, "CIDADE DE PORTIMÃO", *heads(22, 32, 16), (portimao(), 50, 38, 68), crags([(-2, 80), (8, 70), (18, 72), (26, 56), (36, 68), (46, 64), (56, 70), (66, 64), (74, 58), (84, 66), (92, 74), (102, 80)], K, S, 8, 26, 1.500, 1.050, 92), path(ripple(80, 4, 1.500) + "V122H0z", S, width=.5), path(ripple(89, 4, 1.500) + ripple(102, 4, 1.500, start=False, back=True) + "z", V, width=.5), (trout(S), 50, 98, 9), path("M34 114C44 109 56 109 66 114V122H34z", K, width=.3))
T["0812"] = lambda: arms("Q gk", S, 4, "VILA DE S. BRÁS DE ALPORTEL", *heads(20, 31, 16), crags([(-2, 86), (10, 74), (20, 60), (34, 50), (44, 62), (56, 62), (66, 52), (78, 60), (88, 66), (102, 72)], G, K, 11, 26, 2, 1.200), (trunk(40, 7, K, False, 3, 16) + group(crown_of_leaves(50, 34, V, DARK, 3, 11, 20), 0, -44) + "".join(group(turned(acorn(G, V, 1.200), 150), x, y - 44) for x, y in spots(42, 28, 17, 5)), 50, 37, 68), path(ripple(83, 4, 1.500) + "V122H0z", S, width=.5), path(ripple(91, 4, 1.500) + ripple(101, 4, 1.500, start=False, back=True) + "z", V, width=.5), path("M30 118C38 106 62 106 72 118z", K, width=.4) + path("M42 112L50 109L48 115zM54 110L60 113L56 116z", G, width=0))
T["0813"] = lambda: arms("r", S, 5, "CIDADE DE SILVES", *[(turned(besants(11), a), x, y, h, w) for a, x, y, h, w in ((0, 50, 21, 35, 40), (0, 50, 58, 35, 40), (0, 50, 96, 35, 40), (-90, 18, 58, 40, 35), (90, 82, 58, 40, 35))], (head_of_king(K), 18, 23, 32), (head_of_moor(), 82, 23, 32), (head_of_moor(), 20, 91, 31), (head_of_king(K), 80, 91, 31))


def tavira():
    out = path("M16 60V36H84V60z" + teeth(16, 84, 36, 10, 4), R, width=.7) + courses(16, 84, 36, 42, R, 3, 5) + "".join(gate(x, 62, 6.500, 19, S, False, R) for x in (26, 34, 42, 50, 58, 66, 74))
    return out + "".join(turret(x, 62, 14, 14, R, K, 3, windows=((.4, 4, 5), (.62, 4, 5))) for x in (11, 89))


T["0814"] = lambda: arms("G kw", S, 5, "CIDADE DE TAVIRA", tavira(), (head_of_king(K), 31, 16, 26), (head_of_moor(), 69, 16, 27), (santiago(R, blade=40), 50, 15, 26), bars(61, 122, [B, S, B, S, V, S, V, S, V], 2, 3), (lateen(K, 2, S, False).replace("stroke-width=\"0.450\"", f"stroke-width=\"0.450\""), 56, 82, 46, 62))
T["0815"] = lambda: arms("g", G, 4, "VILA DO BISPO", *heads(20, 31, 14), (dragon(held=group(cross_of_christ(), 0, 0, 1)), 51, 61, 98))


def vila_real():
    boat_ = piece(R, [(-36, -14), (-24, -7), (0, -5), (20, -7), (32, -11)], [(32, -11), (30, 0), (26, 8)], [(26, 8), (0, 9), (-26, 7)], [(-26, 7), (-33, -2), (-36, -14)], width=.7) + path("M28 -10H36M32 -16V-9", line=R, width=2) + strokes([(-33, -7), (-20, -1.500), (4, 0), (31, -4)], [(-31, -2), (-18, 3), (6, 4), (29, 1)], width=.45)
    sail = piece(S, [(-28, -10), (-8, -42), (18, -62)], [(18, -62), (12, -44), (13, -26), (20, -8)], [(20, -8), (6, -14), (-10, -14), (-28, -10)], width=.7) + strokes([(10, -56), (4, -38), (6, -14)], [(14, -58), (8, -40), (11, -12)], width=.4) + path("M-30 -8L-6 -60L20 -64M-10 -6L-5 -52M-5 -52L-22 -10M-5 -52L-28 -12", line=K, width=.5) + path("M-10 -5L-6 -16", line=K, width=2)
    fishes = "".join(group(tint(trout(K)), x, y, .75) for x, y in ((36, 92), (58, 90), (78, 95), (46, 102), (66, 103), (52, 113)))
    net_ = "".join(cord(p, 1.500, "#e0b030") for p in [[(22 + i * 9.500, 77), (28 + i * 8, 90), (22 + i * 9, 102), (32 + i * 7, 116)] for i in range(8)] + [[(28 + i * 9, 77), (22 + i * 9, 90), (30 + i * 8, 102), (28 + i * 7, 116)] for i in range(8)])
    return arms("G wr", V, 5, "VILA REAL DE SANTO ANTÓNIO", *heads(24, 36, 17), bars(75, 122, [S, V, S, V, S], 3.500, 2), fishes, (sail + boat_, 52, 48, 66), net_)


T["0816"] = vila_real

# ---------------------------------------------------------------- Guarda


def three_gates(fill, light, h=54, windows=((.4, 5, 9),), mid=((.38, 5, 9), (.75, 5, 9))):
    """A castle with three towers whose feet each have a gate. 68 wide."""
    out = path("M-34 0V-18H34V0z", fill, width=.7) + courses(-34, 34, -18, 0, fill, avoid=((-29, -14, -17, 0), (-7, -16, 7, 0), (17, -14, 29, 0)))
    out += path("M-16 -18V-30H16V-18z" + teeth(-16, -9, -30, 2, 3) + teeth(9, 16, -30, 2, 3), fill, width=.6)
    out += "".join(turret(x, -18, t, w, fill, light, 3, windows=ws) for x, t, w, ws in ((-24, -42, 14, windows), (24, -42, 14, windows), (0, -h, 18, mid)))
    return out + "".join(gate(x, 0, w, g, light) for x, w, g in ((-24, 9, 12), (24, 9, 12), (0, 12, 15)))


T["0901"] = lambda: arms("Q wk", B, 4, "VILA DE AGUIAR DA BEIRA", (three_gates(S, K), 50, 70, 60), (eagle(S, R, R, pose="wide"), 50, 20, 38, 84))


def almeida():
    out = path("M-14 -40H14V-46H-14z", R)
    out = path("M-22 0V-42H22V0z" + teeth(-24, 24, -42, 7, 4, True), R, width=.7) + courses(-22, 22, -42, 0, R, 4, 7, avoid=((-7, -26, 7, 0),))
    out += turret(0, -40, -70, 20, R, G, 4, windows=((.4, 2.600, 10, (-.2, .2)),), sharp=True)
    out += "".join(turret(x, 0, -56, 12, R, G, 3, windows=((.72, 2.200, 8), (.48, 2.200, 8)), sharp=True) for x in (-28, 28))
    return out + gate(0, 0, 11, 25, B, True, R) + path("".join(f"M{x} {y}h.1" for x in (-3.500, 0, 3.500) for y in (-3, -7, -14, -18)), line=S, width=1.100, more=' stroke-linecap="round"') + path("M-3.500 -10.500H3M-3 -10.500v2", line=S, width=1.200)


T["0902"] = lambda: arms("r", G, 4, "ALMEIDA", (almeida(), 50, 50, 88))


def celorico():
    out = path("M-36 0V-20H36V0z" + teeth(-36, 36, -20, 13, 2.500), G, width=.7) + courses(-36, 36, -20, 0, G)
    out += "".join(turret(x, -20, -36, 16, G, R, 4, windows=((.4, 4.500, 9),)) for x in (-24, 24))
    return out + "".join(gate(x, 0, 8, 10, R) for x in (-24, 0, 24))


T["0903"] = lambda: arms("Q yr", K, 4, "VILA DE CELORICO DA BEIRA", *[(star(8, S), x, y, 13) for x in (11, 89) for y in (9, 28)], (crescent(S, -90), 56, 18, 17), (star(8, S), 50, 18, 13), (celorico(), 50, 80, 38), (eagle("#a5672f", G, G, pose="wide"), 50, 56, 40, 84), (trout(S), 50, 73, 7, 20))
T["0904"] = lambda: arms("r", S, 4, "VILA DE FIGUEIRA DE CASTELO RODRIGO", (lion(R, R), 53, 57, 62), *around(turned(vine_leaf(V), 180), 19))
T["0905"] = lambda: arms("Q yg", S, 4, "VILA DE FORNOS DE ALGODRES", (bunch(leaves=3), 50, 48, 66), *pair(cob(n=6), 16, 25, 42), *pair(cob(n=6), 17, 78, 42))


def gouveia():
    wheels = "".join(circle(0, 0, 0, S, 0) for _ in ())
    one = f'<g transform="scale(.52 1)">{group(circle(0, 0, 15, "none", 5) + circle(0, 0, 15, "none", 3.800, P), 7, 0)}{mill(S, 8, 4)}</g>'
    return arms("G pw", K, 4, "CIDADE DE GOUVEIA", *[(bunch(P, S), x, 18, 33) for x in (17, 83)], (star(5, S), 50, 23, 30), *[path(ripple(y, 5, 1.500) + ripple(y + h, 5, 1.500, start=False, back=True) + "z", c, width=.5) for y, h, c in ((79, 24, S), (87, 8, B))], *[(one, x, 66, 44) for x in (17, 50, 83)])


T["0906"] = gouveia


def guarda():
    out = "".join(turret(x, -48, t, 15, R, S, 4, windows=((.45, 2.600, 5, (-.18, .18)),) if x else ()) for x, t in ((-18, -72), (18, -72), (0, -78)))
    out += path("M-36 0V-6H-34L-26 -44H26L34 -6H36V0z", R, width=.7) + courses(-26, 26, -44, 0, R, 3.500, 7) + path("M-28 -44H28V-51H-28z" + teeth(-28, 28, -51, 9, 3, True), R, width=.7)
    out += "".join(path(f"M{a} -44H{a + 5 * (1 if a > 0 else -1)}L{b + 7 * (1 if a > 0 else -1)} 6H{b}z", R, width=.6) for a, b in ((-20, -27), (20, 27), (-8, -13), (8, 13)))
    return out + gate(0, 2, 13, 14, S, True) + path("M-4 1V-8M-1.500 1V-11M1.500 1V-11M4 1V-8M-6 -1H6M-6 -4H6M-5 -7H5", width=.6) + group(quinas(1, True), 0, -62, .5)


T["0907"] = lambda: arms("G wr", G, 5, "CIDADE DA GUARDA", (guarda(), 50, 54, 88))


def manteigas():
    hills = path("M-4 80C8 72 14 50 26 49C34 50 34 62 38 60C42 48 46 40 52 40C60 42 64 60 70 58C76 48 80 47 86 52C92 60 96 72 104 76V122H-4z", G, width=.8)
    dark = path("M12 62C18 52 22 50 27 51C33 53 33 62 36 64L26 74C26 64 26 58 22 57C18 57 14 66 8 72zM42 52C46 42 52 40 56 44C62 52 64 62 70 72L62 74C58 64 56 56 52 52C48 50 44 56 40 62zM74 54C82 46 88 52 92 60C94 66 98 70 100 76L92 72C88 64 86 56 80 56C76 56 74 60 72 60zM40 74L48 62L46 76zM10 98C24 94 40 98 44 104C36 112 30 106 24 112C16 108 20 102 10 98zM54 100L64 98L58 118L48 120zM70 98C80 96 90 94 98 96L84 106L76 104L72 116L66 110z", K, width=0)
    return arms("Q yk", B, 4, "VILA DE MANTEIGAS", hills, dark, *[path(ripple(y, 3.500, 1.500) + ripple(y + 9, 3.500, 1.500, start=False, back=True) + "z", c, width=.45) for y, c in ((71, B), (80, S), (89, B))], (star(5, S), 50, 18, 25), *[(mill(G, 10, turn=.62), x, 27, 33) for x in (17, 83)])


T["0908"] = manteigas


def grass(fill=V, n=7, seed=1):
    r = random.Random(seed)
    return "".join(turned(blade(r.uniform(9, 15), 1, fill), -90 + (i - n // 2) * 22 + r.uniform(-6, 6)) for i in range(n))


T["0909"] = lambda: arms("G gw", S, 5, "MUNICÍPIO DE MÊDA", rect(-2, 81, 104, 42, K, .6), *[(grass(V, 9, i), x, y, h) for i, (x, y, h) in enumerate(((13, 76, 14), (84, 74, 16), (32, 95, 11), (69, 101, 11), (90, 88, 9), (46, 108, 8), (16, 88, 9)))], (haystack(), 50, 52, 90))


def pine_cones():
    out = path("M10 -12C2 -10 -6 -8 -12 0", line=G, width=1.600) + "".join(turned(blade(13, .7, G), a, x, y) for x, y in ((8, -12), (2, -10), (-4, -7)) for a in range(-160, 40, 22))
    return out + "".join(turned(cone(G, 3), a, x, y) for x, y, a in ((-12, 9, 25), (-3, 8, 5), (6, 5, -12)))


def pinhel():
    return three_gates(G, B, 54, ((.35, 4.500, 9), (.8, 4.500, 9)), ((.28, 5, 13),)) + group(quina(few=True), 0, -48, 1.900)


T["0910"] = lambda: arms("G by", K, 5, "CIDADE DE PINHEL", (pinhel(), 50, 69, 66), *pair(pine_cones(), 19, 31, 30), (eagle("#a5672f", G, G, pose="wide"), 50, 15, 36, 90))
T["0911"] = lambda: arms("G wg", R, 5, "SABUGAL", (turned(key(G), 48) + turned(M(key(G)), -48), 50, 18, 26), (castle(S, S, w=56, tall=64), 50, 55, 52), *[(path("M-2 0L-1 -24H1L2 0z", V, width=.4) + piece(V, [(0, -20), (-7, -24), (-9, -36), (-6, -48), (2, -52), (8, -46), (9, -34), (6, -23), (0, -20)], width=.6) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="1.300" ry=".9" fill="{S}" stroke="{K}" stroke-width=".25"/>' for x, y in ((-4, -44), (1, -47), (4, -41), (-2, -38), (-6, -36), (5, -34), (1, -32), (-4, -30), (4, -27), (-1, -26))), x, 57, 50) for x in (15, 85)], bars(87, 122, [S, B, S], 3.500, 1.500))


def seia():
    out = path("M-22 0C-18 -12 -18 -24 -17 -40H17C18 -24 18 -12 22 0C10 3 -10 3 -22 0z", R, width=.7) + path("M-21 -40H21V-47H17V-44.500H12V-47H7.500V-44.500H-7.500V-47H-12V-44.500H-17V-47H-21z", R, width=.7)
    out += path("M-12.500 -45V-70H12.500V-45z", R, width=.7) + path("M-16 -70C-18 -72 -17 -74.500 -15 -75H15C17 -74.500 18 -72 16 -70zM-14 -75V-79H-10V-76.500H-6V-79H-2V-76.500H2V-79H6V-76.500H10V-79H14V-75z", R, width=.7)
    return out + "".join(path(f"M{x - 2} {y}h4v7h-4z", K, width=.4) for x, y in ((-7, -67), (7, -67), (-10, -37), (10, -37))) + gate(0, -45, 7, 9, K, False, R) + gate(0, 1, 10, 18, K, False, R)


T["0912"] = lambda: arms("G yb", G, 5, "SEIA", (seia(), 50, 65, 80), (star(6, B), 50, 12, 17), *pair(oak_plant(), 17, 56, 104))


def trancoso():
    out = path("M-37 0V-22H37V0z" + teeth(-37, 37, -22, 13, 2.500), S, width=.7) + courses(-37, 37, -22, 0, S, avoid=((-7, -18, 7, 0),))
    out += "".join(turret(x, -24, -42, 18, S, K, 4, windows=((.4, 1.400, 6),)) for x in (-25, 25)) + turret(0, -24, -52, 19, S, K, 4) + "".join(path(f"M{x - .8} -15h1.600v7h-1.600z", K, width=0) for x in (-24, 24))
    return out + gate(0, 0, 13, 17, K, True, S) + group(quinas(1, True), 0, -36, .72)


T["0913"] = lambda: arms("G gw", V, 5, "TRANCOSO", (trancoso(), 50, 71, 60), crags([(-2, 104), (10, 96), (26, 90), (38, 94), (50, 92), (62, 88), (74, 91), (88, 95), (102, 100)], "#3a0c08", G, 6, 14, 1.500, 1.200), (eagle(G, pose="down", legs=None), 50, 25, 34, 46), (star(5, G), 15, 17, 25), folds="winged")


def foz_coa():
    wood = trunk(46, 5, V, False, 4, 22, 3) + "".join(turned(blade(8, 2, V), a, x, y) for i, (x, y) in enumerate(spots(68, 40, 46, 4)) for a, x, y in ((i * 53 % 360, x, y - 56), ((i * 53 + 120) % 360, x, y - 56)))
    blooms = "".join(group(flower(S, K, .95, i * 21), x, y - 56) for i, (x, y) in enumerate(spots(62, 38, 17, 9)))
    bird = eagle("#a5672f", G, G, pose="wide")
    return arms("G gw", K, 5, "VILA NOVA DE FOZ CÔA", *pair(knot_of_rope(), 17, 19, 28), (wood + blooms, 50, 43, 80), path("M48 92C49 80 49 74 48 66H53C52 76 53 84 60 94z", V, width=.4), crags([(-2, 92), (8, 82), (16, 76), (24, 74), (32, 82), (42, 84), (50, 92), (60, 80), (68, 82), (78, 74), (88, 78), (96, 84), (102, 90)], S, K, 5, 20, 1.500, .7), *pair(bird, 25, 54, 22, True), *pair(horn(G, R), 26, 65, 9), *[path(ripple(y, 3.500, 1.500) + ripple(y + h, 3.500, 1.500, start=False, back=True) + "z", c, width=.45) for y, h, c in ((90, 40, V), (90, 18, S), (96, 6, B))])


T["0914"] = foz_coa

# ---------------------------------------------------------------- Leiria


def alcobaca():
    out = path("M-15 0V-19H-12L-9 -25H9L12 -19H15V0z", G, width=.6) + path("M-9 -25H9V-44H-9z", G, width=.6) + path("M-11.500 -44H11.500V-52H8V-49H4.500V-52H1.500V-49H-1.500V-52H-4.500V-49H-8V-52H-11.500zM-11.500 -46H11.500", G, width=.6)
    return out + "".join(slot(x, y, 1.800, 4, K) for x, y in ((-5, -36), (5, -36), (-10, -11), (10, -11))) + gate(0, 0, 9, 12, K)


T["1001"] = lambda: arms("G yb", R, 5, "|ALCOBAÇA|", chief(B, 24), *[(lis(), x, 12, 20) for x in (18, 50, 82)], (alcobaca(), 50, 52, 50), *[(crescent(G), x, 40, 22) for x in (18, 82)], bars(74, 122, [S, B, S, B, S], 3, 2), collar=True)


def olive_tree(fill=V, dark=K):
    return trunk(34, 5, fill, True, 4, 20, 2) + path("M-24 -34C-22 -44 -8 -50 4 -50C18 -50 26 -42 25 -34C22 -24 12 -26 6 -24C0 -28 -6 -22 -12 -25C-18 -24 -24 -28 -24 -34z", dark, width=.5) + path("M-20 -35C-20 -42 -10 -45 -4 -43C2 -49 14 -46 14 -42C20 -42 23 -36 20 -33C14 -36 10 -30 6 -34C2 -30 -4 -36 -8 -32C-12 -34 -16 -30 -20 -35z", fill, width=0) + path("M-14 -40L-10 -36M-4 -44L-2 -38M6 -44L8 -38M14 -40L16 -36", line=dark, width=1)


T["1002"] = lambda: arms("Q yg", S, 4, "VILA DE ALVAIÁZERE", (olive_tree(), 50, 58, 66), *[(clover(V), x, y, 16) for x, y in ((11, 11), (37, 11), (64, 11), (89, 11), (11, 37), (89, 37), (11, 64), (89, 64), (18, 88), (82, 88), (39, 104), (62, 104))])
T["1003"] = lambda: arms("Q wp", K, 4, "VILA DE ANSIÃO", (circle(0, 0, 19, "none", 5) + circle(0, 0, 19, "none", 3.800, G), 50, 53, 44), *[(pomegranate(S, P, V), x, y, 36) for x, y in ((21, 21), (79, 21), (21, 80), (79, 80))])


def batalha():
    cross = plain_cross(R, broad=33, y=51.500)
    avis = cross_fleury(V, long=13, slim=1.500)
    lady = robed(B, S, S, child=True, crown=G, nimbus=G, hair=K)
    return arms("r", S, 4, "VILA DA BATALHA", cross, *[(tint(avis, green=c) if c == V else cross_fleury(c, long=13, slim=1.500), x, y, 26) for x, y, c in ((16.500, 18, V), (83.500, 18, R), (17.500, 85, R), (82.500, 85, V))], (lady, 50, 48, 58))


T["1004"] = batalha
T["1005"] = lambda: arms("p", S, 4, "VILA DE BOMBARRAL", (bunch(), 23, 32, 50), (M(bunch()), 78, 32, 50), (bunch(), 51, 78, 50))


def castanheira():
    big = leafy_tree(V, stem="#8a4f24", w=72, high=76, leaves=52, long=10, thick=4.500, kind="chestnut")
    nuts = "".join(group(burr("#8a4f24", None, .42), x, y) for x, y in ((-26, -46), (-14, -60), (0, -66), (14, -60), (26, -46), (-8, -48), (10, -47)))
    folds = path("M4 82C16 80 30 82 36 85C28 88 12 88 4 86zM60 82C74 80 90 80 98 82C90 87 70 87 60 85zM46 86L54 84L52 87zM24 108C36 104 48 108 56 106C50 112 34 114 24 112zM58 114C66 108 78 108 84 106C76 114 68 118 58 118z", K, width=0)
    return arms("g", S, 4, "VILA DE CASTANHEIRA DE PERA", rect(-2, 79, 104, 44, V, .6), folds, (big + nuts, 50, 43, 74), *[(mill(R, 10, turn=.7), x, 58, 31) for x in (19, 81)], path(ripple(89, 3, 1.500) + ripple(103, 3, 1.500, start=False, back=True) + "z", S, width=.5), path(ripple(92.500, 3, 1.500) + ripple(99.500, 3, 1.500, start=False, back=True) + "z", B, width=.5))


T["1007"] = castanheira


def full_bunch():
    out = "".join(turned(group(vine_leaf(V), 0, 0, 1.300), a, x, y) for a, x, y in ((-100, -8, -6), (100, 8, -6), (-60, -9, 4), (60, 9, 4), (-150, -5, -8), (150, 5, -8), (-20, -5, 10), (20, 5, 10), (0, 0, -8), (180, 0, 10)))
    return out + path("M-14 2C-22 -2 -24 6 -18 6M14 0C24 -4 26 6 19 6M0 -18C-6 -28 -10 -20 -5 -19M0 -18C8 -28 12 -18 6 -18", line=V, width=.8) + bunch(S, V, 0, V, False)


T["1008"] = lambda: arms("Q wg", G, 4, "VILA DE FIGUEIRÓ DOS VINHOS", (full_bunch(), 50, 55, 62), *[(turned(vine_leaf(V), 180), x, y, 30) for x, y in ((18, 21), (82, 21), (19, 81), (81, 81))])


def leiria():
    small = path("M-1.500 0V-32H1.500V0z", K, width=.3) + circle(0, -36, 9.500, K, .4) + "".join(circle(x, y - 36, 1.100, V if i % 4 else G, 0) for i, (x, y) in enumerate(spots(17, 17, 60, 3)))
    return arms("G wr", G, 5, "CIDADE DE LEIRIA", (castle(R, S, windows=1, w=58, tall=70), 50, 41, 68), rect(-2, 75, 104, 50, V, .6), path("M12 79h14M30 81h20M62 78h18M80 81h12M20 84h10M44 112h16M36 108h10", line=DARK, width=.6), *[(small, x, 54, 44) for x in (12, 88)], (fig.raven(), 12, 28, 11), (M(fig.raven()), 88, 28, 11), *[(star(8, R, k=.6), x, 12, 17) for x in (29, 71)], path(ripple(87, 3, 1.500) + ripple(104, 3, 1.500, start=False, back=True) + "z", S, width=.5), path(ripple(91.500, 3, 1.500) + ripple(99.500, 3, 1.500, start=False, back=True) + "z", B, width=.5))


T["1009"] = leiria


def fan(fill=G):
    """The old kind of shell: a fan of ribs that go down. 26 wide, 28 high."""
    out = path("M-13 -13L13 -13L5 -6L13 8L9 12L4 14L0 15L-4 14L-9 12L-13 8L-5 -6z", fill, width=.6) + path("M-13 -13C-6 -10 6 -10 13 -13M-5 -6L-9 12M-3 -7L-4 14M0 -8V15M3 -7L4 14M5 -6L9 12M-10 -11L-4 -6M10 -11L4 -6", width=.5)
    return out


T["1010"] = lambda: arms("G yk", R, 5, "MARINHA GRANDE", dunes(80), (pine_flat(S, V, w=92, h=30, high=66, n=17).replace(DARK, "#aeb3bd"), 50, 47, 88, 92), *[(fan(), x, 52, 28) for x in (25, 75)])


def nazare():
    lamp = path("M-15 0L-10 -36H10L15 0z", S, width=.7) + path("M-13 -36L-10 -33H10L13 -36V-41H9.500V-38.500H6V-41H2.500V-38.500H-2.500V-41H-6V-38.500H-9.500V-41H-13z", S, width=.6)
    lamp += path("M-8 -40A8 8.500 0 0 1 8 -40z", S, width=.6) + path("M0 -48V-61M-5 -56H5", line=K, width=2.400) + path("M0 -48V-61M-5 -56H5", line=S, width=1.300) + gate(0, 0, 9, 14, R, False, S) + slot(-4, -28, 2.500, 7, R) + slot(4, -28, 2.500, 7, R)
    fish_ = tube([(-6, 4), (-14, 0), (-26, -8), (-31, -24), (-25, -40), (-14, -47)], [12, 12, 11, 9.500, 6.500, 3.500], G, .6)[0]
    fish_ += "".join(path(f"M{f(-28.500 - 6 * math.sin(math.pi * (i + 1) / 9))} {f(-2 - 5.200 * i)}l-3.500 -1.500l3 -3z", G, width=.45) for i in range(1, 8))
    fish_ += piece(G, [(-16, -45), (-17, -54), (-11, -57)], [(-11, -57), (-12, -51), (-5, -53)], [(-5, -53), (-9, -47), (-5, -42)], [(-5, -42), (-12, -42), (-16, -45)], width=.5)
    fish_ += piece(G, [(-16, 4), (-14, -6), (-4, -7), (2, -1), (-1, 3)], [(-1, 3), (-5, 1), (-6, 5), (0, 8)], [(0, 8), (-6, 11), (-14, 10), (-16, 4)], width=.6) + circle(-7, -2, 1.200, WHITE, .5) + piece(G, [(-18, 6), (-26, 8), (-28, 14)], [(-28, 14), (-22, 12), (-19, 15)], [(-19, 15), (-15, 11), (-18, 6)], width=.5) + strokes([(-12, -4), (-10, 1), (-13, 6)], [(-20, -10), (-24, -4)], [(-26, -20), (-29, -16)])
    hill_ = path("M26 82C32 72 42 70 50 70C60 70 68 73 74 82C66 90 34 90 26 82z", "#8a4f24", width=.6) + path("M30 82C36 76 40 78 42 72L46 72C44 78 38 80 36 86zM48 88L54 78L52 72L58 72L58 80L54 88zM62 86L66 78L62 74L68 76L70 82z", K, width=0) + path("M42 76L48 74L44 80zM58 84L63 79L61 75zM36 80L39 77L38 82z", V, width=0)
    waves = path("M-2 92C10 88 20 94 30 90C40 86 60 86 70 90C80 94 90 88 102 92V98C90 95 80 101 70 97C60 93 40 93 30 97C20 101 10 95 -2 98z", S, width=.4) + path("M4 106C20 102 34 106 50 104C66 106 80 102 96 106V111C80 107 66 111 50 109C34 111 20 107 4 111z", S, width=.4)
    return arms("Q yr", V, 4, "NAZARÉ", waves, hill_, (lamp, 50, 40, 68), (fish_, 27, 69, 72), (M(fish_), 73, 69, 72), path("M34 118C44 108 60 108 68 118z", "#8a4f24", width=.4))


T["1011"] = nazare
T["1012"] = lambda: arms("Q yb", R, 4, "VILA DE ÓBIDOS", (tint(montemor(), black=K).replace(f'fill="{K}" stroke="{K}" stroke-width=".700"', f'fill="{B}" stroke="{K}" stroke-width=".700"'), 50, 42, 76), crags([(-2, 88), (8, 80), (18, 73), (28, 78), (38, 74), (50, 72), (60, 76), (72, 74), (82, 80), (92, 76), (102, 86)], V, K, 12, 24, 1.500, 1.200), *[(crescent(S), x, 11, 14) for x in (23, 77)])


def pedrogao():
    stones = crags([(-2, 100), (12, 95), (22, 90), (32, 80), (42, 76), (50, 82), (58, 90), (70, 82), (78, 86), (90, 92), (102, 98)], S, K, 7, 22, 1.500, 1)
    return arms("Q wk", B, 4, "PEDRÓGÃO GRANDE", stones, path(ripple(92, 3, 1.500) + ripple(101, 3, 1.500, start=False, back=True) + "z", B, width=.5), (sun(n=16), 48, 11, 17), (eagle(S, S, S, pose="up"), 50, 47, 84, 96))


T["1013"] = pedrogao


def peniche():
    peter = robed(R, B, nimbus=G, hair="#e9ecf0", beard="#e9ecf0", bust=True, man=True)
    paul = robed(R, B, nimbus=G, hair=K, beard=K, bust=True, man=True)
    ship_ = path("M-6 -8V-66M12 -8V-56M26 -14V-44", line=K, width=1.700) + strokes(*[[(-6, -64), (x, -8)] for x in (-22, -16, 4, 8)], *[[(12, -54), (x, -10)] for x in (4, 20, 24)], [(-6, -60), (-36, -16)], [(26, -44), (38, -20)], line=K, width=.45)
    ship_ += piece(R, [(-28, -34), (-14, -44), (2, -54), (12, -53)], [(12, -53), (4, -46), (3, -34), (8, -24), (14, -16)], [(14, -16), (4, -16), (-8, -22)], [(-8, -22), (-4, -34), (-10, -36), (-28, -34)], width=.6) + strokes([(-4, -48), (-1, -34), (4, -20)], [(4, -51), (1, -36), (8, -20)])
    ship_ += piece(R, [(10, -38), (20, -44), (30, -58), (33, -60)], [(33, -60), (28, -46), (18, -36), (10, -38)], width=.5) + piece(R, [(20, -30), (32, -36), (40, -46)], [(40, -46), (36, -34), (26, -27), (20, -30)], width=.5) + piece(R, [(-32, -36), (-24, -30), (-12, -24)], [(-12, -24), (-20, -24), (-28, -30), (-32, -36)], width=.5) + path("M-6 -66C-10 -64 -10 -70 -15 -67L-14 -62C-10 -64 -10 -60 -6 -61z", R, width=.4)
    ship_ += piece(K, [(-32, -14), (-20, -9), (0, -7), (14, -8), (16, -14), (34, -15)], [(34, -15), (31, -4), (28, 3)], [(28, 3), (4, 5), (-18, 1), (-26, -5), (-32, -14)], width=.5) + strokes([(-28, -9), (-12, -5), (10, -4), (31, -8)], [(-24, -5), (-8, -1), (12, 0), (30, -3)], [(17, -11), (32, -12)], line=S, width=.6) + path("M-4 1H4", line=S, width=1.500)
    k = 1.450
    return arms("G rk", S, 5, "CIDADE DE PENICHE", bars(84, 122, [V, S, V, S, V, S, V], 3, 3), (ship_, 53, 45, 82), (peter, 31, 63, 24), (paul, 74, 62, 24), (turned(key(G), 20), 23, 66, 13), (sword(G), 67, 58, 17))


T["1014"] = peniche
T["1015"] = lambda: arms("G yb", G, 5, "POMBAL", (three_gates(B, G, 54, (), ((.33, 4, 7), (.72, 4, 7))), 50, 61, 64), (cross_of_christ(), 50, 15, 20), (M(pigeon()), 23, 26, 19), (pigeon(), 77, 26, 19))


def porto_de_mos():
    small = trunk(9, 2, K, False, 3, 8) + group(piece(V, [(-10, 1), (-9, -4), (-4, -7), (3, -7), (9, -4), (10, 1), (4, 3), (0, 1), (-5, 3), (-10, 1)], width=.4) + strokes([(-6, -2), (-3, -4), (0, -2)], [(1, -3), (4, -5), (7, -2)], line=K, width=.7), 0, -11)
    out = path("M-26 0V-20H26V0z", S, width=.6) + courses(-26, 26, -20, 0, S, avoid=((-5, -10, 5, 0),)) + "".join(turret(x, -20, t, w, S, R, 3, windows=ws) for x, t, w, ws in ((-18, -34, 14, ((.45, 3.500, 6),)), (18, -34, 14, ((.45, 3.500, 6),)), (0, -58, 16, ((.32, 4, 7), (.72, 4, 7))))) + gate(0, 0, 8, 9, R, False, S)
    out += group(small, -18, -38) + group(small, 18, -38)
    stone = circle(0, 0, 13, S, .8) + path("M-2 -2H2V2H-2z", R, width=.6)
    return arms("Q wr", R, 4, "VILA DE PORTO DE MÓS", (out, 50, 32, 60), *[(star(8, S, k=.4), x, 20, 21) for x in (13, 87)], *[(stone, x, 74, 27) for x in (19, 81)], (kingfisher(), 14, 46, 34), (M(kingfisher()), 86, 46, 34), *[(turned(vine_leaf(G), 180), x, y, 23) for x, y in ((50, 74), (34, 96), (66, 96))])


T["1016"] = porto_de_mos

# ---------------------------------------------------------------- Lisboa

FOURTEEN = ((16, 14), (38, 13), (62, 13), (84, 14), (88, 32), (89, 51), (88, 70), (80, 88), (62, 100), (38, 100), (20, 88), (12, 70), (11, 51), (12, 32))


def alenquer():
    full = tint(rose(), black=K)
    bloom = circle(0, 0, 8, R, .6) + "".join(turned(piece(R, [(-5, -3), (-6, -8), (0, -9.500), (6, -8), (5, -3)], [(5, -3), (0, -1), (-5, -3)], width=.5), a) for a in range(0, 360, 72)) + circle(0, 0, 4.500, R, .5) + strokes([(-3, 0), (0, -3), (3, 0), (0, 2), (-1, 0)], [(-4, 2), (0, 4), (4, 2)], width=.5)
    greens = "".join(group("".join(turned(blade(8.500, 2.700, V, toothed=3), a) for a in (-120, -60, 0, 60, 120, 180)), (x + u) / 2, (y + v) / 2) for (x, y), (u, v) in zip(FOURTEEN, FOURTEEN[1:] + FOURTEEN[:1]))
    return arms("b", G, 4, "VILA DE ALENQUER", greens, *[(bloom, x, y, 16) for x, y in FOURTEEN], (castle(B, G, False, windows=1, w=50, tall=50), 50, 43, 42), (dog(), 53, 77, 20))


T["1101"] = alenquer


def arruda():
    keep_ = path("M-15 0V-22H15V0z", R, width=.7) + courses(-15, 15, -22, 0, R) + path("M-11 -22V-52H11V-22z", R, width=.7) + courses(-11, 11, -52, -22, R) + path("M-13 -52H13V-58H-13z" + teeth(-13, 13, -58, 5, 3.500), R, width=.7) + path("M-15 -22H15", width=.8) + gate(0, 0, 9, 15, K, False, R)
    side = vine([(18, 86), (17, 60), (20, 40), (18, 18), (21, 6)], S, V, V, (), 1.100, 7)
    grapes = "".join(group(bunch(S, V, 0, K, False), x, y, .62) for x, y in ((9, 48), (17, 58), (27, 50), (10, 73), (33, 61)))
    hill_ = path("M-4 92C12 82 30 82 50 86C70 82 88 82 104 92V122H-4z", "#7a4a1a", width=.6) + strokes([(4, 98), (16, 94), (30, 100)], [(24, 108), (40, 104), (52, 110), (68, 104), (84, 100)], [(60, 98), (74, 94), (90, 98)], [(40, 112), (48, 106)], width=.6)
    return arms("Q rw", S, 4, "ARRUDA DOS VINHOS", hill_, side, group(side, 100, 0, -1, 1), grapes, group(grapes, 100, 0, -1, 1), vine([(50, 26), (50, 14), (42, 6)], S, V, V, (), 1, 5) + group(bunch(S, V, 0, K, False), 42, 14, .6) + group(bunch(S, V, 0, K, False), 57, 14, .6), (keep_, 50, 62, 78), (quinas(1, True), 50, 52, 26))


T["1102"] = arruda


def boxy_crown(w, h, fill, dark, seed=1, n=26):
    """A crown nearly as full in its corners as in its middle."""
    r = random.Random(seed)
    at = lambda a: (w / 2 * math.copysign(abs(math.cos(a)) ** .55, math.cos(a)), h / 2 * math.copysign(abs(math.sin(a)) ** .55, math.sin(a)))
    points = [tuple(v * r.uniform(.93, 1.030) for v in at(math.tau * i / n)) for i in range(n)]
    shape = f"M{f(points[0][0])} {f(points[0][1])}" + "".join("A{0} {0} 0 0 1 {1} {2}".format(f(max(1.500, math.dist(points[i], points[(i + 1) % n]) * .56)), f(points[(i + 1) % n][0]), f(points[(i + 1) % n][1])) for i in range(n))
    marks = "".join(f"M{f(x - 4)} {f(y)}q1.800 2.800 4 .4q1.800 2.800 4 -.2" for x, y in spots(w * .9, h * .8, 26, seed + 9))
    return path(shape + "z", fill, width=.7) + path(marks, line=dark, width=.55)


def boughs_to(ends, stem, r, thick=7, foot=(0, 2), fork=(0, -26)):
    """A trunk that forks into crooked branches, each with twigs. The foot spreads a little."""
    x0, y0 = foot
    out = tube([(x0, y0), (x0 + r.uniform(-1, 1), y0 - 6), ((x0 + fork[0]) / 2 + r.uniform(-1.500, 1.500), (y0 + fork[1]) / 2), fork], [thick * 1.900, thick * 1.150, thick, thick * .95], stem, .3)[0]
    for x, y, k in ends:
        mid = [(fork[0] + (x - fork[0]) * t + r.uniform(-3, 3), fork[1] + (y - fork[1]) * t + r.uniform(-2.500, 2.500)) for t in (.35, .7)]
        out += tube([(fork[0], fork[1] + 3), *mid, (x, y)], [thick * .75 * k, thick * .5 * k, thick * .33 * k, thick * .18], stem, .3)[0]
        side = 1 if x > fork[0] else -1
        out += tube([mid[0], (mid[0][0] + side * 5, mid[0][1] - 3), (mid[0][0] + side * 7, mid[0][1] - 10)], [2.200, 1.500, .8], stem, .3)[0]
        out += tube([mid[1], (mid[1][0] - side * 1.500, mid[1][1] - 5), (mid[1][0] + side, mid[1][1] - 10)], [1.700, 1.200, .6], stem, .3)[0]
    return out


def deep_roots(stem, r, reach=40, deep=26, n=7, thick=4):
    """Roots that wander outward and downward, and divide on the way."""
    out = ""
    for i in range(n):
        a = math.radians(-4 + 188 * i / (n - 1))
        x1, y1 = math.cos(a) * reach, max(1.500, math.sin(a) * deep)
        x0 = math.cos(a) * 5
        line_ = [(x0 + (x1 - x0) * t + r.uniform(-1, 1) * (0 < t < 1), y1 * t ** (.8 if abs(math.cos(a)) > .6 else 1) + r.uniform(-1.700, 1.700) * (0 < t < 1)) for t in (0, .25, .5, .75, 1)]
        out += tube(line_, [thick * k for k in (1.500, 1, .75, .5, .15)], stem, .3)[0]
        for t, s in ((1, -1), (2, 1), (3, -1)):
            x, y = line_[t]
            turn = a + s * r.uniform(.6, 1)
            long = reach * r.uniform(.2, .3)
            ex, ey = x + math.cos(turn) * long, max(1, y + math.sin(turn) * long * .8)
            out += tube([(x, y), ((x + ex) / 2 + r.uniform(-1, 1), (y + ey) / 2 + r.uniform(-1, 1)), (ex, ey)], [thick * .55, thick * .38, thick * .1], stem, .3)[0]
    return out


def ragged_crown(w, h, fill, dark, r, leaves=70, marks=60, square=.5):
    """A crown whose edge is the tips of its leaves, with more leaves and twigs drawn on it."""
    at = lambda a, k=1: (w / 2 * k * math.copysign(abs(math.cos(a)) ** square, math.cos(a)), h / 2 * k * math.copysign(abs(math.sin(a)) ** square, math.sin(a)))
    points, wave_ = [], [r.uniform(0, 6) for _ in range(3)]
    fine = [at(math.tau * i / 720) for i in range(721)]
    way = [0]
    for i in range(720):
        way.append(way[-1] + math.dist(fine[i], fine[i + 1]))
    turn_at = lambda t: math.tau / 720 * next(i for i, v in enumerate(way) if v >= way[-1] * (t % 1))
    for i in range(leaves):
        a, a2 = turn_at((i + r.uniform(-.2, .2)) / leaves), turn_at((i + .6 + r.uniform(-.2, .2)) / leaves)
        k = .92 + .045 * math.sin(3 * a + wave_[0]) + .04 * math.sin(8 * a + wave_[1])
        x, y = at(a, k)
        points += [(x, y), at(a2, k + r.uniform(.03, .1))]
    d_ = f"M{f(points[0][0])} {f(points[0][1])}"
    for i in range(1, len(points), 2):
        (x0, y0), (x1, y1), (x2, y2) = points[i - 1], points[i], points[(i + 1) % len(points)]
        n = math.hypot(x1, y1) or 1
        d_ += f"Q{f(x0 + x1 / n * 2)} {f(y0 + y1 / n * 2)} {f(x1)} {f(y1)}Q{f(x2 + x1 / n * .6)} {f(y2 + y1 / n * .6)} {f(x2)} {f(y2)}"
    veins = ""
    for x, y in spots(w * 1.080, h * 1.080, marks, r.randrange(99)) if marks else []:
        a = r.uniform(0, math.tau)
        c_, s_ = math.cos(a) * 3.200, math.sin(a) * 3.200
        veins += f"M{f(x - c_)} {f(y - s_)}Q{f(x - s_ * .6)} {f(y + c_ * .6)} {f(x + c_)} {f(y + s_)}Q{f(x + s_ * .6)} {f(y - c_ * .6)} {f(x - c_)} {f(y - s_)}M{f(x - c_)} {f(y - s_)}L{f(x + c_ * .5)} {f(y + s_ * .5)}"
    return path(d_ + "z", fill, width=.6) + path(veins, line=dark, width=.4)


def wide_tree(fill, fruit=None, stem=K, w=88, h=36, high=60, seed=2, n=20, dark=None, roots=True, stems=1, lean=0, thick=8, reach=40, deep=26, marks=60, size=2.100, square=.5, bare=False):
    """An old tree: a broad crown of leaves, crooked branches that show below it, and roots that spread wide."""
    r = random.Random(seed)
    low = -high + h / 2
    out = deep_roots(stem, r, reach, deep, 7, thick * .5) if roots else ""
    if stems == 1:
        fork = (lean, low * (.93 if bare else .62))
        out += boughs_to([(-w * .34, low - 4, 1), (-w * .13, low - 7, .9), (lean + 5, low - 8, .8), (w * .33, low - 4, 1)], stem, r, thick, (0, 2), fork)
    else:
        for i in range(stems):
            t = i - (stems - 1) / 2
            out += boughs_to([(t * 9 - 5, low - 5, .8), (t * 9 + 5, low - 5, .8)], stem, r, thick * .62, (t * 8, 2), (t * 9, low * .5))
    out += group(ragged_crown(w, h, fill, dark or DARK, r, round((w + h) * .42), 0 if fruit else marks, square), 0, -high)
    if fruit:
        out += "".join(circle(x, y - high, size, fruit, .4) for x, y in spots(w * 1.120, h * 1.080, n, seed + 3))
    return out


def on_leaf(fruit=P, leaf=V, stalk=None):
    """A bunch in front of one big vine leaf that hangs down."""
    big = lambda k: group(re.sub(r'stroke-width="[^"]*"', f'stroke-width="{f(.55 / k)}"', vine_leaf(leaf)), 0, 0, k)
    return turned(big(2.550), 180, 0, -13) + turned(big(1.450), 112, 2, -8) + turned(big(1.450), -112, -2, -8) + bunch(fruit, leaf, 0, stalk or leaf, False)


T["1103"] = lambda: arms("g", S, 4, "VILA DE AZAMBUJA", (wide_tree(V, w=94, h=38, high=66, seed=4, deep=28, thick=10, marks=75), 50, 54, 102, 96), *[(lis(R), x, 60, 28) for x in (22, 78)])


def cadaval():
    one = path("M0 14C1 6 0 0 -2 -8", line=G, width=1.300) + group(ear(G, 2, 4, None, 6), -1, -3, 1) + "".join(turned(piece(G, [(0, 0), (5, -3), (12, -3), (18, 1)], [(18, 1), (11, 2), (5, 2.500), (0, 0)], width=.4), a, x, y) for a, x, y in ((-60, 0, 8), (-130, -1, 2), (100, 0, 12)))
    return arms("Q yp", S, 4, "VILA DO CADAVAL", (bunch(), 50, 60, 96), border=(K, [(turned(one, a + 100), 50 + 38 * math.sin(math.radians(a)), 57 - 45 * math.cos(math.radians(a)), 44, 44) for a in range(12, 372, 45)], 28.500, 33, 43))


T["1104"] = cadaval


def cascais():
    rock = crags([(-2, 56), (12, 54), (24, 55), (38, 53), (50, 55), (62, 53), (76, 55), (90, 54), (102, 56)], K, "#8a9099", 3, 60, 2, .55)
    return arms("r", S, 4, "CÂMARA MUNICIPAL DE CASCAIS", (castle(R, S, windows=1, w=58, tall=56), 50, 29, 56), rock, *[path(ripple(y, 2, 2) + ("V122H0z" if i == 0 else ripple(y + 9, 2, 2, start=False, back=True) + "z"), S if i % 2 == 0 else V, width=.4) for i, y in enumerate((80, 86, 95, 104, 113))], netting("#e0b030", 13, 1.600, 80, 122))


T["1105"] = cascais


def loures():
    r_ = [(12, 13), (50, 10), (88, 13), (89, 52), (84, 82), (50, 102), (16, 82), (11, 52)]
    q = fig.soft([(18, 9), (34, 16), (50, 12), (66, 16), (82, 9), (88, 22), (85, 38), (90, 52), (84, 68), (82, 84), (68, 94), (56, 102), (44, 102), (32, 94), (18, 84), (16, 68), (10, 52), (15, 38), (12, 22), (18, 9)], 5)
    line = path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in q), line=K, width=2.200) + path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in q), line=V, width=1.300)
    leaves_ = "".join(turned(blade(8, 2.400, V), math.degrees(math.atan2(q[i + 1][1] - q[i][1], q[i + 1][0] - q[i][0])) + (50 if i // 3 % 2 else -50), *q[i]) for i in range(0, len(q) - 1, 3))
    fruit = "".join(circle(dx, dy, 3.700, G, .5) for dx, dy in ((-4, 2), (4, 2), (0, -4.500)))
    font_ = tint(fountain(K), black=K)
    font_ = path("M-16 0H16V-4H-16zM-14 -4C-16 -8 -12 -11 -9 -11H9C12 -11 16 -8 14 -4zM-4 -11C-2 -16 -8 -18 -8 -23C-4 -22 -2 -20 -1.500 -24V-32H1.500V-24C2 -20 4 -22 8 -23C8 -18 2 -16 4 -11zM-14 -36C-10 -30 -4 -31 0 -31C4 -31 10 -30 14 -36z", K, width=.4) + path("M-15 -2.500H15M-12 -8H12M-12 -35H12", line="#8a9099", width=.5)
    font_ += path("M0 -36V-52M-3 -36C-3 -46 -4 -50 -8 -50C-12 -49 -12 -42 -12 -36M3 -36C3 -46 4 -50 8 -50C12 -49 12 -42 12 -36M-1 -36C-1 -48 -2 -52 -4 -52C-7 -51 -7 -44 -7 -36M1 -36C1 -48 2 -52 4 -52C7 -51 7 -44 7 -36M-14 -36C-17 -36 -18 -30 -18 -20M14 -36C17 -36 18 -30 18 -20", line=K, width=1.300) + path("M0 -36V-52M-3 -36C-3 -46 -4 -50 -8 -50C-12 -49 -12 -42 -12 -36M3 -36C3 -46 4 -50 8 -50C12 -49 12 -42 12 -36M-14 -36C-17 -36 -18 -30 -18 -20M14 -36C17 -36 18 -30 18 -20", line=S, width=.5)
    return _bordered("G yk", P, line + leaves_, [(fruit, x, y, 13) for x, y in r_], G, (font_, 50, 57, 92), "LOURES", (22, 25, 57))


def _bordered(flag, fill, layer, charges, field, item, motto, box, towers=5):
    a = Arms(fill, towers, motto)
    a.add(layer, span=(0, 100))
    lay(a, charges)
    keep_ = a.inside
    small = a.border(fill, [], field, *box)
    a.inside = keep_
    lay(small, [item])
    return cloth(flag) + a.draw()


T["1107"] = loures


def lourinha():
    out = piece(V, [(-6, 0), (-4, -14), (-4, -38)], [(-4, -38), (4, -38)], [(4, -38), (4, -14), (7, 0)], [(7, 0), (-6, 0)], width=.5)
    out += "".join(group(crown_of_leaves(w, h, V, DARK, s, 11, 12), x, y) for x, y, w, h, s in ((-26, -45, 40, 24, 3), (26, -45, 40, 24, 5), (0, -68, 32, 34, 4), (0, -50, 34, 26, 7)))
    return out + "".join(circle(x + u, y + v, 1.500, G, .35) for x, y, w, h, n, s in ((-27, -46, 32, 18, 13, 1), (27, -46, 32, 18, 13, 2), (0, -70, 22, 24, 12, 3)) for u, v in spots(w, h, n, s))


T["1108"] = lambda: arms("Q yg", R, 4, "VILA DA LOURINHÃ", hill(92, K, V, 4), (lourinha(), 50, 52, 88, 88), (crescent(S, -90), 15, 15, 20), (sun(), 83, 18, 29), *[(lis(), x, 74, 36) for x in (24, 76)])


def mafra():
    out = path("M-22 0V-19H22V0z", G, width=.7) + courses(-22, 22, -19, 0, G) + piece(G, [(-18, -19), (-15, -30), (-13, -44), (-13, -54)], [(-13, -54), (13, -54)], [(13, -54), (13, -44), (15, -30), (18, -19)], [(18, -19), (-18, -19)], width=.7) + courses(-15, 15, -54, -19, G)
    out += path("M-17 -58H17V-66H-17z" + teeth(-17, 17, -66, 6, 5), G, width=.7) + courses(-17, 17, -66, -58, G) + path("M-17 -58" + "L" + "L".join(f"{f(-17 + i * 2.830)} {-58 if i % 2 == 0 else -53.500}" for i in range(13)) + "z", G, width=.5)
    out += "".join(path(f"M{x - .9} {y}h1.800v7h-1.800z", R, width=.4) for x, y in ((-10, -50), (10, -50), (-10, -32), (10, -32)))
    return out + gate(0, 0, 12, 15, R, False, G) + group(cross_fleury(V), 0, -38, .92)


T["1109"] = lambda: arms("y", R, 4, "MUNICÍPIO DE MAFRA", (mafra(), 50, 52, 98), *[(crescent(S), x, 41, 26) for x in (17, 83)])


def oeiras():
    ring_ = "".join(circle(x * 14.500, y * 14.500, 14.500, S, .7) for x, y in ((0, -1), (0, 1), (-1, 0), (1, 0))) + "".join(circle(x * 11.500, y * 11.500, 11, B, .6) for x, y in ((0, -1), (0, 1), (-1, 0), (1, 0))) + "".join(circle(x * 11.500, y * 11.500, 10.600, B, 0) for x, y in ((0, -1), (0, 1), (-1, 0), (1, 0))) + rect(-10, -10, 20, 20, B, 0)
    return arms("Q wp", K, 4, "VILA DE OEIRAS", (ring_, 50, 43, 70), (swan(S, G, group(star(8, G), 0, 0, .55)), 50, 43, 37), *pair(bunch(P, G), 17, 20, 34), *[path(ripple(y, 4, 1.500) + ripple(y + 4.800, 4, 1.500, start=False, back=True) + "z", c, width=.4) for y, c in ((80, S), (84.800, B), (89.600, S), (94.400, V), (99.200, S))])


T["1110"] = oeiras


def sintra():
    out = piece(G, [(-26, 0), (-21, -14), (-18.500, -32)], [(-18.500, -32), (18.500, -32)], [(18.500, -32), (21, -14), (26, 0)], [(26, 0), (-26, 0)], width=.7) + piece(G, [(-15, -36), (-13.500, -50), (-15, -62)], [(-15, -62), (15, -62)], [(15, -62), (13.500, -50), (15, -36)], [(15, -36), (-15, -36)], width=.7)
    crown_ = lambda x0, x1, y, n: "".join(path(f"M{f(x0 + i * (x1 - x0) / (n - 1) - 2)} {y}V{y - 2}H{f(x0 + i * (x1 - x0) / (n - 1) - 3)}V{y - 4}H{f(x0 + i * (x1 - x0) / (n - 1) - 1.600)}V{y - 6}H{f(x0 + i * (x1 - x0) / (n - 1) + 1.600)}V{y - 4}H{f(x0 + i * (x1 - x0) / (n - 1) + 3)}V{y - 2}H{f(x0 + i * (x1 - x0) / (n - 1) + 2)}V{y}z", G, width=.5) for i in range(n))
    out += path("M-21 -32H21V-36.500H-21z", G, width=.6) + crown_(-18.500, 18.500, -36, 6) + path("M-18 -62H18V-66H-18z", G, width=.6) + crown_(-15.500, 15.500, -65.500, 5)
    out += path("M-6 0V-17C-9 -20 -6 -25 0 -28C6 -25 9 -20 6 -17V0z", B, width=.8) + "".join(path(f"M{x - 2} -12V-20L{x} -24L{x + 2} -20V-12z", B, width=.5) for x in (-13, 13))
    return out + group(quinas_of_old(1, True), 0, -49, .85)


T["1111"] = lambda: arms("Q yb", R, 4, "VILA DE SINTRA", (sintra(), 50, 42, 78), crags([(-2, 96), (8, 84), (16, 80), (22, 72), (30, 82), (38, 76), (48, 82), (58, 76), (68, 80), (78, 74), (86, 88), (102, 98)], K, V, 8, 30, 1.500, 1.200), *[(star(5, S), x, 14, 18) for x in (13, 87)], *[(crescent(S), x, 40, 23) for x in (13, 87)])


def small_tower(fill, light):
    return path("M-7 0V-11H7V0zM-7 -11V-16H-3.500V-13.500H-1.700V-16H1.700V-13.500H3.500V-16H7V-11z", fill, width=.6) + gate(0, 0, 5, 7, light) + circle(-3, -9.200, .9, light, .3) + circle(3, -9.200, .9, light, .3)


T["1112"] = lambda: arms("Q wg", S, 4, "SOBRAL DE MONTE AGRAÇO", crags([(8, 122), (18, 104), (30, 96), (42, 78), (52, 72), (62, 80), (74, 92), (84, 102), (92, 122)], K, V, 6, 16, 1.500, 1.900), (wide_tree(V, None, V, 80, 36, 52, 4, roots=False), 50, 46, 74, 84), border=(K, [(small_tower(S, R), x, y, 12.500) for x, y in ((10, 11), (37, 11), (64, 11), (90, 11), (10, 39), (90, 39), (10, 67), (90, 67), (24, 96), (76, 96), (50, 105))], 18.500, 22, 63))


def torres_vedras():
    out = path("M-14 0V-21H14V0z" + teeth(-14, 14, -21, 5, 2.500), S, width=.6) + courses(-14, 14, -21, 0, S)
    for x in (-25, 25):
        out += path(f"M{x - 13} 0V-26H{x + 13}V0z" + teeth(x - 14, x + 14, -26, 5, 3), S, width=.7) + courses(x - 13, x + 13, -26, 0, S) + path(f"M{x - 10} -28V-46H{x + 10}V-28z" + teeth(x - 11.500, x + 11.500, -46, 5, 3), S, width=.7) + courses(x - 10, x + 10, -46, -28, S)
        out += path(f"M{x - 9} -49L{x} -62L{x + 9} -49z", S, width=.6) + path(f"M{x - 1} -61V-67H{x + 4}V-63H{x + 1}z", S, width=.5) + gate(x, -9, 6, 9, K, False, S) + gate(x, -32, 6, 8, K, False, S)
    return out + gate(0, 0, 10, 14, K, False, S)


T["1113"] = lambda: arms("w", R, 5, "CIDADE DE TORRES VEDRAS", (torres_vedras(), 50, 61, 70), (quinas(1, True), 50, 21, 34), *[(star(5, S), x, 17, 22) for x in (21, 79)])


def xira():
    out = path("M-26 0L-21 -26H21L26 0z", S, width=.7) + path("M-19 -26V-32H19V-26z", S, width=.6) + path("M-15 -32V-54L-20 -66H20L15 -54V-32z", S, width=.7) + path("M-20 -66V-72H-15L-13.500 -68.500H-9L-8 -72H-3L-1.800 -68.500H1.800L3 -72H8L9 -68.500H13.500L15 -72H20V-66z", S, width=.7)
    out += path("".join(f"M{f(x1)} {f(y)}H{f(x1 - 6)}" for y, x1 in [(-2 - 2.400 * i, 25.600 - .46 * i) for i in range(10)] + [(-34 - 2.400 * i, 15) for i in range(9)]) + "M-15 -36H15M-15 -54H15", width=.5)
    return out + gate(0, 0, 14, 22, S, True, S) + path("M-5 0V-12C-5 -16 -2 -19 1 -20", width=.7) + "".join(gate(x, -40, 4, 10, S, False, S) for x in (-6, 6))


T["1114"] = lambda: arms("G wr", R, 5, "CIDADE DE VILA FRANCA DE XIRA", (xira(), 50, 54, 82), *[(lis(), x, 41, 41) for x in (18, 82)])


def amadora():
    wood = "".join(tube(p, w, G, .4)[0] for p, w in (([(0, 0), (0, -20), (0, -44)], [4, 3, 1.500]), ([(0, -8), (-14, -8), (-27, -14), (-34, -26)], [3.500, 3, 2.500, 1]), ([(0, -8), (14, -8), (27, -14), (34, -26)], [3.500, 3, 2.500, 1]), ([(0, 0), (-6, 3), (-12, 3)], [3, 2, .5]), ([(0, 0), (6, 3), (12, 3)], [3, 2, .5]), ([(-22, -11), (-20, -4)], [1.500, 1]), ([(22, -11), (20, -4)], [1.500, 1]), ([(0, -20), (-8, -26)], [1.500, 1]), ([(0, -20), (8, -26)], [1.500, 1]), ([(-30, -18), (-38, -16)], [1.500, 1]), ([(30, -18), (38, -16)], [1.500, 1])))
    wood += "".join(turned(blade(8, 2, G), a, x, y) for x, y, a in ((0, -44, -90), (0, -34, -140), (0, -34, -40), (-34, -26, -110), (34, -26, -70), (-30, -20, -40), (30, -20, -140), (-14, -8, -120), (14, -8, -60), (-10, -8, 130), (10, -8, 50), (0, -12, -30), (0, -12, -150)))
    wood += "".join(turned(circle(0, 0, 4, G, .5) + f'<ellipse rx="2" ry="2.700" fill="{R}" stroke="{K}" stroke-width=".4"/>' + path("M-1.500 -3.800l-.8 -2l2.300 1l2.300 -1l-.8 2", G, width=.4), a, x, y) for x, y, a in ((-20, -3, 180), (20, -3, 180), (-9, -28, -30), (9, -28, 30), (-40, -16, -90), (40, -16, 90), (-22, -18, -10), (22, -18, 10)))
    duct = path("M-2 42H102V74H-2z", S, width=.6) + courses(-2, 102, 42, 74, S, 4.500, 10) + "".join(piece(V, [(x - 12, 76), (x - 11, 64), (x, 53)], [(x, 53), (x + 11, 64), (x + 12, 76)], [(x + 12, 76), (x - 12, 76)], width=.6) for x in (20, 50, 80)) + rect(-2, 74, 104, 48, V, 0) + "".join(path(f"M{a} 74H{b}", width=.6) for a, b in ((-2, 8), (32, 38), (62, 68), (92, 102)))
    return arms("G gw", V, 5, "CIDADE DA AMADORA", duct, (propeller(), 50, 22, 28, 92), (wood, 50, 85, 52, 84), folds="winged")


T["1115"] = amadora


def odivelas():
    chess = path("M0 -9H150V9H0z", S, width=.7) + "".join(path(f"M{i * 9} {-9 if i % 2 else 0}h9v9h-9z", R, width=.4) for i in range(17))
    return arms("G wb", S, 5, "MUNICÍPIO DE ODIVELAS", *[path(ripple(y, 3, 3) + ripple(y + 7, 3, 3, start=False, back=True) + "z", B, width=.4) for y in (97, 111)], (f'<g transform="scale(1.200 1)">{bear()}</g>', 53, 50, 92), f'<g transform="translate(-4 4) rotate(47)">{chess}</g>')


T["1116"] = odivelas

# ---------------------------------------------------------------- Portalegre


def alter():
    water = "".join(path(f"M{s * 2} -52C{s * 4} -58 {s * 13} -58 {s * 14} -48V-28H{s * 9}V-46C{s * 9} -52 {s * 6} -52 {s * 5} -48V-40H{s * 2}z", S, width=.5) + path(f"M{s * 12} -26C{s * 20} -26 {s * 22} -18 {s * 22} -10H{s * 18}C{s * 18} -18 {s * 16} -21 {s * 11} -21z", S, width=.5) + path(f"M{s * 11} -50V-30M{s * 4} -50V-42M{s * 19} -20V-12", line=B, width=.8) for s in (-1, 1))
    stone = path("M-25 0L-22 -8H22L25 0zM-19 -8V-12H19V-8zM-6 -12C-8 -18 -5 -20 -4 -26H4C5 -20 8 -18 6 -12zM-17 -26H17V-28.500H-17zM-15 -26C-10 -20 10 -20 15 -26z", G, width=.6) + path("M-7 -42C-7 -34 -3 -33 -2 -28.500H2C3 -33 7 -34 7 -42L3.500 -44L0 -42L-3.500 -44z", G, width=.6) + path("M-22 -4H22M-16 -10H16", width=.4)
    return arms("Q yr", S, 4, "VILA DE ALTER DO CHÃO", rect(-2, 48, 104, 76, K), (castle_of_three(R, K), 50, 26, 40), *[(group(quina(few=True), 0, 0, 3), x, 26, 18) for x in (12, 88)], (water + stone, 50, 77, 58), *[(lis(), x, 70, 36) for x in (19, 81)])


def castle_of_three(fill, light):
    """Three broad towers side by side, each with a gate and a light, and shadows between them."""
    out = "".join(turret(x, 0, -34, 13, fill, light, 3, False, 1.300, 4, windows=((.5, 4, 7),)) + path(f"M{x - 9} 0V-11H{x + 9}V0z", fill, width=.6) + gate(x, 0, 7, 8, light) for x in (-17, 17))
    out += path("M-11 0h2v-34h-2zM9 0h2v-34h-2z", K, width=0) + turret(0, 0, -39, 17, fill, light, 4, False, 1.400, 5, windows=((.75, 4, 6), (.55, 4, 6))) + path("M-10 0V-12H10V0z", fill, width=.6)
    return out + gate(0, 0, 8, 9, light)


T["1201"] = alter


def arronches():
    out = path("M-26 0L-24 -22H24L26 0z", P, width=.7) + courses(-24, 24, -22, 0, P, avoid=((-6, -14, 6, 0),)) + path("M-27 -22H27V-26H-27z" + teeth(-27, 27, -26, 10, 3), P, width=.7) + path("M-14 -28V-38H14V-28z" + teeth(-14, 14, -38, 7, 2.500), P, width=.6)
    out += "".join(turret(x, -27, t, w, P, S, 4, windows=((.4, 5, 7),)) for x, t, w in ((-19, -44, 12), (19, -44, 12), (0, -52, 18)))
    return out + gate(0, 0, 11, 13, S, False, P)


def oak_twig(fruit=V, leaf=V):
    leaf_ = "M0 0C2 -3 4 -4 6 -2.500C7 -5.500 10 -6 11.500 -3C13 -5.500 16 -5 17 -2C19 -3 21 -1.500 22 0C21 1.500 19 3 17 2C16 5 13 5.500 11.500 3C10 6 7 5.500 6 2.500C4 4 2 3 0 0z"
    out = path("M0 0C4 -8 10 -14 18 -20", line=leaf, width=1.800)
    out += "".join(turned(path(leaf_, leaf, width=.5) + path("M0 0H18", width=.35), a, x, y) for a, x, y in ((-150, 8, -11), (-100, 13, -16), (-50, 18, -20), (-10, 14, -17), (20, 9, -12)))
    return out + "".join(group(turned(acorn(fruit, leaf, 1.100), a), x, y) for a, x, y in ((150, 5, -20), (200, 22, -8), (170, 22, -29)))


T["1202"] = lambda: arms("Q wp", S, 4, "ARRONCHES", (quinas_of_old(1, True), 50, 17, 31), *pair(M(oak_twig()), 20, 24, 31), (arronches(), 50, 61, 56), path(ripple(90, 5, 2.500) + ripple(103, 5, 2.500, start=False, back=True) + "z", B, width=.6))


def avis():
    small = path("M-25 -32H25V2C25 18 14 28 0 28C-14 28 -25 18 -25 2z", G, width=.9)
    tree_ = trunk(16, 3, K, True, 3, 14, 2) + path("M-19 -21C-20 -27 -12 -29 -4 -28C6 -30 18 -28 20 -23C20 -17 14 -16 4 -16C-6 -14 -18 -15 -19 -21z", V, width=.5) + strokes([(-14, -22), (-6, -20), (2, -23), (10, -20), (16, -22)], [(-10, -25), (0, -26), (10, -25)], line=DARK)
    return arms("g", S, 4, "CÂMARA MUNICIPAL DE AVIS", (cross_fleury(V, long=19, foot=22, slim=1.500), 50, 58, 112, 98), (small, 50, 58, 61), (tree_, 50, 71, 32), (solid(eagle(K, pose="wide")), 50, 41, 25, 46))


T["1203"] = avis


def campo_maior():
    beast_ = lion(R, B) + turned(sword(S), -18, -19, -27)
    shield_ = path("M-14 -17H14V4C14 14 7 19 0 19C-7 19 -14 14 -14 4z", G, width=.7) + group(quina(few=True), 0, -.5, 5.600)
    return arms("Q rb", S, 4, "LEALDADE E VALOR\nLEAL E VALOROSA VILA DE CAMPO MAIOR", *[(turned(palm(V, 90, 30, 11), a), 50, 48, 82, 82) for a in (45, -45)], *[(beast_, x, y, 28) for x, y in ((50, 16), (15, 51), (86, 51), (50, 89))], (shield_, 50, 51, 32), folds="double")


T["1204"] = campo_maior


def castelo_de_vide():
    out = path("M-21 0V-40H21V0z" + teeth(-21, 21, -40, 8, 3), G, width=.7) + courses(-21, 21, -40, 0, G) + "".join(turret(x, 0, -52, 12, G, K, 4, windows=((.72, 2.200, 6), (.5, 2.200, 6)), slant=.8) for x in (-20, 20)) + turret(0, 0, -66, 17, G, K, 4, windows=((.8, 3, 6), (.52, 3, 6)), slant=1)
    side = vine([(20, 92), (14, 82), (18, 72), (10, 60), (14, 44), (8, 30), (14, 14), (28, 8), (42, 10)], P, V, None, (.45, .72, .9), .95, 6.500, 14)
    return arms("y", R, 4, "NOTÁVEL VILA DE CASTELO DE VIDE", side, group(side, 100, 0, -1, 1), (out + gate(0, 0, 8, 17, K, False, G), 50, 57, 78))


T["1205"] = castelo_de_vide


def crato():
    base = path("M-31 0V-17H31V0zM-10 0V-24H10V0z", R, width=.7)
    out = "".join(turret(x, -16, -44, 15, R, S, 3, False, 1.500, 5, windows=((.35, 6, 13),)) for x in (-20, 20)) + turret(0, -20, -66, 17, R, S, 4, False, 1.800, 6) + base + "".join(gate(x, 0, w, h, S) for x, w, h in ((-20, 9, 12), (20, 9, 12), (0, 11, 17)))
    return out + group(cross_of_malta(), 0, -48, .62)


T["1206"] = lambda: arms("Q wr", G, 4, "VILA DO CRATO", (crato(), 50, 38, 70), *pair(branch([(-8, 34), (-6, 20), (-10, 0), (-4, -24), (6, -40)], V, G, V, step=6, long=13), 17, 38, 72), crags([(-2, 90), (10, 80), (22, 74), (36, 72), (50, 73), (64, 72), (78, 74), (90, 80), (102, 90)], K, V, 4, 26, 1.500, 1.300), *[path(ripple(y, 3.500, 1.500) + ripple(y + 6, 3.500, 1.500, start=False, back=True) + "z", c, width=.45) for y, c in ((83, S), (89, B), (95, S))])


def around_shield(text, high, at=6.200, start=0, colour=K, face="belleza/Belleza-Regular", capitals=None, narrow=1, edge=.3, corner=0):
    """Letters that go around the shield, from its top middle to the right, their heads outwards."""
    half, straight, round_ = 50 - at - corner, 68 - at - corner, 50 - at
    parts = [half, straight, math.pi * round_, straight, half]
    size = high / (capitals or d.CAPITALS)
    signs = [(shape, w * narrow, c) for (shape, w), c in zip(d.outlines(text, size, face), text)]
    room, wide = sum(parts) - 2 * start, sum(w for _, w, _ in signs)
    gap, s, out = (room - wide) / len(signs), start, ""
    for shape, w, c in signs:
        t = s + (w + gap) / 2
        s += w + gap
        if not shape:
            continue
        if t < half:
            x, y, a = 50 + t, at, 0
        elif t < half + straight:
            x, y, a = 100 - at, at + corner + t - half, 90
        elif t < half + straight + math.pi * round_:
            q = (t - half - straight) / round_
            x, y, a = 50 + round_ * math.cos(q), 68 + round_ * math.sin(q), 90 + math.degrees(q)
        elif t < half + 2 * straight + math.pi * round_:
            x, y, a = at, 68 - (t - half - straight - math.pi * round_), 270
        else:
            x, y, a = at + corner + t - half - 2 * straight - math.pi * round_, at, 0
        out += f'<path d="{shape}" fill="{colour}" stroke="{colour}" stroke-width="{f(edge)}" transform="translate({f(x)} {f(y)}) rotate({f(a)}) translate(0 {f(high / 2)}) scale({narrow} 1)"/>'
    return out


def around_part(text, high, at, middle, long, colour=K):
    """A few words of a text around the shield: their middle, measured from its top middle to the right, and their length."""
    half, straight = 50 - at, 68 - at
    signs = list(zip(d.outlines(text, high / d.CAPITALS), text))
    gap, s, out = (long - sum(w for (_, w), _ in signs)) / len(signs), middle - long / 2, ""
    for (shape, w), c in signs:
        t = (s + (w + gap) / 2) % (2 * half + 2 * straight + math.pi * half)
        s += w + gap
        if t < half:
            x, y, a = 50 + t, at, 0
        elif t < half + straight:
            x, y, a = 100 - at, at + t - half, 90
        elif t < half + straight + math.pi * half:
            q = (t - half - straight) / half
            x, y, a = 50 + half * math.cos(q), 68 + half * math.sin(q), 90 + math.degrees(q)
        elif t < half + 2 * straight + math.pi * half:
            x, y, a = at, 68 - (t - half - straight - math.pi * half), 270
        else:
            x, y, a = at + t - half - 2 * straight - math.pi * half, at, 0
        out += f'<path d="{shape}" fill="{colour}" stroke="{colour}" stroke-width=".5" transform="translate({f(x)} {f(y)}) rotate({f(a)}) translate(0 {f(high / 2)})"/>' if shape else ""
    return out


def elvas():
    a = Arms(S, 5, "CIDADE|DE|ELVAS", collar=True)
    cross = "".join(turned("<path d='M-.550 0V-3.800L-2 -4.600V-5.300H2V-4.600L.550 -3.800V0z' fill='%s'/>".replace("'", '"') % K, t, 50, 6.800) for t in (0, 90, 180, 270))
    a.add(around_shield("CUSTODI NOS, DOMINE UT PUPILAM OCULI.", 8.800, 6.800, 9, face="bodoni/LibreBodoni-Bold", capitals=.72, narrow=.93, edge=.5, corner=3) + cross, span=(0, 100))
    keep_ = a.inside
    small = a.border(S, [], R, 13.500, 13.500, 73)
    a.inside = keep_
    cover = piece(G, [(-9, -42), (-7, -30), (-6.500, -12)], [(-6.500, -12), (-12, -10.500), (-17, -12), (-22, -10)], [(-22, -10), (-23, -22), (-21.500, -34), (-24, -46)], [(-24, -46), (-20, -54), (-13, -50), (-9, -42)], width=.6)
    cover += piece(G, [(2, -40), (12, -41.500), (22, -41), (30, -35.500), (32.500, -22), (35, -8)], [(35, -8), (28, -10), (21, -7.500), (13, -10), (3, -7.500)], [(3, -7.500), (2, -25), (2, -40)], width=.6)
    cover += path("M2.500 -27C12 -25 23 -25 32 -28M2.500 -25C12 -23 23 -23 32.200 -26M-22 -29.500C-17 -27.500 -12 -27.500 -7 -29.500M-22 -27.500C-17 -25.500 -12 -25.500 -7 -27.500", line="#3d3000", width=.45)
    cover += path("M-9 -41.500C-1 -38.500 5 -38.500 12 -41L13 -30C5 -28 -2 -28 -8 -30z", S, width=.5)
    cover += "".join(group(quinas(1, True), x, y, .42) for x, y in ((-15.500, -37), (-14.500, -18), (18, -33), (13, -17.500), (25, -17.500)))
    lance = path("M-24 -22L14 -88", line=K, width=1.300) + path("M14.500 -89L13.600 -83.600L10.600 -85.300z", K, width=.4) + turned(path("M0 0H18C16.500 5 16.500 11 18 16H0z", S, width=.6) + group(quinas(1, True), 8.500, 8, .5), 30, 12, -84.500)
    man = rider(G, None, False, S, hold="lance", cover=cover, plume=S, lance=lance)
    lay(small, [path("M8 107C28 98 72 98 92 107V122H8z", V, width=.6), (M(man), 50, 55, 98, 97)])
    return cloth("r") + a.draw()


T["1207"] = elvas


def fronteira():
    pointed = lambda x0, x1, y, n: "".join(path(f"M{f(x0 + i * (x1 - x0 - 3) / (n - 1))} {y}v-4l1.500 -2.500l1.500 2.500v4z", S, width=.5) for i in range(n))
    out = path("M-30 0V-42H30V0z", S, width=.7) + courses(-30, 30, -42, 0, S) + pointed(-18, 18, -42, 6)
    for x, w, t in ((-25, 11, -58), (25, 11, -58), (0, 22, -66)):
        out += path(f"M{x - w / 2} 0V{t}H{x + w / 2}V0z", S, width=.7) + courses(x - w / 2, x + w / 2, t, 0, S) + path(f"M{x - w / 2 - 1} {t}H{x + w / 2 + 1}V{t - 5}H{x - w / 2 - 1}z", S, width=.6) + pointed(x - w / 2 - 1, x + w / 2 + 1, t - 5, 4) + path("".join(f"M{f(x - w / 2 + i * w / 4)} {t}a{f(w / 8)} 3 0 0 1 {f(w / 4)} 0" for i in range(4)), width=.6)
    out += "".join(path(f"M{x - .7} -52h1.400v8h-1.400z", K, width=0) for x in (-25, 25))
    return out + gate(0, 0, 12, 16, K, False, S) + group(cross_fleury(V), 0, -50, .82)


T["1208"] = lambda: arms("w", R, 4, "FRONTEIRA", (fronteira(), 50, 54, 92), scroll=R, ink=S)


def gaviao():
    left = [(-2, 38), (-22, 30), (-35, 12), (-38, -14), (-32, -36), (-20, -54)]
    ring_ = branch(left, V, G, V, "olive", 5, 12) + M(branch(left, V, G, V, "oak", 5, 12))
    return arms("Q yg", K, 4, "VILA DE GAVIÃO", (cross_of_malta(), 50, 53, 90), (ring_, 50, 53, 96, 92), (bow(R, 1.300), 50, 97, 10), (bunch(S, V, 0, V, False), 50, 107, 15), (eagle("#a5672f", G, G, pose="wide"), 50, 54, 40, 84))


T["1209"] = gaviao


def marvao():
    out = path("M-31 0V-23H31V0z", G, width=.7) + courses(-31, 31, -23, 0, G) + path("M-33 -23H33V-26H-33z" + teeth(-33, 33, -26, 12, 2.500), G, width=.7) + path("M-32 0H32V-2.500H-32z", G, width=.5) + path("M-14 -28V-38H14V-28z" + teeth(-14, 14, -38, 7, 2.500), G, width=.6)
    out += "".join(turret(x, -28, t, w, G, R, 4, windows=((.3, 5, 8),)) for x, t, w in ((-23, -46, 13), (23, -46, 13), (0, -55, 17)))
    k = path("M-1.700 0V-34H1.700V0z", S, width=.6) + path("M1.700 -34H9L6.500 -30L9 -26H1.700V-29L4.500 -30L1.700 -31z", S, width=.6) + f'<ellipse cy="3" rx="7.500" ry="5" fill="{S}" stroke="{K}" stroke-width=".7"/><circle cx="-3" cy="3" r="2" fill="{B}" stroke="{K}" stroke-width=".5"/><circle cx="3" cy="3" r="2" fill="{B}" stroke="{K}" stroke-width=".5"/>'
    return arms("r", B, 4, "MUI NOBRE E SEMPRE LEAL VILA DE MARVÃO", (out + gate(0, 0, 10, 13, R, False, G), 50, 63, 66), (quinas(1, True), 50, 15, 24), (k, 28, 20, 38), (M(k), 72, 20, 38))


T["1210"] = marvao


def monforte():
    out = "".join(turret(x, 0, t, 13, S, R, 4, windows=((.65, 3.500, 6),)) + path(f"M{x - 8} {t - 7}L{x} {t - 16}L{x + 8} {t - 7}z", S, width=.6) + path(f"M{x} {t - 16}V{t - 30}M{x - 3} {t - 26}H{x + 3}", line=G, width=1.300) + path(f"M{x - 1} {t - 24}h-10v8h10z", S, width=.5) + path(f"M{x - 6} {t - 24}v8M{x - 11} {t - 20}h10", line=R, width=1.300) for x, t in ((-19, -28), (19, -28), (0, -38)))
    out += path("M-13 0V-18H13V0z" + teeth(-13, 13, -18, 5, 2.500), S, width=.6) + courses(-13, 13, -18, 0, S) + gate(0, 0, 8, 11, R)
    left = [(-2, 38), (-26, 30), (-37, 12), (-39, -14), (-37, -36), (-18, -50)]
    rings = branch(left, V, V, V, "olive", 5, 12) + M(branch(left, V, V, V, "oak", 5, 10))
    a = Arms(G, 4, "VILA DE MONFORTE")
    lay(a, [(rings, 50, 53, 96, 88), (bow(R, 1.500), 50, 99, 15)])
    keep_ = a.inside
    small = a.border(G, [], K, 26, 28, 48)
    a.inside = keep_
    lay(small, [(out, 50, 48, 80), crags([(-2, 104), (12, 92), (24, 80), (36, 76), (50, 80), (64, 74), (78, 82), (90, 92), (102, 100)], V, K, 5, 20, 2, 1.800)])
    return cloth("Q wg") + a.draw()


T["1211"] = monforte


def nisa():
    out = path("M-28 0L-26 -24H26L28 0z", G, width=.7) + courses(-26, 26, -24, 0, G) + path("M-27 -24H27V-26H-27z" + teeth(-27, 27, -26, 12, 2.500), G, width=.6) + "".join(turret(x, -27, t, w, G, G, 4) for x, t, w in ((-10, -38, 6), (10, -38, 6)))
    out += "".join(turret(x, -27, -47, 13, G, G, 5) for x in (-19, 0, 19)) + "".join(path(f"M{x - 1.500} -15h3v8h-3z", P, width=.5) for x in (-18, 18)) + gate(0, 0, 11, 15, P, False, G)
    tall = path("M-3 -13H3L2 -10H7V-13V-3V-6H2L4 13H-4L-2 -6H-7V-13L-6 -10H-2z", R, width=.5)
    cross = path("M-4 -15H4L2.200 -9.500H6L7.500 -11.500V-3.500L6 -5.500H2.200L4.500 15H-4.500L-2.200 -5.500H-6L-7.500 -3.500V-11.500L-6 -9.500H-2.200z", R, width=.6) + path("M0 -13V13M-6 -7.500H6", line=S, width=1.300)
    return arms("y", P, 4, "NOTÁVEL VILA DE NISA", (out, 50, 65, 54), (cross, 50, 18, 25), *[(star(6, S), x, 10, 10) for x in (32, 68)], (quinas(1, True), 32, 26, 17), (crescent(S, -60), 68, 26, 18))


T["1212"] = nisa


def ponte_de_sor():
    oak_ = trunk(20, 5, K, True, 4, 17, 3) + group(circle(0, 0, 17, V, .6) + "".join(group(turned(acorn(G, V, .9), 160 + i * 40), x, y) for i, (x, y) in enumerate(spots(28, 28, 11, 4))) + path("M0 14L-2 2L-10 -6M-2 2L6 -8M1 8L10 0", line=K, width=1.300), 0, -32)
    span = path("M-2 46H102V84H-2z", K, width=.6) + courses(-2, 102, 46, 84, K, 3.500, 7) + "".join(path(f"M{x - 7} 86V64a7 7 0 0 1 14 0V86z", G, width=.6) + path(f"M{x - 9} 86V64a9 9 0 0 1 18 0V86", line=S, width=.6) for x in (12, 31, 50, 69, 88)) + path("M-2 48H102", line=S, width=.5)
    return arms("G yk", G, 5, "PONTE DE SOR", *pair(oak_, 18, 23, 42), span, bars(84, 122, [B, S, B], 3.500, 2), folds="winged")


T["1213"] = ponte_de_sor


def portalegre():
    out = path("M9 92V74H12V13H30V54H70V13H88V74H91V92z", K, width=.4) + "".join(path(f"M{x0} {y}" + teeth(x0, x1, y, n, high) + "z", K, width=.3) for x0, x1, y, n, high in ((9, 32.500, 13, 4, 4), (67.500, 91, 13, 4, 4), (30, 70, 55, 9, 3.500))) + rect(9, 12, 23.500, 4, K, .2) + rect(67.500, 12, 23.500, 4, K, .2)
    return out + "".join(gate(x, y, 6.500, 9, G) for x in (21, 79) for y in (33, 56)) + gate(50, 92, 17, 29, G) + path("M46 79H52M47 79V83M50 76V92", line=K, width=1.200)


T["1214"] = lambda: arms("G ky", S, 5, "CIDADE DE PORTALEGRE", portalegre(), (quinas_of_old(1, True), 50, 26, 48))
T["1215"] = lambda: arms("y", B, 4, "SOUSEL", *[(turned(arrow(G), a), 50, 41, 56, 56) for a in (135, -135)], (bow(R, 1.400), 50, 39, 24), *[(bee(G), x, y, 22) for x, y in ((50, 15), (17, 40), (83, 40), (50, 68))], *[path(ripple(y, 3.500, 3) + ripple(y + 6, 3.500, 3, start=False, back=True) + "z", S, width=.4) for y in (82, 94, 106)])

# ---------------------------------------------------------------- Porto


def amarante():
    span = path("M-2 66H102V92H-2z" + teeth(-2, 102, 66, 17, 3.500), S, width=.7) + courses(-2, 102, 66, 92, S, 4, 8) + "".join(gate(x, 92, 12, 13, R, False, S) for x in (22, 50, 78)) + "".join(path(f"M{x - 4} 92V74L{x} 69L{x + 4} 74V92z", S, width=.6) for x in (36, 64))
    darts = "".join(turned(arrow(S, 26), a, 0, 12) for a in (-32, 32, 0)) + path("M-3 -1.500H3V2H-3z", G, width=.5)
    return arms("G gw", R, 5, "AMARANTE", (lion(S, R), 56, 33, 58), (turned(darts, -12), 38, 15, 23), span, bars(90, 122, [S, B, S, B, S], 3, 2.500), collar=True, folds="three")


T["1301"] = amarante
T["1302"] = lambda: arms("b", B, 4, "CONCELHO DE BAIÃO", (bunch(P, G), 50, 25, 32), *pair(cob(G, G), 22, 26, 34), (garland(spread=34, high=24, fill=G, fruit=G), 50, 60, 40, 84), *[path(ripple(y, 3.500, 2.500) + ripple(y + 7, 3.500, 2.500, start=False, back=True) + "z", S, width=.7) for y in (84, 98)], border=(G, around(small_tower(B, G), 15), 19, 23, 61))
T["1303"] = lambda: arms("G yp", S, 5, "FELGUEIRAS", path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft([(-10, -14), (16, 14), (34, 26), (44, 42), (64, 54), (76, 72), (96, 84), (110, 104)], 6)), line=K, width=19.500) + path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft([(-10, -14), (16, 14), (34, 26), (44, 42), (64, 54), (76, 72), (96, 84), (110, 104)], 6)), line=B, width=18), (bunch(), 74, 25, 42), (bunch(), 27, 82, 42), border=(K, [(turned(bee(G), a), x, y, 15) for x, y, a in ((10, 10), (37, 10), (63, 10), (90, 10), (9, 34), (91, 34), (9, 56), (91, 56), (14, 82), (86, 82), (32, 100), (68, 100)) and [(10, 10, 0), (37, 10, 0), (63, 10, 0), (90, 10, 0), (9, 34, 0), (91, 34, 0), (9, 56, 0), (91, 56, 0), (14, 82, 45), (86, 82, -45), (32, 100, 22), (68, 100, -22)]], 17, 18.500, 65), folds="winged")


def gondomar():
    one = path("M0 12C1 5 0 0 0 -4", line=G, width=1) + ear(G, 0, 3, None, 6) + "".join(turned(blade(11, 2, G), a, 0, 7) for a in (-60, -125, 160))
    return arms("G yb", K, 5, "MUNICÍPIO DE GONDOMAR", *[(turned(one, a + 95), 50 + 35 * math.sin(math.radians(a)), 57 - 37 * math.cos(math.radians(a)), 27, 27) for a in range(15, 375, 45)], (heart_of_filigree(), 50, 54, 47))


T["1304"] = gondomar
T["1305"] = lambda: arms("Q yp", K, 4, "VILA DE LOUSADA", ("".join(turned(cob(G, V, n=4), a, a * .95, abs(a) * .2) for a in (-24, 24, 0)), 50, 42, 66), (bow(R, 2.600), 50, 92, 40, 72), border=(S, around(bunch(leaves=2), 20), 26, 27, 48))
T["1306"] = lambda: arms("G br", G, 5, "MUNICÍPIO DA MAIA", chief(K, 36), (eagle_that_rises(), 50, 23, 26, 88), (three_ears(V, R), 50, 63, 54), (cross_pattee(), 17, 62, 27), (cross_of_malta(R), 84, 62, 27), *[path(ripple(y, 3, 2.500) + ripple(y + 6, 3, 2.500, start=False, back=True) + "z", c, width=.45) for y, c in ((89, B), (95, S), (101, B))])


def eagle_that_rises(fill=G):
    """Only its head and wings: the rest is behind the line below it."""
    out = "".join(group(wing_up(fill, K, [(4, -8), (16, -16), (30, -20), (44, -22)], (-20, 100), long=17, n=10), 0, 0, s, 1) for s in (1, -1))
    return out + piece(fill, [(-5, -12), (-8, -4), (-6, 6)], [(-6, 6), (6, 6)], [(6, 6), (8, -4), (5, -12)], [(5, -12), (-5, -12)], width=.6) + group(head_of_eagle(fill, fill, K), 0, -6)


def marco():
    span = path("M-2 50H102V81H-2z" + teeth(-2, 102, 50, 23, 3), S, width=.7) + courses(-2, 102, 50, 81, S, 3.500, 7) + path("M-2 59H102", width=.6) + "".join(gate(x, 82, 9, 20, K, False, S) for x in (8, 22, 36, 50, 64, 78, 92))
    return arms("G wk", K, 5, "MARCO DE CANAVESES", (spouting(), 50, 27, 44, 86), span, bars(80, 122, [S, B, S], 4, 2))


T["1307"] = marco
T["1308"] = lambda: arms("G gw", S, 5, "CIDADE DE MATOSINHOS", bars(2, 122, [V, S, V, S, V, S, V, S, V, S, V, S, V, S], 2.500, 3.500), *[(old_dolphin(), x, y, 48) for x, y in ((23, 28), (76, 28), (50, 80))])


def ferreira():
    return arms("G gy", K, 5, "PAÇOS DE FERREIRA", *[(cob(), x, y, 23) for xs, y in (((11, 31, 50, 69, 89), 14), ((20, 40, 60, 80), 40), ((11, 31, 50, 69, 89), 66), ((20, 40, 60, 80), 92)) for x in xs], (cross_pattee(), 50, 54, 68))


T["1309"] = ferreira
def long_bunch(fruit=P):
    """A narrow bunch of grapes that hangs from 0, 0. 20 wide, 32 high."""
    out = path("M0 -3V4", line=V, width=1.300)
    for y, xs in ((29, (0,)), (25.500, (-1.500, 2)), (22, (-3.500, .500, 4)), (18.500, (-5, -1.200, 3, 6)), (15, (-6.500, -2.500, 1.500, 5.500)), (11.500, (-8, -4, 0, 4, 8)), (8, (-6.500, -2.500, 2, 6)), (4.500, (-4, 0, 4))):
        for x in xs:
            out += circle(x, y, 2.500, fruit, .45, BLACK) + path(f"M{f(x - 1.500)} {f(y - .3)}q.1 -1 1.100 -1.300", line="#a878bd", width=.4)
    return out


def paredes():
    r = random.Random(9)
    top = 90
    ground_ = path("M-6 103C10 101 22 97 34 93C44 89.500 56 89.500 66 93C78 97 90 101 106 102V122H-6z", V, width=.8)
    for i in range(17):  # dark folds that follow the slope
        x, y = r.uniform(12, 88), r.uniform(94, 113)
        y += abs(x - 50) * .14
        k = (x - 50) / 50 * .45
        w = r.uniform(5, 9)
        ground_ += tube([(x - w, y - k * w + 1), (x - w * .3, y - k * w * .3 - .8), (x + w * .3, y + k * w * .3 + .6), (x + w, y + k * w)], [.3, r.uniform(1.100, 2), r.uniform(1, 1.700), .2], K, 0)[0]
    crown_ = group(ragged_crown(93, 39, K, K, random.Random(5), 50, 0), 50, 23) + group(ragged_crown(89, 34, V, V, random.Random(12), 50, 0), 50, 21.500)
    for x, y in spots(86, 34, 34, 11):  # gaps in the leaves near the edge
        if (x / 40) ** 2 + (y / 15) ** 2 > .55:
            crown_ += turned(path("M-2.500 0Q-1 -1.800 .5 -.6Q1.800 -1.500 2.600 .3Q1 1.500 -.3 .8Q-1.500 1.700 -2.500 0z", K, width=0), r.uniform(0, 180), 50 + x, 22 + y)
    bole = boughs_to([(33, 25, .9), (43, 17, .9), (56, 15, .9), (66, 25, .9)], K, r, 8.500, (50, 95), (50, 42))
    apples = "".join(circle(x, y, 3, G, .45) for x, y in ((14, 20), (21, 13), (22, 24), (13, 30), (28, 33), (31, 18), (30, 9), (39, 11), (38, 25), (49, 7), (58, 9), (65, 16), (61, 27), (72, 9), (75, 20), (72, 30), (82, 14), (85, 24), (80, 32)))
    leaf_ = lambda x, y, a, k: group(turned(vine_leaf(V), a), x, y, k)
    stem_ = lambda points, w=1.700: path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(points, 8)), line=K, width=w + 1) + path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(points, 8)), line=V, width=w)
    behind = stem_([(56.500, 64), (50, 59), (44, 52), (38, 46.500), (28, 46), (19, 50)])
    front = stem_([(39, 97), (41, 88), (47, 82.500), (55, 77.500), (58.500, 71), (56, 63.500), (52, 60.500)]) + stem_([(45, 53), (49, 48), (57, 45), (68, 46), (77, 50), (82, 54)])
    curls = stem_([(34, 46), (31, 40.500), (25, 41), (25.500, 45), (28.500, 43.500)], .8) + stem_([(70, 46.500), (74, 42), (79, 43), (78, 46.500), (75.500, 45)], .8) + stem_([(58.500, 71), (63, 69), (66, 72), (63.500, 74)], .8)
    leaves_ = leaf_(44, 82, -95, 1.050) + leaf_(57.500, 74.500, 118, 1.100) + leaf_(57, 46, 165, .7) + leaf_(37, 49, 170, .6)
    ends = "".join(group(long_bunch(), x, 54, .95) + leaf_(x - 3, 51, -118, 1.300) + leaf_(x + 3, 51, 118, 1.300) for x in (20.500, 79.500))
    return arms("G gp", S, 5, "MUNICÍPIO DE PAREDES", crown_ + behind + bole + apples + ground_ + front + curls + leaves_ + ends)


T["1310"] = paredes
T["1311"] = lambda: arms("G wr", B, 5, "PENAFIEL", (eagle(G, K, K, pose="up"), 50, 57, 106, 96), (cross_of_christ(), 50, 55, 29), *[(sword(S, S), x, 52, 82) for x in (13, 87)])
T["1313"] = lambda: arms("G wb", B, 5, "PÓVOA DE VARZIM", (rosary_anchor(), 50, 58, 104), (sun(visage=False), 17, 15, 24), (crescent(S, -90), 84, 15, 21), ink=G)
T["1314"] = lambda: arms("y", B, 5, "SANTO TIRSO", (lion(G, G), 57, 47, 88), (crosier(), 20, 46, 84), path(ripple(92, 4, 1.500) + ripple(107, 4, 1.500, start=False, back=True) + "z", S, width=.6), "".join(path(ripple(y, 3, 2.500), line=B, width=.6) for y in (95.500, 98, 100.500, 103)))


def valongo():
    out = "".join(turned(ear(V, 34, 26, None, 7), a, 0, 0) for a in (-26, 26, -13, 13, 0)) + "".join(path(f"M0 0L{x} 22", line=V, width=1.300) for x in (-9, -5, -2, 2, 5, 9)) + path("M-9 -2.500C-5 -4 5 -4 9 -2.500V1.500C5 0 -5 0 -9 1.500z", G, width=.6)
    stone = f'<ellipse cx="3" rx="12.500" ry="19" fill="{G}" stroke="{K}" stroke-width=".8"/><ellipse rx="12.500" ry="19" fill="{K}" stroke="{G}" stroke-width=".5"/>' + path("M-1.200 -3h2.400v6h-2.400z", G, width=0)
    return arms("G kg", S, 5, "MUNICÍPIO DE VALONGO", (out, 50, 37, 70), (stone, 22, 46, 38), (M(stone), 78, 46, 38), *[path(ripple(y, 4, 2.500) + ripple(y + 9, 4, 2.500, start=False, back=True) + "z", B, width=.45) for y in (76, 92)])


T["1315"] = valongo


def conde():
    ship_ = path("M-6 -8L-14 -54M10 -8L8 -50M28 -14L26 -36", line=K, width=1.800) + path("M-6 -8L-14 -54", line=G, width=1) + strokes([(-20, -8), (-12, -44), (0, -8)], [(8, -48), (-2, -8)], [(8, -48), (20, -10)], line=G, width=.5)
    for (ax, ay), (bx, by) in (((-26, -9), (22, -72)), ((2, -11), (40, -58)), ((18, -13), (56, -42))):
        ship_ += piece(G, [(ax, ay), (bx, by)], [(bx, by), (bx - 5, by + 24), (bx - 14, by + (ay - by) * .86)], [(bx - 14, by + (ay - by) * .86), (ax + 10, ay - 2), (ax, ay)], width=.6) + strokes([(ax + (bx - ax) * .5, ay + (by - ay) * .5), (ax + (bx - ax) * .55, ay + (by - ay) * .2)], [(ax + (bx - ax) * .75, ay + (by - ay) * .75), (ax + (bx - ax) * .7, ay + (by - ay) * .25)])
    ship_ += piece(R, [(-36, -11), (-22, -7), (0, -4), (18, -8), (20, -14), (40, -17)], [(40, -17), (39, -2), (34, 6)], [(34, 6), (0, 9), (-24, 6)], [(-24, 6), (-32, -2), (-36, -11)], width=.7) + strokes([(-32, -6), (0, 0), (38, -9)], [(-28, 0), (0, 5), (37, -2)], [(21, -11), (39, -13.500)], width=.5) + path("M-14 -54C-20 -52 -20 -58 -27 -54L-25 -45C-20 -48 -18 -44 -12.500 -46z", G, width=.6) + path("M-22 -2V4M-25 2C-23 6 -21 6 -19 2", line=K, width=1)
    return arms("G yr", K, 5, "VILA DO CONDE", bars(76, 122, [S, V, S, V, S, V, S, V], 3, 3), (ship_, 53, 50, 80, 90))


T["1316"] = conde


def gaia():
    out = path("M-17 0L-14 -20H14L17 0z", K, width=.3) + path("M-12 -20V-34H12V-20z" + teeth(-14, 14, -34, 6, 3), K, width=.3) + path("M-14 -33H14V-36H-14z", K, width=.2) + path("M-9 -35V-57H9V-35z" + teeth(-10.500, 10.500, -58, 5, 3), K, width=.3) + path("M-10.500 -56H10.500V-60H-10.500z", K, width=.2) + path("M-14 -19.500H14M-12 -31H12M-9 -54H9", line=S, width=.5)
    out += gate(0, 0, 9, 13, S) + "".join(path(f"M{x - 1.700} -28h3.400v4.500h-3.400z", S, width=.3) for x in (-5, 5)) + path("M-2.200 -47h4.400v6h-4.400z", S, width=.3)
    man = piece(R, [(-5, -62), (-6, -68), (-2, -72), (4, -71), (6, -64), (5, -62)], [(5, -62), (-5, -62)], width=.5) + tube([(3, -69), (-1, -67), (-5, -72)], [3, 2.500, 2], R, .4)[0] + circle(-.5, -75, 3, SKIN, .5) + piece(K, [(-2, -78), (2, -78.500), (4, -74), (4, -70)], [(4, -70), (1, -72), (0, -76), (-2, -78)], width=.2) + path("M-3 -74L-9 -76L-9.500 -72.500z", G, width=.5)
    return arms("G yk", S, 5, "VILA NOVA DE GAIA", *[(besants(11), x, 18, 29) for x in (18, 82)], (out + man, 50, 44, 82), *[(bunch(G, V, 2), x, 58, 33) for x in (18, 82)], *[path(ripple(y, 3.500, 3) + ripple(y + 7, 3.500, 3, start=False, back=True) + "z", B, width=.45) for y in (89, 103)])


T["1317"] = gaia


def trofa():
    out = ""
    for x, w, t in ((20, 9, 45), (80, 9, 45), (3, 8, 60), (97, 8, 60)):
        out += path(f"M{x - w / 2} 86V{t}H{x + w / 2}V86z", S, width=.6) + courses(x - w / 2, x + w / 2, t, 86, S, 2.800, 4) + path(f"M{x - w / 2 - 1.200} {t + 2}H{x + w / 2 + 1.200}V{t - 2}H{x - w / 2 - 1.200}z", S, width=.5) + "".join(path(f"M{u - 1.300} {t - 2}V{t - 4}L{u} {t - 9}L{u + 1.300} {t - 4}V{t - 2}z", S, width=.4) for u in (x - w / 2, x + w / 2))
    out += path("M24 78C40 74 60 74 76 78V81C60 77.500 40 77.500 24 81z", S, width=.5) + path("M-2 78H16V86H-2zM84 78H102V86H84z", S, width=.5)
    ropes = path("M24 48C34 72 44 74 50 74C56 74 66 72 76 48M16 48C10 60 4 66 -2 66M84 48C90 60 96 66 102 66", line=S, width=1.200)
    ropes += path("".join(f"M{x} {f(48 + 27 * (1 - ((x - 50) / 26) ** 2) ** .72)}V77" for x in range(27, 74, 3)) + "M13 54V78M10 58V78M7 61V78M87 54V78M90 58V78M93 61V78", line=S, width=.45)
    rye = "".join(turned(ear(G, 26, 5, None, 5), a, x, 0) for a, x in ((-78, 0), (-66, 0), (-54, 0), (-42, 0))) + "".join(path(f"M0 0L{x} 4", line=G, width=1.200) for x in (8, 5))
    return arms("G wb", V, 5, "TROFA", ropes, out, bars(84, 122, [S, B, S, B, S], 3, 2.500), (rye, 32, 27, 27), (M(rye), 68, 27, 27), (cog(), 50, 21, 29), (bow(S), 50, 40, 10), folds="winged")


T["1318"] = trofa

# ---------------------------------------------------------------- Santarém

def wave(y, high, colour, amp=3.500, n=2.500, line=.45):
    return path(ripple(y, amp, n) + ripple(y + high, amp, n, start=False, back=True) + "z", colour, width=line)


def waves(y, high, colours, amp=3.500, n=2.500, line=.45):
    return "".join(wave(y + i * high, high, c, amp, n, line) for i, c in enumerate(colours))


crow = lambda: fig.raven()
T["1401"] = lambda: arms("G yb", B, 5, "ABRANTES", (star(8, S, k=.42), 50, 49, 37), *[(lis(), x, y, 25) for x, y in ((50, 15), (14, 57), (86, 57), (50, 96))], *pair(crow(), 22, 21, 33), *pair(crow(), 29, 84, 33), folds="winged")
T["1402"] = lambda: arms("Q yk", S, 4, "VILA DE ALCANENA", (wide_tree(V, G, K, 90, 36, 68, 6, 18, lean=2, thick=9, reach=36, deep=22, size=2.300), 50, 55, 100, 98), *[(mallet(), x, 61, 36) for x in (17, 83)])


def almeirim():
    dart = path("M-1 -2H1V13L3 11.500L0 18L-3 11.500L-1 13z", G, width=.5) + "".join(path(f"M{s * .5} -10L{s * 5} -17V-10L{s * 1.500} -4z", G, width=.4) for s in (-1, 1)) + group(quina(few=True), 0, -6, 3)
    vine_ = bunch(P, V, 2, V)
    return arms("G yp", G, 5, "CIDADE DE ALMEIRIM", rect(31.500, -2, 37, 126, K, .7), (dart, 50, 17, 27), (eagle(G, G, G, pose="down"), 50, 55, 52, 42),
                *[path(f"M31.500 {y}q4.600 -5 9.250 0t9.250 0t9.250 0t9.250 0v{h}q-4.600 5 -9.250 0t-9.250 0t-9.250 0t-9.250 0z", c, width=.4) for y, h, c in ((87, 7, S), (94, 7, B), (101, 7, S))], *[(vine_, x, y, 28) for x in (16, 84) for y in (19, 77)], *pair(bugle(), 16, 48, 24))


T["1403"] = almeirim


def alpiarca():
    pine = trunk(44, 5, K, True, 5, 14, 5) + path("".join(f"M0 {y}l{s * 7} -5l{-s * 6} 1.500z" for y, s in ((-8, 1), (-13, -1), (-19, 1), (-24, -1), (-30, 1))), K, width=0) + group(crown_of_leaves(26, 46, V, DARK, 4, 11, 14), 0, -56) + "".join(circle(x, y - 56, 1.800, G, .4) for x, y in spots(17, 34, 6, 9))
    boughs = "".join(group(branch([(-4, 0), (6, -10), (13, -22), (16, -36)], V, K, V, "olive", 4.500, 7), 0, 0, s, 1) for s in (1, -1)) + group(bow(R), 0, -5, 1.500)
    return arms("Q gk", S, 4, "VILA DE ALPIARÇA", *pair(pine, 15, 44, 74), (bunch(P, V, 2, V), 50, 27, 43), (boughs, 50, 61, 43, 58), wave(88, 15, B, 4, 1.500), *[(trout(), x, y, 9) for x, y in ((21, 91), (47, 98), (77, 92))])


T["1404"] = alpiarca


def benavente():
    links = "".join(turned(path("M-3.200 -1.500C-3.200 -3.300 3.200 -3.300 3.200 -1.500V1C3.200 2.600 -3.200 2.600 -3.200 1z", R, width=.5), -12, 0, y) for y in [2.900 * i - 22 for i in range(17)]) + "".join(circle(0, y, 3.600, R, .6) + circle(0, y, 1.500, S, .5) for y in (-26, 27.500))
    flag_ = path("M0 -36C-3 -38 -3 -42 0 -42.500C3 -42 3 -38 0 -36M-1.700 -38H1.700V52H-1.700z", K, K, 1.600) + path("M5 -31H42V-8H5z", S, width=.8) + path("M5 -8L5 -17L12 -25L19 -17L26 -25L33 -17L40 -25L42 -23V-8z", V, width=.6)
    fringe = path("".join(f"M{f(5 + i * 2.640)} -31l1.300 -4l1.300 4zM{f(5 + i * 2.640)} -8l1.300 4l1.300 -4z" for i in range(14)) + "".join(f"M42 {f(-31 + i * 2.875)}l4 1.400l-4 1.400z" for i in range(8)), K, width=0) + path("M3 -31H5V-8H3z", K, width=0)
    return arms("Q wg", S, 4, "BENAVENTE", *[(links, x, 44, 59) for x in (12, 88)], (cross_fleury(V, long=16, foot=30, slim=2.600, inner=S), 52, 74, 63, 42), (fringe + flag_, 50, 50, 92), folds="winged")


T["1405"] = benavente


def cartaxo():
    q = [(68, 100), (50, 82), (35, 62), (33, 42), (42, 20), (58, 7), (74, 8), (82, 14)]
    stem = path(spline_(fig.soft(q, 5)), line=K, width=2.400)
    leaf = group(turned(vine_leaf(V), 180), 0, 0, .8)
    out = stem + group(stem, 100, 0, -1, 1)
    out += "".join(group(turned(vine_leaf(V), a), x, y, .85) for x, y, a in ((39, 15, 200), (62, 15, 160), (48, 27, 220), (55, 36, 150), (60, 80, 200), (47, 97, 200), (56, 96, 170), (41, 70, 120)))
    return arms("G wp", G, 5, "CARTAXO", out, (rose(R, R), 50, 51, 26), *[(besants(11), x, 51, 31) for x in (17, 83)], *[(bunch(c, V, 2, V), x, y, 28) for x, y, c in ((17, 20, S), (83, 20, P), (29, 86, P), (72, 86, S))])


T["1406"] = cartaxo


T["1407"] = lambda: arms("Q yp", S, 4, "VILA DA CHAMUSCA", (lion(P, B), 50, 50, 104), border=(K, [(pomegranate(G, R, G, down=True), x, y, 24) for x, y in ((13, 13), (87, 13))] + [(turned(pomegranate(G, R, G, down=True), a), x, 86, 26, 26) for x, a in ((22, 45), (78, -45))] + [(bunch(G, G, 2, G), x, y, 20) for x, y in ((50, 13), (12, 57), (88, 57), (50, 104))], 23, 25, 55))


def constancia():
    river = lambda d, w, c: path(d, line=c, width=w)
    ways = "M-4 84C12 80 26 82 36 90C46 98 54 98 64 90C74 82 88 80 104 84M50 96V126"
    out = river(ways, 18, K) + river(ways, 17.400, S) + river(ways, 8.800, B)
    crown_ = crown_of_leaves(84, 27, G, K, 9, 21, 60)
    return arms("Q yr", B, 4, "NOTÁVEL VILA DE CONSTÂNCIA", out, (trunk(46, 9, G, True, 3, 14, 4) + group(crown_, 0, -52), 50, 42, 74, 84), *[(pomegranate(G, R, G, down=True), x, 50, 27) for x in (22, 79)], *[(c, x, y, h) for c, x, y, h in ((trout(), 17, 82.500, 6.500), (M(trout()), 82, 82.500, 6.500), (turned(trout(), 90), 50, 108, 18))])


T["1408"] = constancia


def coruche():
    pine = path("M-1.600 0V-52H1.600V0z", K, width=.3) + "".join(tube(p, [2.500, 1.600, .4], K, .2)[0] for p in ([(0, 0), (-5, 3), (-9, 12)], [(0, 0), (-2, 6), (-4, 14)], [(0, 0), (2, 6), (1, 14)], [(0, 0), (6, 4), (8, 12)], [(-1, -1), (-7, 0), (-12, 5)], [(1, -1), (7, 0), (11, 5)])) + path("M-15 -57C-13 -50 -5 -50 0 -47C5 -50 13 -50 15 -57z", K, width=.3) + piece(V, [(-17, -61), (-12, -65), (0, -66), (12, -65), (17, -61)], [(17, -61), (15, -56), (6, -53), (0, -51), (-6, -53), (-15, -56), (-17, -61)], width=.6) + strokes([(-10, -61), (-4, -62), (2, -61)], [(4, -59), (9, -60)], line=DARK)
    return arms("g", G, 4, "VILA DE CORUCHE", *pair(pine, 18, 66, 72), *pair(owl(), 21, 20, 25), (cross_fleury(V, long=10), 50, 20, 31, 31), (tower(R, S, False, w=34, tall=62), 50, 72, 66))


T["1409"] = coruche
rail_ = lambda: piece(G, [(-7, -40), (7, -40)], [(7, -40), (7.500, -34), (6.500, -27)], [(6.500, -27), (2.200, -22), (2.500, -12), (5, -4), (14, -2)], [(14, -2), (14.500, 0), (-14.500, 0)], [(-14.500, 0), (-14, -2), (-5, -4), (-2.500, -12), (-2.200, -22), (-6.500, -27), (-7.500, -34), (-7, -40)], width=.5)
T["1410"] = lambda: arms("G rw", K, 5, "ENTRONCAMENTO", rect(47, 30, 6, 81, G, .5), circle(50, 22.500, 17.500, S, .7) + circle(50, 22.500, 14, R, .7), *[(rail_(), x, 66, 40) for x in (24, 76)])


def short_ear():
    return "".join(turned(ear(G, 0, 14, None, 6), a, a * .14, 0) for a in (-14, 14, 0)) + "".join(piece(G, [(0, 4), (s * 3, -3), (s * 8, -4), (s * 14, 5)], [(s * 14, 5), (s * 8, 0), (s * 4, 1), (0, 8)], [(0, 8), (0, 4)], width=.5) for s in (-1, 1)) + path("M-2 -1H2V8H-2z", G, width=.4)


T["1411"] = lambda: arms("Q yr", S, 4, "VILA DE FERREIRA DO ZÊZERE", rect(-2, 37, 104, 33, K, .7), (cross_pattee(), 25, 18.500, 32), (cross_of_christ(), 75.500, 18.500, 32), *[(short_ear(), x, 53.500, 30) for x in (19, 50, 81)], wave(84, 16, B, 3.500, 1.500, .7))


def golega():
    one = lambda n=9: ear(V, 7, 19, None, n)
    fan_ = "".join(turned(one(), a, 0, 0) for a in (-78, 78, -52, 52, 0)) + path("M-4 4L4 4L3 -4H-3z", V, width=.5)
    return arms("b", S, 4, "VILA DA GOLEGÃ", (fan_, 50, 28, 50, 96), (bow(R, 3), 50, 52, 12, 72), *[wave(y, 11, B, 3.500, 3.500) for y in (61, 81, 101)])


T["1412"] = golega


def macao():
    a = Arms(S, 4, "VILA DE MAÇÃO")
    a.add("".join(wave(y, 11, B, 3.500, 3.500) for y in (6, 27, 48, 68, 89, 109)), span=(0, 100))
    keep_ = a.inside
    small = a.border(S, [], R, 22, 25, 56)
    a.inside = keep_
    lay(small, [(bunch(G, G, 2, G), 50, 21, 38), *[(bee(G), x, 20, 25) for x in (17, 83)], (sheep(), 50, 79, 53)])
    return cloth("y") + a.draw()


T["1413"] = macao


def rio_maior():
    heap = lambda x: path(f"M{x - 19.500} 67L{x} 36L{x + 19.500} 67L{x} 76z", S, width=.7) + path(f"M{x} 36V76", width=.6)
    wheel_ = "".join(turned(path("M-2 -22h4v4h-4z", S, width=.4), a) for a in range(0, 360, 45)) + circle(0, 0, 18, "none", 3.600) + circle(0, 0, 18, "none", 2.600, S) + path("M0 -17V17M-17 0H17", line=BLACK, width=2) + path("M0 -17V17M-17 0H17", line=S, width=1.200) + circle(0, 0, 3, S, .6)
    return arms("G wg", K, 5, "CIDADE DE RIO MAIOR", path(ripple(69, 3, 2) + "V122H0z", V, width=.6), heap(26), heap(75), (f'<g transform="scale(.55 1)">{wheel_}</g>', 50, 28, 40), waves(83, 6, [S, B, S], 3.500, 2))


T["1414"] = rio_maior


def lean_ears(n=3, fill=G):
    return "".join(path(f"M{x} 0L{-x * .4} 20", line=fill, width=.8) + turned(ear(fill, 0, 5, None, 5), x * 2, x, 0) for x in ((-10, 0, 10) if n == 3 else (-5, 5)))


T["1415"] = lambda: arms("Q by", B, 4, "MUNICÍPIO DE SALVATERRA DE MAGOS", (on_leaf(P, G), 50, 27, 34), *[(lean_ears(), x, 26, 32) for x in (17, 83)], (bull(), 50, 76, 60, 84))


def santarem():
    wall = path("M-41 0L-37 -36H37L41 0z", S, width=.7) + courses(-38, 38, -36, 0, S)
    out = "".join(turret(x, -30, -66, 25, S, R, 6, head=2, flare=6, windows=((.38, 5, 11, (-.13, .13)),)) for x in (-26, 26)) + turret(0, -30, -88, 27, S, R, 5, head=2.500, flare=7) + wall
    out += "".join(gate(x, 0, 5, 12, R) for x in (-29, 29)) + "".join(gate(x, -23, 4.500, 8, R) for x in (-7, 7)) + gate(0, 0, 9, 13, R, False, S) + group(quinas_of_old(1, True), 0, -61, .95)
    return arms("G rw", B, 5, "SANTARÉM", (out, 50, 37, 72), wave(83, 15, S, 3, 3), collar=True, folds="low")


T["1416"] = santarem


def sardoal():
    crown_ = group(fig.open_crown(), 0, 0)
    small = path("M-9 -9H9V2C9 9 5 11 0 11C-5 11 -9 9 -9 2z", B, width=.7) + "".join(circle(x, y, 2.300, S, .5) for x, y in ((-4, -4.500), (4, -4.500), (0, 0), (-4, 4.500), (4, 4.500)))
    return arms("Q wg", S, 4, "SARDOAL", *[(lis(R), x, y, 30) for x, y in ((18, 19), (81, 19), (50, 91))], (small, 50, 25, 20), (crown_, 50, 9, 12), (lizard(), 49, 55, 38, 78))


T["1417"] = sardoal


def tomar():
    out = turret(0, -30, -66, 24, K, S, 5, False, 2, 7, slant=1) + turret(0, 0, -32, 28, K, S, 6, False, 2, 6, slant=3)
    light = lambda x, y: circle(x, y, 2, S, .3) + path(f"M{x} {y - 2}V{y - 8}M{x - 2} {y - 5.500}H{x + 2}", line=S, width=.9)
    out += gate(0, 0, 9.500, 19, S, False, K) + gate(0, -38, 5, 9, S, False, K) + "".join(light(x, y) for x, y in ((-6, -48), (6, -48), (-9, -12), (9, -12)))
    rows = "".join(path(f"M{x} {y}q3 -2.500 6 -1q-2 3 -6 1z", B, width=.2) for x, y in ((24, 88), (36, 91), (48, 88), (60, 91), (72, 88), (18, 92), (30, 95), (44, 96), (56, 95), (70, 94), (80, 91)))
    return arms("G rk", G, 5, "TOMAR", (cross_pattee(), 19, 27, 32), (cross_of_christ(), 80, 27, 31), crags([(-2, 88), (12, 82), (24, 76), (36, 74), (50, 76), (62, 73), (76, 77), (88, 82), (102, 88)], V, K, 4, 24, 1, 1.500), (out, 50, 41, 72), wave(83, 13, S, 3, 2.500), rows)


T["1418"] = tomar


def mailed_arm():
    out = tube([(9, 0), (-2, -8), (-6, -13), (-3, -20), (0, -25)], [9, 8, 7.500, 6, 5], S, .6)[0] + strokes([(4, -7), (8, -1)], [(-1, -11), (2, -4)], [(-9, -14), (-3, -12)], [(-7, -18), (-1, -16)], width=.5)
    return path("M-13 -20L13 -32", line=K, width=2.400) + path("M-13 -20L13 -32", line=G, width=1.500) + turned(f'<ellipse rx="6" ry="3.200" fill="{G}" stroke="{K}" stroke-width=".6"/>' + path("M-3 -2.500V2.500M0 -3V3M3 -2.500V2.500", width=.4), -25, 15, -33) + out + circle(0, -26.500, 3, S, .6) + path("M-2.500 -27H2.500M-2.500 -25.500H2.500", width=.4)


T["1419"] = lambda: arms("G yg", R, 5, "TORRES NOVAS", path("M-2 94C14 90 24 89 36 89C48 89 56 92 66 90C78 88 90 91 102 94V122H-2z", "#a5672f", width=.6), (mailed_arm(), 46, 23, 29), (three_gates(G, V, 56), 50, 63, 54), waves(94, 5, [S, B, S], 3, 2.500))


def barquinha():
    olive = trunk(30, 7, G, True, 3, 14, 3) + group(crown_of_leaves(35, 32, G, K, 6, 19, 0) + path("".join(f"M{f(x)} {f(y)}l1.500 -1.800l1.500 1.800l-1.500 1.800z" for x, y in spots(29, 27, 42, 3)), K, width=0), 0, -38)
    return arms("Q wk", B, 4, "VILA NOVA DA BARQUINHA", wave(88, 7, S), wave(102, 7, S), *[(olive, x, 38, 65) for x in (21, 78)], *[(cask(), x, 51, 19) for x in (10, 90)], (barge(), 49, 58, 86))


T["1420"] = barquinha


def ourem():
    curls = "".join(tube([(s * 2, 0), (s * 14, 12), (s * 26, 10), (s * 32, 0), (s * 27, -4), (s * 24, 2)], [8, 8, 6, 5, 4, 3], R, .4)[0] + tube([(s * 1, 2), (s * 12, 20), (s * 5, 30), (s * 3, 38), (s * 8, 40), (s * 8, 35)], [8, 8, 5, 4, 3, 2], R, .4)[0] for s in (-1, 1))
    crown_ = path("M-13 3L-15 -8L-10 -3L-7 -9L-2 -3L1 -10L4 -3L9 -9L12 -3L17 -8L15 3C8 6 -6 6 -13 3z", G, width=.7) + path("M-13 0C-6 3 8 3 15 0", width=.5)
    shield_ = path("M-17 -20H17V-2C17 12 8 18 0 23C-8 18 -17 12 -17 -2z", S, width=.8) + group(quinas_of_old(1, False), 0, -2, 1.350)
    claws = "".join(tube([(s * 22, 2), (s * 20, -5), (s * 15, -9 + 4 * i)], [4.500, 3, 1.500], K, .4)[0] for s in (-1, 1) for i in range(3)) + "".join(tube([(s * 23, 12), (s * 22, 2)], [6, 4.500], K, .4)[0] for s in (-1, 1))
    bird = eagle(R, K, K, pose="up")
    head = piece(R, [(-9, -14), (-9, -30), (-4, -40), (3, -41), (8, -38)], [(8, -38), (14, -28), (13, -14)], [(13, -14), (-9, -14)], width=.5) + strokes([(4, -37), (6, -30), (4, -24)], [(8, -35), (10, -28), (8, -22)], [(-3, -28), (-1, -24), (-3, -20)], line=ink(R)) + "".join(path(f"M{x} {y}l5 -1l-3 4z", R, width=.4) for x, y in ((9, -37), (12, -32), (13, -26), (13, -20)))
    head += path("M-6 -31C-10 -27 -14 -30 -18 -27C-22 -29 -20 -35 -16 -32", line=K, width=2.400) + path("M-6 -31C-10 -27 -14 -30 -18 -27C-22 -29 -20 -35 -16 -32", line=R, width=1.500) + piece(K, [(-3, -39), (-8, -39), (-11, -34), (-10, -28)], [(-10, -28), (-7, -32.500), (-1, -32)], [(-1, -32), (-3, -39)], width=.3) + circle(1, -36, 1.400, WHITE, .4) + circle(.800, -36, .7, K, 0)
    return arms("G wr", S, 5, "MUNICÍPIO DE OURÉM", (curls, 50, 91, 46), (bird, 50, 52, 124, 112), (head, 48, 18, 27), (crown_, 50, 32, 13), (shield_, 50, 59, 41), (claws, 50, 56, 26))


T["1421"] = ourem

# ---------------------------------------------------------------- Setúbal


def alcacer():
    tufts = "".join(group("".join(turned(blade(7.500, 2, V), a) for a in (-80, -50, -20, 15, 45, 75, 110, -115)), x, y, k) for x, y, k in ((25, 39, .8), (43, 41, .7), (9, 54, .8), (25, 57, .9), (67, 47, .7), (81, 40, .9), (12, 74, 1), (93, 83, .8), (92, 60, .7)))
    return arms("r", G, 5, "ALCÁCER DO SAL", (castle(R, S, False, windows=1, w=66, tall=56), 50, 21, 37), path("M-4 78L3 64L10 60L16 52L26 47L32 41L42 38L50 36L60 38L70 41L78 48L84 54L92 62L104 78V122H-4z", K, width=.4), tufts, *[(santiago(R, blade=36), x, 28, 43) for x in (15, 85)], (quinas(1, True), 50, 17, 13), waves(95, 4.600, [B, S, B, S, B, S], 2.500, 3), (caravel(G, K, S, K, flag=S), 50, 70, 60, 86))


T["1501"] = alcacer


def alcochete():
    arm = piece(R, [(-5.500, -14), (-7, -21), (-13, -25)], [(-13, -25), (-10, -30), (-5, -28)], [(-5, -28), (-7, -34), (0, -46)], [(0, -46), (7, -34), (5, -28)], [(5, -28), (10, -30), (13, -25)], [(13, -25), (7, -21), (5.500, -14)], [(5.500, -14), (-5.500, -14)], width=.6)
    cross = "".join(turned(arm, a) for a in (0, 90, 180, 270)) + "".join(turned(group(shell(G), 0, -18, .3), a) for a in (0, 90, 180, 270)) + circle(0, 0, 14, G, 0) + group(circle(0, 0, 11, G, .5) + armillary(), 0, 0, 1.150)
    return arms("Q yr", S, 4, "VILA DE ALCOCHETE", *[(bunch(P, V, 2, V), x, y, 28) for x in (18, 80) for y in (21, 70)], (cross, 50, 43, 77), waves(87, 9, [B], 3.500, 3), waves(104, 9, [B], 3.500, 3))


T["1502"] = alcochete


def almada():
    out = "".join(turret(x, -36, -76, 16, G, R, 4, head=1.800, flare=6) for x in (-20, 20)) + turret(0, -36, -83, 18, G, R, 5, head=1.800, flare=6)
    out += path("M-36 0L-34 -34H34L36 0z", G, width=.7) + courses(-34, 34, -34, 0, G) + path("M-35 -34H35V-37H-35z" + teeth(-35, 35, -37, 13, 3.500), G, width=.6) + gate(0, 0, 12, 22, R, False, G) + "".join(gate(x, -14, 10, 9, R, False, G) for x in (-22, 22))
    out += "".join(group(besants(11), x, -56, .55) for x in (-20, 20)) + group(santiago(R, blade=34), 0, -60, .55)
    return arms("G by", B, 5, "CIDADE DE ALMADA", (out, 50, 40, 73), crags([(-2, 86), (12, 80), (24, 74), (36, 70), (50, 68), (64, 71), (78, 74), (90, 80), (102, 86)], K, "#9aa58a", 7, 34, 2, .6), waves(83, 11, [S, B, S], 3.500, 2))


T["1503"] = almada


def barreiro():
    rope_ = lambda p: path(spline_(fig.soft(p, 6)), line=K, width=4.400) + path(spline_(fig.soft(p, 6)), line=V, width=3.400)
    line = [(-2, 52), (12, 54), (26, 52), (40, 44), (56, 38), (70, 38), (77, 45), (72, 53), (60, 55), (44, 48)], [(44, 48), (30, 40)], [(102, 48), (88, 48), (74, 49), (60, 52), (46, 57), (32, 56), (25, 48), (30, 40), (42, 40), (54, 46), (64, 52)]
    knot_ = rope_(line[0][:10]) + rope_(line[2])
    marks = "".join(path(f"M{f(a[0] - .9)} {f(a[1] - 1.500)}l1.800 3", line=K, width=.6) for l in (line[0], line[2]) for a in fig.soft(l, 6)[::1])
    return arms("G rk", S, 5, "CIDADE DO BARREIRO", (wheel(V), 18, 23, 31), (santiago(P, blade=32), 50, 21, 40), (bunch(P, V, 2, V), 83, 21, 35), knot_ + marks, waves(95, 5, [B, S, B, S], 2.500, 2.500), (muleta(), 48, 78, 45, 72), folds="winged")


T["1504"] = barreiro


def grandola():
    stump = lambda: path("M-6 0L-5 -14H5L6 0zM-6 -14V-17H6V-14zM-4.500 -17L-4 -26H4L4.500 -17z", K, width=.2) + path("M-6 -26V-31H-3V-29H-1.500V-31H1.500V-29H3V-31H6V-26zM-7 -16V-19H7V-16z", K, width=.2) + gate(0, 0, 4.500, 7, S) + gate(0, -19, 2.600, 4.500, S)
    oak_ = trunk(30, 5, K, True, 5, 15, 2) + group(crown_of_leaves(38, 34, DARK, K, 5, 17, 0) + "".join(turned(blade(5.500, 1.700, V, toothed=2), (i * 137) % 360, x, y) for i, (x, y) in enumerate(spots(36, 32, 60, 4))), 0, -36)
    return arms("Q yk", S, 4, "VILA DE GRÂNDOLA", *[(stump(), x, 18, 29) for x in (13, 87)], *[(oak_, x, 61, 53, 41) for x in (20, 80)], (santiago(R, blade=40), 50, 32, 60), (fig.pelican(), 50, 23, 24), (boar(), 50, 74, 23, 45), wave(90, 13, B, 3.500, 1.500, .7))


T["1505"] = grandola
T["1506"] = lambda: arms("Q yg", S, 4, "VILA DA MOITA", *[(on_leaf(), x, 17, 30) for x in (20, 80)], (santiago(P, blade=44), 50, 20, 37), (wide_tree(V, G, K, 88, 42, 47, 8, 32, stems=3, reach=30, deep=15, thick=7, size=2, square=.68), 50, 78, 88, 86))


def montijo():
    corn = "".join(turned(ear(G, 15, 7, None, 6), a, x, 0) for a, x in ((-15, -3), (15, 3), (-7, -1.500), (7, 1.500), (0, 0))) + "".join(path(f"M{x} 2L{x * 1.500} 10", line=G, width=1.100) for x in (-2, 0, 2))
    corn += "".join(group(turned(blade(17, 4.500, V), -112), s_ * 2, 2.500, s_, 1) for s_ in (1, -1)) + group(bow(R), 0, 2, .75)
    # a rudder: a straight post at the top that swells into a round blade, three iron bands, and its tiller
    wood = piece(K, [(20.500, 24), (24.500, 32), (29, 40.500), (29.300, 46), (27.500, 53), (29.800, 60.500), (36, 65), (43.500, 64), (49, 58.500)], [(49, 58.500), (45.500, 54)], [(45.500, 54), (40.500, 51.500), (38.300, 46), (38, 40), (33, 31.500), (28.500, 21)], [(28.500, 21), (20.500, 24)], width=.5)
    iron = turned(path("M-4.700 4V-1.500C-4.700 -6.500 4.700 -6.500 4.700 -1.500V4z", G, width=.55) + circle(0, -.500, 1.300, G, .45), -26, 24, 20.500)
    iron += turned(path("M-5.800 -2.600H5.600V2.600H-5.800z", G, width=.55) + circle(-3, 0, .600, K) + circle(2.900, 0, .600, K), -27, 32.500, 37.300) + turned(path("M-5.500 -2.500H5.300V2.500H-5.500z", G, width=.55) + circle(-3, 0, .600, K) + circle(2.700, 0, .600, K), -33, 43, 59.500)
    tiller = path("M15.500 26.500L42 9.500", line=K, width=1.500) + f'<g transform="translate(43.500 8.500) rotate(-32)"><ellipse rx="3.300" ry="2" fill="{K}"/></g>'
    one = wood + iron + tiller
    hill_ = path("M-4 88C18 87 32 82 41 74C45 70 48 65.500 50 65C52 65.500 55 70 59 74C68 82 82 87 104 88V122H-4z", V, width=.9) + path("M12 85.500C22 82 30 82.500 37 82C31 84 24 84 20 86.500zM62 80C70 83 78 85 86 85.500C76 87 68 85 62 80z", K, width=0)
    return arms("G yg", S, 5, "CIDADE DE MONTIJO", hill_, one, group(one, 100, 0, -1, 1), (santiago(R, blade=42), 50, 33, 56, 34), *[(corn, x, 61, 35) for x in (14.500, 85.500)], waves(91, 5.500, [S, B, S, B, S], 3.500, 2.500))


T["1507"] = montijo


def palmela():
    fist = tube([(1, 20), (2, 8), (1, 0)], [15, 14, 13], SKIN, .5)[0] + "".join(tube([(4, y), (-3, y - .5), (-6, y + 1.500)], [4, 4, 3], SKIN, .4)[0] for y in (-5, -1.500, 2, 5.500)) + tube([(6, 6), (7, -4), (5, -12)], [5, 4.500, 3.500], SKIN, .45)[0]
    cross = santiago(P, blade=44) + group(shell(G), 0, -2, .42)
    leaf = "".join(turned(blade(15, 4, V), s * (22 + 3 * (i % 3)) - 90, 0, 6 - i * 4.500) for i in range(11) for s in (-1, 1)) + turned(blade(16, 4, V), -90, 0, -42)
    q_ = quina()
    return arms("p", G, 4, "VILA DE PALMELA", *[(cross, x, 35, 46) for x in (15, 85)], *[(c, x, y, h) for c, x, y, h in ((q_, 50, 13, 12), (q_, 50, 29, 12), (q_, 50, 46, 12), (turned(q_, -90), 36, 29.500, 9.500), (turned(q_, 90), 64, 29.500, 9.500))], *[(tower(R, G, False, windows=1, w=30, tall=36), x, 84, 24) for x in (26, 74)], (path("M0 14V-40", line=K, width=1.300) + leaf + fist, 50, 90, 60))


T["1508"] = palmela
T["1509"] = lambda: arms("G rw", B, 5, "SANTIAGO DO CACÉM", (rider(S, R, badge=group(santiago(R, blade=30), 0, -2, .4)), 50, 43, 76, 66), (fallen(), 50, 92, 24, 72))


def seixal():
    ship_ = path("M4 -8V-52M-14 -8L-34 -58M-2 -6L28 -44M4 -50L30 -10M4 -50L-20 -8", line=B, width=1.800)
    ship_ += piece(S, [(-34, -56), (-44, -48), (-62, -36)], [(-62, -36), (-46, -38), (-26, -36)], [(-26, -36), (-34, -56)], width=.6) + piece(S, [(-60, -33), (-48, -34), (-36, -30)], [(-36, -30), (-44, -14)], [(-44, -14), (-48, -24), (-60, -33)], width=.5) + piece(S, [(-30, -50), (-10, -42), (2, -40)], [(2, -40), (-6, -28), (-10, -10)], [(-10, -10), (-26, -10), (-40, -16)], [(-40, -16), (-28, -30), (-30, -50)], width=.6)
    ship_ += piece(S, [(42, -72), (30, -50), (10, -30), (-8, -8)], [(-8, -8), (10, -14), (36, -10)], [(36, -10), (34, -40), (42, -72)], width=.6) + strokes([(26, -42), (30, -26), (28, -12)], [(-20, -44), (-16, -28), (-20, -12)], width=.5) + path("M-10 -4L44 -74M-12 -46L22 -4", line=B, width=1.800) + piece(S, [(44, -52), (56, -34), (64, -24)], [(64, -24), (52, -22), (42, -14)], [(42, -14), (46, -32), (44, -52)], width=.5)
    ship_ += piece(G, [(-32, -8), (-14, -5), (10, -4), (34, -6), (58, -14)], [(58, -14), (44, -3), (34, 3)], [(34, 3), (0, 4), (-20, 2)], [(-20, 2), (-32, -8)], width=.7) + strokes([(-29, -5), (0, -.5), (36, -2), (54, -11)], line=B, width=2)
    tools = turned(axe(), 58, 0, 0) + turned(M(axe()), -58, 0, 0) + path("M-1.600 -14H1.600V28H-1.600zM-11 -20H11V-13H-11zM-13 -19H-11V-14H-13zM11 -19H13V-14H11z", G, width=.6)
    pebbles = "".join(path(f"M{f(x)} {f(y)}l{f(5)} -4l6 1l2 5l-4 4l-7 0z", S, width=.6) for x, y in ((12, 112), (23, 110), (34, 113), (45, 110), (56, 113), (67, 110), (78, 112), (28, 118), (40, 120), (52, 119), (64, 118)))
    return arms("G yb", R, 5, "SEIXAL", (tools, 50, 24, 44), rect(-2, 100, 104, 24, S, .4) + pebbles, waves(88, 7, [B, S, B], 3, 2.500), (ship_, 50, 67, 50, 94), folds="winged")


T["1510"] = seixal


def sines():
    check = ""
    for i in range(3):
        for j in range(6):
            x, y, w = (0, 32.500, 67)[i], j * 16.300 + (0 if i == 1 else 16.300) - 16.300, 34
            if j % 2 == 0:
                check += rect(x, y + 0, w, 16.300, R, .3) + rect(x, y + 3.300, w, 3.200, S, .3) + rect(x, y + 9.700, w, 3.200, S, .3)
    out = "".join(turret(x, -20, -54, 17, S, R, 5, head=1.700, flare=5, windows=((.55, 2.800, 10),)) for x in (-32, 32)) + turret(0, -20, -68, 19, S, R, 6, head=1.700, flare=6) + path("M-43 0V-20H43V0z", S, width=.7) + path("M-24 -20H-9V-24H-24z" + teeth(-23, -9, -24, 3, 2.500) + "M9 -20H24V-24H9z" + teeth(9, 23, -24, 3, 2.500), S, width=.6) + courses(-43, 43, -20, 0, S) + gate(0, 0, 9, 14, R, False, S) + group(santiago(R, blade=44), 0, -46, .46)
    return arms("G wr", G, 5, "SINES", check, (out, 50, 42, 70), waves(75, 7.300, [V, S, V, S, V, S], 3, 3))


T["1513"] = sines

# ---------------------------------------------------------------- Viana do Castelo


def arcos():
    q = " ".join(("M" if i == 0 else "L") + f"{f(x)} {f(y)}" for i, (x, y) in enumerate(fig.soft([(-10, -6), (6, 8), (18, 13), (30, 32), (44, 48), (60, 58), (72, 74), (86, 82), (108, 104)], 6)))
    corn = "".join(turned(cob(G, G, n=4), a, a * .5, abs(a) * .1) for a in (-26, 26, 0)) + group(bow(V, 1.300), 0, 8)
    return arms("y", R, 4, "VILA DE ARCOS DE VALDEVEZ", path(q, line=K, width=27) + path(q, line=S, width=26) + path(q, line=K, width=9.600) + path(q, line=B, width=8.800), (bunch(G, G, 2, G), 77, 23, 38), (corn, 20, 79, 39), (besants(11), 50, 57, 42))


T["1601"] = arcos


def caminha():
    out = ""
    for x, t, w in ((18, 28, 19), (82, 28, 19), (50, 20, 24)):
        out += turret(x, 88 if w < 20 else 88, t, w, S, R, 6, head=1.500, flare=5, windows=(((.62, 1.800, 9), (.42, 1.800, 9)) if w < 20 else ((.78, 1.800, 8), (.4, 1.800, 8))), gates=(((w * .5, 20 if w < 20 else 18)),)) + path(f"M{x + w / 2} {t + 6.600}l5 -2V{86}l-5 2z", S, width=.6) + courses(x + w / 2, x + w / 2 + 5, t + 7, 87, S, 3, 3)
        out += path(f"M{f(x - w * .25)} 88V{f(74)}l3 -4V88z", K, width=.2)
    out += path("M44 20V13H56V20z" + teeth(44, 56, 13, 4, 2.500), S, width=.6) + courses(44, 56, 13, 20, S) + circle(50, 27, 3.500, S, .8) + path("M50 27V24.700M50 27L52 27.500", width=.6) + path("M47.500 52h5v4c0 2 -1.500 2.500 -2.500 3c-1 -.5 -2.500 -1 -2.500 -3z", S, width=.8) + path("M50 53v5M48 55h4", width=.7)
    ground_ = "".join(path(f"M{x - 17} 96C{x - 14} 86 {x - 6} 85 {x} 85C{x + 8} 85 {x + 14} 88 {x + 17} 96z", K, width=.3) for x in (18, 50, 82))
    return arms("Q wr", R, 4, "CAMINHA", out, ground_, "".join(gate(x, 88, w, h, R) for x, w, h in ((19, 6.500, 14), (81, 6.500, 14), (50, 8, 14))), waves(90, 9.500, [S, B, S, S], 4, 2.500))


T["1602"] = caminha
T["1603"] = lambda: arms("r", S, 4, "VILA DE MELGAÇO", path("M-4 104L14 88L30 68H70L86 88L104 104V122H-4z", K, width=.4), (castle(R, S, windows=1, w=52, tall=52), 50, 49, 38), *pair(M(lion(R, R)), 18, 45, 82, True), (besants(11), 50, 15, 26), waves(89, 6.500, [S, B, S], 3, 2.500))


def moncao():
    lady = piece(G, [(-7, 0), (-6, -8), (-11, -11), (-22, -14), (-24, -18)], [(-24, -18), (-20, -19), (-8, -17), (0, -18), (8, -17), (20, -19), (24, -18)], [(24, -18), (22, -14), (11, -11), (6, -8), (7, 0)], [(7, 0), (-7, 0)], width=.6) + strokes([(-3, -14), (-2, -6), (-3, 0)], [(3, -14), (2, -6), (3, 0)], width=.5) + group(fig.face(0, 0, 1.100, 0, K), 0, -23)
    lady += "".join(circle(s * 25, -18, 1.800, SKIN, .4) + piece(G, [(s * 21, -21), (s * 23, -24.500), (s * 28, -24.500), (s * 30, -21)], [(s * 30, -21), (s * 26, -19.500), (s * 21, -21)], width=.5) for s in (-1, 1))
    a = Arms(S, 4, "MONÇÃO")
    a.add(around_part("DEUS O", 11, 8.700, 0, 66) + around_part("HÁ DADO", 11, 8.700, 92, 84) + around_part("DEUS O DEU", 11, 8.700, -99, 98), span=(0, 100))
    keep_ = a.inside
    small = a.border(S, [], V, 18, 18.500, 64)
    a.inside = keep_
    lay(small, [(lady, 50, 18, 33, 80), (tower(S, R, w=44, tall=46, windows=1), 50, 59, 54), waves(84, 8.500, [B, S, B, S], 4, 2.500)])
    return cloth("Q wg") + a.draw()


T["1604"] = moncao
T["1605"] = lambda: arms("Q yb", K, 4, "VILA DE PAREDES DE COURA", *pair(sickle(), 31, 51, 73), ("".join(turned(cob(G, V, n=4), a, a * .7, abs(a) * .15) for a in (-28, 28, 0)), 50, 26, 46), (path("M-3 -14L-8 14L0 6L8 14L3 -14z", V, width=.5) + bow(R, 2), 50, 56, 28, 56), waves(92, 7, [S, B, S], 3.500, 2.500))


def barca():
    span = path("M-2 42H102V88H96C90 66 72 57 50 57C28 57 10 66 4 88H-2z", S, width=.7) + courses(-2, 102, 42, 58, S) + courses(-2, 16, 58, 88, S) + courses(84, 102, 58, 88, S)
    ring_ = path("M-2 92C4 64 26 52 50 52C74 52 96 64 102 92L96 94C90 70 72 57.500 50 57.500C28 57.500 10 70 4 94z", S, width=.7) + "".join(path(f"M{f(50 + 52 * math.cos(math.radians(a)))} {f(92 - 40 * math.sin(math.radians(a)))}L{f(50 + 46 * math.cos(math.radians(a)))} {f(92 - 34.500 * math.sin(math.radians(a)))}", width=.6) for a in range(12, 180, 12))
    boat_ = piece(R, [(-22, -7), (-8, -4), (8, -4), (21, -5)], [(21, -5), (20, 1), (16, 5)], [(16, 5), (0, 5), (-17, 3)], [(-17, 3), (-20, -1), (-22, -7)], width=.7) + strokes([(-19, -2), (0, .5), (20, -.5)], [(-17, 1), (0, 3), (18, 2)], width=.4) + "".join(path(f"M{x - 5} -9L{x + 5} 6", line=K, width=1.700) + path(f"M{x - 5} -9L{x + 5} 6", line=G, width=1) + turned(path("M-1.300 0h2.600v5h-2.600z", G, width=.4), -34, x + 5, 6) for x in (-8, 1, 10))
    return arms("Q wr", K, 4, "PONTE DA BARCA", (tower(S, R, windows=1, w=30, tall=52), 50, 21, 30), *[(bee(G), x, 21, 20) for x in (21, 79)], span, ring_, waves(80, 8, [S, B, S, B, S], 4, 2.500), (boat_, 50, 97, 17, 46))


T["1606"] = barca


def ponte_de_lima():
    out = path("M-2 92V63H102V92z", G, width=.7) + courses(-2, 102, 63, 92, G) + "".join(path(f"M{x} 63V57H{x + 8}V63z", G, width=.6) for x in (31, 61)) + path("M44 63V57H56V63z", G, width=.6)
    out += "".join(turret(x, 63, 7, 17, G, P, 3, head=2, flare=9, windows=((.55, 6, 11), (.2, 6, 11))) for x in (18, 82)) + "".join(gate(x, 93, w, h, B, False, G) for x, w, h in ((18, 10, 25), (50, 21, 25), (82, 10, 25)))
    cross = cross_fleury(G, long=16, foot=26, slim=1.800)
    return arms("Q yp", B, 4, "VILA DE PONTE DE LIMA", out, (cross, 50, 33, 49, 45), waves(91, 7.500, [S, B, S, B], 3.500, 2.500))


T["1607"] = ponte_de_lima


def valenca():
    out = "".join(turret(x, -24, -56, 14, S, R, 4, head=1.200, windows=((.55, 4, 9),)) for x in (-15, 15)) + turret(0, -24, -64, 18, S, R, 5, head=1.500, flare=5) + path("M-27 0L-24 -24H24L27 0zM-25 -24H25V-27H-25z", S, width=.7) + courses(-24, 24, -24, 0, S) + path("M-28 0H28V-2.500H-28z", S, width=.5) + gate(0, -2.500, 10, 14, R, False, S) + "".join(gate(x, -8, 5, 7, R, False, S) for x in (-14, 14)) + group(quina(few=True), 0, -45, 2.700)
    span = path("M-2 71H102V93H-2z", S, width=.7) + courses(-2, 102, 73, 93, S) + path("M-2 73.500H102", width=.6) + "".join(gate(x, 94, 14, 19, R, False, S) for x in (19, 50, 81))
    return arms("G pw", R, 5, "MUNICÍPIO DE VALENÇA", span, (out, 50, 39, 60), (crescent(S, -90), 14, 15, 21), (sun(), 85, 15, 24), *[(bunch(P, G, 2, G), x, 43, 26) for x in (13, 87)], waves(90, 7.500, [S, B, S, B], 3.500, 2.500))


T["1608"] = valenca


def viana():
    wall = path("M4 29L6 18H94L96 29z", G, width=.7) + courses(6, 94, 18, 29, G) + "".join(path(f"M{a} 22H{b}V19H{a}z" + teeth(a, b, 19, 4, 2.500), G, width=.5) for a, b in ((26, 40), (60, 74)))
    out = "".join(turret(x, 29, 9, 19, G, K, 5, head=1.500, flare=4.500, windows=((.45, 2.500, 4),)) for x in (15.500, 84.500)) + turret(50, 29, 3, 19, G, K, 5, head=1.500, flare=5, windows=((.6, 2.500, 4),), gates=((6, 8),))
    ship_ = galleon() + "".join(turned(group(quina(few=True), 0, 0, 1), 14, x, y) for x, y in ((-9, -28), (-13.500, -21), (-8, -21), (-2.500, -20.500), (-9, -14)))
    return arms("G ky", R, 5, "CIDADE DE VIANA DO CASTELO", rect(-2, -2, 104, 32, B, .7), wall + out, waves(80, 7.500, [S, V, S], 3.500, 1.500), (ship_, 50, 61, 62, 90), waves(92, 7, [S, V, S, S], 3.500, 2))


T["1609"] = viana
T["1610"] = lambda: arms("y", V, 4, "VILA NOVA DE CERVEIRA", (stag(held=path("M-9 -9H9V3C9 9 4 11 0 11C-4 11 -9 9 -9 3z", B, width=.7) + "".join(circle(x, y, 2.300, S, .5) for x, y in ((-4, -5), (4, -5), (0, 0), (-4, 5), (4, 5)))), 51, 49, 94))

# ---------------------------------------------------------------- Vila Real

EIGHT = ((13, 13), (50, 13), (87, 13), (12, 50), (88, 50), (20, 84), (80, 84), (50, 102))


def alijo():
    small = tower(R, G, False, windows=1, w=32, tall=48)
    return arms("Q yg", G, 4, "VILA DE ALIJÓ", *[(small, x, 60, 52) for x in (23, 78)], (wide_tree(DARK, None, K, 86, 28, 60, 4, dark=V, bare=True, reach=34), 50, 58, 100, 88), border=(K, [(burr(G, G), x, y, 18) for x, y in EIGHT], 23, 27, 54))


T["1701"] = alijo


def boticas():
    two = "".join(turned(ear(V, 22, 16, None, 7), a, x, 0) for a, x in ((34, 0), (46, 4)))
    return arms("b", S, 4, "VILA DE BOTICAS", *[wave(y, 7, B, 4, 2.500) for y in (5, 16, 86, 97)], (two + flipped(two), 50, 53, 66, 94), (bee(K, G), 50, 40, 32), (bow(R), 50, 78, 14, 74))


T["1702"] = boticas


def chaves():
    k = path("M-2 34V-34H2V34zM-3.500 34H3.500V37H-3.500zM-3.500 -29H3.500V-26H-3.500zM-1.500 -34H1.500V-37H-1.500z", G, width=.6) + path("M2 -31H20V-27H17V-22H20V-15H2zM8.500 -28V-25H5.500V-21H8.500V-18H12.500V-21H15.500V-25H12.500V-28z", G, width=.6, more=' fill-rule="evenodd"')
    k += circle(-7, 45, 6, "none", 3.600) + circle(7, 45, 6, "none", 3.600) + path("M-7 38C-2 38 -2 37 0 37C2 37 2 38 7 38M-10 50L0 56L10 50", line=K, width=3.600) + circle(-7, 45, 6, "none", 2.400, G) + circle(7, 45, 6, "none", 2.400, G) + path("M-7 38.600C-2 38.600 -2 37 0 37C2 37 2 38.600 7 38.600M-10 50L0 55.500L10 50", line=G, width=2.400)
    return arms("G bw", B, 5, "CIDADE|DE|CHAVES", *pair(k, 18, 28, 47), (arms_of_old(), 50, 26, 35), path("M-2 59H102V92H-2z" + teeth(-2, 102, 59, 23, 3), S, width=.7) + courses(-2, 102, 62, 92, S, 3, 6) + "".join(circle(x, 85, 14.500, S, .6) + circle(x, 85, 12.500, B, .6) for x in (19, 50, 81)), waves(89, 5, [S, B, S, B, S, B], 2, 4), collar=True)


T["1703"] = chaves


def mesao():
    peak = lambda x, top, w, foot: path(f"M{x - w / 2} {foot}L{x - w * .28} {top + (foot - top) * .5}L{x} {top}L{x + w * .28} {top + (foot - top) * .5}L{x + w / 2} {foot}z", K, width=.6) + path(f"M{x - w / 2} {foot}L{x - w * .28} {f(top + (foot - top) * .5)}L{x} {top}L{x + w * .28} {f(top + (foot - top) * .5)}L{x + w / 2} {foot}" + "".join(f"L{f(x + w * (.5 - t) - 2)} {f(top + (foot - top) * (1 - abs(1 - 2 * t) ** 0 * 0) - (foot - top) * (1 - abs(.5 - t) * 2) * .82 + (6 if i % 2 else -2))}" for i, t in enumerate([.05 + .9 * j / 14 for j in range(15)])) + "z", S, width=.5)
    return arms("Q yb", R, 4, "VILA DE MESÃO FRIO", peak(50, 26, 78, 82), peak(20, 52, 52, 82), peak(80, 52, 52, 82), *[(bunch(G, G, 2, G), x, 27, 46) for x in (17, 83)], ("".join(turned(ear(G, 10, 6, None, 5), a, 0, 0) for a in (-35, 35, 0)), 50, 11, 22), waves(76, 11, [S, B, S, S], 4, 1.500))


T["1704"] = mesao
T["1705"] = lambda: arms("Q yr", S, 4, "VILA DE MONDIM DE BASTO", (bunch(R, K, 2, K), 50, 53, 88), border=(K, [(bee(G), x, y, 19) for x, y in EIGHT], 22, 25, 56))


def montalegre():
    head = "".join(tube([(s * 6, -14), (s * 16, -14), (s * 22, -24), (s * 24, -38)], [5, 4.500, 3, .8], S, .6)[0] for s in (-1, 1)) + group(ox_head(G, G), 0, 0)
    tone = "#2947c4"
    out = "".join(turret(x, -20, t, w, S, B, 5, head=1.300, flare=4, windows=h) for x, t, w, h in ((-26, -38, 15, ((.5, 3, 4),)), (26, -38, 15, ((.5, 3, 4),)), (0, -64, 19, ((.75, 3, 4, (-.22, .22)), (.52, 3, 4, (-.22, .22)), (.3, 3, 4))))) + path("M-37 -20V-28H-9V-20zM9 -20V-28H37V-20zM-43 0L-41 -20H41L43 0z", S, width=.7) + courses(-41, 41, -20, 0, S) + courses(-37, -9, -28, -20, S) + courses(9, 37, -28, -20, S) + gate(0, 0, 16, 12, B, True, S)
    out = out.replace(f'stroke="{K}"', f'stroke="{tone}"')
    y = lambda x: 97 - 3.500 * math.cos(x / 20 * math.pi) * -1
    marks = "".join(path(f"M{x - 4} {f(y(x) - (3 if i % 2 else -3))}h8M{x} {f(y(x) - (3 if i % 2 else -3))}v{4.500 if i % 2 else -4.500}", line=S, width=1.800) for i, x in enumerate(range(5, 100, 10)))
    return arms("Q wb", R, 4, "VILA DE MONTALEGRE", (head, 24, 21, 34, 40), (head, 76, 21, 34, 40), (out, 50, 53, 56), wave(87, 18, S, 3.500, 2.500), wave(90, 12, B, 3.500, 2.500), "".join(path(f"M{x - 3.500} {f(96 + dy)}h7M{x} {f(96 + dy)}v{-dy * 1.600}", line=S, width=1.500) for x, dy in ((10, -2.500), (20, 5), (30, 1), (40, -3), (50, 5), (60, 2), (70, -4), (80, 5), (90, 1))), folds="winged")


T["1706"] = montalegre


def murca():
    stone = piece(S, [(-23, -14), (-22, -22), (-14, -26), (-2, -25), (12, -25), (21, -20), (23, -10), (22, 0)], [(22, 0), (13, 0), (12, -6)], [(12, -6), (8, -7), (0, -10)], [(0, -10), (-1, 0), (-10, 0), (-9, -9)], [(-9, -9), (-14, -10), (-22, -11), (-23, -14)], width=.8) + path("M-23 -16L-18 -15.500M-18 -20h2", width=.6)
    wood = trunk(34, 9, K, True, 5, 16, 6)
    out = "".join(branch(p, V, None, K, "olive", 4, 8, i) for i, p in enumerate(([(-3, -30), (-14, -40), (-28, -44), (-42, -54)], [(-3, -34), (-12, -52), (-20, -62), (-34, -72)], [(-1, -36), (-6, -54), (-10, -68), (-18, -80)], [(0, -36), (3, -56), (0, -70), (2, -84)], [(2, -36), (10, -52), (14, -68), (24, -82)], [(3, -34), (16, -50), (28, -58), (38, -72)], [(3, -30), (18, -40), (32, -44), (44, -56)], [(-8, -44), (-18, -52), (-26, -54), (-38, -62)], [(8, -46), (20, -60), (28, -70), (32, -80)])))
    return arms("Q yk", S, 4, "VILA DE MURÇA", rect(-2, -2, 104, 34.500, K, .7), (stone, 50, 17, 27), (wood + out, 50, 72, 78, 92), *[(bunch(G, V, 2, V), x, 85, 25) for x in (18, 81)])


T["1707"] = murca
T["1708"] = lambda: arms("G rw", V, 5, "CIDADE DO PESO DA RÉGUA", *[(bunch(P, G, 2, G), x, 17, 30) for x in (19, 81)], waves(82, 9, [S, B, S, B, S], 3.500, 2.500), (rabelo(), 53, 54, 60, 86))


def ribeira_de_pena():
    bough = branch([(-4, 2), (14, -4), (28, -18), (33, -34), (28, -50), (20, -60)], V, G, V, "orange", 5.500, 12, 3)
    return arms("y", S, 4, "RIBEIRA DE PENA", (cross_of_christ(), 50, 36, 28), *[(b, 50 + s * 23, 40, 74, 46) for s, b in ((1, bough), (-1, M(bough)))], (bow(R), 50, 67, 13, 62), crags([(-2, 86), (8, 80), (18, 82), (28, 78), (40, 76), (52, 80), (62, 78), (74, 80), (84, 78), (92, 82), (102, 86)], K, G, 5, 44, 2, 1), waves(93, 7, [S, B, S], 3, 2.500))


T["1709"] = ribeira_de_pena


def sabrosa():
    arm = tube([(-20, 10), (-14, -4), (2, 2), (16, 10)], [10, 9, 10, 12], S, .6)[0]
    arm = tube([(18, 10), (0, 4), (-18, 6)], [11, 10, 9], S, .6)[0] + tube([(-18, 6), (-10, -4), (-2, -12)], [9, 7, 6], S, .6)[0] + strokes([(-2, 0), (0, 8)], [(6, 1), (9, 9)], width=.5) + turned(sword(S), 112, 0, -14) + piece(SKIN, [(-4, -12), (-3, -18), (2, -19), (5, -14)], [(5, -14), (2, -10), (-4, -12)], width=.5) + strokes([(-1, -18), (1, -13)], [(2, -18), (3, -13)], width=.4)
    laurel = trunk(30, 5, K, True, 5, 18, 7) + "".join(turned(blade(9, 2.500, V), a, 14 * math.cos(math.radians(a)), -42 + 12 * math.sin(math.radians(a))) for a in range(0, 360, 15)) + circle(0, -42, 17, V, .5) + "".join(circle(x, y - 42, 2.600, G, .5) for x, y in spots(27, 27, 9, 5))
    jets = "".join(strokes([(0, -56), (s * a, -58), (s * a * 1.300, -44)], [(s * 2, -42), (s * a * 1.600, -46), (s * a * 1.900, -24)], [(s * 6, -28), (s * a * 2, -26), (s * a * 2.200, -10)], line=B, width=.8) for s in (-1, 1) for a in (4, 7))
    font_ = path("M-18 0H18V-3H16V-9H18V-12H-18V-9H-16V-3H-18zM-4 -12C-2 -16 -8 -20 -4 -26H4C8 -20 2 -16 4 -12zM-13 -31H13L8 -26H-8zM-3 -31L-2 -38L-4 -42L-2 -50V-54H2V-50L4 -42L2 -38L3 -31z", K, width=.4) + path("M-16 -10.500H16M-11 -29.500H11M-14 -5H14", line="#9aa0ab", width=.5)
    return arms("g", S, 4, "VILA DE SABROSA", rect(-2, -2, 104, 34.500, R, .7), (arm, 54, 17, 40, 96), *pair(laurel, 20, 69, 70), (font_ + jets, 50, 70, 64))


T["1710"] = sabrosa


def santa_marta():
    top = path("M0 -20C-1 -27 1 -30 0 -34M0 -24C-8 -28 -18 -26 -20 -20M0 -24C8 -28 18 -26 20 -20M-10 -26C-14 -32 -10 -34 -9 -31M10 -26C14 -32 10 -34 9 -31", line=K, width=1.800)
    leaf = "".join(group(turned(vine_leaf(V), 180 - s * 12), s * 20, -20, 2.300) for s in (-1, 1))
    twig = branch([(-4, 2), (12, -6), (26, -22), (32, -42), (32, -56)], V, K, K, "olive", 5, 11, 2)
    return arms("Q gp", G, 4, "VILA DE SANTA MARTA DE PENAGUIÃO", *[(t, 50 + s * 21, 78, 66, 52) for s, t in ((1, twig), (-1, M(twig)))], (leaf + top + group(bunch(P, V, 0, K, False), 0, 4, 2), 50, 37, 66))


T["1711"] = santa_marta
T["1712"] = lambda: arms("G wr", B, 5, "VALPAÇOS", *[(bee(S), x, 24, 35) for x in (26, 74)], (sheep(S), 50, 77, 53), border=(K, [(pomegranate(G, R, V), x, y, 24) for x, y in ((13, 14), (51, 14), (87, 14), (13, 51), (87, 51), (18, 84), (82, 84), (50, 102))], 24, 26, 52))


def vila_pouca():
    ears_ = "".join(turned(ear(V, 14, 9, None, 7), a, 0, 0) for a in (-42, 42, -20, 20, 0))
    hills = path("M-4 92C4 80 14 78 22 77C32 78 42 90 47 92C49 92 49 88 49 84H51C51 88 51 92 53 92C58 90 68 78 78 77C86 78 96 80 104 92V122H-4z", K, width=.4)
    return arms("Q gk", S, 4, "VILA POUCA DE AGUIAR", rect(-2, -2, 104, 35.500, B, .7), (eagle(G, G, G, pose="wide"), 50, 17, 36, 78), *[(bee(K, G), x, 51, 23) for x in (13, 87)], (ears_, 50, 55, 44, 56), (bow(R), 50, 75, 13, 72), hills, waves(93, 5.500, [S, B, S], 3, 2.500), path("M50 82C51 90 53 94 58 97H42C47 94 49 90 50 82z", S, width=.3) + path("M50 90C51 94 53 97 57 99H43C47 97 49 94 50 90z", B, width=.2))


T["1713"] = vila_pouca


def vila_real_():
    def wound(phase):
        q = [(50 + (29.500 + 3.200 * math.sin(6 * a + phase)) * math.cos(a), 52 + (34 + 3.200 * math.sin(6 * a + phase)) * math.sin(a)) for a in [math.tau * i / 90 for i in range(91)]]
        line = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in q)
        return path(line, line=K, width=4.200) + path(line, line=V, width=3)
    leaves_ = "".join(turned("".join(turned(blade(17, 6, V), t) for t in (-38, 38, 0)) + path("M0 0L15 0", line=DARK, width=.6), a, x, y) for x, y, a in ((27, 25, -130), (73, 25, -50), (18, 50, 180), (82, 50, 0), (28, 80, 130), (72, 80, 50)))
    fist = tube([(0, 26), (0, 14), (0, 6)], [11, 10, 11], SKIN, .6)[0] + "".join(tube([(4, y), (-2, y - .5), (-5, y + 1)], [3.400, 3.400, 2.600], SKIN, .4)[0] for y in (1, 4, 7, 10))
    big = path("M48 14L50 6.500L52 14V89H48z", S, width=.6) + path("M50 12V88", width=.4) + path("M39 89H61V94H39z", S, width=.6) + path("M48 94H52V112H48z", S, width=.5)
    return arms("G gw", G, 5, "VILA REAL", wound(0), wound(math.pi), leaves_, *[circle(x, y, 2.700, V, .5) for x, y in ((37, 34), (41, 31), (61, 31), (66, 34))], big, (fist, 50, 104, 24), *[(letters(t, 20, R, 1).replace('stroke-width=".25"', 'stroke-width="1.300"'), x, 51, 20, 17) for t, x in (("AL", 36), ("EU", 64))])


T["1714"] = vila_real_

# ---------------------------------------------------------------- Viseu


def leafy_bunch(fruit, leaf, stalk=None):
    """A bunch in the middle of its own leaves. 40 wide, 40 high."""
    out = "".join(group(turned(vine_leaf(leaf), a), x, y, 1.500) for x, y, a in ((-9, -8, 210), (9, -8, 150), (-10, 2, 230), (10, 2, 130), (-5, 9, 200), (5, 9, 160)))
    return out + path("M0 -12C1 -17 -2 -19 1 -23", line=K, width=2.400) + path("M0 -12C1 -17 -2 -19 1 -23", line=stalk or leaf, width=1.500) + group(bunch(fruit, leaf, 0, stalk or leaf, False), 0, 2, 1.150)


T["1801"] = lambda: arms("g", S, 4, "VILA DE ARMAMAR", *[(leafy_bunch(S, V), x, y, 50) for x, y in ((22, 24), (79, 24), (51, 51), (25, 80), (77, 80))])
T["1802"] = lambda: arms("Q yp", K, 4, "VILA DE CARREGAL DO SAL", *[(pomegranate(G, R, G, down=True), x, 19, 31) for x in (20, 80)], (path("M4 -34L0 -8", line=G, width=4) + "".join(group(turned(vine_leaf(G), a), x, y, 2.700) for x, y, a in ((-20, -10, 200), (20, -10, 160), (-6, -18, 185))) + group(bunch(P, G, 0, G, False), 0, 12, 1.900), 52, 66, 120, 130))
T["1803"] = lambda: arms("Q wg", K, 4, "CASTRO DAIRE", rect(-2, -2, 104, 34, G, .7), *[(cob(V, V), x, 16, 28) for x in (12, 37, 62, 87)], (tower(S, K, w=48, tall=72), 50, 71, 71))


def cinfaes():
    twig = branch([(26, 6), (14, -2), (6, -20), (2, -44), (4, -66)], V, K, V, "olive", 9, 17, 4)
    return arms("g", S, 4, "VILA DE CINFÃES", (leopard(B) + circle(0, 0, 0, B, 0), 50, 24, 38, 56), (star(5), 33.500, 11.500, 5), *[(t, x, 58, 92, 40) for x, t in ((20, twig), (80, M(twig)))], (bunch(P, V, 2, V), 50, 62, 40), (bow(R, 2), 50, 101, 24, 26))


T["1804"] = cinfaes


def lamego():
    old = trunk(30, 8, V, False, 3, 14, 5) + group(crown_of_leaves(40, 32, V, DARK, 8, 14, 18), 0, -40) + "".join(circle(x, y - 40, 3.200, G, .5) for x, y in spots(31, 24, 9, 4))
    cross_ = path("M-12 -14H12V0C12 9 5 13 0 16C-5 13 -12 9 -12 0z", S, width=.8) + path("M-1.800 -14H1.800V-5H12V-1.500H1.800V15L0 16L-1.800 15V-1.500H-12V-5H-1.800z", B, width=.3)
    earth = path("M-4 84L6 82L14 84L24 82L36 84L50 83L64 84L76 82L88 84L104 82V122H-4z", "#a5672f", width=.6) + path("M22 87C36 84 60 84 72 87C64 92 36 93 22 87z", K, width=0)
    tufts = "".join(group(grass(V, 7, i + 1), x, y, 1) for i, (x, y) in enumerate(((18, 97), (30, 101), (50, 98), (62, 106), (78, 100), (86, 95))))
    return arms("G gw", R, 5, "CIDADE DE LAMEGO", (crescent(S, 90), 19, 17, 25), (cross_, 50, 18, 28), (star(5, S), 78, 17, 27), earth, tufts, *[(old, x, 63, 54) for x in (15, 84)], (castle(K, R, False, windows=0, gates=0, w=52, tall=58), 48, 63, 53), (castle(S, R, windows=2, w=52, tall=58), 51, 62, 53))


T["1805"] = lamego


def mangualde():
    out = path("M-26 0L-20 -36H20L26 0z", G, width=.7) + path("M-23 -36H23L24 -43H20V-41H15V-43H10V-41H5V-43H-5V-41H-10V-43H-15V-41H-20V-43H-24z", G, width=.7) + path("M-15 -43L-13 -63H13L15 -43z", G, width=.7) + path("M-15 -63H15V-68H11V-66H7V-68H3V-66H-3V-68H-7V-66H-11V-68H-15z", G, width=.7)
    out += gate(0, 0, 18, 24, K) + gate(0, -43, 11, 16, K) + "".join(path(f"M{x - 2.500} {y}h5v7h-5z", K, width=.3) for x, y in ((-15, -30), (15, -30), (-9.500, -58), (9.500, -58))) + path("M-23 -15H-9M9 -15H23", width=.6)
    return arms("G yg", V, 5, "MANGUALDE", (star(5, S), 50, 11, 16), (out, 50, 54, 70), path("M-4 96L8 88L20 80L32 90L44 82L50 88L56 82L68 90L80 80L92 88L104 96V122H-4z", K, width=.4))


T["1806"] = mangualde


def moimenta():
    q = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft([(-8, -10), (6, 12), (20, 18), (30, 36), (46, 46), (60, 62), (74, 68), (86, 86), (104, 98)], 6))
    two = "".join(turned(cob(G, V, n=4), a, a * .5, 0) for a in (-18, 18)) + group(bow(R, 1.500), 0, 16)
    return arms("Q yg", S, 4, "VILA DE MOIMENTA DA BEIRA", path(q, line=K, width=17.500) + path(q, line=B, width=16.500), (two, 79, 26, 40), (two, 28, 74, 40))


T["1807"] = moimenta
T["1808"] = lambda: arms("Q yb", S, 4, "VILA DE MORTÁGUA", *[wave(y, 11, B, 3, 3) for y in (5, 28, 51, 74, 97)], border=(K, [(cone(G), x, y, 18) for x, y in ((11, 11), (50, 11), (90, 11), (11, 49), (90, 49), (15, 86), (88, 86), (50, 106))], 20, 20, 60))
T["1809"] = lambda: arms("Q wp", S, 4, "VILA DE NELAS", rect(-2, 40, 104, 35, K, .7), *[(cob(S, S), x, 57.500, 31) for x in (17, 50, 83)], *[(bunch(P, V, 2, V), x, y, 30) for x, y in ((24, 21), (77, 21), (50, 93))])


def frades():
    trump = path("M-16 -14C-18 -4 -16 8 -6 10C4 11 8 2 4 -6C0 -11 -8 -9 -7 -2", line=K, width=4) + piece(K, [(2, -14), (12, -10), (20, 2)], [(20, 2), (10, 3), (0, -3), (2, -14)], width=.4) + f'<g transform="translate(12 -5) rotate(48)"><ellipse rx="10" ry="4.500" fill="{R}" stroke="{K}" stroke-width=".8"/></g>' + f'<ellipse cx="-16.500" cy="-15" rx="2.600" ry="1.500" fill="{R}" stroke="{K}" stroke-width=".6"/>'
    return arms("Q bk", G, 4, "VILA DE OLIVEIRA DE FRADES", (trump, 24, 19, 29), (M(trump), 77, 19, 29), (lis(B), 50, 49, 49), *[(bee(K, G), x, 53, 26) for x in (15, 86)], waves(82, 6, [B, S, B], 3, 2.500))


T["1810"] = frades


def penalva():
    twig = branch([(2, 24), (0, 12), (-8, 4), (-16, -8), (-14, -28)], G, G, G, "laurel", 9, 9, 6)
    return arms("y", K, 4, "PENALVA DO CASTELO", waves(8, 7, [S, B, S], 3.500, 2.500), waves(92, 6, [S, B, S], 3.500, 2.500), (bunch(G, G, 0, G) + group(turned(vine_leaf(G), 170), 2, -10, .8), 50, 60, 56), *pair(twig, 21, 63, 55))


T["1811"] = penalva


def penedono():
    wreath_ = circle(0, 0, 8, "none", 5) + circle(0, 0, 8, "none", 4, V) + "".join(turned(path("M-1.500 -9.800L0 -11.800L1.500 -9.800z", V, width=.3), a) for a in range(0, 360, 20)) + "".join(circle(8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a)), 1.600, R, .4) for a in range(0, 360, 72))
    out = path("M-6 100C10 92 18 80 30 78C42 76 58 76 70 78C82 82 92 92 106 100V122H-6z", V, width=.7)
    snow = "".join(piece(S, [(x, y), (x + b * 4, y + 10), (x + b * 14, y + h)], [(x + b * 14, y + h), (x + b * 7, y + h - 6), (x - b, y + 14)], [(x - b, y + 14), (x - b * 5, y + 7), (x, y)], width=.3) for x, y, b, h in ((34, 80, -1, 26), (44, 78, -.5, 32), (52, 80, .3, 34), (60, 79, .8, 30), (70, 82, 1, 24), (28, 86, -1.100, 18), (40, 92, -.6, 26), (66, 94, .7, 24)))
    return arms("Q wk", R, 4, "VILA DE PENEDONO", rect(-2, -2, 104, 38, S, .7), (leopard(R, held=group(wreath_, -34, -20)), 54, 18, 34, 62), out + snow, (castle(S, K, windows=1, w=52, tall=58), 50, 59, 41))


T["1812"] = penedono


def resende():
    a = Arms(S, 4, "RESENDE")
    a.add("".join(wave(y, 9.500, B, 2.500, 3) for y in (5, 24, 43, 62, 80, 98)), span=(0, 100))
    keep_ = a.inside
    small = a.border(S, [], B, 16.500, 19, 67)
    a.inside = keep_
    lay(small, [(star(8, G, k=.62), x, y, 23) for x, y in ((14, 15), (86, 15), (19, 85), (81, 85))])
    lay(small, [path("M25 29H75V58C75 74 64 85 50 85C36 85 25 74 25 58z", S, width=1) + path("M42 29H58V44H75V58C75 60 75 60 74.500 61H58V84C53 85.500 47 85.500 42 84V61H25.500C25 60 25 60 25 58V44H42z", B, width=.5)])
    return cloth("Q wb") + a.draw()


T["1813"] = resende


def santa_comba():
    half = path("M-2 52L50 66V90L45 89V84C45 76 38 74 37 82V88L32 86V80C32 72 24 70 23 78V84L18 82V76C18 68 11 68 10 74V80L6 78V72C6 67 1 66 -2 68z", S, width=.7) + path("M-2 57L50 71M-2 61.500L50 76M6 54.500V59M14 56.500V61M22 59V63M30 61V65M38 63V67.500M46 65V70M2 58V62.500M10 60V65M26 64V69M42 69V73", width=.5)
    twig = branch([(2, 6), (-14, -4), (-28, -12), (-44, -20)], G, K, G, "olive", 4.500, 12, 3) + branch([(-10, -2), (-16, -14), (-22, -24)], G, K, G, "olive", 5, 9, 5)
    return arms("G yb", B, 5, "SANTA COMBA DÃO", waves(78, 5, [S, B, S, B, S, B, S], 2.500, 3), half + group(half, 100, 0, -1, 1), path("M44 66L50 63L56 66V90H44z", S, width=.7) + courses(44, 56, 68, 90, S), (twig, 27, 43, 34, 52), (M(twig), 73, 43, 34, 52), *[(bunch(G, S, 2, S), x, 17, 30) for x in (15, 86)], (dove(S, R), 50, 18, 31, 50))


T["1814"] = santa_comba
T["1815"] = lambda: arms("Q bw", S, 4, "S. JOÃO DA PESQUEIRA", path("M25 40C16 44 14 52 24 58C34 64 68 56 80 62C90 68 88 72 80 74", line=K, width=.8), (shad(), 55, 41, 19, 62), (M(shad()), 49, 73, 19, 62), *[(hook(), x, y, 18) for x, y in ((14, 16), (52, 16), (91, 16), (14, 52), (91, 52), (52, 102))], (turned(hook(), -35), 26, 90, 18), (turned(hook(), 38), 83, 92, 18), folds="winged")


def sao_pedro():
    jets = "".join(tube(p, w, B, .5)[0] for s in (-1, 1) for p, w in (([(s * 1, 66), (s * 3, 40), (s * 12, 25), (s * 18, 44), (s * 17, 78)], [2, 5, 8, 8, 10]),)) + "".join(tube([(0, 34), (s * 3, 12), (s * 8, 4), (s * 11, 14), (s * 12, 26)], [3, 5, 6, 5, 4], B, .5)[0] for s in (-1, 1)) + "".join(strokes([(s * 15, 28), (s * 18, 44), (s * 17, 76)], [(s * 19, 34), (s * 21, 50), (s * 20, 76)], [(s * 5, 10), (s * 8, 8), (s * 11, 20)], line=S, width=.7) for s in (-1, 1))
    r = random.Random(4)
    mist = "".join(circle(50 + s * (28 + r.uniform(-4, 13)), 71 + r.uniform(-9, 7), r.uniform(.5, 1.300), B, 0) for s in (-1, 1) for _ in range(46))
    small = tower(R, G, False, windows=1, w=36, tall=52)
    return arms("G rb", S, 5, "MUNICÍPIO DE SÃO PEDRO DO SUL", mist, path("M-4 80C14 80 34 78 50 64C66 78 86 80 104 80V122H-4z", K, width=.4), group(jets, 50, 0), *[(small, x, y, 22) for x in (16, 84) for y in (15, 42)], waves(84, 6.500, [S, B, S], 3, 1.500), path("M41 97C44 100 43 108 43 124H57C57 108 56 100 59 97z", S, width=.4) + path("M46 95C47 102 47 110 47 124H53C53 110 53 102 54 95z", B, width=.2))


T["1816"] = sao_pedro


def satao():
    plants = "".join(turned(ear(G, 40, 9, None, 7), a, 0, 0) for a in (-38, 38, -23, 23, -8, 8)) + "".join(turned(path("M-1 0H1L1.500 26H-1.500z", G, width=.5), a, 0, 0) for a in (-35, -20, -7, 7, 20, 35))
    return arms("Q pg", S, 4, "CONCELHO DE SÁTÃO", (plants, 50, 53, 98, 82), (bow(G, 2), 50, 70, 38), *[(bunch(P, V, 2, V), x, 60, 36) for x in (17, 81)])


T["1817"] = satao
T["1818"] = lambda: arms("Q wr", K, 4, "CONCELHO DE SERNANCELHE", *[(ear(S, 4, 24, None, 8), x, 42, 73) for x in (20, 82)], (tower(S, R, False, windows=2, w=48, tall=62), 50, 59, 52), (cross_of_malta(S), 50, 17, 29), waves(83, 7, [S, B, S], 3, 1.500))


def tabuaco():
    a_, b_ = branch([(6, 22), (-14, 12), (-28, 0), (-33, -18), (-30, -36)], V, G, V, "orange", 5.500, 12, 2), branch([(-6, 22), (14, 12), (28, 0), (33, -18), (30, -38)], V, K, V, "olive", 6, 14, 3)
    return arms("Q yk", S, 4, "VILA DE TABUAÇO", (a_, 27, 48, 68, 48), (b_, 73, 48, 68, 50), (leafy_bunch(P, V), 50, 34, 60), *[wave(y, 8, B, 3, 3.500) for y in (85, 101)])


T["1819"] = tabuaco


def tarouca():
    out = castle(K, G, True, w=46, tall=52, windows=1).replace('"#50535b"', f'"{G}"').replace("#8a9099", G)
    hills = path("M-4 62C6 56 18 54 28 60L40 56V122H-4zM60 56L72 60C84 54 94 58 104 68V122H60z", V, width=.6) + path("M22 84C26 74 28 62 34 55C40 52 46 54 50 48C58 48 64 54 68 60C74 68 74 78 80 84V122H22z", V, width=.6) + strokes([(8, 64), (12, 70), (8, 78)], [(36, 62), (34, 72), (38, 80)], [(52, 54), (54, 66), (50, 78)], [(64, 62), (62, 72), (66, 80)], [(86, 64), (90, 72), (86, 78)], width=.6)
    corn = "".join(turned(ear(G, 8, 6, None, 5), a, 0, 0) for a in (-30, 30, 0)) + group(bow(V, .8), 0, 0)
    return arms("G gw", S, 5, "TAROUCA", (out, 50, 31, 48), hills, (bunch(P, V, 2, V), 17, 17, 24), (corn, 84, 18, 28), waves(80, 6, [S, B, S, B, S, B, S], 2.500, 3))


T["1820"] = tarouca


def tondela():
    wood = piece(K, [(-3.500, 0), (-2.500, -30), (-2, -56)], [(-2, -56), (2, -56)], [(2, -56), (2.500, -30), (3.500, 0)], [(3.500, 0), (-3.500, 0)], width=.2) + "".join(tube([(0, -1), (s * 10, 1), (s * 24, -1)], [4, 2.500, .8], K, .2)[0] + tube([(0, 0), (s * 6, 3), (s * 12, 5)], [3, 2, .5], K, .2)[0] for s in (-1, 1))
    top = "".join(branch([(0, y0), (s * 10, y0 - 10), (s * x * .7, y - 1), (s * x, y)], V, None, K, "orange", 4.500, 8.500, i) for s in (-1, 1) for i, (y0, x, y) in enumerate(((-50, 44, -54), (-52, 42, -66), (-54, 32, -76), (-56, 16, -84))))
    return arms("G gy", S, 5, "CIDADE DE TONDELA", (wood + top + "".join(circle(x, y, 3.700, G, .6) for x, y in ((-15, -72), (15, -72), (-28, -62), (28, -62), (-14, -54), (14, -54))), 50, 55, 100, 92), *[(crossbow(), x, 71, 42) for x in (28, 71)])


T["1821"] = tondela


def paiva():
    fish_ = lambda: turned(shad(S), 90)
    spots_ = "".join(piece(c, [(x - 2, y - 1.500), (x + 2, y - 1.500)], [(x + 2, y - 1.500), (x + 1.500, y + 1), (x, y + 2), (x - 1.500, y + 1), (x - 2, y - 1.500)], width=.3) for x, y, c in ((-4, -10, R), (0, -9, G), (4, -10, R), (-3, -5, G), (2, -4, R), (-1, 0, R), (3, 1, G), (-3, 4, R), (1, 6, G), (-1, 10, R)))
    one = fish_() + spots_
    big = ear(G, 0, 8, None, 11)
    return arms("w", B, 4, "VILA NOVA DE PAIVA", *pair(one, 21, 49, 92), (big, 50, 42, 72), path("M49.200 76H50.800V114H49.200z", G, width=.5) + piece(G, [(50, 104), (44, 96), (38, 100), (37, 108)], [(37, 108), (43, 102), (49, 110), (50, 104)], width=.5) + piece(G, [(50, 104), (56, 96), (62, 100), (63, 108)], [(63, 108), (57, 102), (51, 110), (50, 104)], width=.5))


T["1822"] = paiva


def viseu():
    out = "".join(turret(x, -24, t, w, R, G, n, False, 2, 6) for x, t, w, n in ((-30, -58, 14, 4), (30, -58, 14, 4), (0, -76, 26, 5))) + path("M-23 -24V-42H-13V-24zM23 -24V-42H13V-24z", R, width=.6) + path("M-23 -42" + teeth(-23, -13, -42, 3, 2.500) + "zM13 -42" + teeth(13, 23, -42, 3, 2.500) + "z", R, width=.6) + path("M-40 0V-24H40V0zM-19 0V-24M19 0V-24M-16 0V-24M16 0V-24", R, width=.7)
    out += "".join(gate(x, y, w, h, G) for x, y, w, h in ((-30, 0, 8, 16), (30, 0, 8, 16), (0, 0, 10, 16), (-30, -42, 8, 9), (30, -42, 8, 9), (0, -36, 9, 9), (0, -58, 9, 9)))
    man = piece(K, [(-5, 0), (-6, -8), (-3, -11), (3, -11), (7, -6), (6, 0)], [(6, 0), (-5, 0)], width=.3) + tube([(4, -9), (-1, -5), (-6, -10)], [3, 2.600, 2], K, .3)[0] + piece(K, [(-3, -11), (-3, -16), (1, -18), (4, -15), (3, -11)], [(3, -11), (-3, -11)], width=.3) + circle(-1, -14, 2.200, SKIN, .4) + path("M-3 -13L-9 -15.500L-11 -19L-13 -13.500L-10 -13z", G, width=.5)
    tree_ = path("M-1 0H1V-8H-1z", K, width=.3) + group(crown_of_leaves(23, 18, V, DARK, 4, 13, 8), 0, -15) + "".join(circle(x, y - 15, 1.300, G, .3) for x, y in spots(17, 12, 10, 3))
    return arms("G ry", S, 5, "CIDADE DE VISEU", (out, 50, 46, 81), (man, 18, 15, 22), (tree_, 80, 15, 26))


T["1823"] = viseu


def vouzela():
    out = turret(0, -30, -64, 25, G, R, 7, False, 2.500, 6, slant=1.500) + turret(0, 4, -36, 30, G, R, 9, False, 2.500, 5, slant=3) + gate(0, 4, 11, 24, R, True) + gate(0, -37, 5.500, 15, R, True) + "".join(gate(x, -13, 3.500, 11, R, True) for x in (-10.500, 10.500))
    return arms("Q yr", K, 4, "VILA DE VOUZELA", (sun(), 17, 19, 31), (moon(), 82, 19, 29), *[(star(5, S), x, 46, 15) for x in (17, 83)], *[(crescent(S), x, 63, 21) for x in (17, 83)], (out, 50, 39, 68), crags([(-2, 96), (10, 88), (20, 78), (30, 72), (38, 68), (44, 66), (50, 72), (58, 66), (66, 68), (74, 74), (82, 82), (92, 90), (102, 96)], V, K, 6, 34, 1.500, 1.500), wave(88, 15, S, 3, 2), wave(91, 9.500, B, 3, 2))


T["1824"] = vouzela

# ---------------------------------------------------------------- Madeira


def calheta():
    rays = "".join(piece(G, [(x - 2.200, -2), (x - 1 + b, h * .4), (x - 1.500, h * .7), (x + b * 1.500, h)], [(x + b * 1.500, h), (x + 1.500, h * .7), (x + 1.500 + b, h * .4), (x + 2.200, -2)], width=.5) for i, (x, h, b) in enumerate((4 + 5.700 * j, 13 + 11 * math.sin(math.pi * j / 16) - (3 if j % 2 else 0), -1.500 if j < 6 else 1.500 if j > 10 else (-1) ** j) for j in range(17)))
    cloud = "".join(circle(x, y, r, G, .6) for x, y, r in ((90, 86, 14), (10, 84, 13), (66, 90, 12), (34, 88, 13), (78, 100, 14), (18, 100, 14), (50, 100, 15), (34, 112, 14), (66, 112, 14))) + strokes([(16, 78), (20, 82), (20, 87)], [(40, 82), (43, 88), (41, 93)], [(70, 86), (73, 91), (71, 96)], [(56, 92), (60, 98), (59, 104)], [(24, 96), (28, 101), (26, 106)], width=.6)
    bird = "".join(group(wing_up(G, K, [(3, -8), (13, -17), (25, -22), (36, -24)], (-4, 108), 17, 11), 0, 0, s, 1) for s in (-1, 1)) + "".join(turned(feather(17, 4.500, G, K), a, 0, 6) for a in (65, 115, 78, 102, 90)) + piece(G, [(-4, -14), (-6, -4), (-4, 6), (0, 10)], [(0, 10), (5, 6), (6, -4), (4, -14)], [(4, -14), (3, -21), (-1, -23), (-4, -20)], [(-4, -20), (-7, -18), (-4, -17)], [(-4, -17), (-4, -14)], width=.6) + circle(-1, -20, .8, K, 0) + "".join(path(f"M{s * 3} 8L{s * 4} 14L{s * 2} 17M{s * 4} 14L{s * 6} 17M{s * 4} 14V18", line=K, width=1) for s in (-1, 1))
    return arms("w", R, 4, "CALHETA - MADEIRA", rays, cloud, (bird, 50, 46, 48, 90))


T["3101"] = calheta


def lobos():
    hook_ = piece(G, [(-3, -36), (-4, 20), (-14, 14), (-24, 4), (-27, -6)], [(-27, -6), (-31, -2), (-29, -20)], [(-29, -20), (-20, -10), (-23, -8)], [(-23, -8), (-18, 0), (-8, 6), (-4, 4)], [(-4, 4), (-3, -36)], width=0)
    big = piece(G, [(0, 34), (-4, 24), (-14, 19), (-25, 11), (-28, 0)], [(-28, 0), (-31, 3), (-28, -13)], [(-28, -13), (-17, 0), (-21, 0)], [(-21, 0), (-17, 7), (-8, 11), (-4.500, 8)], [(-4.500, 8), (-3, -46)], [(-3, -46), (3, -46)], [(3, -46), (4.500, 8)], [(4.500, 8), (8, 11), (17, 7), (21, 0)], [(21, 0), (17, 0), (28, -13)], [(28, -13), (31, 3), (28, 0)], [(28, 0), (25, 11), (14, 19), (4, 24), (0, 34)], width=.7)
    big += path("M-23 -40H23V-34H-23z", G, width=.6) + "".join(path(f"M{x - 1.500} -41.500h3v9h-3z", G, width=.6) for x in (-23, -18, 18, 23)) + path("M-6 -42H6V-32H-6zM-4 -50H4V-46H-4z", G, width=.6) + circle(0, -57, 7, "none", 4.600) + circle(0, -57, 7, "none", 3.300, G)
    return arms("G yb", B, 5, "CÂMARA DE LOBOS", (big, 50, 51, 95), *pair(seal(), 21, 54, 104))


T["3102"] = lobos


def grape_of_quina(leaf=G, fruit=G):
    out = "".join(group(turned(vine_leaf(leaf), a), x, y, 1.400) for x, y, a in ((-7, -5, 215), (7, -5, 145), (-7, 3, 235), (7, 3, 125), (-3, 7, 200), (3, 7, 160))) + path("M0 -8C1 -13 -1 -15 1 -18", line=K, width=2) + path("M0 -8C1 -13 -1 -15 1 -18", line=leaf, width=1.200)
    return out + "".join(circle(x, y, 2.700, fruit, .45) for x, y in ((-7, -6), (-3, -8), (3, -8), (7, -6), (-7, 0), (7, 0), (-5, 6), (5, 6), (-2, 10), (2, 10), (0, 14))) + path("M-5.500 -7H5.500V3C5.500 7 2.500 8.500 0 8.500C-2.500 8.500 -5.500 7 -5.500 3z", B, width=.5) + "".join(circle(x, y, 1.400, S, .3) for x, y in ((-2.700, -4), (2.700, -4), (0, .5), (-2.700, 4.500), (2.700, 4.500)))


T["3103"] = lambda: arms("G py", V, 5, "CIDADE DO FUNCHAL", *[(sugar_loaf(), x, y, 27) for x, y in ((50, 18), (24, 50), (50, 50), (76, 50), (50, 82))], *[(grape_of_quina(), x, y, 28) for x in (24, 76) for y in (18, 82)])


def machico():
    drops = "".join(turned(piece(B, [(-8, 2), (-4, -4), (1, -1), (8, -3)], [(8, -3), (4, 4), (-1, 1), (-8, 2)], width=.4), 0, 12.500 + i * 7.600 + j * 9.500, 7 + i * 8.600 - j * 7) for i in range(11) for j in (-1, 0, 1)) 
    return arms("w", B, 5, "MACHICO", path("M-6 -8L22 -2L106 90L78 112L-6 20z", S, width=.7), *[(piece(B, [(-7.500, 1.500), (-3.500, -4), (1, -1), (7.500, -3)], [(7.500, -3), (3.500, 4), (-1, 1), (-7.500, 1.500)], width=.4), x, y, 6.500) for x, y in ((8, 5), (19, 14), (6, 16), (30, 20), (16, 25), (28, 32), (40, 34), (27, 40), (38, 44), (50, 44), (37, 52), (48, 56), (60, 56), (47, 63), (58, 68), (70, 68), (58, 76), (70, 80), (81, 80), (70, 90), (82, 92), (92, 88), (80, 101))], (sugar_cane(), 75, 30, 56), (M(sugar_cane()), 27, 83, 52))


T["3104"] = machico


def ponta_do_sol():
    rays = "".join(turned(path("M-4.500 -15L0 -44L4.500 -15z", G, width=.6) + path("M0 -18V-32", width=.5), a) if i % 2 == 0 else turned(piece(G, [(-4, -14), (-5.500, -22), (0, -28), (-4, -34), (1, -41)], [(1, -41), (1, -34), (5, -28), (1, -22), (4, -14)], width=.6), a) for i, a in enumerate(range(0, 360, 18)))
    visage = strokes([(-8, -6), (-5, -7.500), (-2, -6)], [(8, -6), (5, -7.500), (2, -6)], [(-1, -4), (-1.500, 3), (1, 3.500)], width=.6) + "".join(piece(WHITE, [(x - 2.500, -3), (x, -4.500), (x + 2.500, -3)], [(x + 2.500, -3), (x, -2), (x - 2.500, -3)], width=.45) + circle(x, -3.200, 1, K, 0) for x in (-5, 5)) + piece(G, [(-3.500, 8), (0, 7), (3.500, 8)], [(3.500, 8), (0, 10), (-3.500, 8)], width=.5)
    return arms("Q wb", B, 4, "PONTA DO SOL", (rays + circle(0, 0, 15.500, G, .7) + visage, 50, 56, 91))


T["3105"] = ponta_do_sol
T["3106"] = lambda: arms("y", K, 4, "VILA DE PORTO MONIZ", *[(star(8, G, k=.45), x, 18, 24) for x in (15, 85)], (grape_of_quina(), 50, 18, 31), (tower(S, R, False, windows=1, w=36, tall=56), 50, 69, 55), *pair(sugar_cane(G, G, G, True), 15, 61, 57), waves(90, 7.500, [S, V, S, V], 3.500, 1.500))


def ribeira_brava():
    out = path("M-20 0V-20H20V0z", S, width=.7) + path("M-14 -23L-11 -50H11L14 -23z", S, width=.7) + path("M-16 -20V-23H16V-20zM-15 -53V-63H-10V-59H-6V-63H-2V-59H2V-63H6V-59H10V-63H15V-53z", S, width=.7) + path("M-13 -50H13L15 -53H-15z", S, width=.6) + "".join(gate(x, -35, 4, 9, K) for x in (-5.500, 5.500)) + gate(0, 0, 15, 17, S) + gate(0, 0, 11, 14, S) + path("M-2 0V-13.500M2 0V-13.500", width=.6)
    rows = "".join(piece(B, [(x, y), (x + 3, y - 3), (x + 7, y)], [(x + 7, y), (x + 3, y + .5), (x, y)], width=.2) for x, y in ((14, 92), (28, 89), (26, 94), (42, 90), (40, 96), (56, 93), (58, 99), (70, 91), (72, 96), (84, 91), (18, 97)))
    return arms("w", V, 4, "RIBEIRA BRAVA", *[(star(5, S), x, 11, 18) for x in (13, 37, 62, 87)], (out, 50, 54, 62), wave(85, 15, S, 3, 2.500), rows, ink=V)


T["3107"] = ribeira_brava


def santa_cruz():
    out = path("M-2 0V-52H2V0zM-4 -52H4V-55H2V-58H4V-60H-4V-58H-2V-55H-4zM-1.700 -60V-67H-6V-71H-1.700V-77H1.700V-71H6V-67H1.700V-60z", S, width=.6) + "".join(path(f"M{-w / 2} {y}H{w / 2}V{y + 5}H{-w / 2}z", S, width=.7) for w, y in ((14, 0), (23, 5), (37, 10), (52, 15)))
    return arms("G wg", V, 5, "SANTA CRUZ", (out, 50, 50, 90), *[(grape_of_quina(G, P), x, 28, 45) for x in (22, 78)])


T["3108"] = santa_cruz


def santana():
    stem = path("M50 54V32M50 44C44 36 38 34 30 30M50 44C56 36 62 34 70 30", line=K, width=2) + path("M50 54V32M50 44C44 36 38 34 30 30M50 44C56 36 62 34 70 30", line=V, width=1.200) + "".join(turned(blade(12, 4, V, DARK, toothed=5), a, x, y) for x, y, a in ((48, 30, 200), (52, 30, -20), (48, 46, 165), (52, 46, 15)))
    trio = "".join(turned(cob(G, V, n=4), a, a * .35, 0) for a in (-16, 16, 0)) + piece(V, [(-9, 8), (-9, 16), (-3, 21)], [(-3, 21), (3, 21)], [(3, 21), (9, 16), (9, 8)], [(9, 8), (0, 14), (-9, 8)], width=.5) + path("M-1.500 21H1.500V29H-1.500z", V, width=.5)
    return arms("G wg", S, 5, "SANTANA", stem, *[(hydrangea(), x, y, 23) for x, y in ((28, 24), (50, 14), (72, 24))], *[(trio, x, 81, 49) for x in (25, 75)])


T["3109"] = santana


def sao_vicente():
    grill = path("M-7 -9H7V7H-7zM-7 -4H7M-7 1.500H7M-2.500 -9V7M2.500 -9V7M-1 7V20M1 7V20", R, width=.8)
    held = group(turned(palm(V, 24, 9, 5), -28), -12, -31, .9) + group(turned(grill, 24), 8, -20, .8)
    man = robed(SILVER, SILVER, None, crown=None, nimbus=None, hair=K, trim=None, hands="hold", man=True)
    coat = piece(R, [(-7, -43), (-10, -34), (-11, -20), (-10, -8)], [(-10, -8), (0, -6.500), (10, -8)], [(10, -8), (11, -20), (10, -34), (7, -43)], [(7, -43), (0, -44.500), (-7, -43)], width=.6) + piece(R, [(-7, -42), (-15, -34), (-14, -28), (-8, -27)], [(-8, -27), (-6, -34), (-7, -42)], width=.5) + piece(R, [(7, -42), (15, -34), (14, -26), (8, -26)], [(8, -26), (6, -34), (7, -42)], width=.5) + path("M-3 -44V-7M3 -44V-7M-3 -32H3M-3 -20H3M-10 -11H10", line=G, width=.9) + strokes([(-8, -24), (-6, -20), (-8, -16)], [(8, -24), (6, -20), (8, -16)], [(-6, -38), (-7, -34)], line=G, width=.8) + "".join(circle(x, -28, 1.900, SKIN, .4) for x in (-10, 9))
    return arms("Q ry", G, 4, "VILA DE S. VICENTE", (circle(0, -54, 9.500, "none", 1.300) + circle(0, -54, 9.500, "none", .7, G) + man + coat + held, 50, 58, 99))


T["3110"] = sao_vicente


def porto_santo():
    sand = path("M4 90C14 80 26 72 50 70C74 72 86 80 96 90L92 94H8z", "#fbe88a", width=.6) + strokes(*[[(x, y), (x + 5, y + 1.500), (x + 11, y - .5)] for x, y in ((34, 74), (50, 74), (26, 78), (40, 79), (56, 78), (68, 79), (18, 84), (32, 84), (48, 84), (62, 84), (76, 84), (14, 88), (28, 88), (44, 88), (60, 88), (74, 88))], line="#a98a1e", width=.5)
    return arms("g", S, 5, "CIDADE DO PORTO SANTO", (dragon_tree(), 50, 38, 70), sand, waves(87, 9, [V, S, V, S], 3, 3))


T["3201"] = porto_santo

# ---------------------------------------------------------------- Açores

shield_of_quinas = lambda: path("M-9 -10H9V4C9 9 4 11 0 11C-4 11 -9 9 -9 4z", B, width=.7) + "".join(circle(x, y, 2.300, S, .45) for x, y in ((-4.300, -5), (4.300, -5), (0, 0), (-4.300, 5), (4.300, 5)))


def flying(fill=TAWNY, wide=82, y=18, line=None):
    """The goshawk of the islands, with the shield in its claws."""
    return (acor(fill, line, group(shield_of_quinas(), 0, 2, .78)), 50, y, None, wide)


def vila_do_porto():
    cloak = piece(G, [(0, -66), (-10, -58), (-18, -44), (-24, -30)], [(-24, -30), (-32, -26), (-30, -16), (-24, -14)], [(-24, -14), (-26, -6), (-14, -1), (0, 0)], [(0, 0), (14, -1), (26, -6), (24, -14)], [(24, -14), (30, -16), (32, -26), (24, -30)], [(24, -30), (18, -44), (10, -58), (0, -66)], width=.6)
    cloak += piece(B, [(0, -62), (-9, -54), (-18, -38), (-22, -27)], [(-22, -27), (-19, -14), (-20, -6)], [(-20, -6), (0, -3), (20, -6)], [(20, -6), (19, -14), (22, -27)], [(22, -27), (18, -38), (9, -54), (0, -62)], width=.5) + strokes([(-15, -40), (-17, -24), (-15, -7)], [(15, -40), (17, -24), (15, -7)], line=G, width=1.300)
    lady = robed(S, S, None, crown=None, hair=K, trim=None)
    return arms("Q wr", S, 4, "VILA DO PORTO", rect(-2, -2, 104, 37, R, .7), (cloak, 50, 77, 66), (lady, 50, 77, 58), (path("M-6 5C-8 0 -7 -4 0 -4C7 -4 8 0 6 5C2 6 -2 6 -6 5zM0 -4V-9M-2 -7H2", G, width=.9), 50, 40, 9), flying(TAWNY, 78, 18), folds="winged")


T["4101"] = vila_do_porto
T["4201"] = lambda: arms("G rw", S, 5, "MUNICÍPIO DE LAGOA", path("M46 58V76H28V84H46V102H54V84H72V76H54V58z", R, width=.6) + "".join(circle(x, y, 6, R, .6) for x, y in ((50, 56), (50, 104), (26, 80), (74, 80))) + path("M46.300 60V76.300H30V83.700H46.300V100H53.700V83.700H70V76.300H53.700V60z", R, width=0), flying(K, 84, 24))


def lajes_das_flores():
    bloom = lambda: path("M-1 0H1V-22H-1z", V, width=.5) + "".join(turned(blade(11, 4, V), a, 0, -5) for a in (-150, -30)) + group(hydrangea("#1c2f9e", 21), 0, -30)
    return arms("Q wb", R, 4, "LAJES DAS FLORES", flying(K, 88, 26, G), *[(bloom(), x, 53, 40) for x in (13, 86)], path("M-4 86C20 80 80 80 104 86V96H-4z", V, width=.6), (beast(S, "cow", R, patches=K) + path("M-14 -20C-12 -16 -11 -12 -13 -9L-10 -9C-8 -13 -9 -18 -11 -22z", G, width=.4) + path("M-13 -9h3l1 4h-5z", G, width=.4), 51, 65, 42), waves(86, 8.500, [S, V, S, S], 3, 2.500))


T["4801"] = lajes_das_flores


def nordeste():
    return arms("g", S, 4, "VILA DE NORDESTE", flying(TAWNY, 90, 21), rect(-2, 44, 104, 29, K, .7), *[(flames(), x, 58.500, 26) for x in (20, 50, 80)], *[wave(y, 15, V, 3.500, 1.500) for y in (74, 98)], *[(turned(trout(), -8 if i % 2 else 8), x, y, 10) for i, (x, y) in enumerate(((21, 83), (52, 82), (83, 83), (38, 104), (63, 104)))])


T["4202"] = nordeste


def ponta_delgada():
    darts = "".join(turned(group(arrow(G, 52), 0, 24), a + 180, 0, 0) for a in (-66, 66, -44, 44, -22, 22, 0))
    return arms("y", R, 5, "PONTA DELGADA", flying(TAWNY, 94, 20), (darts, 50, 72, 64), (bow(S), 50, 74, 13, 72))


T["4203"] = ponta_delgada


def povoacao():
    two = "".join(turned(piece(V, [(-4, 22), (-6, 0), (-3, -20)], [(-3, -20), (4, -6), (3, 22)], width=.5) + group(cob(G, V, n=4), 0, -4, .7), a, a * .5, 0) for a in (-15, 15))
    hull_ = piece(G, [(-36, -14), (-20, -9), (0, -6), (22, -8), (24, -12), (38, -18)], [(38, -18), (37, -4), (30, 4)], [(30, 4), (0, 6), (-26, 4)], [(-26, 4), (-33, -4), (-36, -14)], width=.7) + strokes([(-34, -8), (0, 0), (36, -9)], [(-30, -2), (0, 4), (33, -1)], width=.5)
    masts = path("M-10 -8V-54M2 -7V-46M14 -8V-40", line=K, width=2.600) + "".join(path(f"M{ax} {ay}L{bx} {by}", line=K, width=1.300) + "".join(path(f"M{f(ax + (bx - ax) * t)} {f(ay + (by - ay) * t)}Q{f(ax + (bx - ax) * t + 3)} {f(ay + (by - ay) * t + 14)} {f(ax + (bx - ax) * t * .7 + 12)} -9", line=K, width=.5) for t in (.25, .4, .55, .7, .85, 1)) for ax, ay, bx, by in ((-30, -14, 16, -62), (-14, -10, 30, -52), (2, -10, 36, -40)))
    return arms("Q yg", S, 4, "VILA DA POVOAÇÃO", flying(TAWNY, 80, 18), *[(two, x, 43, 38) for x in (14, 86)], waves(83, 9.500, [V, S, V, S], 3.500, 2.500), (masts + hull_ + group(anchor(K), -30, -5, .32), 50, 60, 57, 70))


T["4204"] = povoacao


def ribeira_grande():
    tone = "#2947c4"
    span = path("M-2 63H102V94H-2z", S, width=.7) + courses(-2, 102, 63, 94, S, 3.500, 7) + path("M-2 65.500H102", width=.6) + "".join(path(f"M{x - 8} 96V80C{x - 8} 74 {x - 4} 72 {x} 72L{x + 3} 73V96z", B, width=.5) + gate(x + 1.500, 95, 13, 21, R) for x in (24, 51, 78))
    return arms("G bw", R, 5, "RIBEIRA GRANDE", flying(TAWNY, 88, 20), (star(5), 50, 50, 21), span.replace(f'stroke="{K}"', f'stroke="{tone}"'), waves(90, 8.500, [S, B, S, S], 3.500, 2.500))


T["4205"] = ribeira_grande


def franca_do_campo():
    def word(text, turn):
        return turned(letters(text, 13, G, 1.300).replace('stroke-width=".25"', 'stroke-width="1.100"'), turn)
    curve = "".join(turned(letters(c, 12, G).replace('stroke-width=".25"', 'stroke-width="1.100"'), a, 50 + 40 * math.sin(math.radians(-a)), 66 + 40 * math.cos(math.radians(a))) for c, a in zip("SICUT", (28, 16, 6, -6, -19)))
    return arms("y", B, 4, "VILA FRANCA DO CAMPO", (word("QUIS", 90), 9, 20, None, 12), (word("DEUS?", -90), 90, 26, 42, 13), curve, (winged_arm(), 28, 58, 40, 54), path("M48.500 52H51.500L51 12L50 8L49 12z", S, width=.6) + path("M43 52H57V55H43z", G, width=.6) + path("M48.500 55H51.500V64H48.500z", G, width=.5) + circle(50, 65, 1.800, G, .5), (scales(), 50, 80, 34, 60), (piece(SKIN, [(-5, -4), (0, -5), (4.500, -3)], [(4.500, -3), (5, 3), (0, 5)], [(0, 5), (-4, 4), (-5, -4)], width=.6) + strokes([(-2, -2), (4, -2)], [(-2, .5), (4.500, .5)], [(-2, 3), (3, 3)], width=.45), 50.500, 58, 9))


T["4206"] = franca_do_campo


class Pointed(Arms):
    """A shield whose foot ends in a point, with an arm above its crown."""

    def __init__(self, *more, crest="", up=46, w=132, **rest):
        super().__init__(*more, **rest)
        self.w, self.crest = w, crest
        k = w / 100
        self.x, self.y = 375 - w / 2, 250 + (53 + up - (222 + up) / 2) * k
        self.outline = "M0 0h100v104q0 9 -9 9h-28q-9 0 -13 10q-4 -10 -13 -10h-28q-9 0 -9 -9z"
        self.inside = self.sheen(rect(self.x, self.y, w, w * 1.250, more[0]))

    def draw(self):
        k = self.w / 100
        place = f'transform="translate({f(self.x)} {f(self.y)}) scale({f(k)})"'
        out = group(self.sheen(self.draw_scroll()) + self.sheen(collar_()) + self.sheen(group(self.crest, -4, -62)), 375, self.y, k)
        out += f'<clipPath id="a"><path d="{self.outline}" {place}/></clipPath><g clip-path="url(#a)">{self.inside}</g>'
        out += f'<g {place}>{path(self.outline, width=1.300)}</g>' + group(self.sheen(d.mural_crown(self.towers, self.metal)), 375, self.y, k)
        return self.sheen.defs() + out


collar_ = lambda: d.collar()


def angra():
    a = Pointed(S, 5, "MUITO NOBRE, LEAL E|SEMPRE CONSTANTE CIDADE|DE ANGRA DO HEROÍSMO", collar=True, folds="turned", crest=group(armed_arm(flesh=SKIN), 0, 0, .95))
    a.add(rect(0, 0, 50, 57, R, .7) + rect(50, 57, 50, 70, R, .7) + path("M50 0V126M0 57H100", width=.7))
    bird = group(wing_up(TAWNY, K, [(0, 0), (5, -9), (12, -16)], (-78, 30), 16, 9), 2, -2) + group(wing_up(TAWNY, K, [(0, 0), (-3, -9), (-1, -18)], (-105, -20), 14, 8), -1, -6) + piece(TAWNY, [(-12, -10), (-9, -14), (-4, -12), (4, -4), (14, 6), (24, 12)], [(24, 12), (18, 14), (6, 9), (-4, 6), (-9, 0), (-12, -10)], width=.6) + circle(-8.500, -11, .8, K, 0) + path("M-11.500 -11L-15 -9L-11.500 -8z", GOLD, width=.4) + "".join(path(f"M{x} 7L{x - 2} 13L{x - 5} 14M{x - 2} 13L{x} 15", line=K, width=1.300) for x in (0, 5))
    lay(a, [(armed_arm(), 25, 29, 50, 42), (armed_arm(), 75, 84, 50, 42), (bird, 75, 29, 40, 42), (bird, 25, 84, 40, 42)])
    small = path("M-14 -14H14V10C14 14 11 14 8 14C3 14 2 15 0 18C-2 15 -3 14 -8 14C-11 14 -14 14 -14 10z", S, width=.7) + "".join(group(quina(few=True), x, y, .9) for x, y in ((0, -8.500), (0, 0), (0, 8.500), (-8, 0), (8, 0)))
    lay(a, [(small, 50, 57, 33)])
    return cloth("G bw") + a.draw()


T["4301"] = angra
T["4302"] = lambda: arms("r", G, 5, "MUI NOTÁVEL CIDADE DA PRAIA DA VITÓRIA", *pair(turned(palm(V, 92, 24, 12), -12), 20, 58, 96), (lion(R, R), 50, 74, 76), flying(TAWNY, 92, 19))


def graciosa():
    a = Arms(K, 4, "SANTA CRUZ DA GRACIOSA")
    keep_ = a.inside
    middle = a.border(K, [], S, 15, 17, 70)
    a.inside = keep_
    lay(middle, [wave(y, 8.500, V, 1.700, 5, .5) for y in (0, 17, 34, 51, 68, 85, 102)])
    small = path("M26 31H74V62C74 76 63 86 50 86C37 86 26 76 26 62z", K, width=1)
    lay(middle, [small, (bunch(G, G, 2, G), 50, 57, 48), flying(TAWNY, 62, 17)])
    return cloth("y") + a.draw()


T["4401"] = graciosa


def calheta_dos_acores():
    leaf = path("M0 0C-6 -2 -13 0 -14 7C-14 12 -10 17 -4 20C-4 15 1 13 5 12C10 10 11 3 7 0C5 -2 2 -2 0 0z", V, width=.6) + strokes([(0, 0), (-3, 9), (-4, 18)], [(-1, 4), (-9, 7)], [(-1, 4), (6, 6)], width=.5)
    pair_ = path("M-14 -4C-4 0 4 6 10 11", line=K, width=2.400) + path("M-14 -4C-4 0 4 6 10 11", line=V, width=1.500) + group(leaf, -14, -4)
    small = lambda c: path("M-8 -9H8V3C8 8 4 10 0 10C-4 10 -8 8 -8 3z", S, width=.7) + c
    george = path("M-2 -9H2V-2H8V2H2V9.700C1 10 -1 10 -2 9.700V2H-8V-2H-2z", R, width=.3)
    return arms("Q bw", S, 4, "VILA DA CALHETA", flying(TAWNY, 82, 25), (small(group(cross_of_christ(), 0, 0, .55)), 23, 42, 20), (small(george), 77, 42, 20), (pair_ + flipped(pair_), 50, 64, 19, 58), path("M24 88C34 80 42 74 50 69C58 74 66 80 76 88L70 96H30z", K, width=.4), waves(82, 8, [V, S, V, S, V], 3, 1.500))


T["4501"] = calheta_dos_acores


def velas():
    ship_ = path("M-6 -6L2 -54M18 -8L24 -50M-26 -14L30 -8M-6 -30L30 -10M24 -46L38 -12", line=G, width=1) + path("M-4 -6L2 -56M19 -8L25 -50", line=K, width=1.600)
    for x0, y0, x1, y1, x2, y2, cx in ((-28, -10, 22, -58, 8, -6, 0), (8, -10, 42, -56, 30, -8, 26)):
        ship_ += piece(S, [(x0, y0), (x0 + (x1 - x0) * .5, y0 + (y1 - y0) * .62), (x1, y1)], [(x1, y1), (x1 - 3, (y1 + y2) / 2), (x2, y2)], [(x2, y2), (x0 + 10, y0 + 3), (x0, y0)], width=.7) + "".join(strokes([(x0 + (x1 - x0) * t, y0 + (y1 - y0) * (t * 1.150 if t < .7 else t)), (x0 + (x2 - x0) * t + 3, y2 - 8 + t * 5)], width=.4) for t in (.25, .4, .55, .7, .85))
    ship_ += "".join(group(cross_of_christ(), x, y, k) for x, y, k in ((-1, -24, .62), (27, -26, .55)))
    ship_ += piece(S, [(-8, -56), (3, -58)], [(3, -58), (2, -46)], [(2, -46), (-9, -46)], [(-9, -46), (-8, -56)], width=.6) + piece(S, [(-8, -53), (-18, -50), (-26, -46), (-36, -42)], [(-36, -42), (-28, -40), (-18, -45), (-9, -48)], [(-9, -48), (-8, -53)], width=.5)
    ship_ += piece(K, [(-26, -11), (-14, -6), (4, -4), (22, -6), (42, -15)], [(42, -15), (30, -1), (22, 4)], [(22, 4), (0, 6), (-20, 3)], [(-20, 3), (-26, -11)], width=.4) + strokes([(-24, -6), (0, 0), (32, -7)], line=G, width=.8)
    small = shield_of_quinas()
    return arms("Q yk", B, 5, "VELAS", rect(-2, -2, 104, 42.500, G, .7), (eagle(R, G, R, pose="wide"), 50, 21, 38, 92), *[(small, x, 28, 18) for x in (15, 85)], waves(92, 7, [S, V, S, S], 3.500, 2.500), (ship_, 48, 69, 54, 82))


T["4502"] = velas
T["4601"] = lambda: arms("Q gk", S, 4, "VILA DAS LAJES DO PICO", wave(80, 11, V, 4, 2.500), wave(99, 12, V, 4, 2.500), (volcano(), 50, 69, 57), flying(K, 90, 23, G))


def madalena():
    cone_ = lambda x, w, h: piece(S, [(x - w / 2, 84), (x - w * .3, 84 - h * .7), (x, 84 - h)], [(x, 84 - h), (x + w * .3, 84 - h * .7), (x + w / 2, 84)], width=.6) + "".join(piece(K, [(x + dx * w, 84 - h * t), (x + dx * w * 1.300 - 1, 84 - h * t + h * .15), (x + dx * w * 1.500, 84 - h * t + h * .3)], [(x + dx * w * 1.500, 84 - h * t + h * .3), (x + dx * w + 1.300, 84 - h * t + h * .15), (x + dx * w, 84 - h * t)], width=.2) for dx, t in ((-.05, .85), (.12, .7), (-.18, .6), (.02, .55), (.25, .5), (-.28, .35), (.12, .38), (-.08, .3), (.3, .3)))
    return arms("y", B, 4, "VILA DA MADALENA", *[(bunch(G, G, 2, G), x, 32, 34) for x in (20, 80)], flying(TAWNY, 86, 21), "".join(cone_(x, w, h) for x, w, h in ((35, 15, 20), (65, 15, 18), (21, 15, 17), (80, 16, 17), (50, 22, 26))), *[(flames(), x, y, h) for x, y, h in ((21, 63, 9), (35, 60, 9), (50, 54, 12), (64, 61, 8), (79, 62, 8))], rect(-2, 84, 104, 40, S, .6) + strokes(*[[(x, y), (x + 5, y + 1.500), (x + 10, y)] for x, y in ((10, 87), (30, 88), (60, 87), (80, 88), (24, 99), (44, 101), (64, 99), (40, 112), (54, 113), (34, 116))], width=.45), *[wave(y, 7, V, 3, 2.500) for y in (90, 104)])


T["4602"] = madalena
T["4603"] = lambda: arms("g", S, 4, "VILA DE S. ROQUE DO PICO", *[(bunch(P, V, 2, V), x, 36, 30) for x in (20, 79)], *[wave(y, 10, V, 3.500, 1.500, .5) for y in (63, 83, 102)], (whale(), 49, 73, None, 88), flying(TAWNY, 88, 23))


def horta():
    k, x0, y0 = 2.050, 272.500, 201
    outer = "M0 0H100V96C100 107 92 110 80 110C62 110 55 112 50 118C45 112 38 110 20 110C8 110 0 107 0 96z"
    middle = "M2.600 2.600H97.400V96C97.400 104 91 107.400 80 107.400C63 107.400 55 109 50 114C45 109 37 107.400 20 107.400C9 107.400 2.600 104 2.600 96z"
    inner = "M18 15H82V80C82 88 78 91 72 91C60 91 54 93 50 99C46 93 40 91 28 91C22 91 18 88 18 80z"
    fields = rect(17, 14, 33.500, 41, S) + rect(50, 14, 33, 41, B) + path("M17 55H50V72C48 78 42 88 34 93H17z", B, width=0) + path("M50 55H83V93H66C58 88 52 78 50 72z", P, width=0) + path("M50 72C48 80 42 88 34 92L50 101L66 92C58 88 52 80 50 72z", P, width=0)
    lines = path("M50 15V72M18 55H82M50 70C48 80 42 88 33 92M50 70C52 80 58 88 67 92", line=K, width=1.500) + path("M50 15V72M18 55H82M50 70C48 80 42 88 33 92M50 70C52 80 58 88 67 92", line=G, width=.9)
    five = "".join(group(shield_of_quinas(), x, y, .48) for x, y in ((34, 23.500), (23.500, 35), (34, 35), (44.500, 35), (34, 46.500)))
    head = piece(S, [(-2, 6), (-6, 9), (-11, 11), (-11, 17)], [(-11, 17), (-1, 20), (10, 17)], [(10, 17), (13, 10), (11, 7), (6, 5)], [(6, 5), (2, 8), (-2, 6)], width=.7) + strokes([(-9, 17), (-9, 12.500), (-3, 9), (2, 11), (7, 8)], width=.5)
    head += piece(S, [(-5.500, -11), (-7, -7), (-6.500, -5)], [(-6.500, -5), (-8, -1.500), (-8.500, 0), (-6.500, .5)], [(-6.500, .5), (-7, 3), (-6, 7), (-3, 10), (1, 9.500), (5, 5)], [(5, 5), (7, 1), (9, -4), (8, -11), (3, -15), (-3, -14.500), (-5.500, -11)], width=.7)  # face, beard and hair in one
    head += strokes([(-5.500, -11), (-2, -11.500), (1, -10), (2.500, -6), (3, -3)], [(3, -3), (1.500, 0), (1.500, 4)], [(3.500, -4), (5, -5), (5.500, -3), (4, -.5), (3, -1)], [(-3, -14), (1, -13.500), (5, -11), (6.500, -7)], [(-1, -13), (2.500, -11.500), (4, -8)], width=.5)
    head += strokes([(-6.300, -5.500), (-5, -6), (-4, -5.400)], [(-2.500, -5.600), (-.5, -6.300), (1, -5.300)], width=.8) + strokes([(-6, -4), (-5, -4.300), (-4.200, -3.800)], [(-2, -3.800), (-.7, -4.300), (.5, -3.700)], [(-4.300, -4.500), (-5, -1.500), (-5.800, -.3)], width=.5) + circle(-5, -3.800, .5, K, 0) + circle(-.700, -3.800, .5, K, 0)
    head += piece(S, [(-5, 1), (-8, 1), (-9.500, 3)], [(-9.500, 3), (-6, 3.200), (-4.700, 2.300)], [(-4.700, 2.300), (-2, 3.600), (1, 3.200)], [(1, 3.200), (-1, 1), (-5, 1)], width=.5) + strokes([(-5.500, 4.200), (-4.500, 4.600), (-3, 4.200)], [(-5, 6), (-4.500, 8), (-3.500, 9)], [(-2.500, 5.500), (-2, 7.500), (-1.500, 9)], [(.5, 5), (.5, 7), (1, 8.500)], [(3, 3), (3, 5), (2.500, 7)], width=.45)
    leaf = lambda s: path(f"M0 -8C{s * 3} -12 {s * 10} -11.500 {s * 15} -9.500V8.500C{s * 10} 6.500 {s * 3} 6 0 10z", S, width=.7)
    book = path("M-16 -8V11C-11 9 -4 8.500 0 12C4 8.500 11 9 16 11V-8", S, width=.7) + leaf(-1) + leaf(1)

    def word(text, high):
        """In the letters of the scrolls, with small ones after the capital."""
        signs = list(d.outlines(text, high / d.CAPITALS))
        x, out = -sum(w for _, w in signs) / 2, ""
        for shape, w in signs:
            out += f'<path d="{shape}" fill="{B}" stroke="{B}" stroke-width=".3" transform="translate({f(x + w / 2)} {f(high / 2)})"/>'
            x += w
        return out
    book += "".join(group(word(t, h), x, y) for t, x, y, h in (("29", -7.700, -4.500, 4.400), ("Abril", -7.700, 2.500, 4), ("de", 7.700, -4.500, 4), ("1826", 7.700, 2.500, 4.300)))
    keep_ = castle_plain()
    orb = path("M-10 8.500H11", line=K, width=2.700) + path("M-10 8.500H11", line=G, width=1.500) + circle(12, 8.500, 1.700, G, .5) + path("M-4 9.500H4V13.500H-4z", G, width=.6)
    orb += path("M-6 7C-11 1 -8 -5 0 -5C8 -5 11 1 6 7z", G, width=.7) + path("M-3 7C-6 2 -4 -4 0 -5C4 -4 6 2 3 7M0 -5V7", width=.6) + path("M-6.500 6.500H6.500V9.500H-6.500z", G, width=.6) + path("M-.700 -5V-7.500H-2.500V-9H-.700V-11H.700V-9H2.500V-7.500H.700V-5z", G, width=.5)
    # The letters stand on a line down the left side, along the foot and up the right side, with round corners
    left = [(9.900, 5 + i * .5) for i in range(156)] + [(24.900 - 15 * math.cos(a), 82.500 + 15.500 * math.sin(a)) for a in [math.pi / 2 * i / 40 for i in range(1, 41)]]
    foot = [(25 + i * .5, 98 + .8 * max(0, (i * .5 - 10) / 15) + 4 * max(0, 1 - abs(25 - i * .5) / 11)) for i in range(1, 51)]
    q = left + foot
    q += [(100 - x, y) for x, y in reversed(q[:-1])]
    text, high = "D.LVIZ Iº À MVITO LEAL CIDADE DA HORTA", 10
    long = [0]
    for a_, b_ in zip(q, q[1:]):
        long.append(long[-1] + math.dist(a_, b_))
    signs = [(shape, (w if c != " " else w * 1.300)) for (shape, w), c in zip(d.outlines(text, high / .7, "cinzel/Cinzel-Bold"), text)]
    narrow = long[-1] / sum(w for _, w in signs)
    s, edge, words = 0, "", ""
    for shape, w in signs:
        t, s = s + w * narrow / 2, s + w * narrow
        i = min(range(len(q)), key=lambda i: abs(long[i] - t))
        (ax, ay), (bx, by) = q[max(0, i - 9)], q[min(len(q) - 1, i + 9)]
        if shape:
            place = f'transform="translate({f(q[i][0])} {f(q[i][1])}) rotate({f(math.degrees(math.atan2(by - ay, bx - ax)))}) scale({f(narrow)} 1) translate(0 {f(high / 2)})"'
            edge += f'<path d="{shape}" fill="{K}" stroke="{K}" stroke-width="1" {place}/>'
            words += f'<path d="{shape}" fill="{G}" {place}/>'
    body = path(outer, G, width=.9) + path(middle, B, width=.6) + edge + words + path(inner, K, G, 2.200) + f'<clipPath id="h"><path d="{inner}"/></clipPath><g clip-path="url(#h)">{fields}</g>' + lines + path(inner, line=K, width=2) + path(inner, line=G, width=1.100) + five + group(head, 66, 34, .9) + group(book, 33.500, 71, .9) + group(keep_, 66, 85, .62) + group(orb, 50, 86, .62)
    return cloth("G wb") + _horta(body, x0, y0, k)


def castle_plain():
    out = path("M-13 0L-12 -18H12L13 0zM-14 -18H-8V-30H-14zM14 -18H8V-30H14zM-9 -20H9V-36H-9z", S, width=.7) + "".join(path(f"M{a} {y}H{b}V{y - 4}H{a}z" + teeth(a, b, y - 4, n, 2.500), S, width=.6) for a, b, y, n in ((-15, -7, -30, 3), (7, 15, -30, 3), (-10, 10, -36, 4), (-13, 13, -18, 6)))
    return out + gate(0, 0, 6, 10, P) + "".join(gate(x, -26, 3, 5, P) for x in (-4, 4)) + group(acor(S), 0, -46, .28)


def crown_of_horta():
    """Five leaves with stones and pearls between them, on a round band. 118 wide, 60 high, its foot on y = 0."""
    band_ = path("M-40 0C-40 -5 -42 -9 -44 -12C-20 0 20 0 44 -12C42 -9 40 -5 40 0C20 6 -20 6 -40 0z", "#b8860b", width=.6) + path("".join(f"M{x} {f(2.500 - abs(x) * .06)}V{f(-4 - abs(x) * .09)}" for x in range(-38, 39, 3)), width=.45)
    out = path("M-44 -10C-20 2 20 2 44 -10L50 -28C44 -30 42 -24 38 -26C34 -22 30 -26 26 -22C20 -18 16 -24 12 -20C6 -16 -6 -16 -12 -20C-16 -24 -20 -18 -26 -22C-30 -26 -34 -22 -38 -26C-42 -24 -44 -30 -50 -28z", G, width=.8)
    out += path("M-45 -13C-20 -2 20 -2 45 -13M-47 -23C-20 -11 20 -11 47 -23", line=K, width=.6)
    y = lambda x: -9 - (x / 45) ** 2 * 8.500
    out += "".join(path(f"M{x - 5} {f(y(x))}L{x} {f(y(x) - 3)}L{x + 5} {f(y(x))}L{x} {f(y(x) + 3)}z", "#1c8a4a", width=.6) for x in (-25, 25)) + "".join(f'<ellipse cx="{x}" cy="{f(y(x))}" rx="{w}" ry="3" fill="{R}" stroke="{K}" stroke-width=".6"/>' for x, w in ((0, 6), (-43, 2), (43, 2))) + "".join(circle(x + dx, y(x) + dy, 1.300, WHITE, .35) for x in (-13, 13, -35, 35) for dx, dy in ((-1.500, 0), (1.500, 0), (0, -1.500), (0, 1.500)))
    for x, base, turn, stone in ((0, -20, 0, "#1c8a4a"), (-27, -24, -10, R), (27, -24, 10, R), (-50, -26, -34, "#1c8a4a"), (50, -26, 34, "#1c8a4a")):
        out += turned(piece(G, [(-3, 2), (-5, -4), (-12, -4)], [(-12, -4), (-9, -9), (-13, -14)], [(-13, -14), (-7, -15), (-7, -20)], [(-7, -20), (-3, -18), (0, -26)], [(0, -26), (3, -18), (7, -20)], [(7, -20), (7, -15), (13, -14)], [(13, -14), (9, -9), (12, -4)], [(12, -4), (5, -4), (3, 2)], width=.7) + strokes([(-4, -6), (-8, -8)], [(4, -6), (8, -8)], [(-3, -13), (-6, -16)], [(3, -13), (6, -16)], width=.5) + f'<ellipse cy="-9" rx="2.300" ry="4" fill="{stone}" stroke="{K}" stroke-width=".7"/>', turn, x, base)
    return band_ + out + "".join(circle(x, yy, 2.700, WHITE, .5) for x, yy in ((-13, -23), (13, -23), (-39, -27), (39, -27)))


def _horta(body, x0, y0, k):
    a = Arms(S, 5, "")
    kriss = turned(path("M-6 -2H6V2H-6z", S, width=.6) + path("M-2 2H2V11H-2z", S, width=.5) + piece(S, [(-4, -2), (-6, -14), (-2, -24), (-5, -34), (0, -46)], [(0, -46), (1, -34), (5, -24), (1, -14), (4, -2)], [(4, -2), (-4, -2)], width=.6) + piece(K, [(0, -2), (-2, -14), (2, -24), (-2, -34), (0, -44)], [(0, -44), (1, -34), (5, -24), (1, -14), (4, -2)], [(4, -2), (0, -2)], width=.2), 116, 10, -76)
    arm = tube([(4, -30), (-9, -44), (-19, -55), (-21, -62), (-15, -70), (-6, -76), (2, -80)], [13, 13.500, 13, 13, 11.500, 9.500, 8], S, .7)[0] + strokes([(-26, -53), (-20, -57), (-14, -57)], [(-27, -61), (-21, -61), (-15, -58)], [(-24, -68), (-19, -64), (-14, -60)], [(-12, -50), (-8, -47), (-3, -46)], width=.55) + kriss + piece(S, [(-1, -82), (6, -85), (12, -80)], [(12, -80), (12, -75), (5, -74), (0, -77), (-1, -82)], width=.6) + strokes([(3, -83), (5, -76)], [(7, -83.500), (8, -76)], width=.45)
    top = a.sheen(group(arm + crown_of_horta(), 50, -1.500, .86))
    whole = a.sheen(body)
    return a.sheen.defs() + group(top + whole, x0, y0, k)


T["4701"] = horta


def santa_cruz_das_flores():
    cross = lambda x, foot, top, w: path(f"M{x - 1.700} {foot}V{top + 10}H{x - w}V{top + 6.500}H{x - 1.700}V{top}H{x + 1.700}V{top + 6.500}H{x + w}V{top + 10}H{x + 1.700}V{foot}z", K, width=.3)
    mound = path("M10 98C22 86 34 74 50 71C62 74 72 86 90 96C94 100 90 122 50 122C20 122 6 110 10 98z", V, width=.6) + strokes([(28, 92), (42, 84), (52, 86)], [(56, 80), (66, 88), (76, 90)], [(24, 102), (38, 98), (48, 102)], [(56, 98), (68, 102), (80, 100)], [(36, 110), (48, 108), (58, 112)], [(44, 78), (48, 84)], width=.55)
    return arms("g", S, 4, "SANTA CRUZ DAS FLORES", cross(33, 84, 53, 6.500), cross(50, 76, 45, 6.500), cross(67.500, 82, 54, 6.500), mound, flying(TAWNY, 80, 24))


T["4802"] = santa_cruz_das_flores


def corvo():
    r = random.Random(3)
    rock = path("M14 98C22 92 28 82 34 76C38 70 38 64 42 60L48 61L52 60L60 62C62 70 66 76 70 82C74 90 80 94 86 98V104H14z", V, width=.6) + strokes(*[[(50 + dx * .4, 64 + abs(dx) * .3), (50 + dx * .8, 78 + r.uniform(-4, 4)), (50 + dx * 1.300, 95)] for dx in range(-26, 27, 4)], line=DARK, width=.9)
    bird = piece(K, [(-6, -17), (-9, -20), (-7, -24), (-2, -24), (0, -20), (0, -16), (5, -10), (8, -2), (13, 5)], [(13, 5), (6, 4), (0, 0)], [(0, 0), (-4, -5), (-4, -12), (-3, -16), (-6, -17)], width=.4) + strokes([(-2, -12), (0, -5), (4, 0)], [(1, -14), (4, -6), (8, 2)], line="#c9ced6", width=.6) + circle(-4.500, -21.500, .8, WHITE, 0) + path("M-1 0V4M3 2V5M-3 4H1M1 5H6", line=K, width=1.200) + path("M-7 -21C-11 -21 -12 -18 -12 -16L-8 -18.500z", K, width=.3) + piece(R, [(-15, -23), (-11, -22), (-9, -17), (-12, -12)], [(-12, -12), (-14, -10), (-16, -13)], [(-16, -13), (-13, -17), (-15, -23)], width=.4)
    return arms("Q wk", S, 4, "CORVO", rock, (bird, 50, 49, 27), waves(95, 7, [S, V, S, S], 3, 2), flying(K, 82, 18, G))


T["4901"] = corvo
