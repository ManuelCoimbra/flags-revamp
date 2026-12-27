#!/usr/bin/env python3
"""Draw the flags of towns, from the text of their arms and of their flags, into towns/.

Nothing here is traced or copied from another picture: arms are defined by their description, and these are our own
shapes for it. Portuguese flags follow Law 53/91: two by three, a shield with a round foot, a mural crown (five towers
for a city, four for a town, gold for Lisbon), and a scroll with the name.
"""
import json
import math
import re
from pathlib import Path

import figures as fig
import scrolls
from metals import GOLD, SILVER, Sheen
from draw_flags import circle, f, group, path, rect, waves

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "towns"
RED, BLUE, GREEN, PURPLE_, BLACK, SKIN = "#df0d14", "#0b2c9b", "#0d6a24", "#571072", "#16161a", "#f6d3b3"
WHITE, SHADE, GOLD2 = "#fff", "#c3c8d0", "#d99a00"
W, H = 750, 500


# ---------------------------------------------------------------- fields

def gyronny(first, second, old=False):
    """Eight wedges. `first` is at the top, left of the middle; in the older wording (quarteada) it is `second`."""
    if old:
        first, second = second, first
    out = rect(0, 0, W, H, second)
    for a, b in (((0, 0), (375, 0)), ((750, 0), (750, 250)), ((750, 500), (375, 500)), ((0, 500), (0, 250))):
        out += path(f"M375 250L{a[0]} {a[1]}L{b[0]} {b[1]}z", first, width=0)
    return out


def quarterly(first, second):
    return rect(0, 0, W, H, first) + rect(375, 0, 375, 250, second) + rect(0, 250, 375, 250, second)


def bounds(content):
    """The box around some shapes, without the width of their lines."""
    from fontTools.misc.transform import Transform
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.svgLib.path import parse_path
    from lxml import etree
    from picosvg.svg_transform import Affine2D
    boxes = []

    def walk(element, place):
        if element.get("transform"):
            place = place.transform(Transform(*Affine2D.fromstring(element.get("transform"))))
        box = None
        if element.get("d"):
            pen = BoundsPen(None)
            parse_path(element.get("d"), pen)
            box = pen.bounds
        elif element.tag in ("ellipse", "circle"):
            x, y = float(element.get("cx") or 0), float(element.get("cy") or 0)
            rx, ry = (float(element.get(name) or element.get("r") or 0) for name in ("rx", "ry"))
            box = x - rx, y - ry, x + rx, y + ry
        if box:
            x0, y0, x1, y1 = box
            corners = [place.transformPoint(p) for p in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
            boxes.append((min(c[0] for c in corners), min(c[1] for c in corners), max(c[0] for c in corners), max(c[1] for c in corners)))
        for child in element:
            walk(child, place)

    walk(etree.fromstring(f"<g>{content}</g>"), Transform())
    return min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)


# ---------------------------------------------------------------- around the shield

class Arms:
    """A shield in the middle of the flag, with what the law puts around it."""

    def __init__(self, field, towers, motto, metal=SILVER, collar=False, scroll=WHITE, folds=None, ink=BLACK):
        self.w = 164 if collar else 188 if folds == "double" else 204
        self.h = self.w * 1.18
        k = self.w / 100
        long = 222 if collar == "christ" else 203 if collar else 164 if folds == "double" else 142
        self.x, self.y = 375 - self.w / 2, 250 - (long - 53) / 2 * k
        self.outline = (f"M{f(self.x)} {f(self.y)}h{f(self.w)}v{f(self.h - self.w / 2)}"
                        f"a{f(self.w / 2)} {f(self.w / 2)} 0 0 1 {f(-self.w)} 0z")
        self.sheen = Sheen()
        self.inside = self.sheen(rect(self.x, self.y, self.w, self.h, field))
        self.towers, self.motto, self.metal, self.collar, self.scroll = towers, motto, metal, collar, scroll
        self.ink = ink
        self.small = []  # smaller shields inside a border
        self.folds = folds or ("wavy" if collar else "around")

    def add(self, content, x=0, y=0, scale=1, flip=False, span=None):
        """Content at x, y, which are parts of 100 of the width, from the top left corner of the shield.

        Its metal shines from its left to its right, or over a span."""
        k = self.w / 100
        whole = group(content, x, y, -scale if flip else scale, scale)
        self.inside += group(self.sheen(whole, span), self.x, self.y, k)
        return self

    def put(self, content, x, y, high=None, wide=None):
        """A charge with its middle on x, y, made as high or as wide as told; with both, as big as that box allows."""
        x0, y0, x1, y1 = bounds(content)
        k = min(room / size for room, size in ((high, y1 - y0), (wide, x1 - x0)) if room)
        return self.add(content, x - (x0 + x1) / 2 * k, y - (y0 + y1) / 2 * k, k)

    def border(self, fill, charges, field, x=25, y=27, wide=50):
        """A border with charges, (content, x, y, height) each, around a smaller shield, which it returns to be filled."""
        self.add(rect(0, 0, 100, 122, fill), span=(0, 100))
        for charge in charges:
            self.put(*charge)
        small = Arms.__new__(Arms)
        small.w, small.x, small.y, small.sheen, small.inside = self.w * wide / 100, self.x + self.w * x / 100, self.y + self.w * y / 100, self.sheen, ""
        small.outline = f"M0 0h100v68a50 50 0 0 1 -100 0z"
        small.add(rect(0, 0, 100, 122, field), span=(0, 100))
        self.small.append(small)
        return small

    def draw(self):
        for i, small in enumerate(self.small):
            edge = group(path(small.outline, width=1.6), small.x, small.y, small.w / 100)
            self.inside += f'<clipPath id="b{i}"><path d="{small.outline}" transform="translate({f(small.x)} {f(small.y)}) scale({f(small.w / 100)})"/></clipPath><g clip-path="url(#b{i})">{small.inside}</g>{edge}'
        k = self.w / 100
        out = self.sheen(self.draw_scroll()) + (self.sheen(sash_of_christ() if self.collar == "christ" else collar()) if self.collar else "")
        out = group(out, 375, self.y, k)
        out += f'<clipPath id="a"><path d="{self.outline}"/></clipPath><g clip-path="url(#a)">{self.inside}</g>'
        out += path(self.outline, width=2.6) + group(self.sheen(mural_crown(self.towers, self.metal)), 375, self.y, k)
        return self.sheen.defs() + out

    def draw_scroll(self):
        if self.folds == "low":
            return scrolls.low(self.scroll) + arc_text(self.motto, 83, 88.5, 9.8, -34, 34, airy=.9, colour=self.ink)
        if self.folds == "three":
            return scrolls.three(self.scroll) + arc_text(self.motto, 118, 57.5, 11, -52, 52, airy=.3)
        if self.collar:
            left, middle, right = self.motto.split("|")
            far = 106 if self.folds == "wavy" else 96
            out = scrolls.long(self.scroll, self.folds) + arc_text(left, 70, 94.6, 11.4, -far, -34, airy=.42) + arc_text(right, 70, 94.6, 11.4, 34, far, airy=.42)
            if self.collar == "christ":
                return group(out + arc_text(middle, 141, 56, 11.6, -36, 36, airy=.3), 0, 20)
            return out + (arc_text(middle, 141, 56, 11.6, -36, 36, airy=.3) if self.folds == "wavy" else arc_text(middle, 92, 101.5, 12, -26, 26, airy=.3))
        if self.folds == "winged":
            return scrolls.winged(self.scroll) + arc_text(self.motto, 62, 79.6, 12.4, -39, 39, airy=.3, colour=self.ink)
        if self.folds == "double":
            small, text = self.motto.split("\n")
            return scrolls.double(self.scroll) + arc_text(small, 68, 65.4, 8.6, -46, 46) + arc_text(text, 88, 71, 10.5, -64, 64)
        text, _, small = self.motto.partition("\n")
        if small.startswith("="):  # two lines of the same size
            return scrolls.around(self.scroll, True) + arc_text(text, 68, 64, 7, -58, 58) + arc_text(small[1:], 68, 73.500, 7, -58, 58)
        if small.startswith("+"):  # a device in small letters above the name
            return scrolls.around(self.scroll, True) + arc_text(text, 68, 64, 5.6, -58, 58) + arc_text(small[1:], 68, 74, 8.6, -38, 38)
        out = scrolls.looped(self.scroll) if self.folds == "looped" else scrolls.around(self.scroll, bool(small))
        return out + (arc_text(text, 68, 65, 9.6, -30, 30) + arc_text(small, 68, 73.6, 5.6, -39, 39) if small else arc_text(text, 68, 70.6, 12.6, -60, 60, colour=self.ink))


def leaf(x, y, turn, long, broad, fill, width=.35):
    r = math.radians(turn)
    c, s = math.cos(r), math.sin(r)
    at = lambda a, b: f"{f(x + a * c - b * s)} {f(y + a * s + b * c)}"
    return path(f"M{at(0, 0)}C{at(long * .3, -broad)} {at(long * .7, -broad * .8)} {at(long, 0)}C{at(long * .7, broad * .8)} {at(long * .3, broad)} {at(0, 0)}z", fill, width=width)


def wreath(r, n, long, broad):
    out = ""
    for i in range(n):
        a = 360 / n * i
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        for s in (-1, 1):
            out += leaf(x, y, a + 90 + 34 * s, long, broad, LEAF)
    return out


LEAF, BRONZE = "#174313", "#b3861c"  # the collar is of old gold


def ringed(r, broad):
    return path(f"M{f(-r)} 0a{r} {r} 0 1 1 {f(2 * r)} 0a{r} {r} 0 1 1 {f(-2 * r)} 0z", line="#0a2f10", width=broad)


def link_wreath():
    """A wreath of oak with a sword across it; round the middle, 10 wide."""
    sword = path("M-.45 -6.700L0 -7.600L.45 -6.700V3.300H-.45z", SILVER, width=.3) + path("M-1.700 3.200H1.700V4H.45V6.200H-.45V4H-1.700z", GOLD, width=.3)
    veins = "".join(circle(3.9 * math.cos(math.radians(a)), 3.9 * math.sin(math.radians(a)), .42, BRONZE, .22) for a in range(15, 375, 45))
    return ringed(3.8, 2.2) + wreath(3.8, 12, 3, 1.15) + veins + f'<g transform="rotate(52)">{sword}</g>'


def link_tower():
    """A tower of old gold, 9 wide."""
    out = path("M-3.700 4.900L-3.300 -1.600H-4.500V-5.300H-2.700V-3.900H-.9V-5.300H.9V-3.900H2.700V-5.300H4.500V-1.600H3.300L3.700 4.900z", "#cfa02a", width=.65)
    return out + path("M-3.300 -1.600H3.300M-3.400 .2H3.400M-3.500 1.900H3.500M-3.600 3.500H3.600M-1.300 -1.600V.2M1.300 -1.600V.2M-2.400 .2V1.900M2.400 .2V1.900M0 .2V1.900M-2 1.900V3.500M2 1.900V3.500", width=.42) \
        + path("M-1.100 4.900V3a1.100 1.100 0 0 1 2.200 0V4.900z", "#1b4fb0", width=.3)


def link_knot():
    """A knot of old gold between two of the others, 9 high."""
    out = "".join(circle(a, b, 1.75, BRONZE, .6) + circle(a, b, 1.05, "none", .35) + circle(a, b, .45, BLACK) for a, b in ((-2.5, -2.3), (2.5, -2.3), (-2.5, 2.3), (2.5, 2.3)))
    out += path("M-1.200 -4.600H1.200L1.900 0L1.200 4.600H-1.200L-1.900 0z", BRONZE, width=.55) + circle(0, 0, 2.1, "#7d5a10", .55) + circle(0, 0, 1.4, BRONZE, .35) + circle(0, 0, .6, "#f0c95a", .3)
    return out + path("M-.8 -3.900H.8M-.9 -3.300H.9M-1 -2.700H1M-.8 3.900H.8M-.9 3.300H.9M-1 2.700H1M-4 -.5L-2.300 -.2M-4 .5L-2.300 .2M4 -.5L2.300 -.2M4 .5L2.300 .2", width=.35)


def collar():
    """The collar of the Tower and Sword, partly behind the shield; the badge hangs from it."""
    points = [(47.5 + 11.5 * math.sin(math.pi / 2 * t / 20), 12 + 54 * t / 20) for t in range(20)]
    points += [(59 * math.cos(math.radians(a)), 66 + 58.5 * math.sin(math.radians(a))) for a in range(0, 91, 2)]
    length = [0]
    for a, b in zip(points, points[1:]):
        length.append(length[-1] + math.dist(a, b))
    chain = "M" + "L".join(f"{f(a)} {f(b)}" for a, b in points)
    half = path(chain, line=BLACK, width=2.4) + path(chain, line=BRONZE, width=1.2)
    order, n = (link_wreath, link_knot, link_tower, link_knot), 16
    for i in range(n):
        at = length[-1] * (1 - (i + 1.35) / (n + .9))
        k = next(k for k, v in enumerate(length) if v >= at)
        (x, y), (x0, y0) = points[k], points[max(0, k - 1)]
        half += f'<g transform="translate({f(x)} {f(y)}) rotate({f(math.degrees(math.atan2(y - y0, x - x0)) - 90)}) scale(.88)">{order[i % 4]()}</g>'
    return half + group(half, 0, 0, -1, 1) + group(badge(), 0, 138)


def badge():
    """A star with one point down on a wreath, below a small tower: 30 wide, around 0, 0."""
    out = path("M-3 -14.500A3 3 0 1 1 3 -14.500", line=BLACK, width=2) + path("M-3 -14.500A3 3 0 1 1 3 -14.500", line=BRONZE, width=1.1)
    out += group(ringed(9.4, 5.6), 0, 1.5) + group(wreath(11, 20, 4.4, 1.6), 0, 1.5) + group(wreath(8, 15, 4.2, 1.6), 0, 1.5)
    at = lambda r, a: (r * math.cos(math.radians(a)), 1.5 + r * math.sin(math.radians(a)))
    out += "".join(circle(*at(9.6, a), .75, BRONZE, .35) for a in range(-90, 270, 24) if (a + 90) % 72)
    out += group(link_tower(), 0, -9.8, .8)
    points = [at(14.6, a) for a in range(90, 450, 72)]
    out += path(star(5, 13, 4.6, 90), WHITE, width=.5, more=' transform="translate(0 1.500)"')
    for a, b in points:  # a rod of gold on every arm, with a bud at its end
        out += path(f"M0 1.500L{f(a)} {f(b)}", line=BLACK, width=1) + path(f"M0 1.500L{f(a)} {f(b)}", line=GOLD, width=.5) + circle(a, b, 1.05, GOLD, .4)
    out += circle(0, 1.5, 5.3, BRONZE, .5) + circle(0, 1.5, 4.5, "#1747a6", .4) + circle(0, 1.5, 3, "#24210f", .4)
    out += path("".join(f"M{f(at(3.4, a)[0])} {f(at(3.4, a)[1])}L{f(at(4.1, a)[0])} {f(at(4.1, a)[1])}" for a in range(0, 360, 30)), line=GOLD, width=.35)
    return out + path("M0 -.9L.8 .6V1.300H1.500V2H.8V3.100L0 4L-.8 3.100V2H-1.500V1.300H-.8V.6z", GOLD, width=.2)


def sash_of_christ():
    """The Order of Christ as Covilhã has it: a red ribbon with the cross, the striped sash of the grand cross and its star."""
    out = circle(0, 90, 70.5, "none", 6.6) + circle(0, 90, 70.5, "none", 5.4, "#d3121a") + circle(0, 90, 70.5, "none", 1.8, "#fff")
    out += path("M-57 28A60.500 60.500 0 1 0 57 28L48 30A51 53 0 1 1 -48 30z", "#d3121a", width=.7)
    out += path("M-2 124L2 124L3 131H-3z", GOLD, width=.5)
    out += group(path("M-9 -11H9L5 -4.500H8.500V4.500H5L9 11H-9L-5 4.500H-8.500V-4.500H-5z", GOLD, width=.7) + path("M-7 -9.500H7L3.600 -3.200H7.400V3.200H3.600L7 9.500H-7L-3.600 3.200H-7.400V-3.200H-3.600z", RED, width=.4) + path("M-.9 -7V7H.9V-7zM-5 -.9H5V.9H-5z", "#fff", width=0), 0, 141)
    out += path("M-2 160H2L3 167H-3z", GOLD, width=.5)
    points = "L".join(f"{f((19 if i % 2 == 0 else 14.500) * (1 if i % 4 else .92) * math.sin(math.pi * i / 24))} {f(-(19 if i % 2 == 0 else 14.500) * (1 if i % 4 else .92) * math.cos(math.pi * i / 24))}" for i in range(48))
    star_ = path(f"M{points}z", GOLD, width=.6) + path("".join(f"M{f(8 * math.sin(math.pi * i / 24))} {f(8 * math.cos(math.pi * i / 24))}L{f(15 * math.sin(math.pi * i / 24))} {f(15 * math.cos(math.pi * i / 24))}" for i in range(48)), width=.4)
    star_ += circle(0, 0, 7.500, "#fff", .5) + "".join(circle(5.900 * math.sin(math.pi * i / 6), 5.900 * math.cos(math.pi * i / 6), 1, RED, .2) for i in range(12)) + circle(0, 0, 4, RED, .4) + path("M-.6 -2.600V2.600H.6V-2.600zM-2.600 -.6H2.600V.6H-2.600z", "#fff", width=0)
    return out + group(star_, 0, 184)


def polar(cy, angle, r, down=False):
    """A point on a circle around 0, cy: the angle is from the vertical, upwards or downwards."""
    a = math.radians(angle)
    return f"{f(r * math.sin(a))} {f(cy + r * math.cos(a) if down else cy - r * math.cos(a))}"


def mural_crown(towers, metal):
    """A crown like a town wall that opens upwards, for a shield 100 wide whose top is on y = 0. About 50 high.

    The towers taper; those at the ends turn away from us, so that we see half of their gate and one of their slits.
    """
    foot, end = 134, 21.9  # the circle of the foot, and half its angle
    cy = foot * math.cos(math.radians(end)) - 2.2
    at = lambda a, r: polar(cy, a, r)
    arc = lambda a, b, r: f"A{f(r)} {f(r)} 0 0 {int(b > a)} {at(b, r)}"
    low, high = foot + 10, foot + 38.5
    out = ""

    def parapet(a, half):
        d = f"M{at(a - half * .93, high - 7)}L{at(a - half, high - 6)}L{at(a - half, high)}"
        for i in range(1, 8):
            b = a - half + i * 2 * half / 7
            d += f"L{at(b, high if i % 2 else high - 3)}L{at(b, high - 3 if i % 2 else high)}" if i < 7 else f"L{at(b, high)}"
        d += f"L{at(a + half, high - 6)}L{at(a + half * .93, high - 7)}z"
        ledge = f"M{at(a - half * .84, high - 8.6)}{arc(a - half * .84, a + half * .84, high - 8.6)}L{at(a + half * .84, high - 6.8)}{arc(a + half * .84, a - half * .84, high - 6.8)}z"
        return path(ledge, metal, width=.7) + path(d, metal, width=1)

    middle = {5: (-10, 0, 10), 4: (-7.3, 7.3), 3: (0,)}[towers]
    wide = {5: 4.5, 4: 4.6, 3: 5}[towers]
    edges = [-17, *(e for a in middle for e in (a - wide * .8, a + wide * .8)), 17]
    for a, b in zip(edges[::2], edges[1::2]):  # the walls, of three courses and a parapet
        n = max(2, round((b - a) / 1.7))
        d, unit = f"M{at(a, low - 1)}L{at(a, low + 13.5)}", (b - a) / (2 * n - 1)
        for i in range(1, 2 * n):
            d += f"L{at(a + i * unit, low + (15.5 if i % 2 else 13.5))}" + (f"L{at(a + i * unit, low + (13.5 if i % 2 else 15.5))}" if i < 2 * n - 1 else "")
        d = d.replace(f"L{at(a, low + 13.5)}", f"L{at(a, low + 15.5)}", 1)
        out += path(d + f"L{at(b, low - 1)}z", metal, width=.9)
        lines = "".join(f"M{at(a, low + k)}{arc(a, b, low + k)}" for k in (3.7, 7.4, 11.1))
        joints = max(2, round((b - a) / 2))
        for row in range(3):
            for i in range(joints):
                c = a + (i + (.25 if row % 2 else .75)) * (b - a) / joints
                lines += f"M{at(c, low + 3.7 * row)}L{at(c, low + 3.7 * row + 3.7)}"
        out += path(lines, width=.55)
    for a in middle:
        w = wide
        out += path(f"M{at(a - w, low - 1)}L{at(a - w * .6, high - 8)}L{at(a + w * .6, high - 8)}L{at(a + w, low - 1)}z", metal, width=1.1)
        gate = lambda n, h: (f"M{at(a - w * n, low - 1)}L{at(a - w * n, low + h * .42)}C{at(a - w * n, low + h * .78)} {at(a - w * n * .5, low + h)} {at(a, low + h)}"
                             f"C{at(a + w * n * .5, low + h)} {at(a + w * n, low + h * .78)} {at(a + w * n, low + h * .42)}L{at(a + w * n, low - 1)}z")
        out += path(gate(.54, 13.4), metal, width=.8) + path(gate(.41, 11.4), metal, width=.65)
        rows = ((1.1, -.42), (2.7, -.32), (4.3, -.42), (5.9, -.3), (7.5, -.34), (9, -.2))
        out += path("".join(f"M{at(a + w * .41 * min(1, 1.1 - max(0, k - 4.4) * .09), low + k)}L{at(a + w * n * .8, low + k)}" for k, n in rows), width=.65)
        for s in (-1, 1):
            out += path(f"M{at(a + s * w * .4 - .28, high - 15.5)}L{at(a + s * w * .36 - .28, high - 10)}L{at(a + s * w * .36 + .28, high - 10)}L{at(a + s * w * .4 + .28, high - 15.5)}z", BLACK, width=0)
        out += parapet(a, w * .93)
    side = path(f"M{at(20.9, low - 1)}L{at(20.9, high - 8)}L{at(17.8, high - 8)}L{at(15.4, low - 1)}z", metal, width=1.1)
    side += path(f"M{at(20.9, low + 11)}C{at(19.8, low + 13.8)} {at(17.6, low + 11)} {at(16.3, low - 1)}L{at(17.2, low - 1)}C{at(18.3, low + 9)} {at(19.8, low + 11.4)} {at(20.9, low + 9)}z", metal, width=.8)
    side += path("".join(f"M{at(b, low + k)}L{at(20.7, low + k)}" for k, b in ((1.2, 18.4), (3, 19), (4.8, 19), (6.6, 19.7), (8.2, 20))), width=.65)
    side += path(f"M{at(19.4, high - 15.5)}L{at(19.4, high - 10)}L{at(19.9, high - 10)}L{at(19.9, high - 15.5)}z", BLACK, width=0) + parapet(19.65, 3.35)
    out += side + group(side, 0, 0, -1, 1)
    for r0, r1, e in ((foot + 4.3, foot + 10, end + .1), (foot, foot + 4.6, end - .5)):  # two rounded mouldings
        k = (r1 - r0) / 2
        out += path(f"M{at(-e, r0)}A{f(k)} {f(k)} 0 0 1 {at(-e, r1)}{arc(-e, e, r1)}A{f(k)} {f(k)} 0 0 1 {at(e, r0)}{arc(e, -e, r0)}z", metal, width=1.1)
        out += path(f"M{at(-e, r1 - k * .7)}{arc(-e, e, r1 - k * .7)}", width=.5)
    return out


TYPE = {}


def outlines(text, size, face="belleza/Belleza-Regular"):
    """(shape of a letter, its advance) for each letter, from Belleza: capitals with flared strokes, as on the arms."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    if face not in TYPE:
        font = TTFont(ROOT / f"source/{face}.ttf")
        TYPE[face] = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
    glyphs, cmap, em = TYPE[face]
    k = size / em
    for char in text:
        glyph, pen = glyphs[cmap[ord(char)]], SVGPathPen(glyphs, ntos=lambda v: f(v))
        glyph.draw(TransformPen(pen, (k, 0, 0, -k, -glyph.width * k / 2, 0)))
        yield pen.getCommands(), glyph.width * k


def arc_text(text, cy, radius, high, start=-60, end=60, narrow=.8, airy=.12, colour=None):
    """Capitals along the lower part of a circle around 0, cy, between two angles (from below, to the right).

    They are `high`, and fill the room as on the real arms: a long text gets narrower letters, a short one more air."""
    if not text:
        return ""
    size = high / CAPITALS
    letters = list(outlines(text, size))
    room = math.radians(end - start) * radius
    gaps, spaces = len(letters) - 1, text.count(" ")
    length = sum(w for (d, w) in letters)
    fit = min(narrow, (room - gaps * size * .045) / length)
    left = room - length * fit
    gap = max(size * .02, min(size * airy, left / max(1, gaps + spaces * 1.5)))
    between = gap * 1.5
    whole = length * fit + gap * gaps + between * spaces
    a, out = math.radians((start + end) / 2) * radius - whole / 2, ""
    for (d, w), char in zip(letters, text):
        if d:
            angle = (a + w * fit / 2) / radius
            place = f"translate({f(radius * math.sin(angle))} {f(cy + radius * math.cos(angle))}) rotate({f(-math.degrees(angle))}) scale({fit:.3f} 1)"
            # thicker upright strokes, not thicker thin ones
            out += f'<g transform="{place}">' + "".join(f'<path d="{d}" fill="{colour or BLACK}" transform="translate({f(s * size * .021)} 0)"/>' for s in (-1, 0, 1)) + "</g>" if colour in (None, BLACK) else f'<g transform="{place}"><path d="{d}" fill="{colour}" stroke="{BLACK}" stroke-width=".9" paint-order="stroke"/><path d="{d}" fill="{colour}"/></g>'
        a += w * fit + gap + (between if char == " " else 0)
    return out


CAPITALS = .665  # the height of a capital, as part of the size


def star(points, outer, inner, turn=-90):
    return "M" + "L".join(f"{f(r * math.cos(math.radians(turn + k * 180 / points)))} {f(r * math.sin(math.radians(turn + k * 180 / points)))}"
                          for k in range(2 * points) for r in [inner if k % 2 else outer]) + "z"


# ---------------------------------------------------------------- charges, drawn around 0, 0 for a shield 100 wide

NAVY = "#0d2488"


def quina(turn=0, few=False):
    """One blue shield with five silver dots."""
    small = path("M-3.200 -3.700H3.200V.2C3.200 2.200 1.700 3.600 0 4.500C-1.700 3.600 -3.200 2.200 -3.200 .2z", NAVY, width=.4)
    small += "".join(circle(a, b, .52, WHITE) for a, b in ((-2, -2.6), (0, -2.6), (2, -2.6), (-1, -1.1), (1, -1.1), (-2, .4), (0, .4), (2, .4), (-1, 1.9), (1, 1.9)))
    if few:
        small = path("M-3.200 -3.700H3.200V.8A3.200 3.200 0 0 1 -3.200 .8z", BLUE, width=.25) + "".join(circle(a, b, .85, WHITE) for a, b in ((-1.7, -2.3), (1.7, -2.3), (0, -.5), (-1.7, 1.3), (1.7, 1.3)))
    return f'<g transform="rotate({turn})">{small}</g>' if turn else small


def quinas(scale=1, old=False):
    """A small shield of Portugal as it was of old: five blue shields on silver. Two of them lie on their side."""
    out = path("M-12.500 -13.500H12.500C13 -2 9.500 9 0 15.500C-9.500 9 -13 -2 -12.500 -13.500z" if old else "M-12 -13.500H12V2.500A12 12 0 0 1 -12 2.500z", SILVER, width=.55)
    for a, b, turn in ((0, -.6, 0), (0, -8.6, 0), (0, 7.4, 0), (-7.1, -.4, -90), (7.1, -.4, 90)):
        out += group(quina(turn), a, b, .76)
    return group(out, 0, 0, scale)


def santiago(fill, line=BLACK, scale=1, blade=44):
    """The cross of Saint James: thin, its three arms end in a point between two hooks, and the foot is a blade."""
    top = "L1.200 -10.500C1.400 -12.600 2.900 -13.500 4.200 -12.700C5.300 -12 5.200 -10.600 4.100 -9.200C6.600 -9.900 8.300 -12.200 7.600 -15C6.900 -17.500 3.900 -18.900 2.200 -21C1.100 -22.400 .5 -23.700 0 -25"
    end = "L1.200 -9.800C1.700 -11.300 2.900 -11.700 3.900 -10.900C4.900 -10 5 -8.700 4.400 -7.200C6.100 -8.300 6.800 -10.400 6.200 -12.200C5.500 -14.100 3.500 -14.700 1.600 -14C2.700 -15.300 2.900 -17 2.300 -18.700C1.700 -20.300 .8 -21.500 0 -22.700"

    def arm(shape, turned):
        """Out along one side of an arm, and back along the other."""
        numbers = [float(v) for v in re.findall(r"-?[\d.]+", shape)]
        points = list(zip(numbers[::2], numbers[1::2]))
        back = [(-x, y) for x, y in points[:-1]][::-1]
        n = len(points) - 1
        curves = "".join(("C" if i % 3 == 0 else " ") + turned(p) for i, p in enumerate(points[1:] + back))
        assert n % 3 == 0
        return f"L{turned(points[0])}{curves}"

    turned = lambda c, s: lambda p: f"{f(p[0] * c - p[1] * s)} {f(p[0] * s + p[1] * c)}"
    d = f"M1.200 -1.200{arm(top, turned(1, 0))}L-1.200 -1.200{arm(end, turned(0, -1))}L-1.200 1.200V7C-1.200 8.500 -2.800 9.600 -5.200 10.300L0 {blade}L5.200 10.300C2.800 9.600 1.200 8.500 1.200 7V1.200{arm(end, turned(0, 1))}z"
    return group(path(d, fill, line, .5), 0, 0, scale)


def stones(x0, x1, y0, y1, step=3.3, brick=5.6, line="#3f4552", width=.3):
    """The courses of a wall, from y1 at the foot to y0."""
    rows = max(1, round((y1 - y0) / step))
    step, d = (y1 - y0) / rows, ""
    for i in range(rows):
        y = y1 - i * step
        d += f"M{f(x0)} {f(y)}H{f(x1)}" if i else ""
        n = max(1, round((x1 - x0) / brick))
        for j in range(n + 1):
            x = x0 + (j + (.5 if i % 2 else 0)) * (x1 - x0) / n
            if x0 + .5 < x < x1 - .5:
                d += f"M{f(x)} {f(y)}v{f(-step)}"
    chips = ""
    for i in range(rows):
        y, n = y1 - i * step, max(1, round((x1 - x0) / brick))
        for j in range(n):
            if (i * 7 + j * 5) % 4 == 0:  # a few stones have a rough foot
                x = x0 + (j + .12 + (.5 if i % 2 else 0)) * (x1 - x0) / n
                if x + brick * .5 < x1:
                    chips += f"M{f(x)} {f(y - .7)}h{f(brick * .5)}M{f(x + brick * .1)} {f(y - 1.3)}h{f(brick * .22)}"
    return path(d, line=line, width=width) + path(chips, line=line, width=width * .6)


def battlement(x0, x1, y, n, high=3, sharp=False):
    """The top edge of a wall from x0 to x1, with n merlons that stand on y."""
    unit, d = (x1 - x0) / (2 * n - 1), ""
    for i in range(n):
        x = x0 + 2 * i * unit
        d += f"L{f(x)} {f(y - high)}" + (f"L{f(x + unit / 2)} {f(y - high - 1.6)}" if sharp else "") + f"L{f(x + unit)} {f(y - high)}"
        d += f"L{f(x + unit)} {f(y)}L{f(x + 2 * unit)} {f(y)}" if i < n - 1 else ""
    return d


def wall(x0, x1, top, metal, n=4, foot=0, **more):
    return path(f"M{f(x0)} {f(foot)}{battlement(x0, x1, top, n)}L{f(x1)} {f(foot)}z", metal, width=.6) + stones(x0, x1, top, foot, **more)


def door(w, h, fill, width=.7):
    return path(f"M{f(-w / 2)} 0V{f(-h + w / 2)}a{f(w / 2)} {f(w / 2)} 0 0 1 {f(w)} 0V0z", fill, width=width)


def corbelled(w, h, metal, n=4, over=1.8, head=6.5, sharp=False, **more):
    """A tower with a parapet that juts out. On 0, 0."""
    t = w / 2
    out = path(f"M{f(-t)} 0V{f(-h + head)}H{f(t)}V0z", metal, width=.6) + stones(-t, t, -h + head, 0, **more)
    top = path(f"M{f(-t)} {f(-h + head)}L{f(-t - over)} {f(-h + head - 2.2)}{battlement(-t - over, t + over, -h + 1.5, n, 3, sharp)}L{f(t + over)} {f(-h + head - 2.2)}L{f(t)} {f(-h + head)}z", metal, width=.6)
    return out + top + path(f"M{f(-t - over)} {f(-h + head - 2.2)}H{f(t + over)}", width=.4)


def castle_of_sesimbra(metal, light):
    """A keep between two slim towers, joined to them by battlements, with three doors at the foot. On 0, 0; 74 wide."""
    out = ""
    for s in (-1, 1):
        side = wall(10, 24, -34, metal, 3) + group(corbelled(13.5, 48, metal), 28.5) + group(door(4.6, 8, light), 28.5, -30)
        side += path("M20.500 0V-9.500H37V0z", metal, width=.6) + stones(20.5, 37, -9.5, 0) + group(door(9.500, 9.500, metal, .6) + door(6.4, 7.6, light), 28.5)
        out += group(side, 0, 0, s, 1)
    return out + corbelled(23, 77, metal, 5, 3.5, 9) + group(door(9.5, 9.5, metal, .6) + door(6.4, 7.6, light), 0)


def castle_of_setubal(metal, light):
    """Three smooth towers that open at the top, on a sea wall that leans; the windows have points. On 0, 0; 48 wide."""
    window = lambda x, y, k=1: group(path("M0 -3.500L1.500 -2V2L0 3.500L-1.500 2V-2z", light, width=.6), x, y, k)
    flare = lambda w, h: path(f"M{f(-w / 2)} 0V{f(-h + 7)}L{f(-w / 2 - 3)} {f(-h + 1)}{battlement(-w / 2 - 3, w / 2 + 3, -h + 2, 3, 3)}L{f(w / 2)} {f(-h + 7)}V0z", metal, width=.65)
    out = "".join(group(flare(8.5, 24), x, -26) for x in (-17, 17)) + group(flare(10.5, 31), 0, -26)
    out += window(-17, -37) + window(17, -37) + window(0, -40, 1.15)
    out += path(f"M-25 0L-21 -23.500L-23 -26{battlement(-23, 23, -25.5, 8, 3)}L23 -26L21 -23.500L25 0z", metal, width=.65)
    out += path("M-21.300 -21.500H21.300", width=.5) + path("M-18 0L-16 -21M-9.500 -3L-8.500 -21M18 0L16 -21M9.500 -3L8.500 -21", line=SHADE, width=.7)
    out += window(-13.5, -15, .8) + window(0, -15.5, .8) + window(13.5, -15, .8)
    return out + path("M-11 0C-7 -2 -4 -6 0 -9C4 -6 7 -2 11 0z", metal, width=.6) + path("M-6.500 0C-5 -3.500 -2 -4 0 -6.500C2 -4 5 -3.500 6.500 0z", light, width=.7)


def castle_of_porto(metal, light):
    """Two straight towers with windows one above the other, and a wall with a pointed door. On 0, 0; 76 wide."""
    out = wall(-22, 22, -42, metal, 9)
    for s in (-1, 1):
        side = path(f"M19 0{battlement(19, 38, -55, 5, 2.6)}L38 0z", metal, width=.65) + stones(19, 38, -55, 0)
        side += "".join(group(door(4, 8, light, .5), 28.5, y) for y in (-39, -14))
        out += group(side, 0, 0, s, 1)
    arch = lambda w, h: f"M{f(-w)} 0V{f(-h * .5)}C{f(-w)} {f(-h * .8)} {f(-w * .35)} {f(-h * .85)} 0 {f(-h)}C{f(w * .35)} {f(-h * .85)} {f(w)} {f(-h * .8)} {f(w)} {f(-h * .5)}V0z"
    return out + path(arch(8.5, 24), metal, width=.6) + path(arch(5.7, 19), GOLD2, width=.6) + path(arch(3.2, 15), light, width=.6)


def bracket(metal):
    """A fluted corbel for a statue; its top is on 0, 0."""
    return path("M-9 0H9C8 6 3 7 1.500 9.500H-1.500C-3 7 -8 6 -9 0z", metal, width=.7) + path("M-10 -1.800H10V.4H-10z", metal, width=.6) \
        + path("M-5.500 .5C-5 5 -2 6 -.8 9M-2 .5L-.4 9M2 .5L.4 9M5.500 .5C5 5 2 6 .8 9", line=GOLD2, width=.6) + circle(0, 10.6, 1.4, metal, .5)


def tower_of_braga(metal, light):
    """A round tower with pointed merlons, a window in two and two slits. On 0, 0; 20 high for each 7 wide."""
    w = 9.6
    out = path(f"M{-w} 0V-52{battlement(-w, w, -52, 6, 3.4, True)}V0z", metal, width=.6) + stones(-w, w, -52, 0, step=2.5, brick=4.4)
    # a ledge that sticks out on both sides, with two brackets under it
    out += path(f"M{f(-w - 2.8)} -48.200H{f(w + 2.8)}V-46.600H{f(w + .8)}L{f(w)} -44.600H{f(-w)}L{f(-w - .8)} -46.600H{f(-w - 2.8)}z", metal, width=.5) + path(f"M{f(-w)} -46.600H{f(w)}", width=.4)
    out += rect(-7.6, -48.8, 1.7, 3.6, metal, .45) + rect(5.9, -48.8, 1.7, 3.6, metal, .45)
    pair = path("M-3.700 0V-8.500A1.700 1.700 0 0 1 -.3 -8.500V0zM.3 0V-8.500A1.700 1.700 0 0 1 3.700 -8.500V0z", light, width=.5)
    return out + rect(-4.4, -42.5, 8.8, 11.5, metal, .5) + group(pair, 0, -31.4) + rect(-.8, -28, 1.6, 5.4, light, .35) + rect(-.8, -19, 1.6, 6.8, light, .35)


def walls_of_faro(metal, light):
    """Two towers of which one face looks inwards, a turret at each side, lower walls before them, and a door. On 0, 0; 84 wide."""
    out = wall(-17, 17, -25, metal, 7)
    for s in (-1, 1):
        side = path("M20 0L15.500 0V-53L18 -55.500V-52L20 -54z", dark_side(metal), width=.7)
        side += path("".join(f"M15.500 {-i * 4 - 2}L20 {-i * 4 - 5}" for i in range(12)), line="#3f4552", width=.35)
        side += path(f"M20 0{battlement(20, 40, -54, 4, 3)}L40 0z", metal, width=.65) + stones(20, 40, -54, 0)
        side += path("M39 -37C44.500 -37 44.500 -25.500 39 -25.500z", metal, width=.6) + circle(41.2, -31.2, .8, BLACK)
        side += wall(19, 41.5, -26, metal, 5) + group(quina(few=True), 30, -41, 1.3)
        out += group(side, 0, 0, s, 1)
    return out + group(door(12, 15.5, metal, .7) + door(8.6, 13, metal, .6) + path("M0 -2.500V-10M-2.800 -8H2.800", line=light, width=1.3), 0)


def dark_side(metal):
    return GOLD2 if metal == GOLD else SHADE


def scallop(fill, line=BLACK):
    """A pilgrim's shell, its hinge above. 24 wide, 24 high."""
    rays = [math.radians(a) for a in range(20, 161, 20)]
    tip = lambda a, k=1.0: (12.4 * k * math.cos(a), -6 + 17.5 * k * math.sin(a))
    edge = "M3 -9.500" + "C6 -8 9 -4.500 " + " ".join(map(f, tip(rays[0])))
    for a, b in zip(rays, rays[1:]):
        edge += f"Q{f(tip((a + b) / 2, 1.13)[0])} {f(tip((a + b) / 2, 1.13)[1])} {f(tip(b)[0])} {f(tip(b)[1])}"
    ears = path("M-3 -9.500L-7 -12L-6 -6.500zM3 -9.500L7 -12L6 -6.500z", fill, line, .5) + path("M-3.200 -9L-3.600 -12H3.600L3.200 -9z", fill, line, .5)
    return ears + path(edge + "C-9 -4.500 -6 -8 -3 -9.500z", fill, line, .55) + path("".join(f"M0 -8.500L{f(tip(a, .97)[0])} {f(tip(a, .97)[1])}" for a in rays[1:-1]), line="#1d0330", width=.6)


def sea(n, colours, top, foot=120):
    return waves(0, top, 100, foot - top, n, colours, 4) + path(
        "".join(f"M0 {f(top + i * (foot - top) / n)}" + f"q6.250 {f(-(foot - top) / n * .5)} 12.500 0t12.500 0" * 1 + "t12.500 0" * 6 for i in range(n)), line=BLACK, width=.35)


def shore(top):
    """The highest wave, behind what stands in the water."""
    return path(f"M0 {top}q6.250 -4 12.500 0" + "t12.500 0" * 7 + "V118H0z", SILVER, width=.35)


def crescent(fill):
    return path("M-3.500 -6A6.900 6.900 0 1 0 3.500 -6A4.700 4.700 0 1 1 -3.500 -6z", fill, width=.35)


def rays(rx, ry, n):
    points = []
    for k in range(2 * n):
        a, r = math.pi * k / n, 1 if k % 2 else .9
        points.append(f"{f(rx * r * math.sin(a))} {f(-ry * r * math.cos(a))}")
    return path("M" + "L".join(points) + "z", GOLD, GOLD2, .5)


# ---------------------------------------------------------------- the towns

GREEN_SEA, WATER = (SILVER, GREEN), (GREEN, SILVER)


def sesimbra():
    a = Arms(PURPLE_, 4, "VILA DE SESIMBRA").add(shore(75), span=(0, 100)).add(castle_of_sesimbra(SILVER, BLACK), 50, 83.5)
    a.add(santiago(PURPLE_, scale=.46, blade=80), 50, 34)
    for x in (20, 80):
        a.add(crescent(GOLD), x, 15.5, 1.7)
    return rect(0, 0, W, H, WHITE) + a.add(sea(5, WATER, 82), span=(0, 100)).draw()


def quinta_do_conde():
    a = Arms(SILVER, 4, "QUINTA DO CONDE").add(santiago(RED), 50, 24.5, .8)
    a.add(fig.raven(), 30, 66, 1.12).add(fig.raven(), 70, 66, 1.12, True)
    return quarterly(GREEN, WHITE) + a.add(fig.coronet(GREEN), 50, 91, .95).draw()


def azeitao():
    a = Arms(GOLD, 4, "AZEITÃO\nSÃO LOURENÇO E SÃO SIMÃO", scroll=SILVER)
    a.add(fig.olive_branches()).add(santiago(RED, scale=0.59), 50, 38)
    for x in (35, 65):
        a.add(fig.grapes(), x, 64, 1.12)
    return quarterly(WHITE, GREEN) + a.draw()


def setubal():
    a = Arms(BLUE, 5, "CIDADE DE SETÚBAL").add(group(castle_of_setubal(SILVER, PURPLE_), 0, 0, 1.08, .93), 50, 86.5)
    a.add(sea(5, GREEN_SEA, 85), span=(0, 100))
    for x, y, flip in ((35, 95, False), (65, 95, True), (47, 107, True)):
        a.add(fig.fish(), x, y, .92, flip)
    a.add(fig.boat(), 21.5, 84.5, 1.04).add(fig.boat(), 78.5, 84.5, 1.04, True)
    a.add(rect(0, 0, 100, 29, GOLD) + path("M0 29H100", width=1))
    a.add(scallop(PURPLE_), 50, 14.5, 1.08)
    for x in (17, 83):
        a.add(santiago(PURPLE_, scale=0.344, blade=46), x, 11.5)
    return gyronny(PURPLE_, WHITE) + a.draw()


def lisboa():
    a = Arms(GOLD, 5, "MUI NOBRE E|SEMPRE LEAL|CIDADE DE LISBOA", GOLD, collar=True)
    a.add(fig.ship(), 50, 80)
    return gyronny(WHITE, BLACK, old=True) + a.add(sea(7, WATER, 78), span=(0, 100)).draw()


def porto():
    a = Arms(BLUE, 5, "ANTIGA, MUI NOBRE,|SEMPRE LEAL E|INVICTA CIDADE DO PORTO", collar=True).add(shore(84), span=(0, 100)).add(castle_of_porto(GOLD, RED), 50, 91)
    a.add(rays(18.5, 24, 54), 50, 31).add(bracket(GOLD), 50, 59)
    a.add(fig.virgin_of_porto(), 50, 57.5, .7)
    for x in (20, 80):
        a.add(quinas(.76, True), x, 16.5)
    return gyronny(WHITE, GREEN, old=True) + a.add(sea(4, WATER, 90), span=(0, 100)).draw()


def coimbra():
    a = Arms(RED, 5, "CIDADE|DE|COIMBRA", collar=True).add(fig.cup(), 50, 101.5, 1)
    a.add(fig.wyvern(), 23.5, 70, .9).add(fig.lion(), 77, 70, .84).add(fig.queen(), 50, 25)
    for x in (17, 83):
        a.add(quinas(1.02, True), x, 18.5)
    return gyronny(GOLD, PURPLE_, old=True) + a.draw()


def braga():
    a = Arms(BLUE, 5, "BRAGA", folds="looped")
    for x in (24, 76):
        a.add(tower_of_braga(SILVER, RED), x, 93)
    for x in (24, 50, 76):
        a.add(quinas(.62), x, 16)
    a.add(fig.virgin_of_braga(), 50, 95)
    return gyronny(BLUE, WHITE) + a.draw()


def evora():
    # Its text says gold and red, but the flag has red where the first colour goes
    a = Arms(GOLD, 5, "MUI NOBRE E|SEMPRE LEAL|CIDADE DE ÉVORA", collar=True, folds="turned").add(fig.horseman(), 49.5, 45, .82)
    return gyronny(RED, GOLD) + a.add(fig.severed(False), 33, 96).add(fig.severed(True), 66, 96).draw()


def faro():
    a = Arms(BLUE, 5, "CIDADE DE FARO").add(walls_of_faro(SILVER, BLACK), 50, 94)
    a.add(rays(14, 27, 40), 50, 32).add(fig.virgin_of_faro(), 50, 53.5, .74).add(path(star(8, 9, 3.8), GOLD, width=.4), 19, 14)
    return gyronny(WHITE, RED) + a.add(sea(8, WATER, 91), span=(0, 100)).draw()


def small_castle(fill):
    """One of the castles of Portugal: three slim towers on a smooth wall, with fine battlements. 16 wide, 21 high, around 0, 0."""
    def teeth(x0, x1, y, n, high):
        step = (x1 - x0) / (2 * n - 1)
        d = f"M{f(x0)} {f(y + high)}V{f(y)}"
        for k in range(n):
            d += f"H{f(x0 + (2 * k + 1) * step)}" + (f"V{f(y + high)}H{f(x0 + (2 * k + 2) * step)}V{f(y)}" if k < n - 1 else f"V{f(y + high)}")
        return d

    def tower(x, w, top, foot, window):
        head = w / 2 + .75
        out = path(teeth(x - head, x + head, top, 4, 1.1) + f"V{f(top + 2.7)}L{f(x + w / 2)} {f(top + 3.8)}V{foot}H{f(x - w / 2)}V{f(top + 3.8)}L{f(x - head)} {f(top + 2.7)}z", fill, width=.38)
        return out + path(f"M{f(x - head)} {f(top + 1.5)}H{f(x + head)}", width=.35) + rect(x - .5, window, 1, 1.9, BLACK, .15)

    out = tower(-5, 2.9, -5, 2.6, -1.7) + tower(5, 2.9, -5, 2.6, -1.7) + tower(0, 2.9, -10.6, 2.6, -5.8)
    out += path(teeth(-8.2, 8.2, 1.300, 11, 1.2) + "V3.900L7.500 4.500V9.700L8 10.400V11.100H-8V10.400L-7.500 9.700V4.500L-8.200 3.900z", fill, width=.42) + path("M-8.200 2.900H8.200", width=.4) + path("M-7.500 4.500H7.500M-7.500 9.800H-2.200M2.200 9.800H7.500", width=.25)
    return out + path("M-2.300 11.100V7a2.300 2.500 0 0 1 4.600 0V11.100z", fill, width=.35) + path("M-1.500 11.100V7.200a1.500 1.700 0 0 1 3 0V11.100z", BLACK, width=.2)


def queens_arms():
    """The arms of Queen Leonor of Viseu, long and narrow: Portugal, impaled with itself. 100 wide, 186 high, from 0, 0."""
    whole = "M0 0H100V136A50 50 0 0 1 0 136z"
    out = path(whole, RED, width=0)
    for x0, x1 in ((20.5, 40.3), (59.7, 79.5)):
        side = "M20.500 19.300V138A29.500 29.500 0 0 0 40.300 166V19.300z" if x0 < 50 else "M79.500 19.300V138A29.500 29.500 0 0 1 59.700 166V19.300z"
        out += path(side, SILVER, width=.35)
        middle = (x0 + x1) / 2
        for x, y in ((middle, 42.5), (middle - 6.2, 80), (middle, 80), (middle + 6.2, 80), (middle, 117.5)):
            out += path(f"M{f(x - 2.8)} {y}h5.600v20.500a2.800 2.800 0 0 1 -5.600 0z", BLUE, width=.45)
            out += "".join(circle(x + a, y + b, .72, WHITE) for a, b in ((-1.3, 4.6), (1.3, 4.6), (0, 11), (-1.3, 17.4), (1.3, 17.4)))
    # the mark at the top of her half: a net of black
    out += rect(59.7, 19.3, 19.8, 11.6, BLACK, .4) + "".join(path(f"M{f(59.7 + 3.96 * (i + .5 + (.5 if j % 2 else 0)))} {f(19.9 + j * 2.75 + .1)}l1.500 1l-1.500 1l-1.500 -1z", WHITE, width=0) for j in range(4) for i in range(4 if j % 2 else 5))
    spots = [(x, y, 0) for x in (10.3, 89.7) for y in (21, 65, 112)] + [(50, y, 0) for y in (21, 57.5, 97, 133.5, 170)] + [(18.6, 157.6, -36), (81.4, 157.6, 36)]
    return whole, out, "".join(f'<g transform="translate({x} {y}) rotate({turn}) scale({.92 if turn else 1})">{small_castle(GOLD)}</g>' for x, y, turn in spots)


def caldas_da_rainha():
    """The council uses arms that were never made legal, so no text describes them: those of the queen who founded the town
    under her crown, with two of her and her husband's emblems beside them: a pelican, and the net in which their son was brought home."""
    k, x, y = 1.53, 375 - 76.5, 170
    sheen = Sheen()
    whole, field, castles = queens_arms()
    out = ""
    for side, charge in ((-1, fig.pelican()), (1, fig.net())):
        shape = "M-36.500 0H36.500V48A36.500 36.500 0 0 1 -36.500 48z"
        out += group(sheen(path(shape, SILVER, width=1.7)) + group(sheen(charge), 0, 43), 375 + side * 92.5 * k, y + 36 * k, k)
    out += group(sheen(field) + "".join(sheen(c) for c in re.findall(r"<g transform=\"translate\([^)]*\) rotate.*?</g>", castles)) + path(whole, width=1.8), x, y, k)
    out += group(sheen(fig.open_crown()), 375, y, k)
    return gyronny(PURPLE_, GOLD) + sheen.defs() + out


# The codes are those of Portugal's statistics office: four digits for a municipality. Its parishes, with six, are in parishes.py.
TOWNS = {"PT-1511": sesimbra, "PT-1512": setubal, "PT-1106": lisboa,
         "PT-1312": porto, "PT-0603": coimbra, "PT-0303": braga, "PT-0705": evora, "PT-0805": faro,
         "PT-1006": caldas_da_rainha}

if __name__ == "__main__":
    import portugal  # it uses this file
    TOWNS |= {f"PT-{code}": draw for code, draw in portugal.T.items()}
    names = json.loads((ROOT / "towns.json").read_text())
    assert set(names) == set(TOWNS), set(names) ^ set(TOWNS)
    OUT.mkdir(exist_ok=True)
    for code, draw in TOWNS.items():
        (OUT / f"{code}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{draw()}</svg>\n')
        print(code, names[code]["name"])
