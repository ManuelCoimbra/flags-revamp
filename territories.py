"""The eight territories themselves: the arms that the law of 8 May 1935 gave them, and the flags they were to have.

The arms are law (Portaria 8098). A flag never was: in 1965 Almeida Langhans proposed Portugal's own with the shield of
the province in its lower corner, and that was not approved. Macau's government flew its arms on sky blue from 1976 to
1999. So the arms stand here on a white cloth, and the proposals keep a code of their own. Written like overseas.py.
"""
import math

import draw_towns as d
import figures as fig
from draw_flags import circle, f, group, path, rect
from draw_towns import quina
from tropics import *

S, G, R, B, V, P, K = SILVER, GOLD, RED, BLUE, GREEN, PURPLE, BLACK
SIDE = 112  # the width of the shield; its top left corner is 0, 0


def at(content, x, y, high=None, wide=None):
    x0, y0, x1, y1 = d.bounds(content)
    k = min(room / size for room, size in ((high, y1 - y0), (wide, x1 - x0)) if room)
    return group(content, x - (x0 + x1) / 2 * k, y - (y0 + y1) / 2 * k, k)


# ---------------------------------------------------------------- the second quarter of each

def zebra():
    """It walks to the left, black and gold in stripes. 60 wide, 48 high."""
    body = [ring_(G, [(-14, -34), (-4, -33), (8, -34), (18, -34), (23, -28), (22, -20), (14, -16), (2, -16), (-9, -17), (-15, -24)], 0),
            limb([(-12, -25), (-19, -34), (-22, -41)], [13, 10, 7]), limb([(-21, -42), (-26, -38.500), (-30.500, -34)], [7.500, 6, 4.200]),
            limb([(-9, -20), (-14, -13), (-19, -11), (-20, -4), (-22, -2)], [7, 4.200, 3.200, 2.600, 3.400]), limb([(18, -24), (22, -14), (20, -8), (22, -.8)], [11, 5, 3, 3])]
    far = fused([limb([(-7, -19), (-7, -9), (-6, -.8)], [6, 3.600, 3]), limb([(14, -22), (14, -13), (10, -8), (9, -.8)], [8, 4.600, 3, 3])], G, .7)
    out = tube([(22, -31), (26, -26), (26, -17), (25, -12)], [2, 1.600, 2.400, 3.400], K, .4)[0] + far + fused(body, G, .7)
    band = lambda *lines, w=1.500: strokes(*lines, line=K, width=w)
    out += band(*[[(x, -33), (x - 1.500, -26), (x + 1, -17)] for x in (-8, -4, 0, 4)], w=1.700) + band([(8, -33.500), (8, -27), (12, -20)], [(12, -33.800), (13, -28), (18, -22)], [(16, -33.800), (18, -30), (22, -26)], [(10, -17), (14, -19), (19, -18)], [(-12, -32), (-13, -25), (-10, -18)], w=1.700)
    out += band([(-22, -38.500), (-17, -40), (-15, -41)], [(-20.500, -34.500), (-16, -36.500), (-13, -38)], [(-18.500, -30.500), (-14, -33), (-11, -34.500)], [(-17, -26.500), (-13, -29.500)], w=1.500)
    out += band(*[[(x - 1.700, y), (x + 1.700, y - .6)] for x, y in ((-12.500, -14), (-16.500, -11.500), (-19.500, -8.500), (-20, -5.500), (-7, -13.500), (-7, -10), (-6.700, -6.500), (-6.300, -3.500), (20.500, -15.500), (20.800, -12), (20.200, -9), (21, -5.500), (21.500, -3), (14, -14), (12.500, -11), (10, -8), (9.500, -5), (9.200, -2.800))], w=1.300)
    out += path("M-24.500 -45.500C-21 -48 -16 -45 -12.500 -39C-10.500 -36 -9.500 -34 -8 -33L-12 -33.500C-15 -39 -19 -43.500 -24.500 -45.500z", K, width=.5) + path("M-20.500 -44.500L-20 -49.500L-17 -45zM-23.500 -44.500L-24.500 -49L-20.500 -46z", G, width=.6)
    out += band([(-26.500, -42.500), (-25.500, -40), (-24, -37.500)], [(-29, -39), (-28, -37), (-26.700, -35.300)], [(-23, -44), (-21.500, -40.500)], w=1) + path("M-32.500 -34.500C-33 -32 -30.500 -31 -28.800 -32.500L-30 -36z", K, width=.4) + circle(-25, -40.600, .9, K)
    return out + "".join(path(f"M{x - 2} 0L{x - 1.500} -2.200H{x + 1.500}L{x + 2} 0z", K, width=.3) for x in (-6, 9, 22)) + path("M-24.500 -.5L-23 -3.500L-20 -2.500L-20.500 0z", K, width=.3)


def angola():
    return rect(0, 0, 112, 130, P) + at(elephant(G, G), 84, 24, wide=46) + at(zebra(), 84, 63, wide=46)


def old_caravel():
    """Black with gold, a big round sail and two slanting ones that are tied up, a long streamer. 90 wide, 84 high."""
    gold = "#c99a1c"
    out = path("M2 -57L-28 -12M2 -57L-14 -8M2 -57L22 -14M27 -42L14 -12M27 -42L40 -14M2 -57L-6 -16M2 -57L12 -14M-24 -40L-36 -12M-24 -40L-14 -14", line=K, width=.8)
    masts = "M2 -6V-72M-24 -10V-46M27 -12V-48M-34 -9L-44 -20"
    out += path(masts, line=K, width=2.600) + path(masts, line=gold, width=.7)
    for a, b, n in (((-2, -14), (46, -68), 8), ((8, -14), (46, -42), 6)):  # long yards with a tied sail
        lumps = "".join("Q{} {} {} {}".format(*[f(v) for v in (a[0] + (b[0] - a[0]) * (i + .5) / n + 3.600, a[1] + (b[1] - a[1]) * (i + .5) / n + 4.400, a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)]) for i in range(n))
        out += path(f"M{a[0]} {a[1]}{lumps}z", S, width=.6) + path(f"M{a[0]} {a[1]}L{b[0]} {b[1]}", line=K, width=1.500)
    out += piece(S, [(-22, -49), (-8, -53), (13, -51)], [(13, -51), (3, -43), (0, -31), (4, -11)], [(4, -11), (-8, -18), (-20, -17), (-28, -13)], [(-28, -13), (-27, -30), (-22, -49)], width=.8) + strokes([(-14, -50), (-21, -34), (-22, -18)], [(-4, -51), (-13, -35), (-13, -19)], [(6, -50), (-5, -36), (-4, -18)], line=ink(S), width=.6) + path("M-24 -49.500L15 -52", line=K, width=1.600)
    out += piece(K, [(-40, -14), (-30, -10), (-20, -8)], [(-20, -8), (0, -6), (18, -10)], [(18, -10), (19, -19), (30, -20), (43, -24)], [(43, -24), (41, -8), (40, 6)], [(40, 6), (10, 9), (-24, 6)], [(-24, 6), (-33, -2), (-40, -14)], width=.8)
    out += strokes([(-37, -11), (-24, -5), (0, -2.500), (20, -6), (41, -11)], [(-33, -5), (-20, 0), (2, 2), (22, -1), (40, -5)], [(-29, 1), (-10, 4), (12, 5), (40, 1)], line=gold, width=1) + path("M20 -15L42 -19.500M20 -11.500L42 -15.500", line=gold, width=.6) + "".join(rect(x, y, 2, 2.600, gold, .3, K) for x, y in ((23, -14.800), (28, -15.800), (33, -16.800), (38, -18)))
    return out + path("M2 -72C-2 -76 -6 -69 -11 -72C-16 -75 -22 -68 -32 -72C-24 -68 -20 -66 -15 -68.500C-10 -71 -6 -64.500 2 -67.500z", S, width=.5) + path("M-1.500 -58H5.500L4.500 -54H-.5z", K, gold, .5)


def cabo_verde():
    sea = path("M50 72Q57 65 64 72T78 72T92 72T106 72T120 72V130H50z", S, width=.6)
    return rect(0, 0, 112, 130, V) + at(old_caravel(), 84.500, 39, wide=52, high=66) + sea + "".join(path(f"M44 {y}" + "q7 -7 14 0t14 0" * 3 + "v6.500" + "q-7 7 -14 0t-14 0" * 3 + "z", V, width=.6) for y in (79, 92, 105))


def staff_of_guinea():
    """A gold staff with the head of a black woman on it. 22 wide, 102 high."""
    line = ink(G)
    out = path("M-7.500 -62H7.500V-4H-7.500z", G, width=.8) + path("M-3.500 -60V-6M1 -60V-6M3 -60V-6M5 -60V-6M-.3 -38V-24", line=line, width=.6)
    for y, w, h in ((-68, 9.500, 6), (-4, 9.500, 4), (2, 10, 4.500)):
        out += path(f"M{-w} {y}H{w}Q{w + 1.500} {y + h / 2} {w} {y + h}H{-w}Q{-w - 1.500} {y + h / 2} {-w} {y}z", G, width=.8) + path(f"M{-w} {y + h * .45}H{w}", line=line, width=.5)
    out += path("M-8 .2H8V2H-8zM-9 6.500C-6 13 -3 14 -2.500 16H2.500C3 14 6 13 9 6.500z", G, width=.8) + circle(0, 18.500, 3, G, .8, K)
    head = profile(G, G, ear=G, line=line, neck=6)
    return out + group(head, 1, -82, .95)


def guinea():
    return rect(0, 0, 112, 130, K) + at(staff_of_guinea(), 84, 48, high=88)


def india():
    return rect(0, 0, 112, 130, G) + at(wheel_of_knives(K), 84, 18, high=28) + at(tower_of_india(), 84, 60, high=49)


def tower_of_india():
    """Red all over, also its gate and its windows: a lower part and an upper one. 34 wide, 60 high."""
    fine = "#5d0308"
    out = path("M-15 0V-36H-17V-41H17V-36H15V0z", R, width=.9) + path("M-13 -41V-54H-16V-62H-11.500V-59H-7V-62H-2.300V-59H2.300V-62H7V-59H11.500V-62H16V-54H13V-41z", R, width=.9)
    out += path("M-15 -6H-7M7 -6H15M-15 -12H-7M7 -12H15M-15 -18H-7M7 -18H15M-15 -24H15M-15 -30H15M-15 -36H15M-13 -46H-3M3 -46H13M-13 -50H-3M3 -50H13M-13 -54H13M-11 0V-6M11 -6V-12M-11 -12V-18M11 -18V-24M-7 -24V-30M7 -24V-30M0 -30V-36M-10 -30V-36M10 -30V-36M-8 -41V-46M8 -46V-50", line=fine, width=.55)
    return out + path("M-6.500 0V-13A6.500 6.500 0 0 1 6.500 -13V0z", R, width=1) + path("M0 0V-19.500", line=fine, width=.6) + path("M-2.300 -44V-49.500a2.300 2.300 0 0 1 4.600 0V-44z", R, width=.9)


def dragon_of_china():
    """Gold, a long body in bends without wings, four claws, a quina of Portugal in the fore ones. 58 wide, 98 high."""
    line, out = ink(G), ""
    leg = lambda pts, w, toes: tube(pts, w, G, .7)[0] + "".join(tube([pts[-1], (pts[-1][0] + 4 * math.cos(math.radians(a)), pts[-1][1] + 4 * math.sin(math.radians(a))), (pts[-1][0] + 8 * math.cos(math.radians(a + 16)), pts[-1][1] + 8 * math.sin(math.radians(a + 16)))], [3.200, 2.600, 1.600], G, .5)[0] + turned(path("M0 -.9L3.600 .6L0 .9z", R, width=.35), a + 30, pts[-1][0] + 7.600 * math.cos(math.radians(a + 15)), pts[-1][1] + 7.600 * math.sin(math.radians(a + 15))) for a in toes)
    out += leg([(17, 22), (14, 30), (15, 38)], [9, 7, 5], (150, 105, 60, 15))
    out += leg([(10, -26), (15, -18), (11, -8)], [7, 6, 4.500], (175, 130, 95))
    spine = [(-1, -36), (-5, -26), (6, -20), (19, -12), (25, 0), (19, 14), (6, 17), (-7, 13), (-17, 3), (-18, -8), (-13, -16), (-17, -23)]
    body, (right, left) = tube(spine, [10, 12, 12.500, 12.500, 12, 11.500, 10, 8.500, 7, 5, 3.600, 2], G, .8)
    n = len(right)
    for side, sign in ((left, 1),):
        for i in range(2, n - 8, 2):  # a comb along the back
            (x, y), (u, v), (p, q) = side[i], side[i + 2], (right[i + 1] if side is left else left[i + 1])
            a, b = (x + u) / 2, (y + v) / 2
            m = math.hypot(a - p, b - q) or 1
            out += path(f"M{f(x)} {f(y)}L{f(a + (a - p) / m * 2.600)} {f(b + (b - q) / m * 2.600)}L{f(u)} {f(v)}z", G, width=.45)
    out += body
    out += path("".join(f"M{f(right[i][0])} {f(right[i][1])}Q{f((right[i][0] + left[i][0]) / 2)} {f((right[i][1] + left[i][1]) / 2)} {f(right[i + 1][0] * .62 + left[i + 1][0] * .38)} {f(right[i + 1][1] * .62 + left[i + 1][1] * .38)}" for i in range(3, n - 6, 2)), line=line, width=.45)
    out += path("".join(f"M{f(right[i][0] * t + left[i][0] * (1 - t) - 1)} {f(right[i][1] * t + left[i][1] * (1 - t))}q1 1.500 2 0" for i in range(4, n - 14, 2) for t in ((.45, .15) if i % 4 else (.3,))), line=line, width=.4)
    # the end of the tail: a leaf with points
    out += path("M-16.500 -21C-22 -22 -24 -27 -22 -31L-24 -36L-20 -34L-19.500 -40L-16 -34L-12.500 -36L-14 -31C-12 -27 -13 -23 -16.500 -21z", G, width=.6) + path("M-17 -23Q-18 -29 -19 -36M-17 -27L-21 -31M-16.800 -26L-14.500 -31", line=line, width=.4)
    out += leg([(-5, 13), (-2, 24), (-9, 31), (-13, 36)], [10, 8, 5.500, 4], (170, 125, 80, 35))
    out += leg([(-3, -30), (-12, -26), (-13, -18), (-8, -10)], [8, 6, 5, 4], (100, 55, 10))
    # head to the left: open jaws, horns that go back, whiskers, a mane
    out += "".join(path(f"M{x} {y}C{x + 5} {y - 1} {x + 9} {y + b * .5} {x + 14} {y + b}C{x + 9} {y + b + 2} {x + 4} {y + 4} {x - 1} {y + 5}z", G, width=.5) for x, y, b in ((3, -43, 3), (4, -46, -1), (3, -49, -5), (1, -40, 7)))
    out += tube([(-1, -49), (5, -53), (14, -53)], [3.200, 2.400, .4], G, .5)[0] + tube([(-3, -50), (0, -55), (8, -58)], [3, 2.200, .4], G, .5)[0]
    out += path("M4 -46C2 -51 -5 -52 -9 -49L-17 -49.500C-20 -50.500 -21.500 -48 -20 -46C-19 -44.500 -17 -44.800 -15 -44.500L-9 -43L-15 -40.500C-17.500 -40 -17 -37.500 -14.500 -37L-7 -36.500C-1 -35 4 -38 4 -46z", G, width=.7)
    out += path("M-9 -43L-14.500 -40.700L-11 -40zM-15 -44.500l.8 2l1 -1.600l.9 1.900l1 -1.500", "#fff", width=.35) + circle(-8, -46.300, 1.300, "#fff", .4, K) + circle(-8.300, -46.300, .6, K) + path("M-10.500 -48Q-8 -49.500 -5.500 -47.500M-18.500 -47.500h1.200M-2 -46Q-4 -42 -7 -41", line=line, width=.6)
    out += strokes([(-13, -40), (-19, -41), (-22, -39), (-26, -41)], line=R, width=1.300) + path("M-26 -41l-3 -1.500M-26 -41l-2.500 1.700", line=R, width=.9) + strokes([(-19, -49), (-24, -52), (-27, -49), (-31, -51)], [(-14, -37), (-17, -33), (-15, -30)], line=G, width=.8)
    return out + at(quina(few=True), -1.500, -7, high=21)


def macau():
    return rect(0, 0, 112, 130, B) + at(dragon_of_china(), 84, 47, high=88, wide=52)


def seven_arrows():
    one = path("M-.8 -30H.8V36H-.8z", V, width=.4) + path("M0 46L-5.500 33L0 36.500L5.500 33z", V, width=.5)
    one += path("M-.8 -16L-4.200 -20V-42L0 -37.500L4.200 -42V-20L.8 -16z", V, width=.5) + path("M0 -37V-16" + "".join(f"M0 {y}L-4 {y - 4}M0 {y}L4 {y - 4}" for y in range(-34, -16, 3)), line=DARK, width=.5)
    out = "".join(turned(one, a) for a in (-42, 42, -28, 28, -14, 14, 0))
    ties = path("M-8 -1C-15 -8 -22 -7 -22 -2C-24 3 -28 4 -27 10L-23 8L-21 11C-20 5 -16 4 -8 4zM8 -1C15 -8 22 -7 22 -2C24 3 28 4 27 10L23 8L21 11C20 5 16 4 8 4z", R, width=.7)
    return out + ties + path("M-9 -3.500Q0 -6 9 -3.500V4.500Q0 7 -9 4.500z", R, width=.7) + path("M-8 .5Q0 -1.500 8 .5M-12 -1.500Q-17 -4 -20 -2M12 -1.500Q17 -4 20 -2", line=BLACK, width=.45)


def mozambique():
    return rect(0, 0, 112, 130, S) + at(seven_arrows(), 84, 42, wide=48, high=78)


def water_wheel():
    """A wheel that lies flat, seen from the side, on an upright axle with knobs. 66 wide, 94 high."""
    line, out = ink(G), ""
    rim = lambda a, k=1: (28 * k * math.cos(math.radians(a)), 10 * k * math.sin(math.radians(a)))
    for a in list(range(190, 351, 16)):  # paddles behind
        x, y = rim(a)
        out += path(f"M{f(x - 2.200)} {f(y - 5)}L{f(x + 2.200)} {f(y - 5)}L{f(x * 1.080 + 2)} {f(y - 1)}L{f(x * 1.080 - 2)} {f(y - 1)}z", G, width=.6)
    out += '<ellipse cx="0" cy="1.500" rx="29" ry="10.500" fill="none" stroke="#16161a" stroke-width="7.500"/>' + f'<ellipse cx="0" cy="1.500" rx="29" ry="10.500" fill="none" stroke="{G}" stroke-width="6"/>' + '<ellipse cx="0" cy="-.8" rx="29" ry="10.500" fill="none" stroke="#3d3000" stroke-width=".6"/>'
    out += path("M-27 -1.500H27V3.500H-27z", G, width=.8) + path("M-27 1H27", line=line, width=.5)
    out += path("M-3.200 -36H3.200V38H-3.200z", G, width=.8) + path("M-1 -34V36", line=line, width=.5)
    for y, w in ((-38, 5), (-33.500, 6), (-29, 5), (26, 5.500), (33, 6)):
        out += path(f"M{-w} {y - 1.700}H{w}Q{w + 1.500} {y} {w} {y + 1.700}H{-w}Q{-w - 1.500} {y} {-w} {y - 1.700}z", G, width=.7)
    out += path("M-3 -39.500L-2 -43H2L3 -39.500zM-3 35L-2 41H2L3 35z", G, width=.7) + circle(0, -45, 2.500, G, .7, K) + circle(0, 43, 2.500, G, .7, K)
    for a in range(6, 175, 14):  # paddles before
        x, y = rim(a)
        out += path(f"M{f(x - 3)} {f(y)}L{f(x + 3)} {f(y)}L{f(x * 1.140 + 3.400)} {f(y + 8.500)}L{f(x * 1.140 - 1.500)} {f(y + 9.500)}z", G, width=.7) + path(f"M{f(x)} {f(y + 1)}L{f(x * 1.140 + .6)} {f(y + 8)}", line=line, width=.45)
    return out


def sao_tome():
    drop = path("M0 -5C.5 -2 3 -.5 3 2.200C3 4.200 1.600 5.300 0 5.300C-1.700 5.300 -3 4 -3 2.200C-3 -.5 -.7 -2 0 -5z", B, width=.4) + path("M-.2 -1.500C.2 .3 1.500 1 1.500 2.500C1.500 3.600 .8 4.200 0 4.200C-.8 4.200 -1.500 3.500 -1.500 2.500C-1.500 1 -.4 .2 -.2 -1.500z", "#e6e9f0", width=0)
    out = rect(0, 0, 112, 130, R)
    for x, y in ((64, 7), (73, 5), (62, 17), (71, 15), (78, 9), (65, 27), (75, 24), (96, 6), (107, 8), (93, 15), (103, 18), (92, 26), (101, 30), (109, 27), (62, 66), (69, 70), (76, 67), (66, 78), (74, 80), (94, 68), (104, 64), (108, 74), (97, 78), (105, 86), (90, 88), (81, 90), (98, 96), (108, 97), (92, 101)):
        out += turned(group(drop, 0, 0, .72), 28 if x < 84 else -28, x, y)
    return out + at(water_wheel(), 84, 45, high=78, wide=50)


def timor():
    """Eight wedges, white and black; over them a cross with flowers at its ends in the other colour, and a quina."""
    cx, cy, far = 84, 46, 120
    wedge = [f"M{cx} {cy}L{f(cx + far * math.sin(math.radians(a)))} {f(cy - far * math.cos(math.radians(a)))}L{f(cx + far * math.sin(math.radians(b)))} {f(cy - far * math.cos(math.radians(b)))}z" for a, b in ((0, 31), (31, 90), (90, 149), (149, 180), (180, 211), (211, 270), (270, 329), (329, 360))]
    out = rect(0, 0, 112, 130, S) + "".join(path(w, K if i % 2 else S, width=0) for i, w in enumerate(wedge))
    arm = "M-2.800 -6V-22C-5 -22.500 -6.500 -21 -6.200 -19.500C-6.500 -18 -8.500 -18 -9.200 -19.500C-10.500 -22 -9 -25 -6.500 -25.500C-10.500 -26.500 -11.500 -31.500 -8.500 -33.500C-6 -35 -4 -33.500 -3.500 -32C-3.500 -35 -2 -37 0 -38.500"
    # half of an arm in each colour; the arms at the sides are shorter
    clips = ""
    for turn, k in ((0, 1), (90, .68), (180, 1), (270, .68)):
        for s in (-1, 1):
            half = path(arm + "V-6z", K if s < 0 else S, width=0) + path(arm, line=K, width=.6)
            clips += turned(group(half, 0, 0, s, k), turn, cx, cy)
    out += clips
    return out + at(quina(few=True), cx, cy, high=22)


# ---------------------------------------------------------------- what all of them have

def crown():
    """Five towers with a red sphere over each gate, and silver shields with the cross of Christ between them. Around 0, 0."""
    r0, r1, line = 101, 112, ink(G)
    on = lambda a, r: f"{f(r * math.sin(math.radians(a)))} {f(-r * math.cos(math.radians(a)))}"
    band = lambda a, b, r, q: f"M{on(-a, r)}A{r} {r} 0 0 1 {on(a, r)}L{on(b, q)}A{q} {q} 0 0 0 {on(-b, q)}z"
    out = path(band(43, 45, r1 - 2, 134), G, width=1.300)
    out += path("".join(f"M{on(-44, r)}A{r} {r} 0 0 1 {on(44, r)}" for r in (115.500, 121, 126.500, 131)), line=line, width=.6) + path("".join(f"M{on(a, r)}L{on(a, r + 5)}" for r, n in ((110, 0), (115.500, 1), (121, 0), (126.500, 1)) for a in [-42 + 3.600 * i + 1.800 * n for i in range(24)]), line=line, width=.6)
    for a in (-31, -10.300, 10.300, 31):
        shield = path("M-8 -9H8V1A8 8 0 0 1 -8 1z", S, width=1) + group(cross_of_christ(), 0, 0, .58)
        out += turned(group(shield, 0, -125), a)
    ball = circle(0, 0, 8, "none", 3, K) + circle(0, 0, 8, R, 0) + circle(0, 0, 8, "none", 1.700, R) + path("M-7.500 -3.500H7.500M-8 0H8M-7.500 3.500H7.500M0 -8V8M-6 -5.500L6 5.500", line=K, width=1.100)
    for a in (-43, 43, -21, 21, 0):
        body = path("M-13 -110L-10.500 -143H10.500L13 -110z", G, width=1.300)
        body += path("M-12.500 -115.500H12.500M-12 -121H-7M7 -121H12M-11.300 -132H-9M9 -132H11.300M-11 -138H11M-6 -110V-115.500M8 -110V-115.500", line=line, width=.6)
        body += path("M-15 -143L-16 -156.500H-10.500V-152H-5.500V-156.500H-2.500V-152H2.500V-156.500H5.500V-152H10.500V-156.500H16L15 -143z", G, width=1.300) + path("M-15 -146H15", line=line, width=.7)
        body += path("M-4 -110V-116.500A4 4 0 0 1 4 -116.500V-110z", K, width=.8) + group(ball, 0, -129.500, .88)
        out += turned(body, a)
    return out + path(band(46, 46, r0, r1), G, width=1.500) + path(f"M{on(-45.600, 104.500)}A104.500 104.500 0 0 1 {on(45.600, 104.500)}M{on(-45.600, 108.500)}A108.500 108.500 0 0 1 {on(45.600, 108.500)}", line=line, width=.8)


def sphere():
    """The sphere of the kings: a hoop, an upright, five level bands, and the zodiac as a bend. Radius 100."""
    line = ink(G)
    inner = "".join(path(f"M{f(-w)} {y - 6}H{f(w)}V{y + 6}H{f(-w)}z", G, width=1.200) + path(f"M{f(-w)} {y}H{f(w)}", line=line, width=.9) for y, w in ((y, math.sqrt(93 ** 2 - (abs(y) + 6) ** 2)) for y in (-68, -37, 0, 37, 68)))
    inner += turned(path("M-98 -11H98V11H-98z", G, width=1.300) + path("M-98 -7H98M-98 7H98", line=line, width=.8), 27) + path("M-6 -98H6V98H-6z", G, width=1.300) + path("M-2.200 -98V98M2.200 -98V98", line=line, width=.8)
    hoop = "M-100 0A100 100 0 1 1 100 0A100 100 0 1 1 -100 0zM-88 0A88 88 0 1 0 88 0A88 88 0 1 0 -88 0z"
    return inner + path(hoop, G, width=1.500, more=' fill-rule="evenodd"') + circle(0, 0, 94, "none", .8, line)


def shield(second, sheen, name):
    """In three parts, the third under a mantle: the quinas, the sign of the territory, the green waves of the sea."""
    k = 116
    edge = f"M0 0H{SIDE}V{f(k - 52)}A56 60 0 0 1 0 {f(k - 52)}z"
    first = "M-3 -3H56V56C56 78 34 97 -3 101z"
    third = "M56 56C56 78 34 97 -3 101V130H115V101C78 97 56 78 56 56z"
    five = "".join(at(quina(few=True), x, y, high=22) for x, y in ((28, 17), (28, 74), (28 - 17.300, 45.500), (28, 45.500), (28 + 17.300, 45.500)))
    sea = "".join(path("M" + "L".join(f"{x} {f(y - 4 * math.sin(math.pi * (x - 56) / 26 + math.pi / 2))}" for x in range(-4, 117, 2)) + "L" + "L".join(f"{x} {f(y + 5.500 - 4 * math.sin(math.pi * (x - 56) / 26 + math.pi / 2))}" for x in range(116, -5, -2)) + "z", V, width=.6) for y in (68, 79, 90, 101, 112))
    inside = sheen(group(second, 0, 0)) + f'<clipPath id="{name}b"><path d="{third}"/></clipPath>' + sheen(path(third, S, width=0)) + f'<g clip-path="url(#{name}b)">{sea}</g>' + path(third, width=.9) + sheen(path(first, S, width=0)) + sheen(five) + path("M56 -2V56C56 78 34 97 -3 101", width=.9)
    return f'<clipPath id="{name}a"><path d="{edge}"/></clipPath><g clip-path="url(#{name}a)">{inside}</g>' + path(edge, width=2)


def scroll(text):
    """White: a bow of cloth under the sphere, whose ends fold back, rise at the sides and curl."""
    line, out = "#4a4f5a", ""
    for s in (-1, 1):
        rise = tube([(s * 104, 78), (s * 122, 62), (s * 128, 34), (s * 122, 8), (s * 124, -18), (s * 140, -30), (s * 152, -18)], [14, 20, 20, 19, 18, 17, 15], WHITE, 1.500)[0]
        curl = tube([(s * 150, -22), (s * 149, -7), (s * 158, 5), (s * 170, -2), (s * 172, -17), (s * 165, -28), (s * 161, -38), (s * 167, -46)], [14, 13, 13, 13, 13, 12, 10, 8], WHITE, 1.500)[0]
        out += curl + rise + strokes([(s * 120, 48), (s * 134, 44)], [(s * 121, 40), (s * 130, 37)], [(s * 114, -8), (s * 126, -8)], [(s * 116, -15), (s * 127, -13)], [(s * 134, -36), (s * 136, -26)], [(s * 140, -37), (s * 141, -27)], [(s * 160, -4), (s * 170, 2)], [(s * 158, -12), (s * 170, -6)], [(s * 155, -30), (s * 164, -28)], line=line, width=.8)
        out += path(f"M{s * 104} 78C{s * 101} 66 {s * 108} 54 {s * 115} 60C{s * 121} 68 {s * 116} 84 {s * 112} 92z", "#e2e5ea", width=1.300) + strokes([(s * 108, 64), (s * 112, 74), (s * 110, 84)], [(s * 113, 63), (s * 116, 72)], line=line, width=.8)
    pt = lambda a, r: (r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
    n = 34  # the edges of the cloth swing a little
    edge = lambda r, w, flip: [pt(-58 + 116 * i / n, r + (w if i % 4 in (1, 2) else 0)) for i in (range(n, -1, -1) if flip else range(n + 1))]
    outer, inner = edge(142, 1.300, False), edge(117, 1, True)
    out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in outer + inner) + "z", WHITE, width=1.700)
    return out + d.arc_text(text, 0, 135, 12.500, -53, 53)


def full_arms(name, text, second):
    """All of the arms, around the middle of the sphere. About 350 wide and 300 high."""
    sheen = d.Sheen()
    out = sheen(scroll(text)) + sheen(sphere()) + sheen(crown()) + group(shield(second, sheen, name), -SIDE / 2, -74)
    return sheen.defs() + out


def on_cloth(colour, name, text, second):
    return rect(0, 0, 750, 500, colour) + group(full_arms(name, text, second), 375, 261, 1.560)


def portugal_with(name, second):
    """Green and red with the national arms, and the shield of the province in the lower corner."""
    sheen = d.Sheen()
    body = "M-41 -48H41V8A41 41 0 0 1 -41 8z"
    white = "M-24 -30H24V6A24 24 0 0 1 -24 6z"
    from charges import castle
    gates = "".join(turned(at(castle(G, K, brick=False), 0, 0, high=14), a, x, y) for x, y, a in ((-31.500, -38, 0), (0, -38, 0), (31.500, -38, 0), (-32, -4, 0), (32, -4, 0), (-22, 32, 42), (22, 32, -42)))
    arms_ = path(body, "#fff", width=1) + group(path(body, R, width=.8), 0, 0, .96) + gates + path(white, "#fff", width=1) + "".join(at(quina(few=True), x, y, high=14) for x, y in ((0, -19), (0, -2), (0, 15), (-14, -2), (14, -2)))
    out = rect(0, 0, 750, 500, "#0b6b3a") + rect(300, 0, 450, 500, "#d81e05")
    out += group(sheen(group(sphere(), 0, 0, .78)) + sheen(group(arms_, 0, 0, 1.180)), 300, 250, 1.620)
    corner = group(shield(second, sheen, name), 556, 290, 1.400)
    return sheen.defs() + out + corner


LIST = {"AO": ("Colónia Portuguesa de Angola", angola), "CV": ("Colónia Portuguesa de Cabo Verde", cabo_verde), "GW": ("Colónia Portuguesa da Guiné", guinea),
        "IN": ("Estado Português da Índia", india), "MO": ("Colónia Portuguesa de Macau", macau), "MZ": ("Colónia Portuguesa de Moçambique", mozambique),
        "ST": ("Colónia Portuguesa de São Tomé e Príncipe", sao_tome), "TL": ("Colónia Portuguesa de Timor", timor)}
T = {}
for code_, (name_, second_) in LIST.items():
    T[f"{code_}-ARMS"] = lambda c=code_, n=name_, s=second_: on_cloth("#fff", c, n.upper(), s())
    T[f"{code_}-PROV"] = lambda c=code_, s=second_: portugal_with(c, s())
T["MO-GOVT"] = lambda: on_cloth("#00cbff", "MO", "GOVERNO DE MACAU", macau())
