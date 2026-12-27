#!/usr/bin/env python3
"""Draw the banners of arms of Sweden's 21 counties, after the texts with which the King in Council and the government granted them.

They are our own shapes, in the style of the other arms here. draw_regions.py writes them into regions/.
"""
import math

import charges as c
import tropics
from draw_flags import circle, f, group, path, rect
from draw_towns import bounds
from figures import piece, strokes, tube
from horses import fused, limb
from metals import GOLD, SILVER

RED, BLUE, GREEN, BLACK, WHITE = "#d2141e", "#0b4aa2", "#1b7a35", c.BLACK, "#fff"
W, H = 500, 400


def put(content, x, y, high=None, wide=None, flip=False, turn=0):
    """A charge with its middle on x, y, as big as the box allows."""
    x0, y0, x1, y1 = bounds(content)
    k = min(room / size for room, size in ((high, y1 - y0), (wide, x1 - x0)) if room)
    inner = group(content, -(x0 + x1) / 2 * k * (-1 if flip else 1), -(y0 + y1) / 2 * k, -k if flip else k, k)
    return c.turned(inner, turn, x, y) if turn else group(inner, x, y)


def field(fill, w=W, h=H):
    return rect(0, 0, w, h, fill)


def ring(fill, points, width=.6):
    return tropics.ring_(fill, points, width)


# ---------------------------------------------------------------- beasts, all looking to the left

def griffin(fill, arms, line=BLACK, dragon=False):
    """Rearing: an eagle's head, wings and foreclaws, a lion's hind part; or with a dragon's wings and tail."""
    soft = "#8a9099" if fill == BLACK else line
    edge = "#aeb3bd" if fill == BLACK else line
    out = ""
    # wing, behind the body
    if dragon:
        wing = piece(fill, [(-4, -20), (2, -34), (10, -46), (17, -62)], [(17, -62), (23, -54), (25, -46), (31, -46)], [(31, -46), (29, -39), (30, -33), (35, -30)], [(35, -30), (30, -26), (28, -20), (30, -13)], [(30, -13), (23, -13), (17, -10), (14, -4)], [(14, -4), (4, -6), (-4, -20)], width=.8)
        wing += strokes([(16, -58), (13, -40), (6, -20)], [(30, -45), (18, -34), (8, -18)], [(34, -30), (22, -24), (10, -14)], [(29, -14), (20, -15), (12, -9)], line=soft, width=.6)
    else:
        wing = group(c.wing_up(fill, edge, [(0, 0), (7, -8), (12, -18), (13, -28)], (-78, 62), 25, 12), -1, -17, 1.150)
    # tail
    if dragon:
        out += tube([(14, 17), (24, 22), (31, 14), (27, 5), (31, -4), (40, -5)], [6, 5, 4.400, 3.600, 2.800, 1.800], fill, .7)[0]
        out += piece(fill, [(38, -5), (42, -12), (49, -8)], [(49, -8), (45, -4), (45, 2)], [(45, 2), (40, -1), (38, -5)], width=.7)
    else:
        out += tube([(14, 18), (25, 22), (32, 13), (27, 3), (32, -8)], [4, 3.400, 3, 2.800, 2.600], fill, .7)[0].replace(f'stroke="{BLACK}"', f'stroke="{edge}"')
        out += piece(fill, [(30.500, -7), (26, -14), (29, -20), (28, -26)], [(28, -26), (35, -22), (37, -14), (34, -7)], [(34, -7), (30.500, -7)], width=.7) + strokes([(32, -8), (31, -14), (30.500, -21)], line=soft, width=.5)
    # far legs
    out += tube([(-8, -13), (-17, -9), (-24, -14)], [9, 5.600, 4], fill, .7)[0].replace(f'stroke="{BLACK}"', f'stroke="{edge}"') + group(c.talon(0, 0, 96, fill, arms), -24, -14, 1.500)
    out += fused([limb([(6, 14), (-6, 20), (-7, 29), (-15, 31)], [14, 9, 5.600, 5])], fill, 1.400, edge) + lions_paw(-15, 31, fill, arms, edge)
    out += wing
    out += fused([ring(fill, [(-13, -20), (-6, -29), (4, -24), (10, -10), (18, 4), (21, 15), (14, 24), (4, 19), (-2, 8), (-10, -4)], 0),
                  limb([(13, 13), (4, 25), (14, 34), (11, 43)], [18, 11, 6.500, 5.600]), limb([(-4, -22), (-6.500, -34), (-8.300, -43)], [18, 15, 13.500])], fill, 1.400, edge) + lions_paw(11, 43, fill, arms, edge)
    out += tube([(-7, -18), (-18, -23), (-26, -32)], [10, 6, 4], fill, .7)[0].replace(f'stroke="{BLACK}"', f'stroke="{edge}"') + group(c.talon(0, 0, 140, fill, arms), -26, -32, 1.500)
    # neck feathers, haunch, ribs
    out += path("".join(f"M{x} {y}q-1.600 2.600 -.3 4.600q1.900 -.9 2.400 -3.400" for x, y in ((-9, -36), (-5, -34), (-10, -31), (-6, -29), (-2, -28), (-10, -25), (-5, -23), (-1, -21), (-8, -18), (-3, -16))), line=soft, width=.6)
    out += strokes([(17, 5), (9, 9), (8, 18)], [(1, -8), (5, -1), (4, 6)], [(-7, -4), (-3, 0), (-2, 5)], [(16, 16), (11, 22), (11, 27)], line=soft, width=.6)
    ear = path("M1.500 -6C2 -10 4 -13 7.500 -14.500C7.500 -10 6.500 -7 4 -4z", fill, edge, .4)
    head = group(tongue(-7.500, -4.700, arms), .5, .5) + c.head_of_eagle(fill, arms, edge) + ear
    return out + group(head, -8.500, -42, 1.800)


def tongue(x, y, fill):
    return path(f"M{x + 5} {y}C{x + 2} {y - 1} {x} {y + 2} {x - 3} {y}C{x - 1} {y + 3.500} {x + 2} {y + 2} {x + 5} {y + 1.800}z", fill, width=.35)


def lions_paw(x, y, fill, claw, edge=BLACK):
    toes = "".join(circle(x - 5.500 + i * 2.600, y + 2.600 - (i == 0) * .5, 1.900, fill, .6, edge) for i in range(3))
    return "".join(path(f"M{f(x - 6.800 + i * 2.600)} {f(y + 3)}q-1.500 .8 -1.700 3q2 -.4 2.700 -2.200z", claw, width=.3) for i in range(3)) + toes + circle(x, y + .6, 2.700, fill)


def griffin_head(fill, arms, crown):
    """Torn off, to the left, with an ear and a crown. About 60 high."""
    out = path("M14 -14C22 -8 24 4 24 14C24 22 28 28 32 34C26 33 24 36 24 42C20 37 16 37 14 44C10 37 6 37 3 43C1 37 -3 36 -8 38C-3 32 -2 26 -4 20C-6 14 -10 12 -14 10z", fill, width=1.200)
    out += path("M-16 6C-20 9 -23 7 -26 10C-28 12 -26 15 -23 14C-21 12 -18 13 -13 11z", arms, width=.6)
    out += path("M-6 -17C4 -22 14 -19 18 -11C22 -3 18 8 8 12C0 14 -8 14 -12 12L-9 5C-14 6 -19 5 -22 8C-25 2 -24 -5 -19 -9C-15 -12 -10 -13 -6 -17z", fill, width=1.200)
    out += path("M-9 -14.500C-14 -12.500 -18 -11 -21 -7C-25 -2 -25 3 -22.500 8.500C-19.500 4 -14 5.500 -8.500 4.500C-10 0 -10.500 -8 -9 -14.500zM-12.500 7L-9.500 6L-8 12C-13 14 -16.500 12 -18 9.500C-16 9.500 -14 8.500 -12.500 7z", arms, width=.9)
    out += path("M12 -8C15 -17 21 -22 29 -25C29 -16 26 -7 18 0z", fill, width=1) + path("M16 -8C18 -14 22 -18 26 -20C25 -14 22 -9 18 -5z", c.ink(fill), width=0, more=' opacity=".25"')
    out += circle(-2, -7, 3.200, WHITE, .8, BLACK) + circle(-2.700, -7, 1.500, BLACK) + path("M-7 -10C-4 -13 1 -13 4 -10", line=BLACK, width=1.300)
    out += path("".join(f"M{x} {y}q-1 4 1.500 7q3 -2 3 -6" for x, y in ((6, 8), (13, 5), (1, 16), (9, 16), (17, 13), (3, 25), (11, 25), (19, 23), (9, 33), (18, 32))), line=c.ink(fill), width=.9)
    return out + group(crown, 5, -20)


def low_crown(fill, w=30, stones=True):
    """Open, with three leaves and two pearls; its foot's middle at 0, 0."""
    k = w / 30
    leaf = lambda x, y, s: path(f"M{f(x - 1.200 * s)} {f(y + 5 * s)}C{f(x - 5 * s)} {f(y + 4 * s)} {f(x - 5 * s)} {f(y - 1 * s)} {f(x - 2 * s)} {f(y - 1 * s)}C{f(x - 3 * s)} {f(y - 5 * s)} {f(x + 3 * s)} {f(y - 5 * s)} {f(x + 2 * s)} {f(y - 1 * s)}C{f(x + 5 * s)} {f(y - 1 * s)} {f(x + 5 * s)} {f(y + 4 * s)} {f(x + 1.200 * s)} {f(y + 5 * s)}z", fill, width=.7)
    out = leaf(0, -12.500, 1.050) + leaf(-14, -11.500, .9) + leaf(14, -11.500, .9) + "".join(circle(x, -10.500, 1.700, fill, .7, BLACK) for x in (-7.300, 7.300))
    out += path("M-13 0L-15 -8C-12 -5.500 -10 -5.500 -7.300 -9C-5 -5 -3 -5 0 -8C3 -5 5 -5 7.300 -9C10 -5.500 12 -5.500 15 -8L13 0C5 2.200 -5 2.200 -13 0z", fill, width=.8) + path("M-13.600 -2.800C-5 -.7 5 -.7 13.600 -2.800", line=c.ink(fill), width=.5)
    return group(out, 0, 0, k)


def quadruped(fill, hoof, legs, neck, line=BLACK, tail=((23, -31), (28, -30), (27, -25))):
    """A deer's body without its head. legs: four of (points); the hoofs at their ends."""
    out = tube(list(tail), [4.500, 4, 1.500], fill, .6)[0].replace(BLACK, line)
    for i, pts in enumerate(legs):
        thick = 9 if i % 2 else 7
        (px, py), (hx, hy) = pts[-2], pts[-1]
        a = math.degrees(math.atan2(hy - py, hx - px)) - 90
        foot = c.turned(path("M-2.100 -1.500H1.900L2.600 3.200H-3.200z", hoof, line, .5), a, hx, hy)
        out += foot + tube([pts[0], pts[1], pts[2], pts[-1]], [thick, 4.800, 3.300, 3], fill, .7)[0].replace(BLACK, line) if i < 2 else ""
    out_near = ""
    parts = []
    for i, pts in enumerate(legs[2:]):
        (px, py), (hx, hy) = pts[-2], pts[-1]
        a = math.degrees(math.atan2(hy - py, hx - px)) - 90
        out_near += c.turned(path("M-2.100 -1.500H1.900L2.600 3.200H-3.200z", hoof, line, .5), a, hx, hy)
        parts.append(limb([pts[0], pts[1], pts[2], pts[-1]], [13 if i else 10, 5.600 if i else 4.800, 3.400, 3.100]))
    parts += neck
    return out + out_near + fused(parts, fill, 1.300, line)


def deer_head(fill, x, y, elk=False, line=BLACK, turn=0):
    if elk:
        d = "M7 4C3 7 -1 7 -4 8C-7 11 -12 12 -14.500 9C-16 6 -14 3 -11 1.500C-7 -1 -3 -5 2 -7C6 -8 9 -5 9 -1z"
        out = path("M-1 7Q0 11 -2 13.500Q3.500 11 4 6z", fill, line, .6)
    else:
        d = "M7 4C3 6 -1 5.500 -4 6.500C-7 8.500 -10.500 8.500 -12 6.500C-13 4.500 -12 3 -10 1.500C-6 -1.500 -3 -5 2 -6.500C6 -7 9 -4 9 -1z"
        out = ""
    out += path("M5 -5C9 -10 13 -10 16 -8.500C14 -5 10 -3 7 -2.500z", fill, line, .6) + path(d, fill, line, .8)
    return c.turned(out + circle(0, -2.600, 1, BLACK) + path("M-11 5.500Q-8 6.500 -6 5M-10.800 2.800L-9.600 3.300", line=line, width=.6), turn, x, y)


def reindeer(fill=SILVER, arms=RED, line=BLACK):
    """Springing to the left, its antlers bent back with branches in front."""
    legs = [[(-12, -30), (-24, -31), (-27, -23), (-33, -21)], [(18, -28), (28, -20), (27, -11), (33, -5)], [(-12, -28), (-20, -21), (-17, -13), (-22, -9)], [(17, -29), (22, -17), (18, -8), (23, 0)]]
    neck = [ring(fill, [(-17, -42), (-8, -44), (4, -41), (16, -39), (23, -34), (22, -25), (15, -22), (4, -24), (-6, -24), (-15, -27), (-19, -34)], 0), limb([(-12, -36), (-19, -46), (-24, -53)], [15, 11, 8.500])]
    antler = lambda dx: "".join(tube([(x + dx, y) for x, y in p], w, arms, .5)[0].replace(BLACK, line) for p, w in (
        ([(-23, -58), (-17, -66), (-7, -70), (0, -79), (-3, -90)], [3.600, 3.400, 3.200, 2.800, 1.200]), ([(-15, -67), (-22, -74), (-30, -75)], [3, 2.400, 1.100]), ([(-24, -76), (-26, -80), (-31, -81)], [2.300, 1.900, .9]),
        ([(-1, -78), (6, -82), (8, -88)], [2.600, 2, .9]), ([(-1.500, -84), (-9, -87), (-11, -92)], [1.700, 1.300, .6]), ([(-6, -70), (2, -70), (6, -73)], [2.500, 1.900, .9])))
    out = antler(4) + quadruped(fill, arms, legs, neck, line) + strokes([(-13, -41), (-9, -34), (-13, -28)], [(17, -38), (12, -31), (15, -25)], line=line, width=.5)
    out += path("M-22 -43Q-23 -38 -19 -33M-19.500 -44Q-20 -39 -17 -35", line=line, width=.5)
    return out + antler(0) + deer_head(fill, -29, -56, line=line, turn=6)


def elk(fill=RED, arms=GOLD, line=BLACK):
    """A Scandinavian elk that stands or walks: high shoulders, a beard, antlers like shovels."""
    legs = [[(-13, -30), (-21, -22), (-19, -12), (-23, -4)], [(19, -29), (17, -17), (21, -8), (19, 0)], [(-12, -28), (-11, -17), (-12, -8), (-12, 0)], [(18, -30), (26, -18), (27, -8), (28, 0)]]
    neck = [ring(fill, [(-17, -46), (-10, -50), (0, -46), (12, -42), (22, -39), (25, -31), (20, -24), (8, -24), (-4, -22), (-14, -24), (-19, -34)], 0), limb([(-11, -38), (-20, -46), (-27, -50)], [19, 14, 10.500])]

    def antler(s):
        d = "M0 0C2 -4 4 -6 7 -7C5 -11 1 -12 -3 -13L-7 -19L-1 -16.500L0 -23L4 -17.500L9 -25L11 -18L18 -24L17.500 -16.500L25 -19L21 -12L27 -11C24 -6 17 -3 10 -4.500C7 -4 4 -1 2.500 2z"
        return group(path(d, arms, line, .7) + strokes([(8, -7), (13, -9), (18, -10)], [(7, -8), (9, -13)], line=c.ink(arms), width=.5), -27, -58, s, abs(s))
    out = antler(-.72) + quadruped(fill, arms, legs, neck, line, tail=((24, -34), (27, -32), (26.500, -29)))
    out += strokes([(-12, -46), (-8, -36), (-13, -28)], [(19, -39), (13, -31), (17, -24)], line=line, width=.5) + path("M-24 -42Q-23 -37 -19 -33M-20 -41Q-20 -37 -16 -34", line=line, width=.5)
    return out + deer_head(fill, -33, -54, True, line) + antler(1)


def hart(fill=GOLD, arms=RED, line=BLACK):
    """A stag that walks, with a collar."""
    legs = [[(-12, -30), (-23, -28), (-22, -18), (-27, -13)], [(18, -29), (14, -17), (18, -8), (15, 0)], [(-11, -28), (-11, -17), (-12, -8), (-12, 0)], [(17, -30), (25, -18), (26, -8), (28, 0)]]
    neck = [ring(fill, [(-16, -43), (-8, -43), (4, -40), (15, -40), (23, -37), (24, -29), (18, -24), (6, -25), (-6, -24), (-14, -26), (-18, -34)], 0), limb([(-11, -36), (-17, -50), (-20, -60)], [15, 10, 8])]
    antler = lambda dx: "".join(tube([(x + dx, y) for x, y in p], w, arms, .5)[0].replace(BLACK, line) for p, w in (
        ([(-19, -67), (-14, -76), (-8, -83), (-9, -95)], [2.500, 2.200, 2, .7]), ([(-17, -71), (-24, -76), (-26, -83)], [1.900, 1.500, .6]), ([(-12, -78), (-19, -84), (-19, -92)], [1.800, 1.400, .6]), ([(-8.500, -84), (-2, -88), (0, -95)], [1.800, 1.400, .6]), ([(-10, -80), (-2, -80), (3, -84)], [1.700, 1.300, .6])))
    out = antler(5) + quadruped(fill, arms, legs, neck, line) + strokes([(-12, -41), (-8, -34), (-12, -28)], [(17, -39), (12, -31), (15, -25)], line=line, width=.5)
    out += tube([(-22, -48), (-17, -46.500), (-11.500, -48.500)], [4, 4, 4], arms, .6)[0]
    return out + antler(0) + deer_head(fill, -26, -63, line=line)


def hound(fill=GOLD, line=BLACK):
    """It leaps up to the left, its mouth open."""
    out = tube([(15, 14), (24, 14), (30, 6), (29, -3)], [3, 2.600, 2, .8], fill, .6)[0]
    out += tube([(-7, -11), (-15, -9), (-21, -13)], [5, 3, 2.800], fill, .6)[0] + tube([(8, 11), (0, 17), (2, 24), (-3, 28)], [8, 4, 2.600, 3], fill, .6)[0]
    out += fused([ring(fill, [(-10, -18), (-3, -20), (5, -11), (13, 2), (17, 12), (11, 17), (5, 10), (-1, 1), (-8, -5), (-12, -12)], 0), limb([(-6, -14), (-10, -22), (-13, -27)], [10, 7, 6]),
                  limb([(12, 11), (13, 21), (19, 26), (15, 32)], [10, 5, 3, 3.300]), limb([(-8, -13), (-18, -17), (-23, -23)], [6, 3.400, 3])], fill, 1.200)
    out += path("M-8 -26C-9 -31 -13 -33 -17 -32L-27 -33C-29 -32 -28.500 -30.500 -27 -30L-20 -28L-26 -25.500C-25 -23.500 -21 -23.500 -17 -24C-13 -23 -9 -23 -8 -26z", fill, width=.7) + path("M-27 -28.800L-20 -28L-26 -25.800C-25 -27 -26.500 -27.600 -27 -28.800z", RED, width=.3)
    return out + path("M-13 -32C-9 -34 -4 -31 -4 -25C-8 -25 -11 -28 -13 -32z", fill, width=.6) + circle(-17, -30, .8, BLACK) + strokes([(13, 4), (8, 7), (9, 13)], [(-2, -11), (2, -4), (0, 1)], width=.5)


def falcon(fill=GOLD, line=BLACK):
    """It strikes down to the left, both wings up."""
    out = group(c.wing_up(fill, line, [(0, 0), (5, -7), (9, -15), (10, -23)], (-80, 40), 17, 10), -2, -4, .950)
    out += "".join(c.turned(c.feather(15, 3.400, fill, line), a, 11, 4) for a in (4, 14, 24, 34))
    out += piece(fill, [(-14, -5), (-6, -8), (4, -5), (13, 3), (14, 7)], [(14, 7), (4, 8), (-6, 5), (-13, 1), (-14, -5)], width=.7)
    for x, y in ((-3, 5), (4, 7)):
        out += tube([(x, y), (x - 4, y + 5)], [3.400, 2], fill, .5)[0] + c.talon(x - 4, y + 5, 30, fill, BLACK)
    out += group(c.wing_up(fill, line, [(0, 0), (6, -7), (12, -14), (15, -22)], (-66, 56), 19, 11), -1, -4, 1.050)
    return out + group(c.head_of_eagle(fill, fill, line), -15, -5, .800) + path("M-9 -3q2 1 3 3M-5 -4q2 1 3 3M-1 -3q2 1 3 3M-6 0q2 1 3 3", line=line, width=.5)


def ram(fill=SILVER, arms=GOLD):
    """It stands with horns in a coil; behind it a staff with a cross, and a banner with five tails."""
    line = c.ink(fill)
    banner = path("M8 -76H31C35 -72 33 -68 37 -65L49 -63L38 -59L50 -56L38 -52.500L50 -49L37 -46L47 -41.500L34 -40L42 -34L28 -36H8z", GOLD, width=.9) + path("M8 -72.500H29C32 -69 30 -65 34 -62L42 -61.500L35 -57.500L44 -55.500L35 -51L44 -49.500L34 -46.500L40 -43L31 -43L34 -39.500L27 -39.700H8z", RED, width=.5)
    staff = tube([(6, 1), (6, -90)], [2.600, 2.600], GOLD, .7)[0] + path("M4.300 -90V-94.500H-.5V-98H4.300V-103H7.700V-98H12.500V-94.500H7.700V-90z", GOLD, width=.8)
    out = ""
    for x, k in ((-13, -3), (15, 2), (-7, 1), (22, 4)):
        near = x in (-7, 22)
        leg = tube([(x, -17), (x + k, -9), (x + k * .5, -2)], [8 if near else 6, 4, 3.200], fill, .8)[0] + path(f"M{f(x + k * .5 - 2.600)} 2l.9 -4.500h3.600l.9 4.500z", arms, width=.6)
        out += leg if not near else ""
    body = ring(fill, [(-17, -36), (-6, -39), (6, -38), (18, -39), (27, -34), (28, -23), (21, -15), (8, -14), (-6, -13), (-16, -16), (-20, -26)], 1)
    curls = path("".join(f"M{f(x)} {f(y)}q2 -2.700 4 0q1 2 -1 2.500" for i, y in enumerate((-33, -28, -23, -18)) for x in [-13 + 6 * j + 3 * (i % 2) for j in range(6)]), line=line, width=.8)
    out += tube([(26, -33), (32, -27), (31, -14)], [4, 6, 3], fill, .8)[0] + body + curls
    for x, k in ((-7, 1), (22, 4)):
        out += tube([(x, -17), (x + k, -9), (x + k * .5, -2)], [8, 4, 3.200], fill, .8)[0] + path(f"M{f(x + k * .5 - 2.600)} 2l.9 -4.500h3.600l.9 4.500z", arms, width=.6)
    out += piece(fill, [(-12, -38), (-17, -47), (-25, -48), (-33, -40), (-37, -33)], [(-37, -33), (-35.500, -29.500), (-30, -31)], [(-30, -31), (-25, -28), (-17, -26), (-12, -38)], width=.9)
    out += circle(-27, -40.500, 1.200, BLACK) + strokes([(-36, -32.500), (-33, -33)], line=line, width=.7)
    horn = tube([(-22, -46), (-15, -52), (-7, -47), (-7, -38), (-14, -33), (-20, -36), (-19, -41), (-15, -41.500)], [5.500, 6, 6, 5.500, 4.600, 3.600, 2.500, .8], arms, .8)[0]
    ribs = path("M-19 -52L-17.500 -46.500M-13 -54.500L-13.500 -48.500M-7 -52L-10 -47M-3.700 -46L-9.300 -44.500M-4.200 -39L-9.500 -41M-9 -33.500L-11.500 -37.500M-15.500 -31L-15.500 -35.500", line=c.ink(arms), width=.6)
    return banner + staff + out + horn + ribs


def salmon(fill=SILVER, fins=RED, line=BLACK):
    """It swims to the left. 58 long."""
    fin = lambda d: path(d, fins, line, .6)
    out = fin("M22 -1.500L30 -7.500C28 -2.500 28 2.500 30 7.500L22 1.500z") + fin("M-6 -6.500L1 -12L8 -6z") + fin("M-14 5.500L-11 10.500L-5 6.500z") + fin("M2 6.500L6 11L10 5.500z") + fin("M13 -4L17 -7L18.500 -3z") + fin("M13 4L17 7.500L18.500 3z")
    out += path("M-29 1C-22 -8 -5 -10 10 -5.500C16 -3.500 20 -2 23 -1.600V1.600C20 2 16 3.500 10 5.500C-5 10 -22 8 -29 1z", fill, line, .8)
    out += path("M-18.500 -5.600C-15.500 -2 -15.500 3 -18.500 6.300M-28.200 1.600L-23.500 2.200M-14 0H20", line=c.ink(fill), width=.6) + circle(-23, -1.700, 1.100, BLACK)
    return out + path("".join(f"M{x} {y - 1.200}q1.400 1.200 0 2.400" for x in range(-12, 17, 4) for y in (-3.500, 3.500)), line=c.ink(fill), width=.5) + fin("M-14 2.500L-7 5L-13 6z")


def wild_man(skin=RED, leaf=GREEN, club=GOLD):
    """From the front, naked and bearded, leaves about head and loins, a club on his right shoulder."""
    line = "#4a0508"
    # the club, thick end up
    out = tube([(-15, -40), (-21, -62), (-26, -86)], [3.600, 7, 11], club, 1)[0] + "".join(circle(x, y, 1.200, club, .6, BLACK) for x, y in ((-23, -78), (-27, -84), (-20.500, -68), (-25, -73)))
    out += strokes([(-17, -48), (-20, -58)], [(-22, -64), (-23, -70)], line=c.ink(club), width=.6)
    foot = lambda s: path(f"M{s * 6} -4C{s * 9} -5 {s * 11} -3 {s * 16} -2C{s * 18.500} -1 {s * 18} 1 {s * 15} 1H{s * 5}z", skin, line, .9)
    out += foot(-1) + foot(1)
    parts = [ring(skin, [(-15, -66), (-6, -69), (6, -69), (15, -66), (14, -56), (10, -46), (11, -36), (0, -31), (-11, -36), (-10, -46), (-14, -56)], 0),
             limb([(-5.500, -36), (-9, -21), (-8, -10), (-9, -2)], [12, 9.500, 8, 5]), limb([(5.500, -36), (9, -21), (8, -10), (9, -2)], [12, 9.500, 8, 5]),
             limb([(0, -66), (0, -76)], [8, 7.500]), limb([(13, -63), (20, -52), (17, -42), (10, -37)], [8, 7, 5.500, 4.600]), limb([(-13, -63), (-22, -53), (-24, -46), (-16.500, -45)], [8, 7, 5.500, 4.600])]
    out += fused(parts, skin, 1.600, line)
    out += circle(10, -36.500, 3.300, skin, .9, line) + path("M-19.500 -48C-15 -50 -12.500 -47 -13 -43C-15 -40.500 -19 -41 -20 -43.500zM-19.500 -46.500L-13.500 -46.300M-19.500 -44.300L-13.500 -44", skin, line, .8)
    out += strokes([(-9, -60), (-3, -57), (0, -60), (3, -57), (9, -60)], [(0, -58), (0, -45)], [(-6, -52), (-2, -51)], [(6, -52), (2, -51)], [(-5, -47), (-1, -46)], [(5, -47), (1, -46)], [(-10, -20), (-7, -18), (-5, -20)], [(10, -20), (7, -18), (5, -20)], line=line, width=.7)
    # leaves about the loins
    leaf_ = lambda x, y, a, k=1: c.turned(path("M0 0C-3.500 2 -4 6 0 11C4 6 3.500 2 0 0z", leaf, "#08351a", .5) + path("M0 1V9", line="#08351a", width=.4), a, x, y) if k == 1 else c.turned(path("M0 0C-2.400 1.500 -2.800 4.500 0 8C2.800 4.500 2.400 1.500 0 0z", leaf, "#08351a", .5), a, x, y)
    for row, (y, n, w) in enumerate(((-31, 5, 9), (-35, 6, 11), (-39, 6, 11))):
        out += "".join(leaf_(-w + 2 * w * i / (n - 1), y, 14 - 28 * i / (n - 1)) for i in range(n))
    # head
    hair = "#a50f18"
    head = path("M-7 -84C-10 -78 -9 -70 -6 -64C-3 -59 3 -59 6 -64C9 -70 10 -78 7 -84z", hair, line, .8) + path("M-5.500 -86C-6 -80 -5 -75 0 -73C5 -75 6 -80 5.500 -86z", skin, line, .5)
    head += path("M-5.600 -78C-3.500 -76.500 -2 -77.500 0 -77.300C2 -77.500 3.500 -76.500 5.600 -78C6 -71 3 -65 0 -62.500C-3 -65 -6 -71 -5.600 -78z", hair, line, .5) + path("M-2 -74.500Q0 -76 2 -74.500Q0 -73 -2 -74.500z", "#f3a29c", width=.3)
    head += path("M-2.500 -72Q-2 -68 -.5 -65M2.500 -72Q2 -68 .5 -65", line=skin, width=.5) + "".join(circle(s * 2.600, -82, 1.300, WHITE, .4, line) + circle(s * 2.600, -82, .6, BLACK) for s in (-1, 1)) + path("M0 -82L-1 -78.600H1M-4.500 -84.200L-1.500 -84M4.500 -84.200L1.500 -84", line=line, width=.6)
    out += head
    for x, a in ((-7, 60), (-4.500, 100), (-1, 130), (7, -60), (4.500, -100), (1, -130), (-6, 150), (6, -150), (-2.500, 172), (2.500, -172)):
        out += leaf_(x, -86.500 - (7 - abs(x)) * .25, a, 0)
    return out


# ---------------------------------------------------------------- things

def orb(fill=GOLD, stones=True):
    """The orb of the realm: a globe with a belt, a half-belt above, and a cross."""
    line = c.ink(fill)
    out = path("M-3.500 -36.500L-3 -46L-11 -44.500L-11 -54.500L-3 -53L-5 -62H5L3 -53L11 -54.500V-44.500L3 -46L3.500 -36.500z", fill, width=1.200) + circle(0, -34.500, 3.600, fill, 1, BLACK)
    out += circle(0, 0, 32, fill, 1.400, BLACK)
    out += path("M-31.700 -5C-14 2 14 2 31.700 -5V5C14 12 -14 12 -31.700 5z", fill, width=1.100) + path("M-5 .200C-6 -12 -5 -24 -3.500 -31.800H3.500C5 -24 6 -12 5 .200z", fill, width=1.100)
    if stones:
        for x, y, s, r in ((-24, 3.300, RED, 0), (-12, 5.500, BLUE, 1), (0, 6, RED, 0), (12, 5.500, BLUE, 1), (24, 3.300, RED, 0)):
            out += (circle(x, y, 2.400, s, .7, BLACK) if r else path(f"M{x - 3.600} {y}L{x} {y - 2.700}L{x + 3.600} {y}L{x} {y + 2.700}z", s, width=.7))
        out += circle(0, -7, 2.200, BLUE, .7, BLACK) + path("M-3 -16L0 -19L3 -16L0 -13z", RED, width=.7) + circle(0, -25, 1.800, BLUE, .6, BLACK) + circle(0, -49.500, 1.900, RED, .6, BLACK)
    return out + path("M-24 -13A28 28 0 0 1 -13 -25", line="#fff", width=2, more=' opacity=".55"') + path("M-22 18A29 29 0 0 0 22 18", line=line, width=.8, more=' opacity=".5"')


def dalecarlian_arrow(shaft=GOLD, point=SILVER, long=110):
    """Point up, feathers below, its middle on 0, 0."""
    h = long / 2
    out = rect(-2.200, -h + 14, 4.400, long - 18, shaft, .9, BLACK)
    out += path(f"M0 {-h - 6}L10 {-h + 17}L2.800 {-h + 13.500}V{-h + 20}H-2.800V{-h + 13.500}L-10 {-h + 17}z", point, width=.9)
    for s in (-1, 1):
        out += path(f"M{s * 2.200} {h - 28}C{s * 8} {h - 25} {s * 9} {h - 21} {s * 9} {h - 16}V{h - 1}C{s * 8} {h - 5} {s * 5} {h - 8} {s * 2.200} {h - 9}z", shaft, width=.8) + path("".join(f"M{s * 2.200} {f(h - 12 - i * 4)}L{s * 9} {f(h - 6 - i * 4)}" for i in range(4)), line=c.ink(shaft), width=.6)
    return out + path(f"M-3.200 {h - 4}h6.400v5h-2l-1.200 -2l-1.200 2h-2z", shaft, width=.7)


def rose(fill=SILVER):
    """Without leaves around it."""
    out = "".join(c.turned(path("M0 0C-7 -4 -8 -12 -3 -13C-1 -13.500 0 -12 0 -11C0 -12 1 -13.500 3 -13C8 -12 7 -4 0 0z", fill, width=.8), 72 * i) for i in range(5))
    out += "".join(c.turned(path("M0 0C-3.500 -2 -4 -6.500 0 -7C4 -6.500 3.500 -2 0 0z", fill, width=.6), 36 + 72 * i) for i in range(5))
    return out + circle(0, 0, 2.600, fill, .7, BLACK)


def burning_mount(w, h, base=BLUE, fire=RED):
    """Three rounded hills from the lower edge, a flame on each; in a field of w by h."""
    k, u = min(w / 100, h / 92), w / 100
    top, side = h - 44 * k, h - 30 * k
    out = path(f"M0 {h}V{f(side + 6 * k)}C{f(4 * u)} {f(side - 3 * k)} {f(22 * u)} {f(side - 3 * k)} {f(32 * u)} {f(side + 10 * k)}C{f(36 * u)} {f(top - 3 * k)} {f(64 * u)} {f(top - 3 * k)} {f(68 * u)} {f(side + 10 * k)}C{f(78 * u)} {f(side - 3 * k)} {f(96 * u)} {f(side - 3 * k)} {w} {f(side + 6 * k)}V{h}z", base, width=0)
    fire_ = "M-6 1C-11 -5 -10 -12 -7 -17C-6 -13 -5 -12 -3.500 -11C-6 -20 -1 -26 2 -33C2 -27 5 -23 6 -19C7 -21 7.500 -23 7 -26C11 -20 12 -14 10.500 -9C10 -5 8 -2 6 1C2 3.500 -2 3.500 -6 1z"
    for x, y, s in ((15, side + 1.500 * k, .95), (50, top + 1.500 * k, 1.150), (85, side + 1.500 * k, .95)):
        out += group(path(fire_, fire, width=0) + path("M-2.500 -1C-5 -5 -3 -9 0 -13C.500 -10 4 -8 4 -4C4 -1 2 0 0 0C-1 0 -2 0 -2.500 -1z", "#ffb02e", width=0), x * u, y, k * s)
    return out


def castle_of_jonkoping(fill=SILVER):
    """Three towers, the middle one the tallest, joined by a wall with a gate and its portcullis drawn up."""
    def tower(x, w, foot, top):
        out = path(f"M{x - w / 2} {foot}V{top + 8}H{x + w / 2}V{foot}z", fill, width=1.200)
        n, u = 3, (w + 6) / 5
        d = f"M{f(x - w / 2 - 3)} {top + 9}V{top - 4}" + "".join(f"h{f(u)}v5h{f(u)}v-5" if i < n - 1 else f"h{f(u)}" for i in range(n)) + f"V{top + 9}z"
        out += path(d, fill, width=1.200)
        return out + c.courses(x - w / 2, x + w / 2, top + 10, foot, fill, 5, 8) + path(f"M{x - 3} {top + 27}V{top + 19}Q{x} {top + 14} {x + 3} {top + 19}V{top + 27}z", BLACK, width=0)
    u = 88 / 13
    wall = path("M-44 0V-34" + "".join(f"h{f(u)}v6h{f(u)}v-6" for _ in range(6)) + f"h{f(u)}V0z", fill, width=1.200) + c.courses(-44, 44, -27, 0, fill, 5, 9)
    gate = path("M-11 0V-17Q-11 -27 0 -29Q11 -27 11 -17V0z", BLACK, width=1) + "".join(rect(x - .9, -27 + abs(x) * .3, 1.800, 13, fill) for x in (-7, -2.400, 2.400, 7)) + "".join(rect(-10, y, 20, 1.600, fill) for y in (-22, -17)) + "".join(path(f"M{x - 1.200} -14h2.400l-1.200 2.600z", fill, width=0) for x in (-7, -2.400, 2.400, 7))
    return tower(0, 24, 0, -84) + wall + gate + tower(-44, 22, 0, -60) + tower(44, 22, 0, -60)


def sledgehammer(iron=BLACK, haft=RED):
    """From the front: the haft's end is seen in the middle of the head."""
    soft = "#8a9099"
    return path("M-13 -20L-9 -25H9L13 -20V20L9 25H-9L-13 20z", iron, soft, .8) + path("M-13 -20H13M-13 20H13M-9 -25L-6 -20M9 -25L6 -20M-9 25L-6 20M9 25L6 20", line=soft, width=.6) + rect(-5, -7, 10, 14, haft, .8, BLACK)


def smiths_hammer(iron=BLACK, haft=RED):
    """Haft down; the face to the left, the peen to the right. 24 wide, 50 high."""
    return rect(-1.900, -16, 3.800, 42, haft, .6, BLACK) + path("M-11 -22H-3L3 -21L13 -17.500V-15.500L3 -12L-3 -11H-11L-12.500 -13V-20z", iron, "#8a9099", .6) + path("M-8.500 -22V-11", line="#8a9099", width=.6)


def tongs(iron=BLACK):
    """Jaws up. 20 wide, 60 high."""
    out = ""
    for s in (-1, 1):
        out += tube([(s * 1.500, -30), (s * 7, -24), (s * 6.500, -15), (-s * .5, -8), (-s * 4.500, 6), (-s * 5.500, 30)], [3.200, 3.800, 3.800, 4.200, 3, 2.800], iron, .8)[0].replace(f'stroke="{BLACK}"', 'stroke="#8a9099"')
    return out + circle(0, -8, 1.700, iron, .7, "#8a9099")


def oak_with_crowns(fill=GOLD, crown=GOLD):
    """An oak with its roots, three crowns threaded on the trunk."""
    line = "#3d3000"
    out = ""
    for p, w in (([(0, 48), (-9, 55), (-20, 57), (-28, 64)], [6, 4, 2.600, .8]), ([(0, 48), (9, 55), (20, 57), (28, 64)], [6, 4, 2.600, .8]), ([(-1, 49), (-6, 61), (-13, 69)], [5, 3, .8]), ([(1, 49), (6, 61), (13, 69)], [5, 3, .8]), ([(0, 49), (0, 61), (-2, 73)], [5, 3, .8])):
        out += tube(p, w, fill, .9)[0]
    branches = []
    for s in (-1, 1):
        branches += [limb([(0, -38), (s * 9, -52), (s * 24, -60), (s * 34, -72)], [8, 5, 3.400, 1.600]), limb([(s * 8, -51), (s * 12, -66), (s * 10, -80)], [4.500, 3, 1.500]), limb([(s * 20, -58), (s * 34, -54), (s * 44, -58)], [3.400, 2.600, 1.300]), limb([(0, -34), (s * 16, -40), (s * 30, -38)], [6, 3.600, 1.600])]
    out += fused(branches + [limb([(0, -50), (0, -88)], [7, 1.800]), limb([(0, 52), (0, 0), (0, -52)], [13, 10, 9])], fill, 1.600)
    leaf = path("M0 0C-1 -2 -4 -2 -4.500 -4.500C-5 -6.500 -7.500 -6.500 -6.500 -9.500C-6 -11 -7 -12.500 -5 -14C-3 -15 -3 -17.500 0 -18C3 -17.500 3 -15 5 -14C7 -12.500 6 -11 6.500 -9.500C7.500 -6.500 5 -6.500 4.500 -4.500C4 -2 1 -2 0 0z", fill, width=.8) + path("M0 0V-15M0 -5L-3.500 -8M0 -5L3.500 -8M0 -9.500L-3 -12M0 -9.500L3 -12", line=line, width=.6)
    for x, y, a in ((0, -86, 0), (-10, -79, -20), (10, -79, 20), (-33, -71, -35), (33, -71, 35), (-43, -58, -75), (43, -58, 75), (-29, -38, -100), (29, -38, 100), (-22, -61, -5), (22, -61, 5), (-36, -54, -125), (36, -54, 125), (-19, -39, -145), (19, -39, 145), (-4, -72, -40), (4, -70, 40), (-13, -64, -62), (13, -64, 62)):
        out += c.turned(leaf, a, x, y)
    out += strokes([(-2, 49), (-1.500, 41)], [(2.500, 50), (2, 42)], line=line, width=.7)
    front = "".join(group(low_crown(crown, 30), 0, y) for y in (-9, 14, 37))
    return out + front


# ---------------------------------------------------------------- arms of the provinces, in a field of w by h

def smaland(w, h, mount=False):
    out = field(GOLD, w, h)
    if mount:
        out += path(f"M0 {h}V{f(h * .86)}C{f(w * .05)} {f(h * .80)} {f(w * .22)} {f(h * .80)} {f(w * .32)} {f(h * .88)}C{f(w * .38)} {f(h * .76)} {f(w * .62)} {f(h * .76)} {f(w * .68)} {f(h * .88)}C{f(w * .78)} {f(h * .80)} {f(w * .95)} {f(h * .80)} {w} {f(h * .86)}V{h}z", GREEN, width=0)
    low = .80 if mount else .95
    high = h * (low - .05)
    beast = c.lion(RED, BLUE).replace(c.RED, RED)
    bow = strokes([(-16, -9), (0, -4), (16, -9)], line=BLACK, width=1.200) + piece(BLACK, [(-17, -9), (-10, -15), (0, -18), (10, -15), (17, -9)], [(17, -9), (9, -12), (0, -14.500), (-9, -12), (-17, -9)], width=.5)
    bow += piece(RED, [(-2.600, -19), (2.600, -19)], [(2.600, -19), (3, -4), (2, 12), (1.500, 22)], [(1.500, 22), (-1.500, 22)], [(-1.500, 22), (-2, 12), (-3, -4), (-2.600, -19)], width=.6) + path("M2.600 2C6 3 4 9 5.500 13", line=BLACK, width=1.200) + path("M-.9 -4V-24L-2.600 -22L0 -29L2.600 -22L.9 -24V-4z", SILVER, width=.5)
    y = h * low - high / 2
    long = min(high, w * .8 / 51 * 68)
    k = long / 68
    x = w * .56
    y = h * low - long / 2
    return out + group(beast, x, y - 0 * k, k) + group(bow, x - 24.500 * k, y - 7 * k, k * .82)


def oland(w, h):
    return field(BLUE, w, h) + put(hart(), w / 2, h / 2, h * .88, w * .74)


def gastrikland(w, h):
    out = field(WHITE, w, h)
    r = min(w, h) * .028
    step = min(w, h) / 5.200
    rows = int(h / step) + 1
    for i in range(rows + 1):
        for j in range(int(w / step) + 2):
            out += circle((j + (i % 2) * .5) * step - step * .1, (i + .35) * h / rows, r, BLUE)
    return out + put(elk(), w / 2, h / 2, h * .82, w * .78)


def halsingland(w, h):
    return field(BLACK, w, h) + put(goat_with_arms(), w / 2, h / 2, h * .88, w * .8)


def goat_with_arms(fill=GOLD, arms=RED):
    """The goat of tropics.py, with horns and hoofs in another colour."""
    art = tropics.goat(fill)
    horns = "".join(tube([(x, -35), (x + 2.500, -40), (x + 7.500, -41 + d), (x + 9.500, -36.500 + d)], [2.300, 2.100, 1.500, .4], arms, .5)[0] for x, d in ((-7, 0), (-5.800, .8)))
    hoofs = "".join(c.turned(path("M-1.700 -2.500H1.700L2.300 1.200H-2.500z", arms, width=.4), a, x, y) for x, y, a in ((-18, -18, 90), (16, 5, -35), (-15.500, -7, 65), (4.500, 6, -12)))
    return art + horns + hoofs


def angermanland(w, h):
    fish = salmon()
    return field(BLUE, w, h) + "".join(put(fish, w / 2, h * y, h * .28, w * .82, flip=i == 1) for i, y in enumerate((.19, .5, .81)))


def medelpad(w, h):
    out = field(BLUE, w, h)
    n = 3
    a = h * .035
    edge = lambda y: f"M0 {f(y)}" + "".join(f"q{f(w / n / 4)} {f(-2 * a)} {f(w / n / 2)} 0t{f(w / n / 2)} 0" for _ in range(n))
    for y, col in ((.2, SILVER), (.4, RED), (.6, SILVER), (.8, BLUE)):
        out += path(edge(h * y) + f"V{h}H0z", col, width=0)
    return out


def jamtland(w, h):
    art = put(elk(SILVER, RED), w * .49, h * .54, h * .88, w * .56)
    art += put(falcon(), w * .64, h * .28, h * .52, w * .36) + put(hound(), w * .20, h * .62, h * .70, w * .30, flip=True)
    return field(BLUE, w, h) + art


def harjedalen(w, h):
    art = put(sledgehammer(), w * .5, h * .5, h * .72) + put(tongs(), w * .22, h * .5, h * .78)
    return field(WHITE, w, h) + art + put(smiths_hammer(), w * .75, h * .5, h * .74) + put(smiths_hammer(), w * .86, h * .5, h * .74, turn=180)


def star6(r):
    return "M" + "L".join(f"{f((r if i % 2 == 0 else r * .5) * math.sin(math.pi * i / 6))} {f(-(r if i % 2 == 0 else r * .5) * math.cos(math.pi * i / 6))}" for i in range(12)) + "z"


def vasterbotten(w, h):
    out = field(BLUE, w, h)
    step = min(w, h) / 4.600
    rows = round(h / step)
    cols = round(w / step)
    for i in range(rows):
        for j in range(cols):
            out += group(path(star6(min(w, h) * .042), GOLD, width=0), (j + .25 + (i % 2) * .5) * w / cols, (i + .5) * h / rows)
    return out + put(reindeer(), w / 2, h * .51, h * .88, w * .72)


def lappland(w, h):
    return field(WHITE, w, h) + put(wild_man(), w / 2, h / 2, h * .92, w * .8)


def varmland(w, h):
    eagle = c.eagle(BLUE, RED, RED, "up", legs=RED)
    return field(WHITE, w, h) + put(eagle, w / 2, h / 2, h * .9, w * .84)


def vastmanland(w, h):
    return field(WHITE, w, h) + burning_mount(w, h)


def dalarna(w, h):
    a = math.degrees(math.atan2(w * .72, h * .8))
    arrow = dalecarlian_arrow()
    art = put(arrow, w / 2, h * .53, h * 1.020, turn=a) + put(arrow, w / 2, h * .53, h * 1.020, turn=-a)
    return field(BLUE, w, h) + art + put(low_crown(GOLD), w / 2, h * .185, h * .26)


def narke(w, h):
    arrow = dalecarlian_arrow()
    a = math.degrees(math.atan2(w * .5, h * .72))
    long = math.hypot(w * .5, h * .74)
    art = put(arrow, w / 2, h / 2, long, turn=a) + put(arrow, w / 2, h / 2, long, turn=-a)
    r = h * .27
    return field(RED, w, h) + art + "".join(put(rose(), x, y, r) for x, y in ((w / 2, h * .19), (w / 2, h * .82), (w * .27, h / 2), (w * .73, h / 2)))


def quartered(w, h, a, b, d=None, e=None):
    """The first over the last, and the second over the third, crosswise."""
    out, d, e = "", d or b, e or a
    for i, (draw, x, y) in enumerate(((a, 0, 0), (b, w / 2, 0), (d, 0, h / 2), (e, w / 2, h / 2))):
        out += part(draw, x, y, w / 2, h / 2, i)
    return out


def part(draw, x, y, w, h, name):
    return f'<clipPath id="p{name}"><path d="M{f(x)} {f(y)}h{f(w)}v{f(h)}h{f(-w)}z"/></clipPath><g clip-path="url(#p{name})">{group(draw(w, h), x, y)}</g>'


# ---------------------------------------------------------------- the counties

def stockholm():
    out = field(BLUE) + rect(W / 2, 0, W / 2, H, RED) + path(f"M{W / 2} 0L{W * .84} {H}H{W * .16}z", GOLD, width=0)
    head = griffin_head(BLACK, RED, "").replace(f'stroke="{BLACK}"', 'stroke="#8a9099"')
    out += put(head, W / 2 + 4, H * .70, H * .42, W * .36)
    king = c.head_of_king(GOLD, GOLD).replace(c.SKIN, GOLD).replace("#7b6a58", "#3d3000").replace("#c04a42", "#d9a800")
    return out + put(king, W * .15, H * .32, H * .44) + put(orb(GOLD, False), W * .85, H * .32, H * .40)


def uppsala():
    return field(RED) + put(orb(), W / 2, H / 2, H * .88)


def sodermanland():
    return field(GOLD) + put(griffin(BLACK, RED), W / 2, H / 2, H * .94)


def ostergotland():
    out = field(RED) + put(griffin(GOLD, BLUE, dragon=True), W / 2, H / 2, H * .92)
    return out + "".join(put(rose(), x, y, H * .17) for x in (W * .1, W * .9) for y in (H * .125, H * .875))


def jonkoping():
    top = H * .30
    out = field(RED) + rect(0, 0, W, top, BLUE) + "".join(put(low_crown(GOLD), W * x, top / 2, top * .66, W * .23) for x in (.2, .5, .8))
    wave = f"M0 {f(H * .88)}" + "".join(f"q{W / 24} -12 {f(W / 12)} 0t{f(W / 12)} 0" for _ in range(6)) + f"V{H}H0z"
    return out + put(castle_of_jonkoping(), W / 2, H * .62, H * .58) + path(wave, BLUE, width=0) + path(f"M0 {f(H * .94)}" + "".join(f"q{W / 24} -12 {f(W / 12)} 0t{f(W / 12)} 0" for _ in range(6)), line="#5b8fd6", width=3)


def gotland():
    return field(BLUE) + put(ram(), W / 2, H / 2, H * .90)


def skane():
    return field(RED) + put(griffin_head(GOLD, GOLD, low_crown(GOLD, 30)), W / 2, H / 2, H * .92)


def halland():
    return field(BLUE) + put(c.lion(SILVER, RED), W / 2, H / 2, H * .92)


def gothenburg(w, h):
    out = field(BLUE, w, h)
    for i in range(3):
        wave = tube([(w * (-.1 + .15 * j), h * (-.28 + i * .42 + .155 * j) + (6 if j % 2 else -6)) for j in range(9)], [h * .13] * 9, SILVER, 0)[0]
        out += wave
    beast = c.flipped(c.lion(GOLD, RED))
    k = h * .86 / 68
    sword = path("M-1.500 0V-26L0 -30L1.500 -26V0z", GOLD, width=.6) + rect(-5, 0, 10, 2, GOLD, .6, BLACK) + rect(-1.200, 2, 2.400, 6, GOLD, .6, BLACK) + circle(0, 9, 1.700, GOLD, .6, BLACK)
    shield = path("M-10 -11H10V2C10 8 5 11 0 14C-5 11 -10 8 -10 2z", BLUE, width=1) + "".join(group(low_crown(GOLD, 7.500), x, y) for x, y in ((-4.700, -3.500), (4.700, -3.500), (0, 7)))
    tail = c.flipped(tube([(15, 15), (24, 18), (27, 8), (21, 1), (26, -5)], [2.600, 2.600, 2.300, 2.200, 3], GOLD, .5)[0])
    whole = tail + beast + c.turned(sword, 14, 20, -25) + group(shield, 24, -1, .85) + group(low_crown(GOLD, 17), 0, -31)
    return out + put(whole, w / 2, h / 2, h * .93, w * .9)


def bohuslan(w, h):
    wall = path("M-26 0V-34h7v5h6v-5h7v5h12v-5h7v5h6v-5h7V0z", RED, width=1) + c.courses(-26, 26, -28, 0, RED, 5, 9)
    tower = path("M-11 -28V-66H11V-28z", RED, width=1) + c.courses(-11, 11, -66, -30, RED, 5, 8) + path("M-14 -64V-78h6v5h5v-5h6v5h5v-5h6V-64z", RED, width=1) + path("M-3 -46V-54Q0 -59 3 -54V-46z", BLACK, width=0)
    gate = lambda x: path(f"M{x - 7} 0V-13Q{x - 7} -20 {x} -21Q{x + 7} -20 {x + 7} -13V0z", GOLD, width=1) + path(f"M{x - 7} -4H{x + 3}M{x - 7} -13H{x + 3}", line=BLACK, width=1.500) + circle(x + 4, -8, 1.400, BLACK)
    sword = path("M-2 14V-40L0 -46L2 -40V14z", BLUE, width=.7) + rect(-9, 14, 18, 3, BLUE, .7, BLACK) + rect(-1.700, 17, 3.400, 11, BLUE, .7, BLACK) + circle(0, 30, 2.800, BLUE, .7, BLACK)
    lion = c.lion(BLUE, GOLD).replace(c.BLUE, BLUE)
    return field(WHITE, w, h) + put(tower + wall + gate(-11) + gate(11), w * .46, h / 2, h * .84, w * .42) + put(sword, w * .13, h / 2, h * .8) + put(lion, w * .83, h / 2, h * .8, w * .31)


def dalsland(w, h):
    """The ox turns towards the middle of the arms: to the right."""
    ox = c.beast(RED, "bull", GOLD)
    return field(WHITE, w, h) + put(ox, w / 2, h / 2, h * .84, w * .78, flip=True)


def vastergotland(w, h):
    """Black over gold, divided from the lower left to the upper right; the lion in the other colour on each side."""
    a, b = c.lion(GOLD, RED), c.lion(BLACK, RED)
    k = min(h * .9 / 68, w * .74 / 51)
    out = field(GOLD, w, h) + path(f"M0 0H{w}L0 {h}z", BLACK, width=0)
    half = lambda name, d, art: f'<clipPath id="{name}"><path d="{d}"/></clipPath><g clip-path="url(#{name})">{group(art, w / 2, h / 2, k)}</g>'
    out += half("va", f"M0 0H{w}L0 {h}z", a) + half("vb", f"M{w} 0V{h}H0z", b)
    star = path("M" + "L".join(f"{f((10 if i % 2 == 0 else 4.200) * math.sin(math.pi * i / 5))} {f(-(10 if i % 2 == 0 else 4.200) * math.cos(math.pi * i / 5))}" for i in range(10)) + "z", SILVER, width=0)
    return out + put(star, w * .115, h * .14, h * .17) + put(star, w * .1, h * .60, h * .17)


def orebro():
    top = H * .42
    low = part(varmland, 0, top, W / 2, H - top, 0) + part(vastmanland, W / 2, top, W / 2, H - top, 1)
    return part(narke, 0, 0, W, top, 2) + low


def pale(a, b):
    return part(a, 0, 0, W / 2, H, 0) + part(b, W / 2, 0, W / 2, H, 1)


DRAWN = {
    "SE-AB": stockholm, "SE-C": uppsala, "SE-D": sodermanland, "SE-E": ostergotland, "SE-F": jonkoping,
    "SE-G": lambda: smaland(W, H, True), "SE-H": lambda: quartered(W, H, smaland, oland), "SE-I": gotland,
    "SE-K": lambda: field(BLUE) + put(oak_with_crowns(), W / 2, H / 2, H * .95), "SE-M": skane, "SE-N": halland,
    "SE-O": lambda: quartered(W, H, gothenburg, bohuslan, dalsland, vastergotland), "SE-S": lambda: varmland(W, H), "SE-T": orebro,
    "SE-U": lambda: vastmanland(W, H), "SE-W": lambda: dalarna(W, H), "SE-X": lambda: quartered(W, H, gastrikland, halsingland),
    "SE-Y": lambda: pale(angermanland, medelpad), "SE-Z": lambda: part(jamtland, 0, 0, W, H / 2, 0) + part(harjedalen, 0, H / 2, W, H / 2, 1),
    "SE-AC": lambda: part(vasterbotten, 0, 0, W, H / 2, 0) + part(lappland, 0, H / 2, W / 2, H / 2, 1) + part(angermanland, W / 2, H / 2, W / 2, H / 2, 2),
    "SE-BD": lambda: quartered(W, H, vasterbotten, lappland),
}


def flags():
    return {code: (lambda draw=draw: (W, H, draw())) for code, draw in DRAWN.items()}
