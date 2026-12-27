"""The parishes of Portugal: drawn like the municipalities (portugal.py), each after its description in the Diário da República.

The keys are the official codes of the parishes. Most have a crown of three silver towers (Law 53/91), those that are towns four.
"""
import importlib
import json
import math
import random

import draw_towns as d
import figures
from charges import *
from draw_flags import circle, f, group, path, rect
from draw_towns import quina, santiago, scallop
from figures import face, tube
from metals import GOLD, SILVER
from portugal import B, G, K, P, R, S, V, M, arms, bars, pair

T = {}
PALE = "#f3f4f6"  # silver in its light, for walls and birds as big as the shield


def castelo_sesimbra():
    shield = path("M-8 -9H8V0C8 6 4 9.500 0 12C-4 9.500 -8 6 -8 0z", B, width=.6)
    shield += "".join(circle(x, y, 1.250, S) for y, xs in ((-6, (-4.500, 0, 4.500)), (-2.500, (-2.300, 2.300)), (1, (-4, 0, 4)), (4.500, (-2, 2)), (8, (0,))) for x in xs)
    hooks = ""
    for s in (-1, 1):
        bend = f"M{-s * 11.500} -13.500L{s * 6} 6C{s * 9} 11 {s * 17.500} 9.500 {s * 17.500} 3.500C{s * 17.500} .500 {s * 16} -2 {s * 13} -4"
        hooks += f'<circle cx="{-s * 13.500}" cy="-16" r="2.800" fill="none" stroke="{K}" stroke-width="1.500"/>' + path(bend, line=K, width=2) + path(f"M{s * 12} -7L{s * 11.500} .800L{s * 16.500} -1.500z", K, width=.3)
    maul = path("M-2.300 -7L-2.800 14.500C-2.800 17.500 2.800 17.500 2.800 14.500L2.300 -7z", B, width=.5) + path("M-8.500 -20C-4 -22.500 4 -22.500 8.500 -20L4.800 -9C5 -7 4 -6 2.800 -5.500H-2.800C-4 -6 -5 -7 -4.800 -9z", B, width=.6)
    maul += path("M-4.800 -9C-2 -10.500 2 -10.500 4.800 -9", width=.5)
    # Its walls lean, and stand wider than its towers
    fort = path("M-40 0L-37 -14L-34.500 -17" + d.battlement(-34, 34, -20, 14, 2.600) + "L34.500 -17L37 -14L40 0z", R, width=.6) + d.stones(-37, 37, -19, 0)
    for x, w, high in ((-28, 14, 26), (28, 14, 26), (0, 14, 35)):
        fort += group(path(f"M{-w / 2} -14V{-high}L{-w / 2 - 2} {-high - 1}V{-high - 3}" + d.battlement(-w / 2 - 2, w / 2 + 2, -high - 3, 3, 3.400) + f"L{w / 2 + 2} {-high - 1}L{w / 2} {-high}V-14z", R, width=.6) + d.stones(-w / 2, w / 2, -high - 2, -14), x, 0)
        fort += rect(x - 1.100, -high + 3, 2.200, 5, K) + (rect(x - 1.100, -19, 2.200, 5, K) if not x else path(f"M{x - 1.300} -4.500L{x - .700} -11H{x + 1.500}L{x + 1} -4.500z", K, width=0))
    fort += group(d.door(13.500, 13.500, R, .6) + d.door(10.500, 11.500, K, .5), 0, 0)
    return arms("r", S, 3, "CASTELO - SESIMBRA", *pair(crescent(V, 180), 18.500, 17, 27), (shield, 50, 16.500, 24), (fort, 50, 54, 42, 80), (hooks + maul, 50, 95, 36))


def fort_of_sesimbra():
    """The fort of Santiago: walls that lean, a higher work between them, and a round sentry box on each of the four corners. On 0, 0; 80 wide."""
    def box(x, y):
        out = path("M-5.600 -1L-1.500 5H1.500L5.600 -1z", PALE, width=.55) + path("M-4.800 -2V-14H4.800V-2z", PALE, width=.6) + path("M-4.800 -15.500C-4.500 -21.500 4.500 -21.500 4.800 -15.500z", PALE, width=.6)
        out += "".join(path(f"M-6 {a}H6V{a + 1.700}H-6z", PALE, width=.5) for a in (-15.500, -2)) + path("M0 -26L1.500 -23L.600 -20H-.600L-1.500 -23z", PALE, width=.45)
        return group(out + rect(-1, -11.500, 2, 5, K), x, y)
    keep = path("M-20 0L-16 -46" + d.battlement(-15, 15, -55, 5, 2.800) + "L16 -46L20 0z", PALE, width=.7) + path("M-16 -46H16", width=.6) + d.stones(-16.500, 16.500, -45.500, -16)
    low = path("M-40 0L-32 -24L-31 -36H-24L-20 -32.500H20L24 -36H31L32 -24L40 0z", PALE, width=.7) + path("M-32 -24H32", width=.6) + d.stones(-34, 34, -23.500, 0)
    return low + keep + path("M-32 -24H-18M18 -24H32", width=.6) + box(-32, -29) + box(32, -29) + box(-16.500, -47) + box(16.500, -47)


def boat_of_sesimbra():
    """The black boat of the bay, its one slanting sail set; an eye at its bow. 52 wide."""
    out = path("M-3 -4V-34", line=K, width=1.300) + path("M-19 -7C-9 -20 6 -34 24 -45C18 -31 17 -18 19 -5C8 -9 -8 -10 -19 -7z", S, width=.55)
    out += path("M-20 -7C-10 -20 6 -35 27 -47", line=K, width=1.200)
    out += path("M-21 -8C-13 -1 12 -.500 24 -4.500C26 -4.500 26.500 -1 25.500 2C20 6.500 -8 7 -20 4C-22 1 -22 -4 -21 -8z", K, width=.5)
    out += path("M-19.500 -4.500C-12 .5 10 1.200 23 -2.500L23 -4C10 -.600 -10 -1 -19.500 -6.500zM-19 -2.500V3L-9 .5z", S, width=0) + circle(-16.500, .2, 1, K)
    return out + circle(-21, -9.500, 2, K) + circle(23.500, -5.500, 1.900, K) + path("M-20 -4L-24.500 1", line=K, width=1.200)


def santiago_sesimbra():
    water = bars(82, 122, [S, V, S, V, S], 2.300, 4)
    return arms("w", R, 3, "SANTIAGO - SESIMBRA", (fort_of_sesimbra(), 50, 49, 82, 84), (santiago(R), 49, 51, 32), water,
                (boat_of_sesimbra(), 53, 77, 47))


def heap_of_salt():
    return path("M0 -15L17 15H-17z", S, width=.7) + path("M0 -15L17 15H6z", "#aab0ba", width=0) + path("M0 -15L17 15H-17z", "none", width=.7)


def gambia():
    boat = path("M-33 -9C-18 -2 16 -2 33 -12C31 -2 25 5 18 6H-17C-25 4 -31 -2 -33 -9z", G, width=.7) + path("M-31.500 -5.500C-17 1 16 1 31.500 -8", line=K, width=1.500)
    boat += path("M-30 -9.500C-16 -5 16 -5 30 -11", line=K, width=.6)
    oars = "".join(path(f"M{x} -12L{x + 21} 5L{x + 27} 7L{x + 24} 1.500L{x + 1} -13.500z", G, width=.45) for x in (-9, 0))
    return arms("w", B, 3, "GÂMBIA-PONTES-ALTO DA GUERRA", (scallop(S), 50, 20, 32), (santiago(R, scale=.62, blade=36), 50, 19.500, 27), *pair(heap_of_salt(), 23, 53, 31, False),
                d.waves(0, 93, 100, 27, 3, [S, B, S], 4), (boat + oars, 51, 86, 24))


def flamingo(fill=PALE):
    """It stands on one leg and looks to the left; the other leg is bent. 40 wide, 72 high."""
    far = strokes([(5, -31), (12, -24), (3, -17)], line=K, width=2.600) + strokes([(5, -31), (12, -24), (3, -17)], line=fill, width=1.500)
    leg = path("M1.500 -33L.600 -17L-1 -1.500", line=K, width=2.700) + path("M1.500 -33L.600 -17L-1 -1.500", line=fill, width=1.600) + path("M-1.500 -2L-7 .5L-1.500 .200L-2.500 2L1.500 .400L1 -2z", fill, width=.45)
    neck = "M-8 -45C-14 -47 -14 -53 -10 -57C-6 -61 -6 -67 -11 -67.500C-14.500 -68 -16 -65 -16 -62.500L-19.500 -62C-19.500 -68 -16 -72 -10.500 -71.500C-3 -71 -1 -63 -5.500 -56.500C-8 -53 -7.500 -51 -3 -51"
    body = neck + "C4 -53 12 -50 17 -44C20 -40.500 23 -37 25 -33C20 -33.500 17 -34 14 -33C7 -30 -4 -33 -8 -40C-9 -42 -9 -44 -8 -45z"
    beak = path("M-15.800 -65.500C-19 -65.500 -21 -62.500 -20.500 -57.500L-18.500 -55.500C-17.500 -58 -16.500 -60 -15 -62z", fill, width=.5) + path("M-20.700 -60C-21 -58 -20 -56.500 -18.500 -55.500C-18 -57 -17.500 -58.500 -16.800 -59.500z", K, width=.3)
    wing = path("M-2 -46C5 -49 12 -46 17 -40L24 -34.500C17 -36 9 -34 3 -37C-1 -39.500 -3 -43 -2 -46z", fill, width=.5) + strokes([(4, -43), (11, -41), (18, -37.500)], [(3, -40), (9, -38.500), (15, -36.500)], width=.4)
    return far + leg + path(body, fill, width=.65) + beak + wing + circle(-13.500, -66.500, .7, K)


def amphora(fill=G):
    """Roman: long, ending in a point, two ears at its neck. 16 wide, 44 high."""
    ears = "".join(path(f"M{s * 2.800} -18.500C{s * 8} -20.500 {s * 9} -14 {s * 5.200} -10", line=K, width=2.500) + path(f"M{s * 2.800} -18.500C{s * 8} -20.500 {s * 9} -14 {s * 5.200} -10", line="#d9a916", width=1.300) for s in (-1, 1))
    body = path("M-2.600 -20L-3 -14C-7.500 -11.500 -8 -6 -7 1C-6 9 -3.500 15 -1.800 21.500H1.800C3.500 15 6 9 7 1C8 -6 7.500 -11.500 3 -14L2.600 -20z", fill, width=.65)
    return ears + body + path("M-4 -22.500H4V-20H-4z", fill, width=.55) + path("M-6.900 -8C-3 -6.500 3 -6.500 6.900 -8M-7.300 -5.500C-3 -4 3 -4 7.300 -5.500", line=K, width=.45)


def sado():
    return arms("w", R, 3, "SADO", (flamingo(), 50, 45, 74), *pair(amphora(), 17, 60, 40), d.waves(0, 95, 100, 25, 3, [S, B, S], 4), folds="looped")


def carved_dolphin(fill=G):
    """As in old coats of arms: the head up and to the left, a scaly back at the right, the tail in a bow to the left. 42 wide, 34 high."""
    body, _ = figures.tube([(8, -9), (10, 0), (6, 9), (-3, 12), (-11, 9), (-13, 1), (-14, -7)], [11, 13, 11, 7.500, 6, 4.200, 2.400], fill, .6)
    fin = path("M-13 -6C-16 -4 -17 0 -21 2C-20 -1 -21 -2 -23 -3C-21 -5 -21 -6 -24 -9C-21 -9 -21 -11 -22 -14C-18 -13 -13 -11 -13 -6z", fill, width=.5) + strokes([(-15, -6.500), (-18, -8), (-20, -11)], [(-15, -6), (-18, -6), (-22, -4)], width=.4)
    head = path("M13.500 -9C13 -15 9 -18 5 -16.500C2 -15.500 .500 -12.500 -.500 -9.500C-1.500 -7 -3.500 -6.500 -3 -4.500C-1 -3.500 1 -4.500 2.500 -5.500L1 -2.500C5 -1.500 13 -3 13.500 -9z", fill, width=.6)
    crest = path("M7 -17C7.500 -20.500 10.500 -21.500 11 -19C13 -20 14.500 -17.500 13 -14.500C16.500 -11 17.500 -5 16 0C15 2 14.500 0 14.800 -3C14.500 -8 13 -12 9 -14.500z", fill, width=.5)
    scales = strokes([(9, -1), (11, 1), (13.500, 0)], [(8, 3), (10, 5), (13, 4)], [(6, 7), (8, 9), (11, 8)], [(1, 10), (2, 12), (5, 13)], [(-5, 10.500), (-5, 12.500), (-3, 14.500)], [(-11, 6), (-9, 7), (-8, 8.500)], width=.45)
    return body + fin + head + crest + scales + circle(6, -11.500, 1, K) + path("M-2.500 -5.500C0 -5.500 2 -7 3.500 -8", line=K, width=.5)


def sao_sebastiao():
    keep = path("M-14 -20L-12 -46L-14 -48V-52" + d.battlement(-14, 14, -53, 5, 3) + "L14 -52V-48L12 -46L14 -20z", PALE, width=.7) + d.stones(-12, 12, -46, -26) + path("M-14 -48H14M-12 -46H12", width=.5) + rect(-2, -41, 4, 6, K, .3)
    curtain = path("M-52 0" + d.battlement(-52, 52, -26, 13, 3) + "L52 0z", PALE, width=.7) + d.stones(-50, 50, -26, 0)
    arrows = group(turned(group(arrow(G), 0, 22), 57), 0, 0) + group(turned(group(arrow(G), 0, 22), -57), 0, 0)
    return arms("w", V, 3, "SETÚBAL - S. SEBASTIÃO", group(keep + curtain + d.door(9, 12, V), 50, 80), (arrows, 50, 13, 20), *pair(carved_dolphin(), 31, 97, 27))


T["151101"] = castelo_sesimbra
T["151102"] = santiago_sesimbra
T["151208"] = sado
T["151207"] = gambia
T["151205"] = sao_sebastiao
def oak_leaf(x, y, turn, k=1.0, fill=V):
    """A leaf with round lobes that grows from x, y, upwards before it is turned. 9 wide, 15 high."""
    edge = "M-.5 0C-.6 -1.500 -1 -2.500 -2 -2.600C-3.800 -2.500 -3.500 -5 -2 -5.200C-5 -5.500 -5.200 -8.700 -2.700 -8.700C-5 -9.500 -4.300 -12.300 -2.300 -11.800C-3 -14 -1.300 -15.300 0 -15.300"
    right = "C1.300 -15.300 3 -14 2.300 -11.800C4.300 -12.300 5 -9.500 2.700 -8.700C5.200 -8.700 5 -5.500 2 -5.200C3.500 -5 3.800 -2.500 2 -2.600C1 -2.500 .6 -1.500 .5 0z"
    r = f'<g transform="translate({x} {y}) rotate({turn}) scale({k})">'
    return r + path(edge + right, fill, width=.4) + path("M0 0V-13.500M0 -4L2.200 -6M0 -4L-2.200 -6M0 -7.500L2.200 -9.500M0 -7.500L-2.200 -9.500", line=ink(fill), width=.3) + "</g>"


def oak_sprig(nut=V, cup=V, leaf=V, high=34, stalk=None):
    """Of oak or cork oak: a leaf at the top, two on each side and three acorns, on a stem from 0, 0."""
    out = path(f"M0 0C1 {-high * .3} -.5 {-high * .5} 0 {-high * .62}", line=stalk or leaf, width=1.700)
    out += oak_leaf(0, -high * .58, 0, 1) + oak_leaf(0, -high * .22, -66, .92) + oak_leaf(0, -high * .22, 66, .92) + oak_leaf(0, -high * .42, -52, .92) + oak_leaf(0, -high * .42, 52, .92)
    return out + "".join(group(turned(acorn(nut, cup, .9), t), x, -high * .5 + y) for x, y, t in ((-4.500, 4, 200), (4.500, 4, 160), (0, -1, 180)))


def lozenge(fill, w=16, h=20):
    return path(f"M0 {-h / 2}L{w / 2} 0L0 {h / 2}L{-w / 2} 0z", fill, width=.6)


def hills(*tops, foot=122):
    """Round hills from side to side: (middle, top, half width), the far ones first."""
    return "".join(path(f"M{x - w} {foot}C{x - w * .72} {y + (foot - y) * .35} {x - w * .42} {y} {x} {y}C{x + w * .42} {y} {x + w * .72} {y + (foot - y) * .35} {x + w} {foot}z", V, width=.6) for x, y, w in tops)


def tide(top, colours, amp=2.500, n=3, foot=122):
    return bars(top, foot, colours, amp, n)


def ogee_portal():
    """Three arches whose tops rise to a point, faced with blue tiles, between two pillars. 88 wide, 58 high, its feet on 0."""
    tiles = lambda x0, x1, y0, y1: path("".join(f"M{x} {y0}V{y1}" for x in range(x0, x1, 3)) + "".join(f"M{x0} {y}H{x1}" for y in range(y0, y1, 3)), line=S, width=.45)
    out = ""
    for x in (-28, 0, 28):
        shape = f"M{x - 14} -24V-37C{x - 7} -37.500 {x - 3} -42 {x} -48C{x + 3} -42 {x + 7} -37.500 {x + 14} -37V-24H{x + 10}C{x + 10} -36 {x - 10} -36 {x - 10} -24z"
        name = f"t{x + 28}"
        out += path(shape, B, width=0) + f'<clipPath id="{name}"><path d="{shape}"/></clipPath><g clip-path="url(#{name})">{tiles(x - 14, x + 15, -49, -22)}</g>' + path(shape, "none", width=.6)
        out += path(f"M{x - 14} -37C{x - 7} -37.500 {x - 3} -42 {x} -48C{x + 3} -42 {x + 7} -37.500 {x + 14} -37V-39.500C{x + 7} -40 {x + 3} -45 {x} -51.500C{x - 3} -45 {x - 7} -40 {x - 14} -39.500z", S, width=.5)
        out += path(f"M{x - 11} -24C{x - 11} -37.500 {x + 11} -37.500 {x + 11} -24H{x + 9}C{x + 9} -34.500 {x - 9} -34.500 {x - 9} -24z", S, width=.45)
        out += path(f"M{x - 1.700} -51L{x - 1.200} -54L{x} -58L{x + 1.200} -54L{x + 1.700} -51z", S, width=.45) if x else ""
    for x in (-42, -14, 14, 42):
        w = 4.500 if abs(x) > 20 else 3.200
        out += path(f"M{x - w} 0V-3H{x - w + 1}V-20H{x - w}V-24H{x + w}V-20H{x + w - 1}V-3H{x + w}V0z", S, width=.55) + path(f"M{x - w} -3H{x + w}M{x - w} -20H{x + w}", width=.4)
    for x in (-42, 42):
        out += path(f"M{x - 4} -24V-37H{x + 4}V-24zM{x - 5} -37H{x + 5}V-39H{x - 5}zM{x - 2} -39L{x} -44L{x + 2} -39z", S, width=.5)
    return out + path("M-1 -51V-57H-4V-59H-1V-63H1V-59H4V-57H1V-51z", G, width=.45)


def plough(fill=G):
    """Of wood: a long beam to the left with its hook, the share below, one handle at the right. 74 wide, 28 high."""
    out = path("M-36 -8C-24 -5 -12 -3 0 -4C6 -5 9 -9 14 -9.500L15 -7C10 -6 7 -1.500 0 -.800C-14 0 -26 -3 -36 -5.200z", fill, width=.55)
    out += path("M-37 -9.500V-3M-33 -9V-2.500", line=K, width=1.500) + path("M-37 -9.500V-3M-33 -9V-2.500", line=G, width=.8)
    out += path("M-10 12L12 10L16 -1C19 -7 26 -12 37 -13.500L37 -10.500C28 -8.500 22 -4 19.500 1L15 13L-8 14.500z", fill, width=.6) + path("M-10 12L-8 14.500L4 13.700L6 10.600z", "#fff", width=.45)
    return out + path("M4 -3L7 10.300M7.500 -4L10.500 10", width=.5)


T["150203"] = lambda: arms("y", V, 3, "S. FRANCISCO - ALCOCHETE", (ogee_portal(), 50, 38, 66, 92), (plough(), 50, 94, 24, 76))


def acacia():
    """A long branch of acacia across the shield: rows of fine leaflets, and yellow balls. 88 wide, 30 high."""
    stem = [(42, 14), (38, 6), (28, 2), (14, 1), (0, 4), (-16, 0), (-30, -3), (-40, -2)]
    out = path("M40 16L43 14C41 4 34 0 26 -.200C14 -1 6 3 -2 2.700C-14 1 -28 -5 -42 -3.500C-28 -3 -16 3.500 -2 5C8 5 14 2.200 24 2.500C32 3 38 7 40 16z", G, width=.45)
    twigs = ((-34, -3.500, -110, 13), (-24, -2, 70, 13), (-20, -1, -70, 14), (-8, 2, -115, 13), (-4, 4, 80, 12), (6, 3, -65, 15), (14, 1, 65, 11), (20, 0, -100, 14), (28, 1, -50, 14), (-38, -3, 100, 11))
    for x, y, turn, long in twigs:
        twig = path(f"M0 0H{long}", line=G, width=.7) + "".join(path(f"M{i} 0L{i + 1.600} {s * 4.200}C{i + 2.900} {s * 3.600} {i + 2.300} {s * 1.200} {i} 0z", G, width=.22) for i in [1.500 + 1.750 * n for n in range(int(long / 1.750))] for s in (-1, 1))
        out += f'<g transform="translate({x} {y}) rotate({turn})">{twig}</g>'
    return out + "".join(circle(x, y, 1.900, G) + f'<circle cx="{x}" cy="{y}" r="1.900" fill="none" stroke="{K}" stroke-width=".35"/>' for x, y in ((-30, 3), (-28, -9), (-13, 7), (-13, -6), (2, -4), (9, 8), (13, -8), (24, 7), (24, -8)))


def saveiro():
    """The beach boat of the Costa, both ends high, with its eye. 88 wide, 32 high."""
    out = path("M-44 -26C-41 -14 -34 -7 -24 -5C-8 -2.500 14 -2.500 28 -6C36 -8 41 -14 43 -23L45 -22C44 -8 38 2 30 5C10 9 -14 9 -28 5C-38 1 -44 -12 -46 -25z", S, width=.7)
    out += path("M-44 -21C-41 -11 -34 -4.500 -24 -2.500C-8 0 14 0 29 -3.500C36 -5 41 -10 43.500 -18", line=K, width=1.700) + path("M-44 -21C-41 -11 -34 -4.500 -24 -2.500C-8 0 14 0 29 -3.500C36 -5 41 -10 43.500 -18", line=G, width=1)
    out += path("M-31 3.500C-14 8 12 8 31 3.500C31 5 30 5.500 28 6.500C10 10 -14 10 -27 6.200z", R, width=.45)
    return out + path("M-35 -4C-33 -6.500 -30 -5.500 -28.500 -2.500C-31 -1 -33.500 -1.500 -35 -4z", G, width=.45) + circle(-31.500, -3.500, 1, K)


def costa_da_caparica():
    fish = trout(G)
    return arms("G yr", B, 5, "COSTA DA CAPARICA", (acacia(), 50, 16, 30, 90), (sun(), 50, 52, 42), (saveiro(), 50, 82, 32, 90), tide(93, [S, V, V], 2.200, 3), (fish, 50, 106, 13, 32))


T["150303"] = costa_da_caparica



T["150501"] = lambda: arms("y", K, 3, "AZINHEIRA DOS BARROS E S. MAMEDE DO SÁDÃO", (leafy_tree(S, S, G, w=60, high=62, leaves=110, long=6, thick=4.500, dark="#5b6068"), 50, 33, 56, 66), *pair(ear(G, stalk=16, n=8), 15, 62, 44), (lozenge(G, 26, 34), 50, 100, 34))


def rice():
    """A sheaf of rice whose heavy ears bend to both sides, tied with blue. 40 wide, 34 high."""
    out = ""
    for s, reach, high in ((-1, 18, 20), (1, 18, 20), (-1, 11, 28), (1, 11, 28), (1, 1.500, 31)):
        line = [(0, 0), (s * reach * .2, -high * .5), (s * reach * .6, -high * .95), (s * reach, -high * .78)]
        out += path(f"M{-s * 3} 6L{line[0][0]} 0C{line[1][0]} {line[1][1]} {line[1][0]} {-high} {line[2][0]} {line[2][1]}", line=V, width=1)
        for i in range(8):
            a = i / 7
            x, y = line[2][0] + (line[3][0] - line[2][0]) * a, line[2][1] + (line[3][1] - line[2][1]) * a * a
            for k in (-1, 1):
                out += f'<g transform="translate({x:.2f} {y:.2f}) rotate({s * (60 + 60 * a) + k * 32})">' + path("M0 0C-1.200 -1.300 -1 -3.300 0 -4.300C1 -3.300 1.200 -1.300 0 0z", V, width=.3) + "</g>"
    return out + path("M-4 -1.500C-1.500 -.500 1.500 -.500 4 -1.500V1.500C1.500 2.500 -1.500 2.500 -4 1.500z", B, width=.4) + path("M0 1.500L-6 7M0 1.500L6 7M0 .500C-6 -3 -8 2 -1 1.500M0 .500C6 -3 8 2 1 1.500", line=B, width=1.100)


def big_oak(fill=V, w=66, high=70, seed=4):
    """An oak with its roots, clusters of its lobed leaves on bent boughs."""
    r = random.Random(seed)
    out = trunk(high * .62, 6.500, fill, forks=3, spread=w * .52, seed=seed)
    ends = [(x * w / 2, -high * y) for x, y in ((-.82, .52), (-.66, .74), (-.34, .9), (0, .96), (.34, .9), (.66, .74), (.82, .52), (-.44, .62), (.44, .62), (0, .72), (-.2, .5), (.2, .5))]
    for x, y in ends:
        turn = math.degrees(math.atan2(x, -(y + high * .45))) if y < -high * .46 else (90 if x > 0 else -90)
        out += path(f"M{x * .35:.1f} {-high * .42:.1f}Q{x * .6:.1f} {y * .82:.1f} {x:.1f} {y:.1f}", line=fill, width=1.500)
        for a in (-105, -55, 0, 55, 105):
            out += oak_leaf(round(x, 1), round(y, 1), turn + a + r.uniform(-9, 9), .78, fill)
    return out


T["150505"] = lambda: arms("b", G, 3, "CARVALHAL - GRÂNDOLA", (big_oak(), 50, 43, 82, 76), *pair(rice(), 17.500, 67, 32), tide(89, [V, S, V], 2.800, 3))


def eucalyptus():
    """A slim trunk, bare below, under loose heaps of leaves. 28 wide, 56 high."""
    out = path("M-1.200 0L-.700 -26L-6 -38M-.300 -22L5 -36M0 -26L1 -46", line=K, width=1.500) + path("M-4 0C-2 -1.500 2 -1.500 4 0z", K, width=.3)
    for x, y, w, h, s in ((0, -47, 17, 15, 1), (-7, -39, 15, 13, 2), (7, -38, 15, 14, 3), (-5, -28, 13, 10, 4), (6, -27, 12, 9, 5)):
        out += group(crown_of_leaves(w, h, V, seed=s, lobes=9, tufts=9), x, y)
    return out


T["150503"] = lambda: arms("b", S, 3, "MELIDES", (lis(B), 50, 22, 34), (fir(V, None, K, roots=False, tall=54, w=30), 27, 62, 56), (eucalyptus(), 73, 62, 54), tide(97, [V, S, V], 2.200, 5), folds="looped")


def half_cog(fill=K, rim=S):
    """The upper half of a wheel with teeth, its hub and spokes. 44 wide, 23 high."""
    pts = []
    for i in range(12):
        a = 180 + i * 180 / 11.5
        for da, r in ((0, 18), (1.800, 22), (6.500, 22), (8.300, 18)):
            pts.append((r * math.cos(math.radians(a + da)), r * math.sin(math.radians(a + da))))
    d_ = "M" + "L".join(f"{x:.2f} {min(y, 0):.2f}" for x, y in pts) + "z"
    out = path(d_, rim, rim, 1.800) + path(d_, fill, width=0) + path("M-22 0H22V1.500H-22z", fill, rim, .7)
    for s in (-1, 1):
        out += path(f"M{s * 13} -1.500C{s * 13} -5 {s * 11} -9 {s * 8} -11L{s * 4.500} -4.500L{s * 5.500} -1.500z", V, rim, .6)
    return out + path("M-3 -1C-3 -13 -1.500 -12.500 0 -13C1.500 -12.500 3 -13 3 -1z", "none", rim, .5) + circle(0, -2.500, 1.300, rim)


def fragata(sail=K, light=S, trim=S, strip=None):
    """The cargo boat of the Tejo to the left: a mast that leans back, a peaked mainsail and a foresail. 62 wide, 66 high."""
    edge = light if sail == K else K
    out = path("M-7 -4L3 -62L4.500 -62L-3.500 -4z", K, edge, .5) + path("M3 -61L-30 -10M3 -61L-11 -8M3.500 -61L2 -5M2 -53L18 -57", line=K, width=.9)
    out += path("M1 -59C-8 -46 -22 -24 -28 -11C-20 -9 -13 -8.500 -9 -9C-4 -24 -1 -42 1 -59z", sail, edge, .7)
    out += path("M3.500 -52L19 -58C18 -42 21 -24 26 -11C16 -13 6 -12 -2 -9C2 -24 3 -38 3.500 -52z", sail, edge, .7) + path("M1 -51L21 -59", line=K, width=1.600)
    out += path("M-32 -13C-22 -8 14 -7 34 -12C33 -6 29 0 25 3C8 5.500 -14 5.500 -27 3C-31 -1 -33 -7 -32 -13z", K, edge, .6)
    return out + path("M-31 -9.500C-26 -7 -18 -5.500 -11 -5L-14 3.500L-27 2C-29 -2 -30.500 -6 -31 -9.500z", trim, width=.4) + path("M-30 -10C-18 -5.500 14 -4.500 33 -9", line=edge, width=.7) + path("M24 -11L31 -15L37 -14", line=K, width=1.600)


T["150603"] = lambda: arms("Q yg", V, 4, "FREGUESIA DA MOITA", (half_cog(), 50, 17.500, 20), *pair(tree(G, None, G, roots=False, w=22, h=16, high=24, thick=2.600), 18, 21, 30), *pair(heap_of_salt(), 18, 50, 17, False),
                          rect(0, 86, 100, 40, V) + "".join(bar(88.500 + 6 * i, 3, S, 1.500, 4) + bar(91.500 + 6 * i, 3, B, 1.500, 4) for i in range(4)), (fragata(), 51, 58, 58), folds="looped")

def stook():
    """A thick low sheaf of green corn, tied with red. 32 wide, 28 high."""
    out = "".join(path(f"M{x * .55:.1f} 0L{x * .42:.1f} -12L{x:.1f} -25", line=V, width=1.500) for x in range(-15, 16, 2))
    out += path("M-9 0L-6.500 -12L-14 -23H14L6.500 -12L9 0C4 1.500 -4 1.500 -9 0z", V, width=.5)
    for i, x in enumerate(range(-15, 16, 3)):
        out += group(turned(path("M0 1C-2 -1 -1.700 -5 0 -7C1.700 -5 2 -1 0 1zM0 -7V-9.500M-1 -5.500L-2 -8.500M1 -5.500L2 -8.500", V, width=.35), x * 2), x, -22 - (i % 2) * 2.500)
    out += path("".join(f"M{x * .7:.1f} -1L{x * .45:.1f} -11M{x * .45:.1f} -14L{x} -21" for x in range(-11, 12, 3)), line=K, width=.35)
    return out + path("M-7 -14C-3 -12.500 3 -12.500 7 -14V-11C3 -9.500 -3 -9.500 -7 -11z", R, width=.5)


T["150711"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS DE PEGÕES", *pair(bunch(P, V), 19, 20, 30), (santiago(R, blade=42), 50, 31, 48), *pair(stook(), 19, 65, 26, False), (stook(), 50, 95, 26))


def embattled_orle():
    """A line of black stones along the edge of the shield, with merlons that point inwards."""
    def ring(gap):
        r = 50 - gap
        return f"M{gap} {gap}H{100 - gap}V68A{r} {r} 0 0 1 {gap} 68z"
    out = path(ring(11), line=K, width=5) + "".join(rect(x - 3.400, 16.500, 6.800, 5, K) for x in (29, 43, 57, 71)) + "".join(rect(x, y - 3.400, 5, 6.800, K) for x in (16.500, 78.500) for y in (31, 46, 61))
    for a in (15, 38, 62, 118 - 38, 100, 118, 142, 165):
        out += f'<g transform="translate({50 + 31 * math.cos(math.radians(a)):.2f} {68 + 31 * math.sin(math.radians(a)):.2f}) rotate({a})">' + rect(-2.500, -3.400, 5, 6.800, K) + "</g>" if a != 80 else ""
    joints = "".join(f"M{x} 8.500V13.500" for x in range(20, 90, 8)) + "".join(f"M{x} {y}H{x + 5}" for x in (8.500, 86.500) for y in range(20, 76, 8))
    for a in range(6, 180, 12):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        joints += f"M{50 + 36.500 * c:.2f} {68 + 36.500 * s:.2f}L{50 + 41.500 * c:.2f} {68 + 41.500 * s:.2f}"
    return out + path(joints, line=S, width=.7)


T["150802"] = lambda: arms("Q wr", S, 3, "FREGUESIA DE PALMELA", embattled_orle(), (santiago(R), 50, 43, 42), (bunch(P, V), 50, 77, 28), folds="looped")


def stone_pine():
    """A pine with its roots, tufts of needles like fans and three dark cones. 44 wide, 72 high."""
    out = path("M-2.500 -4C0 -18 -3 -30 -1 -44L2 -44C3 -30 5 -18 3 -4C5 0 9 1 12 6C7 3 5 3 3 1C3 5 5 7 4 11C1 8 1 4 0 1C-3 4 -7 4 -10 8C-9 3 -5 1 -2.500 -4z", V, width=.5)
    ends = ((-18, -38), (18, -38), (-16, -50), (16, -50), (-8, -58), (8, -58), (0, -62), (0, -46), (-9, -44), (9, -44))
    for x, y in ends:
        out += path(f"M0 -34Q{x * .6} {y + 12} {x} {y}", line=V, width=1.700)
    for x, y in ends:
        out += "".join(path(f"M{x} {y}L{x + 8 * math.sin(math.radians(a)):.2f} {y - 8 * math.cos(math.radians(a)):.2f}", line=V, width=.85) for a in range(-110, 111, 20))
    return out + "".join(group(cone(P, 1.500), x, y) for x, y in ((-9, -40), (9, -40), (0, -50)))


def pall(fill, w, edge=0):
    return path("M-8 -10L50 48L108 -10", line=fill, width=w) + path("M50 47V130", line=fill, width=w)


T["150803"] = lambda: arms("Q py", G, 4, "PINHAL NOVO", pall(K, 23) + pall(S, 11), *pair(stone_pine(), 20.500, 78, 66, False))


def angel():
    """The angel of Quinta do Anjo: long blue wings and a short blue tunic; a wavy sword in one hand, a shield on the other arm. 46 wide, 76 high."""
    skin = "#f0c8a4"
    out = ""
    for s in (-1, 1):
        wing = piece(B, [(s * 3, -61), (s * 7, -72), (s * 13, -73), (s * 18, -62), (s * 19, -44), (s * 17, -27)], [(s * 17, -27), (s * 11, -34), (s * 5, -46), (s * 3, -61)], width=.6)
        out += wing + strokes(*[[(s * (8 + i * 2.300), -66 + i * 3), (s * (11 + i * 1.700), -50 + i * 2), (s * (9 + i * 1.900), -38 + i * 2.300)] for i in range(4)], line=ink(B), width=.4)
    for s in (-1, 1):  # legs with sandals
        out += tube([(s * 3, -26), (s * 4, -14), (s * 5, -3)], [5, 4, 2.600], skin, .5)[0] + path(f"M{s * 5 - 1.500} -3L{s * 5 - 4} .500H{s * 5 + 2.500}L{s * 5 + 1.500} -3z", skin, width=.45) + path(f"M{s * 5 - 4} .500H{s * 5 + 2.500}M{s * 5 - 1.600} -3H{s * 5 + 1.600}M{s * 5 - 1.800} -5.500H{s * 5 + 1.600}", line="#6a3f1c", width=.8)
    out += piece(B, [(-6, -58), (0, -60), (6, -58), (6, -48), (5, -42)], [(5, -42), (8, -30), (10, -21)], [(10, -21), (4, -23), (-3, -20), (-9, -22)], [(-9, -22), (-6, -34), (-5, -42), (-6, -58)], width=.6)
    out += path("M-5.500 -42C-2 -40 2 -40 5.500 -42V-40C2 -38 -2 -38 -5.500 -40z", B, width=.45) + strokes([(-3, -39), (-4, -30), (-5, -22)], [(1, -39), (1, -30), (0, -21)], [(4, -39), (5, -30), (6, -22)], [(-5, -57), (0, -50), (5, -44)], line=ink(B), width=.45)
    out += tube([(-6, -56), (-10, -48), (-10.500, -38)], [4.600, 3.600, 2.600], skin, .5)[0] + path("M-7 -59C-10 -57 -11.500 -53 -11.500 -50L-7 -48L-5 -54z", B, width=.5)
    out += path("M-13.500 -37.500H-7.500V-36H-13.500z", R, width=.35) + path("M-11.600 -36C-13 -31 -9.500 -29 -11.500 -24C-13 -20 -9.500 -18 -10.500 -13C-8 -18 -11.500 -20 -9.800 -24C-8 -29 -11 -31 -9.600 -36z", S, width=.45)
    out += path("M12 -61C19 -56 19 -44 12 -38C5 -43 5 -56 12 -61z", S, width=.6)
    return out + face(0, -66, 1.150, hair="#6a3f1c")


def beaker(fill=R):
    """A low pot shaped like a bell, of the people who lived here in the age of copper. 34 wide, 22 high."""
    out = piece(fill, [(-16, -22), (-13, -15), (-15, -8), (-10, -1), (0, 0)], [(0, 0), (10, -1), (15, -8), (13, -15), (16, -22)], [(16, -22), (0, -21), (-16, -22)], width=.7)
    out += f'<ellipse cx="0" cy="-22" rx="16" ry="2.600" fill="#2a1512" stroke="{K}" stroke-width=".7"/>' + path("M-13.500 -16.500C-5 -14.500 5 -14.500 13.500 -16.500M-13.500 -13.500C-5 -11.500 5 -11.500 13.500 -13.500M-14.800 -8C-5 -5.500 5 -5.500 14.800 -8M-13 -4.500C-5 -2.500 5 -2.500 13 -4.500", line=K, width=.45)
    return out + path("".join(f"M{x} -12.500L{x + 2.500} -7L{x + 5} -12.500" for x in range(-13, 10, 4)), line=K, width=.4)


T["150804"] = lambda: arms("b", G, 3, "QUINTA DO ANJO - PALMELA", *pair(santiago(R, blade=34), 15.500, 27, 40), (angel(), 50, 43, 74), (beaker(), 50, 97, 21))


def cork_sprig():
    """Of cork oak: a stem with two leaves below and three acorns above. 24 wide, 36 high."""
    out = path("M0 0C1 -8 -1 -16 0 -27M0 -14C-4 -16 -7 -18 -7.500 -22M0 -14C4 -16 7 -18 7.500 -22", line=V, width=1.300)
    return out + oak_leaf(0, -4, -58, 1.050) + oak_leaf(0, -4, 58, 1.050) + "".join(group(acorn(V, V, 1.900), x, y) for x, y in ((0, -28), (-7.500, -22), (7.500, -22)))


def three_ears(tie=None):
    ears = "".join(turned(ear(V, stalk=16, n=7), a) for a in (-26, 26, 0))
    knot = path("M-3 -5.500H3V-2.500H-3z", tie or V, width=.4) + path("M-2 -4C-10 -8 -12 0 -3 -3.500M2 -4C10 -8 12 0 3 -3.500M-1.500 -3L-6 3M1.500 -3L6 3", line=tie or V, width=1.300)
    return ears + knot


T["150901"] = lambda: arms("b", G, 3, "ABELA", (lis(B), 50, 22, 35), (cork_sprig(), 24, 62, 46), (three_ears(R), 72, 62, 50, 44), tide(90, [B, S, B, S], 2.400, 3), folds="looped")
def old_bridge():
    """Black, from side to side, its road a low arch over three open ones. 100 wide, 34 high."""
    shape = "M-50 -19C-24 -37 24 -37 50 -19V0H41V-8C41 -19 23 -19 23 -8V0H11V-10C11 -22 -11 -22 -11 -10V0H-23V-8C-23 -19 -41 -19 -41 -8V0H-50z"
    out = path(shape, K, width=.6)
    joints = "".join(f"M-50 {y}H50" for y in range(-30, 0, 4)) + "".join(f"M{x} {y}V{y + 4}" for j, y in enumerate(range(-34, 0, 4)) for x in range(-48 + 4 * (j % 2), 50, 8))
    out += f'<clipPath id="ob"><path d="{shape}"/></clipPath><g clip-path="url(#ob)">' + path(joints, line=S, width=.45) + "</g>"
    return out + path("M-50 -16C-24 -34 24 -34 50 -16", line=S, width=.7)


T["150902"] = lambda: arms("Q rw", S, 4, "ALVALADE - SANTIAGO DO CACÉM", (santiago(R, blade=46), 50, 34, 60), (three_ears(), 19, 43, 40, 33), (oak_sprig(), 81, 43, 40), (old_bridge(), 50, 86, 33, 100))
T["150903"] = lambda: arms("Q gy", G, 4, "CERCAL DO ALENTEJO", hills((68, 64, 48), (31, 62, 46)), (oak_sprig(high=36), 50, 37, 66), *pair(lozenge(R, 18, 18), 19, 20, 18))


def locomotive():
    """A steam engine to the left: chimney, two domes, cab, three wheels on each side and its cowcatcher. 76 wide, 40 high."""
    line = "#d9dce1"
    out = rect(-26, -27, 46, 14, K, .5) + f'<ellipse cx="-26" cy="-20" rx="2.500" ry="7" fill="{K}" stroke="{line}" stroke-width=".6"/>'
    out += path("M-17 -27V-26.500M-8 -27V-13M2 -27V-13M11 -27V-13", line=line, width=.9) + path("M-25 -27L-25.500 -37H-27.500V-39.500H-19.500V-37H-21L-21.500 -27z", K, line, .35)
    out += path("M-11 -27V-31C-11 -33 -5 -33 -5 -31V-27zM-9 -32.500V-34.500H-7V-32.500z", K, line, .35) + path("M0 -27V-30C0 -33 5 -33 5 -30V-27z", K, line, .35)
    out += path("M13 -13V-34H11V-36.500H34V-34H31V-13z", K, line, .4) + path("M19 -31.500H25.500V-20H19z", S, width=.4) + path("M31 -24L37 -22L38 -13H31z", K, line, .4)
    out += rect(-30, -13, 69, 3.500, K, .3) + path("M-29 -11.300H38", line=line, width=.5, more=' stroke-dasharray="1.200 1.200"') + path("M-30 -13V-9L-38 0H-29L-26 -9.500z", K, line, .35) + path("M-35.500 -.500L-29 -8.500M-32.500 -.500L-28 -8.500", line=line, width=.45)
    out += f'<ellipse cx="-32" cy="-11.500" rx="1.700" ry="3.300" fill="{K}"/>' + rect(28, -9.500, 8, 5, K)
    for x in (-18, -3, 12, ):
        out += circle(x, -5.500, 6.300, K) + f'<circle cx="{x}" cy="-5.500" r="4.700" fill="{S}"/>' + path("".join(f"M{x} -5.500L{x + 5 * math.cos(math.radians(a)):.2f} {-5.500 + 5 * math.sin(math.radians(a)):.2f}" for a in range(0, 360, 45)), line=K, width=.75) + circle(x, -5.500, 1.500, K)
    return out + path("M-18 -4.500H12", line=K, width=1.300)


T["150904"] = lambda: arms("Q rw", S, 4, "ERMIDAS - SADO", (lis(B), 19, 24, 28), (santiago(R, blade=34), 50, 22, 40), (oak_sprig(), 81, 23, 29), (locomotive(), 50, 67, 38, 66), tide(91, [B, S, B, S], 2.200, 4))


def orange_bough():
    """A straight bough of an orange tree from the lower left to the upper right, with leaves and fruit. About 94 wide, 50 high."""
    out = path("M-45 23L46 -23L45 -25L-46 21z", V, width=.4)
    for i in range(12):
        x, y, s = -39 + i * 7.300, 20 - i * 3.700, 1 if i % 2 else -1
        out += path(f"M{x} {y}L{x + s * 3} {y + (6 if s > 0 else -6)}", line=V, width=.8)
        for a in (-26 - 62 * s * -1, -26 - 25 * s * -1):
            out += f'<g transform="translate({x} {y}) rotate({a})">' + path("M0 0C3 -3.200 8 -3 11 0C8 2.400 3 2.400 0 0z", V, width=.4) + "</g>"
        if i % 2 == 0 and i:
            out += circle(x + 1, y + 6.500, 2.700, "#f07a14") + f'<circle cx="{x + 1}" cy="{y + 6.500}" r="2.700" fill="none" stroke="{K}" stroke-width=".4"/>'
    return out


T["150907"] = lambda: arms("b", S, 3, "SANTO ANDRÉ - SANTIAGO DO CACÉM", (orange_bough(), 50, 59, 60, 92), (M(orange_bough()), 50, 59, 60, 92), (M(figures.raven_leaning()), 50, 20, 26), tide(92, [B, S, B, S], 2.600, 3))


def hind(fill=B):
    """A roe deer that walks to the left, with a small pair of horns. 40 wide, 38 high."""
    line = ink(fill)
    out = "".join(tube([(x, -20), (x + a, -10), (x + b, 0)], [4.800, 2.400, 1.700], fill, .45)[0] for x, a, b in ((-8, -.5, -2), (13, 3, 2)))
    out += piece(fill, [(-13, -27), (-6, -29), (4, -28), (13, -29), (18, -25), (18, -18)], [(18, -18), (12, -17), (3, -16), (-6, -16), (-12, -19), (-14, -23), (-13, -27)], width=.6)
    out += "".join(tube([(x, -20), (x + a, -10), (x + b, 0)], [5.600, 2.600, 1.800], fill, .5)[0] for x, a, b in ((-10, 0, 1), (15, 1.500, 4)))
    out += piece(fill, [(-13, -21), (-15.500, -30), (-17, -37)], [(-17, -37), (-24, -34.500), (-26, -36), (-25, -39), (-20, -42), (-16, -43)], [(-16, -43), (-12, -38), (-8, -29)], width=.6) + path("M-13 -22C-10 -23 -8 -25 -8 -29.500L-12 -31L-15 -28z", fill, width=0)
    out += path("M-15 -42C-12 -45 -9 -45 -8 -43.500C-10 -41 -12 -40 -14 -40z", fill, width=.45) + path("M-18 -42.500C-18 -46 -20 -48 -19 -51M-18.500 -46L-21.500 -48M-16.500 -43C-15 -46 -16 -48 -14 -51M-16 -46.500L-13 -47.500", line=fill, width=1.200)
    return out + path("M17.500 -26C21 -25 21 -20 19.500 -17C18 -19 17 -21 17 -24z", fill, width=.45) + circle(-19.500, -39.500, .600, S)


T["150910"] = lambda: arms("b", S, 3, "SÃO FRANCISCO DA SERRA", (hind(), 50, 22, 37), *[(oak_sprig(G, K), x, 58, 30) for x in (13, 37.500, 62.500, 87)], hills((14, 82, 34), (86, 82, 34), (50, 75, 46)))


def blackberry():
    """Purple, made of round drops, under three leaves. 20 wide, 24 high."""
    r, out = random.Random(2), "".join(turned(path("M0 -8C4 -9 7 -12 7 -16C3 -16 -1 -13 -2 -9z", V, width=.4), a, 0, 0) for a in (-80, -20, 35, 80))
    drops = [(x * 2.900 + (1.450 if j % 2 else 0), -8 + j * 2.600) for j in range(8) for x in range(-4, 4)]
    return out + "".join(circle(x, y, 1.750, P) + f'<circle cx="{x}" cy="{y}" r="1.750" fill="none" stroke="{K}" stroke-width=".3"/>' for x, y in drops if (x / 8.500) ** 2 + ((y - .500) / 10.500) ** 2 < 1)


def fragata_of_amora():
    """The same kind of boat as seen from its bow, red sails up, boughs of pine piled on both sides. 66 wide, 88 high."""
    out = piece(V, [(-8, -17), (-16, -20), (-25, -16), (-27, -8), (-23, -4)], [(-23, -4), (-14, -9), (-8, -17)], width=.5) + piece(V, [(2, -19), (14, -21), (26, -17), (33, -6), (28, -1), (18, -2)], [(18, -2), (6, -8), (2, -19)], width=.5)
    out += strokes(*[[(x, -17 + abs(x) * .1), (x + 5, -11), (x + 6, -5)] for x in range(4, 26, 3)], *[[(x, -17), (x - 3, -11), (x - 4, -6)] for x in range(-20, -9, 3)], line="#0a3d14", width=.5)
    out += piece(R, [(-1, -78), (-13, -66), (-25, -48), (-25, -30), (-17, -17)], [(-17, -17), (-9, -14), (-4, -15)], [(-4, -15), (-7, -34), (-6, -56), (-1, -78)], width=.6)
    out += piece(R, [(3, -74), (14, -80), (24, -85)], [(24, -85), (17, -66), (16, -46), (21, -28), (28, -13)], [(28, -13), (18, -18), (8, -18), (2, -14)], [(2, -14), (3, -74)], width=.6)
    out += path("M0 -10V-86L1.500 -87L3 -86V-10z", K, width=.3) + path("M1 -76L26 -87", line=K, width=1.800) + path("M1 -84L-12 -12M1 -84L-8 -10M2 -84L10 -9M2 -84L14 -9M1 -83L-19 -14M2 -83L20 -83", line=K, width=.8)
    out += piece(K, [(-18, -12), (-8, -10), (6, -11), (24, -5)], [(24, -5), (20, 3), (12, 7)], [(12, 7), (0, 8), (-8, 6)], [(-8, 6), (-14, 0), (-18, -12)], width=.5)
    out += path("M-17 -9.500C-8 -6 8 -8 23 -3L22 -.500C8 -5 -6 -3 -15.500 -6z", S, width=.4)
    return out + path("M-10 -19H-6.500C-6.500 -9 -5 0 -1.500 7.500L-5.500 8C-9 0 -10 -9 -10 -19z", S, width=.55)


def small_cog(fill=K):
    teeth_ = "".join(f'<g transform="rotate({a})">' + path("M-2.600 -8L-2 -11.500H2L2.600 -8z", fill, width=0) + "</g>" for a in range(0, 360, 45))
    return teeth_ + f'<circle r="6.700" fill="none" stroke="{fill}" stroke-width="4"/>'


T["151002"] = lambda: arms("G wb", S, 5, "CIDADE DE AMORA", (blackberry(), 16, 17, 25), (small_cog(), 83, 15, 24), tide(93, [B, S, B, S], 2.600, 3), (fragata_of_amora(), 47, 54, 96, 74), path(ripple(105, 2.600, 3) + ripple(112, 2.600, 3, start=False, back=True) + "z", B, width=.4))


def tide_mill():
    """Of Corroios: a long low house on a wall of stone, with eight arches where the tide goes through. 84 wide, 30 high."""
    out = path("M-38 -8V-20L-40 -20.500L-33 -28H33L40 -20.500L38 -20V-8z", S, width=.65) + path("M-39 -20.500L-33 -26.500H33L39 -20.500M-38 -13.500H38", width=.45) + d.stones(-37.500, 37.500, -13, -8)
    out += path("M-42 0V-8H42V0z", S, width=.6) + d.stones(-41.500, 41.500, -8, 0)
    for i in range(8):
        x = -32.500 + i * 65 / 7
        out += group(d.door(5.400, 6.500, R, .45) + d.door(3.600, 5.500, K, .2), x, 0)
    return out + "".join(rect(x - 2.600, -18.500, 5.200, 4.200, S, .5) + rect(x - 1.600, -17.500, 3.200, 2.400, K) for x in (-32, 32)) + rect(-2.200, -19, 4.400, 9.500, S, .5) + rect(-1.300, -18, 2.600, 8, K)


def wings_joined(fill=G):
    """Two wings that grow from one point below, their tips up. 60 wide, 40 high."""
    out = ""
    for s in (-1, 1):
        for i in range(12):  # the long feathers, from the lowest to the tip
            a = i / 11
            x, y = s * (6 + 15 * math.sin(a * 1.500)), -2 - 25 * a ** 1.500
            turn = s * (152 - 126 * a)
            long = 7 + 11 * a
            out += f'<g transform="translate({x:.2f} {y:.2f}) rotate({turn:.1f})">' + path(f"M-1.700 1C-1.900 {-long * .6:.1f} -1 {-long * .9:.1f} 0 {-long:.1f}C1.400 {-long * .8:.1f} 1.900 {-long * .5:.1f} 1.700 1z", fill, width=.4) + "</g>"
        out += piece(fill, [(0, 0), (s * 8, .500), (s * 17, -3), (s * 22, -12), (s * 23, -23), (s * 21, -30)], [(s * 21, -30), (s * 15, -26), (s * 15, -19), (s * 17, -13)], [(s * 17, -13), (s * 11, -7), (0, -6)], width=.6)
        out += strokes([(s * 4, -2.500), (s * 11, -3), (s * 17, -8), (s * 19.500, -16), (s * 19, -26)], [(s * 6, -4.500), (s * 12, -5.500), (s * 17, -11)], width=.4)
    return out


T["151005"] = lambda: arms("Q rw", R, 4, "CORROIOS", (wings_joined(), 50, 31, 43, 70), (cross_fleury(S, long=16, slim=1.300), 50, 26, 23), (tide_mill(), 50, 71, 27, 78), tide(89, [S, B, S, B], 3, 3))


def cross_potent(fill=R):
    return path("M-6 -17H-14V-26H14V-17H6V-6H17V-14H26V14H17V6H6V17H14V26H-14V17H-6V6H-17V14H-26V-14H-17V-6H-6z", fill, width=.8)


def hanging_cone(fill=G):
    """A long pine cone that hangs from a tuft of needles. 30 wide, 36 high."""
    out = "".join(path(f"M0 -8L{15 * math.sin(math.radians(a)):.2f} {-8 - 13 * math.cos(math.radians(a)):.2f}", line=K, width=1.500) + path(f"M0 -8L{15 * math.sin(math.radians(a)):.2f} {-8 - 13 * math.cos(math.radians(a)):.2f}", line="#c9a227", width=.8) for a in (-108, -92, -76, -60, -45, -30, 30, 45, 60, 76, 92, 108, -14, 14))
    out += path("M0 -9C7 -9 8.500 -2 8 4C7.500 12 3 17 0 17C-3 17 -7.500 12 -8 4C-8.500 -2 -7 -9 0 -9z", fill, width=.6)
    return out + path("".join(f"M{-8 + i * 3.200} {-4 if i > 1 else 4}L{min(7.500, -2 + i * 3.200)} {13 - i * 2.500}M{8 - i * 3.200} {-4 if i > 1 else 4}L{max(-7.500, 2 - i * 3.200)} {13 - i * 2.500}" for i in range(5)), line=K, width=.45)


T["151006"] = lambda: arms("Q wr", B, 3, "FERNÃO FERRO", *pair(hanging_cone(), 17, 20, 34), circle(50, 72, 36, S) + f'<circle cx="50" cy="72" r="36" fill="none" stroke="{K}" stroke-width=".7"/>', (cross_potent(), 50, 72, 61), folds="looped")


T["151103"] = d.quinta_do_conde
T["151209"] = d.azeitao



def everything():
    """The drawings of all districts: those of Setúbal are in this file, the others in parishes_DD.py."""
    for file in sorted(d.ROOT.glob("parishes_*.py")):
        T.update(importlib.import_module(file.stem).T)
    return T


def main():
    names, out = json.loads((d.ROOT / "parishes.json").read_text()), d.ROOT / "parishes"
    everything()
    assert set(names) == {f"PT-{c}" for c in T}, set(names) ^ {f"PT-{c}" for c in T}
    out.mkdir(exist_ok=True)
    for code, draw in T.items():
        (out / f"PT-{code}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{d.W}" height="{d.H}" viewBox="0 0 {d.W} {d.H}">{draw()}</svg>\n')
    print(len(T), "parishes")


if __name__ == "__main__":
    importlib.import_module("parishes").main()  # as a module, so that the files of the districts add to the same list
