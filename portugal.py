"""The municipalities of Portugal: for each the flag, the field, the towers of its crown, the scroll, and what is on the shield.

Places are in hundredths of the width of the shield. A charge is (picture, x, y, height), or (picture, x, y, height, width)
for a box it has to fit; text without a place covers the whole shield.
"""
import math
import random

import draw_towns as d
import figures as fig
from charges import *
from draw_flags import circle, f, group, path, rect
from draw_towns import Arms, gyronny, quarterly, quina, quinas, santiago
from metals import GOLD, SILVER

T = {}
SHADES = {"y": GOLD, "w": "#fff", "r": RED, "b": BLUE, "g": GREEN, "p": PURPLE, "k": BLACK}
S, G, R, B, V, P, K = SILVER, GOLD, RED, BLUE, GREEN, PURPLE, BLACK
M = flipped


def cloth(text):
    """G yg: eight wedges, yellow and green. g: in the older wording. Q: quarters. X: yellow at the sides. y: one colour."""
    kind, _, two = text.partition(" ")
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
    line = [(-20, 32), (-7, 37), (8, 30), (15, 14), (12, -3), (0, -17), (-16, -25), (-27, -31), (-31, -40)]
    body, (a, b) = tube(line, [18, 20, 19, 17, 15, 11, 7, 5, 4], G, .6)
    body = piece(G, [(-32, -38), (-42, -43), (-46, -52), (-37, -49), (-31, -53), (-25, -57), (-27, -47), (-29, -39)], [(-29, -39), (-32, -38)], width=.5) + body
    body += "".join(path("".join(f"M{f(a[i][0] * t + b[i][0] * (1 - t))} {f(a[i][1] * t + b[i][1] * (1 - t))}q1.500 1.600 3 0" for t in (.8, .5, .2)), line="#3d3000", width=.4) for i in range(8, 30, 3))
    head = piece(G, [(-10, 24), (-20, 20), (-28, 23), (-33, 29), (-42, 32), (-44, 36), (-38, 38), (-28, 36)], [(-28, 36), (-38, 41), (-39, 45), (-30, 47), (-20, 49), (-10, 46)], [(-10, 46), (-5, 36), (-10, 24)], width=.6)
    head += circle(-23, 29, 2, S, .4, BLACK) + circle(-23.400, 29, 1, BLACK) + strokes([(-13, 25), (-9, 35), (-13, 46)], [(-28, 27), (-23, 25), (-18, 27)], width=.5)
    head += piece(G, [(-22, 48), (-25, 58), (-18, 55), (-14, 59), (-11, 46)], [(-11, 46), (-22, 48)], width=.5)
    both = M(body) + body + M(head) + head
    return arms("G yg", S, 5, "CIDADE DE ESPINHO", bars(-9, 118, [V, S] * 6 + [V]), (both, 50, 56, 104))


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
    return arms("b", S, 4, "SEVER DO VOUGA", river, *[(M(turned(trout(), -47)), x, y, 20) for x, y in ((22, 24), (48, 52), (74, 80))], (fir(V, G, w=34, tall=44), 79, 25, 44), (tree(fruit=G, w=40, h=24, high=16, thick=3.500, n=9), 20, 76, 42, 36))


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
T["0209"] = lambda: arms("Q wr", K, 4, "VILA DE MÉRTOLA", (rider(S, K, True, badge=group(santiago(R), 0, -2, .3), mantle=S).replace(f'stroke="{K}" stroke-width="1"', f'stroke="{G}" stroke-width="1"'), 51, 57, 112, 96), *[(hammer(S), x, 9, 13) for x in (12, 23)])


def dead_woman():
    out = piece(S, [(-22, 2), (-10, -5), (4, -6), (18, -3), (28, 0)], [(28, 0), (22, 4), (4, 5), (-12, 5), (-22, 2)], width=.6) + strokes([(-8, -3), (2, -1), (10, 3)], [(0, -5), (8, -1), (18, 2)], [(12, -4), (18, -1), (24, 1)], width=.45)
    out += piece("#4a2a12", [(-22, -5), (-28, -5), (-32, 0), (-30, 5), (-22, 5)], [(-22, 5), (-22, -5)], width=.4) + circle(-24.500, 0, 3.600, SKIN, .45, BLACK) + strokes([(-26, -1), (-25, -.6)], [(-26, 1.600), (-25, 1.300)], width=.45)
    return out + tube([(-14, 2), (-20, 7), (-29, 8)], [3, 2.400, 2], SKIN, .4)[0]


T["0210"] = lambda: arms("G yk", S, 5, "NOTÁVEL VILA DE MOURA\nCIDADE", ground(76, V), (tower(K, G, False, w=32, tall=52), 50, 47, 86), (dead_woman(), 50, 98, 13))
T["0211"] = lambda: arms("Q yg", K, 4, "VILA DE ODEMIRA", (tower(S, R, False), 50, 18, 31), *[(sheaf([ear(G, 20, 7) for _ in range(3)], None, 14, 6), x, 18, 29) for x in (17, 83)], rect(0, 35, 100, 32, S, .6), *[(tree(V, G, K, w=36, h=26, high=16, cork=R, n=8), x, 51, 31) for x in (24, 76)],
                         path(ripple(78, 3) + ripple(101, 3, start=False, back=True) + "z", S, width=.4) + path(ripple(82.500, 3) + ripple(96.500, 3, start=False, back=True) + "z", B, width=.4), *[(trout(), x, y, 10) for x, y in ((20, 89), (50, 88.500), (81, 89))])
T["0212"] = lambda: arms("Q wr", R, 4, "OURIQUE", ground(97, S, 1, light=V), (rider(S, R), 49, 60, 94), (tower(S, R, False), 11, 29, 19), (tower(S, R, False), 89, 29, 19), (sun(visage=False), 11, 11, 15), (crescent(S, -90), 89, 11, 15))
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
T["0510"] = lambda: arms("Q yb", S, 4, "VILA DE REI", chief(R, 30), (turned(palm(G, 80, 30, 12), 82), 50, 16, 20, 82), (cross_pattee(), 17, 50, 24), (quinas_of_old(1) if False else group(quina(few=True), 0, 0, 3), 50, 50, 24), (cross_of_christ(), 83, 50, 24), *[bar(y, 8, B, 3) for y in (79, 95, 111)])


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
    return arms("g", S, 4, "VILA NOVA DE POIARES", roots, (pine(3), 21, 47, 84), (M(pine(6)), 79, 47, 84), (tint(bee(K), black=K).replace(f'fill="{BLACK}"', f'fill="{G}"') if False else bee(G), 50, 14, 22), (swallow(), 48, 44, 27), (M(swallow()), 50, 72, 27))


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
    return arms("G rw", S, 5, "CIDADE DE MONTEMOR-O-NOVO", path("M-4 63C20 47 80 47 104 63V70H-4z", K, width=.5), (walls + group(top, 0, -36), 50, 28, 48), (crescent(R, -90) if False else crescent(R, 65), 16, 17, 19), (star(16, R, k=.62), 82, 18, 25), bars(86, 122, [B, S, B, S, B, S, B], 2.500, 2), (bridge(S, 3, 100, 27, crenels=False), 50, 75, 27))


T["0706"] = montemor_novo


def spray():
    out = "".join(turned(ear(V, 24, 20, None, 6), a) for a in (-26, 26, -1)) + "".join(turned(ear(V, 20, 16, None, 5), a) for a in (-44, 44))
    return out + "".join(turned(blade(26, 1.500, V), a) for a in (-160, -20)) + "".join(path(f"M0 0L{x} 8", line=V, width=1.500) for x in (-4, 0, 4)) + group(bow(R, 1.100), 0, 0)


T["0707"] = lambda: arms("Q yg", S, 4, "VILA DE MORA", (spray(), 50, 58, 106, 92), border=(K, around(bee(G), 18), 22, 26, 56))


def mourao():
    out = path("M-34 0V-22H34V0z" + teeth(-34, 34, -22, 11, 3), G, width=.7) + courses(-34, 34, -22, 0, G)
    out += "".join(turret(x, -22, t, w, G, K, 3, windows=((.55, 5, 9),)) for x, t, w in ((-20, -52, 14), (20, -52, 14), (0, -61, 15)))
    return out + gate(0, 0, 17, 16, K, True)


T["0708"] = lambda: arms("y", B, 4, "MOURÃO", (sun(), 21, 21, 32), (quinas(1, True), 50, 21, 28), (crescent(S, 90) if False else crescent(S, -90), 77, 21, 25), (mourao(), 50, 67, 62))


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
    return arms("Q rw", S, 4, "ARRUDA DOS VINHOS", hill_, side, M(side).replace("scale(-1 1)", "translate(100 0) scale(-1 1)", 1) if False else group(side, 100, 0, -1, 1), grapes, group(grapes, 100, 0, -1, 1), vine([(50, 26), (50, 14), (42, 6)], S, V, V, (), 1, 5) + group(bunch(S, V, 0, K, False), 42, 14, .6) + group(bunch(S, V, 0, K, False), 57, 14, .6), (keep_, 50, 62, 78), (quinas(1, True), 50, 52, 26))


T["1102"] = arruda


def wide_tree(fill, fruit=None, stem=K, w=88, h=36, high=60, seed=2, n=20, dark=None, roots=True):
    """An old tree: a broad crown, branches that show below it, and roots that spread wide."""
    out = piece(stem, [(-8, 2), (-5, -14), (-7, -30), (-20, -44)], [(-20, -44), (-6, -36), (-3, -46)], [(-3, -46), (4, -46)], [(4, -46), (6, -36), (20, -46)], [(20, -46), (8, -30), (5, -14), (9, 2)], [(9, 2), (-8, 2)], width=.4)
    out += path("M-14 -40L-28 -44M14 -42L30 -46M-10 -34L-20 -34M10 -36L22 -37", line=stem, width=2)
    if roots:
        for p, wd in (([(-6, 0), (-18, 4), (-32, 2), (-40, 4)], 4), ([(-4, 2), (-14, 10), (-26, 14), (-34, 22)], 4), ([(-2, 2), (-8, 14), (-10, 26)], 3.500), ([(2, 2), (4, 14), (12, 26)], 3.500), ([(5, 2), (16, 9), (28, 14), (36, 22)], 4), ([(6, 0), (20, 3), (34, 1), (42, 3)], 4), ([(-20, 11), (-30, 10)], 2), ([(20, 11), (32, 9)], 2), ([(-8, 14), (-18, 22)], 2), ([(5, 14), (0, 24)], 2)):
            out += tube(p, [wd * k for k in (1, .7, .45, .15)][:len(p)] if len(p) > 2 else [wd * .7, .3], stem, .3)[0]
    out += group(crown_of_leaves(w, h, fill, dark or DARK, seed, 17, 40), 0, -high)
    if fruit:
        out += "".join(circle(x, y - high, 2.100, fruit, .45) for x, y in spots(w * .84, h * .76, n, seed + 3))
    return out


T["1103"] = lambda: arms("g", S, 4, "VILA DE AZAMBUJA", (wide_tree(V), 50, 57, 104, 88), *[(lis(R), x, 57, 31) for x in (24, 76)])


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
    return arms("G yk", G, 5, "LOURES", (font_, 50, 57, 92), border=(P, [line + leaves_] and [], 22, 25, 57)) if False else _bordered("G yk", P, line + leaves_, [(fruit, x, y, 13) for x, y in r_], G, (font_, 50, 57, 92), "LOURES", (22, 25, 57))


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


T["1108"] = lambda: arms("Q yg", R, 4, "VILA DA LOURINHÃ", hill(92, K, V, 4), (lourinha(), 50, 52, 88, 88), (crescent(S, -90) if False else crescent(S, 90 - 180), 15, 15, 20), (sun(), 83, 18, 29), *[(lis(), x, 74, 36) for x in (24, 76)])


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


def around_shield(text, high, at=6.200, start=0, colour=K):
    """Letters that go around the shield, from its top middle to the right, their heads outwards."""
    half, straight = 50 - at, 68 - at
    parts = [half, straight, math.pi * half, straight, half]
    size = high / d.CAPITALS
    signs = [(shape, w, c) for (shape, w), c in zip(d.outlines(text, size), text)]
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
            x, y, a = 100 - at, at + t - half, 90
        elif t < half + straight + math.pi * half:
            q = (t - half - straight) / half
            x, y, a = 50 + half * math.cos(q), 68 + half * math.sin(q), 90 + math.degrees(q)
        elif t < half + 2 * straight + math.pi * half:
            x, y, a = at, 68 - (t - half - straight - math.pi * half), 270
        else:
            x, y, a = at + t - half - 2 * straight - math.pi * half, at, 0
        out += f'<path d="{shape}" fill="{colour}" stroke="{colour}" stroke-width=".3" transform="translate({f(x)} {f(y)}) rotate({f(a)}) translate(0 {f(high / 2)})"/>'
    return out


def elvas():
    knight = rider(G, G, False, S)
    cloth_ = piece(G, [(-22, -33), (-10, -36), (4, -36), (20, -37), (28, -30)], [(28, -30), (30, -16), (27, -6)], [(27, -6), (18, -9), (8, -7), (-4, -9), (-16, -7), (-26, -10)], [(-26, -10), (-27, -20), (-22, -33)], width=.6)
    cloth_ += "".join(group(quinas(1, True), x, y, .42) for x, y in ((-18, -27), (18, -28), (-17, -14), (0, -14), (17, -14)))
    flagged = path("M14 -30L-22 -84", line=K, width=1.500) + f'<g transform="rotate(-34)">{path("M-3 -84H19V-64H-3z", S, width=.6)}{group(quinas(1, True), 8, -74, .48)}</g>'.replace("rotate(-34)", "translate(-24 -12) rotate(-34)")
    return _bordered("r", S, around_shield("CUSTODI NOS, DOMINE UT PUPILAM OCULI.", 9, 6.400, 7) + path("M50 2V11M45.500 6.500H54.500M48 2H52M48 11H52M45.500 4.500V8.500M54.500 4.500V8.500", line=K, width=1.300), [], R, (M(knight + cloth_) if False else M(rider(G, G, False, S, blade=0) if False else knight), 50, 52, 86, 88), "CIDADE|DE|ELVAS", (13.500, 13.500, 73), 5) if False else _elvas()


def _elvas():
    a = Arms(S, 5, "CIDADE|DE|ELVAS", collar=True)
    a.add(around_shield("CUSTODI NOS, DOMINE UT PUPILAM OCULI.", 8.800, 6.600, 7) + path("M50 2.500V10.500M46 6.500H54M48.300 2.500H51.700M48.300 10.500H51.700M46 4.800V8.200M54 4.800V8.200", line=K, width=1.300), span=(0, 100))
    keep_ = a.inside
    small = a.border(S, [], R, 13.500, 13.500, 73)
    a.inside = keep_
    man = rider(G, G, False, S, blade=0)
    cover = piece(G, [(-20, -36), (-8, -37), (4, -36), (16, -37), (26, -34)], [(26, -34), (30, -20), (28, -8)], [(28, -8), (18, -11), (8, -9), (-4, -11), (-14, -9), (-22, -12)], [(-22, -12), (-24, -24), (-20, -36)], width=.6)
    cover += "".join(group(quinas(1, True), x, y, .4) for x, y in ((-15, -29), (20, -29), (-14, -17), (3, -17), (20, -17)))
    lance = path("M4 -26L-15 -80", line=K, width=1.500) + group(path("M-11 -10H11V10H-11z", S, width=.7) + group(quinas(1, True), 0, 0, .5), -1, -76)
    lay(small, [path("M8 104C28 96 72 96 92 104V122H8z", V, width=.6), (man, 50, 55, 92, 90)] if False else [path("M8 103C28 95 72 95 92 103V122H8z", V, width=.6), (M(turned(lance, 0) + man + cover), 50, 55, 92, 88)])
    return cloth("r") + a.draw()


T["1207"] = _elvas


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
    return arms("Q yg", K, 4, "VILA DE GAVIÃO", (cross_of_malta(), 50, 53, 90), ring_ and (ring_, 50, 53, 96, 92), (bow(R, 1.300), 50, 97, 10), (bunch(S, V, 0, V, False), 50, 107, 15), (eagle("#a5672f", G, G, pose="wide"), 50, 54, 40, 84))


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
    out = path("M9 92V74H12V13H30V54H70V13H88V74H91V92z", K, width=.4) + path(teeth(9.500, 32, 13, 4, 4) + teeth(68, 90.500, 13, 4, 4) + teeth(30, 70, 55, 9, 3.500), K, width=.3) + rect(9, 12, 23.500, 4, K, .2) + rect(67.500, 12, 23.500, 4, K, .2)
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
T["1306"] = lambda: arms("G br", G, 5, "MUNICÍPIO DA MAIA", chief(K, 36), (eagle(G, G, G, pose="wide"), 50, 22, 40, 92) if False else (eagle_that_rises(), 50, 23, 26, 88), (three_ears(V, R), 50, 63, 54), (cross_pattee(), 17, 62, 27), (cross_of_malta(R), 84, 62, 27), *[path(ripple(y, 3, 2.500) + ripple(y + 6, 3, 2.500, start=False, back=True) + "z", c, width=.45) for y, c in ((89, B), (95, S), (101, B))])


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
T["1310"] = lambda: arms("G gp", S, 5, "MUNICÍPIO DE PAREDES", hill(92, V, K, 7), (wide_tree(V, G, K, 90, 36, 58, 5, 20, K, False), 50, 48, 92, 92), vine([(42, 95), (52, 84), (60, 70), (54, 56), (44, 48), (32, 44), (18, 48)], P, V, None, (), 1.150, 10) + vine([(60, 72), (66, 58), (78, 48), (84, 50)], P, V, None, (), 1.150, 9), (bunch(P, V, 2, V), 22, 64, 38), (bunch(P, V, 2, V), 80, 62, 38))
T["1311"] = lambda: arms("G wr", B, 5, "PENAFIEL", (eagle(G, K, K, pose="up"), 50, 57, 106, 96), (cross_of_christ(), 50, 55, 29), *[(sword(S, S), x, 52, 82) for x in (13, 87)])
T["1313"] = lambda: arms("G wb", B, 5, "PÓVOA DE VARZIM", (rosary_anchor(), 50, 58, 104), (sun(visage=False), 17, 15, 24), (crescent(S, 90 - 180) if False else crescent(S, -90 + 180 + 180), 84, 15, 21), ink=G)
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
