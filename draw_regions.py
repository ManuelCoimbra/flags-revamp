#!/usr/bin/env python3
"""Draw flags of regions whose pictures on Wikimedia Commons ask for more than these fonts can keep to, or that have none.

They follow the official descriptions, in our own shapes. Writes them into regions/, next to the public-domain pictures.
"""
import math
from pathlib import Path

import charges as c
import tropics
from draw_flags import circle, f, group, path, rect, letters
from figures import piece, soft, strokes, tube
from horses import horse
from draw_towns import outlines
from metals import GOLD, SILVER
import draw_africa
import draw_counties
import draw_france
import draw_lands
import draw_peru
import draw_russia
import draw_slovakia
import draw_sweden

OUT = Path(__file__).resolve().parent / "regions"
BLACK = c.BLACK


def clipped(shape, content, name="a"):
    return f'<clipPath id="{name}"><path d="{shape}"/></clipPath><g clip-path="url(#{name})">{content}</g>'


# ---------------------------------------------------------------- Italy

def emilia_romagna():
    """L.R. 46/1989: a right-angled trapezium, green, its upper side a wave, in a white square edged green; on the flag with the red bar and the name."""
    green, red = "#009a44", "#ef3340"
    out = rect(0, 0, 750, 500, "#fff")
    x, y, s = 275, 88, 200
    out += path(f"M{x} {y}h{s}v{s}h{-s}zM{x + 5} {y + 5}v{s - 10}h{s - 10}v{-s + 10}z", green, width=0)
    out += path(f"M{x + 5} {y + 60}C{x + 40} {y + 36} {x + 76} {y + 46} {x + 104} {y + 53}C{x + 135} {y + 61} {x + 165} {y + 61} {x + 195} {y + 48}V{y + 190}L{x + 5} {y + 98}z", green, width=0)
    out += rect(x, y + 222, s, 18, red)
    words = list(outlines("Regione Emilia-Romagna", 23, "bodoni/LibreBodoni-Bold"))
    at, long, text = 0, sum(w for _, w in words), ""
    for d, w in words:
        text += f'<g transform="translate({f(at + w / 2)} 0)">' + path(d, green, width=0) + "</g>" if d else ""
        at += w
    return 750, 500, out + group(text, x, y + 266, s / long, 1.050)


def pegasus():
    """Rearing to the right, both wings raised. 74 wide, 68 high."""
    fill = "#c3c7cc"
    line = "#4a4f57"
    body, place = horse(fill, None, rear=True, seat=False, mane=fill)
    wings = ""
    for bx, by, k, turn in ((-3, -3, .92, -13), (0, 0, 1, 0)):  # the far wing, then the near one
        wing = ""
        for i in range(9):  # quills
            wing += c.turned(tropics.plume(35 - i * 1.900, 2.700, fill, BLACK, 3, .5, line), 223 + i * 8.500, -3 + i * 1.700, -5 + i * 1.100)
        for i in range(8):
            wing += c.turned(tropics.plume(20 - i * .9, 2.700, fill, BLACK, 2.300, .45, line), 221 + i * 10, -3.500 + i * 1.300, -3.500 + i * 1.300)
        for i in range(6):
            wing += c.turned(tropics.plume(9.500 - i * .5, 2.500, fill, BLACK, 1.500, .4), 216 + i * 13, -4 + i * .9, -2 + i * 1.200)
        wing += piece(fill, [(-7, 1), (-7.500, -4), (-4, -7), (-1, -5)], [(-1, -5), (2, 0), (6, 5), (4, 8)], [(4, 8), (-2, 7), (-7, 1)], width=.5) + strokes([(-5, 0), (-2, 3), (2, 5.500)], [(-4, -3), (0, 1), (4, 5)], line=line, width=.35)
        wings += place(f'<g transform="translate({-9 + bx} {-34 + by}) rotate({-16 + turn}) scale({k})">{wing}</g>')
    return c.flipped(body + wings)


def tuscany():
    """L.R. 44/1975 and 18/1995: white, two red bars, the silver Pegasus."""
    red = "#d2232a"
    out = rect(0, 0, 750, 500, "#fff") + rect(0, 42, 750, 54, red) + rect(0, 404, 750, 54, red)
    return 750, 500, out + group(pegasus(), 384, 366, 3.050)


def moor():
    """A Moor's head to the right with a white band on the forehead, tied behind. 50 wide, 60 high."""
    dark, light_ = "#1d1b1b", "#fff"
    out = path("M-19 -7L-30 -13C-29 -9 -27 -7 -25 -6L-31 1C-27 1 -23 0 -19 -3z", light_, dark, 1.300)
    head = ("M-14 30C-9 24 -9 20 -12 15C-21 9 -23 -4 -17 -14C-11 -25 5 -29 15 -22C21 -18 22 -12 20 -6C20 -3 22 1 25 5C26 7 24 8 21.500 8.200"
            "C22.500 10 23 11 22 12C23.500 13 23.500 15 21.500 16C22 19 21 23 16 23C11 23 8 22 6 22C4 25 5 28 8 31C1 34 -8 33 -14 30z")
    out += path(head, dark, dark, 1)
    # tight curls above and below the band
    for x, y in ((-13, -19), (-7, -23), (0, -25), (7, -25), (13, -22.500), (-19, 0), (-19.500, 6), (-17, 11.500), (-12.500, 14)):
        out += circle(x, y, 3.400, dark)
    out += path("M-19.500 -8C-10 -13 6 -16 21 -12.500L20.500 -5.500C8 -9 -8 -7 -19 -1z", light_, dark, 1.200)
    out += path("M-17 -5C-6 -10.500 8 -12 19 -9.500", line="#9a9a9a", width=.8)
    out += path("M11 -1.500C13 -3.500 17 -3.500 19 -1.500C17 .800 13.500 .800 11 -1.500z", light_, width=0) + circle(15.800, -1.500, 1.500, dark)
    out += path("M10 -4.500Q15 -7 19.500 -4.500M20 8C18 8.500 17 7 17.500 5.500M21.500 12.200C18.500 12.500 15.500 13 13.500 14.500M-7 0C-4 -2 -1 1 -3 4C-4 6 -6 6 -7 5", line="#8d8786", width=.9)
    return out + path("M-12.500 15C-6 22 0 22.500 6 22", line="#5a5453", width=.8)


def sardinia():
    """L.R. 10/1999: white with a red cross, in each quarter a Moor's head with a band on the forehead, turned away from the hoist. 3:5."""
    red, w, h, arm = "#da291c", 800, 480, 96
    out = rect(0, 0, w, h, "#fff") + path(f"M{(w - arm) / 2} 0h{arm}v{(h - arm) / 2}H{w}v{arm}H{(w + arm) / 2}V{h}h{-arm}V{(h + arm) / 2}H0v{-arm}H{(w - arm) / 2}z", red, width=0)
    for x in (178, 622):
        for y in (94, 382):
            out += group(moor(), x, y, 2.450)
    return w, h, out


def puglia():
    """L.R. 28/1988, 22/2001 and 10/2011: white between green and red; a Samnite shield with six rings, a red octagon edged blue, an olive tree; Frederick's crown."""
    green, red, blue, gold, grey = "#0f7b33", "#e30613", "#2b4bd0", "#fbdc0a", "#dfe1e4"
    out = rect(0, 0, 750, 500, "#fff") + rect(98, 0, 52, 500, green) + rect(600, 0, 52, 500, red)
    x, y, w, h = 281, 192, 188, 228
    shield = f"M{x} {y}h{w}v{h - 12}q0 12 -12 12h{-w / 2 + 24}q-8 2 -12 14q-4 -12 -12 -14h{-w / 2 + 24}q-12 0 -12 -12z"
    inside = rect(x, y, w, h + 20, blue) + rect(x, y, w, 42, gold, 2)
    inside += "".join(circle(x + 21.500 + i * 29, y + 21, 9.500, green, 1) for i in range(6))
    cx, cy = x + w / 2, y + 42 + (h - 42) / 2 + 1
    octagon = lambda r: "M" + "L".join(f"{f(cx + r * math.cos(math.radians(22.500 + 45 * k)))} {f(cy + r * math.sin(math.radians(22.500 + 45 * k)))}" for k in range(8)) + "z"
    inside += path(octagon(100), red, width=2) + path(octagon(80), grey, width=1.600)
    out += clipped(shield, inside) + path(shield, width=2.600)
    bark, leaf = "#a5745a", "#4f6f5d"
    tree = c.leafy_tree(leaf, bark, None, 58, 74, 190, 4, 7.500, 3.300, "olive", "#2c4337")
    out += group(tree, cx, cy + 60, 1.600)
    # the crown: a ring of plates, higher at the back, with stones
    k = "M-88 -26C-86 4 -40 20 0 20C40 20 86 4 88 -26C82 -44 40 -52 0 -52C-40 -52 -82 -44 -88 -26z"
    crown = path(k, "#c9a60a", width=2.200) + path("M-80 -27C-60 -40 -30 -44 0 -44C30 -44 60 -40 80 -27C60 -14 30 -10 0 -10C-30 -10 -60 -14 -80 -27z", "#fff", width=1.600)
    crown += path("M-88 -26C-86 4 -40 20 0 20C40 20 86 4 88 -26C70 -8 34 -1 0 -1C-34 -1 -70 -8 -88 -26z", gold, width=2)
    crown += path("M-84 -17C-66 0 -32 5 0 5C32 5 66 0 84 -17M-80 -6C-62 10 -30 15 0 15C30 15 62 10 80 -6", line="#7a6400", width=1)
    crown += path("M-88 -26q-8 3 -2 9q4 6 6 1M88 -26q8 3 2 9q-4 6 -6 1", gold, width=1.600)
    for a, b, r, col in ((0, 9.500, 7, "#5aa3c9"), (-34, 6.500, 5.500, "#3f9a63"), (34, 6.500, 5.500, "#3f9a63"), (-62, -1, 4.500, "#5aa3c9"), (62, -1, 4.500, "#5aa3c9")):
        crown += path(f"M{a - r * 1.500} {b}L{a} {b - r}L{a + r * 1.500} {b}L{a} {b + r}z", "#fff3a0", width=1) + circle(a, b, r * .5, col, .9)
    for a, b in ((-48, 3), (-17, 9), (17, 9), (48, 3)):
        crown += circle(a, b, 2.300, "#fff", .8)
    return 750, 500, out + group(crown, cx, 160, 1.040)


# ---- Veneto

def lion_of_saint_mark():
    """Winged, with a halo, walking to the left, a paw on the open book. In a square of 100, on the ground at 88."""
    coat, dark, mane, shade = "#dc9a45", "#4a2a0c", "#8a521c", "#b9752b"
    out = ""

    def leg(points, widths, toe, colour=coat):
        x, y = points[-1]
        foot = path(f"M{f(x + 3.200)} {f(y - 3)}C{f(x + 4)} {f(y + 1)} {f(x + 3)} {f(y + 2)} {f(x + 1)} {f(y + 2)}H{f(x - 5.500)}C{f(x - 8)} {f(y + 2)} {f(x - 7.500)} {f(y - 1.500)} {f(x - 5)} {f(y - 2)}C{f(x - 3.500)} {f(y - 3)} {f(x - 2)} {f(y - 4)} {f(x - 1)} {f(y - 4)}z", colour, dark, .5)
        foot += path(f"M{f(x - 5.300)} {f(y + 1.800)}q-.6 -1.300 .1 -2.400M{f(x - 3)} {f(y + 1.900)}q-.6 -1.300 .1 -2.500M{f(x - .700)} {f(y + 1.900)}q-.5 -1.300 .2 -2.300", line=dark, width=.4)
        return tube(points, widths, colour, .5)[0].replace(BLACK, dark) + foot

    def plumes(n, long, broad, a0, a1, step, colour="#f2f3f5"):
        w = ""
        for i in range(n):
            t = i / (n - 1)
            w += c.turned(tropics.plume(long * (1 - .45 * t), broad, colour, dark, 2.500, .4, "#9aa2ad"), a0 + (a1 - a0) * t, step[0] * i, step[1] * i)
        return w
    # the far wing, in front of the breast
    far = plumes(9, 40, 2.700, 158, 188, (.900, -.200)) + plumes(7, 24, 2.500, 154, 190, (1.100, -.200)) + plumes(6, 12, 2.400, 150, 192, (1.200, 0))
    out += f'<g transform="translate(16.500 71)">{far}</g>'
    # tail, with its tuft
    out += tube([(84, 52), (90, 60), (96.500, 60), (98, 51), (94, 43), (90, 37), (91.500, 31)], [3.600, 2.700, 2.400, 2.300, 2.300, 2.400, 2.600], coat, .5)[0].replace(BLACK, dark)
    out += piece(coat, [(89.500, 34), (86, 29), (87.500, 24), (90, 26), (91, 21.500), (93.500, 25.500), (97, 25), (95.500, 30), (93, 34)], [(93, 34), (89.500, 34)], width=.5) + strokes([(91, 33), (90, 28)], [(92, 33), (93, 28)], line=dark, width=.4)
    # legs on the far side
    out += leg([(76, 56), (75, 67), (69, 74), (65, 84)], [12, 8, 4.700, 4.300], 0, shade)
    out += leg([(40, 60), (32, 66), (27, 67), (22, 68.500)], [9, 6, 4.600, 4.300], 0, shade)
    # body
    out += piece(coat, [(34, 38), (46, 40.500), (60, 41.500), (72, 41), (81, 43.500), (86, 50), (86.500, 58)], [(86.500, 58), (80, 64), (73, 62), (64, 60.500), (54, 62), (46, 66), (38, 68)], [(38, 68), (32, 54), (34, 38)], width=.6)
    out += piece(shade, [(46, 66), (54, 62), (64, 60.500), (73, 62)], [(73, 62), (66, 64), (62, 63.200), (59, 67), (56.500, 64.500), (53, 69), (51, 66), (47.500, 70.500), (46, 66)], width=.45)
    out += leg([(80, 53), (82.500, 64), (80, 72), (86, 79), (86.500, 85)], [15, 11, 6, 4.900, 4.500], 0)
    out += leg([(43, 57), (43.500, 68), (42.500, 77), (41.500, 85)], [12, 7.600, 5.300, 4.900], 0)
    out += strokes([(74, 47), (71.500, 53), (73.500, 60)], [(50, 46), (53, 52), (51.500, 58)], [(79, 60), (77.500, 65), (76.500, 70)], [(58, 45), (66, 45.500)], [(61, 57), (68, 57)], [(83, 48), (84.500, 54)], [(45, 70), (45.300, 78)], [(83, 70), (85, 75)], line=shade, width=.7)
    # the near wing, raised over the back
    near = plumes(11, 50, 3.100, 226, 282, (.950, .600)) + plumes(9, 31, 3, 222, 284, (1.050, .650)) + plumes(7, 16, 2.800, 218, 286, (1.100, .700))
    out += f'<g transform="translate(48 44) rotate(-4)">{near}' + piece("#f2f3f5", [(-3, 3), (-4, -3), (1, -5), (6, 0), (9, 7), (4, 9), (-3, 3)], width=.4) + "</g>"
    # halo, mane and face
    out += circle(28, 33, 14.500, "#ffe14a", .7, dark)
    locks = ""
    for ring_, (n, r0, r1) in enumerate(((22, 12.500, 19), (18, 9, 15.500), (15, 6, 12))):
        for i in range(n):
            a = 2 * math.pi * i / n + ring_ * .2
            down = 1 + max(0, math.sin(a)) * (1.050 if math.cos(a) > -.45 else .4) + .250 * max(0, math.cos(a))
            if ring_ == 0 and math.sin(a) < -.2:
                continue
            x0, y0, x1, y1 = 30 + r0 * .75 * math.cos(a), 36 + r0 * .8 * math.sin(a), 30 + r1 * .85 * down * math.cos(a + .12), 36 + r1 * .85 * down * math.sin(a + .12)
            nx, ny = -math.sin(a) * 2.300, math.cos(a) * 2.300
            mx, my = (x0 + x1) / 2 + nx * .9, (y0 + y1) / 2 + ny * .9
            locks += path(f"M{f(x0 - nx)} {f(y0 - ny)}Q{f(mx - nx)} {f(my - ny)} {f(x1)} {f(y1)}Q{f(mx + nx)} {f(my + ny)} {f(x0 + nx)} {f(y0 + ny)}z", (shade if ring_ == 2 else mane), dark, .4)
    out += circle(31, 38, 11, mane) + locks
    face = path("M-7 -8C-4 -11 4 -11 7 -8C8.500 -5 8 -1 6.500 2C6 6 4 9 0 9.500C-4 9 -6 6 -6.500 2C-8 -1 -8.500 -5 -7 -8z", coat, dark, .5)
    face += path("M-1.700 -6C-1.200 -3 -1.300 0 -2.600 2.500C-1.500 4 1.500 4 2.600 2.500C1.300 0 1.200 -3 1.700 -6z", "#edb768", width=0) + path("M-2.600 2.300H2.600L0 5z", dark, width=0)
    face += path("M0 5V6.500M-4 6.200C-2.500 7.500 -1 7.300 0 6.500C1 7.300 2.500 7.500 4 6.200M-6 -4.500Q-4 -6.300 -1.700 -4.300M6 -4.500Q4 -6.300 1.700 -4.300", line=dark, width=.6)
    face += "".join(path(f"M{s * 5.300} -2.600Q{s * 3.600} -4 {s * 2} -2.400Q{s * 3.600} -1.400 {s * 5.300} -2.600z", "#fff", dark, .35) + circle(s * 3.500, -2.600, .75, dark) for s in (-1, 1))
    face += "".join(path(f"M{s * 6} -7.500C{s * 7} -11 {s * 10} -11 {s * 9.500} -7.500C{s * 9} -5.500 {s * 7.500} -5 {s * 7} -5.500z", coat, dark, .45) for s in (-1, 1))
    out += group(face, 25.500, 35.500, .97)
    # the book, and the paw on it
    page = lambda s: path(f"M0 1C{s * 3} -1.500 {s * 8} -1.500 {s * 10} 0V16C{s * 8} 14.500 {s * 3} 14.500 0 17z", "#fff", dark, .5)
    book = path("M-11 1V18.500Q-3 16 0 19Q3 16 11 18.500V1z", "#8f1420", dark, .5) + page(-1) + page(1)
    for s, words in ((-1, ("PAX", "TIBI", "MAR", "CE")), (1, ("EVAN", "GELI", "STA", "MEVS"))):
        book += "".join(letters(t, s * 5.200, 3.900 + i * 3.300, 3.200, "#111", width=min(8, 2.100 * len(t))) for i, t in enumerate(words))
    out += group(book, 18, 69, 1.100)
    return out + path("M26 65.500C25 69 23.500 70.700 21 71.500C17 72.500 14.500 71.500 14.500 69.700C15 67.500 18 67 20 65z", coat, dark, .5) + path("M16.200 71.500q-.3 -1.600 .7 -2.600M18.600 71.800q-.3 -1.700 .6 -2.800M21 71.300q-.4 -1.500 .3 -2.500", line=dark, width=.4)


def shield_of(code):
    """The seven capitals' arms, 34 by 38 around 0, 0."""
    form = "M-17 -19H17V6C17 13 9 17 0 20C-9 17 -17 13 -17 6z"
    white, red, blue, gold, green = "#fff", "#d2131a", "#1c4fa8", "#ffd91a", "#1b8a3a"
    cross = lambda fill, w=8: rect(-w / 2, -20, w, 42, fill) + rect(-18, -4 - w / 2, 36, w, fill)
    if code == "VI":
        art = rect(-18, -20, 36, 42, red) + cross(white)
    elif code == "VR":
        art = rect(-18, -20, 36, 42, blue) + cross(gold)
    elif code == "VE":  # the lion in its lair
        art = rect(-18, -20, 36, 42, blue) + circle(0, -8, 9, "#ffe98a", .7) + path("M-8 -9C-8 -17 8 -17 8 -9C10 -3 8 2 5 4L10 14H-10L-5 4C-8 2 -10 -3 -8 -9z", gold, width=.8)
        art += path("M-15 -2C-20 4 -14 15 -8 15L-6 4zM15 -2C20 4 14 15 8 15L6 4z", gold, width=.8) + circle(-2.700, -9, 1.100, BLACK) + circle(2.700, -9, 1.100, BLACK) + path("M-2 -5H2L0 -3zM-4 -1Q0 1 4 -1", BLACK, width=.7) + path("M-8 6H8V14H-8zM0 6V14", "#fff", width=.8)
    elif code == "TV":  # two stars above the cross
        art = rect(-18, -20, 36, 42, red) + cross(white) + "".join(path("M" + "L".join(f"{f(x + r * math.sin(k * math.pi / 8))} {f(-13 - r * math.cos(k * math.pi / 8))}" for k in range(16) for r in [4.300 if k % 2 == 0 else 1.900]) + "z", white, width=0) for x in (-10.500, 10.500))
    elif code == "RO":  # white and green, below a town with its towers
        art = rect(-18, -20, 18, 24, white) + rect(0, -20, 18, 24, green) + rect(-18, 2, 36, 20, blue) + path("M-14 20V8H-12V6H-10V8H-8V6H-6V20zM-6 20V12H2V20zM2 20V5H4V3H6V5H8V3H10V5H12V20z", SILVER, width=.7) + path("M-2 20V15Q0 13 2 15V20z", BLACK, width=0)
    elif code == "PD":
        art = rect(-18, -20, 36, 42, white) + cross(red)
    else:  # Belluno: a gold cross on blue, two red dragons above
        art = rect(-18, -20, 36, 42, blue) + cross(gold) + "".join(f'<g transform="translate({x} -13) scale({s} 1)">' + path("M-5 5C-6 0 -4 -2 -1 -2L-4 -5L1 -4C4 -4 5 -2 4 0L2 0C4 2 4 4 2 5L0 3L-1 5z", red, BLACK, .4) + "</g>" for x, s in ((-10.500, 1), (10.500, -1)))
    return clipped(form, art, "s" + code) + path(form, width=1.300)


def veneto():
    """L.R. 56/1975 and 7/1999: Pompeian red with ornaments in gold and blue; the lion of Saint Mark before sea, plain and mountains; seven tongues with the arms of the capitals."""
    red, gold, night = "#c8201a", "#ffcf0a", "#0c1f4f"
    out = rect(0, 0, 750, 500, gold)

    def panel(x, y, w, h):
        return rect(x, y, w, h, red) + path(f"M{x + 4} {y + 4}h{w - 8}v{h - 8}h{8 - w}z", line=gold, width=1.600)

    def arrows(long, half):
        """The ornament of a border around 0, 0: triangles at the ends, gold chevrons, and a cross of lines in the middle."""
        art = ""
        for s in (-1, 1):
            art += path(f"M{s * (long - 6)} {-half * .55}L{s * (long - 24)} 0L{s * (long - 6)} {half * .55}z", night, gold, 2)
            art += "".join(path(f"M{s * (long - 6 - k)} {-half * .72}L{s * (long - 32 - k)} 0L{s * (long - 6 - k)} {half * .72}", line=gold, width=2) for k in (8, 17))
        art += path(f"M-17 {-half * .72}H17L0 {-half * .15}zM-17 {half * .72}H17L0 {half * .15}z", night, gold, 2)
        return art + path(f"M-46 {-half * .72}L-6 0L-46 {half * .72}M46 {-half * .72}L6 0L46 {half * .72}", line=gold, width=2)
    left, right, edge, band = 6, 490, 6, 58
    for x in (left, right - band):
        for y in (edge, 500 - edge - band):
            out += panel(x, y, band, band)
            m, n = x + band / 2, y + band / 2
            out += path(f"M{m - 20} {n}L{m} {n - 20}L{m + 20} {n}L{m} {n + 20}z", line=gold, width=2) + rect(m - 14.500, n - 14.500, 29, 29, "none", 2, gold) + path(f"M{m - 11} {n}L{m} {n - 11}L{m + 11} {n}L{m} {n + 11}z", night, gold, 2)
    wide, high = right - left - 2 * band - 12, 500 - 2 * edge - 2 * band - 12
    for y in (edge, 500 - edge - band):
        out += panel(left + band + 6, y, wide, band) + group(arrows(wide / 2 - 5, band / 2), left + band + 6 + wide / 2, y + band / 2)
    for x in (left, right - band):
        out += panel(x, edge + band + 6, band, high) + f'<g transform="translate({x + band / 2} 250) rotate(90)">{arrows(high / 2 - 5, band / 2)}</g>'
    x, y, w, h = left + band + 13, edge + band + 13, wide - 14, high - 14
    scene = rect(0, 0, 100, 104, "#14356f") + rect(0, 0, 100, 22, "#0d2553") + rect(0, 40, 100, 14, "#1d4b93") + rect(0, 54, 100, 40, "#173f86")
    scene += path("".join(f"M{a} {b}q2 -2 4 0t4 0" for b, a0 in ((59, 58), (64, 52), (69, 60), (74, 50), (79, 58)) for a in range(a0, 100, 13)), line="#6fa0dc", width=.6)
    scene += path("M0 62L5 55L9 59L12 57L18 68L24 71L30 80L20 90H0z", "#a5541c", "#5c2c0b", .4) + path("M5 55L7 63L4 70M12 57L13 66L18 74", line="#d07c38", width=.8)
    scene += path("M0 84C14 78 30 86 48 83C68 80 84 84 100 80V105H0z", "#2f7a33", "#174b1b", .5) + path("M0 95C20 90 44 97 66 93C80 91 92 93 100 91V105H0z", "#1f5f27", width=0) + path("M14 88q8 -2 16 1M54 88q10 -2 20 0M76 95q8 -2 16 -1M30 97q8 -1 14 1", line="#58a34f", width=.8)
    art = group(scene, x, y, w / 100, h / 103) + group(lion_of_saint_mark(), x + 2, y + (h - w) * .6, w / 104)
    out += clipped(f"M{x} {y}h{w}v{h}h{-w}z", art, "sea") + rect(x, y, w, h, "none", 1.600, "#8a5a00")
    step = (500 - 6) / 7
    for i, code in enumerate(("VI", "VR", "VE", "TV", "RO", "PD", "BL")):  # the last of the alphabet on top
        t = 6 + i * step
        out += panel(right + 6, t, 750 - right - 12, step - 6)
        a, b, m = right + 6, 744, t + (step - 6) / 2
        for s, e in ((1, a), (-1, b)):
            out += path(f"M{e + s * 7} {m - 13}L{e + s * 21} {m}L{e + s * 7} {m + 13}z", night, gold, 1.800) + "".join(path(f"M{e + s * (7 + k)} {m - 20}L{e + s * (27 + k)} {m}L{e + s * (7 + k)} {m + 20}", line=gold, width=1.800) for k in (7, 14))
        out += group(shield_of(code), 650, m, 1.150)
        if i:
            out += rect(right + 4, t - 4, 260, 2, "#fff")
    return 750, 500, out


DRAWN = {"IT-34": veneto, "IT-45": emilia_romagna, "IT-52": tuscany, "IT-75": puglia, "IT-88": sardinia} | draw_sweden.flags() | draw_lands.DRAWN | draw_russia.DRAWN | draw_africa.DRAWN | draw_counties.DRAWN | draw_france.DRAWN | draw_slovakia.DRAWN | draw_peru.DRAWN


def main():
    OUT.mkdir(exist_ok=True)
    for code, draw in DRAWN.items():
        width, height, content = draw()
        (OUT / f"{code}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {width} {height}" width="{width}" height="{height}">{content}</svg>\n', "utf-8")
        print(code, len(content))


if __name__ == "__main__":
    main()
