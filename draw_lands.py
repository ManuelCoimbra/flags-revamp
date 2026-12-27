#!/usr/bin/env python3
"""Draw flags of regions of Finland, Norway, Argentina, Chile, Colombia, Paraguay, Uruguay, Malaysia, Britain and Russia, after their laws and official descriptions.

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


# ---------------------------------------------------------------- Argentina

def cog(r, teeth, deep, fill, start=0, end=360, width=.55):
    """A cogwheel, whole or from one angle to another; clockwise from the top."""
    step = (end - start) / teeth
    pts = []
    for i in range(teeth):
        a = start + i * step
        for k, q in ((0, r), (width, r), (width, r - deep), (1, r - deep)):
            pts.append((q, a + k * step))
    if end - start < 360:
        pts.append((r - deep, end))
    d, last = "", None
    for q, a in pts:
        x, y = q * math.sin(math.radians(a)), -q * math.cos(math.radians(a))
        d += f"{'L' if d else 'M'}{f(x)} {f(y)}" if q != last else f"A{f(q)} {f(q)} 0 0 1 {f(x)} {f(y)}"
        last = q
    return path(d + ("L0 0z" if end - start < 360 else "z"), fill, width=0)


def flame(long, broad, fill, line=None):
    """A wavy ray from the middle upwards."""
    return path(f"M{f(-broad)} 0C{f(-broad * 1.800)} {f(-long * .35)} {f(broad * .6)} {f(-long * .55)} {f(-broad * .5)} {f(-long)}C{f(broad * 1.900)} {f(-long * .7)} {f(broad * .1)} {f(-long * .35)} {f(broad)} 0z", fill, line or fill, .5 if line else 0)


def laurel(n, r, start, end, size, fill, line=None, stem=None):
    """Leaves in pairs along an arc round 0,0; the angles clockwise from the top."""
    leaf = lambda a: c.turned(path(f"M0 0C{f(-size * .34)} {f(-size * .3)} {f(-size * .3)} {f(-size * .75)} 0 {f(-size)}C{f(size * .3)} {f(-size * .75)} {f(size * .34)} {f(-size * .3)} 0 0z", fill, line or fill, .4 if line else 0), a)
    out, way = "", 1 if end > start else -1
    pts = [(r * math.sin(math.radians(start + (end - start) * i / 20)), -r * math.cos(math.radians(start + (end - start) * i / 20))) for i in range(21)]
    out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts), line=stem or fill, width=size * .09)
    for i in range(n):
        a = start + (end - start) * (i + .3) / n
        x, y = r * math.sin(math.radians(a)), -r * math.cos(math.radians(a))
        out += "".join(group(leaf(a + way * 90 + k), x, y) for k in (-38, 38))
    return out + group(leaf(end + way * 90), *pts[-1])


def cordoba():
    """Red, white and light blue; the sun of the Jesuits, a ring with 16 straight and 16 wavy rays."""
    w, h, gold = 720, 480, "#907449"
    out = rect(0, 0, w / 3 + .5, h, "#9a0c21") + rect(w / 3, 0, w / 3 + .5, h, WHITE) + rect(w * 2 / 3, 0, w / 3, h, "#7bacdf")
    rays = "".join(c.turned(group(path("M-2.700 0L0 -25L2.700 0z", gold, width=0) if i % 2 else flame(22, 1.500, gold), 0, -30), 360 * i / 32) for i in range(32))
    return w, h, out + group(rays + circle(0, 0, 29, "none", 3, gold), w / 2, h / 2, h * .0043)


def catamarca():
    """Light blue and white over red, a gold edge, the sun between two branches of olive with 16 leaves each."""
    w, h, e = 800, 400, 16
    out = rect(0, 0, w, h, "#ffd42a") + rect(e, e, w / 2 - e, h / 2 - e, "#80b3ff") + rect(w / 2, e, w / 2 - e, h / 2 - e, WHITE) + rect(e, h / 2, w - 2 * e, h / 2 - e, "#dd2a1b")
    olive = "#2f4a24"
    branch = path("M-6 40C24 34 46 14 58 -36", line="#594a27", width=2)
    at = [(12, 36), (21, 31.500), (29, 26), (36, 19), (42, 11), (47, 2), (51, -8), (54.500, -19)]
    for i, (x, y) in enumerate(at[:8]):
        a = 68 - i * 7.500
        leaf = path("M0 0C-4 -5 -4 -14 0 -20C4 -14 4 -5 0 0z", olive, width=0)
        out_ = [c.turned(leaf, a - 42, x, y), c.turned(leaf, a + 42, x, y)]
        branch += "".join(out_)
    return w, h, out + group(branch + c.flipped(branch) + sun_of_may(29), w / 2, h / 2, h * .0036)


def plough():
    """A wooden plough with its wheel in front, to the left, brown. 96 wide."""
    brown = "#a8611f"
    out = tube([(-34, 6), (-10, -2), (12, 0), (28, -6)], [5, 6, 7, 6], brown, .8)[0] + tube([(8, 24), (22, 8), (34, -10), (47, -18)], [9, 6.500, 5, 4], brown, .8)[0] + tube([(16, 10), (36, 2), (48, -4)], [5, 4.500, 4], brown, .8)[0]
    out += path("M-20 25C-8 25 -2 12 4 8L16 14C14 22 8 27 -2 27z", brown, width=.8) + tube([(-34, 6), (-42, -10), (-36, -20)], [4.500, 4, 3], brown, .8)[0]
    return out + circle(-38, 17, 8.500, WHITE, 3, brown) + path("M-38 9V25M-46 17H-30", line=brown, width=1.500) + circle(-38, 17, 2.200, brown)


def chaco():
    w, h, gold = 720, 480, "#fcbf49"
    out = rect(0, 0, w / 3 + .5, h, "#008a4b") + rect(w / 3, 0, w / 3 + .5, h, WHITE) + rect(w * 2 / 3, 0, w / 3, h, "#56b9f2")
    stars = "".join(group(star(5, gold), 46 * math.sin(2 * math.pi * i / 25), -46 * math.cos(2 * math.pi * i / 25)) for i in range(25))
    return w, h, out + group(sun_of_may(31, fill="#f0a830"), w / 2, h * .235, h * .0048) + group(stars + put(plough(), 0, 3, wide=68), w / 2, h * .685, h * .0049)


def formosa():
    """The Tropic of Capricorn as a line of laurel, nine stars in the white triangle."""
    w, h, green = 880, 480, "#017934"
    out = rect(0, 0, w, h, "#75acdc") + path(f"M{w * .485} 0H{w * .905}L{w * .695} {h}z", WHITE, width=0)
    y, x0 = h * .27, w * .695
    n = 14
    s = (x0 - w * .06) / n
    pair = lambda x, k: "".join(path(f"M{f(x)} {f(y + q * h * .004)}C{f(x + k * s * .2)} {f(y + q * h * .03)} {f(x + k * s * .7)} {f(y + q * h * .036)} {f(x + k * s * 1.050)} {f(y + q * h * .024)}C{f(x + k * s * .9)} {f(y + q * h * .008)} {f(x + k * s * .5)} {f(y + q * h * .003)} {f(x)} {f(y + q * h * .004)}z", green, width=0) for q in (-1, 1))
    out += "".join(pair(i * s, 1) for i in range(n)) + "".join(pair(w - i * s, -1) for i in range(6))
    return w, h, out + "".join(group(star(h * .024, "#fcc147"), x0 + h * .085 * math.sin(2 * math.pi * i / 9), y - h * .085 * math.cos(2 * math.pi * i / 9)) for i in range(9))


def la_pampa():
    """The national colours with the arms: a caldén, a rider, two lances and ears of wheat under a rising sun."""
    w, h, sky = 700, 450, "#75aadb"
    form = "M-28 -30Q0 -36 28 -30V4C28 24 14 34 0 40C-14 34 -28 24 -28 4z"
    tree = tube([(1, 4), (0, -6), (-1, -12)], [4, 3, 3], "#5a3a1a", .5)[0] + path("M-19 -11C-22 -18 -14 -23 -9 -21C-5 -27 6 -27 9 -22C15 -24 22 -18 19 -11C14 -8 8 -9 4 -10C0 -8 -4 -9 -8 -9C-12 -8 -16 -8 -19 -11z", "#1b6b2e", width=.7)
    rider = silhouette(limb([(-8, 18), (2, 18), (8, 17)], [6, 6, 7]), limb([(-8, 17), (-14, 11)], [5, 3]), limb([(-14, 11), (-18, 14)], [3.600, 2.400]), limb([(-7, 19), (-13, 24), (-17, 23)], [3, 2, 1.500]), limb([(-6, 19), (-9, 26), (-13, 28)], [3, 2, 1.500]), limb([(9, 18), (13, 24), (17, 27)], [4, 2, 1.500]), limb([(8, 19), (9, 26), (14, 29)], [4, 2, 1.500]), limb([(11, 16), (17, 15), (19, 20)], [2, 2, 1]), limb([(1, 16), (0, 8)], [3.500, 4])) + circle(-.5, 4.500, 2.200, BLACK) + path("M-14 6L10 14", line=BLACK, width=.9)
    inside = rect(-30, -38, 60, 42, "#5db3ea") + rect(-30, 4, 60, 40, "#2e8b45") + tree + rider
    arms = f'<clipPath id="a"><path d="{form}"/></clipPath><g clip-path="url(#a)">{inside}</g>' + path(form, line="#a87400", width=2)
    lances = "".join(path(f"M{s * 38} -40L{-s * 30} 52", line="#7a4b1c", width=2) + c.turned(path("M-2.400 0L0 -13L2.400 0z", SILVER, width=.6), s * 36, s * 38, -40) + path(f"M{s * 37} -38l{s * 6} 5l{-s * 3} 1l{s * 3} 4l{-s * 9} -4z", RED, width=0) for s in (-1, 1))
    ears = "".join(put(wheat(1), s * 36, 8, 62, flip=s < 0, turn=6) for s in (-1, 1))
    water = "".join(path(f"M{-20 + i * 2} {44 + i * 4}q5 -3 10 0t10 0t10 0t{10 - i * 4} 0", line="#58b6e8", width=2.400) for i in range(3))
    rays = "".join(c.turned(path("M-2 -11L0 -20L2 -11z", "#ffcc00", width=0), a, 0, -32) for a in range(-80, 90, 16)) + path("M-12 -32A12 12 0 0 1 12 -32z", "#ffcc00", "#a87400", .8)
    return w, h, bands(w, h, (1, sky), (1, WHITE), (1, sky)) + group(lances + rays + ears + arms + water, w / 2, h / 2 + 2, h * .0027)


def rio_negro_ar():
    w, h = 720, 480
    out = bands(w, h, (1, "#0063be"), (1, WHITE), (1, "#009a3b")) + rect(0, 0, w / 3, h / 3, BLACK)
    return w, h, out + "".join(group(star(h * .023, WHITE), w / 6 + h * .108 * math.sin(2 * math.pi * i / 13), h / 6 - h * .108 * math.cos(2 * math.pi * i / 13)) for i in range(13))


def salta():
    """The poncho of Salta, red and black; the arms, a silver star of six points with the sun, amid 23 gold spur wheels."""
    w, h, red = 705, 500, "#8f0f2b"
    out = bands(w, h, (1, red), (1, "#1c1a1a"), (6, red), (1, "#1c1a1a"), (1, red))
    six = star(31, "#e9edf2", points=6, inner=.56)
    arms = '<ellipse cx="0" cy="0" rx="33" ry="42" fill="#62bdf0" stroke="#e8b51e" stroke-width="3.200"/>' + six + sun_of_may(15)
    spur = star(6.200, "#f2c01e", points=6, inner=.55) + circle(0, 0, 1.700, red)
    spurs = "".join(group(c.turned(spur, 360 * i / 23), 48 * math.sin(2 * math.pi * i / 23), -56 * math.cos(2 * math.pi * i / 23)) for i in range(23))
    return w, h, out + group(arms + spurs, w / 2, h / 2, h * .0040)


def neuquen():
    """Light blue, white, light blue; a monkey puzzle before the Lanín, sixteen stars, laurel and the federal star."""
    w, h, sky, green = 790, 480, "#00a3e0", "#0f7a3c"
    out = rect(0, 0, w, h, sky) + rect(w / 3, 0, w / 3, h, WHITE)
    mark = f'<clipPath id="a"><path d="M-46 -6A46 46 0 0 1 46 -6z"/></clipPath><g clip-path="url(#a)">{rect(-50, -56, 100, 60, sky)}{path("M-50 2C-26 -6 -14 -26 -4 -38Q0 -41 4 -38C14 -26 26 -6 50 2V10H-50z", WHITE, "#8fb6cc", .8)}</g>'
    mark += "".join(group(star(5.200, "#f0b323"), 54 * math.sin(math.radians(a)), -6 - 54 * math.cos(math.radians(a))) for a in [-90 + 12 * i for i in range(16)])
    tree = tube([(0, 42), (0, 0), (0, -38)], [5, 3.600, 3], green, 0)[0]
    for s in (-1, 1):
        for y, x, up in ((-38, 20, 3), (-33, 27, 2), (-27, 32, 3), (-19, 29, 5), (-10, 19, 6)):
            tree += tube([(0, y), (s * x * .55, y - 1), (s * x, y + up)], [3.500, 4, 1.500], green, 0)[0] + path("".join(f"M{f(s * x * q)} {f(y - 1 + up * q * q)}l{s * 1.500} {4.500}" for q in (.35, .5, .65, .8)), line=green, width=1.500)
    tree += path("M-15 -40C-10 -47 10 -47 15 -40C8 -37 -8 -37 -15 -40z", green, width=0)
    wreath = laurel(5, 50, 100, 163, 17, green, "#e8c14a") + laurel(5, 50, -100, -163, 17, green, "#e8c14a")
    federal = star(9, "#d2232a", points=8, inner=.45)
    return w, h, out + group(mark + tree + group(wreath, 0, 2) + group(federal, 0, 53), w / 2, h / 2, h * .0036)


def santa_cruz():
    """The sun rises from the sea, with mount Chaltén and the Southern Cross."""
    w, h, blue = 720, 480, "#1b1fb0"
    out = rect(0, 0, w, h, "#3cb8ee")
    x, y, r = w / 2, h * .70, h * .30
    sun = "".join(c.turned(group(flame(r * .72 if i % 2 == 0 else r * .56, r * .1, "#f5f100", "#f5ca00"), 0, -r * .95), -88 + 176 * i / 20) for i in range(21)) + circle(0, 0, r * 1.040, "#f5ca00") + circle(0, 0, r, "#73c5ee") + circle(0, 0, r * .95, "#3f5f9a")
    peaks = path("M-150 20L-128 -32L-104 -46L-84 -44L-62 -72L-48 -80L-42 -112L-28 -138L-14 -146L-2 -132L8 -96L20 -66L34 -40L52 -56L66 -44L84 -30L104 -26L150 20z", "#a14a22", "#5e2410", 1.500)
    peaks += path("M-42 -112L-28 -138L-14 -146L-2 -132L4 -108L-6 -120L-12 -104L-20 -122L-28 -104zM-104 -46L-84 -44L-62 -72L-52 -76L-58 -56L-72 -42L-86 -30L-98 -34L-116 -28zM40 -46L52 -56L66 -44L84 -30L104 -26L88 -18L70 -26L58 -34L48 -32zM-30 -30L-8 -44L10 -30L-4 -22L-20 -20z", WHITE, width=0) + path("M-30 -96L-36 -60L-50 -30M-10 -96L-6 -56M6 -90L10 -50L24 -26", line="#5e2410", width=3)
    out += f'<clipPath id="c"><path d="M0 0H{w}V{f(h * .8)}H0z"/></clipPath><g clip-path="url(#c)">{group(sun, x, y)}</g><clipPath id="a"><circle cx="{x}" cy="{y}" r="{f(r * .95)}"/></clipPath><g clip-path="url(#a)">{group(peaks, x, y, h * .00190)}</g>' + starred(((x + r * .30, y - r * .72), (x + r * .52, y - r * .60), (x + r * .28, y - r * .42), (x + r * .45, y - r * .36)), h * .018, WHITE)
    n = 4
    s = w * 1.080 / n

    def wave(top, colour):
        return path(f"M{f(-w * .04)} {f(top)}" + "".join(f"q{f(s / 4)} {f(-h * .07)} {f(s / 2)} 0t{f(s / 2)} 0" for _ in range(n)) + f"V{h}H{f(-w * .04)}z", colour, width=0)
    waves = "".join(wave(h * q, col) for q, col in ((.70, WHITE), (.765, blue), (.85, WHITE), (.905, blue)))
    return w, h, out + f'<clipPath id="b"><path d="M0 0H{w}V{h}H0z"/></clipPath><g clip-path="url(#b)">{waves}</g>'


def chubut():
    """A blue cogwheel with the dam and an ear of wheat, a rising sun; the mountains, the steppe and the sea as lines."""
    w, h, blue, yellow = 800, 400, "#19649b", "#e5d21f"
    out = rect(0, 0, w, h, "#60b2d5") + rect(0, h * .49, w, h * .026, yellow)
    pts = [(w * (.07 + .1425 * (i - 1)), h * (.25 if i % 2 else .405)) for i in range(9)]
    out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts), line=WHITE, width=h * .055)
    out += path(f"M{-w * .03} {h * .79}" + "".join(f"q{f(w * .0875)} {f(h * .12 * (1 if i % 2 == 0 else -1))} {f(w * .175)} 0" for i in range(6)), line=WHITE, width=h * .05)
    out = f'<clipPath id="b"><path d="M0 0H{w}V{h}H0z"/></clipPath><g clip-path="url(#b)">{out}</g>'
    sun = "".join(c.turned(path("M-1.500 -18L-3.200 -46H3.200L1.500 -18z", yellow, width=0), -90 + 180 * i / 15, 0, -44) for i in range(16)) + circle(0, -44, 20, yellow)
    wheel = cog(60, 16, 9, blue) + circle(0, 0, 40, "#60b2d5")
    dam = path("M-19 5H19V24L10 36C2 32 -12 26 -19 20z", WHITE, blue, 1.200) + path("M-19 9H19M-13 9V22M-7 9V25M-1 9V29M5 9V32M11 9V34", line=blue, width=1.300)
    ear = path("M0 6V-20", line=WHITE, width=2) + "".join(path(f"M0 {f(-10 - i * 7)}C{s * 2} {f(-12 - i * 7)} {s * 7} {f(-15 - i * 7)} {s * 6} {f(-23 - i * 7)}C{s * 2} {f(-20 - i * 7)} 0 {f(-16 - i * 7)} 0 {f(-10 - i * 7)}z", WHITE, blue, .9) for i in range(6) for s in (-1, 1)) + path("M0 -49C-3 -54 -2 -60 0 -66C2 -60 3 -54 0 -49z", WHITE, blue, .9)
    return w, h, out + group(sun + wheel + dam + ear, w / 2, h * .575, h * .0052)


# ---------------------------------------------------------------- Chile

def los_lagos():
    w, h = 720, 480
    return w, h, bands(w, h, (1, "#1a9a1a"), (1, "#0a1fe0")) + starred(((w * .09, h * .155), (w * .25, h * .125), (w * .11, h * .355), (w * .355, h * .355)), h * .072, WHITE)


def los_rios():
    """Three wavy stripes that leave a circle free; twelve stars, one for each commune."""
    w, h = 720, 480
    out, n, s, t = rect(0, 0, w, h, WHITE), 2, w / 2.450, h * .072
    x0 = -s * .06
    for i, colour in enumerate(("#ffcc00", "#0a9a10", "#0a68c8")):
        y = h * (.375 + .112 * i)
        out += path(f"M{f(x0)} {f(y)}" + "".join(f"q{f(s / 4)} {f(-h * .085)} {f(s / 2)} 0t{f(s / 2)} 0" for _ in range(3)) + f"v{f(t)}" + "".join(f"q{f(-s / 4)} {f(h * .085)} {f(-s / 2)} 0t{f(-s / 2)} 0" for _ in range(3)) + "z", colour, width=0)
    out = f'<clipPath id="b"><path d="M0 0H{w}V{h}H0z"/></clipPath><g clip-path="url(#b)">{out}</g>' + circle(w / 2, h / 2, h * .272, WHITE)
    return w, h, out + "".join(group(star(h * .034, "#f5b800"), w / 2 + h * .215 * math.sin(math.pi * i / 6), h / 2 - h * .215 * math.cos(math.pi * i / 6)) for i in range(12))


def magallanes():
    """The Southern Cross above six peaks."""
    w, h = 720, 480
    n, a, b, t = 6, h * .67, h * .80, h * .045
    s = w / (n - .1)
    x0 = -s * .55
    zig = lambda up: f"M{f(x0)} {f(b - up)}" + "".join(f"L{f(x0 + (i + .5) * s)} {f(a - up)}L{f(x0 + (i + 1) * s)} {f(b - up)}" for i in range(n + 1)) + f"V{h}H{f(x0)}z"
    low = path(zig(0), WHITE, width=0) + path(zig(-t), "#fdcb00", width=0)
    out = rect(0, 0, w, h, "#0000cc") + f'<clipPath id="b"><path d="M0 0H{w}V{h}H0z"/></clipPath><g clip-path="url(#b)">{low}</g>'
    return w, h, out + starred(((w * .225, h * .145), (w * .57, h * .12), (w * .125, h * .43), (w * .34, h * .51)), h * .082, WHITE, turn=-14) + group(star(h * .037, WHITE, turn=-14), w * .39, h * .215)


# ---------------------------------------------------------------- Malaysia

def crescent(r, shift, r2, fill=WHITE):
    """The horns to the right: a disc of radius r less one of radius r2, whose centre is shifted."""
    x = (r * r - r2 * r2 + shift * shift) / (2 * shift)
    y = math.sqrt(r * r - x * x)
    return path(f"M{f(x)} {f(-y)}A{r} {r} 0 1 0 {f(x)} {f(y)}A{r2} {r2} 0 {int(x > shift)} 1 {f(x)} {f(-y)}z", fill, width=0)


def sarawak():
    w, h, k = 800, 400, 400 / 36
    d = lambda *p: path("M" + "L".join(f"{f(x * k)} {f(y * k)}" for x, y in p) + "z", "@", width=0)
    out = rect(0, 0, w, h, "#ffcc00") + d((0, 0), (21, 0), (72, 25.500), (72, 36)).replace("@", BLACK) + d((0, 0), (72, 36), (51, 36), (0, 10.500)).replace("@", "#cc0000")
    return w, h, out + group(star(7.500 * k, "#ffcc00", points=9, inner=.4, turn=180), w / 2, h / 2)


def terengganu():
    w, h = 800, 400
    k = h * 2 / 3 * 5 / 6 / 120
    return w, h, rect(0, 0, w, h, WHITE) + rect(h / 6, h / 6, w - h / 3, h * 2 / 3, BLACK) + group(crescent(60, 20, 59) + group(star(40, WHITE, turn=90), 30, 0), w / 2 - 5 * k, h / 2, k)


def selangor():
    w, h, red, yellow = 800, 400, "#cc0000", "#ffcc00"
    out = rect(0, 0, w, h, yellow) + rect(0, 0, w / 2, h / 2, red) + rect(w / 2, h / 2, w / 2, h / 2, red)
    return w, h, out + group(crescent(29, 11, 28) + group(star(17, WHITE, turn=90), 17, 0), w / 2 * .49, h / 4, h / 144)


def kelantan():
    """Two spears and two krises, a star and a crescent, white on red."""
    w, h = 800, 400
    out = c.turned(crescent(56, 19, 51), -90)
    for s in (-1, 1):
        out += path(f"M{s * 34 - 2.200} 10V-72H{s * 34 + 2.200}V10L{s * 34} 14z", WHITE, width=0) + path(f"M{s * 34} -106C{s * 34 - 8} -94 {s * 34 - 7} -88 {s * 34 - 3} -82L{s * 34 - 5} -76H{s * 34 + 5}L{s * 34 + 3} -82C{s * 34 + 7} -88 {s * 34 + 8} -94 {s * 34} -106z", WHITE, width=0)
        out += path(f"M0 -4C{s * 14} -10 {s * 22} -20 {s * 38} -26L{s * 50} -38L{s * 44} -44C{s * 50} -46 {s * 56} -52 {s * 56} -60L{s * 54} -70C{s * 62} -70 {s * 68} -62 {s * 76} -64C{s * 84} -66 {s * 92} -70 {s * 101} -66C{s * 96} -62 {s * 92} -60 {s * 93} -56C{s * 88} -56 {s * 86} -54 {s * 86} -48C{s * 78} -52 {s * 72} -46 {s * 68} -40C{s * 64} -34 {s * 58} -30 {s * 52} -30C{s * 34} -14 {s * 18} -6 0 -4z", WHITE, "#cc0000", 1.200)
    return w, h, rect(0, 0, w, h, "#cc0000") + group(out + group(star(27, WHITE), 0, -52), w / 2, h / 2 + h * .085, h * .0036)


def open_crown(fill, line):
    """An old open crown of three leaves on tall points, wider above. 77 wide, 56 high, its foot at 0."""
    out = path("M-26 0L-34 -39L-31 -40L-14 -20L-2.500 -44H2.500L14 -20L31 -40L34 -39L26 0C14 4 -14 4 -26 0z", fill, width=0)
    for x, y in ((-33, -40), (0, -43), (33, -40)):
        out += group("".join(circle(a, b, 4.800, fill) for a, b in ((-5.500, -2), (5.500, -2), (0, -8.500))) + path("M-4 -6H4L2.500 4H-2.500z", fill, width=0), x, y)
    return out + path("M-24.500 -9C-12 -15 12 -15 24.500 -9M-11 -18L0 -13L11 -18", line=line, width=1.600) + group(path("M0 -4.500L4.500 0L0 4.500L-4.500 0z", fill, line, 1.400), 0, -19) + path("M-29 -14L-26 -19M29 -14L26 -19", line=line, width=1.400)


def cambridgeshire():
    """UK Flag Registry, 1 February 2015, by Brady Ells: two wavy bars in Cambridge's light blue between three gold crowns on blue."""
    blue, out = "#003da5", ""
    for y in (94, 134):
        edge = [(x, y - 7.500 * math.cos(math.radians((x - 72) * 360 / 108))) for x in range(0, 361, 6)]
        out += path("M" + "L".join(f"{x} {f(v - 10)}" for x, v in edge) + "L" + "L".join(f"{x} {f(v + 10)}" for x, v in reversed(edge)) + "z", "#8cb8ad", width=0)
    crowns = "".join(group(open_crown("#ffd700", blue), x, y) for x, y in ((73, 66), (287, 66), (180, 205)))
    return 360, 216, rect(0, 0, 360, 216, blue) + out + crowns


def buryatia():
    """Law 2324-III of 2 July 2007: blue, white and yellow, 2:1:1; at the hoist on the blue the soyombo of moon, sun and hearth, gold."""
    gold = "#fcd900"
    moon = path("M-48 -4C-47 76 47 76 48 -4C36 54 -36 54 -48 -4z", gold, width=0)
    hearth = path("M0 -37C-14 -37 -19 -46 -18 -55C-17 -62 -13 -65 -13 -71C-9 -68 -8 -63 -8 -58C-6 -64 -4 -70 0 -82C4 -70 6 -64 8 -58C8 -63 9 -68 13 -71C13 -65 17 -62 18 -55C19 -46 14 -37 0 -37z", gold, width=0)
    hearth += path("M-5 -45C-10 -50 -8 -56 -6 -59C-5 -55 -3 -53 -2 -51C-2 -56 -1 -60 0 -64C1 -60 2 -56 2 -51C3 -53 5 -55 6 -59C8 -56 10 -50 5 -45C2 -43 -2 -43 -5 -45z", "#0039a6", width=0)
    return 640, 320, bands(640, 320, (2, "#0039a6"), (1, WHITE), (1, gold)) + group(circle(0, 0, 34, gold) + moon + hearth, 160, 94)


def mordovia():
    """Constitutional law of 1995, 2:3 since 20 May 2008: dark red, white and dark blue, 1:2:1; in the middle the sign of the sun, four parts of two rays."""
    red = "#b31234"
    ray = path("M0 -5L-25 -30V-75L0 -50L25 -75V-30z", red, width=0)
    return 600, 400, bands(600, 400, (1, red), (2, WHITE), (1, "#00007f")) + group("".join(c.turned(ray, a) for a in (0, 90, 180, 270)), 300, 200)


def murmansk():
    """Law 491-01-ZMO of 1 July 2004: blue over red, 4:1; on the blue the northern lights, gold, two fifths of the flag wide."""
    n, out = 23, []
    for i in range(2 * n + 1):  # tips and the dips between them
        t = i / n - 1
        out.append((300 + 199 * t, 107 + 90 * abs(t) ** 1.900) if i % 2 == 0 else (300 + 180 * t, 160 + 82 * abs(t) ** 2.100))
    low = "L456 264C462 252 440 240 390 240C362 180 238 180 210 240C160 240 138 252 144 264z"
    return 600, 400, bands(600, 400, (4, "#3b5c9c"), (1, "#d8322a")) + path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in out) + low, "#ffe800", width=0)


def imperial_crown(dark="#9a6a00"):
    """A closed crown of two halves with a high arch between them and a cross. 168 wide, 138 high, its foot at 0."""
    out = path("M-60 -24C-92 -46 -96 -92 -62 -98C-34 -102 -14 -84 -9 -30zM60 -24C92 -46 96 -92 62 -98C34 -102 14 -84 9 -30z", GOLD, dark, 2.500)
    out += path("M-11 -26C-16 -62 -12 -96 0 -108C12 -96 16 -62 11 -26z", GOLD, dark, 2.500) + path("M-20 -44C-24 -66 -36 -84 -56 -88M20 -44C24 -66 36 -84 56 -88M-34 -36C-46 -58 -58 -66 -76 -70M34 -36C46 -58 58 -66 76 -70", line=dark, width=2.500)
    out += "".join(circle(x, y, 4.500, "#ffe27a", 1.500, dark) for x, y in ((-46, -66), (-62, -52), (-34, -82), (46, -66), (62, -52), (34, -82), (0, -84), (0, -64), (0, -45)))
    out += path("M-66 -26C-24 -36 24 -36 66 -26L60 0C22 -8 -22 -8 -60 0z", GOLD, dark, 2.500) + "".join(circle(x, y, 5.500, fill, 1.500, dark) for x, y, fill in ((-46, -15, "#fff"), (-24, -19, "#d2141e"), (0, -20.500, "#fff"), (24, -19, "#d2141e"), (46, -15, "#fff")))
    return out + circle(0, -113, 6, GOLD, 2, dark) + path("M-3 -119V-125H-9V-131H-3V-138H3V-131H9V-125H3V-119z", GOLD, dark, 1.800)


def kaluga():
    """Law of 30 January 2004: red, white and green, the white a sixth of the height; on the red the gold crown of the arms of Kaluga."""
    return 600, 400, bands(600, 400, (5, "#e30000"), (2.200, WHITE), (5, "#00a651")) + group(imperial_crown(), 300, 153, 1)


def amur():
    """Law 145-OZ of 26 April 1999: red, and a third of blue below, between them a white wave like a river's."""
    edge = lambda y: [(x, y - 11 * math.sin(math.radians((x + 20) * 360 / 172))) for x in range(0, 601, 6)]
    line = lambda points: "L".join(f"{x} {f(y)}" for x, y in points)
    return 600, 400, rect(0, 0, 600, 400, "#e30000") + path(f"M{line(edge(267))}L600 400H0z", WHITE, width=0) + path(f"M{line(edge(300))}L600 400H0z", "#0061c8", width=0)


def khabarovsk():
    """Law of 14 July 1994: white over light blue, a green triangle at the hoist, a third of the flag long."""
    return 600, 400, rect(0, 0, 600, 200, WHITE) + rect(0, 200, 600, 200, "#005bb5") + path("M0 0L200 200L0 400z", "#005c38", width=0)


def chukotka():
    """Law 41-03 of 1997: blue, a white triangle at the hoist, on it a disc of the flag of Russia in a broad gold ring."""
    disc = path("M-46.500 -17A49.500 49.500 0 0 1 46.500 -17z", WHITE, width=0) + path("M-46.500 -17H46.500A49.500 49.500 0 0 1 46.500 17H-46.500A49.500 49.500 0 0 1 -46.500 -17z", "#0036a7", width=0) + path("M-46.500 17A49.500 49.500 0 0 0 46.500 17z", "#d62718", width=0)
    return 600, 400, rect(0, 0, 600, 400, "#0036a7") + path("M0 0L345 200L0 400z", WHITE, width=0) + group(circle(0, 0, 83, "#fbd305") + circle(0, 0, 50, WHITE) + disc, 115, 200)


def komi():
    """Law XII-20/3 of 6 June 1994, 2:3 since December 1997: blue, green and white, equal."""
    return 600, 400, bands(600, 400, (1, "#0000ff"), (1, "#009900"), (1, WHITE))


def kalkara():
    """Since 2009: yellow over blue, a flame rising from the line between them, a green border around it. The name means lime kiln."""
    fire = "#e2231a"
    tongues = path("M-60 -92C-66 -70 -52 -60 -57 -42C-62 -24 -64 -6 -58 10C-52 26 -20 30 0 36C20 30 52 26 58 10C64 -6 62 -24 57 -42C54 -58 64 -70 60 -90C54 -78 44 -72 44 -54C40 -66 46 -88 40 -112C30 -98 32 -82 26 -66C18 -84 28 -106 20 -128C12 -112 10 -100 8 -88C4 -104 6 -128 0 -146C-6 -126 -4 -110 -10 -92C-14 -104 -10 -116 -20 -130C-28 -108 -16 -88 -26 -68C-32 -82 -30 -98 -40 -110C-46 -90 -38 -70 -44 -54C-46 -70 -54 -80 -60 -92z", fire, "#7a0d08", 2)
    tongues += path("M-44 -30C-48 -10 -46 6 -34 14C-36 0 -30 -14 -34 -36C-38 -26 -40 -34 -44 -30zM44 -30C48 -10 46 6 34 14C36 0 30 -14 34 -36C38 -26 40 -34 44 -30zM-22 -48C-28 -24 -18 -4 -22 18C-14 22 -10 20 -8 12C-12 -8 -16 -26 -22 -48zM22 -50C28 -26 18 -4 22 18C14 22 10 20 8 12C12 -8 16 -28 22 -50zM0 -66C-8 -44 2 -20 -4 0C-10 16 -6 28 0 29C6 28 10 16 4 0C-2 -20 8 -44 0 -66z", "#ffd800", "#a8480a", 1)
    return 600, 360, rect(0, 0, 600, 360, "#009a00") + rect(27, 27, 546, 153.500, "#ffe600") + rect(27, 180, 546, 153, "#0a1fe0") + group(tongues, 300, 178)


def peacock_in_sheaf():
    """A blue peacock that spreads its tail, on a yellow sheaf with a red ribbon. 108 wide, 168 high, its middle on 0."""
    blue, dark, out = "#1033e6", "#06124d", ""
    for a in (-104, 104, -78, 78, -52, 52, -26, 26, 0):
        out += c.turned(path("M-5 0L-13 -44C-15 -60 15 -60 13 -44L5 0z", blue, dark, 1.500) + path("M-4.500 -45C-4.500 -52 4.500 -52 4.500 -45C4.500 -37 -4.500 -37 -4.500 -45z", "#f0c419", dark, 1.200) + circle(0, -45, 2.500, dark), a, 0, -28)
    out += path("M-15 0C-18 -22 -10 -32 -6 -40C-10 -48 -4 -56 2 -54C6 -54 8 -50 7 -46C7 -34 18 -22 15 0z", "#2a52ff", dark, 1.500) + path("M-6 -50L-14 -46L-6 -45z", "#f0c419", dark, .8) + circle(-1, -49, 1.600, WHITE) + strokes([(0, -54), (-3, -61)], [(2, -54), (2, -62)], [(4, -53), (7, -60)], line=dark, width=1.500)
    straw = path("M-46 6C-46 -4 -38 -6 -34 -2C-32 -9 -22 -10 -18 -5C-15 -12 -5 -12 -2 -7C2 -12 12 -12 16 -6C20 -11 30 -10 33 -3C38 -7 47 -4 46 6C44 20 16 24 14 42C15 54 20 66 24 78H-24C-20 66 -15 54 -14 42C-16 24 -44 20 -46 6z", "#ffe100", "#6b5200", 1.500)
    straw += strokes([(-32, 6), (-14, 24), (-8, 40), (-12, 76)], [(-12, 4), (-6, 22), (-3, 40), (-4, 76)], [(12, 4), (6, 22), (3, 40), (4, 76)], [(32, 6), (14, 24), (8, 40), (12, 76)], line="#8a6a00", width=1.200)
    return out + straw + rect(-16, 39, 32, 6, "#e0141c", 1) + group(c.bow("#e0141c"), 0, 42, 1.200)


def paola():
    """Since 20 July 1996: white with three blue peacocks on yellow sheaves; above on red three yellow spirals joined together, as in the Hal Saflieni Hypogeum."""
    spiral = lambda x, start, turn: [(x + (4 + 35 * t / 60) * math.cos(math.radians(start + turn * t * 18)), 51 + (4 + 35 * t / 60) * math.sin(math.radians(start + turn * t * 18))) for t in range(0, 61)]
    line = lambda points: path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in points), line="#ffe600", width=5.500)
    out = rect(0, 0, 600, 360, WHITE) + rect(0, 0, 600, 102, "#ee1c1c") + "".join(line(spiral(x, 90, 1)) for x in (100, 300, 500))
    out += "".join(path(f"M{x} 90C{x + 60} 90 {x + 130} 12 {x + 200} 12", line="#ffe600", width=5.500) for x in (100, 300))
    return 600, 360, out + "".join(group(peacock_in_sheaf(), x, y, .98) for x, y in ((127, 200), (473, 200), (300, 274)))


def british_antarctic_territory():
    """Since 21 April 1998: white, the Union Flag in the corner, and the arms of 1963, on which a lion on grass and an emperor penguin on ice hold the shield; the ship Discovery on the helmet."""
    navy, red, ice, line = "#012169", "#c8102e", "#8fb8e8", 1.100
    jack = rect(0, 0, 300, 150, navy) + path("M0 0L300 150M300 0L0 150", line=WHITE, width=30)
    for x, y, dx, dy in ((0, 0, 150, 75), (300, 150, -150, -75), (300, 0, -150, 75), (0, 150, 150, -75)):  # the red of St Patrick lies to one side, and turns with each arm
        n = -10 / math.hypot(1, .5) * (1 if dx > 0 else -1) * (1 if dy > 0 else -1) * (1 if dx * dy > 0 else -1)
        side = n * .5 * (1 if dx * dy > 0 else -1), n * -1
        jack += path(f"M{x} {y}L{x + dx} {y + dy}L{f(x + dx + side[0])} {f(y + dy + side[1])}L{f(x + side[0])} {f(y + side[1])}z", red, width=0)
    jack = f'<clipPath id="corner"><path d="M0 0h300v150H0z"/></clipPath><g clip-path="url(#corner)">{jack}</g>'
    jack += rect(125, 0, 50, 150, WHITE) + rect(0, 50, 300, 50, WHITE) + rect(135, 0, 30, 150, red) + rect(0, 60, 300, 30, red)
    # the ground: grass under the lion, ice under the penguin
    ground = path("M500 336C540 304 600 296 655 300V384C600 384 540 378 500 356z", "#1b8a2f", BLACK, line) + path("M655 300C720 300 780 312 806 340L810 360C770 376 710 384 655 384z", WHITE, BLACK, line)
    ground += path("M500 340C540 366 600 370 655 370V384C600 384 540 378 500 358z", GOLD, BLACK, .8) + path("M655 370C715 370 770 362 810 344V360C770 376 715 384 655 384z", ice, BLACK, .8)
    ground += path("M690 318C715 326 745 326 770 336C740 342 710 338 690 318z", "#cfd6de", width=0)
    # the shield: waves, and on a red wedge a torch with rays
    form = "M591 173H720V268C720 302 684 325 655.500 337C627 325 591 302 591 268z"
    wave = lambda y: "M585 {0}q8 -7 16 0t16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0v12q-8 7 -16 0t-16 0 -16 0 -16 0 -16 0 -16 0 -16 0 -16 0 -16 0z".format(y)
    shield = path(form, WHITE) + '<clipPath id="shield"><path d="' + form + '"/></clipPath><g clip-path="url(#shield)">' + "".join(path(wave(y), navy, width=0) for y in (187, 211, 235)) + "</g>"
    shield += path("M611 173H700L655.500 314z", red, width=0)
    rays = "".join(c.turned(path(f"M-1.500 -14L0 {-r}L1.500 -14z", GOLD, width=0), a) for a, r in ((-90, 26), (-68, 30), (-46, 34), (-23, 30), (0, 30), (23, 30), (46, 34), (68, 30), (90, 26), (-125, 22), (125, 22)))
    shield += group(rays, 655.500, 205) + path("M648 221H663L658.500 290H652.500z", GOLD, "#7a5200", .8) + path("M644 217H667V223H644z", GOLD, "#7a5200", .8)
    shield += path("M646 217C640 206 650 202 649 192C656 196 657 188 657 184C664 192 662 199 666 203C668 209 667 214 664 217z", "#ffd75e", "#b45309", .8) + path(form, "none", BLACK, 1.600)
    lion = f'<g transform="translate(541 236) scale(-1 1)">{put(c.lion(tongue=red), 0, 0, high=206)}</g>'
    # the penguin looks at the shield: black back, white front, yellow at the neck
    bird = path("M733 146C726 178 716 214 722 250C726 282 744 306 768 330L797 326C800 280 792 236 776 196C770 172 764 152 752 142z", WHITE, BLACK, line)
    bird += path("M722 128L738 142C752 140 764 152 768 172C786 208 800 262 797 326L786 318C782 298 778 286 772 272C764 240 762 210 764 188C752 186 742 176 738 164C736 154 732 148 722 128z", BLACK, width=0)
    bird += path("M738 160C742 178 754 188 770 186C770 178 768 170 762 164C756 172 744 170 738 160z", "#f5b81c", width=0) + path("M712 118L744 141L738 151z", red, BLACK, .6) + circle(748, 151, 2, WHITE)
    bird += path("M764 190C748 222 746 262 776 316C782 284 784 226 764 190z", "#22262e", WHITE, 1.200) + "".join(path(f"M{x} {y}l-14 4 4 4 -6 5 10 0 -1 5 12 -6z", BLACK, width=0) for x, y in ((756, 318), (782, 326)))
    # helmet, mantling and the ship
    leaf = "M632 150C612 128 596 142 590 126C584 108 562 108 554 104C560 122 574 122 578 128C566 134 566 142 572 146C586 144 592 154 584 162C596 170 618 168 634 172z"
    mantle = path(leaf, WHITE, BLACK, line) + path("M554 104C548 96 558 92 572 98C584 100 580 110 576 112C568 108 560 108 554 104zM584 162C590 152 606 152 612 160C604 168 592 168 584 162z", navy, BLACK, .7)
    mantle += path("M598 116C604 100 616 106 612 120C620 118 626 128 620 138C610 138 598 130 598 116z", WHITE, BLACK, line)
    crest = mantle + f'<g transform="translate(1311 0) scale(-1 1)">{mantle}</g>'
    crest += path("M614 134C622 116 688 116 696 134L700 164C690 178 676 170 655 186C634 170 620 178 612 164z", SILVER, BLACK, line) + path("M634 138L668 132L664 168L640 160z", "#1c2028", BLACK, .8) + path("M610 130C630 122 650 136 668 126C680 120 692 122 700 128L698 136C680 130 660 142 640 136C628 132 620 134 612 138z", GOLD, BLACK, .8)
    crest += path("M592 84C606 96 612 100 620 108H692C694 102 696 98 700 94C660 100 624 98 592 84z", BLACK, width=0) + path("M600 92C640 102 670 100 698 96", line=GOLD, width=1.600) + path("M614 109C640 104 670 114 696 108L692 118C670 120 640 114 618 118z", ice, BLACK, .7)
    crest += "".join(rect(x - 1.500, y, 3, 98 - y, GOLD) + "".join(path(f"M{x - 9} {q}H{x + 9}", line=GOLD, width=3.200) for q in range(y + 8, 90, 11)) for x, y in ((631, 54), (658, 47), (684, 64))) + path("M592 84L631 56L658 48L684 65L702 92", line="#5b6472", width=.8) + rect(696, 70, 13, 8, navy) + rect(696, 70, 6, 4, red)
    ribbon = path("M548 336C566 334 574 342 572 350C626 366 684 366 738 350C736 342 744 334 762 336C770 352 764 366 754 372C690 386 620 386 556 372C546 366 540 352 548 336z", GOLD, BLACK, line)
    ribbon += "".join(letters(char, 655 + 7.600 * (i - 10.500), 375 - .0016 * (7.600 * (i - 10.500)) ** 2, 12, red, f"rotate({f(-.19 * (7.600 * (i - 10.500)) )} {f(655 + 7.600 * (i - 10.500))} 371)") for i, char in enumerate("RESEARCH-AND-DISCOVERY"))
    return 600, 300, rect(0, 0, 600, 300, WHITE) + jack + f'<g transform="scale(.6993)">{ground}{lion}{shield}{group(crest, 0, -7)}{bird}{ribbon}</g>'


DRAWN = {
    "AQ-XGB": british_antarctic_territory,
    "MT-21": kalkara, "MT-39": paola,
    "RU-MUR": murmansk, "RU-KLU": kaluga, "RU-AMU": amur, "RU-KHA": khabarovsk, "RU-CHU": chukotka, "RU-KO": komi,
    "RU-BU": buryatia, "RU-MO": mordovia,
    "GB-CAM": cambridgeshire,
    "FI-03": southern_ostrobothnia, "FI-05": kainuu, "FI-07": central_ostrobothnia, "FI-08": central_finland, "FI-09": kymenlaakso, "FI-13": north_karelia, "FI-15": northern_savonia, "FI-16": paijanne, "FI-17": satakunta, "FI-18": uusimaa,
    "NO-11": rogaland, "NO-15": more_og_romsdal, "NO-18": nordland, "NO-42": agder, "NO-50": trondelag,
    "CO-AMA": amazonas, "CO-CAQ": caqueta, "CO-CAS": casanare, "CO-CUN": cundinamarca, "CO-GUV": guaviare, "CO-MAG": magdalena, "CO-NSA": norte_de_santander, "CO-RIS": risaralda, "CO-SUC": sucre, "CO-VAU": vaupes,
    "PY-5": caaguazu, "PY-11": central, "PY-13": amambay,
    "AR-X": cordoba, "AR-K": catamarca, "AR-H": chaco, "AR-P": formosa, "AR-L": la_pampa, "AR-R": rio_negro_ar, "AR-A": salta, "AR-Q": neuquen, "AR-Z": santa_cruz, "AR-U": chubut,
    "CL-LL": los_lagos, "CL-LR": los_rios, "CL-MA": magallanes, "MY-13": sarawak, "MY-11": terengganu, "MY-10": selangor, "MY-03": kelantan,
    "UY-AR": artigas, "UY-CO": colonia, "UY-PA": paysandu, "UY-RN": rio_negro, "UY-RO": rocha, "UY-SA": salto,
}
