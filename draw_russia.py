#!/usr/bin/env python3
"""Draw six flags of regions of Russia with rich arms, after their laws and official descriptions.

They are our own shapes. draw_regions.py writes them into regions/.
"""
import math
import random

import charges as c
from draw_flags import circle, f, group, path, rect
from draw_lands import bands, imperial_crown, star
from draw_sweden import put, ring, salmon
from figures import piece, spline, strokes
from horses import fused, limb
from metals import GOLD, SILVER

BLACK, WHITE, SKIN = c.BLACK, "#fff", "#f6cda0"


def line_of(points, colour, width, cap="butt"):
    return path(spline(points), line=colour, width=width, more=f' stroke-linecap="{cap}"')


def mirrored(content):
    return content + group(content, 0, 0, -1, 1)


def order_ribbon(points, broad, edge=GOLD, red="#e5322d", dark="#5a2a08", core=.56):
    """A ribbon of an order along a soft line: red with an edge of gold on both sides."""
    return line_of(points, dark, broad + 1.600) + line_of(points, edge, broad) + line_of(points, red, broad * core)


def arms_shield(w, h, fill, content="", line=BLACK, width=2):
    """A French shield: its middle above on 0, 0; its corners below round, a small point under it."""
    a, r = w / 2, w * .11
    d = f"M{f(-a)} 0H{f(a)}V{f(h - r - 8)}C{f(a)} {f(h - 9)} {f(a - r * .5)} {f(h - 8)} {f(a - r)} {f(h - 8)}H{f(r * 1.100)}C{f(r * .5)} {f(h - 8)} {f(r * .2)} {f(h - 4)} 0 {f(h)}C{f(-r * .2)} {f(h - 4)} {f(-r * .5)} {f(h - 8)} {f(-r * 1.100)} {f(h - 8)}H{f(r - a)}C{f(-a + r * .5)} {f(h - 8)} {f(-a)} {f(h - 9)} {f(-a)} {f(h - r - 8)}z"
    return path(d, fill, width=0) + content + path(d, line=line, width=width)


def foot_of_shield(w, h, y, fill):
    """The lowest part of that shield, from y."""
    a, r = w / 2, w * .11
    return path(f"M{f(-a)} {f(y)}H{f(a)}V{f(h - r - 8)}C{f(a)} {f(h - 9)} {f(a - r * .5)} {f(h - 8)} {f(a - r)} {f(h - 8)}H{f(r * 1.100)}C{f(r * .5)} {f(h - 8)} {f(r * .2)} {f(h - 4)} 0 {f(h)}C{f(-r * .2)} {f(h - 4)} {f(-r * .5)} {f(h - 8)} {f(-r * 1.100)} {f(h - 8)}H{f(r - a)}C{f(-a + r * .5)} {f(h - 8)} {f(-a)} {f(h - 9)} {f(-a)} {f(h - r - 8)}z", fill, width=0)


# ---------------------------------------------------------------- Pskov

def cloud():
    """It hangs from the upper edge of the flag. 300 wide, 60 high, its middle on 0."""
    puffs = [(-118, 0, 32), (-82, 10, 34), (-42, 18, 38), (4, 20, 41), (48, 16, 38), (88, 8, 34), (121, -2, 30)]
    d = f"M-150 0C-150 24 -124 38 -106 32C-98 48 -66 52 -58 44C-50 62 -20 64 -8 54C6 68 38 62 44 48C58 60 86 54 92 38C112 44 146 26 150 0z"
    out = path(d, WHITE, "#22384a", 2)
    for x, y, r in puffs:
        out += path(f"M{f(x - r * .72)} {f(max(2, y + r * .1))}A{f(r * .8)} {f(r * .8)} 0 0 0 {f(x + r * .5)} {f(y + r * .52)}", line="#9fb9c9", width=1.800)
        out += path(f"M{f(x - r * .3)} 2A{f(r * .6)} {f(r * .6)} 0 0 0 {f(x + r * .45)} {f(max(4, y - r * .1))}", line="#c5d6e0", width=1.400)
    return out


def blessing_hand():
    """An open right hand that reaches down, its palm to us. Its wrist on 0, 0; 48 wide, 92 high."""
    line = "#7a4a22"
    out = path("M-13 0C-15 14 -24 20 -25 34C-26 46 -25 54 -21 58C-17 60 -15 56 -15 50L-13 42L-12 78C-12 84 -4 84 -4 78L-3.500 87C-3 93 5 93 5 87L5.500 84C6 89 13 89 13.500 83L14 74C16 79 22 77 22 71C23 54 25 36 20 20C17 12 15 8 15 0z", SKIN, line, 2)
    out += strokes([(-4, 78), (-3.500, 66), (-3.500, 50)], [(5, 87), (5.500, 68), (5, 50)], [(14, 76), (13.500, 64), (12.500, 49)], line=line, width=1.500)
    return out + strokes([(-14, 42), (-9, 32), (2, 24)], [(-10, 46), (2, 40), (18, 36)], [(-8, 22), (-4, 32), (-6, 44)], line="#c08a5a", width=1.400)


def snow_leopard():
    """The leopard of Pskov: it walks to the left, its right paw raised. 330 wide, 250 high."""
    fill, line = "#ffcc00", "#2b1c02"
    toes = lambda x, y: [circle(x + dx, y + dy, 8, BLACK) for dx, dy in ((-16, 6), (-5, 9), (7, 9))]
    claws = lambda x, y: "".join(path(f"M{x + dx - 5} {y + 10}q-3 8 -8 8q6 3 12 -5z", WHITE, line, 1) for dx in (-15, -4, 8))
    body = [(262, 205), (300, 214), (340, 222), (390, 216), (432, 224), (466, 246), (482, 280), (470, 312), (436, 300), (400, 290), (356, 308), (300, 318), (256, 300), (236, 262), (240, 226)]
    tail = limb([(462, 262), (478, 246), (474, 222), (450, 204), (438, 188), (446, 171), (459, 159), (463, 144)], [30, 21, 17, 16, 15, 15, 15, 14]) + circle(463.500, 143, 7, BLACK)
    parts = [tail, ring(fill, body, 0), limb([(292, 268), (276, 215), (272, 176)], [104, 76, 60]), limb([(272, 162), (246, 160), (226, 164)], [50, 40, 24]),
             limb([(262, 268), (222, 268), (200, 240), (189, 208)], [56, 36, 26, 24]), limb([(292, 280), (292, 328), (266, 356), (244, 370)], [66, 40, 30, 26]),
             limb([(404, 270), (398, 322), (372, 350), (346, 366)], [56, 40, 28, 26]), limb([(452, 270), (484, 318), (490, 346), (466, 368)], [78, 42, 28, 28]), circle(272, 166, 31, BLACK), circle(254, 164, 24, BLACK), *toes(240, 366), *toes(342, 364), *toes(464, 366),
             path("M276 140C278 126 290 120 298 124C303 134 300 150 292 160z", BLACK, width=0)]
    out = fused(parts, fill, 5, line)
    # the fur of breast and belly
    out += piece("#fff", [(238, 246), (252, 240), (258, 262), (262, 296)], [(262, 296), (250, 300), (238, 282), (232, 262), (238, 246)], width=0) + piece("#fff", [(306, 318), (340, 304), (372, 284)], [(372, 284), (362, 304), (336, 318), (306, 318)], width=0)
    # his spots, along the back closer together
    r = random.Random(11)
    for a, b, n in (((275, 216), (470, 262), 34), ((290, 244), (468, 292), 26), ((300, 280), (292, 340), 9), ((408, 292), (384, 338), 8), ((462, 292), (484, 336), 8), ((276, 190), (290, 236), 9), ((452, 200), (444, 178), 4), ((468, 238), (474, 226), 2)):
        for i in range(n):
            t = (i + .5) / n
            x, y = a[0] + (b[0] - a[0]) * t + r.uniform(-9, 9), a[1] + (b[1] - a[1]) * t + (14 * math.sin(math.pi * t * 3) if n > 20 else 0) + r.uniform(-7, 7)
            u, v, turn = r.uniform(3.500, 6), r.uniform(1.800, 3), r.uniform(-50, 20)
            out += c.turned(path(f"M{f(-u)} 0C{f(-u)} {f(-v)} {f(u)} {f(-v * 1.300)} {f(u)} 0C{f(u)} {f(v)} {f(-u)} {f(v * 1.200)} {f(-u)} 0z", "#c98a00", width=0), turn, x, y)
    out += "".join(claws(x, y) + strokes([(x - 10, y + 3), (x - 9, y + 9), (x - 11, y + 14)], [(x + 1, y + 4), (x + 2, y + 10), (x + 1, y + 15)], line=line, width=1.800) for x, y in ((240, 366), (342, 364), (464, 366)))
    # the raised paw
    out += "".join(path(f"M{x} {y}q-3 -9 {q} -14q4 6 5 12z", WHITE, line, 1) for x, y, q in ((174, 199, -3), (185, 193, -1), (197, 194, 2))) + fused([circle(x, y, 8.500, BLACK) for x, y in ((177, 202), (188, 197), (200, 199))] + [circle(189, 209, 13, BLACK)], fill, 4, line)
    # his head: open mouth, tongue, teeth, eye, ears, beard
    out += path("M212 170C222 168 238 170 254 176C252 188 240 196 226 194C230 188 226 182 214 178z", "#7a0d10", line, 2) + path("M236 184C224 180 214 178 208 184C204 190 212 194 216 189C224 190 232 192 238 189z", "#e8141c", line, 1.500)
    out += path("M216 171l2 8l5 -7zM248 176l-2 -8l-6 6zM228 193l3 -7l4 6z", WHITE, line, .8) + path("M226 194C222 202 230 204 230 212C236 206 240 212 246 216C246 208 256 208 262 214C264 204 260 194 254 186C246 196 236 197 226 194z", fill, line, 2)
    out += path("M212 154C216 146 226 144 230 148C228 156 220 162 213 162C210 160 210 157 212 154z", BLACK, width=0) + path("M282 144C284 134 290 128 296 129C298 138 295 147 289 153z", "#c98a00", width=0) + strokes([(278, 146), (284, 154), (290, 160)], line=line, width=2)
    out += path("M242 152C246 145 256 146 258 153C254 158 246 158 242 152z", WHITE, line, 1.500) + circle(249, 152, 3, BLACK) + strokes([(238, 146), (248, 141), (260, 146)], [(270, 170), (276, 182), (274, 196)], [(280, 172), (288, 186), (286, 202)], line=line, width=2)
    return out + strokes([(330, 300), (322, 286), (324, 272)], [(424, 306), (416, 290), (420, 268)], [(448, 312), (436, 296), (436, 272)], [(256, 300), (248, 286), (240, 280)], line=line, width=2)


def pskov():
    """Law 1916-OZ of 28 December 2018: blue; at the hoist white with a Pskov pattern of triangles; the arms: a golden leopard, above him a hand out of a cloud."""
    blue, out = "#008cd6", rect(0, 0, 600, 400, "#008cd6") + rect(0, 0, 82, 400, WHITE)
    for i in range(10):
        y = 20 + 40 * i
        out += path(f"M30 {y}L76 {y - 20}V{y + 20}z", blue, width=0) + path(f"M44 {y}L76 {y - 14}V{y + 14}z", WHITE, width=0) + path(f"M55 {y}L76 {y - 9}V{y + 9}z", blue, width=0)
    return 600, 400, out + group(blessing_hand(), 340, 50, 1.050) + group(cloud(), 342, 0) + snow_leopard()


# ---------------------------------------------------------------- Novgorod

def throne():
    """Gold, a red cushion on it, a candlestick with three candles behind, a sceptre and a cross crossed. 84 wide, 118 high, its foot on 0."""
    dark, gold = "#7a5200", "#e5b52a"
    def staff(turn, top):
        return c.turned(path("M-1.800 0V-78H1.800V0z", gold, dark, 1) + group(top, 0, -78), turn, 0, -36)
    out = staff(-38, path("M-1.800 0V-6H-7V-10H-1.800V-15H1.800V-10H7V-6H1.800V0z", gold, dark, 1)) + staff(38, path("M0 -14L4 -7L0 0L-4 -7z", gold, dark, 1) + circle(0, -15, 2, gold, 1, dark))
    for x, y in ((-13, -108), (0, -112), (13, -108)):
        out += rect(x - 1.500, y, 3, 14, WHITE, .8, dark) + path(f"M{x} {y - 7}q3 5 0 7q-3 -2 0 -7z", "#e02020", width=0)
    out += path("M-15 -94H-11C-10 -88 -6 -88 -2 -88V-96H2V-88C6 -88 10 -88 11 -94H15C15 -84 8 -83 3 -82V-74H-3V-82C-8 -83 -15 -84 -15 -94z", gold, dark, 1)
    out += path("M-17 -34V-68L-10 -76L0 -80L10 -76L17 -68V-34z", gold, dark, 1.500) + path("M-10 -40V-64C-10 -72 10 -72 10 -64V-40z", "#c4921a", dark, .8)
    out += path("M-31 -8V-50H-25V-34H25V-50H31V-8H20V-12C18 -24 8 -26 0 -31C-8 -26 -18 -24 -20 -12V-8z", gold, dark, 1.500) + "".join(circle(s * 28, -53, 3.500, gold, 1.200, dark) for s in (-1, 1))
    out += path("M-22 -34C-20 -48 -10 -50 0 -50C10 -50 20 -48 22 -34z", "#e3241c", dark, 1.200)
    return out + rect(-38, -8, 76, 8, gold, 1.500, dark) + rect(-42, -1, 84, 7, gold, 1.500, dark) + path("".join(f"M{x} -6v4" for x in range(-32, 33, 8)), line=dark, width=1)


def novgorod():
    """Law 223-OZ of 24 December 2007: blue, white and red, the white twice as wide; on it the shield of the arms, a quarter of the flag's length wide."""
    w, h = 150, 184
    bears = mirrored(put(c.bear(BLACK, "#3a3f47"), -47, 87, high=112, flip=True))
    fish = mirrored(put(salmon(SILVER, SILVER), -36, 159, wide=58, flip=True))
    inside = foot_of_shield(w, h, 142, "#0f6fb4") + group(throne(), 0, 136, 1.020) + bears + fish
    return 600, 400, rect(0, 0, 150.500, 400, "#2d418d") + rect(150, 0, 300.500, 400, WHITE) + rect(450, 0, 150, 400, "#d03427") + group(arms_shield(w, h, "#d3d5d8", inside), 300, 108)


# ---------------------------------------------------------------- Voronezh

def voronezh():
    """Law 50-OZ of 5 July 2005: red; from the hoist a hill of yellow stones, on it an overturned white jug, out of it water runs down."""
    y, o = "#ffd500", "#f29a1f"
    stone = lambda d, shade: path(d, y, width=0) + path(shade, o, width=0) + path(d, line=BLACK, width=3.500)
    out = stone("M0 104C38 90 74 110 84 146C92 178 92 204 106 236L0 260z", "M0 104C38 90 74 110 84 146L88 176C74 128 40 104 0 114z")
    out += stone("M0 208C30 202 62 214 74 238L60 290L0 300z", "M0 208C30 202 62 214 74 238C52 222 26 214 0 218z")
    out += stone("M26 268C32 236 62 222 104 218C142 214 172 222 181 244L184 276L110 300z", "M26 268C32 236 62 222 104 218C142 214 172 222 181 244C140 226 60 232 26 268z")
    out += stone("M0 264C52 254 106 262 134 284L100 352L0 372z", "M0 264C52 254 106 262 134 284C94 270 44 266 0 276z")
    out += stone("M84 350C82 314 128 282 181 267C208 280 222 304 222 332L150 362z", "M84 350C82 314 128 282 181 267C138 290 106 314 96 348z")
    out += stone("M24 400C28 372 66 350 114 340C150 334 190 332 226 328C246 344 250 372 246 400z", "M24 400C28 372 66 350 114 340C150 334 190 332 226 328C150 344 64 358 40 400z")
    # water
    out += path("M146 176C190 228 246 306 258 400H350C322 356 306 322 288 290C288 246 238 204 176 162z", WHITE, BLACK, 3.500)
    out += strokes([(158, 188), (214, 250), (246, 300), (300, 400)], [(166, 178), (226, 236), (266, 288), (322, 362)], [(172, 170), (240, 224), (282, 276), (288, 292)], [(214, 218), (254, 244), (286, 278)], line=BLACK, width=3)
    jug = "M4 -25C-3 -10 -3 10 4 25H17C22 22 24 18 26 14C44 48 92 52 122 26C132 18 142 18 150 20C156 22 162 28 168 35H178C170 14 170 -14 178 -35H168C162 -28 156 -22 150 -20C142 -18 132 -18 122 -26C92 -52 44 -48 26 -14C24 -18 22 -22 17 -25z"
    jug = path(jug, WHITE, width=0) + path("M26 14C44 48 92 52 122 26C132 18 142 18 150 20C130 8 118 14 100 26C76 40 46 34 26 14z", "#cfd2d6", width=0) + path(jug, line=BLACK, width=3.500)
    jug += strokes([(17, -25), (12, 0), (17, 25)], [(126, -23), (121, 0), (126, 23)], [(168, -34), (160, 0), (168, 34)], line=BLACK, width=3)
    return 600, 400, rect(0, 0, 600, 400, "#da251d") + out + c.turned(jug, 48, 47, 48)


# ---------------------------------------------------------------- Penza

def tied_sheaf():
    """Slender, of gold, tied with a red ribbon. 34 wide, 100 high, around 0, 0."""
    dark = "#5a3d00"
    out = path("M-7 18C-14 -6 -19 -26 -15 -38C-11 -48 -5 -50 0 -51C5 -50 11 -48 15 -38C19 -26 14 -6 7 18L10 49C4 51 -4 51 -10 49z", GOLD, dark, 1.500)
    out += strokes([(-4, 18), (-8, -8), (-7, -24)], [(0, 18), (0, -4), (0, -22)], [(4, 18), (8, -8), (7, -24)], [(-4, 26), (-6, 48)], [(0, 26), (0, 49)], [(4, 26), (6, 48)], line=dark, width=1)
    for x, y, a in ((-12, -26, -8), (12, -26, 8), (-6, -31, -4), (6, -31, 4), (0, -26, 0), (0, -39, 0), (-9, -14, -10), (9, -14, 10)):
        out += c.turned(path("M0 8C-5 4 -5 -5 0 -10C5 -5 5 4 0 8z", "#ffdf5c", dark, 1) + path("M0 7V-8M-3.500 -1L0 3L3.500 -1", line=dark, width=.7), a, x, y)
    return out + group(c.bow("#e5322d"), 0, 21, 1.250)


def penza():
    """Article 15 of the statute of 15 April 2022: a green stripe at the hoist, a fifth of the length, then yellow with the full arms, two thirds of the height."""
    w, h, green = 124, 146, "#24644a"
    left = order_ribbon([(-30, -4), (-52, -17), (-76, -14), (-84, 8), (-76, 36)], 15) + order_ribbon([(-90, 30), (-76, 38), (-77, 74), (-80, 112), (-74, 140)], 15)
    left += path("M-97 24L-84 42L-70 34z", "#a81f1c", "#5a2a08", 1) + order_ribbon([(-52, 158), (-66, 168), (-88, 160)], 15) + path("M-86 126L-86 152L-66 146z", "#a81f1c", "#5a2a08", 1)
    out = mirrored(left) + order_ribbon([(-58, 152), (-30, 160), (0, 163), (30, 160), (58, 152)], 16)
    out += arms_shield(w, h, green, "".join(group(tied_sheaf(), x, 70, 1.080) for x in (-39, 0, 39)))
    return 600, 400, rect(0, 0, 120.500, 400, green) + rect(120, 0, 480, 400, "#f7c02e") + group(out + group(imperial_crown("#6a4600"), 0, 2, .56), 360, 152)


# ---------------------------------------------------------------- Kemerovo

def rayed_crown():
    """A crown of long points, its middle one with a trefoil. 100 wide, 74 high, its foot on 0."""
    dark, points = "#8a5a00", []
    for x, y in ((-46, -36), (-34, -22), (-34, -50), (-22, -24), (-18, -56), (-10, -26), (0, -60), (10, -26), (18, -56), (22, -24), (34, -50), (34, -22), (46, -36)):
        points.append(f"{x} {y}")
    out = path("M-32 -10L" + "L".join(points) + "L32 -10z", "#ffd21a", dark, 1.300) + path("M-40 -28L-30 -12M-27 -40L-20 -12M-10 -26L-9 -13M27 -40L20 -12M40 -28L30 -12M10 -26L9 -13M0 -54V-14", line="#e08a00", width=2)
    out += path("M-34 -12C-14 -17 14 -17 34 -12L32 0C14 -5 -14 -5 -32 0z", "#ffc400", dark, 1.300) + strokes([(-28, -6), (0, -10), (28, -6)], line="#e08a00", width=1.500)
    return out + circle(0, -68, 5, "#ffd21a", 1.300, dark) + circle(-6, -62, 4, "#ffd21a", 1.300, dark) + circle(6, -62, 4, "#ffd21a", 1.300, dark) + circle(0, -63, 2, "#e08a00")


def kemerovo():
    """Law 42-OZ of 7 June 2002 as changed by 23-OZ of 10 March 2020: a blue stripe at the hoist, a third of the length, then red; on the blue the arms."""
    w, h, gold = 116, 130, "#ffd21a"
    inside = path("M-58 74V80V92H58V74L0 14z", BLACK, width=0) + foot_of_shield(w, h, 104, "#0b9c4a") + rect(-58, 90, 116, 14.500, BLACK) + path("M-58 74L0 14L58 74", line=gold, width=4)
    inside += group(star(12, gold), 0, 14)
    tool = path("M-2.200 -46H2.200V44H-2.200z", gold, "#7a5200", .8)
    inside += c.turned(tool + path("M-10 -50H7L13 -41L7 -38H-10z", gold, "#7a5200", .8), 54, 2, 76) + c.turned(tool + path("M-24 -33C-14 -48 14 -48 24 -33C12 -41 -12 -41 -24 -33z", gold, "#7a5200", .8), -54, -2, 76)
    ears = "".join(c.turned(group(c.ear(gold, stalk=44, beard=3, n=6), 0, 0, 1.180), a, x, 118) for a, x in ((-7, -2), (7, 2), (0, 0)))
    ribbon = order_ribbon([(-28, -4), (-44, -18), (-60, -20), (-74, -8), (-66, 10), (-68, 26)], 14) + order_ribbon([(-60, 34), (-78, 36), (-80, 50), (-70, 72), (-76, 96), (-70, 118), (-74, 138), (-56, 148), (-40, 136), (-22, 134), (-6, 146)], 14)
    return 600, 400, rect(0, 0, 200.500, 400, "#0051ba") + rect(200, 0, 400, 400, "#ee1c24") + group(mirrored(ribbon) + group(rayed_crown(), 0, 0) + arms_shield(w, h, "#ee1c24", inside + ears), 100, 90, 1.020)


# ---------------------------------------------------------------- Altai Krai

def altai_wreath():
    """Ears of wheat with a blue ribbon around them, open above. 200 wide, 208 high, around 0, 0."""
    blue, out = "#0a7cc4", ""
    at = lambda a, k=1: (88 * k * math.sin(math.radians(a)), 92 * k * math.cos(math.radians(a)))
    out += line_of([at(a) for a in range(18, 172, 14)], blue, 15)
    for i, a in enumerate(range(20, 166, 18)):
        for k, lean in ((1.090, 14), (1, 0), (.91, -14)):
            x, y = at(a, k)
            out += c.turned(group(c.ear("#ffd21a", stalk=2, beard=4, n=7), 0, 0, 1.500), 90 - a + lean, x, y)
        (x, y), (u, v) = at(a - 3, .88), at(a + 6, 1.140)
        out += path(f"M{f(x)} {f(y)}L{f(u)} {f(v)}L{f(at(a + 14, 1.130)[0])} {f(at(a + 14, 1.130)[1])}L{f(at(a + 5, .87)[0])} {f(at(a + 5, .87)[1])}z", blue, "#06476f", .8) if i % 2 == 1 else ""
    out += path("M10 90L34 78L44 92L30 104L10 98z", "#ffd21a", "#8a6500", 1) + path("M18 93L38 84M22 98L40 90", line="#8a6500", width=1)
    return mirrored(out) + path("M-18 80C-8 86 8 86 18 80L16 98C8 92 -8 92 -16 98z", blue, "#06476f", 1)


def furnace():
    """A furnace of the 18th century, white, with smoke; mountains on both sides. Inside 100 x 58, its foot on 58."""
    out = path("M-50 58V42C-44 34 -38 32 -34 36C-28 38 -24 46 -18 58z", WHITE, "#22384a", 1) + path("M50 58V30C40 36 32 46 20 58z", WHITE, "#22384a", 1) + path("M50 38L30 56M50 46L38 57", line="#0a7cc4", width=1.500)
    out += path("M4 8C8 0 16 6 20 3C26 -1 32 6 38 2C40 8 34 14 28 12C22 17 14 12 4 14z", WHITE, "#8fb4cc", .8)
    out += path("M-20 58V36L-14 24L-7 18V10H7V18L14 24L20 36V58z", WHITE, BLACK, 1.500) + rect(-8.500, 7, 17, 4, WHITE, 1.200) + path("M-15 58V42C-15 34 -4 34 -4 42V58zM4 58V42C4 34 15 34 15 42V58z", BLACK, width=0) + path("M-7 18H7M0 18V36M-14 25L-8 32M14 25L8 32", line=BLACK, width=1.200)
    return out


def vase():
    """The great vase of Kolyvan, of green jasper. 62 wide, 34 high, around 0, 0."""
    dark = "#04331c"
    out = path("M-31 -17H31V-13H29C26 -2 14 2 7 4H-7C-14 2 -26 -2 -29 -13H-31z", "#0c7a40", dark, 1.200) + path("M-29 -13H29M-24 -6C-10 1 10 1 24 -6", line=dark, width=1)
    return out + path("M-7 4H7L5 10H-5zM-5 10H5L9 14H15V18H-15V14H-9z", "#0c7a40", dark, 1.200) + strokes([(-20, -10), (-14, -4), (-8, 0)], [(20, -10), (14, -4), (8, 0)], line="#3fae72", width=1.200)


def altai_krai():
    """Law of 29 June 2000, in the proportions 2:3 of law 73-ZS of 3 October 2025: red; at the hoist a blue stripe, a sixth of the length, with a yellow ear; on the red the arms."""
    y, out = "#fcd116", rect(0, 0, 600, 400, "#cc0000") + rect(0, 0, 100, 400, "#0080ff")
    out += rect(48.500, 262, 3, 138, y)
    for i in range(3):
        top = 116 + 46 * i
        out += path(f"M48 {top + 24}V{top + 60}L15 {top + 34}V{top - 2}z", y, width=0) + path(f"M52 {top + 24}V{top + 60}L85 {top + 34}V{top - 2}z", y, width=0)
    out += path("".join(f"M{f(50 + x)} {f(88 + abs(x) * .45)}V{f(136 - abs(x) * .8)}" for x in (-21, -15, -9, -3, 3, 9, 15, 21)), line=y, width=2.600)
    w, h = 104, 124
    inside = rect(-52, 0, 104, 62, "#0a7cc4") + group(furnace(), 0, 0, 1.040) + path("M-52 62H52", width=2) + group(vase(), 0, 90)
    return 600, 400, out + group(altai_wreath() + group(arms_shield(w, h, "#d8141c", inside), 0, -64), 350, 200, 1.180)


DRAWN = {"RU-PSK": pskov, "RU-NGR": novgorod, "RU-VOR": voronezh, "RU-PNZ": penza, "RU-KEM": kemerovo, "RU-ALT": altai_krai}
