"""Horses, their riders, and a bull. The parts of a body are fused: one outline goes round them all."""
import math
import re

import charges as c
from draw_flags import circle, f, group, path
from figures import piece, soft, strokes, tube
from metals import GOLD, SILVER

BLACK, RED, GREEN = c.BLACK, c.RED, c.GREEN


def fused(parts, fill, edge=1.1, line=BLACK):
    """Shapes that overlap, drawn as one."""
    shapes = [d for part in parts for d in re.findall(r' d="([^"]+)"|^(M[^"]*)$', part)]
    shapes = [a or b for a, b in shapes]
    return "".join(path(d, line, line, edge) for d in shapes) + "".join(path(d, fill, width=0) for d in shapes)


def limb(points, widths):
    return tube(points, widths, BLACK, 0)[0]


def leg(points, thick, hind=False):
    """Hip or shoulder, knee, fetlock, and the hoof at the end. The points are its joints from the top."""
    a, k, p, h = points
    mid = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t)
    down = limb([a, mid(a, k, .55), k, mid(k, p, .3), mid(k, p, .75), p, mid(p, h, .75)], [thick, thick * .68, 4 if hind else 3.900, 2.900, 2.500, 3.200, 2.700])
    turn = math.degrees(math.atan2(h[1] - p[1], h[0] - p[0])) - 90
    spin = lambda x, y: (h[0] + x * math.cos(math.radians(turn)) - y * math.sin(math.radians(turn)), h[1] + x * math.sin(math.radians(turn)) + y * math.cos(math.radians(turn)))
    hoof = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in (spin(-1.600, -1.800), spin(1.700, -1.800), spin(2.200, 1.200), spin(-3, 1.200))) + "z"
    return down, hoof


LEGS = {  # far fore, far hind, near fore, near hind
    "walk": ([(-15, -28), (-25, -21), (-20.500, -12), (-23.500, -9.500)], [(17, -29), (20, -15.500), (14.500, -6), (12, -2.500)],
             [(-12, -27), (-12.500, -14), (-12.500, -4), (-14, -1.200)], [(21, -29), (30, -15.500), (29.500, -4.500), (28, -1.200)]),
    "rear": ([(-14, -29), (-28, -27), (-26, -15.500), (-29.500, -14)], [(17, -28), (13, -14), (4, -8), (.500, -7.500)],
             [(-12, -27), (-23, -19), (-16.500, -10), (-19.500, -7)], [(20, -28), (26, -15), (18, -5.500), (16, -2)]),
}


def strap(d, colour, edge, width=1.3):
    """A strap; one that is black has edges of its own, in gold."""
    return (path(d, line=edge, width=width + 1) if edge else "") + path(d, line=colour, width=width)


def band(points, wide, colour, edge):
    """A broad strap with two edges and a row of small flames between them."""
    along_ = soft(points, 8)
    out = tube(points, [wide + 1.300] * len(points), edge, 0)[0] + tube(points, [wide] * len(points), colour, 0)[0]
    out += tube(points, [wide - 1] * len(points), edge, 0)[0] + tube(points, [wide - 1.700] * len(points), colour, 0)[0]
    far, last, side, marks = 1.500, along_[0], 1, ""
    for p in along_[1:]:
        far += math.dist(p, last)
        a = math.degrees(math.atan2(p[1] - last[1], p[0] - last[0]))
        last = p
        if far > 2.900:
            far, side = 0, -side
            k = (wide - 1.700) / 4.300
            marks += turned(path(f"M{f(-1.300 * k)} {f(side * 1.300 * k)}Q{f(-.300 * k)} {f(-side * 1.900 * k)} {f(1.300 * k)} {f(-side * .900 * k)}Q{f(.300 * k)} {f(-side * .400 * k)} {f(.500 * k)} {f(side * 1.300 * k)}z", edge, width=0), a, *p)
    return out + marks


def wild_hair(crest, fill, line):
    """Long locks that the wind lifts from the crest of the neck, in two layers."""
    out = ""
    for layer in (1, 0):
        for i, (x, y) in enumerate(crest):
            w = math.sin(i * 2.100 + layer * 1.700)
            long = (1.250 if layer else .95) + .12 * w
            points = [(x - .500, y + 1.500), (x + .800 * long, y - 3.600 * long), (x + 5 * long, y - 4 * long + w), (x + 7.500 * long, y + 2.200 + w), (x + 7 * long, y + 6.500 * long), (x + 9.500 * long, y + 9.500 * long + w)]
            out += tube(points, [1.800, 3, 3.300, 3, 2, .3], fill, .45)[0]
            for o in (-.600, .600):
                out += strokes([(a + o * .7, b + o) for a, b in points[:5]], line=line, width=.3)
    return out


def horse(fill=SILVER, tack=RED, rear=False, mane=None, tassels=False, edge=None, seat=True, wild=False):
    """To the left, on y = 0; it walks or rears. 66 wide, 58 high. Also returns what puts things on its back."""
    mane, line = mane or fill, c.ink(fill)
    legs = [leg(p, w, h) for p, w, h in zip(LEGS["rear" if rear else "walk"], (8, 11, 9, 13.500), (0, 1, 0, 1))]
    hoofs = lambda *n: "".join(path(legs[i][1], c.BLACK if fill == GOLD else fill, width=.5) for i in n)
    body = piece(BLACK, [(-8, -41.500), (-1, -39), (7, -38.800), (14, -40.300), (21, -39.500), (27, -34.500), (28, -28), (24, -21.500)],
                 [(24, -21.500), (16, -22.500), (8, -20.600), (0, -20.300), (-9, -21.500), (-16, -24.500), (-19.500, -30.500), (-18.500, -36), (-8, -41.500)], width=0)
    neck = piece(BLACK, [(-3, -39), (-6, -45.500), (-11.500, -52), (-18, -56), (-24, -56.800)], [(-24, -56.800), (-25, -51), (-22.500, -46.500), (-19.800, -40), (-19.600, -30)], [(-19.600, -30), (-8, -30), (-3, -39)], width=0)
    head = piece(BLACK, [(-21, -57), (-25.500, -57.600), (-29.500, -54), (-32, -47.500), (-34.800, -41.500), (-35.300, -38.800)],
                 [(-35.300, -38.800), (-34, -36.600), (-31.600, -36.800), (-30, -38.800)], [(-30, -38.800), (-27.500, -42.500), (-23.500, -44.500), (-21, -48), (-21, -57)], width=0)
    ear = path("M-22.500 -56.500C-24.500 -59 -24.500 -61.500 -23 -63.500C-21.300 -61.500 -20.500 -59 -20.800 -56z", fill, width=.5)
    tail = piece(mane, [(25.500, -37), (30, -40), (35, -37.500), (36, -30), (34.500, -23), (37, -15), (35.500, -8)], [(35.500, -8), (34, -12), (32.500, -7), (31.500, -14), (29.800, -11), (29.600, -20), (30.800, -28), (29, -33.500), (26.500, -33)], [(26.500, -33), (25.500, -37)], width=.55)
    tail += strokes([(27, -36), (32, -36.500), (33.500, -29), (32, -20), (34, -12)], [(28, -35), (31.500, -31), (31, -22), (32, -15)], [(29, -38), (34, -35), (34.600, -28), (33.300, -21), (35.500, -13)], line=line, width=.4)
    # the mane falls in locks over the near side of the neck
    crest = [(-22, -57.300), (-18.500, -57), (-15, -55.300), (-11.800, -52.700), (-9, -49.500), (-6.800, -46), (-5, -42.500)]
    hair = ""
    for i, (x, y) in enumerate(crest[::-1]):
        i = len(crest) - 1 - i
        x1, y1 = x + 3.200 + i * .3, y + 11.500 - abs(i - 3) * .7
        hair += piece(mane, [(x - 2.300, y + .800), (x + .800, y - 2.200), (x + 3.800, y + .500), (x + 2.600, y + 5.500), (x1 + .500, y1)], [(x1 + .500, y1), (x - .800, y + 7), (x - 2.800, y + 4), (x - 2.300, y + .800)], width=.45)
        hair += strokes([(x - .800, y + .500), (x + .200, y + 4), (x1 - 1, y1 - 2)], [(x + 1.300, y - .800), (x + 2, y + 3), (x + 1.300, y + 7)], line=line, width=.3)
    hair += piece(mane, [(-21, -58), (-25, -58.300), (-28.500, -54.500), (-28, -51)], [(-28, -51), (-26.500, -54), (-24, -54.500), (-22, -52)], [(-22, -52), (-21, -58)], width=.45) + strokes([(-22, -57), (-25.500, -56.500), (-27.800, -53)], line=line, width=.3)
    if wild:
        hair = wild_hair(crest[::-1], mane, line)
        tail = ""
        for w, (o, long) in enumerate(((2, 1), (-2.500, .92), (4.500, .86), (0, 1.080))):
            points = [(26, -35.500), (30, -41 + o * .3), (36 + o * .4, -41.500 + o * .3), (39 + o * .6, -35), (36 + o * .8, -28.500), (36 + o, -23), (39.500 + o, -18.500 + o * .5), (42 + o * 1.200, -18 + o)]
            points = [points[0]] + [(26 + (x - 26) * long, -35.500 + (y + 35.500) * long) for x, y in points[1:]]
            tail += tube(points, [2.600, 3.800, 4.400, 4.300, 3.800, 3.300, 2.300, .3], mane, .5)[0]
            tail += "".join(strokes([(x + u, y + u * .4) for x, y in points[:7]], line=line, width=.3) for u in (-.900, 0, .900))
    face = path("M-30.200 -51.200q1.300 -1.300 2.700 -.3q-1.300 1.300 -2.700 .3z", BLACK, width=.3) + strokes([(-31, -52.600), (-29.500, -53.300), (-27.500, -52.300)], [(-34.400, -39.500), (-33.300, -40.200), (-33.500, -39)], [(-34.600, -37.900), (-32.800, -38.300), (-31.800, -39)], [(-22, -50), (-23, -46.500), (-26, -44.500)], [(-30.500, -47), (-31.500, -43.500)], line=line, width=.45)
    muscles = strokes([(-17.500, -36), (-14, -32), (-15, -26)], [(-7, -36), (-6.500, -30), (-9, -25)], [(17, -37), (14.500, -31), (17, -25)], [(-14.500, -44), (-17.500, -39), (-17.500, -35)], [(23, -24), (25.500, -20)], [(10, -21.500), (14, -24.500), (16, -24)], line=line, width=.45)
    straps = saddle = ""
    if tack:
        s = lambda d, w=1.100: strap(d, tack, edge, w)
        straps = s("M-34 -43L-29.500 -40.500M-31.500 -48.800L-24.500 -46.500M-28.500 -55L-22 -50.500M-24.500 -57L-25.500 -47L-30.500 -41.500", .9) + s("M-31 -41C-26 -35 -14 -35 -3 -43", 1)
        straps += s("M-19.500 -33.500C-15 -30.500 -10 -32 -4 -36", 1.600) + s("M10 -35.500C16 -32.500 22 -31.500 28 -31", 1.600)
        if wild:
            straps = s("M-34 -43L-29.500 -40.500M-31.500 -48.800L-24.500 -46.500M-28.500 -55L-22 -50.500M-24.500 -57L-25.500 -47L-30.500 -41.500", 1.300)
            straps += "".join(circle(x, y, .900, edge or GOLD, .3) for x, y in ((-31, -48.600), (-25.300, -47), (-24.700, -54), (-30.200, -41.300)))
            straps += s("M-31 -41C-26 -35 -14 -35 -3 -43", 1.100)
            straps += band([(-20, -37), (-16, -32), (-10, -31), (-3, -35)], 5.600, tack, edge) + band([(10, -36), (15, -32), (21, -30.200), (28.200, -30.500)], 4.400, tack, edge)
        if tassels:
            straps += "".join(path(f"M{x} {y}l-1.100 6.500L{x} {y + 8.500}l1.100 -2z", tack, width=.3) for x, y in ((-17, -32.300), (-13.500, -31.500), (-9.800, -32.500), (13.500, -34), (17.500, -32.700), (21.500, -31.900), (25, -31.400)))
        if seat:
            saddle = s("M1 -29V-20.600", 1.200) + path("M-6 -40.500C-1 -38.800 6 -38.400 11 -39.900L12 -27C6 -25.500 -1 -25.500 -6.500 -27z", tack, edge or BLACK, .8 if edge else .5)
            saddle += path("M-5 -28.500C0 -27 6 -27 10.700 -28.500", line=edge or BLACK, width=.4) + path("M-6.500 -42.800C-5 -44.500 -3.500 -43 -2.500 -41.200C1 -39.900 5 -40 7.500 -41.300C8.500 -44 11 -45 11.800 -43C11.500 -40 10.500 -38.400 8 -38.200C3 -37.600 -2 -37.900 -5 -38.800z", tack, edge or BLACK, .5)
    far = hoofs(0) + fused([legs[0][0]], fill)
    hind_far, hind_near = hoofs(1) + fused([legs[1][0]], fill), legs[3][0]
    if not rear:
        whole = far + hind_far + tail + hoofs(2, 3) + fused([body, neck, head, legs[2][0], hind_near], fill) + ear + muscles + face + hair + straps + saddle
        return whole, lambda g: g
    a = 24  # all but the hind legs turns about the hip
    co, si = math.cos(math.radians(a)), math.sin(math.radians(a))
    at = lambda g: f'<g transform="matrix({co:.4f} {si:.4f} {-si:.4f} {co:.4f} {f(20 - 20 * co - 30 * si)} {f(-30 - 20 * si + 30 * co)})">{g}</g>'
    place = lambda g: at(g)
    top = [body, neck, head, legs[2][0]]
    split = lambda g: g.split('<g id="fill"/>')
    outline = "".join(re.sub(r'fill="[^"]*"', f'fill="{BLACK}"', path(d, BLACK, BLACK, 1.100)) for part in top for d in re.findall(r' d="([^"]+)"', part))
    inside = "".join(path(d, fill, width=0) for part in top for d in re.findall(r' d="([^"]+)"', part))
    h = re.findall(r' d="([^"]+)"', hind_near)[0]
    return hind_far + place(far + tail + hoofs(2)) + hoofs(3) + place(outline) + path(h, BLACK, BLACK, 1.100) + place(inside) + path(h, fill, width=0) + place(ear + muscles + face + hair + straps + saddle), place


def plate_leg(steel):
    """An armoured leg in the stirrup, from the hip at 2, -40."""
    line = c.ink(steel)
    out = fused([limb([(3, -40), (-3, -36.500), (-5.500, -31.500)], [7.500, 6.200, 4.800]), limb([(-5.500, -31.500), (-5, -26), (-4, -18.500)], [4.600, 4.800, 3])], steel)
    out += path("M-7.200 -14.500C-9 -14.600 -11.500 -14.200 -12.500 -13.200L-2.800 -13V-15.500L-2.600 -18.600H-5.600L-6 -16.200z", steel, width=.5) + path("M-9 -13.200L-4.500 -12.600L-3.600 -20M-12 -12.600H-4", line=GOLD if steel == SILVER else BLACK, width=.7)
    out += circle(-5.600, -32, 2.700, steel, .45, BLACK) + path("M-7.800 -32.600L-3.500 -31.500M-1 -41L1.500 -34.500M-7 -28.500L-2.800 -28.200M-6.200 -20.200H-2.700M-5.200 -27.500L-4.300 -20.500", line=line, width=.4)
    return out


def torso(steel):
    line = c.ink(steel)
    out = piece(steel, [(-3.500, -58.500), (-6.300, -53), (-5.800, -47.500), (-3.500, -44.500)], [(-3.500, -44.500), (6, -44.200)], [(6, -44.200), (7.500, -51), (6.500, -58), (2.500, -60), (-3.500, -58.500)], width=.55)
    out += path("M-3.900 -45C-5 -42 -5.500 -40.500 -5.600 -38.600L-1.500 -37.200L2 -38.500L5 -37.300L9 -38.800C8.500 -41.500 7.500 -43 6.300 -44.900z", steel, width=.5) + path("M-4 -43H7.300M-4.800 -40.900H8.200M-1 -45L-1.500 -37.500M3 -45L3.700 -38M-6 -51C-2 -49.500 3 -49.500 7 -51M-2.500 -58C-3.500 -54 -3.500 -51 -2.500 -46", line=line, width=.4)
    return out + path("M-4.200 -45.900H6.700V-44.300H-4.200z", GOLD if steel == SILVER else BLACK, width=.35)


def helmet(steel, plume=None):
    """An open helmet with its visor up, and the face under it."""
    line = c.ink(steel)
    out = piece(steel, [(-2.500, -58), (-2, -61), (5, -61), (5.500, -58)], [(5.500, -58), (1.500, -57), (-2.500, -58)], width=.5)
    out += path("M-2.300 -68.500L-3.600 -65.200L-2.500 -64.600L-2.900 -62.300C-2.200 -60.900 -.500 -60.600 1.800 -61V-69z", c.SKIN if hasattr(c, "SKIN") else "#f0c8a0", width=.45) + circle(-1.100, -66.300, .45, BLACK) + path("M-2.700 -63.200H-1.200", line=BLACK, width=.35)
    out += piece(steel, [(-2.800, -68), (-2.200, -71.700), (1.200, -74), (5, -72.700), (6.700, -69), (6.300, -64), (7.300, -60.300)], [(7.300, -60.300), (3, -60), (-.300, -60.700), (1.500, -63), (.800, -67.600), (-2.800, -68)], width=.5)
    out += path("M-2.700 -68.200C-5 -69 -5 -71 -3.500 -71.500C-1 -72 2 -71 3.200 -69.500C1.500 -68.500 -.500 -68 -2.700 -68.200z", steel, width=.45) + circle(2.900, -69.300, .7, GOLD if steel == SILVER else BLACK, .3, BLACK) + strokes([(-1.500, -72.800), (2.500, -72), (5.500, -67), (5.500, -62)], line=line, width=.4)
    if plume:
        for p in ([(4, -73), (3, -78), (-1, -82), (-6, -81)], [(4, -73), (6, -79), (4, -84), (0, -86)], [(4.500, -73), (9, -77), (13, -76), (15, -72)]):
            out += tube(p, [1.500, 3.200, 3.400, .8], plume, .45)[0] + strokes(p[:3], line=c.ink(plume), width=.3)
    return out


def arm(points, steel):
    a, e, h = points
    line = c.ink(steel)
    out = fused([limb([a, e], [4.800, 3.900]), limb([e, h], [4.100, 2.900])], steel) + circle(*e, 2.200, steel, .4, BLACK)
    return out, circle(*h, 2, steel, .45, BLACK) + path(f"M{f(h[0] - 1.500)} {f(h[1] - .5)}h3", line=line, width=.35)


def rider(fill=SILVER, tack=RED, rear=False, steel=SILVER, badge="", mantle=None, hold="raised", tassels=False, edge=None, wild=False, kite=False, cover="", plume=None, lance=""):
    """A knight on a horse. hold: a sword raised, or upright before him, or a lance; with a badge he has a shield."""
    under, place = horse(fill, tack, rear, tassels=tassels, edge=edge, seat=not cover, wild=wild)
    lean = -20 if rear else 0
    out = back = ""
    if mantle:
        back += piece(mantle, [(4, -60), (10, -56), (13, -47), (17, -39), (16, -31), (12, -33), (9, -29), (4, -34)], [(4, -34), (4, -60)], width=.5) + strokes([(7, -56), (9, -46), (12, -35)], [(5, -50), (6.500, -42), (8, -33)], line=c.ink(mantle), width=.4)
    blade = group(c.sword(SILVER, GOLD), 0, -9.500, .62, .68)
    if hold == "raised":
        a, fist = arm([(-1, -57), (-9, -61.500), (-9.500, -73)], steel)
        out += back + a + turned(blade, 72 if rear else 30, -9.500, -73) + fist + torso(steel) + helmet(steel, plume) + circle(-1, -56.500, 3, steel, .45, BLACK)
    elif hold == "upright":
        out += back + torso(steel) + helmet(steel, plume)
        a, fist = arm([(3, -56), (1.500, -48.500), (-9, -50.500)], steel)
        out += turned(blade, -2, -9, -50.500) + a + fist + circle(3, -56.500, 3.200, steel, .45, BLACK) + path("M.500 -57.500q2.500 1.500 5 0", line=c.ink(steel), width=.35)
    else:
        out += back + torso(steel) + helmet(steel, plume) + lance
        a, fist = arm([(3, -56), (3, -48), (-6, -51)], steel)
        out += a + fist + circle(3, -56.500, 3.200, steel, .45, BLACK)
    shield = ""
    if badge:
        shield = turned(path("M-9.500 -9C-9 -17.500 9 -17.500 9.500 -9C9.500 0 5.500 10 0 20C-5.500 10 -9.500 0 -9.500 -9z", steel, width=.6) + path("M-8.200 -8.700C-7.500 -15.700 7.500 -15.700 8.200 -8.700C8.200 0 4.800 9 0 17.500C-4.800 9 -8.200 0 -8.200 -8.700z", line=c.ink(steel), width=.35) + badge, 66, 9, -47.500) if kite else turned(path("M-9 -13C-4 -15.500 4 -15.500 9 -13C10.500 -3 7 9 0 16C-7 9 -10.500 -3 -9 -13z", steel, width=.6) + badge, 22, 7, -46)
    seated = lambda g: f'<g transform="translate(3 -40) rotate({lean}) translate(-3 40)">{g}</g>' if lean else g
    back_ = (lambda g: group(g, 5.500, .800)) if wild else lambda g: g  # leaves room for the mane
    return under + place(back_(cover + seated(out))) + place(back_(plate_leg(steel) + seated(shield)))


turned = c.turned


def bull(fill=GOLD):
    """It walks to the left with its head low. 52 wide, 27 high."""
    line = c.ink(fill)
    body = piece(BLACK, [(-20, -21), (-15, -25), (-9, -26.300), (-2, -24.300), (7, -23.500), (15, -24), (20.500, -21.500), (22, -16), (19, -11)], [(19, -11), (13, -12.500), (6, -9.800), (-2, -8.900), (-10, -8.600), (-15.500, -10.500), (-19.500, -14), (-20, -21)], width=0)
    head = piece(BLACK, [(-15, -24), (-20.500, -24.500), (-24, -23), (-26, -18.500), (-28, -14.500)], [(-28, -14.500), (-28.300, -12.300), (-26, -11.200), (-23.500, -12)], [(-23.500, -12), (-20, -13.500), (-16, -12), (-15, -24)], width=0)
    def foot(points, w):
        x, y = points[-1]
        return limb(points, w), path(f"M{f(x - 1.500)} {f(y - .8)}L{f(x - 3.200)} {f(y + 1.800)}H{f(x - .6)}L{f(x - .3)} {f(y + .3)}L{f(x)} {f(y + 1.800)}H{f(x + 1.700)}L{f(x + 1.400)} {f(y - .8)}z", BLACK, width=.3)
    legs = [foot(p, w) for p, w in (([(-13, -13), (-16.500, -7.500), (-20, -4.500), (-22, -1.800)], [7, 4.300, 2.800, 2.500]), ([(16, -14), (14, -8.500), (9.500, -4.500), (6.500, -1.800)], [8, 5, 2.800, 2.500]),
                                    ([(-10.500, -12), (-12, -6.500), (-11.500, -4), (-13, -1.800)], [8, 4.800, 3, 2.600]), ([(18, -15), (21, -8.500), (21.500, -5), (24, -1.800)], [10.500, 5.600, 3, 2.600]))]
    tail = tube([(20.500, -21), (25, -22), (28, -16), (28.500, -10)], [1.900, 1.600, 1.300, 1.100], fill, .45)[0] + piece(fill, [(28, -11), (30.500, -7), (29, -2)], [(29, -2), (26.800, -6), (28, -11)], width=.45)
    out = tail + "".join(h + fused([l], fill, .95) for l, h in legs[:2]) + legs[2][1] + legs[3][1] + fused([body, head, legs[2][0], legs[3][0]], fill, 1)
    out += strokes([(-18.500, -23), (-15.500, -18), (-17.500, -13)], [(-8, -23), (-6.500, -17), (-9, -12)], [(13.500, -22), (11.500, -17), (14, -13)], [(-13.500, -12), (-15, -10)], [(-3, -13), (1, -12.500), (4, -13.500)], [(-20.500, -14.500), (-20, -17.500)], line=line, width=.45)
    out += piece(fill, [(-21, -24.300), (-23, -26.500), (-26, -27), (-27.700, -29)], [(-27.700, -29), (-27.500, -25.700), (-25.500, -24), (-23.300, -22.700)], [(-23.300, -22.700), (-21, -24.300)], width=.45)
    out += piece(fill, [(-20.500, -23.800), (-19.800, -26.500), (-21.300, -29.200)], [(-21.300, -29.200), (-17.800, -27.500), (-17.500, -23.800)], [(-17.500, -23.800), (-20.500, -23.800)], width=.45)
    out += piece(fill, [(-18.500, -23), (-14.500, -25), (-11.500, -22.500)], [(-11.500, -22.500), (-15, -20.500), (-18.500, -21.300)], [(-18.500, -21.300), (-18.500, -23)], width=.45)
    return out + path("M-24.300 -19.800q1.300 -1.200 2.500 0q-1.300 1 -2.500 0z", BLACK, width=.3) + strokes([(-24.800, -21), (-23, -21.600), (-21.500, -20.700)], [(-27.600, -13.800), (-26.700, -14.400)], [(-27.500, -12.400), (-26, -13), (-24.800, -12.700)], line=BLACK, width=.45)
