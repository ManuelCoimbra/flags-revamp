"""Charges for the towns of Africa and Asia that Portugal once ruled: their animals, plants, and tools.

Like charges.py: our own shapes for what the descriptions name, each drawn around 0, 0 or upwards from it.
"""
import math
import random

import figures as fig
from charges import *
from draw_flags import circle, f, group, path, rect
from figures import piece, strokes, tube
from horses import fused, limb
from metals import GOLD, SILVER

SOFT = "#8a9099"
WOOD = "#7a4a1a"


def ring_(fill, points, width=.5):
    """One closed soft shape."""
    return piece(fill, [*points, points[0]], width=width)


def light(fill):
    return ink(fill, "#aeb3bd")


# ---------------------------------------------------------------- animals

def elephant(fill=RED, tusk=SILVER):
    """It walks to the left on y = 0, its trunk down and its tip out. 64 wide, 50 high."""
    line = ink(fill)
    out = tube([(23, -41), (26.500, -34), (26, -22), (26.500, -13)], [2.200, 1.700, 1.200, 2.600], fill, .5)[0]
    out += fused([limb([(-10, -28), (-12, -15), (-12.500, -.8)], [8, 5.800, 6.200]), limb([(12, -26), (9.500, -13), (9, -.8)], [8, 5.600, 6])], fill)
    out += fused([ring_(fill, [(-17, -43), (-9, -44.500), (0, -47.500), (10, -48), (18.500, -45), (23.500, -37), (23.500, -27), (16.500, -21), (7, -22), (-3, -20), (-11, -23), (-16, -32)], 0),
                  limb([(-6, -28), (-7, -14), (-7, -.8)], [10, 6.400, 6.800]), limb([(18, -31), (18.500, -15), (17, -.8)], [12, 6.600, 6.800]),
                  ring_(fill, [(-28, -36), (-26.500, -44), (-22, -48.500), (-15, -48), (-10, -41), (-12, -32), (-18, -27.500), (-25, -28.500)], 0),
                  limb([(-24.500, -34), (-27.500, -25), (-28, -16), (-26, -8.500), (-22, -5), (-18.500, -7.500), (-17.800, -10.500)], [9, 6.500, 4.800, 3.800, 3.200, 2.400, 1.700])], fill)
    out += strokes(*[[(-30.400 + i * .25, -23.500 + i * 2.300), (-28.200 + i * .1, -22.700 + i * 2.300), (-25.700, -23.300 + i * 2.300)] for i in range(6)], line=line, width=.3)
    out += tube([(-22.500, -28.500), (-28, -23), (-35.500, -22)], [3.200, 2.500, .3], tusk, .5)[0]
    out += path("M-15 -47C-10.500 -48.500 -6 -46 -5.200 -41C-4.800 -36 -6.500 -30.500 -10.500 -26.500C-12.500 -25.500 -13.200 -28.500 -13.500 -31.500C-14 -35.500 -16.500 -38 -17.500 -41.500C-18 -44.500 -17 -46.300 -15 -47z", fill, width=.6)
    out += strokes([(-13, -45), (-8.500, -42), (-8, -35)], [(-14.500, -41), (-11.500, -36), (-11, -29.500)], line=line, width=.35)
    out += path("M-24.200 -36.800Q-22.500 -39 -20.300 -37.400Q-22 -35.300 -24.200 -36.800z", BLACK, width=.3) + circle(-22.700, -37.500, .4, WHITE) + strokes([(-25, -38.500), (-22.600, -40.300), (-19.800, -38.700)], [(-24.300, -35), (-22, -34), (-20, -35)], [(-26.500, -43), (-23.500, -43.700), (-21, -46)], [(-27, -30.500), (-23.500, -30.800), (-20.500, -29)], line=line, width=.35)
    out += strokes([(2, -44.500), (0, -36), (1, -27)], [(14, -44), (11, -35), (13, -26)], [(19, -40), (21, -33), (20, -27)], [(-9, -22), (4, -19.700), (12, -21.700)], [(-9, -16), (-7, -15), (-4.500, -16)], [(15.500, -17), (18, -16), (21.500, -17)], line=line, width=.4)
    return out + path("".join(f"M{x} -.3a1 1.200 0 0 1 2 0" for x in (-10.100, -8, -5.900, 13.800, 15.900, 18)), line=line, width=.45)


def elephant_head(fill=GOLD, tusk=SILVER):
    """From the front: a high brow with two domes, wide ears that hang, tusks that go out, a long trunk. 58 wide, 80 high."""
    line, out = ink(fill), ""
    for s in (-1, 1):
        out += path(f"M{s * 4} -31C{s * 9} -36 {s * 20} -36 {s * 25} -29C{s * 29} -22 {s * 27} -9 {s * 22} -1C{s * 19} 4.500 {s * 16} 7 {s * 13} 6C{s * 11} 5 {s * 10} 0 {s * 8} -4z", fill, width=.7)
        out += strokes([(s * 11, -30), (s * 19, -30), (s * 23, -23), (s * 20.500, -8)], [(s * 12, -24), (s * 17, -18), (s * 15.500, -3)], [(s * 22, -4), (s * 24, -11), (s * 25, -18)], line=line, width=.4)
        out += tube([(s * 5.500, 0), (s * 8, 11), (s * 14.500, 20), (s * 25, 27)], [5, 4.600, 3.300, .3], tusk, .6)[0]
    out += path("M0 -31C2.500 -34 7 -34 9 -30.500C11 -26 10.500 -20 9.300 -14.500C8.500 -10 8.700 -6 8.300 -2C8 2 6 4 5 8C4.200 16 3.800 28 3.600 40Q0 43 -3.600 40C-3.800 28 -4.200 16 -5 8C-6 4 -8 2 -8.300 -2C-8.700 -6 -8.500 -10 -9.300 -14.500C-10.500 -20 -11 -26 -9 -30.500C-7 -34 -2.500 -34 0 -31z", fill, width=.7)
    out += strokes(*[[(-w, y), (0, y + 1.200), (w, y)] for y, w in ((-7, 4), (-3.500, 4.600), (0, 5), (3.500, 5), (7, 4.300), (11, 4), (15, 3.800), (19, 3.700), (23, 3.600), (27, 3.500), (31, 3.500), (35, 3.400))], line=line, width=.4)
    for s in (-1, 1):
        out += path(f"M{s * 8.600} -15.500Q{s * 7} -18 {s * 4.700} -15.300Q{s * 6.500} -13.300 {s * 8.600} -15.500z", BLACK, width=.4) + circle(s * 6.400, -15.900, .45, WHITE)
        out += strokes([(s * 9.500, -18), (s * 6.500, -20), (s * 3.500, -17)], [(s * 8.500, -12.500), (s * 6, -11.500), (s * 4, -13)], [(s * 6, -30), (s * 6.500, -25.500), (s * 3.500, -22)], [(s * 7.600, -8), (s * 6, -5), (s * 6.500, -1)], line=line, width=.5)
    out += strokes([(0, -30), (.3, -25), (0, -21)], line=line, width=.4)
    return out + circle(-1.500, 39.300, .8, BLACK) + circle(1.500, 39.300, .8, BLACK)


def guineafowl(fill=BLACK, spot=SILVER, beak=RED):
    """It walks to the left, black with rows of pale dots, a tuft on its head. 46 wide, 48 high."""
    out = ""
    for x, lean in ((1, -3), (7, 1)):  # legs
        out += tube([(x, -15), (x + lean * .4, -8), (x + lean, -1.500)], [3.800, 1.700, 1.500], fill, .3)[0]
        out += path(f"M{f(x + lean)} -1.500l-5.500 1.700M{f(x + lean)} -1.500l-2.500 2.700M{f(x + lean)} -1.500l1 3M{f(x + lean)} -1.500l3.300 .8", line=fill, width=1.300)
    body = [(-10, -29), (-3, -32), (7, -31), (15, -26), (21, -18), (22.500, -9), (18, -12), (12, -13), (4, -12.500), (-4, -15), (-10, -21)]
    out += fused([ring_(fill, body, 0), limb([(-7, -26), (-12, -32), (-15, -38), (-16.500, -42)], [11, 6.500, 4.500, 5.500])], fill, .5)
    out += "".join(turned(feather(4.500, 1.300, fill, fill), a, -13.500 - i * .7, -33 - i * 2) + turned(feather(4, 1.200, fill, fill), b, -10.500 - i * .8, -31 - i * 2.300) for i, (a, b) in enumerate(((150, 20), (165, 5), (180, -8), (195, -20))))  # ruff
    r = random.Random(4)
    for x0, y0, x1, y1, n, size in ((-5, -28, 13, -26, 7, .8), (-7, -25, 16, -22, 9, .95), (-7, -21.500, 18.500, -17, 10, 1), (-3, -17.500, 20, -12.500, 9, .9)):
        for i in range(n):
            t = i / (n - 1)
            out += circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 2 * math.sin(math.pi * t), size * r.uniform(.85, 1.1), spot)
    out += strokes([(-6, -23.500), (4, -26), (13, -21), (17, -15.500)], line=spot, width=.5)
    out += path("M-19.500 -42.300L-24.500 -40L-19.300 -39.400z", beak, width=.4) + path("M-19 -39.500q-.5 3 -2.300 3.300q-.4 -2 .6 -3.600z", beak, width=.35)
    out += ring_(fill, [(-19.500, -43), (-16.500, -45.500), (-13.700, -43), (-14, -39.500), (-17, -38.500), (-19.500, -40)], .3) + "".join(turned(blade(6, 1.300, fill), a, -16, -44.500) for a in (-125, -100, -75, -50, -25)) + circle(-17.300, -42, 1.100, spot, .3, fill) + circle(-17.400, -42, .5, BLACK)
    return out


def hippo(fill=GOLD):
    """It walks to the left, its big head low. 50 wide, 26 high."""
    line = ink(fill)
    out = fused([limb([(-9, -9), (-10, -4), (-10.500, -.8)], [7, 5.200, 5.600]), limb([(12, -9), (11, -4), (10.500, -.8)], [7, 5, 5.500])], fill, 1)
    out += fused([ring_(fill, [(-13, -21), (-5, -25), (6, -25.500), (17, -23.500), (23.500, -17), (23, -9), (15, -5), (3, -3.800), (-8, -5), (-14, -10)], 0), limb([(-5, -9), (-5.500, -4), (-6, -.8)], [8, 6, 6.200]), limb([(17.500, -11), (18, -4.500), (17.500, -.8)], [9, 6, 6.200]),
                  ring_(fill, [(-15, -24), (-10, -22), (-9, -14), (-13, -9), (-19, -5.500), (-25.500, -5.500), (-27.500, -10), (-25, -14.500), (-21, -18), (-19, -22.500)], 0)], fill, 1)
    out += path("M-15.500 -23.500Q-17.800 -27 -15 -27.300Q-12.800 -26.500 -13.200 -23.300z", fill, width=.5) + tube([(23.500, -16), (25.500, -12), (25, -9)], [1.600, 1.100, 1.500], fill, .4)[0]
    out += circle(-18.300, -18.700, .9, WHITE, .3, BLACK) + circle(-18.400, -18.700, .45, BLACK) + path("M-26 -12.500q1 -.9 1.700 .2M-27 -8.200Q-23 -6.500 -18.500 -9.500", line=line, width=.6)
    return out + strokes([(-10, -21), (-8, -14), (-10, -8)], [(13, -21), (10, -14), (13, -8)], [(-6, -5.800), (4, -4.900), (13, -6.300)], line=line, width=.4) + path("M-25.500 -5.500l.5 2.200l1.300 -2zM-22.500 -5.200l.4 1.700l1.200 -1.900z", WHITE, width=.3)


def two_headed_eagle(fill=BLACK, beak=RED, legs=RED):
    """Displayed, in the manner of old arms: broad wings whose feathers stand apart, a tail with curls. 58 wide, 86 high."""
    rib = "#6a6e79" if fill == BLACK else ink(fill)
    wing = ""
    for x, y, a, n, bend in ((-7, -7, 8, 27, -1.500), (-10.500, -9, 14, 31, -2.500), (-14, -12, 21, 32, -3.500), (-17, -16, 29, 30, -4), (-19.500, -21, 38, 26, -4.500), (-21, -26, 49, 21, -4), (-21.500, -31, 63, 16, -3), (-21, -36, 82, 11.500, -2.500), (-19.500, -40, 106, 9, -2), (-16.500, -43, 134, 7.500, -1)):
        wing += turned(plume(n, 3.300, fill, fill, bend, .5, rib), a, x, y)
    wing += tube([(-3, -10), (-8, -11), (-14, -17), (-18, -26), (-18.500, -36), (-14.500, -41.500), (-10.500, -39.500), (-11, -35.500)], [13, 13, 11, 9, 7, 5, 3.600, 1.800], fill, .3)[0]
    wing += strokes(*[[(x, y), (x - 2.400, y + 3), (x - 1.200, y + 5.500)] for x, y in ((-7, -13), (-11.500, -17), (-15, -22.500), (-16.500, -29), (-9, -8), (-13.500, -12), (-17, -17.500), (-19, -24))], line=rib, width=.4)
    side = wing
    side += turned(plume(14, 5.500, fill, fill, -1, .4, rib), 40, -3, 8) + turned(plume(10, 3, fill, fill, 1.500), 62, -4, 7)
    side += tube([(-10, 16), (-13.500, 21), (-16, 26)], [3.200, 2.600, 2.200], legs, .4)[0]
    for a, n in ((82, 8), (44, 9.500), (6, 8), (-74, 5)):
        side += turned(path(f"M-1.200 0C-1.400 {n * .5} -.6 {n * .7} 1 {n}C1.500 {n * .6} 1.400 {n * .4} 1.200 0z", legs, BLACK, .35), a, -16, 26)
    side += tube([(-1, 22), (-3.500, 31), (-9, 36), (-14.500, 34), (-15.500, 29), (-12, 27.500)], [5, 5.600, 5.200, 4.200, 3, 1.400], fill, .3)[0] + tube([(-1, 29), (-3.500, 38), (-8, 42), (-12, 40.500)], [5, 5, 3.600, .8], fill, .3)[0] + turned(plume(13, 3.200, fill, fill, -2), 38, -2, 18)
    out = side + flipped(side) + path("M-7 -12C-9.500 -3 -7.500 8 -3.500 15C-2.500 23 -4 33 -3.500 41L0 50L3.500 41C4 33 2.500 23 3.500 15C7.500 8 9.500 -3 7 -12C4 -16 -4 -16 -7 -12z", fill, fill, .4)
    out += path("".join(f"M{f(x - 1.200)} {f(y)}q1.200 1.900 2.400 0" for y in range(-9, 13, 3) for x in ([-3.600, 0, 3.600] if y % 2 else [-1.800, 1.800])) + "M0 24V44M-1.800 29L0 32L1.800 29M-1.800 36L0 39L1.800 36", line=rib, width=.4)
    head = tube([(-2.400, -9), (-3, -18), (-3.200, -26), (-5.500, -31)], [8.500, 6.400, 5.600, 6.500], fill, .3)[0]
    head += path("M-2 -28.500C-1.400 -33 -4.500 -36 -8.500 -35.800C-10.500 -35.600 -11.500 -34 -11.800 -32.300L-9.600 -29.300C-8 -27.800 -3.700 -26.700 -2 -28.500z", fill, fill, .3) + path("M-3.500 -22L.2 -20L-2.500 -17.500zM-2.500 -26.500L.8 -25.500L-1.500 -22z", fill, fill, .4)
    head += path("M-10.800 -34.200C-14 -34.700 -16.300 -32.500 -15.800 -29C-14.700 -30.800 -13 -31.200 -10.300 -31.300zM-10.500 -30.700L-14 -29C-13 -27.500 -10.800 -27.500 -9 -29z", beak, BLACK, .35) + circle(-8.200, -33, 1, WHITE) + circle(-8.400, -33, .5, BLACK)
    return out + head + flipped(head)


def pigeons_fan(fill=SILVER):
    """A dove that walks to the left with its tail spread like a fan. 28 wide, 30 high."""
    line, out = ink(fill), ""
    for i, a in enumerate((60, 40, -80, 20, -62, 0, -42, -20)):
        out += turned(feather(15, 4.400, fill, BLACK), a, 5, -14)
    out += "".join(path(f"M{x} -7L{x - .5} -1.500M{x - .5} -1.500l-3 1.300M{x - .5} -1.500l-.8 1.900M{x - .5} -1.500l2 .9", line=BLACK, width=.7) for x in (-1.500, 2.500))
    out += ring_(fill, [(-9, -24), (-6, -27), (-3.300, -25), (-3, -20), (1, -17.500), (8, -15), (9, -11), (5, -7), (-2, -6.300), (-8, -9), (-10, -15), (-8.500, -20)], .6)
    out += strokes([(-3, -16), (3, -15.500), (9.500, -12.500), (3, -9.500), (-2.500, -11), (-3, -16)], [(-1, -13.500), (3, -12.500), (7, -12.300)], [(-1, -11.500), (2, -10.900), (5, -11)], line=line, width=.45)
    return out + path("M-9 -24.300L-12.500 -22.500L-8.600 -22z", GOLD, width=.35) + circle(-6.300, -24.300, .7, BLACK) + path("M-6.500 -27q-2 -3 .5 -4q.3 2 2.200 3.200z", fill, width=.4)


def goat(fill=RED, line=None):
    """It springs up to the left, its horns bent back. 38 wide, 48 high."""
    line = line or ink(fill)
    legs = [limb([(-2, -22), (-10, -23), (-14, -18), (-18, -18)], [5, 2.500, 1.900, 1.700]), limb([(10, -9), (16, -4), (13, 2), (16, 5)], [6.500, 3.200, 2.100, 1.900])]
    out = tube([(13, -13), (17, -17), (15, -21)], [2.600, 2.300, .6], fill, .5)[0] + fused(legs, fill, 1)
    out += fused([ring_(fill, [(-6.500, -27), (-1, -26), (5, -20.500), (11.500, -15.500), (14, -9), (10, -5.500), (4, -9), (-3, -14), (-7.500, -20)], 0), limb([(-3, -22), (-6, -27.500), (-7.500, -32)], [9, 6, 5]),
                  limb([(-4, -18), (-11, -15), (-11.500, -9), (-15.500, -7)], [5.500, 2.700, 2, 1.800]), limb([(8, -10), (8, -2.500), (3.500, 1.500), (4.500, 6)], [7.500, 3.500, 2.300, 2]),
                  ring_(fill, [(-9.500, -36), (-5.500, -35.500), (-4.500, -32), (-7, -29.500), (-12, -27.500), (-15, -27), (-15, -29.500), (-12.500, -33)], 0)], fill, 1)
    for x, d in ((-7, 0), (-5.800, .8)):
        out += tube([(x, -35), (x + 2.500, -40), (x + 7.500, -41 + d), (x + 9.500, -36.500 + d)], [2, 1.900, 1.400, .4], fill, .5)[0]
    out += path("M-14 -27Q-13.500 -24 -14.500 -22Q-11.800 -23.500 -11.500 -27.300z", fill, width=.45) + path("M-5 -34.500Q-2 -35 -.5 -32.700Q-3 -31.700 -5 -33z", fill, width=.45) + circle(-9.800, -32.700, .6, WHITE, .3, BLACK)
    return out + strokes([(0, -23), (2, -19), (0, -15)], [(9, -15), (7, -12), (8.500, -8)], [(-14.700, -28.300), (-13, -28)], line=line, width=.4) + path("".join(f"M{x} {y}l2.300 1.600" for x, y in ((-5, -24), (-3, -20), (1, -17), (5, -15.500), (-6, -21))), line=line, width=.35)


# ---------------------------------------------------------------- plants

def coffee_flower(fill=SILVER, heart=GOLD, turn=0):
    """Five long petals, five threads. 20 wide."""
    out = ""
    for i in range(5):
        out += turned(path("M0 0C-4.500 -2.500 -4 -7 0 -11C4 -7 4.500 -2.500 0 0z", fill, width=.6) + path("M0 -1.500V-8M-1.300 -3L-1.700 -6M1.300 -3L1.700 -6", line=ink(fill), width=.35), 72 * i + turn)
    for i in range(5):
        a = math.radians(72 * i - 54 + turn)
        out += path(f"M0 0L{f(4.200 * math.cos(a))} {f(4.200 * math.sin(a))}", line=BLACK, width=.45) + circle(4.300 * math.cos(a), 4.300 * math.sin(a), .75, heart, .3, BLACK)
    return out + circle(0, 0, 1.200, heart, .4, BLACK)


def coffee_leaf(long=30, broad=8, fill=GREEN, wavy=6):
    """From 0, 0 to the right, its edge in waves, its veins raised."""
    up, down = [], []
    for i in range(wavy * 2 + 1):
        t = i / (wavy * 2)
        w = broad * math.sin(math.pi * t ** .8) * (1 if i % 2 else .88)
        up.append((long * t, -w)); down.append((long * t, w))
    out = piece(fill, up, down[::-1], width=.55)
    veins = "".join(f"M{f(long * t)} 0Q{f(long * (t + .06))} {f(s * broad * .45)} {f(long * (t + .14))} {f(s * broad * .72 * math.sin(math.pi * (t + .1)))}" for t in (.12, .26, .4, .54, .68) for s in (-1, 1))
    return out + path(f"M0 0H{f(long * .97)}" + veins, line=light(fill), width=.4)


def cherries(n=19, r=1.700, fill=RED, seed=1):
    """A round cluster of coffee fruit."""
    out, places = "", [(0, 0)]
    for k, m in ((1, 6), (2, 12), (3, 18)):
        places += [(k * r * 1.750 * math.cos(math.radians(360 / m * i + 15 * k)), k * r * 1.750 * math.sin(math.radians(360 / m * i + 15 * k))) for i in range(m)]
    for x, y in places[:n][::-1]:
        out += circle(x, y, r, fill, .45, BLACK) + circle(x - r * .3, y - r * .3, r * .22, WHITE)
    return out


def coffee_branch(fill=GREEN, fruit=RED):
    """One upright twig with two big leaves and a ball of fruit between them. 58 wide, 66 high."""
    out = tube([(0, 0), (1.500, -10), (.5, -22), (2, -40), (0, -52), (1.500, -64)], [3.600, 3, 3, 2.600, 2.200, 1.200], fill, .5)[0]
    for s, a in ((-1, -128), (1, -52)):
        out += turned(coffee_leaf(38, 6.500, fill, 7), a, s * .8 + 1, -20)
    return out + group(cherries(19, 2.150, fruit), .8, -34)


def coffee_across(leaf=GREEN, fruit=RED):
    """Two leaves laid out along a line with the fruit in the middle, for a chief. 82 wide, 16 high."""
    one = coffee_leaf(37, 6.500, leaf, 6)
    return group(one, 3, 0) + group(one, -3, 0, -1, 1) + cherries(19, 1.750, fruit)


def coffee_tree(fill=GREEN, fruit=RED):
    """A tree whose dark leaves stand out between balls of fruit. 74 wide, 86 high."""
    r = random.Random(8)
    out = deep_foot(fill) + tube([(0, 2), (-.5, -20), (0, -46)], [10, 8, 6], fill, .55)[0]
    ends = [(-28, -34), (-31, -50), (-20, -62), (-7, -70), (8, -71), (21, -63), (31, -49), (28, -34), (-13, -46), (13, -46)]
    for x, y in ends:
        out += tube([(0, -28 if abs(x) > 24 else -38), (x * .5, y * .78 - 4), (x, y)], [3.200, 1.900, .8], fill, .45)[0]
    for x, y in ends:
        for i in range(6):
            a = 60 * i + r.uniform(-18, 18)
            out += turned(coffee_leaf(r.uniform(11.500, 15), 3, fill, 3), a, x, y)
    balls = [(-27, -34), (-31, -49), (-19, -60), (-6, -70), (9, -70), (22, -61), (31, -48), (27, -33), (-12, -46), (12, -47), (0, -57)]
    return out + "".join(group(cherries(7, 1.750, fruit), x, y) for x, y in balls)


def deep_foot(stem, wide=20, seed=3):
    """Roots that wind outward and down from 0, 0."""
    r, out = random.Random(seed), ""
    for i, a in enumerate((8, 35, 62, 90, 118, 145, 172)):
        long = wide * r.uniform(.75, 1.05)
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)) * .8
        bend = r.uniform(-3, 3)
        out += tube([(c * 2, -1), (c * long * .4 - s * bend, 1 + s * long * .4 + c * bend), (c * long * .7 + s * bend, 1.500 + s * long * .65), (c * long, 2 + s * long)], [3, 2, 1.300, .4], stem, .35)[0]
        out += tube([(c * long * .5, 1 + s * long * .5), (c * long * .75 - s * 4, 2 + s * long * .7 + 3)], [1.200, .3], stem, .3)[0]
    return out


def cotton(fill=SILVER, husk=GOLD):
    """A ripe boll: white tufts that swell out of a husk with five points. 28 wide, 40 high."""
    out = tube([(0, 8), (1.500, 14), (.3, 18)], [2, 2, 2.600], husk, .5)[0]
    tufts = [(-9.500, 1, 5.500), (9.500, 1, 5.500), (-8, -7, 5.500), (8, -7, 5.500), (-3.500, -14, 5.300), (4, -13, 5.300), (0, -17.500, 4.800), (0, -3, 8)]
    out += "".join(circle(x, y, r + .55, BLACK) for x, y, r in tufts) + "".join(circle(x, y, r, fill) for x, y, r in tufts)
    out += path("M-11 -4q3 -2 5.500 .5M10.500 -3q-3 -2 -5 .5M-5.500 -11q3 -1 4.500 2M6.500 -10q-3 -1 -4.500 1.500M-2.500 -17q2.500 -1.500 5 .5M-1 -6q1.500 -2 3 0", line=ink(fill), width=.45)
    for a, long in ((-78, 15), (78, 15), (-42, 15.500), (42, 15.500), (0, 14.500)):
        out += turned(path(f"M0 0C-4 -3 -3 -9 0 {-long}C3 -9 4 -3 0 0z", husk, width=.5) + path(f"M0 -1V{-long * .7}", line=ink(husk), width=.35), a, 0, 9)
    return out


def capsule(fill=GREEN):
    """A closed boll of cotton in its three toothed leaves. 20 wide, 28 high."""
    out = tube([(0, 8), (.8, 12), (0, 15)], [1.600, 1.600, 2.200], fill, .4)[0] + ring_(fill, [(0, -13), (4.500, -8), (5.500, -2), (3, 5), (-3, 5), (-5.500, -2), (-4.500, -8)], .5)
    for s in (-1, 1):
        out += path(f"M0 9C{s * 6} 9 {s * 10} 3 {s * 9} -9L{s * 7} -5L{s * 6} -10L{s * 4.500} -5L{s * 3} -8C{s * 1} -2 0 3 0 9z", fill, width=.5) + path(f"M0 8C{s * 4} 5 {s * 6.500} 0 {s * 7.500} -6M0 7C{s * 2} 3 {s * 4} -1 {s * 5} -6", line=light(fill), width=.35)
    return out


def sisal(fill=GOLD, n=13, long=22, broad=2.100):
    """Stiff pointed leaves that spread from one foot. About 40 wide, 34 high."""
    out = path("M-4 2C-4.500 6 -2 9 0 9.500C2 9 4.500 6 4 2z", fill, width=.5)
    for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
        a = -90 + (i - (n - 1) / 2) * 180 / (n - 1) * 1.080
        k = 1 - .14 * abs(math.sin(math.radians(a + 90)))
        out += turned(path(f"M0 {-broad * .6}C{f(long * .3)} {-broad * 1.2} {f(long * .7)} {-broad * .8} {f(long * k)} 0C{f(long * .7)} {broad * .8} {f(long * .3)} {broad * 1.2} 0 {broad * .6}z", fill, width=.5) + path(f"M2 0H{f(long * k * .85)}", line=light(fill), width=.32), a, 0, 1)
    return out


def agave(fill=GOLD, n=15):
    """A sisal plant: sharp leaves of unequal length, the middle one the highest, the lowest bent down. 62 wide, 66 high."""
    line, out = light(fill), ""
    for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
        t = (i - (n - 1) / 2) / ((n - 1) / 2)
        a, far = math.radians(-90 + t * 98), 46 - 15 * abs(t) - (4 if i % 2 else 0)
        x, y = far * math.cos(a), far * math.sin(a)
        p = [(t * 1.500, 6), (x * .45, y * .5 + 3), (x, y)]
        out += tube(p, [1.500, 6.200 - 1.500 * abs(t), .3], fill, .55)[0] + path("M" + "L".join(f"{f(u)} {f(v)}" for u, v in fig.soft(p, 5)[1:-2]), line=line, width=.4)
    for s in (-1, 1):
        for x, y, w in ((26, 9, 4), (17, 15, 4), (8, 19, 3.500)):
            out += tube([(0, 7), (s * x * .55, y - 5), (s * x, y)], [1.500, w, .3], fill, .5)[0]
    return out + tube([(0, 6), (0, 14), (0, 22)], [2.500, 4.500, .3], fill, .5)[0]


def spear(blade_=SILVER, shaft=GOLD):
    """A long thin one, its point up. 7 wide, 110 high."""
    out = path("M-1.100 -34H1.100V55H-1.100z", shaft, width=.5) + path("M0 -55C2.300 -50 3.800 -45 3.300 -41C2.800 -38 1.900 -37 1.600 -36L2 -26H-2L-1.600 -36C-1.900 -37 -2.800 -38 -3.300 -41C-3.800 -45 -2.300 -50 0 -55z", blade_, width=.6)
    return out + path("M0 -52V-37", line=ink(blade_), width=.45)


def sea_anchor(fill=GOLD, rope_=None):
    """An anchor with a wooden stock, broad pointed flukes and, if wanted, a rope around it. 62 wide, 78 high."""
    out = path("M0 -33a4.500 4.500 0 1 1 .1 0", line=BLACK, width=3.200) + path("M0 -33a4.500 4.500 0 1 1 .1 0", line=fill, width=2)
    out += path("M-2.500 -33H2.500L3.500 22H-3.500z", fill, width=.6)
    out += path("M0 40C-10 37 -18 29 -22 18L-26 21L-31 3C-24 6 -18 9 -13 13L-17.500 15.500C-14 22 -9 26.500 -3 28V20H3V28C9 26.500 14 22 17.500 15.500L13 13C18 9 24 6 31 3L26 21L22 18C18 29 10 37 0 40z", fill, width=.7)
    out += path("M-14 -24H-5L-4 -26.500H4L5 -24H14V-19.500H5L4 -17H-4L-5 -19.500H-14zM-17 -25.500H-14V-18H-17zM14 -25.500H17V-18H14z", fill, width=.6) + path("M0 -16V34M-21 18C-16 28 -9 34 0 36.500C9 34 16 28 21 18M-29 5L-23.500 17M29 5L23.500 17", line=ink(fill), width=.5)
    if rope_:
        d_ = "M0 -38C-9 -40 -14 -32 -10 -25C-6 -16 7 -14 11 -4C14 5 9 14 2 17"
        out += path(d_, line=BLACK, width=2.600) + path(d_, line=rope_, width=1.700) + path(d_, line=ink(rope_), width=1.500, more=' stroke-dasharray=".5 1.300"')
    return out


def broad_sword(fill=SILVER, hilt=GOLD):
    """A short broad blade, its guard bent toward it, its point up. 20 wide, 80 high."""
    out = path("M-3 20V-34L0 -42L3 -34V20z", fill, width=.6) + path("M0 18V-34", line=ink(fill), width=.45)
    out += path("M-3.500 19H3.500C6 20 8 18.500 8 16.500C10.500 17 11 21 8.500 22.500C6 24.500 4 24 2 24H-2C-4 24 -6 24.500 -8.500 22.500C-11 21 -10.500 17 -8 16.500C-8 18.500 -6 20 -3.500 19z", hilt, width=.6)
    return out + path("M-1.700 24H1.700L2 33H-2z", hilt, width=.55) + path("M-1.800 27H1.800M-1.900 30H1.900", line=ink(hilt), width=.5) + circle(0, 35.500, 2.900, hilt, .6, BLACK)


def cane(fill=GREEN, long=78, n=3, wide=6.500, cut=True):
    """A cut stem of sugar cane with knots. Around 0, 0."""
    h = long / 2
    out = path(f"M{-wide / 2} {-h + 1}Q0 {-h - 1} {wide / 2} {-h + 3.500}V{h - 1.500}Q0 {h + 1} {-wide / 2} {h - 2}z", fill, width=.55)
    if cut:
        out += path(f"M{-wide / 2} {-h + 1}Q0 {-h - 1} {wide / 2} {-h + 3.500}Q0 {-h + 3.800} {-wide / 2} {-h + 1}z", fill, width=.45)
    for i in range(n):
        y = -h + long * (i + 1) / (n + 1)
        out += path(f"M{-wide / 2 - .8} {f(y - 1)}Q0 {f(y + 1)} {wide / 2 + .8} {f(y - 1)}V{f(y + 1.200)}Q0 {f(y + 3.200)} {-wide / 2 - .8} {f(y + 1.200)}z", fill, width=.5)
    return out + path(f"M{-wide * .2} {-h + 6}V{h - 4}", line=light(fill), width=.35)


def dendem(fill=GOLD):
    """A cluster of palm fruit, like a big cone of scales. 26 wide, 32 high."""
    d = "M0 -13C7 -14 12.500 -10 12.500 -3C12.500 6 7 14 0 16C-7 14 -12.500 6 -12.500 -3C-12.500 -10 -7 -14 0 -13z"
    out = path("M-2 -17.500h4v5h-4z", fill, width=.5) + path(d, fill, width=.65)
    marks = ""
    for i in range(11):
        y = -11 + i * 2.500
        half = 12 * (math.sqrt(max(0, 1 - ((y + 3) / 10.5) ** 2)) if y < -3 else max(0, 1 - ((y + 3) / 19.5) ** 2) ** .8)
        k = 2.900
        x = -half + (k / 2 if i % 2 else 0) + .8
        while x < half - 1:
            marks += f"M{f(x - 1.300)} {f(y - 1)}Q{f(x)} {f(y + 2.300)} {f(x + 1.300)} {f(y - 1)}"
            x += k
    return out + path(marks, line=ink(fill), width=.4)


def rice(fill=SILVER):
    """A plant with two hanging ears, leaves above and below, and roots. 78 wide, 92 high."""
    line = ink(fill)
    out = deep_foot(fill, 9, 5) + tube([(0, 0), (0, -30), (0, -64)], [2.400, 2, 1.800], fill, .45)[0] + tube([(0, -56), (0, -66)], [3.200, 2.400], fill, .45)[0]
    for s in (-1, 1):
        for p, w in (([(0, -22), (s * 5, -33), (s * 12, -30), (s * 18, -20)], [1, 2.600, 2.600, .3]), ([(0, -62), (s * 5, -76), (s * 11, -72), (s * 14, -58)], [1.200, 2.800, 3, .3]), ([(0, -64), (s * 11, -82), (s * 21, -78), (s * 27, -58)], [1.200, 3, 2.800, .3])):
            out += tube(p, w, fill, .45)[0]
        out += tube([(0, -64), (s * 5, -84), (s * 14, -91), (s * 22, -88)], [1.200, 1.400, 1.200, 1], fill, .4)[0]
        ear_ = [(s * 13, -90), (s * 22, -89), (s * 30, -80), (s * 35, -66), (s * 37, -52)]
        shape, sides = tube(ear_, [3, 7.500, 9, 7.500, 1.500], fill, .55)
        out += shape
        rows = ""
        for i in range(2, len(sides[0]) - 1, 1):
            a, b = sides[0][i], sides[1][i]
            for t in (.18, .5, .82) if i % 2 else (.34, .66):
                x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
                rows += f"M{f(x - 1.100)} {f(y - .9)}q1.100 2.300 2.200 0"
        out += path(rows, line=line, width=.42)
    return out


def palm_tree(fill=GREEN, stem=None, high=80, leaves=13, long=30, thick=7, dark=None, roots=True, fruit=None, bush=.17, scales=True, droop=1.0, foot=False, span=262):
    """A palm: bent feathery leaves on a scaly trunk. On y = 0."""
    stem, dark = stem or fill, dark or light(fill)
    out = deep_foot(stem, 11, 2) if roots else ""
    top = -high + long * .62
    if foot:
        out += path(f"M{-thick / 2} 0L{-thick * .42} {f(top)}H{thick * .42}L{thick / 2} 0z", stem, width=.6)
    else:
        out += tube([(0, 1), (0, top * .5), (0, top)], [thick * 1.150, thick * .85, thick * .8], stem, .55)[0]
    if scales:
        n = int(-top / 3.2)
        out += path("".join(f"M{f(-thick * .38)} {f(top + i * 3.200 + 3)}L0 {f(top + i * 3.200 + 5.300)}L{f(thick * .38)} {f(top + i * 3.200 + 3)}" for i in range(n - 1)), line=light(stem), width=.4)
    order = sorted(range(leaves), key=lambda i: abs(i - (leaves - 1) / 2), reverse=True)
    for i in order:
        a = math.radians(-90 + (i - (leaves - 1) / 2) * span / (leaves - 1))
        k = long * (1 if abs(math.cos(a)) > .3 else .9)
        c, s = math.cos(a), math.sin(a)
        side = 1 if c >= 0 else -1
        sag = long * .2 * abs(c) * droop
        p = [(0, top), (c * k * .35, top + s * k * .42 - sag * .4), (c * k * .72, top + s * k * .72 - sag * .15), (c * k, top + s * k * .85 + sag * .9)]
        out += frond(p, k * bush, fill, dark, seed=i)
    if fruit:
        out += "".join(group(fruit, x, top + 3.500) for x in (-3.500, 3.500, 0))
    return out


def frond(points, wide, fill, dark, seed=1, n=15):
    """One leaf of a palm along a line: narrow leaflets on both sides of a rib."""
    spine = fig.soft(points, 8)
    left, right = [], []
    for i in range(n + 1):
        t = i / n * (len(spine) - 1)
        j = min(int(t), len(spine) - 2)
        x, y = (spine[j][m] + (spine[j + 1][m] - spine[j][m]) * (t - j) for m in (0, 1))
        dx, dy = spine[j + 1][0] - spine[j][0], spine[j + 1][1] - spine[j][1]
        q = math.hypot(dx, dy) or 1
        dx, dy = dx / q, dy / q
        w = wide * (math.sin(math.pi * min(1, .16 + i / n * .84)) ** .6 if i < n else 0)
        for side, s in ((left, -1), (right, 1)):
            side.append((x + dx * w * .1 - s * dy * w * .32, y + dy * w * .1 + s * dx * w * .32))
            side.append((x + dx * w * .95 - s * dy * w * .95, y + dy * w * .95 + s * dx * w * .95))
    pts = left + right[::-1]
    d = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "z"
    rib = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in spine)
    return path(d, fill, width=.3) + path(rib, line=dark, width=.4)


def baobab(fill=SILVER, fruit=None):
    """A thick trunk, bare crooked boughs with fruit at their ends, wide roots. 84 wide, 96 high."""
    r, out, fruits = random.Random(11), "", []
    def bough(x, y, a, long, w, deep):
        nonlocal out
        bend = r.uniform(-14, 14)
        x1, y1 = x + long * .55 * math.cos(math.radians(a)), y + long * .55 * math.sin(math.radians(a))
        x2, y2 = x1 + long * .5 * math.cos(math.radians(a + bend)), y1 + long * .5 * math.sin(math.radians(a + bend))
        parts.append(limb([(x, y), (x1, y1), (x2, y2)], [w, w * .72, w * .5]))
        if deep:
            for s in (-1, 1):
                bough(x2, y2, a + bend + s * r.uniform(26, 40), long * r.uniform(.6, .74), w * .52, deep - 1)
            bough(x1, y1, a + r.choice((-1, 1)) * r.uniform(45, 65), long * .42, w * .4, 0)
        elif r.random() < .36:
            fruits.append((x2, y2))
    parts = [ring_(fill, [(-7, -58), (0, -60), (7, -58), (6.500, -44), (7, -26), (8.500, -10), (12, -2), (0, 1), (-12, -2), (-8.500, -10), (-7, -26), (-6.500, -44)], 0)]
    for x, y, a, long, w in ((-5, -54, -160, 21, 6.500), (-4, -56, -132, 22, 6), (-2, -58, -106, 19, 5.500), (2, -58, -76, 19, 5.500), (4, -56, -48, 22, 6), (5, -54, -20, 21, 6.500)):
        bough(x, y, a, long, w, 2)
    for a, long in ((5, 34), (22, 26), (48, 14), (90, 9), (132, 14), (158, 26), (175, 34)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        parts.append(limb([(c * 6, -2), (c * long * .5, s * long * .35 - 1.500), (c * long, s * long * .5 + r.uniform(-1, 1))], [5, 2.300, .5]))
        parts.append(limb([(c * long * .5, s * long * .35 - 1.500), (c * long * .8, s * long * .4 + 4)], [1.700, .3]))
    out = fused(parts, fill, .9)
    out += strokes([(-3, -50), (-3.500, -30), (-5, -8)], [(2, -52), (1.500, -34), (2, -12)], [(5, -40), (5, -24), (7, -8)], line=ink(fill), width=.45)
    return out + "".join(path(f"M{f(x)} {f(y)}v1.500C{f(x + 3.600)} {f(y + 2)} {f(x + 3.400)} {f(y + 8)} {f(x)} {f(y + 10)}C{f(x - 3.400)} {f(y + 8)} {f(x - 3.600)} {f(y + 2)} {f(x)} {f(y + 1.500)}z", fruit or fill, width=.5) for x, y in fruits)


def cashew(fill=GOLD, nut=None):
    """The apple with its bent nut on top. 16 wide, 24 high."""
    out = path("M-2.500 -5C-7 -7 -9 -2 -7.500 3C-6.500 8 -5.500 12 -3 12C-1.500 12 -1 11 0 11.300C1 11 1.500 12 3 12C5.500 12 6.500 8 7.500 3C9 -2 7 -7 2.500 -5C1 -4 -1 -4 -2.500 -5z", fill, width=.6)
    out += path("M-1.800 -4.600C-3 -9 -2 -12.500 1.500 -12.500C4.500 -12.300 4.500 -9 2.500 -9C1 -9 1.200 -7 1.800 -4.800C.5 -3.900 -.8 -3.900 -1.800 -4.600z", nut or fill, width=.55)
    return out + path("M-4.500 -2C-5.300 2 -4 7 -3 9.500M0 -2V9M4.500 -2C5.300 2 4 7 3 9.500", line=ink(fill), width=.4)


def cassava(fill=GOLD):
    """A leaf of five fingers with its stalk. 34 wide, 40 high."""
    out = tube([(0, 0), (1.500, 9), (.5, 17)], [1.400, 1.500, 2], fill, .45)[0]
    for a, long, b in ((55, 13, 3.200), (125, 13, 3.200), (8, 17, 4.200), (172, 17, 4.200), (-90, 21, 4.800)):
        veins = "".join(f"M{f(long * t)} 0L{f(long * (t + .13))} {f(s * b * .55)}" for t in (.25, .42, .59, .74) for s in (-1, 1))
        out += turned(path(f"M0 0C{f(long * .3)} {-b * 1.1} {f(long * .72)} {-b * 1.05} {long} 0C{f(long * .72)} {b * 1.05} {f(long * .3)} {b * 1.1} 0 0z", fill, width=.5) + path(f"M1 0H{f(long * .92)}" + veins, line=ink(fill), width=.38), a)
    return out


def curly_tree(fill=GOLD):
    """A tree of heraldry whose boughs come off in pairs, each with little lobed leaves. 44 wide, 64 high."""
    out, leaves = deep_foot(fill, 13, 6), []
    parts = [limb([(0, 1), (0, -20), (0, -52)], [6, 4.200, 2])]
    for y, reach, up in ((-17, 15, 7), (-24, 18, 8), (-31, 18.500, 8), (-38, 16, 8), (-45, 11, 8)):
        for s in (-1, 1):
            parts.append(limb([(0, y), (s * reach * .5, y - 1), (s * reach * .85, y - up * .6), (s * reach, y - up)], [2.600, 1.900, 1.300, .8]))
            leaves += [(s * reach, y - up), (s * reach * .55, y - 3.500), (s * reach * .85, y + .5)]
    leaves += [(0, -57), (-5, -54), (5, -54)]
    out += fused(parts, fill, .8)
    return out + "".join(turned(path("M0 2L-1.200 .8L-3.300 1.300L-2.400 -.5L-3.300 -2.300L-1.200 -1.800L0 -3.800L1.200 -1.800L3.300 -2.300L2.400 -.5L3.300 1.300L1.200 .8z", fill, width=.4), 25 * math.sin(i * 7), x, y) for i, (x, y) in enumerate(leaves))


def maize(fill=GOLD, leaf=SILVER):
    """An ear of maize over a lily of husks: two curl far out and down, the third hangs. 28 wide, 46 high."""
    out = path("M0 -25C4.500 -22 5.200 -14 4.800 -4L4 5H-4L-4.800 -4C-5.200 -14 -4.500 -22 0 -25z", fill, width=.55)
    grains = "".join(f"M{f(-4.800 * min(1, (y + 26) / 6))} {y}Q0 {y + 1.300} {f(4.800 * min(1, (y + 26) / 6))} {y}" for y in range(-22, 4, 3))
    out += path(grains + "M0 -24.500V5M-2.500 -22C-2.800 -12 -2.600 -4 -2.100 5M2.500 -22C2.800 -12 2.600 -4 2.100 5", line=ink(fill), width=.4)
    out += path("M0 21C-1.500 18.500 -4 17.800 -7 18.300C-5 16 -3.500 13.500 -2 11L0 7L2 11C3.500 13.500 5 16 7 18.300C4 17.800 1.500 18.500 0 21z", leaf, width=.55) + path("M0 10V18.500M-1.500 13L-4 17M1.500 13L4 17", line=light(leaf), width=.35)
    for s in (-1, 1):
        out += path(f"M{s * .8} 11C{s * 1} 4 {s * 3} -4.500 {s * 9} -5C{s * 14.500} -5 {s * 15.500} 1 {s * 12.500} 5.500C{s * 12} 7 {s * 10} 9 {s * 8.300} 9.300C{s * 9} 7.500 {s * 10} 6 {s * 9.300} 3.500C{s * 8.500} 1.300 {s * 6.500} 2 {s * 5.500} 4.500C{s * 4.700} 7 {s * 4.200} 10 {s * 2.600} 12.500z", leaf, width=.55) + path(f"M{s * 2} 10C{s * 2.700} 4 {s * 4.800} -1.200 {s * 9} -2C{s * 11.500} -2 {s * 12.500} .5 {s * 11.500} 3.500", line=light(leaf), width=.4)
    return out + path("M-3 9.500H3V11.500H-3z", leaf, width=.45)


# ---------------------------------------------------------------- things

def salt_cellar(fill=BLUE, trim=GOLD):
    """A covered vessel with six sides: a wide body, a thin stem, a wide foot, a knob above. 26 wide, 46 high."""
    line = ink(fill)
    out = path("M-1.700 -20V-22.500Q0 -24.500 1.700 -22.500V-20zM-2.500 -20H2.500L3 -17.500H-3z", trim, width=.5) + path("M-3 -17.500H3C4.500 -15.500 8 -14 12 -13L12.500 -11.500H-12.500L-12 -13C-8 -14 -4.500 -15.500 -3 -17.500z", fill, width=.55)
    out += path("M-13 -12L-8 -10.500H8L13 -12V-8.500L8 -6.500H-8L-13 -8.500z", trim, width=.55) + path("M-12 -8L-8 -6.500H8L12 -8L4.500 1.500L3 4H-3L-4.500 1.500z", fill, width=.55)
    out += path("M-3.300 4H3.300V9.500H-3.300z", trim, width=.5) + path("M-3 9.500H3C4 12.500 7.500 15 12 16.500L8 18H-8L-12 16.500C-7.500 15 -4 12.500 -3 9.500z", fill, width=.55) + path("M-13 16.500L-8 18H8L13 16.500V20L8 22H-8L-13 20z", trim, width=.55)
    out += "".join(circle(x, 6.700, .8, line) for x in (-1.500, 1.500)) + path("M-8 -10.500V-6.500M8 -10.500V-6.500M-8 18V22M8 18V22M-11 -10L-9.500 -9M9.500 -9L11 -10M-6 -8.500H6M-6 20H6", line=ink(trim), width=.45)
    return out + path("M-8 -11.500L-2 -17M8 -11.500L2 -17M-8 -6.500L-2.500 4M8 -6.500L2.500 4M-8 18L-2 10M8 18L2 10", line=line, width=.35)


def sceptre(fill=GOLD):
    """A long staff that ends in the sphere and a cross. Around 0, 0; 100 long."""
    out = staff(fill) + group(armillary(fill), 0, -44, .6)
    return out + path("M-1 -52V-54.500H-3.500V-56.500H-1V-59H1V-56.500H3.500V-54.500H1V-52z", fill, width=.5)


def staff(fill):
    out = tube([(0, -36), (0, -20), (0, 0), (0, 40)], [2.400, 3, 2.600, 2.600], fill, .55)[0]
    for y, w in ((-35, 5), (-24, 5.500), (-20.500, 5), (6, 5), (30, 4.500), (33, 5)):
        out += path(f"M{-w / 2} {y - 1.200}h{w}q.9 1.200 0 2.400h{-w}q-.9 -1.200 0 -2.400z", fill, width=.45)
    return out + circle(0, 40.500, 2.400, fill, .5) + circle(0, 44, 1.800, fill, .5)


def hand_of_justice(fill=GOLD):
    """A long staff with a hand that blesses at its end. Around 0, 0; 100 long."""
    out = staff(fill) + path("M-3.500 -37L-4.300 -43H4.300L3.500 -37z", fill, width=.5)
    out += path("M-3.800 -43C-5.800 -46 -5.500 -49.500 -5 -51.500C-4.600 -52.800 -3.400 -52.600 -3.300 -51.300L-3 -49V-58C-3 -59.800 -.8 -59.800 -.7 -58L-.5 -50.500V-59.500C-.3 -61.200 1.700 -61.200 1.800 -59.500V-50.500C2.500 -52 4.300 -51.700 4.400 -50.200C4.700 -47.500 4.500 -45 3.500 -43z", fill, width=.55)
    return out + path("M-.6 -50.500V-47.500M1.800 -50.500V-47.500M-3.500 -49.500Q-1 -46.500 3 -47", line=ink(fill), width=.4)


def whelk(fill=GOLD):
    """A pointed sea shell with ribs. 18 wide, 32 high."""
    out = path("M0 -17C2.500 -14 3.500 -12 4 -10.500C6 -8.500 7 -7 7 -5.500C8.800 -3.500 9.500 -1 9 2C9.500 7 6 11.500 1.500 16.500C.5 17.500 -1 17 -1 15.500C-1 12.500 -4 11.500 -6 8C-9 5 -9.500 1 -8 -2C-8.500 -4 -7.500 -6 -6 -7.500C-6 -9.500 -4.500 -11 -3.500 -12C-2.500 -14 -1 -15.500 0 -17z", fill, width=.6)
    out += path("M-3.500 -12Q1 -9 4 -10.500M-6 -7.500Q1 -3 7 -5.500M-8 -2Q0 4 9 2", line=ink(fill), width=.5) + path("M3 2.500C-1.500 4 -2.500 9 0 14.500C4 11 5.500 7 5.500 3.500z", BROWN if fill == GOLD else fill, width=.45)
    return out + path("M-2 -13L-1 -11M0 -13.500L.7 -11M1.500 -13L2.200 -11M-4 -9L-3 -6.500M-1 -8.500L-.5 -5.500M2 -8.500L2.300 -5.500M4.500 -8.500L5 -6M-6.500 -5L-5.500 -1.500M-4 -4.500L-3.200 -.5M-1 -3.500L-.6 .5M2 -3.500L2 .8M5 -4L5.300 .5M-7.500 1L-4 9M-5 2L-3 9.500M-2.700 3L-2.500 9", line=ink(fill), width=.38)


def cannon(fill=BLACK):
    """A barrel that stands on its breech. 11 wide, 48 high."""
    line = light(fill)
    out = path("M-3 -24H3L4 -22L3.300 -20L4.300 10H-4.300L-3.300 -20L-4 -22z", fill, line, .5) + path("M-5 10H5L5.500 13L4.500 15H-4.500L-5.500 13zM-4 15H4C5 17 3.500 19 1.500 19.500A2.200 2.200 0 1 1 -1.500 19.500C-3.500 19 -5 17 -4 15z", fill, line, .5)
    return out + path("M-5.800 -1H-7V3H-5.800M5.800 -1H7V3H5.800M-4 -1H-5.800V3H-4zM4 -1H5.800V3H4z", fill, line, .4) + path("M-3.500 -20H3.500M-3.700 -8H3.700M-3.800 -6H3.800M-4.200 7.500H4.200", line=line, width=.45)


def catana(blade_=SILVER, grip=None):
    """A broad knife of the bush, its point up, its edge at the left. 9 wide, 62 high."""
    grip = grip or blade_
    out = path("M-2.300 16L-3.800 -4C-4.500 -20 -1.500 -28 4.500 -32.500L2.300 16z", blade_, width=.6) + path("M2.600 -29C1.500 -14 1.300 0 1 15", line=ink(blade_), width=.4)
    return out + path("M-2.700 16H2.700L2.500 19L3 27C3.200 29.500 1.500 31 0 31C-1.700 31 -3.200 29.500 -3 27L-2.300 19z", grip, width=.55) + path("M-2.500 19H2.500", line=ink(grip), width=.4) + circle(0, 22, .5, BLACK) + circle(0, 26, .5, BLACK)


def bush_axe(blade_=SILVER, shaft=BLACK, trim=GOLD):
    """An axe whose blade goes through the thick bent head of its club. 24 wide, 66 high; its blade at the left."""
    out = path("M-1 -24C-5 -23 -8 -20 -12 -25C-13.500 -17 -12 -10 -8.500 -5C-7.500 -10 -4 -14 0 -15z", blade_, width=.55)
    out += path("M-2.500 32C-3 20 -2.500 -10 -3 -20C-3.500 -26 0 -30 5 -32C10 -34 14 -31 12.500 -27.500C10.500 -24 5.500 -24 3.500 -20C2.500 -12 3 20 3.500 31C3 34 -2 34.500 -2.500 32z", shaft, "#aeb3bd" if shaft == BLACK else BLACK, .5)
    return out + path("M4 -30Q9 -32.500 11.500 -29.500M-1.500 31Q.5 32.500 2.500 30.500M3 -20Q4.500 -24 9 -26", line=trim, width=.6)


def spearhead(fill=BLACK):
    """The iron of a spear, its point up. 20 wide, 30 high."""
    line = light(fill)
    return path("M0 -15C2 -9 5.500 -3 10.500 2C7 1.500 4 1.500 2 3V15H-2V3C-4 1.500 -7 1.500 -10.500 2C-5.500 -3 -2 -9 0 -15z", fill, line, .4) + path("M0 -10V2", line=line, width=.35)


def assegai(blade_=SILVER, shaft=GOLD, short=True):
    """A dagger like the head of a spear, its point up. 8 wide, 50 high."""
    out = path("M0 -25C3.500 -18 4.500 -8 2.500 4L1.500 10H-1.500L-2.500 4C-4.500 -8 -3.500 -18 0 -25z", blade_, width=.55) + path("M0 -21V9", line=ink(blade_), width=.4)
    return out + path("M-1.800 10H1.800L2.200 12L1.500 14V25H-1.500V14L-2.200 12z", shaft, width=.5)


def church(fill=SILVER):
    """A small chapel from the front: a gable with a cross, two pinnacles, steps. 56 wide, 86 high."""
    line = ink(fill)
    out = rect(-23, -44, 46, 34, fill, .7) + path("M-26 -44H26V-47.500H-26zM-24 -47.500L0 -69L24 -47.500zM-28 -10H28V0H-28z", fill, width=.65) + path("M-18.500 -49.500L0 -65.800L18.500 -49.500z", fill, line, .45)
    for s in (-1, 1):
        out += path(f"M{s * 24 - 2} -47.500V-51H{s * 24 + 2}V-47.500zM{s * 24 - 1.500} -51L{s * 24 - 2.200} -54L{s * 24} -59L{s * 24 + 2.200} -54L{s * 24 + 1.500} -51z", fill, width=.5)
        out += rect(s * 19 - 2.500, -44, 5, 34, fill, .4, line)
    out += path("M-2.500 -68H2.500V-71.500H-2.500zM-1 -71.500V-78H-4.500V-80H-1V-85H1V-80H4.500V-78H1V-71.500z", fill, width=.5)
    out += path("M-7 -10V-30L0 -41L7 -30V-10z", fill, width=.6) + path("M-4.700 -10V-28H4.700V-10z", BLACK, width=.5) + path("M-4 -30.500H4L0 -36.500z", BLACK, width=.4)
    return out + rect(-13, -7, 26, 3.500, fill, .55) + rect(-17, -3.500, 34, 3.500, fill, .55) + path("M-23 -40H-14M14 -40H23", line=line, width=.35)


def coronet_plain(fill=GOLD, balls=True):
    """An open crown of three tall points with pearls. 26 wide, 18 high."""
    out = path("M-8.500 0L-13 -14L-5.500 -7L0 -16L5.500 -7L13 -14L8.500 0z", fill, width=.6) + path("M-8.500 0H8.500", line=BLACK, width=.7) + path("M-9 -2.200H9", line=ink(fill), width=.4)
    return out + "".join(circle(x, y, 1.300, fill, .45, BLACK) for x, y in ((-13, -14.500), (0, -17), (13, -14.500)))


def fort(fill=SILVER, light_=RED):
    """A long low wall with a tower at each end and in the middle. 88 wide, 27 high."""
    out = ""
    for x, w, top in ((-30, 15, -23), (30, 15, -23), (0, 17, -26)):
        out += turret(x, -12, top, w, fill, light_, 3, True, 1.300, 3, windows=((.45, 3.500, 5.500),))
    out += path("M-39" + " -12" + teeth(-39, 39, -12, 15, 2.600) + "V0H-39z", fill, width=.6) + courses(-39, 39, -11, 0, fill, 2.800, 6, avoid=((-13, 13, -10, 1),))
    return out + path("M-42 0H42V3H-42z", fill, width=.55) + path("M-12 3C-12 -9 12 -9 12 3z", fill, width=.6) + path("M-9.500 3C-9.500 -6 9.500 -6 9.500 3z", light_, width=.5)


def pick_and_shovel(fill=BLACK):
    """Crossed, both heads up. 26 wide, 26 high."""
    out = turned(path("M-1 13V-9H1V13z", fill, width=.2) + path("M-9 -6.500C-5 -11 5 -11 9 -6.500C5 -8.500 -5 -8.500 -9 -6.500z", fill, width=.2), -42)
    return out + turned(path("M-.9 13V-4H.9V13zM-3.600 -4H3.600V-10C3.600 -13 0 -13.500 0 -13.500C0 -13.500 -3.600 -13 -3.600 -10z", fill, width=.2) + path("M-2.500 13h5v1.300h-5z", fill, width=.2), 42)


def padrao(fill=SILVER):
    """The stone pillar of the discoverers: the king's arms on a block above it. 46 wide, 112 high."""
    out = rect(-23, -7, 46, 7, fill, .65) + rect(-17, -14, 34, 7, fill, .65) + rect(-5.500, -76, 11, 62, fill, .65) + rect(-7, -86, 14, 10, fill, .6) + rect(-8.200, -108, 16.400, 22, fill, .65)
    s = path("M-4.700 -100H4.700V-93A4.700 4.700 0 0 1 -4.700 -93z", fill, width=.8) + path("M-2.600 -98H2.600V-93.300A2.600 2.600 0 0 1 -2.600 -93.300z", fill, width=.5)
    s += "".join(rect(x - .5, y - .6, 1, 1.200, BLACK) for x, y in ((0, -96.800), (-1.400, -95), (0, -95), (1.400, -95), (0, -93.200))) + "".join(rect(x - .6, y - .7, 1.200, 1.400, BLACK) for x, y in ((-3.600, -99), (0, -99), (3.600, -99), (-3.600, -95.500), (3.600, -95.500), (-2.600, -90.800), (2.600, -90.800)))
    return out + s + path("M-3.800 -101.500L-4.800 -105L-2.300 -103.500L0 -106L2.300 -103.500L4.800 -105L3.800 -101.500z", fill, width=.6) + path("M3 -75V-15", line=ink(fill), width=.4)


def held_dagger(fill=GOLD):
    """Its point up; a hand holds its grip. 20 wide, 54 high."""
    line = ink(fill)
    out = path("M0 -27L4.800 -20L3.300 6H-3.300L-4.800 -20z", fill, width=.6) + path("M0 -26V6M4.500 -20L2 5", line=line, width=.45)
    out += path("M-10 7.500C-10.500 4.500 -7 4 -6 6.300H6C7 4 10.500 4.500 10 7.500C9.500 10 6.500 9.500 6.300 8.700H-6.300C-6.500 9.500 -9.500 10 -10 7.500z", fill, width=.55)
    out += path("M-2 8.800H2V27H-2z", fill, width=.5) + path("M-3.500 11C-4.500 11 -4.500 13 -3.500 13.300C-4.500 13.800 -4.500 15.500 -3.500 16C-4.300 16.500 -4 18.300 -3 18.500L-4.500 26.500L-1.500 23.500L.5 27L2 23.800L4.300 26L3 17C4.500 15 4 11.500 2 11z", fill, width=.55)
    return out + path("M-3.500 13.300H1M-3.500 16H1M-3 18.500H1.500", line=line, width=.45)


def fat_arrow(feathers=(RED, BLUE), shaft=BLACK):
    """Its point down, with broad feathers in bands of two colours. 13 wide, 86 high."""
    out = path("M-.8 -40H.8V26H-.8z", shaft, width=.2) + path("M0 43L-6 20C-3 24 -1.500 25 0 25.500C1.500 25 3 24 6 20z", shaft, width=.4)
    for s in (-1, 1):
        for i in range(5):
            y = -43 + i * 5.200
            out += path(f"M0 {f(y + 5.500)}L{s * 6.500} {f(y)}V{f(y + 5.200)}L0 {f(y + 10.700)}z", feathers[i % 2], width=.45)
    return out


def serpent_bend(fill=GREEN, field=RED):
    """Two heads of serpents that swallow a bend from corner to corner. On a square of 100."""
    out = path("M10 21L79 101L90 91L21 11z", GOLD, width=.6) + path("M13 21.500L79 98L87.500 90.500L21.500 14.500z", field, width=.5)
    for turn, x, y in ((0, 0, 0), (180, 100, 112)):
        head = path("M-4 -4H14C22 0 28 6 29 10.500C31 13 30.500 16 27.500 16.500L20.500 14.500C18.500 16.500 17 18.500 16 21C19 24 21 28.500 21 31.500C20.500 34 17.500 34 15.500 32C9 29.500 2 24 -4 16z", fill, width=.7)
        head += path("M27.500 16.500L25.500 19L24.500 15.700zM21 31L23 28.500L19.500 27z", WHITE, width=.35) + circle(15, 6.500, 1.700, WHITE, .4, BLACK) + circle(15.200, 6.700, .8, BLACK) + circle(26.500, 12, .7, BLACK)
        head += path("M4 1q2 2 4 0M9 3q2 2 4 0M2 7q2 2 4 0M7 9q2 2 4 0M1 13q2 2 4 0M6 15q2 2 4 0M10.500 20q2 2 4 0", line=light(fill), width=.45)
        out += f'<g transform="translate({x} {y}) rotate({turn})">{head}</g>'
    return out


def hatchet(blade_=SILVER, shaft=BLACK):
    """A war axe with a crescent edge at the left. 20 wide, 32 high."""
    return rect(2.500, -15, 3, 31, shaft, .4) + path("M2 -9C-1 -9 -4 -11 -7 -15C-11 -9 -11 -1 -6.500 5C-4.500 1 -1 -2 2 -2.500z", blade_, width=.5) + path("M6 -7.500L10 -9V-3L6 -4z", blade_, width=.45) + path("M-7.500 -11Q-10 -4 -6.500 2", line=ink(blade_), width=.4)


def twig(fill=GREEN, n=4, long=11, broad=2.700, high=30, lobes=0):
    """An upright sprig with leaves in pairs and one at its tip."""
    out = tube([(0, 0), (.6, -high * .5), (0, -high)], [1.300, 1, .6], fill, .4)[0]
    for i in range(n):
        y, k = -high * (.12 + .74 * i / n), 1 - .35 * i / n
        out += turned(blade(long * k, broad * k, fill, light(fill)), -34, 0, y) + turned(blade(long * k, broad * k, fill, light(fill)), -146, 0, y)
    return out + turned(blade(long * .75, broad * .8, fill, light(fill)), -90, 0, -high + 1)


# ---------------------------------------------------------------- more animals

def ox(fill=SILVER, horn=None, eye=RED, buffalo=False):
    """It walks to the left on y = 0. As a buffalo its horns are broad and droop from the brow. 74 wide, 46 high."""
    line, horn = light(fill) if fill == BLACK else ink(fill), horn or fill
    edge = BLACK
    out = tube([(29, -37), (34, -35), (34.500, -22), (35, -12)], [2.200, 1.700, 1.300, 3.400], fill, .5)[0]
    out += fused([limb([(-9, -20), (-15, -12), (-14, -7), (-17, -1.500)], [8.500, 4, 2.900, 3]), limb([(20, -20), (22, -12), (17.500, -7), (17.500, -1.500)], [9, 4.300, 3, 3])], fill)
    out += fused([ring_(fill, [(-19, -36), (-13, -41), (-6, -42), (3, -38.500), (14, -38.500), (25, -39.500), (30, -36), (30.500, -27), (26, -19), (16, -17.500), (5, -15.500), (-6, -15.500), (-14, -17.500), (-19, -25)], 0),
                  limb([(-10, -21), (-9, -12), (-9.500, -7), (-10, -1.500)], [9.500, 4.600, 3, 3.200]), limb([(24.500, -27), (28.500, -13), (25.500, -7), (26.500, -1.500)], [12, 4.800, 3, 3.200]),
                  ring_(fill, [(-14, -41), (-22, -42), (-27, -40), (-31, -34), (-35, -28), (-35.500, -24.500), (-32, -23.500), (-27, -26), (-23, -26), (-20, -19), (-15, -16), (-12, -26)], 0)], fill)
    out += "".join(path(f"M{x - 2} -1.800H{x + 1.700}L{x + 1.900} .3H{x - 2.600}z", line if fill == BLACK else BLACK, width=.3) for x in (-17, 17.500, -10, 26.500))
    out += path("M8 -15.800Q9 -12.500 11.500 -12.700Q12.500 -14 13 -16.200z", fill, edge if fill != BLACK else line, .4) if not buffalo else ""
    out += strokes([(-14, -39), (-12, -32), (-15, -24), (-12, -17)], [(23, -37), (19.500, -29), (22, -19)], [(-19, -21), (-17, -27), (-19, -33)], [(-3, -36), (-1.500, -28), (-3, -20)], [(9, -34), (9.500, -27), (8, -20)], [(4, -17.300), (10, -18.500), (17, -19.300)], line=line, width=.45)
    out += path("M-22 -39C-19 -39.500 -15.500 -37.500 -14.500 -35C-17.500 -34.500 -21 -35.500 -22.500 -37.500z", fill, edge if fill != BLACK else line, .45)
    if buffalo:
        out += path("M-28 -41C-26 -45.500 -20 -45.500 -17.500 -41C-16 -38 -16.500 -34.500 -19 -33C-21.500 -32.500 -23 -34.500 -22.500 -36.500C-22 -35 -20 -35.500 -20 -37.500C-20.500 -40 -24.500 -40.500 -28 -41z", horn, width=.45)
    else:
        for dx in (3.500, 0):
            out += path(f"M{-26.500 + dx} -40.300C{-29 + dx} -41.500 {-31 + dx} -44 {-30.500 + dx} -48C{-29 + dx} -45.500 {-26 + dx} -44 {-23.500 + dx} -41.500z", horn, width=.45)
    return out + circle(-27.800, -34.300, 1, WHITE, .3, BLACK) + circle(-28, -34.300, .6, eye if eye else BLACK) + path("M-34.700 -26.300h1.300M-34.800 -24.600Q-32.500 -25 -31 -26.300", line=line, width=.55)


def dove_up(fill=SILVER, beak=SILVER):
    """It flies up with its wings raised, seen from the front, its tail spread below. 78 wide, 76 high."""
    out = ""
    wing = wing_up(fill, BLACK, [(4, -4), (12, -8), (20, -17), (25, -29)], (-92, 70), 19, 13)
    out += wing + flipped(wing)
    out += "".join(turned(feather(20 - abs(i) * .6, 4.400, fill, BLACK), 90 - i * 13, 0, 14) for i in (-4, 4, -3, 3, -2, 2, -1, 1, 0))
    out += "".join(tube([(s * 3, 14), (s * 4, 19)], [2.500, 1.500], fill, .4)[0] + path(f"M{s * 4} 18.500l{-s * 3} 4M{s * 4} 18.500v5M{s * 4} 18.500l{s * 3} 3.500", line=BLACK, width=.9) for s in (-1, 1))
    out += path("M0 -26C4 -26 5.500 -23 5 -20C4.300 -17 5 -14 7 -11C10 -5 8.500 8 0 18C-8.500 8 -10 -5 -7 -11C-5 -14 -4.300 -17 -5 -20C-5.500 -23 -4 -26 0 -26z", fill, width=.55)
    out += path("".join(f"M{f(x - 1.200)} {f(y)}q1.200 1.900 2.400 0" for y in range(-10, 12, 3) for x in ([-4, 0, 4] if y % 2 else [-2, 2])), line=ink(fill), width=.4)
    return out + path("M-1.300 -22.500H1.300L0 -18.500z", beak, width=.4) + circle(-2.600, -22.600, .8, BLACK) + circle(2.600, -22.600, .8, BLACK)


def barbel(fill=BLUE):
    """A fish bent like an S: the head at the top left with whiskers, the body down, the tail out at the right. 42 wide, 50 high."""
    line = light(fill)
    out = path("M12 15C17 13 19 8 20 0C24 6 24 12 22 16C22 20 24 23 25 27C18 27 14 24 11 20z", fill, width=.55) + path("M15 16L20.500 6M15.500 17.500L22.500 24M15.500 15.500L22 13", line=line, width=.4)
    out += path("M-3 -21L4 -19L2.500 -15.500L7 -13L4.500 -9.500L8 -6L5.500 -2.500L7 3L2 0z", fill, width=.5) + path("M-10 -5L-14.500 1L-8 1.500zM-5 13L-6 20L2 18z", fill, width=.5)
    shape, sides = tube([(-14, -18), (-6, -18.500), (-2, -11), (-2, -1), (0, 9), (6, 16), (15, 17)], [8, 12.500, 13, 12, 10, 7, 3.500], fill, .6)
    out += shape
    rows = ""
    for i in range(10, len(sides[0]) - 3):
        a, b = sides[0][i], sides[1][i]
        for t in (.2, .5, .8) if i % 2 else (.35, .65):
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            rows += f"M{f(x - 1.400)} {f(y - .5)}q1.400 2.200 2.800 0"
    out += path(rows, line=line, width=.45) + strokes([(-6, -24.500), (-3, -18), (-7, -12)], line=line, width=.6)
    return out + path("M-17 -15.500q-3 .5 -3.500 4M-15 -14q-2.500 2 -1.500 5.500M-18 -18.500q-3 -.5 -4 -3M-17.500 -20q-1.500 -2 -4 -2", line=fill, width=1.100) + path("M-18 -16.500Q-15 -17.300 -13 -15.500", line=line, width=.6) + circle(-10, -20, 2, WHITE, .5, BLACK) + circle(-10.200, -20, 1.100, BLACK)


def winged_seahorse(fill=GOLD):
    """A sea serpent that stands on its coiled tail, one ragged wing raised, its head to the left. 40 wide, 74 high."""
    line = ink(fill)
    out = path("M3 -26C6 -34 11 -40 13.500 -46C15 -42 15.500 -38 15 -35.500C17.500 -36.500 19 -38 20.500 -39.500C20.500 -35 19.500 -31.500 18 -28.500C20 -28.500 21.500 -29 23 -30C21.500 -23 16.500 -15 8 -11C5 -13 3 -18 3 -26z", fill, width=.6) + path("M4 -20C8 -27 12 -34 13.500 -43M5 -17C10 -22 15 -29 19 -36M6.500 -14C11 -17 16 -22 20.500 -27.500", line=line, width=.45)
    shape, sides = tube([(-8, -29), (-4, -30.500), (0, -24), (-1, -14), (4, -4), (6, 5), (0, 11), (-6, 7), (-3.500, 2), (0, 4)], [7, 7.500, 9, 11, 10, 6.500, 4.500, 3.500, 2.500, 1.200], fill, .6)
    out += tube([(5.500, 6), (3, 13), (5, 19), (2, 26)], [5, 3.600, 2.800, 1], fill, .5)[0] + path("M2 25L-3.500 23.500L-1 28L-3 32L2.500 29.500L6.500 31L4.500 26.500z", fill, width=.5) + shape
    out += path("".join(f"M{f(a[0] * .75 + b[0] * .25)} {f(a[1] * .75 + b[1] * .25)}L{f(b[0] * .96 + a[0] * .04)} {f(b[1] * .96 + a[1] * .04)}" for a, b in list(zip(*sides))[14:44:2]), line=line, width=.4)
    out += path("M-4 -34C-7.500 -35.500 -11 -34 -13.500 -31L-20.500 -27.500C-21.500 -26 -20.500 -24.500 -19 -24.700L-13 -25.500C-10 -24 -7 -24.500 -5 -26.500z", fill, width=.6) + path("M-5 -34L-2 -40L-1.500 -35L3 -38L1 -32.500L4 -31.500L0 -28zM-9 -34.500L-10 -38.500L-6 -35.500z", fill, width=.45)
    return out + path("M-19.500 -26.200Q-15 -27.500 -12.500 -26.800M-19 -24.700l-2 2.200q3 .3 4 -1.800", line=line, width=.5) + circle(-10.500, -31, 1, WHITE, .3, BLACK) + circle(-10.700, -31, .5, BLACK)


# ---------------------------------------------------------------- people

def profile(skin="#7a4a28", hair="#17110d", cloth=None, wrap=False, ear=None, line=None, neck=8):
    """A head in profile that looks to the left: short curled hair with a ribbon around it, or a wrapped cloth. 26 wide, 36 high."""
    line = line or "#2a160a"
    out = ""
    if cloth and not wrap:
        out += path("M9 -10C13 -9 14.500 -4 12.500 1L15 8L10.500 5.500L10 -3zM8.500 -9.500C10.500 -5 11 2 8 8L6.500 5C8 0 7.500 -5 7 -8z", cloth, width=.45)
    out += path(f"M-5 -16C-8.500 -14.500 -10 -11 -10 -7.500C-10 -6 -10.400 -5 -11 -3.800L-12.900 -.6C-13.300 .4 -12.700 1.100 -11.600 1.200L-10.700 1.300L-11.500 3.100C-11.700 3.900 -11.300 4.300 -10.700 4.500C-11.300 5 -11.400 5.900 -10.700 6.500C-10.200 7 -10.100 7.500 -10.200 8.300C-10.300 10.300 -8.500 11 -6.500 10.700L-2.500 9.800L-2.800 {9 + neck * .7}L-4.500 {9 + neck}H9L7.300 {9 + neck * .6}L8 2V-13C4 -18 -1 -18 -5 -16z", skin, width=.6)
    if wrap:
        out += path("M-10.500 -8C-13 -13 -9 -19 -3 -19.500C0 -23 8 -22.500 10.500 -18.500C15.500 -17 17 -10 13 -6C12 -2.500 8.500 -.5 6 -1.500C4.500 -4.500 1 -7.500 -4 -8.200C-6.500 -8.500 -9 -8.300 -10.500 -8z", cloth, width=.6)
        out += path("M-10 -10C-4 -12 4 -10.500 7.500 -3M-9 -14C-3 -16.500 6 -14.500 10.500 -5M-3 -19.500C4 -19.500 10 -16.500 12.500 -8M10.500 -18.500C9 -19 6 -19.500 3.500 -18.500M7 -21C6 -20.700 5 -20 4.500 -19", line=ink(cloth), width=.45)
    else:
        curls = [(-6.800, -13.500), (-4.500, -16.500), (-1, -18.500), (3, -18.800), (6.500, -17), (9, -14), (10.300, -10), (10.300, -5.500), (9, -1.500), (7, 2)]
        out += path("M-8.300 -11C-8 -17 -2 -20 3 -19.500C9.500 -18.500 12.500 -12 11 -5C10.500 -1 9 3 6.500 4.500C5.500 2 5.300 0 5.500 -2.500C3.500 -2 2.700 -3.500 2.500 -6C1 -9.500 -4 -11.500 -8.300 -11z", hair, width=.5) + "".join(circle(x, y, 1.900, hair, .3, "#4a4039") for x, y in curls)
        if cloth:
            out += path("M-9.700 -11.700C-4 -13.500 4 -12 10.500 -6.800L9.500 -3.800C4 -8.500 -3 -10 -10 -8.400z", cloth, width=.5)
    out += path("M3.500 -3.500C6 -4.800 7.500 -2.500 6.500 .3C5.900 2.200 4.500 3.500 3.500 2.200C3 1 3 -2 3.500 -3.500z", skin, width=.5) + path("M4.300 -2.300Q5.800 -2 4.700 .8", line=line, width=.4)
    out += path("M-9.500 -5.800Q-7 -7.300 -4 -6", line=hair, width=1) + path("M-9.200 -3.300Q-7 -4.900 -4.500 -3.200Q-6.800 -2.300 -9.200 -3.300z", WHITE, width=.4) + circle(-7.600, -3.500, .85, BLACK)
    out += path("M-11.500 1.200Q-9.800 1.400 -9.600 -.2M-10.700 4.500Q-9.300 4.900 -8 4.500M-10.500 8.300Q-9.500 7.500 -8.600 7.800", line=line, width=.5)
    if ear:
        out += path("M4 2.300A3.600 3.600 0 1 0 5 2.400z", line=BLACK, width=2.100) + path("M4 2.300A3.600 3.600 0 1 0 5 2.400z", line=ear, width=1.200)
    return out


def black_head(cloth=RED):
    """A head all in black, light lines inside it, a red ribbon around the hair. The same as profile()."""
    return profile(BLACK, BLACK, cloth, line="#aeb3bd").replace(f'fill="{BLACK}" stroke="{BLACK}" stroke-width="0.6"', f'fill="{BLACK}" stroke="#aeb3bd" stroke-width="0.6"')


def bishop(robe=PURPLE, lining=SILVER):
    """Saint Nicholas: a cope over purple, a mitre, his staff in one hand while the other blesses. 34 wide, 76 high."""
    out = robed(robe, lining, man=True, beard="#e9e9ea", nimbus=GOLD, hands="sides", trim=GOLD, hair="#e9e9ea")
    out += group(mitre(lining), 0, -61, .66) + group(crosier(lining), -13, -30, .5)
    return out + circle(-10, -28.500, 2, SKIN, .4, BLACK) + path("M10.500 -29L11 -36.500L12.300 -36.500L12.500 -31.500L13 -36L14.300 -35.500L13.500 -28.500z", SKIN, width=.4)


def saint_anthony(fill=SILVER):
    """In the habit of a friar, the Child on a book, a lily in his hand. All of one colour. 48 wide, 112 high."""
    line = "#4a5060"
    out = "".join(turned(path("M-.55 -10V-14.500H.55V-10z", fill, width=.25), a, 0, -90) for a in range(-126, 127, 12)) + circle(0, -90, 9.800, fill, .5, BLACK) + circle(0, -90, 8.300, "none", .35, line)
    # the habit, wide below, one knee forward; bare feet
    out += piece(fill, [(-5, 1), (-9, 4), (-8, 6.500), (-3, 6), (-.5, 3)], [(-.5, 3), (-5, 1)], width=.5) + piece(fill, [(6, 1), (9, 5), (13, 6), (13.500, 4), (10, 1)], [(10, 1), (6, 1)], width=.5) + path("M-8 5l.5 -1.500M-6.500 5.800l.4 -1.500M10.500 5l.8 -1.300M12 5.300l.5 -1.200", line=line, width=.35)
    out += piece(fill, [(-8, -73), (-10, -55), (-9.500, -45), (-13, -24), (-15, 1)], [(-15, 1), (-9, 3), (-4, 1), (2, 3), (8, 1), (13, 2.500), (16, 0)], [(16, 0), (14, -22), (10, -45), (10.500, -56), (8, -73)], [(8, -73), (0, -77), (-8, -73)], width=.7)
    out += strokes([(-7, -42), (-10, -22), (-11.500, 1)], [(-4, -42), (-6.500, -22), (-7, 1.500)], [(4, -42), (7, -30), (5, -18), (-1, -6), (-5, 1)], [(6.500, -42), (10, -26), (8, -12), (1, 2)], [(9, -40), (12.500, -20), (12, 1.500)], [(7, -13), (9, -6), (8, 1)], [(1, -42), (2, -32), (-1, -20), (-4, -12)], [(-3, -70), (-5, -58), (-4, -48)], [(-7, -66), (-8, -56), (-7, -47)], line=line, width=.5)
    # cord with knots
    out += path("M-9.800 -46.500C-4 -44.500 4 -44.500 10.200 -46.500V-44C4 -42 -4 -42 -9.800 -44z", fill, width=.5) + path("".join(f"M{x} -44.800l1 1.600" for x in range(-9, 10, 2)), line=line, width=.4)
    cord = "M-6 -43C-8 -34 -7.500 -20 -8.500 -8M-4.500 -43C-6 -36 -5.500 -26 -6 -18"
    out += path(cord, line=BLACK, width=1.700) + path(cord, line=fill if fill != SILVER else "#eceef2", width=.9) + "".join(circle(x, y, 1.200, fill, .4, BLACK) for x, y in ((-7.600, -32), (-7.800, -25), (-8.100, -17), (-5.700, -26)))
    # hood and shoulder cape
    out += piece(fill, [(-4, -79), (-10, -74), (-12.500, -66), (-9, -62), (0, -60), (9, -62), (12.500, -66), (10, -74), (4, -79)], [(4, -79), (2, -75), (0, -73.500), (-2, -75), (-4, -79)], width=.6) + strokes([(-4, -77), (-3, -72), (0, -69.500), (3, -72), (4, -77)], [(-9, -72), (-8, -66), (-4, -62)], [(9, -72), (8, -66), (4, -62)], line=line, width=.45)
    # left arm of his with the lily: a wide sleeve
    out += tube([(-16, -30), (-15, -48), (-15.500, -66), (-17, -84)], [1.200, 1.300, 1.200, .9], fill, .4)[0] + "".join(turned(blade(n, 1.500, fill), a, x, y) for x, y, a, n in ((-15, -45, 215, 8), (-15, -58, -35, 8), (-15.300, -64, 215, 8), (-15.500, -72, -40, 6)))
    for x, y, a, k in ((-17, -84, -8, 1.100), (-16.500, -76, 42, .9), (-16.800, -78, -58, .9)):
        out += turned(group(path("M0 0C-1.500 -2.500 -1.500 -5 -4 -8.500C-2.300 -8.500 -1.200 -7.500 -.7 -6.500L0 -9.500L.7 -6.500C1.200 -7.500 2.300 -8.500 4 -8.500C1.500 -5 1.500 -2.500 0 0z", fill, width=.4), 0, 0, k), a, x, y)
    out += piece(fill, [(-9.500, -72), (-15, -62), (-17.500, -52)], [(-17.500, -52), (-14, -45), (-9, -40)], [(-9, -40), (-8, -50), (-5.500, -60)], [(-5.500, -60), (-9.500, -72)], width=.6) + strokes([(-10, -66), (-13, -58), (-13.500, -50)], [(-8, -62), (-10, -54), (-10, -45)], line=line, width=.45)
    out += path("M-17.800 -51.500C-19 -53.500 -17 -56 -14.500 -55L-13 -52C-13.500 -49.500 -16.500 -49 -17.800 -51.500z", fill, width=.45) + path("M-17.500 -53h2.500M-17.600 -51.700h2.500", line=line, width=.3)
    # the other arm bears a book, the Child sits on it
    out += piece(fill, [(9.500, -72), (17, -64), (20.500, -55)], [(20.500, -55), (17, -47), (10, -41)], [(10, -41), (7, -48), (5, -54)], [(5, -54), (9.500, -72)], width=.6) + strokes([(12, -66), (16, -58), (15, -49)], [(9, -52), (13, -48), (14, -45)], line=line, width=.45)
    out += path("M2 -55L18.500 -58L20.500 -55.500L4 -52.200zM4 -52.200L20.500 -55.500V-53.700L4 -50.200zM2 -55L4 -52.200V-50.200L2 -53z", fill, width=.45) + path("M17 -56.500C19 -58.500 22 -57 21.500 -54.500C20.500 -52.500 17.500 -53 16.500 -54.500z", fill, width=.4)
    out += piece(fill, [(7.500, -70), (5.500, -63), (5.500, -57)], [(5.500, -57), (3, -53), (5, -51.500), (9, -56)], [(9, -56), (11, -52.500), (13, -53), (13.500, -58)], [(13.500, -58), (13, -66), (11, -70), (7.500, -70)], width=.5) + strokes([(9, -68), (8, -62), (9, -57)], [(11.500, -66), (11, -61), (12, -57)], line=line, width=.35)
    out += piece(fill, [(6.500, -67.500), (2, -68), (-1, -70.500)], [(-1, -70.500), (-1.500, -68.800), (2, -65.800), (6.300, -64.500)], [(6.300, -64.500), (6.500, -67.500)], width=.45)
    out += circle(8.500, -74.500, 3.900, fill, .5, BLACK) + path("M5 -75C5 -79.500 12.500 -80 12.300 -74.500C11 -76.500 8 -77.300 5 -75z", fill, width=.35) + path("M6.300 -74.500h1M8.800 -74.700h1M7 -72.300q.9 .7 1.800 -.1M7.800 -74l-.4 1", line=BLACK, width=.4)
    # face: a tonsure over a thin ring of hair
    out += path("M-4.700 -90C-4.900 -85.500 -3 -81.300 0 -80.300C3 -81.300 4.900 -85.500 4.700 -90C4.500 -96 -4.500 -96 -4.700 -90z", fill, width=.55) + path("M-5 -88C-6.500 -94 -3.500 -97.500 0 -97.500C3.500 -97.500 6.500 -94 5 -88L4.300 -90.500C2.500 -93 -2.500 -93 -4.300 -90.500z", "#c9cdd6", width=.4) + path("M-3 -95.500C-1.500 -94 1.500 -94 3 -95.500C2 -97.600 -2 -97.600 -3 -95.500z", fill, width=.35)
    out += path("".join(f"M{x} {y}l{dx} 2.300" for x, y, dx in ((-5, -91.500, .3), (-4, -94, .6), (-2.500, -93.900, .5), (-1, -93.700, .2), (1, -93.700, -.2), (2.500, -93.900, -.5), (4, -94, -.6), (5, -91.500, -.3))), line=line, width=.35)
    return out + path("M-3.300 -89.400Q-2.200 -90.200 -1 -89.500M3.300 -89.400Q2.200 -90.200 1 -89.500M-.2 -88.500L.5 -85.800L-.4 -85.500M-1.500 -83.700Q0 -83 1.500 -83.700", line=BLACK, width=.4) + circle(-2.100, -88.300, .5, BLACK) + circle(2.100, -88.300, .5, BLACK)


# ---------------------------------------------------------------- things of the islands, Guinea and the East

def ship_bell(fill=SILVER, rope_=GOLD):
    """A cast bell with a crown of two dolphins, its rope in loops below. 42 wide, 108 high."""
    line = ink(fill)
    out = path("M-3.500 -38C-7 -42 -3 -46 0 -48C3 -50 2.500 -53 0 -55M3.500 -38C7 -42 3 -46 0 -48C-3 -50 -2.500 -53 0 -55", line=BLACK, width=4.200) + path("M-3.500 -38C-7 -42 -3 -46 0 -48C3 -50 2.500 -53 0 -55M3.500 -38C7 -42 3 -46 0 -48C-3 -50 -2.500 -53 0 -55", line=fill, width=2.900) + circle(0, -56.500, 2.600, fill, .6, BLACK)
    out += path("M-9 -28C-9 -34 -5 -38 0 -38C5 -38 9 -34 9 -28z", fill, width=.6) + path("M-10 -28H10V-25H-10zM-9.500 -25H9.500C10 -14 11.500 -6 13.500 0H-13.500C-11.500 -6 -10 -14 -9.500 -25z", fill, width=.6)
    out += path("M-14 0H14L16 5H-16zM-16.500 5H16.500L19 12H-19zM-21 12H21V16H-21z", fill, width=.6)
    out += path("M-6 -28C-5.500 -33 -3 -36 0 -37.500M0 -28V-37.500M6 -28C5.500 -33 3 -36 0 -37.500M-9.500 -23H9.500M-13 -2H13M-15 3H15M-17 7.500H17", line=line, width=.45)
    out += path("M-1 -19C-4 -21 -7 -19 -6.500 -16C-6 -13.500 -3 -14 -3 -16M1 -19C4 -21 7 -19 6.500 -16C6 -13.500 3 -14 3 -16M0 -20V-9M-5 -10C-2.500 -8.500 2.500 -8.500 5 -10M-8 -6q2 -3 4 0q2 -3 4 0q2 -3 4 0q2 -3 4 0", line=line, width=.6)
    out += path("".join(f"M{x} 11.500q1.500 -3 3 0" for x in range(-18, 17, 3)), line=line, width=.45)
    out += path("M-2.500 16H2.500L3 22C2 25 -2 25 -3 22z", rope_, width=.55)
    d_ = "M0 24C-1 32 -6 38 -14 38C-23 37.500 -23 28 -14 28.500C-7 29 -3 36 0 42C2 48 -2 49 -2.500 44C-2.500 38 6 28.500 14 28.500C23 29 23 38 14 38C7 38 2 31 0 24"
    return out + path(d_, line=BLACK, width=2.400) + path(d_, line=rope_, width=1.500) + path(d_, line=ink(rope_), width=1.200, more=' stroke-dasharray=".5 1.100"')


def gem(fill=SILVER):
    """A cut stone from above: eight sides. 20 wide."""
    pts = lambda r, a0: [(r * math.cos(math.radians(a0 + 45 * i)), r * math.sin(math.radians(a0 + 45 * i))) for i in range(8)]
    big, small = pts(10, 22.500), pts(6.300, 0)
    poly = lambda p: "M" + "L".join(f"{f(x)} {f(y)}" for x, y in p) + "z"
    return path(poly(big), fill, width=.6) + path(poly(small) + "".join(f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}L{f(c[0])} {f(c[1])}" for a, b, c in zip(small, big, small[1:] + small[:1])), line=ink(fill), width=.4)


def mitre(fill=SILVER, trim=GOLD):
    """A bishop's hat from the front. 18 wide, 24 high."""
    out = path("M-7 12C-9.500 4 -9 -2 0 -12.500C9 -2 9.500 4 7 12C3 13.500 -3 13.500 -7 12z", fill, width=.65)
    return out + path("M-7.200 8.500Q0 10.500 7.200 8.500M-8 5.500Q0 7.500 8 5.500", line=ink(fill), width=.5) + path("M-1.200 -9H1.200V6.700H-1.200z", trim if trim != fill else fill, width=.4) + path("M-4.500 -1.500H4.500V.8H-4.500z", trim if trim != fill else fill, width=.4)


def wheel_of_knives(fill=SILVER, n=8, turn=8):
    """Saint Catherine's wheel: a rim with bent blades, spokes with knobs. 60 wide."""
    out = ""
    for i in range(n):
        out += turned(path("M-5 -20C-6 -25 -4.500 -30 1 -33.500C5 -35.500 8.500 -34 9.500 -33C5 -32.500 3.500 -27 3.500 -20z", fill, width=.6) + path("M-1 -21C-1 -26 1 -30 5 -32.500", line=ink(fill), width=.4), 360 / n * i + turn)
    ring_d = lambda r: f"M{-r} 0a{r} {r} 0 1 1 {2 * r} 0a{r} {r} 0 1 1 {-2 * r} 0z"
    out += path(ring_d(21.500) + "M-17 0a17 17 0 1 0 34 0a17 17 0 1 0 -34 0z", fill, width=.7)
    for i in range(8):
        out += turned(path("M-1.100 -5V-9L-2.600 -11L-1.100 -13V-17.200H1.100V-13L2.600 -11L1.100 -9V-5z", fill, width=.5), 45 * i)
    return out + circle(0, 0, 5.200, fill, .6, BLACK) + circle(0, 0, 2.200, ink(fill), .4, BLACK)


def mountain_of_fire(k=1):
    """A black mountain under a heap of dusted stones that burns. From the middle of a shield to its foot."""
    out = path("M-4 126V101C6 100 12 97 22 88C28 83 33 80 36 78H64C67 80 72 83 78 88C88 97 94 100 104 101V126z", BLACK, width=.6)
    cone = [(33, 85), (38, 74), (44, 62), (56, 62), (62, 74), (67, 85), (58, 84), (50, 86.500), (42, 84)]
    out += path("M" + "L".join(f"{x} {y}" for x, y in cone) + "z", BLACK, width=.6)
    r = random.Random(6)
    y = 63
    for row, high in enumerate((3.400, 3.900, 3.600, 4.300, 4, 3.800)):
        half, x = 5.300 + (y - 63) * .57, 0
        cuts = [-half]
        while cuts[-1] < half - 2.200:
            cuts.append(min(half, cuts[-1] + r.uniform(2.600, 4.800)))
        for a, b in zip(cuts, cuts[1:]):
            j = lambda k=.5: r.uniform(-k, k)
            out += path(f"M{f(50 + a + .5)} {f(y + 1.100 + j())}L{f(50 + a + (b - a) * .4)} {f(y + .4 + j(.3))}L{f(50 + b - .4 + j(.3))} {f(y + .9 + j())}L{f(50 + b - .2)} {f(y + high * .6)}L{f(50 + b - (b - a) * .3)} {f(y + high + j(.3))}L{f(50 + a + .7)} {f(y + high * .9 + j(.3))}z", SILVER, width=.2)
        y += high
    fire = "".join(turned(path("M-2.500 0C-5 -5 0 -8 -2.500 -15C3 -11 1.500 -7 3 -4C3.500 -2 3 -1 2.500 0z", RED, width=.5), a, x, 63, ) if not up else group(turned(path("M-2.500 0C-5 -5 0 -8 -2.500 -15C3 -11 1.500 -7 3 -4C3.500 -2 3 -1 2.500 0z", RED, width=.5), a), x, 63, 1.350) for x, a, up in ((43.500, -26, 0), (56.500, 22, 0), (45.500, -12, 1), (54.500, 12, 1), (50, 0, 1)))
    return out + fire + path("M43 64Q50 58 57 64z", RED, width=0)


def pot(fill=RED):
    """A round jar with a wide neck. 16 wide, 18 high."""
    return path("M-4 -8.500H4V-3.500C7.500 -2 8.500 1 8 4C7.500 7.500 4.500 9 0 9C-4.500 9 -7.500 7.500 -8 4C-8.500 1 -7.500 -2 -4 -3.500z", fill, width=.6) + path("M-4 -8.500Q0 -7 4 -8.500Q0 -10.500 -4 -8.500zM-4 -3.500Q0 -2.500 4 -3.500M-8 1.500Q0 4 8 1.500", line=ink(fill), width=.45)


def jug(fill=RED):
    """A water jar with a handle above and a spout. 18 wide, 24 high."""
    out = path("M-4.500 -4C-5.500 -12 5.500 -12 4.500 -4", line=BLACK, width=2.300) + path("M-4.500 -4C-5.500 -12 5.500 -12 4.500 -4", line=fill, width=1.300)
    out += path("M-5.500 -4L-9 -7.500L-7 -8.500L-3.500 -5zM5 -5L5.500 -9H8L7.500 -3z", fill, width=.5) + path("M-3 7H3L4.500 10.500H-4.500z", fill, width=.5)
    return out + circle(0, 1, 7.300, fill, .6, BLACK) + path("M-7.200 .5Q0 3 7.200 .5M-6.500 -2.500Q0 -.5 6.500 -2.500", line=ink(fill), width=.45)


def paddle_plough(blade_=GOLD, shaft=None):
    """The long wooden plough of the rice fields: a shaft that ends in a narrow spade. Upright, the spade below; 100 long."""
    shaft = shaft or blade_
    out = path("M-.8 -50H.8L1.300 28H-1.300z", shaft, width=.5) + path("M-1.500 26C-4.500 29 -4.800 42 -3.800 46C-2.500 50 2.500 50 3.800 46C4.800 42 4.500 29 1.500 26z", blade_, width=.6)
    return out + path("M-2.300 45C-3 40 -2.500 34 -.8 30M-1.600 12L1.600 14M-1.600 16L1.600 18M-1.600 20L1.600 22", line=ink(blade_), width=.5)


def musket(fill=GOLD):
    """An old gun, its mouth up, its butt below, the lock at the left. 100 long."""
    out = path("M-1.300 -50H1.300L2 14H-2z", fill, width=.5) + path("M-2.300 -34H2V-31H-2.300zM-2.500 -16H2.300V-13H-2.500zM-2.700 0H2.600V3H-2.700z", fill, width=.45) + path("M-.6 -50V-55H.6V-50", fill, width=.4)
    out += path("M-2.700 6H2.700C3 14 4 20 6.500 28L10.500 46L1 49.500C-1.500 38 -1.500 28 -2.700 20z", fill, width=.6) + path("M-2.700 9C-6 8 -7 5.500 -6 3C-4.500 4.500 -3.500 5 -2.700 5zM-2.500 16C-6 16.500 -6 22 -1.800 22.500", fill, width=.5)
    return out + path("M.5 -48V4M2.500 47.500L9.500 44.500M1 24C2 32 3 38 4.500 44", line=ink(fill), width=.4)


def fula_sword(blade_=SILVER, grip=GOLD):
    """A long, slightly bent blade, its point up and to the right, a plain grip. 10 wide, 80 high."""
    out = path("M-2.600 24C-3.500 4 -2.500 -24 4.500 -42C3.500 -24 2.500 4 2.200 24z", blade_, width=.6) + path("M.6 22C.5 2 1.300 -18 3.500 -34", line=ink(blade_), width=.4)
    return out + path("M-3 24H3V27H-3z", grip, width=.5) + path("M-2.200 27H2.200L2.600 39H-2.600z", grip, width=.55) + path("M-2.300 30H2.300M-2.400 33H2.400M-2.500 36H2.500", line=ink(grip), width=.45)


def rice_tuft(fill=GOLD, n=5):
    """A low plant with full ears above and long leaves below. 40 wide, 62 high."""
    out = ""
    for i in range(n):
        t = i - (n - 1) / 2
        out += tube([(t * .8, 0), (t * 1.300, -20), (t * 5, -38)], [1.500, 1.200, .9], fill, .35)[0]
    for s in (-1, 1):
        for x, y, w in ((15, -22, 2.600), (17, -10, 2.600), (10, -32, 2.200)):
            out += tube([(s * .5, -4 - abs(y) * .2), (s * x * .5, y - 5), (s * x, y + 6)], [1, w, .3], fill, .4)[0]
    for i in range(n):
        t = i - (n - 1) / 2
        out += turned(ear(fill, 0, 3, n=8), t * 15, t * 5, -37)
    return out


def cocoa(husk=GOLD, seeds=SILVER):
    """An open pod with its rows of seeds. 20 wide, 40 high."""
    out = path("M0 -20C2.500 -17.500 4 -16.500 5 -15C7 -13.500 7 -12 7.300 -10.500C9 -9 8.700 -7 8.700 -5.500C10 -4 9.800 -2 9.500 0C9.800 2 10 4 8.700 5.500C8.700 7 9 9 7.300 10.500C7 12 7 13.500 5 15C4 16.500 2.500 17.500 0 20C-2.500 17.500 -4 16.500 -5 15C-7 13.500 -7 12 -7.300 10.500C-9 9 -8.700 7 -8.700 5.500C-10 4 -9.800 2 -9.500 0C-9.800 -2 -10 -4 -8.700 -5.500C-8.700 -7 -9 -9 -7.300 -10.500C-7 -12 -7 -13.500 -5 -15C-4 -16.500 -2.500 -17.500 0 -20z", husk, width=.6)
    out += path("M0 -17C5 -10 5.500 8 0 17C-5.500 8 -5 -10 0 -17z", "#5a3410", width=.5) + path("M-6 -10C-7.500 -4 -7.500 4 -6 10M6 -10C7.500 -4 7.500 4 6 10", line=ink(husk), width=.45)
    for i in range(9):
        y = -13 + i * 3.250
        w = 3.900 * math.sqrt(max(0, 1 - (y / 17) ** 2))
        out += "".join(turned(path("M-1.700 0C-1.700 -1.600 1.700 -1.600 1.700 0C1.700 1.600 -1.700 1.600 -1.700 0z", seeds, width=.4), 18 * s, s * w * .48, y + (.8 if s > 0 else 0)) for s in (-1, 1))
    return out


def sandal_tree(fill=SILVER, leaf=BLACK):
    """A white tree with a slender stem, boughs that bend like an S, and dark leaves that stand apart. 96 wide, 112 high."""
    parts, leaves = [limb([(0, 2), (-.3, -28), (0, -56), (0, -88)], [6, 4.200, 4.400, 1.700])], []
    boughs = (([(0, -52), (6, -66), (16, -71), (29, -67), (45, -74)], 3.600), ([(19, -70.500), (30, -79), (38, -80), (45, -90)], 1.900), ([(0, -66), (5, -79), (15, -85), (27, -98)], 3), ([(24, -68.500), (32, -61), (44, -58)], 1.500))
    for pts, w in boughs:
        for s in (-1, 1):
            p = [(s * x, y) for x, y in pts]
            parts.append(limb(p, [w * (1 - .8 * i / (len(p) - 1)) for i in range(len(p))]))
            q, far = fig.soft(p, 8), 0
            whole = sum(math.dist(a, b) for a, b in zip(q, q[1:]))
            at = 20 if w > 2.500 else 7
            for a, b in zip(q, q[1:]):
                far += math.dist(a, b)
                if far >= at and far < whole - 3:
                    t = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                    leaves += [(*b, t + 50), (*b, t - 50)]
                    at += 6.300
            leaves.append((*q[-1], math.degrees(math.atan2(q[-1][1] - q[-2][1], q[-1][0] - q[-2][0]))))
    leaves += [(0, -88, -90), (0, -86, -42), (0, -86, -138), (0, -79, -38), (0, -79, -142)]
    for pts, w in (([(0, -8), (4, 1), (11, 4), (18, 3), (20, 8)], 5), ([(0, -6), (2.500, 4), (8, 9), (12, 14)], 4)):
        parts += [limb([(s * x, y) for x, y in pts], [w * (1 - .85 * i / (len(pts) - 1)) for i in range(len(pts))]) for s in (-1, 1)]
    parts.append(limb([(0, -4), (.4, 6), (0, 15)], [4, 2.400, .5]))
    out = fused(parts, fill, .8) + strokes([(-1, -4), (-1.200, -26), (-.8, -46)], [(1, -14), (.8, -34), (1.200, -50)], line=ink(fill), width=.35)
    done = []
    for x, y, a in leaves:  # none over another
        u, v = x + 4 * math.cos(math.radians(a)), y + 4 * math.sin(math.radians(a))
        if all(math.hypot(u - p, v - q) > 4 for p, q in done):
            done.append((u, v))
            out += turned(path("M0 0C1.800 -2.500 5 -2.800 8 0C5 2.800 1.800 2.500 0 0z", leaf, "#8d919c", .25) + path("M.6 0H6.500", line="#8d919c", width=.25), a, x, y)
    return out


def trophy(tie=BLUE):
    """Four halberds and a spear with a sleeve, spread like a fan and bound with a ribbon. 44 wide, 54 high."""
    out = ""
    for a in (-46, 46, -23, 23):
        s = 1 if a > 0 else -1
        out += turned(path("M-.6 -16H.6V26H-.6z", GOLD, width=.35) + path("M0 -31L1.700 -23L.9 -16H-.9L-1.700 -23z", SILVER, width=.4) + group(path("M.8 -21C3 -21 5 -23 7 -25C8.500 -21 8 -15 4.500 -12C4 -14.500 2.500 -16 .8 -16zM-.8 -20.500L-5 -22L-3.500 -18.500L-.8 -17z", SILVER, width=.4), 0, 0, s, 1), a)
    out += path("M-.7 -16H.7V28H-.7z", GOLD, width=.35) + path("M0 -34L2 -26L1.200 -21H-1.200L-2 -26z", SILVER, width=.4) + path("M-1.800 -21H1.800L2.300 -9H-2.300z", tie, width=.45) + path("M-1.900 -19H1.900M-2.100 -13H2.100", line=GOLD, width=.8)
    return out + group(bow(tie, 1.700), 0, 2)


def long_cob(fill=GOLD, leaf=GREEN):
    """An ear of maize over long leaves that spread and hang. 52 wide, 52 high."""
    out = ""
    for s in (-1, 1):
        for p, w in (([(0, 12), (s * 7, 4), (s * 12, -5), (s * 14, -10)], [2.600, 4.800, 3, .4]), ([(0, 13), (s * 10, 6), (s * 19, 0), (s * 25, -7)], [2.600, 5, 4, .4]), ([(0, 15), (s * 9, 9), (s * 19, 9), (s * 25, 15)], [2.400, 4.600, 4, .4]), ([(0, 16), (s * 7, 14), (s * 13, 17), (s * 16, 23)], [2, 4, 3, .4])):
            out += tube(p, w, leaf, .5)[0] + path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in fig.soft(p, 5)[3:-3]), line=light(leaf), width=.4)
    out += path("M0 26L-3 20.500L-1 13H1L3 20.500z", leaf, width=.45) + path("M0 -25C4.500 -22 5.500 -14 5.200 -4L4 12H-4L-5.200 -4C-5.500 -14 -4.500 -22 0 -25z", fill, width=.55)
    grains = "".join(f"M{f(-5 * min(1, (y + 26) / 6))} {y}Q0 {y + 1.300} {f(5 * min(1, (y + 26) / 6))} {y}" for y in range(-22, 11, 3))
    return out + path(grains + "M0 -24.500V12M-2.600 -22C-2.900 -10 -2.700 0 -2.100 12M2.600 -22C2.900 -10 2.700 0 2.100 12", line=ink(fill), width=.4)


def big_fish(fill=SILVER, fin=BLACK):
    """A round scaly fish that stands on its tail, black fins around it, its mouth to the right. 36 wide, 70 high."""
    out = path("M-2 -30C2 -36 9 -34 11 -29L4 -26zM-10 -26C-17 -22 -20 -12 -18 -2C-17 6 -15 12 -13 15L-8 8C-12 0 -12 -14 -7 -22zM13 0C18 4 18 11 15 15L9 9zM-6 18C-14 18 -19 24 -18 32C-10 30 -6 27 -3 22zM2 20C-2 28 0 35 5 39C10 34 11 27 9 20zM8 17C14 16 20 19 20 25C14 27 9 25 6 21z", fin, "#d8dbe0", .5)
    out += "".join(path(d_, line=SILVER, width=.9) for d_ in ("M-18 -12L-12.500 -11M-18.500 -4L-12 -4M-17 4L-10.500 2.500M-14.500 11L-9 7M-14 25L-7 21M-15.500 29L-6 23M2 34L4 24M6.500 34L6.500 24M17 22L9 19.500M16.500 9L11.500 7",))
    out += piece(fill, [(4, -31), (-5, -28), (-12, -14), (-12, 0), (-8, 11), (-3, 20)], [(-3, 20), (2, 22), (7, 20)], [(7, 20), (12, 10), (14, -2), (12, -14), (9, -21)], [(9, -21), (12.500, -22), (12, -25), (9, -26)], [(9, -26), (8, -30), (4, -31)], width=.8)
    net_ = "".join(f"M{f(-11.500 + max(0, -y - 8) * .3)} {y}L{f(12.500)} {y + 13}M{f(12.500)} {y}L{f(-11 + max(0, y - 6) * .6)} {y + 13}" for y in range(-12, 8, 5))
    out += path(net_, line=ink(fill), width=.55) + path("M-9.500 -17Q0 -11 11 -18", line=BLACK, width=.8) + circle(1.500, -23.500, 3, WHITE, .7, BLACK) + circle(1.700, -23.500, 1.500, BLACK)
    return out + path("M3 -11C6 -9 6 -3 4 1C1 -2 0 -7 3 -11z", fin, SILVER, .5)


# ---------------------------------------------------------------- Mozambique: ships

def carrack(fill=BLACK, sail=RED, trim=SILVER, rope=BLACK, flag="", yards=None, streamers=None):
    """A great ship to the left, its square sails full, a slanting one behind, high castles at both ends. 84 wide, 82 high."""
    yards = yards or rope
    out = path("M-20 -10V-48M4 -10V-76M29 -14V-56M-34 -14L-44 -26M36 -17L45 -26", line=BLACK, width=1.900) + path("M-20 -10V-48M4 -10V-76M29 -14V-56M-34 -14L-44 -26M36 -17L45 -26", line=yards, width=1.100)
    out += path("M4 -72L-40 -22M4 -72L26 -40M-20 -46L-34 -14M7 -44L20 -12M3 -44L10 -9M29 -54L36 -18", line=rope, width=.5)
    out += piece(sail, [(-5, -61), (13, -61)], [(13, -61), (16, -54), (22, -46)], [(22, -46), (4, -52), (-12, -46)], [(-12, -46), (-6, -53), (-5, -61)], width=.6)
    out += path("M-1 -53H9L7 -47H1z", yards, width=.6)
    out += piece(sail, [(-29, -37), (-6, -37)], [(-6, -37), (-10, -24), (-4, -13)], [(-4, -13), (-15, -22), (-30, -19)], [(-30, -19), (-33, -28), (-29, -37)], width=.6)
    out += piece(sail, [(-11, -44.500), (21, -44.500)], [(21, -44.500), (15, -30), (21, -14)], [(21, -14), (6, -21), (-7, -17), (0, -10)], [(0, -10), (-12, -20), (-13, -34), (-11, -44.500)], width=.65)
    out += piece(sail, [(39, -60), (35, -44), (38, -28)], [(38, -28), (28, -24), (15, -13)], [(15, -13), (28, -36), (39, -60)], width=.6)
    bars_ = "M-31 -37.500H-4M-13 -45H23M-7 -61.500H15M41 -62L13 -11"
    out += path(bars_, line=BLACK, width=1.800) + path(bars_, line=yards, width=1)
    out += piece(fill, [(-36, -14), (-20, -13)], [(-20, -13), (-19, -8), (-10, -5), (8, -5), (20, -10), (29, -18), (37, -20)], [(37, -20), (34, -9), (33, 4)], [(33, 4), (10, 5), (-24, 5)], [(-24, 5), (-29, -2), (-31, -8), (-36, -10)], [(-36, -10), (-36, -14)], width=.8)
    out += path("M-35 -9.500H-19L-17 -5.500C-8 -2 10 -2 19 -6C26 -9.500 30 -14 36 -16.500M-30 -6L-24 3M33.500 -10L27 -8.500V-1.500L33 -2.500", line=trim, width=1.200)
    out += "".join(path(f"M{x} -12.500v2.500", line=trim, width=.8) for x in (-33, -30, -27, -24)) + "".join(path(f"M{x} {y}v3", line=trim, width=.9) for x, y in ((28, -14), (31, -15.500)))
    if flag:
        out += path("M4 -77H-6V-68H4z", flag, width=.5) + "".join(circle(-1 + a, -72.500 + b, .9, WHITE) for a, b in ((0, 0), (-2.500, -2.500), (2.500, -2.500), (-2.500, 2.500), (2.500, 2.500)))
    if streamers:
        for x, y in ((-20, -48), (4, -76), (29, -56)):
            out += path(f"M{x} {y}C{x - 4} {y - 5} {x - 7} {y + 2} {x - 11} {y - 2}L{x - 14} {y + 3}C{x - 9} {y + 4} {x - 5} {y} {x} {y + 4.500}z", streamers, width=.45)
    return out


def bare_ship(fill=GOLD, streamer=SILVER):
    """An old ship with a high poop, its sails tied up to the yards, shrouds with steps, silver streamers on three masts. 92 wide, 92 high."""
    line, out = ink(fill), ""
    deck = lambda x: -3
    # ropes from the tops of the masts to the sides and to the bow
    out += path("M-16 -54L-45 -22M-16 -54L-34 -9M9 -60L-16 -32M9 -60L-6 -4M9 -60L26 -12M30 -50L9 -36M30 -50L18 -5M30 -50L46 -21M-16 -54L2 -4M-30 -29L-38 -13M3 -29L-20 -6M22 -30L30 -14", line=fill, width=.7)
    for x, w, h, foot in ((-16, 5.500, 44, 0), (9, 5.500, 49, 2)):
        rungs = "".join(f"M{f(x - w * (1 - .75 * i / 11))} {f(foot - h * i / 11)}H{f(x + w * (1 - .75 * i / 11))}" for i in range(1, 11))
        out += path(f"M{x - w} {foot}L{x - w * .25} {foot - h}M{x + w} {foot}L{x + w * .25} {foot - h}M{x - w * .5} {foot}L{x} {foot - h}M{x + w * .5} {foot}L{x} {foot - h}" + rungs, line=fill, width=.65)
    masts = "M-16 2V-62M9 4V-68M30 -14V-60M-36 -10L-49 -29M37 -18L49 -32"
    out += path(masts, line=BLACK, width=2.700) + path(masts, line=fill, width=1.700)
    for x, y, w in ((-16, -28, 17), (-16, -45, 11), (9, -29, 14), (9, -46, 12)):  # yards with a tied sail
        out += path(f"M{x - w} {y - 1.400}H{x + w}V{y + .6}" + "".join(f"q{-w / 5} 3.800 {-w * 2 / 5} 0" for _ in range(5)) + "z", fill, width=.5) + path(f"M{x - w} {y + .6}H{x + w}", line=line, width=.4)
        out += circle(x - w, y - .4, .9, fill, .4, BLACK) + circle(x + w, y - .4, .9, fill, .4, BLACK)
    out += path("M48 -60L13 -13L15 -11.500L19 -14.500Q22.500 -17 22.500 -21.500Q28 -23.500 28.500 -29Q34 -31 34.500 -36.500Q40 -39 40.500 -45Q46 -48 49.500 -58.500z", fill, width=.55) + path("M49 -59.500L15 -12", line=line, width=.5)
    out += "".join(path(f"M{x - 3.800} {y}H{x + 3.800}L{x + 2.300} {y + 5}H{x - 2.300}z", fill, width=.55) + path(f"M{x - 3} {y + 1.700}H{x + 3}M{x - 1.500} {y}V{y + 5}M{x + 1.500} {y}V{y + 5}", line=line, width=.35) for x, y in ((-16, -41), (9, -42)))
    # hull: a bow with a beak, a deep belly, a poop with windows
    out += piece(fill, [(-47, -16), (-38, -14), (-31, -13)], [(-31, -13), (-28, -3), (-20, 4), (-6, 6.500), (8, 4), (17, -4), (20, -15)], [(20, -15), (21, -24), (30, -23), (42, -25)], [(42, -25), (42.500, -16), (40, -12)], [(40, -12), (36, 2), (26, 14), (10, 21), (-6, 22.500), (-22, 18), (-32, 8), (-38, -4)], [(-38, -4), (-42, -9), (-47, -16)], width=.85)
    out += strokes([(-34, -8), (-29, 4), (-18, 11.500), (-4, 13), (12, 10), (23, 1), (28, -11)], [(-36, -4), (-30, 9), (-18, 16), (-4, 18), (12, 15), (26, 6), (33, -10)], line=line, width=.6) + path("M20.500 -15H41M21 -12.500H40M20.500 -21.800H42", line=line, width=.6)
    out += "".join(path(f"M{x} -15.300V-19a1.500 1.500 0 0 1 3 0V-15.300z", "#3d2a00", width=.35) for x in (23, 27.500, 32, 36.500)) + "".join(circle(x, y, .95, "#3d2a00", 0) for x, y in ((-41, -12.500), (-37.500, -11.500), (-34, -10.500)))
    for x, y, s in ((-16, -62, 1), (9, -68, 1), (30, -60, 1)):  # streamers that split into two tails
        out += path(f"M{x} {y}C{x - 4} {y - 3.500} {x - 6} {y + 3} {x - 11} {y}C{x - 15} {y - 2.500} {x - 17} {y + 2} {x - 24} {y - 2}C{x - 20} {y + 1.500} {x - 17} {y + 3} {x - 14} {y + 3}C{x - 17} {y + 4.500} {x - 20} {y + 4} {x - 22} {y + 7}C{x - 17} {y + 6} {x - 14} {y + 6.500} {x - 10} {y + 4.500}C{x - 5} {y + 7} {x - 3} {y + 1.500} {x} {y + 5}z", streamer, width=.45) + circle(x, y - .8, 1.100, fill, .4, BLACK)
    return out


def dhow(fill=GOLD, sail=SILVER):
    """A boat of the coast with one great slanting sail, to the left. 74 wide, 76 high."""
    out = path("M-1.300 -4V-64H1.300V-4z", fill, width=.5) + circle(0, -65, 1.500, fill, .4, BLACK)
    out += path("M1.500 -63C7 -66 9 -57 13 -61C17 -65 21 -66 22 -64C17 -63 16 -57 11 -56C8 -55 6 -58 1.500 -57z", sail, width=.45) + path("M37 -63C40 -59 37 -54 40 -50C42 -47 41 -45 42 -42C38 -45 37 -48 37.500 -52C36.500 -56 35 -60 37 -63z", sail, width=.45)
    out += piece(sail, [(37, -67), (26, -48), (22, -26), (28, -8)], [(28, -8), (0, -11), (-28, -11)], [(-28, -11), (0, -42), (37, -67)], width=.7)
    out += "".join(path(f"M{x0} -10.700C{x0 + 1} {y * .55} {x1 - 5} {y * .8} {x1} {y}", line=ink(sail), width=.45) for x0, x1, y in ((-20, -12, -29), (-13, -3, -38.500), (-6, 5, -45.500), (1, 13, -51.500), (8, 20, -56), (15, 26, -60), (22, 31, -63.500)))
    out += path("M-31 -8L38 -69", line=BLACK, width=2.200) + path("M-31 -8L38 -69", line=fill, width=1.300)
    out += piece(fill, [(-33, -10), (-20, -5), (0, -4), (22, -5), (35, -9)], [(35, -9), (33, 0), (29, 6)], [(29, 6), (0, 8), (-25, 6)], [(-25, 6), (-30, -1), (-33, -10)], width=.8) + path("M35 -11L39 -12L38 2L33 4z", fill, width=.5)
    return out + path("M-31 -5C-15 0 15 0 34 -4M-28 0C-12 4 14 4 32 1", line=ink(fill), width=.55)


# ---------------------------------------------------------------- Mozambique: animals

def giraffe(fill=SILVER, spots_=RED, eye=GOLD):
    """The head and neck, to the left. 30 wide, 48 high."""
    out = path("M3 -21C9 -22 14 -16 14 -6L15 20H-1C0 9 -1 0 -3 -7z", fill, width=.6) + path("M5 -21C12 -22 17 -15 17 -5L18 20H15L14 -5C14 -14 10 -20 5 -21z", fill, width=.5)
    out += path("".join(f"M{f(x)} {f(y)}l3.200 -1" for x, y in ((8, -19), (10.500, -17), (12.300, -14), (13.300, -11), (13.900, -8), (14.100, -5), (14.200, -2), (14.400, 1), (14.500, 4), (14.700, 7), (14.800, 10), (14.900, 13), (15, 16))), line=BLACK, width=.4)
    for a, b in ((4, -16), (9, -12), (1.500, -9), (7, -4), (1.500, 0), (10.500, 3), (4.500, 7), (1.500, 14), (9.500, 12), (6.500, 18)):
        out += path(f"M{a - 2.300} {b - 1}L{a - .5} {b - 2.700}L{a + 2.200} {b - 1.600}L{a + 1.900} {b + 1.500}L{a - .8} {b + 2.400}z", spots_, width=.3)
    out += path("M4.500 -21L7 -25.500L10.500 -24C10.500 -21 8 -19 5.500 -18.500z", fill, width=.5) + tube([(1, -21), (.5, -25)], [2, 1.700], fill, .4)[0] + circle(.4, -26, 1.600, fill, .45, BLACK)
    out += path("M5 -20C3 -23 -1 -23 -3.500 -21C-7 -17.500 -11 -14 -13.500 -10.500C-15 -8 -13.500 -5.500 -11 -6C-7 -7.500 -4 -8 0 -8C4 -9 6.500 -15 5 -20z", fill, width=.6)
    return out + path("M-13.500 -7.500Q-11 -7.200 -9.500 -8.500M-12 -11q1 .3 1.200 1.200", line=BLACK, width=.5) + path("M-2 -21.500l2 3.500l-3 1zM1.500 -15l2.500 1l-1 3z", spots_, width=.2) + circle(-3.500, -17, 1.300, eye, .4, BLACK) + circle(-3.600, -17, .6, BLACK)


def ostrich(fill=SILVER, bill=GOLD):
    """It runs to the left. 48 wide, 46 high."""
    line = ink(fill)
    out = fused([limb([(4, 5), (-2, 9), (-10, 14)], [6, 3, 2]), limb([(-10, 14), (-13, 18), (-14, 21)], [2, 1.800, 1.500]), limb([(-13.500, 20), (-17, 19)], [1.800, .8]), limb([(-14, 21), (-16, 22.500)], [1.600, .6])], bill, .5)
    out += fused([limb([(7, 5), (13, 8), (19, 13)], [6, 3, 2]), limb([(19, 13), (22, 16), (24, 21)], [2, 1.800, 1.500]), limb([(24, 21), (20, 22.500)], [1.800, .7]), limb([(24, 20), (26, 22.500)], [1.300, .6])], bill, .5)
    out += path("M12 -7C16 -10 22 -11 26 -9C24 -7.500 25 -6.500 27 -6C24 -5 25 -3 26.500 -2C22 -1 24 1 24 3C19 3 14 2 11 -1z", fill, width=.55)
    out += tube([(-1, 2), (-9, -1), (-10, -8), (-3, -14), (-3, -20)], [9, 4, 2.700, 2.500, 2.600], fill, .55)[0]
    out += path("M-6 0C-5 -6 1 -8.500 7 -8.500C13 -9 18 -5 17.500 -1C17 4 11 8 4 8C-2 8 -7 5 -6 0z", fill, width=.6) + path("M1 -4C4 -7 11 -7 15 -3C18 0 19 4 17 5C15 5 14 4 13 5C11.500 6 10 4.500 9 5C6.500 5 2 1 1 -4z", fill, width=.5) + path("M5 -3C9 -2 13 1 15 4M4 -5C10 -5 15 -2 17 2M14 -7Q19 -8 23 -7.500M15 -4Q20 -4.500 24 -4M-3 3q2 3 5 3.500", line=line, width=.45)
    out += path("M-1.500 -20C-1.500 -23 -5 -23.500 -7 -21.800L-12 -20L-7 -18.500C-4 -17.500 -1.500 -18 -1.500 -20z", fill, width=.5) + path("M-6.800 -21.900L-12.500 -20L-6.800 -18.600z", bill, width=.4)
    return out + circle(-5, -20.700, .7, BLACK)


def buffalo_face(fill=GOLD, horn=None):
    """The head from the front: horns that meet in a heavy boss, bend down and hook up. 48 wide, 44 high."""
    line, horn = light(fill) if fill == BLACK else ink(fill), horn or fill
    out = "".join(path(f"M{s * 8} -7C{s * 13} -8 {s * 17} -7.500 {s * 21} -5.500C{s * 18} -5 {s * 19} -3.500 {s * 17} -3C{s * 16} -1.500 {s * 14} -2 {s * 12} -1.500L{s * 8} -2.500z", fill, width=.5) for s in (-1, 1))
    out += path("M-9 -9C-10 -2 -7.500 6 -6.500 13C-6.500 18 -8 22 -5 25C-2 27 2 27 5 25C8 22 6.500 18 6.500 13C7.500 6 10 -2 9 -9z", fill, width=.65)
    for s in (-1, 1):
        out += path(f"M0 -7C{s * 5} -5 {s * 11} -5.500 {s * 16} -7.500C{s * 23} -10 {s * 25} -17 {s * 20.500} -23.500C{s * 20.800} -19 {s * 19.500} -15.500 {s * 14.500} -16C{s * 10} -19.500 {s * 4} -21 0 -20.500z", horn, width=.65) + path(f"M{s * 5} -17.500Q{s * 11} -16.500 {s * 14.500} -13M{s * 4} -10.500Q{s * 12} -9.500 {s * 18} -12.500", line=line, width=.5)
        out += path(f"M{s * 2.800} -.5Q{s * 5} -2.500 {s * 7} -.5Q{s * 5} 1.200 {s * 2.800} -.5z", WHITE if fill != GOLD else fill, line, .5) + circle(s * 4.900, -.6, .8, BLACK) + path(f"M{s * 2.200} 6Q{s * 3.500} 12 {s * 4.800} 17", line=line, width=.6) + path(f"M{s * 4.600} 19.500Q{s * 2.500} 17 {s * 1.800} 20Q{s * 3.200} 21.300 {s * 4.600} 19.500z", line, line, .3)
    return out + path("M-4.500 23Q0 21.200 4.500 23M-5 -3Q-2 -6 0 -3.500Q2 -6 5 -3", line=line, width=.55)


def curved_fish(fill=GOLD, mouth=RED, eye=RED, up=True):
    """A smooth fish bent like an S, its tail above, its head at the lower left. 40 wide, 58 high."""
    out = path("M2 -22C-1 -26 -4 -28 -9 -27.500C-6 -31 2 -30 5 -27C7 -24 6 -21 4 -19zM4 -22C8 -27 14 -25 15 -19C15 -16 14 -14 13 -13C12 -17 9 -19.500 5 -19z", fill, width=.55)
    out += path("M10 0L18 -9L16 3zM15 10L23 17L12 21zM5 1L-7 3L7 10zM5 12L3 6L11 11z", fill, width=.5)
    out += tube([(4, -22), (0, -13), (2, -5), (10, 2), (13, 12), (6, 21), (-5, 23), (-14, 20)], [3, 6.500, 10, 12.500, 13, 12, 10, 3], fill, .65)[0]
    out += path("M-16 19L-8 20.500L-17 23.500z", mouth, width=.45) + path("M0 16.500Q3.500 21 1 27M4 -14Q3 -8 7 -3Q15 4 13.500 15", line=light(fill), width=.6)
    return out + circle(-4.500, 19.700, 1.900, eye, .5, BLACK) + circle(-4.500, 19.700, .7, BLACK)


def head_of_lion(fill=GOLD, tongue=RED):
    """Torn off at the neck, to the left, the mane in long locks. 34 wide, 46 high."""
    line = ink(fill)
    out = path("M-2 -18C3 -22 11 -19 12 -14C17 -12 16 -7 14.500 -5C19 -2 18 3 15.500 5C20 9 18 14 15.500 15C19 19 20 24 21 28C16 28 12 26 10 23C9 25 8 28 4 29C4 26 3 24 2 22C0 24 -3 24 -6 23C-3 21 -3 19 -4 17C-7 17 -8 14 -8 11L-5 8L-7 3z", fill, width=.7)
    out += path("M-2 -18C-7 -18 -10 -15 -10.500 -12C-13.500 -11.500 -16 -9 -15.500 -6C-15 -4 -12 -4 -9 -4L-11 -1C-9 0 -7 -1 -5.500 -2L-8 3L-13.500 2C-14.500 5 -10 8 -6 7C0 6 3 1 3 -4C3.500 -10 2 -17 -2 -18z", fill, width=.65) + path("M-8.500 -.6C-12 -.5 -15 1.500 -16 5C-13 5.500 -10 4 -7.500 2z", tongue, width=.45)
    out += path("M1 -17L3 -22L7 -19L4.500 -14.500z", fill, width=.55) + path("M-6 1.500l-1 -2.500M-10.500 2.200l.6 -1.700", line=WHITE, width=.8)
    out += strokes([(5, -13), (9, -9), (9, -3)], [(6, -5), (10, 0), (10, 7)], [(3, 2), (7, 8), (6, 15)], [(9, 8), (12, 14), (14, 22)], [(-2, 8), (1, 13), (0, 20)], [(3, 11), (5, 18), (6, 25)], [(11, -14), (13, -10), (12, -6)], [(12, -2), (14, 3), (12, 9)], [(-5, 10), (-3, 13), (-4, 16)], line=line, width=.6)
    return out + path("M-9 -11.500Q-6.500 -14 -3 -12M-13 -8.500Q-10 -8 -8 -10", line=line, width=.8) + circle(-6.300, -10.300, 1.100, BLACK) + path("M-15.300 -7.500q1.700 .3 2.300 -1.300", line=line, width=.7)


# ---------------------------------------------------------------- Mozambique: plants

def husk(fill=GOLD):
    """A whole coconut, smooth, with a small notch at each end. 24 wide, 30 high."""
    return path("M-2 -14.500Q0 -13 2 -14.500C8.500 -14.500 12 -8 12 0C12 8 8.500 14.500 2 14.500Q0 13 -2 14.500C-8.500 14.500 -12 8 -12 0C-12 -8 -8.500 -14.500 -2 -14.500z", fill, width=.65)


def groundnut(fill=RED):
    """12 wide, 22 high."""
    return path("M0 -11C4.500 -11 6 -7.500 4.500 -4C3.500 -1.500 4 0 5 2C7.500 7 4.500 11 0 11C-4.500 11 -7.500 7 -5 2C-4 0 -3.500 -1.500 -4.500 -4C-6 -7.500 -4.500 -11 0 -11z", fill, width=.6) + path("M-2 -8V-4M2 -8V-4M-2.500 3V8M0 2V9M2.500 3V8M-3 -2H3", line=light(fill), width=.4)


def potato_plant(fill=SILVER, fruit=GOLD):
    """Torn from the ground: leafy stalks above, roots with tubers below. 86 wide, 52 high."""
    parts, leaves = [limb([(0, 4), (0, -22)], [2.400, 1])], [(0, -22, -90)]
    for pts in ([(0, -2), (12, -12), (26, -19), (41, -22)], [(0, -4), (8, -14), (15, -22), (18, -29)], [(0, 2), (14, -4), (22, -7), (28, -13)]):
        for s in (-1, 1):
            p = [(s * x, y) for x, y in pts]
            parts.append(limb(p, [2, 1.500, 1, .5]))
            q = fig.soft(p, 5)
            for i in range(3, len(q) - 1, 2):
                a = math.degrees(math.atan2(q[i + 1][1] - q[i][1], q[i + 1][0] - q[i][0]))
                leaves += [(*q[i], a + 48), (*q[i], a - 48)]
            leaves.append((*q[-1], a))
    leaves += [(0, y, a) for y in (-10, -15) for a in (-35, -145)]
    tubers = []
    for pts in ([(0, 3), (10, 5), (20, 3), (30, 0)], [(0, 3), (8, 10), (18, 12), (26, 9)], [(0, 4), (5, 13), (13, 19), (20, 19)], [(0, 4), (1, 13), (0, 22)]):
        for s in (-1, 1) if pts[-1][0] else (1,):
            parts.append(limb([(s * x, y) for x, y in pts], [1.900, 1.300, .9, .4][:len(pts)] if len(pts) == 4 else [1.900, 1.200, .5]))
            tubers.append((s * pts[-1][0], pts[-1][1]))
            tubers += [(s * pts[1][0] * .95, pts[1][1] + 3)] if len(pts) == 4 and pts[1][1] == 13 else []
    out = fused(parts, fill, .6) + "".join(turned(blade(6, 2, fill), a, x, y) for x, y, a in leaves)
    return out + "".join(path(f"M{f(x - 2.300)} {f(y)}C{f(x - 2.300)} {f(y - 3.300)} {f(x + 2.500)} {f(y - 3)} {f(x + 2.300)} {f(y + .3)}C{f(x + 2.200)} {f(y + 3.200)} {f(x - 2.300)} {f(y + 3)} {f(x - 2.300)} {f(y)}z", fruit, width=.5) for x, y in tubers)


def banana_tree(fill=GREEN, fruit=GOLD):
    """Broad torn leaves on a soft stem, a hanging bunch with its flower at the right. 72 wide, 70 high."""
    line = light(fill)
    out = fused([limb([(0, -6), (s * x, -2), (s * w, y)], [5, 3, .7]) for s in (-1, 1) for x, w, y in ((8, 17, 0), (5, 11, 3))] + [limb([(0, 0), (0, -20), (1, -40)], [7, 5.500, 4.500])], fill, .7)
    out += tube([(2, -38), (11, -36), (13, -28)], [2.400, 2, 1.600], fill, .5)[0]
    for i, (pts, w) in enumerate(((((0, -36), (-13, -48), (-27, -45), (-35, -29)), 8), (((0, -38), (13, -50), (28, -47), (35, -31)), 8), (((0, -34), (-9, -31), (-15, -22), (-16, -10)), 7.500), (((0, -40), (-7, -55), (-18, -61), (-31, -53)), 7.500), (((1, -40), (7, -55), (18, -62), (32, -54)), 7.500))):
        spine = fig.soft(list(pts), 8)
        n, left, right = len(spine) - 1, [], []
        for j in range(1, n + 1):
            dx, dy = spine[j][0] - spine[j - 1][0], spine[j][1] - spine[j - 1][1]
            q = math.hypot(dx, dy) or 1
            t = j / n
            r = w * (math.sin(math.pi * min(.97, .12 + t * .85)) ** .55)
            for side, s in ((left, -1), (right, 1)):
                x, y = spine[j][0] - s * dy / q * r, spine[j][1] + s * dx / q * r
                side.append((x + dx / q * 1.500, y + dy / q * 1.500))
                if j % 4 == 2:
                    side.append((spine[j][0] - s * dy / q * r * .45, spine[j][1] + s * dx / q * r * .45))
        out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in [spine[0], *left, spine[-1], *right[::-1]]) + "z", fill, width=.6)
        out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in spine), line=line, width=.7) + path("".join(f"M{f(spine[j][0])} {f(spine[j][1])}L{f(left[min(len(left) - 1, int(j * len(left) / n))][0] * .8 + spine[j][0] * .2)} {f(left[min(len(left) - 1, int(j * len(left) / n))][1] * .8 + spine[j][1] * .2)}" for j in range(4, n - 1, 3)), line=line, width=.3)
    out += tube([(13, -30), (13.500, -10)], [1.800, 1.300], fill, .4)[0]
    for j in range(5):
        for x in (-1, 1, -.45, .45):
            k = 1 - .12 * abs(j - 1.500)
            out += path(f"M{f(13 + x * 1.500)} {f(-23 + j * 3.300)}C{f(13 + x * 5.500 * k)} {f(-22 + j * 3.300)} {f(13 + x * 7.500 * k)} {f(-25 + j * 3.300)} {f(13 + x * 7 * k)} {f(-28.500 + j * 3.300)}C{f(13 + x * 5.500 * k)} {f(-28 + j * 3.300)} {f(13 + x * 4.500 * k)} {f(-26 + j * 3.300)} {f(13 + x)} {f(-26 + j * 3.300)}z", fruit, width=.45)
    return out + tube([(13, -11), (14, -6)], [1.300, 1], fill, .4)[0] + path("M14 -7C17 -4 17 -1 14 2C11 -1 11 -4 14 -7z", PURPLE, width=.45)


def tobacco(fill=GREEN):
    """Three broad leaves on one stalk. 30 wide, 54 high."""
    leaf = path("M0 0C-6 -5 -7.500 -12 -6 -18C-5.500 -20 -5.500 -22 -4 -25C-2.500 -28 -1 -30 0 -33C1 -30 2.500 -28 4 -25C5.500 -22 5.500 -20 6 -18C7.500 -12 6 -5 0 0z", fill, width=.6) + path("M0 0V-29M0 -6L-4.500 -10.500M0 -6L4.500 -10.500M0 -12L-4.800 -16.500M0 -12L4.800 -16.500M0 -18L-3.700 -22M0 -18L3.700 -22", line=light(fill), width=.45)
    return path("M-1.200 20L-.8 0H.8L1.400 20z", fill, width=.5) + turned(group(leaf, 0, 0, .82), -34, -.5, 4) + turned(group(leaf, 0, 0, .82), 34, .5, 4) + group(leaf, 0, 1)


def orange(fill=GOLD, leaf=SILVER):
    """With two leaves on its stalk. 26 wide, 30 high."""
    out = tube([(0, -7), (1, -11), (0, -14)], [1.200, 1.200, 1.500], leaf, .4)[0]
    out += "".join(turned(path("M0 0C3 -4.500 9 -5 13 -1C9 3 3 3 0 0z", leaf, width=.5) + path("M1 -.2L11 -1", line=ink(leaf), width=.4), a, .5, -11) for a in (-28, -152))
    return out + circle(0, 1, 8.500, fill, .6, BLACK) + path("M-1.500 -5.500Q0 -4.500 1.500 -5.500", line=ink(fill), width=.5)


def tea_flower(fill=SILVER, heart=GOLD):
    """Five round petals and many stamens. 24 wide."""
    out = "".join(turned(path("M-2 -2C-6 -5 -5.800 -9 -3 -11.200L0 -13L3 -11.200C5.800 -9 6 -5 2 -2z", fill, width=.5) + path("M0 -4.500V-8.500", line=ink(fill), width=.35), 72 * i) for i in range(5))
    return out + circle(0, 0, 3.600, heart, .4, BLACK) + "".join(circle(2 * math.cos(math.radians(60 * i)), 2 * math.sin(math.radians(60 * i)), .7, fill, .25, BLACK) for i in range(6))


def tea_twig(stem=GREEN):
    """Three flowers on a green stem. 46 wide, 74 high."""
    lines = [[(0, 36), (.5, 20), (0, -22)], [(0, 22), (6, 12), (14, 5)], [(0, 22), (-6, 12), (-14, 5)]]
    out = path("M-1 30L2.500 38L-1 38z", stem, width=.4) + "".join(tube(p, [2.800, 2.400, 1.600], stem, .5)[0] for p in lines)
    return out + group(tea_flower(), 0, -24, .95) + group(tea_flower(), 16, 1, .95) + group(tea_flower(), -16, 1, .95)


def golden_ash(fill=GOLD, dark=BLACK):
    """A tree with a wide flat crown, dark gaps between its boughs, its trunk down to the point. 90 wide, 116 high."""
    line = ink(fill)
    marks = path("M-5.500 58q-3.500 2 -.7 6zM5.500 76q4 2 .7 7z", fill, width=.5)
    marks += path("M-3 44C-2 55 -3.500 70 -2.500 90M1.500 42C1 54 2.500 66 1.500 84M3.500 90C3 100 3.500 106 3 114M-3.500 96C-3 104 -4 108 -3 114", line=line, width=.5)
    r, pts = random.Random(5), []
    for i in range(46):
        a = 2 * math.pi * i / 46
        x, y = 44 * abs(math.cos(a)) ** .55 * (1 if math.cos(a) > 0 else -1), 15.500 * abs(math.sin(a)) ** .6 * (1 if math.sin(a) > 0 else -1)
        pts.append((x * r.uniform(.96, 1.03), 18 + y * r.uniform(.92, 1.06)))
    d_ = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for a, b in zip(pts, pts[1:] + pts[:1]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        d_ += f"Q{f(mx * 1.050)} {f(18 + (my - 18) * 1.120)} {f(b[0])} {f(b[1])}"
    out = path(d_ + "z", fill, width=.7) + path("M-6 118L-5.500 60L-7 42C-9 36 -14 32 -20 29H20C14 32 9 36 7 42L5.500 60L6 118z", fill, width=.7) + path("M-19 27.500H19V30.500H-19z", fill, width=0) + marks
    out += path("M-28 11C-24 11 -23 15 -20 17C-17 20 -14 24 -9 30C-14 28 -20 24 -23 20C-26 18 -27 14 -28 11zM-22 9C-18 12 -20 16 -17 19L-19 19C-22 16 -23 13 -22 9zM-9 8C-7 13 -3 19 -4 29L-6.500 29C-6.500 20 -11 15 -9 8zM8 11C9 16 6 21 3 26L2 25C3 20 6 17 8 11zM29 13C25 13 23 18 18 20C14 23 9 24 7 29C12 27 18 28 22 23C24 19 27 17 29 13z", dark, width=.2)
    return out


# ---------------------------------------------------------------- Mozambique: things

def rail(fill=BLACK):
    """The section of a railway rail. 22 wide, 30 high."""
    return path("M-5 -15H5C6.500 -15 6.500 -13 6 -10.500C5.600 -8.500 3.500 -7.500 2.300 -6V8C2.300 10.500 5 11 10.500 12.500V15H-10.500V12.500C-5 11 -2.300 10.500 -2.300 8V-6C-3.500 -7.500 -5.600 -8.500 -6 -10.500C-6.500 -13 -6.500 -15 -5 -15z", fill, width=.6)


def ruby(fill=RED):
    """A rough stone. 26 wide, 38 high."""
    out = path("M-6 -16L-2 -19L4 -18L6 -16L11 -14L13 -6L12 4L10 12L4 17L1 19L-5 15L-9 13L-13 3L-12 -8L-10 -14z", fill, width=.7)
    return out + path("M-6 -16L-3 -10L2 -12L4 -18M2 -12L8 -7L13 -6M-3 -10L-6 -3L-12 -8M-6 -3L0 2L8 -7M0 2L-3 10L-13 3M-3 10L-5 15M0 2L6 7L12 4M6 7L4 17M-3 10L1 19M6 7L-3 10", line="#5e0a0c", width=.6)


def globe(land=BLACK, water=BLUE, edge=SILVER):
    """The half of the world with Africa in the middle, lines every fifteen degrees. 40 wide."""
    out = circle(0, 0, 20, water, 1.400, edge)
    out += "".join(path(f"M{f(-19.300 * math.cos(math.radians(a)))} {f(-19.300 * math.sin(math.radians(a)))}H{f(19.300 * math.cos(math.radians(a)))}", line="#8ea0e0", width=.3) for a in range(-75, 90, 15))
    out += "".join(path(f"M0 -19.300A{f(max(.1, 19.300 * math.sin(math.radians(a))))} 19.300 0 0 {s} 0 19.300", line="#8ea0e0", width=.3) for a in range(15, 90, 15) for s in (0, 1)) + path("M0 -19.300V19.300", line="#8ea0e0", width=.3)
    out += path("M-9.500 -8.500C-8 -11 -5.500 -11.500 -2 -11.700L-.5 -10L3 -10.300L6 -10L7.500 -6L10 -2.700L13 -3.300C12.500 0 9.500 2 8.700 4.500C9 7.500 7 8.500 6.700 11C5.500 14 3.500 16 1.300 15.800C-.3 13 -.7 10.500 -.3 8.500C.3 6.500 -1.500 4.500 -1.300 2C-3 .2 -5 1.300 -7 1C-9.500 0 -11.500 -2.500 -11 -4.500C-11 -6.300 -10.300 -7 -9.500 -8.500zM10.500 7.500L12 6L11.500 10.500L10 12z", land, width=.2)
    return out + path("M7 -10.500L10 -12L14 -12.500L16.500 -9L14 -5.500L11.500 -4L9 -7.500zM-7 -12.300L-7 -15L-4 -15L-3 -17.500L2 -19L8 -17.800L12 -15L12.500 -13.300L7 -12.500L6 -13.500L3 -13L1 -14.500L0 -12.800L-3 -14.300L-5 -12.500zM-19 1L-16.500 2.500L-15 6L-17 9.500L-18 7.500zM-14.500 -13.500L-11.500 -16L-12 -13.500z", land, width=.2)


def dawn(fill=GOLD):
    """Half a disc from which four straight and four wavy rays rise. 44 wide, 40 high."""
    out = ""
    for i in range(8):
        a = -90 + (i - 3.500) * 23
        far = 38 - abs(i - 3.500) * 3.300
        out += turned(path(f"M-3 -7L0 {-far}L3 -7z" if i % 2 else f"M-3 -7C-5 {-far * .45} 2.500 {-far * .6} -1.500 {-far}C4.500 {-far * .7} -1 {-far * .5} 3 -7z", fill, width=.5), a + 90)
    return out + path("M-11 0A11 11 0 0 1 11 0z", fill, width=.6) + path("M-22 0H22", line=BLACK, width=1)


def loaf(band=BLUE, tied=True):
    """A white sugar loaf, with a ribbon tied around it or a blue bar across it. 20 wide, 30 high."""
    shape = "M-9 13C-9 0 -6 -12 -2.500 -14.500Q0 -15.800 2.500 -14.500C6 -12 9 0 9 13z"
    if not tied:
        return path(shape, SILVER, width=.7) + path("M-8.600 6.500L7 -6.500L8.300 -1L-8.900 12z", band, width=.5)
    return path(shape, SILVER, width=.7) + path("M-6.500 -5L6 9M6.500 -5L-6 9", line=BLACK, width=2.200) + path("M-6.500 -5L6 9M6.500 -5L-6 9", line=band, width=1.500) + group(bow(band, 1.050), 0, 8)


def lamp(fill=GOLD):
    """A miner's lamp on its hook, with the round bar in front. 40 wide, 96 high."""
    line = ink(fill)
    out = path("M-7.500 13V43H7.500V13C4 9.500 -4 9.500 -7.500 13z", fill, width=.7) + path("M-7.500 27H7.500M-7.500 30H7.500M-7.500 33H7.500", line=line, width=.8) + circle(0, 19.500, 4.200, fill, .6, BLACK)
    for d_, w in (("M-8.500 17V-23C-8.500 -34 8.500 -34 8.500 -23V17", 1.600), ("M0 -31V-38C0 -42 -4 -43 -4 -48C-4 -54 4 -55 5 -49.500", 1.900), ("M-20 13A20 21.500 0 1 1 20 13A20 21.500 0 1 1 -20 13z", 1.700)):
        out += path(d_, line=BLACK, width=w + 1) + path(d_, line=fill, width=w)
    return out


def hoe_blade(fill=GOLD, ring_=False):
    """The iron of a hoe: pointed above, notched below. 12 wide, 36 high; or square with a ring."""
    if ring_:
        return path("M-6 -7H-1.500V-4C-1.500 -2.500 1.500 -2.500 1.500 -4V-7H6V13L0 7L-6 13z", fill, width=.6) + path("M0 -4V-10M0 -10.500a2.600 2.600 0 1 1 .1 0", line=BLACK, width=1.900) + path("M0 -4V-10M0 -10.500a2.600 2.600 0 1 1 .1 0", line=fill, width=1.100)
    return path("M0 -18L2.300 -7L6 -2V17L0 12L-6 17V-2L-2.300 -7z", fill, width=.6) + path("M-2.300 -7L0 -2L2.300 -7", line=ink(fill), width=.5) + circle(0, -6.500, 1.100, BLACK)


def pliers(fill=GOLD):
    """Open, the jaws up. 26 wide, 36 high."""
    half = path("M-2.500 -3C-4 -7 -6 -9 -6 -13L-4.500 -18L-.5 -8L2.500 -2C6 1 12.500 6 12.500 14.500Q11 18 9 15.500C9 9 5 5.500 0 2.500z", fill, width=.6)
    return flipped(half) + half + circle(0, -1.500, 2.800, fill, .55, BLACK) + circle(0, -1.500, .9, ink(fill)) + path("M-5.300 -14.500l2 -1M-4.800 -12l2 -1M5.300 -14.500l-2 -1M4.800 -12l-2 -1", line=ink(fill), width=.45)


def nut(fill=SILVER, field=PURPLE):
    """Six sides and a hole. 24 wide."""
    return path("M-12 0L-6 -10.400H6L12 0L6 10.400H-6z", fill, width=.7) + circle(0, 0, 5.500, field, .7, BLACK)


def claw_hammer(fill=GOLD):
    """26 wide, 44 high."""
    return path("M-2.300 -20C-2.300 -23 2.300 -23 2.300 -20V20Q0 23 -2.300 20z", fill, width=.6) + path("M-12 -20.500H-6L-2.500 -19.500H4C8 -20 12 -17 13 -12C9.500 -14.500 6 -15 2.500 -15H-3L-6 -14L-12 -13z", fill, width=.6) + path("M-2.300 -14.800V-19.500M2.300 -14.800V-19.500", line=ink(fill), width=.45)


def stirrup(fill=GOLD):
    """Seen a little from the side. 26 wide, 38 high."""
    shape = "M-11 17V-3C-11 -13 -5 -16 0 -16C5 -16 11 -13 11 -3V17"
    out = path(shape + "z", line=BLACK, width=3.700) + path(shape + "z", line=fill, width=2.500) + path("M-10.300 17V-3C-10.300 -12 -5 -15.300 0 -15.300C5 -15.300 10.300 -12 10.300 -3V17M-10 17.800H10", line=ink(fill), width=.45)
    return out + path("M-5 -16.500C-4 -21 4 -21 5 -16.500", line=BLACK, width=3) + path("M-5 -16.500C-4 -21 4 -21 5 -16.500", line=fill, width=1.900)


def open_book(fill=SILVER, cover=RED):
    """On its cover. 34 wide, 32 high."""
    out = path("M-17 -15H17V16H-17z", cover, width=.7)
    out += path("M0 -12C-4 -15 -10 -15 -14 -12.500V13C-10 11 -4 11 0 13.500C4 11 10 11 14 13V-12.500C10 -15 4 -15 0 -12z", fill, width=.6) + path("M0 -12V13.500", line=BLACK, width=.6)
    return out + path("".join(f"M{s * 2} {y}Q{s * 7} {y - 2} {s * 12} {y - .5}" for s in (-1, 1) for y in (-7, -3, 1, 5, 9)), line=ink(fill), width=.4)


def ribbon_hammer(fill=RED, shaft=BLACK, tie=GREEN):
    """A mason's hammer, a ribbon tied to its shaft. 22 wide, 40 high."""
    out = path("M-1.300 -10H1.300V19H-1.300z", shaft, width=.4) + path("M-9 -18.500H6L9.500 -15.500V-14H6L5 -11H-9z", fill, width=.6)
    return out + path("M-1 8C-6 5 -10 7 -8 10C-6 12 -3 10.500 0 9.500C4 7 9 6 8.500 9.500C7.500 12 3 11 1 9.500C3 12 4.500 14 8.500 13.500L6.500 15.500L8 18C4 18 1 14 0 11C-1 15 -4 18 -8.500 17.500L-6.500 15L-8 13C-4 13 -2 11 -1 8z", tie, width=.5) + path("M-6.500 9.300Q-3 9.300 0 9.500Q4 9 7 9", line=light(tie), width=.4)


def pick_mushroom(fill=BLACK):
    """A smith's hammer: a wide pointed head on a short thick shaft. 22 wide, 26 high."""
    return path("M-2.700 -5L-3.300 13H3.300L2.700 -5z", fill, width=.4) + path("M-10.500 -8C-7 -9.500 -4 -12.500 0 -12.500C4 -12.500 7 -9.500 10.500 -8C7 -6 4 -5 0 -5C-4 -5 -7 -6 -10.500 -8z", fill, width=.4) + path("M-10 -8H10M-2.700 -4.500H2.700", line="#8a9099", width=.4)


def sabre(blade_=SILVER, grip=GOLD):
    """Its point up, a round guard at the hilt. 18 wide, 96 high."""
    out = path("M-1.900 26V-44L0 -50L1.900 -44V26z", blade_, width=.55) + path("M0 24V-42", line=ink(blade_), width=.4)
    out += path("M-2 27H2L2.300 42H-2.300z", grip, width=.55) + path("M-2.200 30L2.200 31.500M-2.200 33.500L2.200 35M-2.200 37L2.200 38.500", line=ink(grip), width=.5) + path("M-9 24.500C-6 27.500 5 27 9.500 23.500L10 26C6 30 0 29.500 -4 29.500C-8 32 -8.500 39 -3.500 42.500L-4.500 45C-11.500 42 -13 32 -8 28.500C-9.500 27.500 -9.500 26 -9 24.500z", grip, width=.55)
    return out + circle(0, 44, 2.700, grip, .55, BLACK)


def bow_and_quina():
    """A long bow with its string, over its middle the old shield with ten coins. 88 wide, 32 high."""
    out = path("M-42 2C-30 -4 -14 -9 0 -9.500C14 -9 30 -4 42 2L43.500 0L45 2L42.500 4.500C28 -1 12 -4.500 0 -4.500C-12 -4.500 -28 -1 -42.500 4.500L-45 2L-43.500 0z", GOLD, width=.55) + path("M-42 2.500L42 2.500", line=BLACK, width=1.300) + path("M-42 2.500L42 2.500", line=GOLD, width=.6)
    out += path("M-12 -13Q0 -17.500 12 -13V-2C12 9 6 14 0 17C-6 14 -12 9 -12 -2z", BLUE, width=.7)
    return out + "".join(circle(x, y, 1.500, WHITE) for x, y in ((-7, -9.500), (0, -11), (7, -9.500), (-3.700, -5), (3.700, -5), (-6.500, -.3), (0, -.3), (6.500, -.3), (-3, 5), (3, 5)))


def five_arrows(fill=GREEN, tie=RED):
    """Points down, bound with a ribbon, on a small silver shield. 26 wide, 32 high."""
    out = path("M-13 -16H13V3A13 13 0 0 1 -13 3z", SILVER, width=.7)
    one = path("M-.6 -11H.6V11H-.6zM0 14.500L-1.900 10H1.900zM-.6 -5L-2.600 -7.500V-12.500L0 -10L2.600 -12.500V-7.500L.6 -5z", fill, width=.3)
    return out + "".join(turned(one, a, 0, .5) for a in (-34, 34, -17, 17, 0)) + group(bow(tie, .5), 0, 1)


def rope_frame(fill=SILVER, x0=13, y0=11, x1=87, low=62, thick=7):
    """A twisted rope that follows the edge of the shield."""
    r = (x1 - x0) / 2
    pts = [(50 + (x0 - 50) * t, y0) for t in [i / 14 for i in range(0, 15)]]
    pts += [(x0, y0 + (low - y0) * i / 18) for i in range(1, 19)] + [(50 - r * math.cos(math.radians(a)), low + r * math.sin(math.radians(a))) for a in range(5, 91, 5)]
    full = pts + [(100 - x, y) for x, y in pts[-2:0:-1]]
    out = path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in full) + "z", line=BLACK, width=thick + 1.300) + path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in full) + "z", line=fill if fill != SILVER else "#eceef2", width=thick)
    far, marks, h = 0.0, "", thick / 2
    for a, b in zip(full, full[1:] + full[:1]):
        q = math.dist(a, b)
        dx, dy = (b[0] - a[0]) / (q or 1), (b[1] - a[1]) / (q or 1)
        while far < q:
            x, y = a[0] + dx * far, a[1] + dy * far
            marks += f"M{f(x - dx * 1.800 - dy * h)} {f(y - dy * 1.800 + dx * h)}Q{f(x + dx * .8 - dy * h * .4)} {f(y + dy * .8 + dx * h * .4)} {f(x + dx * 1.800 + dy * h)} {f(y + dy * 1.800 - dx * h)}"
            far += 5.400
        far -= q
    return out + path(marks, line=BLACK, width=.55)


def saint_martin():
    """A young Roman officer: plumed helmet, gold armour, red tunic, blue cloak, his sword on the ground, a halo. 44 wide, 104 high."""
    out = circle(0, -86, 12, SILVER, .6, BLACK) + path("M-14 2L-8 -6H12L18 2z", GOLD, width=.6)
    out += piece(BLUE, [(6, -73), (15, -66), (17, -50), (14, -36), (17, -12)], [(17, -12), (8, -8), (-14, -9)], [(-14, -9), (-13, -40), (-8, -62), (6, -73)], width=.65)
    for x, a in ((-5, -1), (6, 1)):
        out += tube([(x, -40), (x, -24), (x + a, -7)], [7.500, 6, 4], SKIN, .5)[0] + path(f"M{x - 3} -5C{x - 4} -1 {x - 1} 1 {x + 3} 1L{x + 5} -1L{x + 2.500} -6z", BLACK, width=.4)
        out += "".join(path(f"M{f(x - 3 + i * .1)} {-21 + i * 3.600}L{f(x + 3)} {-20 + i * 3.600}", line=BLACK, width=1.500) for i in range(5))
    out += piece(RED, [(-9, -51), (-12, -37)], [(-12, -37), (0, -35.500), (12, -37)], [(12, -37), (9, -51)], [(9, -51), (-9, -51)], width=.6) + strokes([(-6, -50), (-7, -37)], [(-2, -50), (-2.500, -36.500)], [(2, -50), (2.500, -36.500)], [(6, -50), (7, -37)], width=.45)
    out += tube([(-8, -69), (-15, -63), (-17, -72)], [6, 5, 4], RED, .5)[0] + tube([(-16.500, -68), (-17, -77)], [4, 3.300], SKIN, .5)[0]
    out += piece(GOLD, [(-8, -72), (-9.500, -64), (-8, -56), (-9, -50)], [(-9, -50), (0, -48.500), (9, -50)], [(9, -50), (8, -56), (9.500, -64), (8, -72)], [(8, -72), (0, -68.500), (-8, -72)], width=.6) + path("M-7.500 -61Q-3.500 -58 0 -61Q3.500 -58 7.500 -61M0 -68V-54M-8.500 -53Q0 -51.500 8.500 -53", line=ink(GOLD), width=.55)
    out += piece(BLUE, [(3, -75), (10, -73), (14, -64), (13, -48)], [(13, -48), (7, -56), (4, -64), (-3, -70)], [(-3, -70), (3, -75)], width=.6) + tube([(11, -62), (6, -58), (1, -63)], [5, 4.500, 3], RED, .5)[0] + circle(.5, -64, 2.200, SKIN, .45, BLACK)
    out += path("M-2.800 -78H2.800V-71H-2.800z", SKIN, width=.4) + fig.face(0, -84, 1.300) + path("M-5.800 -84C-6.500 -91 -3 -93.500 0 -93.500C3 -93.500 6.500 -91 5.800 -84L4.300 -80.500L4 -86C1.500 -87.500 -1.500 -87.500 -4 -86L-4.300 -80.500z", GOLD, width=.6)
    out += path("M-6 -91C-10 -91 -10 -97 -6 -97C-6 -101 0 -101.500 2 -99C5 -101 10 -98 9 -94C12 -92 11 -87 8 -86.500C6 -86 5.500 -88 6 -90C2 -93.500 -2 -93.500 -6 -91z", BLUE, width=.6) + path("M-5 -93.500Q0 -97 5 -94Q8 -91.500 8 -88", line=light(BLUE), width=.5)
    out += path("M-18.200 -70V-3L-17 1L-15.800 -3V-70z", SILVER, width=.5) + path("M-22 -71H-12V-69H-22z", GOLD, width=.5) + path("M-18 -71V-81H-16V-71z", GOLD, width=.45) + circle(-17, -82.500, 1.900, GOLD, .5, BLACK) + circle(-17, -76, 2.300, SKIN, .45, BLACK)
    return out


def plume(n, w, fill=BLACK, line=BLACK, bend=0, width=.4, rib=None):
    """A feather that hangs down from 0, 0 and bends to a side."""
    out = path(f"M{f(-w * .3)} 0C{f(-w * .9 + bend * .2)} {f(n * .35)} {f(-w * .7 + bend * .7)} {f(n * .75)} {f(bend)} {f(n)}C{f(w * .7 + bend * .7)} {f(n * .8)} {f(w * .9 + bend * .2)} {f(n * .4)} {f(w * .3)} 0z", fill, line, width)
    return out + (path(f"M0 {f(n * .12)}Q{f(bend * .25)} {f(n * .5)} {f(bend * .8)} {f(n * .86)}", line=rib, width=.3) if rib else "")


def tall_pelican(fill=GOLD, blood=RED):
    """In her piety, to the right: wings raised high behind her, the neck bent to her breast, three young in the nest. 42 wide, 62 high."""
    line, out = ink(fill), ""
    for bx, k in ((3, .86), (-2, 1)):  # the far wing, then the near one
        wing = ""
        for i in range(9):
            wing += turned(plume(30 - i * 1.300, 2.500, fill, BLACK, -3.500, .45, line), 178 - i * 13, -4 - i * .8, -13 + i * 2)
        for i in range(7):
            wing += turned(plume(17 - i * .7, 2.500, fill, BLACK, -2.500, .4), 172 - i * 15, -3 - i * .6, -11 + i * 2)
        out += group(wing, bx, 0, k)
    out += piece(fill, [(2, -16), (8, -9), (9, 1), (5, 11)], [(5, 11), (-4, 14), (-12, 10)], [(-12, 10), (-11, 0), (-7, -10), (2, -16)], width=.6)
    out += path("".join(f"M{f(x - 1.300)} {f(y)}q1.300 2 2.600 0" for y in range(-8, 11, 3) for x in ([-5, -1.500, 2, 5.500] if y % 2 else [-7, -3.300, .3, 3.800])), line=line, width=.4)
    out += tube([(0, -10), (-2, -20), (1, -29), (8, -32.500), (12.500, -28)], [10, 6, 5, 5.500, 5.500], fill, .55)[0]
    out += path("M9.500 -30.500C14.500 -32 16 -27.500 14 -22L8 -7L6.500 -8C8 -14 9 -19 9.500 -24z", fill, width=.5) + path("M11.800 -26L7.500 -9", line=line, width=.4) + circle(11.500, -29.300, .9, WHITE, .3, BLACK) + circle(11.700, -29.200, .4, BLACK)
    out += path("M7 -7.500L6 -4M8 -6.500L8.500 -3M6.500 -6L4 -4.500", line=blood, width=.9)
    for x in (-7, 1, 9):  # the young look up
        out += piece(fill, [(x - 2.500, 14), (x - 2.200, 7), (x, 3.500), (x + 2, 6), (x + 2.500, 14)], [(x + 2.500, 14), (x - 2.500, 14)], width=.45) + path(f"M{x - .8} 4.500L{x + 1} -.5L{x + 1.800} 5z", fill, width=.4) + circle(x + .2, 6, .5, BLACK)
    nest = path("M-15 11C-9 14 10 14 17 10.500C17 17 13 23 1 23.500C-10 23 -15 17.500 -15 11z", fill, width=.6)
    r = random.Random(4)
    nest += strokes(*[[(x, y), (x + 3.500, y + r.uniform(-2, 2)), (x + 7, y + r.uniform(-1.500, 1.500))] for y, a, b in ((14.500, -14, 9), (17, -13, 8), (19.500, -10, 6), (21.500, -6, 2)) for x in [a + i * 3.300 for i in range(int((b - a) / 3.300) + 1)]], line=line, width=.55)
    return out + nest


def tall_pelican(fill=GOLD, blood=RED):
    """In her piety, to the right: wings raised high behind her, the neck bent to her breast, three young in the nest. 34 wide, 66 high."""
    line, out = ink(fill), ""
    for bx, by, k in ((4.500, -1, .94), (-1, 0, 1)):  # the far wing, then the near one
        wing = ""
        for i in range(9):  # long feathers that rise and bend forward at their ends
            wing += turned(plume(33 - i * 1.500, 3.300, fill, BLACK, 5, .45, line), 172 - i * 4.500, -3 - i * 1.150, -13 + i * 2.500)
        for i in range(7):
            wing += turned(plume(18 - i, 3.300, fill, BLACK, 3, .4), 168 - i * 6, -2 - i * 1.100, -11 + i * 2.700)
        for i in range(5):
            wing += turned(plume(9, 3, fill, BLACK, 1.500, .4), 164 - i * 8, -1 - i * 1.300, -8 + i * 3)
        out += group(wing, bx, by, k)
    out += piece(fill, [(2, -16), (8, -9), (9, 1), (5, 11)], [(5, 11), (-4, 14), (-11, 10)], [(-11, 10), (-10, 0), (-6, -10), (2, -16)], width=.6)
    out += path("".join(f"M{f(x - 1.300)} {f(y)}q1.300 2 2.600 0" for y in range(-8, 11, 3) for x in ([-5, -1.500, 2, 5.500] if y % 2 else [-7, -3.300, .3, 3.800])), line=line, width=.4)
    out += tube([(0, -10), (-1.500, -20), (1, -30), (7.500, -34), (12, -29.500)], [11, 7.500, 6, 6, 6], fill, .55)[0]
    out += path("".join(f"M{x} {y}q.9 1.400 1.800 0" for x, y in ((-2, -14), (1, -15), (-3, -19), (0, -20), (-2.500, -24), (0, -28), (3, -32))), line=line, width=.4)
    out += path("M9 -31.500C14.500 -33 16 -28.500 14 -23L8 -7L6.500 -8C8 -14 9 -19 9.300 -25z", fill, width=.5) + path("M11.600 -27L7.500 -9", line=line, width=.4) + circle(11, -30.500, 1, WHITE, .3, BLACK) + circle(11.200, -30.400, .5, BLACK)
    out += path("M7 -7.500L6 -4M8 -6.500L8.500 -3M6.500 -6L4 -4.500", line=blood, width=.9)
    for x in (-7, 1, 9):  # the young look up
        out += piece(fill, [(x - 2.500, 14), (x - 2.200, 7), (x, 3.500), (x + 2, 6), (x + 2.500, 14)], [(x + 2.500, 14), (x - 2.500, 14)], width=.45) + path(f"M{x - .8} 4.500L{x + 1} -.5L{x + 1.800} 5z", fill, width=.4) + circle(x + .2, 6, .5, BLACK)
    nest = path("M-15 10C-9 13.500 10 13.500 17 9.500C18 20 13 28 1 28.500C-10 28 -16 20 -15 10z", fill, width=.6)
    r = random.Random(4)
    nest += strokes(*[[(x, y), (x + 3.500, y + r.uniform(-2.500, 2.500)), (x + 7, y + r.uniform(-2, 2))] for y, a, b in ((13.500, -14, 9), (16.500, -13.500, 9), (19.500, -13, 8), (22.500, -10, 6), (25.500, -7, 2)) for x in [a + i * 3 for i in range(int((b - a) / 3) + 1)]], line=line, width=.6)
    return out + nest
