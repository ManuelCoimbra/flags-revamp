#!/usr/bin/env python3
"""Draw flags of regions of Finland, Norway, Colombia, Paraguay and Uruguay, after their laws and official descriptions.

They are our own shapes. draw_regions.py writes them into regions/.
"""
import math

import charges as c
import tropics
from draw_flags import circle, curved_text, f, group, letters, path, rect
from draw_sweden import burning_mount, lions_paw, low_crown, put, ring, salmon, tongue  # noqa: F401
from figures import piece, strokes, tube
from horses import fused, limb
from metals import GOLD, SILVER

RED, BLUE, GREEN, BLACK, WHITE = "#d2141e", "#0b4aa2", "#1b7a35", c.BLACK, "#fff"


def star(r, fill, points=5, inner=None, turn=0):
    k = inner or {5: .382, 7: .55, 8: .5}[points]
    d = "M" + "L".join(f"{f(r * (k if i % 2 else 1) * math.sin(math.pi * i / points + math.radians(turn)))} {f(-r * (k if i % 2 else 1) * math.cos(math.pi * i / points + math.radians(turn)))}" for i in range(2 * points)) + "z"
    return path(d, fill, width=0)


def starred(spots, r, fill, **more):
    return "".join(group(star(r, fill, **more), x, y) for x, y in spots)


def bands(w, h, *parts):
    """Horizontal bands: (share, colour)."""
    out, y, total = "", 0, sum(p for p, _ in parts)
    for share, colour in parts:
        out += rect(0, round(y, 2), w, round(h * share / total, 2) + (.5 if y + h * share / total < h - 1 else 0), colour)
        y += h * share / total
    return out


def silhouette(*parts, fill=BLACK):
    """Shapes without lines, in one colour."""
    return fused(parts, fill, 0, fill)


# ---------------------------------------------------------------- Finland

def ermine():
    """Running to the left, silver, the tip of its tail black. 74 long."""
    out = tube([(24, -4), (34, -9), (42, -7)], [4.500, 3.400, 2.800], SILVER, .8)[0] + path("M40 -9.200C45 -11 50 -9 55 -4C50 -4.500 45 -3.500 40.500 -5z", BLACK, width=.5)
    far = [limb([(-14, 2), (-23, 6), (-32, 5)], [6, 3.600, 3]), limb([(20, 2), (27, 9), (36, 11)], [7, 3.800, 3])]
    out += fused(far, SILVER, 1.500)
    out += fused([ring(SILVER, [(-20, -8), (-8, -9), (4, -13), (16, -11), (25, -5), (24, 3), (14, 4), (2, -1), (-8, 3), (-18, 3), (-23, -3)], 0), limb([(-16, -3), (-25, -9), (-31, -11)], [12, 9, 8.500]),
                  limb([(-13, 0), (-19, 9), (-27, 11)], [7, 4, 3.200]), limb([(19, 0), (21, 9), (30, 14)], [10, 4.500, 3.200])], SILVER, 1.600)
    out += path("M-27 -16C-31 -17 -36 -14 -40 -10C-41 -8 -40 -6.500 -38 -6.500C-34 -6 -29 -5 -26 -7z", SILVER, width=.9) + path("M-29 -7.500C-27 -9 -27 -14 -28 -15.500L-24 -15V-8z", SILVER, width=0)
    return out + circle(-28, -16.500, 2.600, SILVER, .8, BLACK) + circle(-34, -12, .9, BLACK) + circle(-40.300, -8.600, 1.200, BLACK) + strokes([(17, -8), (13, -2), (16, 4)], [(-12, -6), (-9, -1), (-12, 3)], width=.6)


def southern_ostrobothnia():
    w, h = 750, 500
    return w, h, rect(0, 0, w, h, BLUE) + "".join(put(ermine(), w / 2, h * y, wide=w * .46) for y in (.22, .5, .78))


def kainuu():
    """A log across a gold field, its upper edge like firs, its lower one like waves."""
    w, h, n = 630, 420, 5
    s = w / n
    top = f"M0 {h * .52}" + "".join(f"l{f(s * .30)} -{h * .1:.1f}h{f(-s * .1)}l{f(s * .17)} -{h * .095:.1f}h{f(-s * .08)}l{f(s * .21)} -{h * .12:.1f}l{f(s * .21)} {h * .12:.1f}h{f(-s * .08)}l{f(s * .17)} {h * .095:.1f}h{f(-s * .1)}l{f(s * .30)} {h * .1:.1f}" for _ in range(n))
    low = f"V{h * .74}" + "".join(f"q{f(-s / 4)} {h * .1:.1f} {f(-s / 2)} 0t{f(-s / 2)} 0" for _ in range(n)) + "z"
    return w, h, rect(0, 0, w, h, "#ffcc00") + path(top + low, "#00843d", width=0)


def marten():
    """Walking to the left, looking back; silver, armed gold. 90 long."""
    paw = lambda x, y: "".join(path(f"M{f(x - 3.500 + i * 2.300)} {y - .5}l-1.800 3.200l2.600 -1.600z", GOLD, width=.4) for i in range(3))
    out = tube([(28, -28), (42, -34), (55, -31), (66, -24)], [6, 9, 9, 2], SILVER, .9)[0]
    out += paw(-28, -1) + paw(34, 0) + paw(-15, 0) + paw(23, 0)
    out += fused([limb([(-14, -20), (-22, -12), (-26, -2)], [8, 5, 4.500]), limb([(27, -20), (36, -11), (36, -1)], [9, 5, 4.500])], SILVER, 1.600)
    out += fused([ring(SILVER, [(-20, -31), (-8, -33), (6, -31), (20, -34), (31, -31), (34, -22), (27, -16), (12, -18), (-4, -17), (-16, -16), (-23, -22)], 0), limb([(-15, -27), (-19, -39), (-14, -47)], [15, 11, 9.500]),
                  limb([(-14, -22), (-13, -11), (-13, -1)], [10, 5.500, 4.800]), limb([(27, -24), (22, -12), (25, -1)], [14, 6, 4.800])], SILVER, 1.600)
    out += tongue_right(6, -45)
    out += path("M-19 -53C-14 -57 -7 -56 -2 -52C2 -50 6 -49 7 -46.500C7 -44 4 -43.500 1 -43.500C-4 -42 -10 -41 -14 -43z", SILVER, width=1) + path("M-13 -55C-14 -60 -10 -62 -7.500 -60C-6 -58 -7 -55 -8.500 -54z", SILVER, width=.9)
    return out + circle(-2.500, -49, 1.100, BLACK) + circle(6.500, -47, 1.300, BLACK) + strokes([(-13, -28), (-9, -23), (-12, -17)], [(25, -30), (20, -23), (24, -16)], width=.7)


def tongue_right(x, y):
    return path(f"M{x - 4} {y}C{x} {y - 1} {x + 2} {y + 3} {x + 6} {y + 1}C{x + 4} {y + 5} {x} {y + 4} {x - 5} {y + 2}z", GOLD, width=.5)


def nail_cross():
    """A cross of nails: four points outwards."""
    return "".join(c.turned(path("M-1.700 0L-1.700 -7H-4V-10H4V-7H1.700V0z", SILVER, width=.6), 90 * i) for i in range(4))


def central_ostrobothnia():
    w, h = 700, 490
    out = rect(0, 0, w, h, BLUE) + put(marten(), w * .5, h * .52, wide=w * .56)
    return w, h, out + "".join(put(nail_cross(), w * x, h * y, h * .13) for x, y in ((.25, .13), (.5, .13), (.75, .13), (.36, .88), (.64, .88)))


def capercaillie():
    """Displaying, to the left: neck up, tail in a fan; black, its comb and claws red. """
    light = "#cfd3da"
    out = "".join(c.turned(path("M0 0C6 -5 26 -7 34 -5C38 -3 38 3 34 5C26 7 6 5 0 0z", BLACK, light, .9), a, 14, -34) for a in (-128, -110, -92, -74, -56, -38, -20, -2))
    out += "".join(c.turned(path("M0 0C4 -3 14 -4 19 -3C21 0 21 1 19 3C14 4 4 3 0 0z", BLACK, light, .8), a, 14, -34) for a in (-120, -98, -76, -54, -32, -10))
    for x, k in ((-4, 0), (9, 1)):  # feathered legs and red feet
        out += tube([(x, -12), (x - 1, -3)], [8, 4], BLACK, 0)[0] + "".join(tube([(x - 1, -3), (x - 1 + dx * .6, .5), (x - 1 + dx, 2.500)], [2.800, 2.300, 1], RED, .5)[0] for dx in (-9, -4.500, 5))
    out += piece(BLACK, [(-26, -58), (-24, -46), (-26, -34), (-22, -20), (-10, -10), (4, -8), (16, -14), (22, -26), (20, -38), (10, -40), (0, -36), (-8, -40), (-12, -52), (-14, -62)], [(-14, -62), (-26, -58)], width=0)
    out += path("M-14 -62C-15 -69 -22 -72 -28 -69C-31 -67 -31 -64 -30 -61L-26 -56L-14 -58z", BLACK, width=0) + path("M-28 -68C-32 -69.500 -35 -67.500 -36 -63.500C-33.500 -64 -32 -63.500 -30 -63z", SILVER, width=.8) + path("M-30 -62.500L-34.500 -60.500L-29 -59.500z", SILVER, width=.8)
    out += path("M-27 -69.500C-26 -73 -20 -73.500 -17 -69C-20 -67 -24 -67 -27 -69.500z", RED, width=.4) + circle(-23.500, -65, 1.300, WHITE) + circle(-23.700, -65, .7, BLACK)
    out += "".join(path(f"M{x} {y}l-4 4l1 -4l-4 2l3 -4z", BLACK, width=0) for x, y in ((-23, -54), (-23.500, -48), (-24, -42)))  # the beard
    out += path("".join(f"M{x} {y}q2.500 3.500 5.500 0" for x, y in ((-22, -50), (-23, -42), (-17, -44), (-21, -34), (-14, -37), (-7, -34), (-18, -26), (-11, -28), (-4, -26), (-12, -19), (-5, -18))), line=light, width=.9)
    return out + path("M0 -33C10 -36 18 -32 24 -20C14 -17 4 -20 -1 -26z", BLACK, light, 1) + path("M3 -28C10 -29 16 -26 20 -21M4 -24C9 -24.500 13 -23 16 -20.500", line=light, width=.8)


def central_finland():
    return 400, 400, rect(0, 0, 400, 400, WHITE) + put(capercaillie(), 200, 200, 300)


def kymenlaakso():
    """A salmon leaps from a net."""
    w, h = 750, 500
    top = h * .62
    out = rect(0, 0, w, h, BLUE) + rect(0, top, w, h - top, WHITE)
    fish = salmon(SILVER, GOLD)
    out += put(fish, w * .5, h * .30, wide=w * .44, turn=38)
    n = 10
    s = w / n
    d = "".join(f"M{f(max(0, i * s))} {f(top if i >= 0 else top - i * s)}L{f(min(w, i * s + h - top))} {f(top + min(w, i * s + h - top) - i * s)}" for i in [j * .5 for j in range(-6, 2 * n)] if i * s + h - top > 0 and top + (-i * s if i < 0 else 0) < h)
    d += "".join(f"M{f(w - max(0, i * s))} {f(top if i >= 0 else top - i * s)}L{f(w - min(w, i * s + h - top))} {f(top + min(w, i * s + h - top) - i * s)}" for i in [j * .5 for j in range(-6, 2 * n)] if i * s + h - top > 0 and top + (-i * s if i < 0 else 0) < h)
    return w, h, out + path(d, line=BLUE, width=8)


def fist(fill=SILVER):
    """Closed round a grip that goes through it from side to side; 22 wide."""
    out = path("M-10 8C-13 2 -12 -6 -8 -9C-3 -13 8 -12 11 -7C13 -2 12 6 9 10C4 14 -6 13 -10 8z", fill, width=1.300)
    out += path("M-7 -9.500C-9 -5 -9 1 -7 5M-2 -11.500C-4 -6 -4 1 -2 6M4 -11.500C2 -6 2 1 4 5.500", line=BLACK, width=1.100)
    return out + path("M-11 5C-8 2 2 3 7 6C10 9 6 12 2 11C-3 10 -8 10 -10 8.500z", fill, width=1.200)


def arm_in_armour():
    """The shoulder low at the left, the elbow at the right, the fist up; its sword points down at the left. 100 high."""
    blade = path("M-4.500 0V-52L0 -62L4.500 -52V0z", SILVER, width=1.200) + path("M0 -3V-52", line="#8a9099", width=.9) + rect(-15, 0, 30, 5, GOLD, 1.200, BLACK) + rect(-3, 5, 6, 26, GOLD, 1.200, BLACK) + circle(0, 34, 5, GOLD, 1.200, BLACK)
    out = c.turned(blade, 206, -7, 2)
    upper, (a, b) = tube([(-46, 66), (-22, 64), (4, 54), (22, 40)], [34, 32, 30, 26], SILVER, 1.400)
    lower, (d, e) = tube([(26, 42), (22, 20), (10, 0)], [30, 24, 17], SILVER, 1.400)
    out += upper + "".join(strokes([a[i], ((a[i][0] + b[i][0]) / 2 - 3, (a[i][1] + b[i][1]) / 2), b[i]], width=1.200) for i in (3, 6, 9, 12))
    out += lower + "".join(strokes([d[i], ((d[i][0] + e[i][0]) / 2, (d[i][1] + e[i][1]) / 2 + 3), e[i]], width=1.200) for i in (6, 9))
    out += path("M8 34C18 24 34 26 42 36C48 48 38 64 24 66C12 64 4 48 8 34z", GOLD, width=1.400) + circle(26, 46, 6, GOLD, 1.200, BLACK) + path("M40 30L52 26L48 40z", GOLD, width=1.300)
    return out + c.turned(fist(), -28, 3, -11)


def bare_arm():
    """The shoulder low at the right, the elbow at the left, the fist up; its curved blade points down at the right."""
    blade = path("M-5 0C-6 -20 -2 -42 16 -60C10 -40 8 -20 5 0z", SILVER, width=1.200) + rect(-15, 0, 30, 5, GOLD, 1.200, BLACK) + rect(-3, 5, 6, 26, GOLD, 1.200, BLACK) + circle(0, 34, 5, GOLD, 1.200, BLACK)
    out = c.turned(blade, 150, 8, 2)
    out += fused([limb([(46, 66), (22, 66), (-4, 58), (-22, 44)], [34, 36, 30, 27]), limb([(-24, 46), (-21, 22), (-8, 0)], [28, 27, 16])], SILVER, 2.600)
    out += strokes([(-34, 48), (-22, 34), (-6, 34)], [(-14, 26), (-10, 16), (-7, 8)], [(4, 72), (20, 78), (36, 76)], [(-10, 46), (4, 50)], line="#6d7480", width=1.400)
    return out + c.turned(c.flipped(fist()), 24, -3, -11)


def north_karelia():
    w, h = 840, 600
    out = rect(0, 0, w, h, RED)
    s = h / 9
    out += rect(0, 0, s * 1.400, h, WHITE)
    for i in range(5):  # the woven border: white diamonds, and red ones between them
        y = s * (2 * i + .5)
        x = s * 1.400
        if i < 4:
            out += path(f"M{f(x)} {f(y)}L{f(x + s)} {f(y + s)}L{f(x)} {f(y + 2 * s)}z", WHITE, width=0)
        out += path(f"M{f(x)} {f(max(0, y - s / 2))}L{f(x - s / 2)} {f(y)}L{f(x)} {f(min(h, y + s / 2))}L{f(x + s / 2)} {f(y)}z", RED, width=0)
    middle = s * 2.400 + (w - s * 2.400) / 2
    out += put(arm_in_armour(), middle - w * .19, h * .60, h * .66) + put(bare_arm(), middle + w * .19, h * .60, h * .66)
    return w, h, out + put(low_crown(GOLD), middle, h * .15, h * .19)


def northern_savonia():
    """A drawn bow in bend, gold; string, arrowhead and feathers silver."""
    w, h = 780, 520
    bow = path("M-14 -48C-10 -54 -4 -52 -2 -46C2 -34 16 -22 16 0C16 22 2 34 -2 46C-4 52 -10 54 -14 48C-10 50 -8 47 -8 43C-8 31 8 20 8 0C8 -20 -8 -31 -8 -43C-8 -47 -10 -50 -14 -48z", GOLD, width=0)
    string = path("M-10.500 -47L-44 0L-10.500 47", line=SILVER, width=2)
    arrow = rect(-44, -1.700, 76, 3.400, GOLD) + path("M46 0L26 -7L30 0L26 7z", SILVER, width=0) + path("M-44 0L-49 -6H-33L-27 0L-33 6H-49z", SILVER, width=0) + path("M-43 -5L-38 0L-43 5M-38 -5L-33 0L-38 5", line="#8a9099", width=.8)
    return w, h, rect(0, 0, w, h, BLACK) + put(string + bow + arrow, w / 2, h / 2, wide=w * .60, turn=-42)


def mermaid():
    """Gold, from the front: her hair loose, her tail in a curl. """
    line = "#3d3000"
    out = tube([(0, 10), (10, 26), (6, 44), (-12, 54), (-28, 46), (-30, 30), (-20, 22)], [22, 20, 16, 12, 8.500, 6, 4], GOLD, 1)[0]
    out += path("M-22 24C-28 20 -30 10 -24 2C-22 8 -19 12 -16 13C-14 10 -9 6 -2 7C-6 13 -12 20 -18 25z", GOLD, width=1) + path("M-24 8L-20 20M-8 9L-18 20M-20 14L-19 21", line=line, width=.8)
    scale_ = "".join(f"M{f(x)} {f(y)}q3 3.500 6 0" for x, y in ((-6, 16), (1, 15), (-2, 21), (5, 20), (0, 27), (8, 26), (4, 32), (10, 31), (0, 38), (7, 37), (-6, 45), (0, 44), (-14, 50), (-8, 49)))
    out += path(scale_, line=line, width=.8)
    hair = path("M-9 -50C-16 -44 -14 -30 -18 -20C-14 -20 -11 -24 -10 -28V-14C-6 -18 6 -18 10 -14V-28C11 -24 14 -20 18 -20C14 -30 16 -44 9 -50C4 -54 -4 -54 -9 -50z", GOLD, width=1)
    arms = [limb([(-11, -22), (-19, -12), (-13, -2), (-9, 4)], [6.500, 5.500, 4.600, 4]), limb([(11, -22), (20, -30), (24, -44)], [6.500, 5.500, 4])]
    out += hair + fused([ring(GOLD, [(-12, -25), (-5, -28), (5, -28), (12, -25), (10, -14), (8, -5), (12, 10), (0, 17), (-12, 10), (-8, -5), (-10, -14)], 0), limb([(0, -24), (0, -34)], [7, 6.500])] + arms, GOLD, 1.800)
    out += "".join(path(f"M{s * 1} -13C{s * 2} -8 {s * 8} -8 {s * 8.500} -15", line=line, width=.9) for s in (-1, 1)) + circle(0, 4, .8, line)
    out += path("M-6.500 -46C-6 -36 -3 -31.500 0 -31.500C3 -31.500 6 -36 6.500 -46C4 -51 -4 -51 -6.500 -46z", GOLD, width=.9) + path("M-6.500 -44C-3 -46 -1 -48 0 -51C1 -48 3 -46 6.500 -44M-4 -42.500h2.400M1.600 -42.500h2.400M0 -42V-38.500M-1.800 -36Q0 -34.800 1.800 -36", line=line, width=.8)
    return out + path("M-12 -44C-12 -36 -15 -30 -16 -24M12 -44C12 -36 15 -30 16 -24", line=line, width=.7) + path("M-12 9C-4 14 4 14 12 9", line=line, width=1)


def cuckoo():
    """Sitting, to the left, gold."""
    line = "#3d3000"
    out = path("M14 2L40 16L37 20L12 10z", GOLD, width=1) + tube([(-2, 9), (-3, 15)], [2, 1.600], GOLD, .7)[0] + tube([(4, 9), (3, 15)], [2, 1.600], GOLD, .7)[0] + path("M-8 16H-1M-2 16H7", line=GOLD, width=2)
    out += path("M-22 -10C-20 -16 -13 -18 -8 -14C-2 -10 10 -8 18 4C14 10 2 12 -6 9C-13 6 -14 0 -14 -5z", GOLD, width=1.100) + path("M-20.500 -12.500L-29 -9.500L-19 -8.500z", GOLD, width=.9) + circle(-15.500, -11.500, 1.200, BLACK)
    return out + path("M-6 -7C4 -8 14 -2 24 10C12 10 -2 6 -6 -7z", GOLD, width=.9) + path("M0 -3L14 6M-1 1L10 7M-12 1h5M-11 4h6", line=line, width=.8)


def paijanne():
    w, h = 428, 570
    return w, h, rect(0, 0, w, h, BLUE) + put(mermaid(), w * .54, h * .56, h * .72) + put(cuckoo(), w * .22, h * .16, wide=w * .32)


def satakunta():
    w, h = 630, 390
    bear = c.bear().replace(c.RED, RED).replace("#9aa0ab", "#5c626d")
    k = h * .92 / 107
    x, y = w * .5, h * .94
    sword = path("M-2.300 0V-40L0 -46L2.300 -40V0z", SILVER, width=.6) + rect(-7, 0, 14, 2.800, GOLD, .6, BLACK) + rect(-1.700, 2.800, 3.400, 11, GOLD, .6, BLACK) + circle(0, 15.500, 2.400, GOLD, .6, BLACK)
    whole = c.turned(sword, -24, -23, -42) + bear + group(low_crown(GOLD, 15), -7, -89) + "".join(tube([(-12, a), (-18, a - 1), (-22, a - 2)], [7, 6, 6], BLACK, 0)[0] for a in (-46, -39)) + "".join(path(f"M-24 {a}l-4 -1l3.500 3z", RED, width=0) for a in (-49, -45, -41))
    whole = c.turned(sword, -24, -23, -42) + whole.replace(c.turned(sword, -24, -23, -42), "")
    return w, h, rect(0, 0, w, h / 2 + .5, BLUE) + rect(0, h / 2, w, h / 2, "#ffd11a") + group(whole, x + 2 * k, y, k) + starred(((w * .22, h * .22), (w * .78, h * .22)), h * .085, SILVER, points=7)


def uusimaa():
    """Two wavy silver bars, a gold boat with a rudder between them."""
    w, h, n = 780, 520, 4
    a = h * .035
    s = w / n

    def bar(y, t):
        top = f"M0 {f(y)}" + "".join(f"q{f(s / 4)} {f(-2 * a)} {f(s / 2)} 0t{f(s / 2)} 0" for _ in range(n))
        return path(top + f"V{f(y + t)}" + "".join(f"q{f(-s / 4)} {f(2 * a)} {f(-s / 2)} 0t{f(-s / 2)} 0" for _ in range(n)) + "z", WHITE, width=0)
    boat = path("M-50 -16C-46 -13 -42 -9 -40 -5C-24 0 24 0 40 -5C42 -9 46 -13 50 -16C50 -2 38 12 26 14H-26C-38 12 -50 -2 -50 -16z", GOLD, width=1.200) + path("M-43 -1C-24 4 24 4 43 -1M-36 6C-20 9 20 9 36 6", line="#3d3000", width=1)
    boat += path("M47 -8L54 -10L56 12L46 14L42 4z", GOLD, width=1.100) + path("M50 -9L30 -14", line=GOLD, width=3)
    return w, h, rect(0, 0, w, h, BLUE) + bar(h * .16, h * .15) + bar(h * .69, h * .15) + put(boat, w / 2, h * .5, h * .19)


# ---------------------------------------------------------------- Norway

def rogaland():
    """A splayed cross with a pointed foot."""
    w, h = 750, 600
    d = "M-17 -38H17L15 -14L40 -17V17L15 14L17 38H7L0 62L-7 38H-17L-15 14L-40 17V-17L-15 -14z"
    return w, h, rect(0, 0, w, h, "#0f5fb4") + group(path(d, WHITE, width=0), w / 2, h * .45, h * .0078)


def more_og_romsdal():
    """White, with the arms: three ships from the front, two above one, mast and yard as a cross."""
    w, h = 960, 600
    blue = "#0f5fb4"
    ship = path("M-19 0C-12 -1 -5 -5 -1.700 -12V-32H-14V-35.500H-1.700V-46H1.700V-35.500H14V-32H1.700V-12C5 -5 12 -1 19 0C16 12 9 18 0 18C-9 18 -16 12 -19 0z", GOLD, width=0)
    shield = path("M-52 -64H52V-20C52 24 26 54 0 68C-26 54 -52 24 -52 -20z", blue, "#0a2a55", 1.500)
    return w, h, rect(0, 0, w, h, WHITE) + group(shield + "".join(group(ship, x, y) for x, y in ((-24, -8), (24, -8), (0, 16))), w / 2, h / 2, h * .0062)


def nordland_boat():
    """The boat of Nordland under sail, to the left; all black."""
    out = path("M-50 24C-52 20 -54 8 -53 -8L-50 -16L-46 -15C-48 -6 -48 4 -45 14L-44 22C-20 28 20 28 40 18C44 10 45 -2 43 -14L49 -12C52 2 50 22 42 32C36 37 -34 38 -42 34C-46 32 -49 28 -50 24z", BLACK, width=0)
    out += path("M-44 -54L50 -54C30 -40 14 -14 18 10L24 22L-4 8C-16 -4 -32 -8 -36 6C-30 -16 -36 -36 -44 -54z", BLACK, width=0) + rect(-2, -66, 4, 92, BLACK) + rect(-46, -56, 98, 4, BLACK)
    return out + path("M0 -66C-8 -70 -14 -60 -24 -65C-18 -58 -10 -58 0 -60z", BLACK, width=0) + path("M44 -20L52 -18L49 30L43 34z", BLACK, width=0)


def nordland():
    return 500, 500, rect(0, 0, 500, 500, "#ffcc00") + put(nordland_boat(), 250, 250, 390, 390)


def oak_leaf(fill, rib):
    """Four lobes on each side. 29 long."""
    side = lambda k: [(-1.500 * k, -3), (-4 * k, -4), (-8 * k, -4), (-8.500 * k, -8), (-6 * k, -9.500), (-3.500 * k, -10), (-8 * k, -11), (-11 * k, -14), (-9 * k, -17.500), (-6 * k, -17), (-3.500 * k, -17), (-7 * k, -19), (-8.500 * k, -23), (-5 * k, -25), (-3 * k, -23.500), (-3.500 * k, -27), (0, -30)]
    return ring(fill, [(0, 0), *side(1), *side(-1)[-2::-1]], 0) + path("M0 1V-23M0 -8L-4 -10.500M0 -8L4 -10.500M0 -15L-4 -17.500M0 -15L4 -17.500", line=rib, width=1)


def agder():
    """An uprooted oak with 13 leaves."""
    w, h, gold = 750, 500, "#ecd08f"
    parts = [limb([(0, 40), (0, 0), (0, -54)], [9, 7.500, 3])]
    leaves = [(0, -52, 0)]
    for s in (-1, 1):
        for y, x1, y1, a in ((22, 34, 6, 62), (4, 42, -18, 55), (-14, 36, -42, 42), (-30, 18, -58, 26)):
            parts.append(limb([(0, y), (s * x1 * .6, y + (y1 - y) * .35), (s * x1, y1)], [5, 3.600, 2]))
            leaves.append((s * x1, y1 + 1, s * a))
        for x, y, a in ((17, 2, 24), (14, -21, 16)):
            parts.append(limb([(0, y + 16), (s * x * .7, y + 8), (s * x, y)], [3, 2.400, 1.600]))
            leaves.append((s * x, y, s * a))
        for q in ([(0, 34), (s * 10, 42), (s * 24, 40), (s * 34, 47)], [(0, 36), (s * 6, 47), (s * 16, 50), (s * 24, 58)]):
            parts.append(limb(q, [7, 5, 3.500, .8]))
    parts.append(limb([(0, 36), (0, 50), (0, 64)], [7, 4, .8]))
    tree = fused(parts, gold, 0, gold) + "".join(c.turned(group(oak_leaf(gold, "#e2001a"), 0, 0, .860), a, x, y) for x, y, a in leaves)
    return w, h, rect(0, 0, w, h, "#e2001a") + put(tree, w / 2, h / 2, h * .84)


def trondelag():
    """White with a gold cross whose arms spread at the ends."""
    w, h, gold = 720, 480, "#ffcd00"
    x, y, a, b = w * .5, h * .44, h * .052, h * .115
    d = f"M{f(x - b)} 0H{f(x + b)}C{f(x + a)} {f(y * .4)} {f(x + a)} {f(y * .6)} {f(x + a)} {f(y - a)}C{f(x + w * .2)} {f(y - a)} {f(w * .85)} {f(y - a)} {w} {f(y - b)}V{f(y + b)}C{f(w * .85)} {f(y + a)} {f(x + w * .2)} {f(y + a)} {f(x + a)} {f(y + a)}C{f(x + a)} {f(h * .7)} {f(x + a)} {f(h * .8)} {f(x + b)} {h}H{f(x - b)}C{f(x - a)} {f(h * .8)} {f(x - a)} {f(h * .7)} {f(x - a)} {f(y + a)}C{f(w * .3)} {f(y + a)} {f(w * .15)} {f(y + a)} 0 {f(y + b)}V{f(y - b)}C{f(w * .15)} {f(y - a)} {f(w * .3)} {f(y - a)} {f(x - a)} {f(y - a)}C{f(x - a)} {f(y * .6)} {f(x - a)} {f(y * .4)} {f(x - b)} 0z"
    return w, h, rect(0, 0, w, h, WHITE) + path(d, gold, "#1a1a1a", 0)


# ---------------------------------------------------------------- Colombia

def amazonas():
    """Green, gold and white (90, 8 and 32 of 130); an archer, a jaguar and a star, black."""
    w, h = 808, 500
    out = bands(w, h, (90, "#1a8a3c"), (8, "#e0b13a"), (32, WHITE))
    man = silhouette(circle(20, -61, 5.500, BLACK).replace("circle", "circle"), limb([(20, -57), (16, -48), (14, -30)], [6, 13, 9]), limb([(14, -30), (30, -26), (30, -14), (30, -2)], [10, 9, 6.500, 5]), limb([(14, -30), (12, -12), (6, -4), (-8, -1)], [10, 8, 6, 4]),
                     limb([(17, -51), (30, -52), (46, -50)], [6, 5, 4]), limb([(15, -51), (4, -52), (15, -53), (24, -52)], [6, 5, 4.500, 4]), "M27 -5H40V0H27z") + circle(20, -62, 5.500, BLACK)
    man += path("M44 -82C54 -70 55 -36 43 -20", line=BLACK, width=2) + path("M44 -82L22 -52L43 -20", line=BLACK, width=.8) + path("M20 -51.500H58", line=BLACK, width=1.500) + path("M66 -51.500L56 -55V-48z", BLACK, width=0)
    cat = silhouette(limb([(-24, -4), (-8, -8), (10, -9), (24, -5)], [13, 13, 11, 13]), limb([(-26, -3), (-36, 1)], [10, 9]), limb([(-22, 0), (-34, 10), (-44, 12)], [8, 5, 4]), limb([(-20, 0), (-28, 12), (-37, 17)], [8, 5, 4]),
                     limb([(26, -3), (36, 4), (46, 2)], [10, 5.500, 4]), limb([(24, -2), (32, 9), (43, 11)], [10, 5.500, 4]), limb([(28, -8), (42, -14), (54, -10), (62, -16)], [4, 3, 2.800, 2])) + path("M-38 -3L-37 -9L-32 -5zM-32 -5L-30 -9L-28 -5z", BLACK, width=0)
    return w, h, out + put(man, w * .2, h * .40, h * .52) + put(c.flipped(cat), w * .78, h * .2, wide=w * .24, flip=True) + group(star(h * .052, BLACK), w * .84, h * .721)


def caqueta():
    """Seven stripes; a white corner with fifteen gold stars around one."""
    w, h = 756, 504
    s = h / 7
    out = bands(w, h, *[(1, "#009a3d" if i % 2 == 0 else WHITE) for i in range(7)]) + rect(0, 0, w * .38, 4 * s, WHITE)
    x, y, r = w * .19, 2 * s, s * 1.500
    return w, h, out + "".join(group(star(s * .24, "#ffc400"), x + r * math.sin(2 * math.pi * i / 15), y - r * math.cos(2 * math.pi * i / 15)) for i in range(15)) + group(star(s * .28, "#ffc400"), x, y)


def casanare():
    w, h = 720, 480
    return w, h, path(f"M0 0H{w}L0 {h}z", "#e30613", width=0) + path(f"M{w} 0V{h}H0z", "#00702f", width=0) + group(star(h * .17, "#ffe600", points=8, inner=.52), w / 2, h / 2)


def eagle_seal(r=100):
    """The eagle of free Cundinamarca of 1813, black, on a white disc."""
    bird = c.eagle(BLACK, BLACK, BLACK, "down").replace("#aeb3bd", "#d9dce1")
    out = circle(0, 0, r, WHITE, 3, BLACK) + circle(0, 0, r * .93, "none", 1.200, BLACK)
    out += put(bird, 0, r * .04, r * 1.080)
    out += put(path("M-9 0H9L6 -9H-6zM-6 -9C-14 -18 -12 -24 0 -26C12 -24 14 -18 6 -9z", BLACK, "#d9dce1", .8), 0, -r * .60, r * .16)
    out += "".join(group(path("M-7 0a7 4.500 0 1 0 14 0a7 4.500 0 1 0 -14 0z", line=BLACK, width=2.200), (i - 2) * 12, r * .74 + abs(i - 2) * -3) for i in range(5))
    return out + curved_text("GOBIERNO LIBRE E INDEPENDIENTE DE CUNDINAMARCA", (0, 0), r * .79, -52, 232, r * .125, BLACK)


def cundinamarca():
    w, h = 750, 500
    return w, h, bands(w, h, (1, "#1fa4e8"), (1, "#ffdd00"), (1, "#e30613")) + group(eagle_seal(), w / 2, h / 2, h * .0021)


def guaviare():
    """Two blue rivers from the corners meet in the middle and go on as one; green between them at the hoist."""
    w, h, blue = 750, 500, "#4a8fe0"
    t = h * .08
    out = rect(0, 0, w, h, WHITE) + path(f"M0 0L{f(w * .46)} {f(h / 2 - t / 2)}H{w}V{f(h / 2 + t / 2)}H{f(w * .46)}L0 {h}V{f(h - t * 1.300)}L{f(w * .40)} {h / 2}L0 {f(t * 1.300)}z", blue, width=0)
    return w, h, out + path(f"M0 {f(t * 1.300)}L{f(w * .40)} {h / 2}L0 {f(h - t * 1.300)}z", "#3faa35", width=0)


def magdalena():
    """Six stripes and thirty stars that together make a star."""
    w, h = 750, 500
    out = bands(w, h, *[(1, "#1f4aa8" if i % 2 == 0 else "#e2202c") for i in range(6)])
    row = lambda y, *xs: [(x, y) for x in xs]
    spots = row(.075, .5) + row(.225, .467, .533) + row(.32, .5) + row(.392, .207, .313, .43, .57, .687, .793) + row(.48, .29, .36, .457, .543, .64, .71) + row(.585, .375, .44, .56, .625) + row(.625, .5) + row(.71, .413, .5, .587) + row(.755, .35, .65) + row(.815, .403, .597) + row(.91, .317, .683)
    assert len(spots) == 30, len(spots)
    return w, h, out + starred([(x * w, y * h) for x, y in spots], h * .042, WHITE)


def norte_de_santander():
    w, h = 720, 480
    return w, h, bands(w, h, (1, "#e30613"), (1, "#111")) + starred(((w * .5, h * .25), (w * .235, h * .5), (w * .765, h * .5), (w * .5, h * .75)), h * .14, "#ffdd00")


def risaralda():
    """Fourteen stars in an arch."""
    w, h = 750, 500
    spots = []
    for i in range(14):
        t = -1 + 2 * i / 13
        u = math.copysign(abs(t) ** .97, t)
        spots.append((w * (.5 + .42 * u), h * (.13 + .70 * abs(u) ** 2.100)))
    return w, h, rect(0, 0, w, h, "#009a3d") + starred(spots, h * .06, WHITE)


def palm(high=60):
    return group(tropics.palm_tree(GREEN, "#7a4b1c", high, 11, high * .4, 5, None, False), 0, 0)


def sucre():
    w, h = 750, 500
    out = bands(w, h, (1, "#3f9f2e"), (1, WHITE))
    form = "M-37 -40H37V34Q37 40 31 40H6L0 45L-6 40H-31Q-37 40 -37 34z"
    inside = rect(-37, -40, 37, 40, WHITE) + "".join(path(f"M{-37 + i * 11} -40h5l-{37 - i * 0} 40h-5z", "#2b4c9b", width=0) for i in range(8)) + rect(0, -40, 40, 40, "#e2202c")
    bull = put(c.beast("#fff", "bull", "#e8e2d2"), -18.500, -19, wide=31)
    horn = put(path("M-14 -6C-10 -12 -2 -8 4 -2C10 4 16 2 18 -6C20 4 14 14 4 13C-6 12 -10 2 -14 -6z", GOLD, width=.8) + "".join(circle(x, y, 3, col, .6, BLACK) for x, y, col in ((-12, -10, GREEN), (-7, -13, "#e88a1a"), (-2, -11, "#fff"), (-15, -5, "#e88a1a"), (3, -7, GREEN))), 18.500, -19, wide=28)
    sea = rect(-37, 0, 74, 46, "#8cc3ec") + rect(-37, 22, 74, 24, "#2f77bd") + path("M-37 25C-24 20 -12 24 -4 32C-12 40 -26 42 -37 40z", "#d9b26a", width=.5) + path("M8 26q4 -2 8 0t8 0t8 0M4 33q4 -2 8 0t8 0t8 0M-2 39q4 -2 8 0t8 0", line="#bfe0f7", width=1)
    boat = path("M10 22H30L27 27H13z", "#7a4b1c", width=.6) + path("M19 21V4L10 19zM21 21V6L31 19z", WHITE, width=.6)
    trees = put(palm(), -26, 16, 28) + put(palm(), -15, 18, 25)
    arms = f'<clipPath id="a"><path d="{form}"/></clipPath><g clip-path="url(#a)">{inside}{bull}{horn}{sea}{trees}{boat}</g>' + path("M-37 0H37M0 -40V0", line=BLACK, width=.9) + path(form, line=BLACK, width=1.400)
    rays = "".join(c.turned(path("M-1.400 -14L0 -23L1.400 -14z", "#ffcc00", width=0), a, 0, -40) for a in range(-84, 90, 12)) + path("M-13 -40A13 13 0 0 1 13 -40z", "#ffcc00", "#a87400", .8)
    return w, h, out + group(rays + arms, w / 2, h * .52, h * .0048)


def vaupes():
    """White over green, with a black leaf of the rubber tree."""
    w, h = 750, 500
    leaf = lambda long, broad: path(f"M0 0C{-broad} {-long * .3} {-broad * .9} {-long * .65} 0 {-long}C{broad * .9} {-long * .65} {broad} {-long * .3} 0 0z", BLACK, width=0)
    whole = c.turned(leaf(24, 6), -65) + c.turned(leaf(29, 6.500), -14) + c.turned(leaf(27, 6.500), 22) + c.turned(leaf(26, 6), 74) + tube([(0, 0), (-3, 10), (-12, 22)], [2, 1.700, 2.200], BLACK, 0)[0]
    return w, h, bands(w, h, (1, WHITE), (1, "#008a2e")) + put(c.turned(whole, 8), w / 2, h * .47, h * .34)


# ---------------------------------------------------------------- Paraguay

def caaguazu():
    w, h = 900, 540
    return w, h, bands(w, h, (1, "#e3262d"), (2, WHITE), (1, "#1f3f9f")) + starred([(w * x, h * y) for x in (.345, .655) for y in (.355, .65)], h * .06, "#1fa038") + group(star(h * .105, "#1fa038"), w / 2, h * .5)


def central():
    """Nineteen blue stars, one for each municipality, on a red bar that they interrupt."""
    w, h = 878, 527
    x = w * .665
    out = rect(0, 0, w, h, WHITE) + rect(x - w * .068, 0, w * .136, h * .225, "#e3001b") + rect(x - w * .068, h * .775, w * .136, h * .225, "#e3001b")
    dx, dy = w * .067, h * .1010
    spots = [(x + (i - (n - 1) / 2) * dx, h / 2 + (row - 2) * dy) for row, n in enumerate((2, 5, 5, 5, 2)) for i in range(n)]
    assert len(spots) == 19
    return w, h, out + starred(spots, h * .046, "#14249c")


def amambay():
    """Red, a green cross edged white; in the first quarter the emblem: hills, a river and a sun."""
    w, h = 720, 540
    x, t, e = w * .385, h * .15, h * .075
    out = rect(0, 0, w, h, "#e2001a")
    for a, colour in ((t / 2 + e, WHITE), (t / 2, "#14532a")):
        out += rect(x - a, 0, 2 * a, h, colour) + rect(0, h / 2 - a, w, 2 * a, colour)
    scene = circle(0, 0, 30, "#a9d8ef") + path("M-30 2L-16 -9L-4 -2L10 -12L30 1A30 30 0 0 1 -30 2z", "#3a8c3f", width=.5) + circle(0, -14, 5, "#ffcc00") + path("M-8 27C-4 18 6 14 0 4L8 3C14 14 6 20 8 28A30 30 0 0 1 -8 27z", "#2f77bd", width=0)
    ring_ = circle(0, 0, 44, WHITE, 1.500, "#14532a") + circle(0, 0, 31, WHITE, 1.500, "#14532a") + scene + curved_text("GOBERNACIÓN DE AMAMBAY", (0, 0), 33.500, -40, 220, 7.500, "#14532a") + starred(((-28, 25), (28, 25), (0, 37.500)), 3.200, "#14532a")
    return w, h, out + group(ring_, (x - t / 2 - e) / 2, (h / 2 - t / 2 - e) / 2, h * .00175)


# ---------------------------------------------------------------- Uruguay

def sun_of_may(r=30, half=False, fill="#ffcc00"):
    n = 32
    rays = ""
    for i in range(n):
        a = 360 * i / n
        if half and 100 < a < 260:
            continue
        rays += c.turned(path(f"M-2 {-r * .5:.1f}L0 {-r}L2 {-r * .5:.1f}z", fill, width=0) if i % 2 == 0 else path(f"M-1.500 {-r * .5:.1f}C-3.500 {-r * .7:.1f} 2.500 {-r * .75:.1f} 0 {-r * .97:.1f}C4 {-r * .75:.1f} -1 {-r * .7:.1f} 1.500 {-r * .5:.1f}z", fill, width=0), a)
    face = circle(0, 0, r * .52, fill, 1.200, "#a87400") + group(path("M-5 -3h3.400M1.600 -3h3.400M0 -3V2L-1.500 2.300M-3.500 5.500Q0 7.500 3.500 5.500M-5.500 -5.500q2 -1.500 4 0M1.500 -5.500q2 -1.500 4 0", line="#7a5400", width=1), 0, 0, r / 32)
    return rays + face


def artigas():
    """White above blue; eight thin bands go through the hole of a red triangle."""
    w, h, blue = 900, 600, "#2a2f9c"
    out = rect(0, 0, w, h, WHITE) + rect(0, h * 2 / 3, w, h / 3, blue)
    s = h * .13 / 8
    thin = "".join(rect(0, h * .20 + i * s, w, s, blue) for i in (0, 2, 4, 6))
    tri = path(f"M{w * .072} 0L{w * .38} {h / 2}L{w * .072} {h}z", "#cf2027", width=0)
    x, y, a, b = w * .135, h * .265, w * .038, h * .1
    hole = f"M{x - a} {y}a{a} {b} 0 1 0 {2 * a} 0a{a} {b} 0 1 0 {-2 * a} 0z"
    return w, h, out + thin + tri + f'<clipPath id="a"><path d="{hole}"/></clipPath><g clip-path="url(#a)">{rect(0, 0, w, h * .5, WHITE)}{thin}</g>'


def honeybee():
    """From above, its head up, with six legs."""
    out = path("M-4 -10L-11 -15L-12 -20M4 -10L11 -15L12 -20M-4 -5L-13 -2L-16 6M4 -5L13 -2L16 6M-3 0L-9 8L-10 16M3 0L9 8L10 16M-2 -17L-5 -23M2 -17L5 -23", line=BLACK, width=1.200)
    out += "".join(path(f"M{s * 3} -8C{s * 12} -12 {s * 22} -4 {s * 21} 4C{s * 18} 8 {s * 9} 2 {s * 3} -4z", "#f7e3b0", "#8a6a00", .8) + path(f"M{s * 3} -4C{s * 10} -2 {s * 15} 7 {s * 13} 12C{s * 10} 13 {s * 5} 6 {s * 2} -1z", "#f7e3b0", "#8a6a00", .8) for s in (-1, 1))
    body = "M-6 0C-8 8 -6 18 0 24C6 18 8 8 6 0z"
    out += path(body, "#f0a818", width=1) + "".join(path(f"M{-w} {y}Q0 {y + 2.500} {w} {y}", line=BLACK, width=2.400) for w, y in ((6.600, 5), (6.600, 10), (5.200, 15), (3.200, 19.500)))
    return out + circle(0, -6, 6.200, "#e8a01a", 1, BLACK) + circle(0, -14.500, 4.300, BLACK) + circle(-3, -15.500, 1.500, "#a33") + circle(3, -15.500, 1.500, "#a33")


def wheat(n=3):
    """Ears on one stalk, with two leaves."""
    out = path("M0 30V0", line=GOLD, width=2.400) + path("M0 26C-8 24 -12 14 -10 4C-5 10 -1 16 0 26zM0 26C8 24 12 14 10 4C5 10 1 16 0 26z", GOLD, width=.7)
    ear = "".join(path(f"M0 {-i * 5}C{s * 2} {-i * 5 - 1} {s * 6} {-i * 5 - 3} {s * 5} {-i * 5 - 9}C{s * 2} {-i * 5 - 7} 0 {-i * 5 - 4} 0 {-i * 5}z", GOLD, width=.7) for i in range(5) for s in (-1, 1)) + path("M0 -23C-3 -26 -2 -31 0 -34C2 -31 3 -26 0 -23z", GOLD, width=.7)
    return "".join(c.turned(ear, a, 0, 2) for a in ((-42, 42, 0) if n == 3 else (0,))) + out


def colonia():
    w, h = 600, 400
    form = "M-50 -60H50V10C50 40 26 60 0 60C-26 60 -50 40 -50 10z"
    inside = rect(-50, -60, 100, 56, "#0072bc") + rect(-50, -4, 50, 66, "#ed1c24") + rect(0, -4, 50, 66, WHITE)
    inside += starred(((2, -50), (28, -44), (-28, -16), (25, -16)), 6, WHITE) + starred(((7, -17),), 3.200, WHITE) + put(wheat(), -23, 19, 40) + put(honeybee(), 23, 20, 38)
    arms = f'<clipPath id="a"><path d="{form}"/></clipPath><g clip-path="url(#a)">{inside}</g>' + path("M-50 -4H50M0 -4V60", line=BLACK, width=.8) + path(form, line=BLACK, width=1)
    return w, h, rect(0, 0, w, h, WHITE) + group(arms, w / 2, h / 2, h * .0052)


def mburucuya():
    """The flower of the passion fruit from the front, three pistils in its middle."""
    out = "".join(c.turned(path("M0 -10C-9 -20 -9 -36 0 -50C9 -36 9 -20 0 -10z", "#3b2a86" if i % 2 else "#4a3aa0", "#1b1246", 1.200) + path("M0 -14V-42", line="#1b1246", width=.8), 36 * i) for i in range(10))
    out += "".join(c.turned(path("M0 -12V-28", line="#c9b8f0" if i % 2 else "#8a5fd0", width=1.300), 9 * i) for i in range(40)) + circle(0, 0, 14, "#6d3fb0", 1, "#1b1246") + circle(0, 0, 9, "#d9c24a", 1, "#5a4a00")
    return out + "".join(c.turned(path("M-1.300 0V-13H1.300V0z", "#5b1a4a", width=0) + circle(0, -14, 3, "#8d2a6a", .7, "#2a0a22"), 120 * i) for i in range(3)) + circle(0, 0, 3, "#9acb3c", .7, "#2a4a0a")


def paysandu():
    w, h = 800, 533
    blue, red = "#0a4fb4", "#e4002b"
    return w, h, bands(w, h, (1, blue), (1, red), (1, blue), (6, WHITE), (1, blue), (1, red), (1, blue)) + put(mburucuya(), w / 2, h / 2, h * .36)


def rio_negro():
    w, h = 900, 600
    blue, pale = "#0a3f8c", "#1fa4e0"
    out = bands(w, h, (3, blue), (4, WHITE), (3, blue))
    x0, x1 = w * .36, w * .70
    n = 4
    s = (x1 - x0) / n
    for y in (.575, .645):
        out += path(f"M{f(x0)} {f(h * y)}" + "".join(f"q{f(s / 4)} {f(-h * .035)} {f(s / 2)} 0t{f(s / 2)} 0" for _ in range(n)) + f"v{f(h * .033)}" + "".join(f"q{f(-s / 4)} {f(h * .035)} {f(-s / 2)} 0t{f(-s / 2)} 0" for _ in range(n)) + "z", pale, width=0)
    out += group(sun_of_may(36), w * .455, h * .43, h * .0029) + put(wheat(1), w * .335, h * .5, h * .34)
    return w, h, out + put(c.anchor(BLACK), w * .615, h * .5, h * .31, turn=24)


def rocha():
    """Blue, red and white; a white shield with battlements, the fort of Santa Teresa, palms and the sun of May."""
    w, h = 900, 600
    out = bands(w, h, (1, "#1420a0"), (1, "#e30613"), (1, WHITE))
    shield = path("M-26 -34V-42H-18V-36H-10.500V-42H-3.500V-36H3.500V-42H10.500V-36H18V-42H26V6C26 24 12 32 0 36C-12 32 -26 24 -26 6z", WHITE, "#333", .8)
    form = "M-20 -17H20V6C20 20 10 26 0 29C-10 26 -20 20 -20 6z"
    fort = path(form, "#ffd23c", "#7a5400", .8) + path("M-20 -2L-6 -9L6 -9L20 -2V8C20 20 10 26 0 29C-10 26 -20 20 -20 8z", "#e8b020", "#7a5400", .7) + path("M-7 -9V-14H-4V-11.500H-1.500V-14H1.500V-11.500H4V-14H7V-9", "#e8b020", "#7a5400", .7) + path("M-3 8V1Q0 -3 3 1V8z", "#7a3d00", width=0)
    fort += path("M-19 4H-4M4 4H19M-18 11H18M-13 18H13M-12 -4V4M12 -4V4M-9 4V11M9 4V11M0 11V18", line="#7a5400", width=.6)

    def tree(s):
        crown = "".join(c.turned(path("M0 0C6 -4 13 -3 17 5C11 2 6 2 0 1.500z", WHITE, "#222", .6), a, s * 42, -27) for a in (-150, -115, -80, -45, -10, 25, 165))
        return tube([(s * 36, 30), (s * 38, 0), (s * 42, -26)], [5, 3.600, 3], "#1420a0", .5)[0] + crown
    sun = group(sun_of_may(24, True), 0, -40)
    return w, h, out + group(sun + tree(-1) + tree(1) + shield + fort + letters("ROCHA", 0, -23.500, 9.500, BLACK, width=36), w / 2, h * .52, h * .0050)


def salto():
    w, h, blue = 900, 600, "#1c5fc0"
    out = rect(0, 0, w, h, blue)
    a, b, y0, up = w * .6, w * .8, h * .765, h * .133
    t = h * .115 / 9
    for i in range(5):
        y = y0 + 2 * i * t
        out += path(f"M0 {f(y)}H{f(a)}L{f(b)} {f(y - up)}H{w}v{f(t)}H{f(b)}L{f(a)} {f(y + t)}H0z", WHITE, width=0)
    line = "#5a3a10"
    oval = "M-32 0a32 43 0 1 0 64 0a32 43 0 1 0 -64 0z"
    inside = rect(-34, -45, 34, 48, WHITE) + rect(0, -45, 34, 48, "#1b2f9b") + rect(-34, 3, 68, 44, "#dfe8ee")
    inside += "".join(c.turned(path("M-2.500 0L-5 -48H5L2.500 0z", "#ffd23c", width=0), k, -15, -8) for k in range(-100, 110, 22)) + path("M-24 -7A9 9 0 0 1 -6 -7z", "#ffb400", width=.5) + path("M-34 3V-6C-26 -9 -8 -9 0 -6V3z", "#2f8a3a", width=0) + path("M-25 -8H-7C-8 -5 -11 -4 -12 -3V0H-10V2H-21V0H-19V-3C-22 -4 -25 -5 -25 -8z", "#4a4f57", width=.6)
    inside += path("M11 2C11 -12 12 -20 12 -26H20C20 -20 21 -12 22 2z", "#d5d9df", "#5b6270", .7) + circle(16, -30, 3.600, "#d5d9df", .7, "#5b6270") + path("M12 -33Q16 -40 20 -33z", "#d5d9df", "#5b6270", .7) + tube([(12, -24), (7, -21), (5, -27)], [3, 2.600, 2], "#d5d9df", .6)[0] + path("M4 -28q-3 -4 0 -6q3 2 1.500 6z", "#d5d9df", "#5b6270", .6) + path("M21 -14q7 0 6 8q-1 6 -4 8q-3 -3 -3 -8z", "#b9bec7", "#5b6270", .7) + path("M14 -20L13 0M17 -22V1", line="#5b6270", width=.5)
    inside += path("M-34 8C-20 4 0 6 34 5V14C10 13 -12 14 -34 16z", "#3f9f4e", width=0) + path("M-34 14C-12 12 12 11 34 12V24C16 26 6 24 -2 20C-12 16 -22 18 -34 18z", "#5fb6c9", width=0) + path("M-6 19C6 24 18 26 34 24V46H-12C-6 38 -4 30 -6 19z", "#e9f6fa", width=0) + path("M0 24L-3 44M7 26L5 46M14 27L14 46M22 27L23 44", line="#7fc3d4", width=1.600) + path("M-34 18C-24 17 -12 17 -6 20C-5 30 -8 38 -14 46H-34z", "#6f7f86", width=.4)
    arms = f'<clipPath id="a"><path d="{oval}"/></clipPath><g clip-path="url(#a)">{inside}</g>' + path("M-32 3H32M0 3V-43", line=line, width=1.200) + path(oval, line="#d9a441", width=3) + path(oval, line=line, width=.7)
    leaves = "".join(c.turned(path("M0 0C-4 -3 -4 -10 0 -14C4 -10 4 -3 0 0z", "#3f9a5a", "#174b2a", .6), side * (a0 + k), side * 41 * math.sin(math.radians(a0)), 6 - 47 * math.cos(math.radians(a0))) for side in (-1, 1) for a0 in range(62, 172, 13) for k in (-52, 28))
    ribbon = path("M-26 -46C-14 -57 14 -57 26 -46L23 -38C12 -48 -12 -48 -23 -38z", "#e58a4a", line, .8) + curved_text("SALTO", (0, 8), 51.500, 73, 107, 8.500, "#3a1a00")
    knot = path("M0 52C-10 46 -18 50 -16 56C-12 60 -4 57 0 52C10 46 18 50 16 56C12 60 4 57 0 52zM-1 53L-10 66L-5 65zM1 53L10 66L5 65z", "#6fb0e6", "#1b4f86", .8)
    out += group(leaves + arms + ribbon + knot, w * .25, h * .40, h * .0041)
    words = "TRABAJO · SABIDURÍA · PRUDENCIA"
    for i, ch in enumerate(words):
        a = 100 - 200 * i / (len(words) - 1)
        if ch != " ":
            out += f'<g transform="translate({f(w * .25)} {f(h * .355)}) rotate({f(a)})">{letters(ch, 0, h * .325, h * .036, "#ffd23c")}</g>'
    return w, h, out


DRAWN = {
    "FI-03": southern_ostrobothnia, "FI-05": kainuu, "FI-07": central_ostrobothnia, "FI-08": central_finland, "FI-09": kymenlaakso, "FI-13": north_karelia, "FI-15": northern_savonia, "FI-16": paijanne, "FI-17": satakunta, "FI-18": uusimaa,
    "NO-11": rogaland, "NO-15": more_og_romsdal, "NO-18": nordland, "NO-42": agder, "NO-50": trondelag,
    "CO-AMA": amazonas, "CO-CAQ": caqueta, "CO-CAS": casanare, "CO-CUN": cundinamarca, "CO-GUV": guaviare, "CO-MAG": magdalena, "CO-NSA": norte_de_santander, "CO-RIS": risaralda, "CO-SUC": sucre, "CO-VAU": vaupes,
    "PY-5": caaguazu, "PY-11": central, "PY-13": amambay,
    "UY-AR": artigas, "UY-CO": colonia, "UY-PA": paysandu, "UY-RN": rio_negro, "UY-RO": rocha, "UY-SA": salto,
}
