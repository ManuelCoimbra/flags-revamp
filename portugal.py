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
