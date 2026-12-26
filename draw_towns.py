#!/usr/bin/env python3
"""Draw the flags of towns, from the text of their arms and of their flags, into towns/.

Nothing here is traced or copied from another picture: arms are defined by their description, and these are our own
shapes for it. Portuguese flags follow Law 53/91: two by three, a shield with a round foot, a mural crown (five towers
for a city, four for a town, gold for Lisbon), and a scroll with the name.
"""
import json
import math
from pathlib import Path

from draw_flags import PURPLE, Part, NS, INK, LION, circle, f, group, named, path, rect, waves

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "towns"
GOLD, SILVER, RED, BLUE, GREEN, PURPLE_, BLACK, SKIN, SKY = (
    "#ffd21c", "#f4f5f7", "#d8141c", "#0a3f9c", "#0b7433", "#63207a", "#16161a", "#f3c9a2", "#4a9ad9")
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


# ---------------------------------------------------------------- around the shield

class Arms:
    """A shield in the middle of the flag, with what the law puts around it."""

    def __init__(self, field, towers, motto, metal=SILVER, collar=False, scroll=WHITE):
        self.w = 164 if collar else 204
        self.h = self.w * 1.18
        k = self.w / 100
        self.x, self.y = 375 - self.w / 2, 250 - (203 - 53 if collar else 142 - 53) / 2 * k
        self.outline = (f"M{f(self.x)} {f(self.y)}h{f(self.w)}v{f(self.h - self.w / 2)}"
                        f"a{f(self.w / 2)} {f(self.w / 2)} 0 0 1 {f(-self.w)} 0z")
        self.inside = rect(self.x, self.y, self.w, self.h, field)
        self.towers, self.motto, self.metal, self.collar, self.scroll = towers, motto, metal, collar, scroll

    def add(self, content, x=0, y=0, scale=1, flip=False):
        """Content at x, y, which are parts of 100 of the width, from the top left corner of the shield."""
        k = self.w / 100
        self.inside += group(content, self.x + x * k, self.y + y * k, -scale * k if flip else scale * k, scale * k)
        return self

    def draw(self):
        k = self.w / 100
        scroll = long_scroll(self.motto) if self.collar else scroll_around(self.motto, self.scroll)
        out = group(scroll, 375, self.y, k) + (self.draw_collar() if self.collar else "")
        out += f'<clipPath id="a"><path d="{self.outline}"/></clipPath><g clip-path="url(#a)">{self.inside}</g>'
        return out + path(self.outline, width=2.4) + group(mural_crown(self.towers, self.metal), 375, self.y, k)

    def draw_collar(self):
        """The collar of the Tower and Sword: swords on wreaths of oak, and towers, in turn; the badge hangs below."""
        r, out = self.w / 2 + 14, ""
        cy = self.y + self.h - self.w / 2
        side = cy - self.y - 8
        length = side + r * math.radians(80)
        spots = []
        for k in range(10):
            d = k * length / 9
            a = max(0, d - side) / r
            spots += [(375 + s * r * math.cos(a), self.y + 8 + min(d, side) + r * math.sin(a), 0) for s in (-1, 1)]
        chain = [f"{f(x)} {f(y)}" for x, y, _ in spots[0::2]] + [f"375 {f(cy + r + 2)}"] + [f"{f(x)} {f(y)}" for x, y, _ in spots[1::2]][::-1]
        out += path("M" + "L".join(chain), line=GOLD2, width=4) + path("M" + "L".join(chain), line=GOLD, width=2)
        for i, (x, y, _) in enumerate(spots):
            out += group(COLLAR_TOWER if (i // 2) % 2 else COLLAR_SWORD, x, y, .9)
        return out + group(BADGE, 375, cy + r + 13, .8)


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
        out += path(gate(.66, 15.5), metal, width=.9) + path(gate(.5, 13.2), metal, width=.8)
        rows = ((1.3, -.5), (3.1, -.4), (4.9, -.5), (6.700, -.38), (8.5, -.44), (10.3, -.3))
        out += path("".join(f"M{at(a + w * .5 * min(1, 1.12 - max(0, k - 5) * .075), low + k)}L{at(a + w * n * .8, low + k)}" for k, n in rows), width=.65)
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


def outlines(text, size):
    """(shape of a letter, its advance) for each letter, from Belleza: capitals with flared strokes, as on the arms."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    if not TYPE:
        font = TTFont(ROOT / "source/belleza/Belleza-Regular.ttf")
        TYPE.update(font=font, glyphs=font.getGlyphSet(), cmap=font.getBestCmap(), em=font["head"].unitsPerEm)
    k = size / TYPE["em"]
    for char in text:
        glyph, pen = TYPE["glyphs"][TYPE["cmap"][ord(char)]], SVGPathPen(TYPE["glyphs"], ntos=lambda v: f(v))
        glyph.draw(TransformPen(pen, (k, 0, 0, -k, -glyph.width * k / 2, 0)))
        yield pen.getCommands(), glyph.width * k


def arc_text(text, cy, radius, size, start=-60, end=60, wide=.94):
    """Text along the lower part of a circle around 0, cy, in the middle between two angles (from below, to the right)."""
    letters = list(outlines(text, size))
    room = math.radians(end - start) * radius
    gap = size * .07
    length = sum(w for _, w in letters) * wide + gap * (len(letters) - 1)
    fit = min(1, room / length)
    a, out = math.radians((start + end) / 2) * radius - length * fit / 2, ""
    for d, w in letters:
        if d:
            angle = (a + w * wide * fit / 2) / radius
            out += (f'<path d="{d}" fill="{BLACK}" stroke="{BLACK}" stroke-width="{f(size * .022)}" transform="translate({f(radius * math.sin(angle))} {f(cy + radius * math.cos(angle))}) '
                    f'rotate({f(-math.degrees(angle))}) scale({wide * fit:.3f} 1)"/>')
        a += (w * wide + gap) * fit
    return out


def band(cy, r0, r1, a, b, fill, width=1.1):
    """A piece of a ring around 0, cy, between two angles from below."""
    p = lambda t, r: polar(cy, t, r, True)
    return path(f"M{p(a, r0)}A{r0} {r0} 0 0 0 {p(b, r0)}L{p(b, r1)}A{r1} {r1} 0 0 1 {p(a, r1)}z", fill, width=width)


def scroll_around(text, fill):
    """A scroll along the foot of the shield, whose ends fold outwards and curl up beside it. For a shield 100 wide, at 0, 0."""
    text, _, small = text.partition("\n")
    back = SHADE if fill == WHITE else "#d5d9df"
    # from the top down: a forked tip, folds to and fro, the flap that goes outwards, and the roll at the end of the band
    end = path("M65 23C62 17 65 11 71 6L74.500 10.500L80 9C76 14 76 18 78.500 23z", fill, width=1)
    end += path("M65 23C70 21 75 21 78.500 23C81 28 77 32 72 34L59 36C64 32 67 28 65 23z", back, width=1)
    end += path("M59 36C65 32.500 74 32 80 34.500C84 40 80 45 76 49L60 52C64 47 61 41 59 36z", fill, width=1)
    end += path("M68 34.500C70 39 70 44 68 49M74.500 34.500C76.500 39 76 43.500 74 48M69.500 9.500C67.500 14 68.500 18 70.500 21", line="#8a909c", width=.6)
    end += path("M57 55C66 53 80 48 92.500 40.500C91 46 91.500 53 94.500 58.500C87 63.500 80 66 72 67z", fill, width=1.1)
    end += path("M79 49.500C78 54 78.500 60 80 64M84 47C83 52 83.500 57 85.500 62M88.500 44.500C87.500 49 88 54.500 90 59.500", line="#8a909c", width=.6)
    end += path("M54 70C53 59 57 53.500 65 54.500C72 55.500 76 61 74.500 70z", back, width=1.1) + path("M58.500 69C58 62 61 58.500 65.500 59.500C69 60.500 70.500 64 70 69", width=.6)
    out = end + group(end, 0, 0, -1, 1) + band(68, 54, 78 if small else 74.5, -90, 90, fill)
    if small:
        return out + arc_text(text, 68, 65, 13) + arc_text(small, 68, 74.3, 8, -66, 66)
    return out + arc_text(text, 68, 69.2, 17, -66, 66)


def long_scroll(text):
    """A scroll in three pieces around the collar, for a long motto: down the left, below, and up the right."""
    left, middle, right = text.split("|")
    end = path("M85 27C82 17 90 12 97 17C102 21 108 20 113 14C114 24 108 30 100 30L103 38z", WHITE, width=1.1) + path("M88 25C90 19 96 20 98 27", width=.7)
    fold = path("M21 146L37 152C42 158 40 166 45 174L31 183C25 176 31 168 26 162C22 158 20 152 21 146z", SHADE, width=1.1)
    fold += path("M31 183L46 171L52 180L42 193z", WHITE, width=1)
    out = "".join(d + group(d, 0, 0, -1, 1) for d in (end, fold))
    for s in (-1, 1):
        a, b = sorted((s * 15.5, s * 118))
        out += band(70, 80, 98.5, a, b, WHITE)
    out += band(110, 74, 93, -27, 27, WHITE)
    size = lambda words, room: min(17.5, room / sum(w for _, w in outlines(words, 1)) / .95)
    out += arc_text(left, 70, 93.5, size(left, 128), -108, -22) + arc_text(right, 70, 93.5, size(right, 128), 22, 108)
    return out + arc_text(middle, 110, 88, size(middle, 74), -26, 26)


COLLAR_SWORD = (circle(0, 0, 9, GREEN, 1.2) + circle(0, 0, 5, GOLD, .8) + "".join(
    circle(8.8 * math.cos(k * math.pi / 4), 8.8 * math.sin(k * math.pi / 4), 1.7, GREEN, .5) for k in range(8))
    + path("M-1.300 -11H1.300V5H5V7.500H1.300V11H-1.300V7.500H-5V5H-1.300z", BLUE, width=.6))
COLLAR_TOWER = path("M-6 9V-3H-7.500V-9H-4.500V-6.500H-1.500V-9H1.500V-6.500H4.500V-9H7.500V-3H6V9z", GOLD, width=1) + path("M-2 9V3a2 2 0 0 1 4 0V9z", BLUE, width=.5)


def star(points, outer, inner, turn=-90):
    return "M" + "L".join(f"{f(r * math.cos(math.radians(turn + k * 180 / points)))} {f(r * math.sin(math.radians(turn + k * 180 / points)))}"
                          for k in range(2 * points) for r in [inner if k % 2 else outer]) + "z"


BADGE = (circle(0, 9, 14.5, GREEN, 1) + group(COLLAR_TOWER, 0, -9, .75) + group(path(star(5, 17, 7.5, 90), WHITE, width=1.1), 0, 9) + circle(0, 9, 5.5, GOLD, .8)
         + path("M-1 5V13M-3 11H1", line=BLUE, width=1))


# ---------------------------------------------------------------- charges, drawn around 0, 0 for a shield 100 wide

def quina(turn=0):
    """One blue shield with five silver dots."""
    small = path("M-3.200 -3.700H3.200V.8A3.200 3.200 0 0 1 -3.200 .8z", BLUE, width=.25)
    small += "".join(circle(a, b, .62, WHITE) for a, b in ((-1.7, -2.3), (1.7, -2.3), (0, -.4), (-1.7, 1.4), (1.7, 1.4)))
    return f'<g transform="rotate({turn})">{small}</g>' if turn else small


def quinas(scale=1, old=False):
    """A small shield of Portugal as it was of old: five blue shields on silver. The oldest have the outer two lie on their side."""
    out = path("M-12 -13Q0 -15.500 12 -13C13 -1 9 9 0 15C-9 9 -13 -1 -12 -13z" if old else "M-12 -13.500H12V2.500A12 12 0 0 1 -12 2.500z", WHITE, width=.7)
    for a, b, turn in ((0, 0, 0), (0, -8.4, 0), (0, 8.4, 0), (-7.4, 0, -90 if old else 0), (7.4, 0, 90 if old else 0)):
        out += group(quina(turn), a, b)
    return group(out, 0, 0, scale)


def santiago(fill, line=BLACK, scale=1, blade=34):
    """The cross of the Order of Saint James: a sword whose hilt and arms end in lilies."""
    lily = ("M-1.800 0C-1.600 -3 -2 -4.500 -3 -5.500C-5.500 -4 -8 -5.500 -7.500 -8.500C-7 -11 -4 -11 -3.200 -9C-3 -12 -1.500 -14.500 0 -16.500"
            "C1.500 -14.500 3 -12 3.200 -9C4 -11 7 -11 7.500 -8.500C8 -5.500 5.500 -4 3 -5.500C2 -4.500 1.600 -3 1.800 0z")
    turn = lambda d, a: f'<g transform="rotate({a})">{d}</g>'
    out = ""
    for a in (-90, 0, 90):
        out += turn(group(path(lily, fill, line, .8), 0, -4), a)
    out += path(f"M-3.400 -4H3.400V4L5 6.500L0 {blade}L-5 6.500L-3.400 4z", fill, line, .8) + path("M-3 -3.500H3V5H-3z", fill, width=0)
    out += rect(-5, -2, 10, 4, fill)
    return group(out, 0, 0, scale)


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
    return path(d, line=line, width=width)


def battlement(x0, x1, y, n, high=3, sharp=False):
    """The top edge of a wall from x0 to x1, with n merlons that stand on y."""
    unit, d = (x1 - x0) / (2 * n - 1), ""
    for i in range(n):
        x = x0 + 2 * i * unit
        d += f"L{f(x)} {f(y - high)}" + (f"L{f(x + unit / 2)} {f(y - high - 1.6)}" if sharp else "") + f"L{f(x + unit)} {f(y - high)}"
        d += f"L{f(x + unit)} {f(y)}L{f(x + 2 * unit)} {f(y)}" if i < n - 1 else ""
    return d


def wall(x0, x1, top, metal, n=4, foot=0, **more):
    return path(f"M{f(x0)} {f(foot)}{battlement(x0, x1, top, n)}L{f(x1)} {f(foot)}z", metal, width=.8) + stones(x0, x1, top, foot, **more)


def door(w, h, fill, width=.7):
    return path(f"M{f(-w / 2)} 0V{f(-h + w / 2)}a{f(w / 2)} {f(w / 2)} 0 0 1 {f(w)} 0V0z", fill, width=width)


def corbelled(w, h, metal, n=4, over=1.8, head=6.5, sharp=False):
    """A tower with a parapet that juts out. On 0, 0."""
    t = w / 2
    out = path(f"M{f(-t)} 0V{f(-h + head)}H{f(t)}V0z", metal, width=.8) + stones(-t, t, -h + head, 0)
    top = path(f"M{f(-t)} {f(-h + head)}L{f(-t - over)} {f(-h + head - 2.2)}{battlement(-t - over, t + over, -h + 1.5, n, 3, sharp)}L{f(t + over)} {f(-h + head - 2.2)}L{f(t)} {f(-h + head)}z", metal, width=.8)
    return out + top + path(f"M{f(-t - over)} {f(-h + head - 2.2)}H{f(t + over)}", width=.4)


def castle_of_sesimbra(metal, light):
    """A keep between two slim towers, joined to them by battlements, with three doors at the foot. On 0, 0; 74 wide."""
    out = ""
    for s in (-1, 1):
        side = wall(10, 24, -34, metal, 3) + group(corbelled(13.5, 48, metal), 28.5) + group(door(4.6, 8, light), 28.5, -30)
        side += path("M20.500 0V-9.500H37V0z", metal, width=.8) + stones(20.5, 37, -9.5, 0) + group(door(9.500, 9.500, metal, .6) + door(6.4, 7.6, light), 28.5)
        out += group(side, 0, 0, s, 1)
    return out + corbelled(23, 77, metal, 5, 3.5, 9) + group(door(9.5, 9.5, metal, .6) + door(6.4, 7.6, light), 0)


def castle_of_setubal(metal, light):
    """Three smooth towers that open at the top, on a sea wall that leans; the windows have points. On 0, 0; 48 wide."""
    window = lambda x, y, k=1: group(path("M0 -3.500L1.500 -2V2L0 3.500L-1.500 2V-2z", light, width=.6), x, y, k)
    flare = lambda w, h: path(f"M{f(-w / 2)} 0V{f(-h + 7)}L{f(-w / 2 - 3)} {f(-h + 1)}{battlement(-w / 2 - 3, w / 2 + 3, -h + 2, 3, 3)}L{f(w / 2)} {f(-h + 7)}V0z", metal, width=.9)
    out = "".join(group(flare(8.5, 24), x, -26) for x in (-17, 17)) + group(flare(10.5, 31), 0, -26)
    out += window(-17, -37) + window(17, -37) + window(0, -40, 1.15)
    out += path(f"M-25 0L-21 -23.500L-23 -26{battlement(-23, 23, -25.5, 8, 3)}L23 -26L21 -23.500L25 0z", metal, width=.9)
    out += path("M-21.300 -21.500H21.300", width=.5) + path("M-18 0L-16 -21M-9.500 -3L-8.500 -21M18 0L16 -21M9.500 -3L8.500 -21", line=SHADE, width=.7)
    out += window(-13.5, -15, .8) + window(0, -15.5, .8) + window(13.5, -15, .8)
    return out + path("M-11 0C-7 -2 -4 -6 0 -9C4 -6 7 -2 11 0z", metal, width=.8) + path("M-6.500 0C-5 -3.500 -2 -4 0 -6.500C2 -4 5 -3.500 6.500 0z", light, width=.7)


def castle_of_porto(metal, light):
    """Two straight towers with windows one above the other, and a wall with a pointed door. On 0, 0; 76 wide."""
    out = wall(-22, 22, -42, metal, 9)
    for s in (-1, 1):
        side = path(f"M19 0{battlement(19, 38, -55, 5, 2.6)}L38 0z", metal, width=.9) + stones(19, 38, -55, 0)
        side += "".join(group(door(4, 8, light, .5), 28.5, y) for y in (-39, -14))
        out += group(side, 0, 0, s, 1)
    arch = lambda w, h: f"M{f(-w)} 0V{f(-h * .5)}C{f(-w)} {f(-h * .8)} {f(-w * .35)} {f(-h * .85)} 0 {f(-h)}C{f(w * .35)} {f(-h * .85)} {f(w)} {f(-h * .8)} {f(w)} {f(-h * .5)}V0z"
    return out + path(arch(8.5, 24), metal, width=.8) + path(arch(5.7, 19), GOLD2, width=.6) + path(arch(3.2, 15), light, width=.6)


def bracket(metal):
    """A fluted corbel for a statue; its top is on 0, 0."""
    return path("M-9 0H9C8 6 3 7 1.500 9.500H-1.500C-3 7 -8 6 -9 0z", metal, width=.7) + path("M-10 -1.800H10V.4H-10z", metal, width=.6) \
        + path("M-5.500 .5C-5 5 -2 6 -.8 9M-2 .5L-.4 9M2 .5L.4 9M5.500 .5C5 5 2 6 .8 9", line=GOLD2, width=.6) + circle(0, 10.6, 1.4, metal, .5)


def tower_of_braga(metal, light):
    """A round tower with pointed merlons, a window in two and two slits. On 0, 0; 20 high for each 7 wide."""
    out = corbelled(19, 58, metal, 5, 2.6, 12, True) + path("M-9.500 -49H9.500M-12 -51.500V-46.500M-7 -51.500V-46.500M-2.500 -51.500V-46.500M2.500 -51.500V-46.500M7 -51.500V-46.500M12 -51.500V-46.500", width=.5)
    pair = path("M-3.700 0V-8.500A1.700 1.700 0 0 1 -.3 -8.500V0zM.3 0V-8.500A1.700 1.700 0 0 1 3.700 -8.500V0z", light, width=.5)
    return out + rect(-4.4, -42.5, 8.8, 11.5, metal, .5) + group(pair, 0, -31.4) + rect(-.8, -28, 1.6, 5.4, light, .35) + rect(-.8, -19, 1.6, 6.8, light, .35)


def walls_of_faro(metal, light):
    """Two towers of which one face looks inwards, a turret at each side, lower walls before them, and a door. On 0, 0; 84 wide."""
    out = wall(-17, 17, -25, metal, 7)
    for s in (-1, 1):
        side = path(f"M20 0L15.500 0V-53L18 -55.500V-52L20 -54z", dark_side(metal), width=.7)
        side += path("".join(f"M15.500 {-i * 4 - 2}L20 {-i * 4 - 5}" for i in range(12)), line="#3f4552", width=.35)
        side += path(f"M20 0{battlement(20, 40, -54, 4, 3)}L40 0z", metal, width=.9) + stones(20, 40, -54, 0)
        side += path("M39 -37C44.500 -37 44.500 -25.500 39 -25.500z", metal, width=.8) + circle(41.2, -31.2, .8, BLACK)
        side += wall(19, 41.5, -26, metal, 5) + group(quina(), 30, -41, 1.25)
        out += group(side, 0, 0, s, 1)
    return out + group(door(12, 15.5, metal, .7) + door(8.6, 13, metal, .6) + path("M0 -2.500V-10M-2.800 -8H2.800", line=light, width=1.3), 0)


def dark_side(metal):
    return GOLD2 if metal == GOLD else SHADE


def scallop(fill, line=BLACK):
    rays = [math.radians(a) for a in range(-150, -29, 20)]
    edge = "M-3 9L-9 7L" + "".join(
        f"{'' if i == 0 else 'Q' + f(13.5 * math.cos((a + rays[i - 1]) / 2)) + ' ' + f(6 + 16 * math.sin((a + rays[i - 1]) / 2)) + ' '}"
        f"{f(12 * math.cos(a))} {f(6 + 14 * math.sin(a))}" for i, a in enumerate(rays)) + "L9 7L3 9z"
    return path(edge, fill, line, .7) + path("".join(f"M0 7L{f(11.5 * math.cos(a))} {f(6 + 13.5 * math.sin(a))}" for a in rays[1:-1]), line=WHITE, width=.7) \
        + path("M-4 7.500H4L5.500 11H-5.500z", fill, line, .6)


def fish(fill):
    """Swims to the left."""
    return (path("M-9 0C-5 -4.500 2 -4.500 7 -.6L11 -4C10.500 -1 10.500 1 11 4L7 .6C2 4.500 -5 4.500 -9 0z", fill, width=.5)
            + path("M-2 -3.400C0 -5.500 2 -5.500 3.500 -4.800L3 -2.700z", fill, width=.4) + circle(-6, -.7, .6, BLACK) + path("M-3.800 -2.700Q-2.600 0 -3.800 2.700", width=.4))


def raven(line=SHADE):
    """Looks to the right; its feet are on 0, 0."""
    body = ("M3.200 -17.500C5.500 -20.500 10 -20 11 -17L16.500 -15.200C14.500 -13.800 12.500 -13.700 11 -14C10.500 -9.500 8.500 -5.500 3.500 -4C.5 -3.200 -3 -3.300 -5.500 -2.500"
            "L-15 3.200L-14.300 .8L-17 1.500L-14 -1.500C-10.500 -5 -8 -8.500 -4.500 -11C-1 -13.500 1.500 -14.500 3.200 -17.500z")
    wing = "M3.500 -11.500C-1 -11 -7 -6.500 -12.500 -.8C-7 -3 0 -4 4 -7.500C5 -8.500 5 -10.500 3.500 -11.500z"
    legs = path("M1 -4L1.500 0M1.500 0L4.500 .3M1.500 0L-1 .6M4.200 -4.300L5 -.3M5 -.3L8 0M5 -.3L3 .5", line=BLACK, width=1)
    return legs + path(body, BLACK, line, .5) + path(wing, BLACK, line, .6) + path("M-1 -8.500L-6.500 -4.500M1.500 -7.300L-3.500 -4.500", line=line, width=.45) \
        + circle(8.3, -17.2, .75, WHITE) + path("M11 -16L15 -15", line=line, width=.35)


def coronet(fill, gem, pearl):
    """A count's: a jewelled band, with pearls on points. 44 wide."""
    out = ""
    for i in range(9):
        a = math.radians(180 - i * 22.5)
        px, dy = 20 * math.cos(a), -2.500 * math.sin(a)
        out += path(f"M{f(px * .95 - 1.5)} -4L{f(px * 1.12 - .8)} {f(-13 + dy)}H{f(px * 1.12 + .8)}L{f(px * .95 + 1.5)} -4z", fill, width=.5)
        out += circle(px * 1.12, -14.5 + dy, 2.2, pearl, .5)
    out += path("M-20.500 -5Q0 -1 20.500 -5L19.500 4Q0 8.500 -19.500 4z", fill, width=.8)
    out += path("M-20.200 -2.800Q0 1.200 20.200 -2.800M-19.800 2Q0 6.300 19.800 2", line=gem, width=.8)
    for px, py in ((-14, .2), (-7, 1.2), (0, 1.6), (7, 1.2), (14, .2)):
        out += path(f"M{px} {f(py - 1.9)}l2.100 1.900l-2.100 1.900l-2.100 -1.900z", gem, width=.4)
    return out


def grapes(fill, leaf, light):
    out = path("M0 -15C-.5 -18 .5 -20.500 2.500 -22", line=leaf, width=1.8)
    out += path("M0 -16C-3 -21 -8 -21.500 -11 -19.500C-10 -18.500 -10.500 -17.500 -12 -16.500C-10 -16 -9.500 -15 -10 -13C-7 -12.500 -3 -13 0 -16z", leaf, width=.5)
    out += path("M0 -16C3 -21 8 -21 11 -19C10 -18 10.500 -17 12 -16C10 -15.500 9.500 -14.500 10 -12.500C7 -12 3 -13 0 -16z", leaf, width=.5)
    rows = [(-11, (-6.6, -2.2, 2.2, 6.6)), (-7.2, (-8.8, -4.4, 0, 4.4, 8.8)), (-3.4, (-6.6, -2.2, 2.2, 6.6)), (.4, (-4.4, 0, 4.4)), (4.2, (-2.2, 2.2)), (8, (0,))]
    for y, xs in rows:
        for px in xs:
            out += circle(px, y, 2.7, fill, .5) + circle(px - .8, y - .8, .6, light)
    return out


def olive_branch(points, leaf, fruit):
    """Two sprays along a line of points."""
    out = path("M" + "L".join(f"{f(a)} {f(b)}" for a, b in points), line="#4d6b1f", width=1.5)
    blade = "M0 0C2.500 -3.500 8 -4 12 -1.500C8 1.500 3 2 0 0z"
    for i in range(1, len(points) - 1):
        (a, b), (c, d) = points[i], points[i + 1]
        angle = math.degrees(math.atan2(d - b, c - a))
        for s in (-38, 38):
            out += f'<g transform="translate({f(a)} {f(b)}) rotate({f(angle + s)})">' + path(blade, leaf, width=.4) + "</g>"
        if i % 2:
            for s in (-1, 1):
                r = math.radians(angle + s * 95)
                out += path(f"M{f(a)} {f(b)}L{f(a + 5 * math.cos(r))} {f(b + 5 * math.sin(r))}", line="#4d6b1f", width=.7)
                out += circle(a + 6 * math.cos(r), b + 6 * math.sin(r), 2.2, fruit)
    return out


def virgin(dress, mantle, halo=None, crown=None, child=None, lily=False, prayer=False):
    """The Virgin, standing on 0, 0 and 60 high; with the Child on her left arm, or with her hands together."""
    out = path("M0 -49m-13 0a13 13 0 1 1 26 0a13 13 0 1 1 -26 0z", halo, GOLD2, .6) if halo else ""
    out += path("M-8.500 0C-9 -14 -8 -26 -6.500 -36C-4 -40 4 -40 6.500 -36C8 -26 9 -14 8.500 0z", dress, width=.6)
    out += path("M-4 -1L-3 -22M0 -1V-20M4 -1L3 -22", width=.4)
    out += path("M0 -56.500C-7 -56.500 -7.500 -49 -7.500 -44C-13 -39 -13.500 -20 -15 -1L-8 0C-7.500 -12 -5 -24 -1.500 -35L-3.500 -42L-3.800 -48C-3.500 -53 3.500 -53 3.800 -48L3.500 -42L1.500 -35"
                "C5 -24 7.500 -12 8 0L15 -1C13.500 -20 13 -39 7.500 -44C7.500 -49 7 -56.500 0 -56.500z", mantle, width=.7)
    out += path("M-3.900 -48C-3.900 -52.500 3.900 -52.500 3.900 -48C3.900 -44.500 2 -42 0 -42C-2 -42 -3.900 -44.500 -3.900 -48z", SKIN, width=.5)
    out += path("M-2.300 -48h1.300M1 -48h1.300M-1 -44.500h2", width=.5)
    if crown:
        out += path("M-4.800 -54L-6 -61L-3 -58L0 -62.500L3 -58L6 -61L4.800 -54z", crown, width=.6)
    if prayer:
        out += path("M-8 -31L0 -36L8 -31L6.500 -27L0 -31L-6.500 -27z", mantle, width=.5) + path("M-1.700 -29.500L0 -38L1.700 -29.500z", SKIN, width=.5)
    if child:
        out += path("M-10.500 -29L-1 -25L0 -28L-8 -33z", mantle, width=.5)
        out += path("M3 -36C2.500 -30 2.500 -25 2 -20C5 -18.500 9 -18.500 12 -20L10 -36C8 -38 5 -38 3 -36z", child, width=.6)
        out += path("M4 -21L3.500 -17M9 -21L9.500 -17", line=SKIN, width=1.6)
        out += (circle(6.5, -41, 5.8, halo, .5, GOLD2) if halo else "") + circle(6.5, -40.5, 3.3, SKIN, .5) + path("M3.200 -41.500C3.500 -45 9.500 -45 9.800 -41.500C8 -43 5 -43 3.200 -41.500z", "#7b4a1e", width=.3)
        out += path("M5.300 -40.300h.9M7.200 -40.300h.9", width=.4) + path("M13 -26L3 -21.500L2 -25L11 -30z", mantle, width=.5)
    if lily:
        out += path("M-11 -29V-45", line=GREEN, width=1) + path("M-11 -36l-3 -3M-11 -39l2.500 -3", line=GREEN, width=.8)
        for a, b in ((-11, -47), (-15, -41), (-8, -43)):
            out += path(f"M{a} {b + 3}C{a - 3.5} {b} {a - 3} {b - 3} {a - 2.6} {b - 3.5}L{a} {b - 1.5}L{a + 2.6} {b - 3.5}C{a + 3} {b - 3} {a + 3.5} {b} {a} {b + 3}z", WHITE, width=.4)
        out += circle(-10.5, -30.5, 1.5, SKIN, .4)
    return out


def sea(n, colours, top, foot=120):
    return waves(0, top, 100, foot - top, n, colours, 4) + path(
        "".join(f"M0 {f(top + i * (foot - top) / n)}" + f"q6.250 {f(-(foot - top) / n * .5)} 12.500 0t12.500 0" * 1 + "t12.500 0" * 6 for i in range(n)), line=BLACK, width=.35)


def crescent(fill):
    return path("M-3.500 -6A6.900 6.900 0 1 0 3.500 -6A4.700 4.700 0 1 1 -3.500 -6z", fill, width=.6)


def boat():
    """A black boat with a slanting yard and the silver sail tied to it, to the left. On 0, 0; 28 wide."""
    out = path("M2 -34L-13 -5M2 -34L12 -5", width=.5) + path("M1.200 -3V-37H2.800V-3z", BLACK, width=0)
    out += path("M10 -7.500C5 -5.500 2 -9 3.500 -15.500C-2 -14 -4.500 -18 -2.500 -23C-8 -22 -10 -26 -8.500 -30.500C-13 -30 -15.500 -34 -17.500 -41z", SILVER, width=.8)
    out += path("M7.500 -10.500Q5 -9.500 5 -7.500M.5 -19Q-2 -18.500 -2 -16M-5.500 -26.500Q-8 -26 -8 -24M-11.500 -34Q-13.500 -34 -13.500 -32", line="#8a909c", width=.6) + path("M11.500 -5.700L-19 -43", width=1.3)
    return out + path("M-14.500 -8C-9 -4.500 8 -4.500 14 -7.500C13 -3 10 1 7 3H-7C-11 1 -13.500 -3 -14.500 -8z", BLACK, SHADE, .6) + path("M-12.500 -3.300C-8 -1.500 8 -1.500 12 -3.600", line=SILVER, width=.8)


def ship():
    """Lisbon's: black, lined with silver, silver inside, its sail tied up in five pockets; a raven at each end."""
    out = path("M-1.500 -4V-59H1.500V-4z", BLACK, width=0) + path("M0 -56L-31 -9M0 -56L31 -9M0 -56L-20 -8M0 -56L20 -8", width=.7)
    pockets = "".join(f"C{f(-26 + i * 10.4 + .5)} -34 {f(-26 + i * 10.4 + 9.9)} -34 {f(-26 + (i + 1) * 10.4)} -43" for i in range(5))
    out += path(f"M-26 -43{pockets}L25 -46.500H-25z", SILVER, width=1)
    out += path("".join(f"M{f(-26 + i * 10.4)} -47V-42" for i in range(1, 5)), width=1) + path("M-28 -46.500H28", width=1.7)
    out += path("".join(f"M{f(-23 + i * 10.4)} -43.500q1 3 2 4M{f(-19 + i * 10.4)} -43.500q0 2 -1 3.500" for i in range(5)), line=SHADE, width=.6)
    # the inside, then the outside
    out += path("M-38 -17C-26 -9 26 -9 38 -17C30 -4 -30 -4 -38 -17z", SILVER, width=.9) + path("M-26 -10.300V-7.500M-13 -8.500V-5M0 -8V-4.500M13 -8.500V-5M26 -10.300V-7.500", width=.8)
    out += path("M-43 -20L-38 -18C-26 -4.500 26 -4.500 38 -18L43 -20C43 -8 34 4 24 7H-24C-34 4 -43 -8 -43 -20z", BLACK, SILVER, .8)
    out += path("M-40.500 -12.500C-27 .5 27 .5 40.500 -12.500M-37 -6C-25 4.500 25 4.500 37 -6", line=SILVER, width=.9)
    out += path("M39 -12L45 -14L46 8H33C37 3 39 -4 39 -12z", BLACK, SILVER, .8)  # the rudder
    return out + group(raven(), -36, -18.5, .82) + group(raven(), 36, -18.5, -.82, .82)


def cup():
    """Gold, set off with purple. Its foot is on 0, 0; 34 high."""
    out = path("M-9 0C-9 -3 -3 -3.500 -1.800 -8V-13H1.800V-8C3 -3.500 9 -3 9 0z", GOLD, width=.8)
    out += path("M-12.500 -33H12.500C13 -22 8 -13.500 0 -13C-8 -13.500 -13 -22 -12.500 -33z", GOLD, width=.8)
    out += path("M-12.500 -33C-9 -30.500 9 -30.500 12.500 -33C9 -35.500 -9 -35.500 -12.500 -33z", PURPLE_, width=.7)
    out += path("M-12 -27.500C-7 -25.500 7 -25.500 12 -27.500M-10.500 -22C-6 -20 6 -20 10.500 -22M-7 -2.300H7", line=PURPLE_, width=1.1)
    return out + circle(0, -10.5, 2.6, GOLD, .7) + "".join(path(f"M{a} -25.700l1.500 1.900l-1.500 1.900l-1.500 -1.900z", PURPLE_, width=0) for a in (-6, 0, 6))


def wyvern():
    """A winged serpent that rises to the right; gold, its tongue and claws purple. 56 high, around 0, 0."""
    out = path("M-3 -4C-16 -9 -23 -20 -21 -31C-17 -28 -14 -27.500 -11.500 -28C-13 -22 -10.500 -18.500 -8 -18C-9 -14 -5.500 -11 -2 -12z", GOLD, width=.9)
    out += path("M-19.500 -28C-17 -19 -12 -12 -4 -7M-11.500 -26C-11 -19 -8 -13 -3.500 -9", width=.6)
    body = ("M8 -27C4 -29.500 -1 -28 -2.500 -23C-4.500 -16.500 0 -11 1 -5C2 1.500 -4 5 -8 9C-13 14 -11.500 22 -4.500 24C1.500 25.500 7 22 7 17.500C7 14 3 12.500 .8 14.500"
            "C-.8 16 .5 18 2 17.800C1 20 -3 20 -4.500 17.500C-6 14.500 -3 11.500 1 8.500C6.500 4.500 10 0 9 -7C8.300 -12 5.500 -16 6 -19.500C8 -18 11 -18.500 13 -20L9.500 -21.500L16 -22.500C15 -25.500 11.500 -27.500 8 -27z")
    out += path("M14 -20.500L19 -18.500L18 -20.500L20.500 -21.500L15 -22z", PURPLE_, width=.3) + path(body, GOLD, width=.9)
    out += path("M5.500 -28L2 -34L8.500 -28.500M1.500 -28.500L-3 -32.500L-.5 -27", GOLD, width=.8) + circle(8.8, -24, .9, BLACK)
    out += path("M3 -17C3.500 -12 5.500 -8 5.500 -4M1.500 -14L4 -14.500M2.800 -9.500L5.500 -10M3 -5L6 -5M1.500 0L4.800 1.500M-2.500 3.500L0 6M-6.500 7.500L-3.500 10M-9 12.500L-5.500 14M-9.500 18L-6 17.500", width=.55)
    out += path("M4.500 -7L13 -11L12 -13.500L18 -13L17.500 -7.500L15 -8.500L6.500 -3z", GOLD, width=.8) + path("M4 0L12 1.500L12.500 -1L17.500 1L15.500 6L13.500 4.500L3.500 4.500z", GOLD, width=.8)
    out += path("M17.300 -13L20.500 -14M17.800 -10.500L21 -10.500M17.300 -8L20 -7M17 1L20.300 .3M16.500 3.200L19.800 3.800M15.500 5.500L18 7.500", line=PURPLE_, width=1.1)
    return out + path("M-11 13C-15 13 -16.500 10 -15 7L-12.500 9.500M7 17L11.500 14L12 20z", GOLD, width=.7)


def lion():
    """The gold lion of León's drawing in the flag of Spain, which is in the public domain, without its crown."""
    part = Part("ES", lambda root: [e for e in named("Leon", 1)(root) if (e.get("fill") or "") != "#c8b100"],
                (256, 229, 295, 279), [("#ed72aa", GOLD), ("#db4446", PURPLE_)], INK)
    return part.put(-19.5, -28, 39, 56)


def queen():
    """The bust of a woman, crowned with gold, in purple with a silver mantle. Around 0, 0; 36 high."""
    out = path("M0 -9z", SILVER, width=0)
    out += path("M-17 16C-15 10 -10 7 -4 5L4 5C10 7 15 10 17 16Q9 17 0 22Q-9 17 -17 16z", PURPLE_, width=.8)
    out += path("M-6 8Q0 13 6 8M-11 13Q0 18 11 13", width=.5) + path("M-3 0V5.500L0 8.500L3 5.500V0z", SKIN, width=.5)
    out += path("M-5.800 -8C-5.800 -13 5.800 -13 5.800 -8C5.800 -2.500 3 2 0 2C-3 2 -5.800 -2.500 -5.800 -8z", SKIN, width=.6)
    out += path("M-6 -8C-5.500 -13.500 5.500 -13.500 6 -8C3 -10.800 -3 -10.800 -6 -8z", SILVER, width=.4)
    veil = path("M-5 -12C-9.500 -10 -9 -3 -10 2C-11 7 -14 10 -17 13C-13 16 -7 14 -5 9C-4 5 -5.500 0 -6 -5z", SILVER, width=.7) + path("M-7.500 -4C-7.500 3 -9 9 -12 12.500", line="#8a909c", width=.6)
    out += veil + group(veil, 0, 0, -1, 1)
    out += circle(-2.4, -6.3, .6, BLACK) + circle(2.4, -6.3, .6, BLACK) + path("M-3.500 -8h2.200M1.300 -8h2.200M0 -6V-3.500H-.8", width=.4) + path("M-1.600 -1.300Q0 -.3 1.600 -1.300", line="#a3222a", width=.8)
    out += path("M-7.500 -11.500L-9.500 -21L-5 -16.500L0 -23L5 -16.500L9.500 -21L7.500 -11.500Q0 -14 -7.500 -11.500z", GOLD, width=.8)
    return out + circle(-9.5, -21.3, 1.2, GOLD, .4) + circle(0, -23.3, 1.3, GOLD, .4) + circle(9.5, -21.3, 1.2, GOLD, .4)


def knight():
    """In silver armour set off with blue, on a black horse that gallops to the left, with a sword that drips. Around 0, 0."""
    steel, edge = SILVER, "#1f4f9c"
    tail = "M25 -9C33 -15 39 -10 43 -4C46 0 49 0 51 -2C49 6 41 6 36 1C33 -2 29 -4 26 -3z"
    horse = ("M-41.500 -15C-40.500 -19.500 -36 -23.500 -32 -26L-31.500 -31L-28 -27C-21 -25 -16 -19 -12 -13.500C-4 -9 6 -11 14 -13C21 -14.500 26 -9 27 -3C28 3 31 7 36 10"
             "C40 12 42 16 45 21L49 23.500L43 26L39 19C35 15 29 14.500 24 11.500C27 15.500 30 18 33 20.500C36 23 36.500 27 37.500 31L41 34L34 35L31.500 27C26 24 17 20 12 9.500"
             "C4 11 -5 10 -12 8C-18 13 -26 11.500 -31 9L-35.500 15.500L-37.500 21L-43 19.500L-38.500 12.500L-33.500 3C-28 4.500 -23 3 -20.500 .5C-27 .5 -36 -2 -40.500 -2.500L-42.500 5"
             "L-43.500 11L-49 9L-46 2L-45 -7.500C-37 -8.500 -28 -7 -23.500 -8C-24.500 -12 -26.500 -14 -29.500 -14.500C-33.500 -14 -36.500 -11.500 -39.500 -11z")
    out = path(tail, BLACK, SHADE, .5) + path(horse, BLACK, SHADE, .6)
    out += path("M-29 -27C-23 -28 -14 -20 -11 -12L-15 -15L-15.500 -12L-19.500 -18L-20.500 -15L-24 -21.500L-25.500 -19z", BLACK, SHADE, .5)
    out += circle(-34, -21, .9, WHITE) + path("M-37.500 -20L-34.500 -13.500M-30 -26L-31 -15M-36 -16.500C-28 -13 -17 -13 -9 -17", line=GOLD, width=.9)
    out += path("M14 -8C20 -7 23 -2 22 5M-13 -8C-17 -5 -18 0 -15 5M-1 6C5 7.500 9 6 12 4", line="#6b7280", width=.6)
    out += path("M-12 -11C-4 -6 6 -8 13 -11L16 2C6 6 -4 6 -10 3z", edge, width=.7) + path("M-10.500 .5C-4 3.500 6 3.500 15.500 -.5", line=steel, width=.9)
    # the sword and the arm behind the head
    out += path("M17.500 -43L23 -69L24 -73L26 -68.500L20.500 -42z", steel, edge, .7) + path("M22.600 -66L24 -73L26 -68.500L24.300 -60L23.300 -61.500L22 -58z", RED, width=0)
    out += path("M24.500 -57l1.500 2.500a1.600 1.600 0 1 1 -2.800 0zM22 -53.500l1 1.900a1.200 1.200 0 1 1 -2.100 0z", RED, width=0)
    out += path("M13 -42.500L25 -40L24.600 -38L12.600 -40.500z", GOLD, width=.5) + path("M18.500 -40.500L17.500 -35.500", line=GOLD, width=1.6)
    out += path("M2 -33C6 -31 10 -31 13 -33L16.500 -39L21 -36.500L17.500 -28.500C12 -24.500 6 -25 1 -26z", steel, edge, .9) + circle(18.7, -37.7, 2.7, steel, .8, edge)
    # leg, body, head
    out += path("M-5 -13C-11 -10 -14 -5 -13.500 0L-14 11L-20 13.500L-19.500 16L-8.500 15L-7.500 1C-5 -3 1 -6 6 -8z", steel, edge, .9) + path("M-14 0L-7.500 1M-14 11L-8.500 12", line=edge, width=.8)
    out += circle(-10.7, 0, 3, steel, .8, edge)
    out += path("M-7 -34C-10 -28 -9 -18 -7 -10C-2 -7 4 -8 8 -11C8 -20 8 -28 5 -34C1 -36.500 -4 -36.500 -7 -34z", steel, edge, 1)
    out += path("M-8.500 -17C-3 -14.500 3 -14.500 8 -17M-9 -24C-3 -22 3 -22 7.500 -24M-2 -35L-3 -22", line=edge, width=.7) + path("M-8.300 -14C-3 -11.500 3 -11.500 8 -14", line=RED, width=1.7)
    out += path("M-6 -33C-11 -30 -15 -26 -17 -21L-22 -19.500L-21 -16L-14 -17C-10 -20 -7 -24 -4 -27z", steel, edge, .9)  # the arm with the reins
    out += path("M-8 -36C-9.500 -44 -6 -49.500 -.5 -49.500C5 -49.500 7 -44 5.500 -36.500C1 -34.500 -4 -34.500 -8 -36z", steel, edge, 1)
    out += path("M-9 -43.500L-1 -43L-1 -41L-8.900 -41.200z", BLACK, width=.3) + path("M-6.500 -39.500V-37M-4.500 -39.500V-36.800M-2.500 -39.500V-36.800", line=edge, width=.7)
    return out + path("M0 -49.500C3 -55 10 -56 14 -52C11 -52 11 -50 12.500 -48C9 -49 5 -48.500 3 -47z", RED, width=.7)


def severed(woman):
    """A head that lies on its cut neck, with a silver headdress and closed eyes. Around 0, 0; 22 high."""
    skin, hair = "#c98d5a", "#2a1a12"
    out = path("M-4.500 5L-5 11C-3 13.500 -2 10.500 0 13.500C2 10.500 3 13.500 5 11L4.500 5z", RED, width=.5)
    if woman:
        out += path("M-7 -5C-9.500 2 -9 7 -10.500 11C-7 12 -5 9 -4.500 5L4.500 5C5 9 7 12 10.500 11C9 7 9.500 2 7 -5z", SILVER, width=.6)
    out += path("M-6.200 -3.500C-6.200 -9 6.200 -9 6.200 -3.500C6.200 3 3.500 7.500 0 7.500C-3.500 7.500 -6.200 3 -6.200 -3.500z", skin, width=.6)
    if not woman:
        out += path("M-6 0C-5.500 5 -3.500 10 0 10C3.500 10 5.500 5 6 0C4.500 3 2.500 3 0 3C-2.500 3 -4.500 3 -6 0z", hair, width=.3) + path("M-1.700 4.800H1.700", line="#a3222a", width=1)
    else:
        out += path("M-1.500 4.200Q0 5 1.500 4.200", line="#a3222a", width=.9)
    out += path("M-4 -.8Q-2.700 .4 -1.400 -.8M1.400 -.8Q2.700 .4 4 -.8M-4.200 -2.700H-1.300M1.300 -2.700H4.200M0 -1V2", width=.6)
    if woman:
        return out + path("M-7.500 -3C-8 -13 8 -13 7.500 -3C4 -7 -4 -7 -7.500 -3z", SILVER, width=.7)
    out += path("M-7.500 -3C-10 -8 -7 -14 0 -14C7 -14 10 -8 7.500 -3C4 -5.500 -4 -5.500 -7.500 -3z", SILVER, width=.7)
    return out + path("M-7.500 -5C-3 -10 4 -11 8 -7.500M-6 -10C-2 -13 3 -12.500 7 -10", width=.5)


def rays(rx, ry, n):
    points = []
    for k in range(2 * n):
        a, r = math.pi * k / n, 1 if k % 2 else .9
        points.append(f"{f(rx * r * math.sin(a))} {f(-ry * r * math.cos(a))}")
    return path("M" + "L".join(points) + "z", GOLD, GOLD2, .5)


# ---------------------------------------------------------------- the towns

GREEN_SEA, WATER = (SILVER, GREEN), (GREEN, SILVER)


def sesimbra():
    a = Arms(PURPLE_, 4, "VILA DE SESIMBRA").add(castle_of_sesimbra(SILVER, BLACK), 50, 83.5)
    a.add(santiago(PURPLE_, scale=.66, blade=58), 50, 34)
    for x in (20, 80):
        a.add(crescent(GOLD), x, 15.5, 1.5)
    return rect(0, 0, W, H, WHITE) + a.add(sea(6, GREEN_SEA, 83.5)).draw()


def quinta_do_conde():
    a = Arms(SILVER, 4, "QUINTA DO CONDE").add(santiago(RED), 50, 32, 1.22)
    a.add(raven(), 21, 65, 1.05).add(raven(), 79, 65, 1.05, True)
    return quarterly(GREEN, WHITE) + a.add(coronet(GREEN, GOLD, GREEN), 50, 98).draw()


def azeitao():
    a = Arms(GOLD, 4, "AZEITÃO\nSÃO LOURENÇO E SÃO SIMÃO", scroll=SILVER)
    points = [(46, 9.5), (36, 9.5), (26, 12), (17.5, 18), (13, 27)] + [(12.5, y) for y in (37, 47, 57, 66)] + [(50 - 37.5 * math.cos(math.radians(t)), 68 + 37.5 * math.sin(math.radians(t))) for t in range(12, 98, 14)]
    for flip in (False, True):
        a.add(olive_branch(points[::-1], "#3f8f2f", BLACK), 100 if flip else 0, 0, 1, flip)
    a.add(santiago(RED, scale=.88), 50, 37)
    for x in (34, 66):
        a.add(grapes(PURPLE_, GREEN, "#c79bd0"), x, 80, .95)
    return quarterly(WHITE, GREEN) + a.draw()


def setubal():
    a = Arms(BLUE, 5, "CIDADE DE SETÚBAL").add(group(castle_of_setubal(SILVER, PURPLE_), 0, 0, 1.08, .93), 50, 86.5)
    a.add(sea(5, GREEN_SEA, 85))
    for x, y, flip in ((30, 96, False), (69, 96, True), (49, 107.5, False)):
        a.add(f'<g transform="rotate({"58"})">{fish(SILVER)}</g>', x, y, .82, flip)
    a.add(boat(), 21, 86, 1.05).add(boat(), 79, 86, 1.05, True)
    a.add(rect(0, 0, 100, 29, GOLD, .9) + path("M0 29H100", width=1))
    a.add(group(scallop(PURPLE_), 0, 0, 1, -1), 50, 14.5, 1.2)
    for x in (17, 83):
        a.add(santiago(PURPLE_, scale=.42, blade=40), x, 11)
    return gyronny(PURPLE_, WHITE) + a.draw()


def lisboa():
    a = Arms(GOLD, 5, "MUI NOBRE E|SEMPRE LEAL|CIDADE DE LISBOA", GOLD, collar=True)
    a.add(ship(), 50, 77, .98)
    return gyronny(WHITE, BLACK, old=True) + a.add(sea(7, WATER, 78)).draw()


def porto():
    a = Arms(BLUE, 5, "ANTIGA, MUI NOBRE,|SEMPRE LEAL E|INVICTA CIDADE DO PORTO", collar=True).add(castle_of_porto(GOLD, RED), 50, 89)
    a.add(rays(17.5, 23.5, 44), 50, 31).add(bracket(GOLD), 50, 57)
    a.add(group(virgin(RED, BLUE, crown=GOLD, child=RED), 0, 0, .62, .74), 50, 55.5)
    for x in (20, 80):
        a.add(quinas(.76, True), x, 16.5)
    return gyronny(WHITE, GREEN, old=True) + a.add(sea(5, GREEN_SEA, 86)).draw()


def coimbra():
    a = Arms(RED, 5, "CIDADE|DE|COIMBRA", collar=True).add(cup(), 50, 108, 1.12)
    a.add(wyvern(), 23, 73, .98).add(lion(), 78, 73, 1.02).add(queen(), 50, 28.5, .98)
    for x in (17, 83):
        a.add(quinas(.88, True), x, 17)
    return gyronny(GOLD, PURPLE_, old=True) + a.draw()


def braga():
    a = Arms(BLUE, 5, "BRAGA")
    for x in (24, 76):
        a.add(tower_of_braga(SILVER, RED), x, 93)
    for x in (24, 50, 76):
        a.add(quinas(.62), x, 16)
    a.add(group(virgin(PURPLE_, SKY, crown=SILVER, child=WHITE, lily=True), 0, 0, .86, 1), 50, 95)
    return gyronny(BLUE, WHITE) + a.draw()


def evora():
    # Its text says gold and red, but the flag has red where the first colour goes
    a = Arms(GOLD, 5, "MUI NOBRE E|SEMPRE LEAL|CIDADE DE ÉVORA", collar=True).add(knight(), 48.5, 61, .8)
    return gyronny(RED, GOLD) + a.add(severed(False), 34, 98, 1.02).add(severed(True), 66, 98, 1.02).draw()


def faro():
    a = Arms(BLUE, 5, "CIDADE DE FARO").add(walls_of_faro(SILVER, BLACK), 50, 94)
    a.add(rays(14, 28, 40), 50, 32).add(path("M-9.500 -3.500A9.500 7 0 0 0 9.500 -3.500A11 6 0 0 1 -9.500 -3.500z", SILVER, width=.6), 50, 56)
    a.add(group(virgin(WHITE, BLUE, prayer=True), 0, 0, .62, .8), 50, 55.5).add(path(star(8, 9, 3.8), GOLD, width=.7), 19, 14)
    return gyronny(WHITE, RED) + a.add(sea(8, WATER, 91)).draw()


# The codes are those of Portugal's statistics office: four digits for a municipality, six for a parish in one.
TOWNS = {"PT-1511": sesimbra, "PT-151103": quinta_do_conde, "PT-151209": azeitao, "PT-1512": setubal, "PT-1106": lisboa,
         "PT-1312": porto, "PT-0603": coimbra, "PT-0303": braga, "PT-0705": evora, "PT-0805": faro}

if __name__ == "__main__":
    names = json.loads((ROOT / "towns.json").read_text())
    assert set(names) == set(TOWNS), set(names) ^ set(TOWNS)
    OUT.mkdir(exist_ok=True)
    for code, draw in TOWNS.items():
        (OUT / f"{code}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{draw()}</svg>\n')
        print(code, names[code]["name"])
