#!/usr/bin/env python3
"""Draw flags whose pictures on Wikimedia Commons ask for more than this font can keep to.

They follow the official descriptions, in our own shapes and in parts of the public-domain pictures in flags/. A coat of
arms is defined by its description, not by one picture of it. Writes them into flags/.
"""
import math
from pathlib import Path

from lxml import etree

FLAGS = Path(__file__).resolve().parent / "flags"
NS = "{http://www.w3.org/2000/svg}"
GOLD, SILVER, RED, BLUE, GREEN, LINE = "#eac102", "#e3e4e5", "#ed1c24", "#0071bc", "#008f4c", "#000"


def f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def group(content, x=0, y=0, sx=1, sy=None, more=""):
    return f'<g transform="translate({f(x)} {f(y)}) scale({sx:.5f} {sx if sy is None else sy:.5f})"{more}>{content}</g>'


def path(d, fill="none", line=LINE, width=1, more=""):
    stroke = f' stroke="{line}" stroke-width="{width}" stroke-linejoin="round"' if width else ""
    return f'<path d="{d}" fill="{fill}"{stroke}{more}/>'


def rect(x, y, w, h, fill, width=0, line=LINE):
    return path(f"M{f(x)} {f(y)}h{f(w)}v{f(h)}h{f(-w)}z", fill, line, width)


def circle(x, y, r, fill, width=0, line=LINE):
    return path(f"M{f(x - r)} {f(y)}a{f(r)} {f(r)} 0 1 1 {f(2 * r)} 0a{f(r)} {f(r)} 0 1 1 {f(-2 * r)} 0z", fill, line, width)


def shield(x, y, w, h):
    """A Spanish shield: straight above, half an ellipse below."""
    r = w / 2
    return f"M{f(x)} {f(y)}h{f(w)}v{f(h - r)}a{f(r)} {f(r)} 0 0 1 {f(-w)} 0z"


def waves(x, y, w, h, n, colours, length=4):
    """Wavy stripes across a box."""
    out, step, wave = "", h / n, w / length
    for i in range(n):
        top = f"M{f(x)} {f(y + i * step)}" + f"q{f(wave / 4)} {f(-step * .5)} {f(wave / 2)} 0t{f(wave / 2)} 0" * length
        out += path(top + f"V{f(y + h + step)}H{f(x)}z", colours[i % len(colours)], width=0)
    return out


class Part:
    """Some elements of a picture in flags/, to be put in a box."""

    def __init__(self, code, pick, box, colours=(), around=""):
        root = etree.parse(FLAGS / f"{code}.svg").getroot()
        for element in root.iter():
            element.tail = None
        # A shape takes along what the groups around it say
        for element in pick(root) if not around else ():
            for outer in element.iterancestors(NS + "g"):
                for key, value in outer.items():
                    if key == "transform":
                        element.set(key, f"{value} {element.get(key, '')}".strip())
                    elif key != "id" and key not in element.keys():
                        element.set(key, value)
        self.svg = around.format("".join(self.text(e) for e in pick(root))) if around else "".join(self.text(e) for e in pick(root))
        for old, new in colours:
            self.svg = self.svg.replace(old, new)
        self.box = box

    @staticmethod
    def text(element):
        for e in element.iter():
            e.attrib.pop("id", None) if e.tag != NS + "path" or not (e.get("id") or "").startswith("cp") else None
        return etree.tostring(element).decode().replace(' xmlns="http://www.w3.org/2000/svg"', "") \
            .replace(' xmlns:xlink="http://www.w3.org/1999/xlink"', "")

    def put(self, x, y, w, h=None):
        """In a box at x, y, as wide as w; as high as h, or in proportion."""
        x0, y0, x1, y1 = self.box
        sx = w / (x1 - x0)
        sy = h / (y1 - y0) if h else sx
        return f'<g transform="matrix({sx:.5f} 0 0 {sy:.5f} {f(x - x0 * sx)} {f(y - y0 * sy)})">{self.svg}</g>'


def leaves(first, last):
    return lambda root: [e for e in root.iter() if e.tag in (NS + "path", NS + "rect")][first:last]


def named(name, first=0):
    return lambda root: list(next(e for e in root.iter() if e.get("id") == name))[first:]


INK = '<g fill="none" stroke="#000" stroke-width=".39">{}</g>'
CASTLE = Part("ES-CM", leaves(2, 22), (76, 123, 299, 377), [("#cab313", "#fcdd09")])
# flags/ES.svg is not in the font (it has the original BabelStone flag of Spain); it is kept for these parts
CROWN = Part("ES", named("crown_crest"), (195, 156, 305, 226), around=INK)  # the closed royal one
OPEN = Part("ES-EX", leaves(3, 31), (186, 134, 317, 196))
LION = [("#db4446", RED), ("#c8b100", GOLD)]  # tongue and claws, crown
PURPLE = Part("ES", named("Leon", 1), (256, 229, 295, 279), [("#ed72aa", "#732c68"), *LION], INK)
SCARLET = Part("ES", named("Leon", 1), (256, 229, 295, 279), [("#ed72aa", RED), *LION, ('stroke="#000"', "")], INK.replace("#000", "none"))  # small, without lines
PILLAR = Part("ES", named("pillar_left"), (160, 227, 191, 343), [("#005bbf", SILVER), ("#ccc", SILVER)], INK)
TOWER = "M-9 0V-13L-7 -17V-27H-9V-32H-6V-29.500H-4V-32H-1V-29.500H1V-32H4V-29.500H6V-32H9V-27H7V-17L9 -13V0z"
FLEUR = ("M0 -10C2.500 -7 3 -5 1.300 -1.500C3 -5 8 -5.500 7.500 -1C7 1 5 .8 4.800 -.6C4 -1 2.500 0 2 2H3.500V3.500H2C2.500 5 3.500 6 3 7"
         "C1.500 6.500 1 7.500 0 9C-1 7.500 -1.500 6.500 -3 7C-3.500 6 -2.500 5 -2 3.500H-3.500V2H-2C-2.500 0 -4 -1 -4.800 -.6"
         "C-5 .8 -7 1 -7.500 -1C-8 -5.500 -3 -5 -1.300 -1.500C-3 -5 -2.500 -7 0 -10z")


def castle(x, y, scale):
    """A small castle with three towers, around x, y."""
    walls = ("M-9 9.500V-1H-8V-4H-9V-8H-7.500V-6.800H-6.300V-8H-5V-4H-4V-6H-4.500V-10.500H-2.600V-9.200H-1V-10.500H1V-9.200H2.600V-10.500H4.500V-6H4V-4H5"
             "V-8H6.300V-6.800H7.500V-8H9V-4H8V-1H9V9.500z")
    holes = "M-2.200 9.500V5.500A2.200 2.500 0 0 1 2.200 5.500V9.500zM-1 -2.500V-5A1 1 0 0 1 1 -5V-2.500zM-6.800 2V-.5A.8 .8 0 0 1 -5.200 -.5V2zM5.200 2V-.5A.8 .8 0 0 1 6.800 -.5V2z"
    return group(path(walls, "#fcdd09", width=.8) + path(holes, "#0f47af", width=.4), x, y, scale)


def tower(x, y, scale, fill=GOLD, width=.7):
    """A small tower that stands at x, y."""
    return group(path(TOWER, fill, width=width) + path("M-2.500 0V-5A2.500 2.500 0 0 1 2.500 -5V0z", BLUE, width=width)
                 + path("M-1.200 -19V-22.500A1.200 1.200 0 0 1 1.200 -22.500V-19z", BLUE, width=width * .7)
                 + path("M-9 -13H9M-7 -17H7M-7 -27H7M-8.500 -9H8.500M-9 -5H-2.500M2.500 -5H9", width=width * .7), x, y, scale)


def curved_text(text, centre, radius, start, end, size, fill, bold=True):
    """Letters along an arc, from the angle start to end, clockwise from the left. As shapes, from Noto Sans or Serif."""
    out, done = "", 0
    widths = [breadth(c) for c in text]
    for char, wide in zip(text, widths):
        angle = math.radians(start + (end - start) * (done + wide / 2) / sum(widths))
        done += wide
        out += letters(char, 0, 0, size, fill,
                       f"translate({f(centre[0] - radius * math.cos(angle))} {f(centre[1] - radius * math.sin(angle))}) "
                       f"rotate({f(math.degrees(angle) - 90)})")
    return out


def breadth(char):
    letters("", 0, 0, 1, "")
    return FONT.getGlyphSet()[FONT.getBestCmap()[ord(char)]].width


def letters(text, x, y, size, fill, transform="", width=None):
    """Text as shapes, centred at x, on the line y."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    global FONT
    if "FONT" not in globals():
        FONT = TTFont(FLAGS.parent / "source/noto/NotoSans-Bold.ttf")
    glyphs, cmap, scale = FONT.getGlyphSet(), FONT.getBestCmap(), size / FONT["head"].unitsPerEm
    whole = sum(glyphs[cmap[ord(c)]].width for c in text) * scale
    narrow = width / whole if width and whole else 1
    pen, at = SVGPathPen(glyphs, ntos=lambda v: f(v)), x - whole * narrow / 2
    for c in text:
        glyph = glyphs[cmap[ord(c)]]
        glyph.draw(TransformPen(pen, (scale * narrow, 0, 0, -scale, at, y)))
        at += glyph.width * scale * narrow
    return f'<path d="{pen.getCommands()}" fill="{fill}"' + (f' transform="{transform}"' if transform else "") + "/>"


def castile_and_leon():
    """Quartered, the castle of Castile on red and the purple lion of León on white. 76:99."""
    w, h = 650, 499
    out = rect(0, 0, w, h, "#fff") + rect(0, 0, w / 2, h / 2, "#da121a") + rect(w / 2, h / 2, w / 2, h / 2, "#da121a")
    for x, y in ((0, 0), (w / 2, h / 2)):
        out += CASTLE.put(x + 80, y + 31, 165, 188)
    for x, y in ((w / 2, 0), (0, h / 2)):
        out += PURPLE.put(x + 88, y + 31, 147, 188)
    return w, h, out


def madeira():
    """Blue, gold and blue upright, with the red cross of the Order of Christ, which has a white one inside."""
    out = rect(0, 0, 750, 500, "#095ba6") + rect(250, 0, 250, 500, "#ffe100")
    a, b, c, d = 88, 62, 21, 48  # length of an arm, where it starts to widen, half its width, half the width of its end
    arm = [(-c, -b), (-d, -a), (d, -a), (c, -b)]
    points = []
    for k in range(4):
        cos, sin = (1, 0, -1, 0)[k], (0, 1, 0, -1)[k]
        inner = [(-c, -c), *arm]
        points += [(x * cos - y * sin, x * sin + y * cos) for x, y in inner]
    out += path("M" + "L".join(f"{f(375 + x)} {f(250 + y)}" for x, y in points) + "z", "#f00", width=0)
    out += rect(375 - 7, 250 - 66, 14, 132, "#fff") + rect(375 - 66, 250 - 7, 132, 14, "#fff")
    return 750, 500, out


def ceuta():
    """The black and white of Lisbon in eight, with the arms of Portugal under a coronet."""
    out = rect(0, 0, 750, 500, "#fff")
    for a, b in (((0, 0), (375, 0)), ((750, 0), (750, 250)), ((750, 500), (375, 500)), ((0, 500), (0, 250))):
        out += path(f"M375 250L{a[0]} {a[1]}L{b[0]} {b[1]}z", "#000", width=0)
    x, y, w, h = 306, 208, 138, 166
    out += path(shield(x, y, w, h), RED, width=1.4) + path(shield(x + 24, y + 28, w - 48, h - 56), "#fff", width=.7)
    for cx, cy in ((12, 29), (126, 29), (12, 92), (126, 92), (25, 143), (113, 143), (69, 163)):
        out += castle(x + cx, y + cy - 11, .95)
    shape = "M-11.500 -13.500H11.500V1.500A11.500 12 0 0 1 -11.500 1.500z"
    for dx, dy in ((0, 0), (0, -35), (0, 35), (-29.500, 0), (29.500, 0)):
        dots = "".join(circle(a, b, 2.3, "#fff") for a, b in ((-5.5, -7), (5.5, -7), (0, -.5), (-5.5, 6), (5.5, 6)))
        out += group(path(shape, "#0047ab", width=.6) + dots, x + 69 + dx, y + 85 + dy, .95)
    return 750, 500, out + OPEN.put(x - 20, y - 78, w + 40, 80)


def rioja():
    """Red, white, green and gold, with the cross of Saint James on Mount Laturce and the castle on its bridge."""
    out = "".join(rect(0, i * 125, 750, 125, c) for i, c in enumerate(("#db291d", "#fff", "#68bc29", "#ffc82e")))
    x, y = 309, 217
    outer = "M{x} {y}h{w}v{s}q0 {r} -{r} {r}h-{k}q-{t} 0 -{t} {p}q0 -{p} -{t} -{p}h-{k}q-{r} 0 -{r} -{r}z"
    big = outer.format(x=x, y=y, w=132, s=112, r=36, k=20, t=10, p=12)
    small = outer.format(x=x + 22, y=y + 22, w=88, s=80, r=24, k=14, t=6, p=7)
    out += path(big, BLUE, width=1.4)
    out += f'<clipPath id="a"><path d="{small}"/></clipPath><g clip-path="url(#a)">'
    out += rect(x + 22, y + 22, 44, 120, GOLD) + rect(x + 66, y + 22, 44, 120, RED)
    out += path(f"M{x + 20} {y + 103}L{x + 34} {y + 86}L{x + 44} {y + 81}L{x + 56} {y + 91}L{x + 66} {y + 96}V{y + 140}H{x + 20}z", GREEN, width=.8)
    # the cross of Saint James: a sword with flowered ends
    cross = ("M0 -29C3 -27 3 -24 1.500 -22V-17H8C9 -20 12 -19 13 -16C12 -13 9 -12 8 -14H1.500V-7H3.500L0 28L-3.500 -7H-1.500V-14H-8"
             "C-9 -12 -12 -13 -13 -16C-12 -19 -9 -20 -8 -17H-1.500V-22C-3 -24 -3 -27 0 -29z")
    out += group(path(cross, RED, width=.8), x + 44, y + 54, 1)
    for sx in (31, 57):  # scallop shells
        shell = "M0 6L-3 5L-7 -1C-6 -5 -3 -7 0 -7C3 -7 6 -5 7 -1L3 5z"
        out += group(path(shell, SILVER, RED, .9) + path("M0 6V-7M0 6L-4 -5M0 6L4 -5", line=RED, width=.6), x + sx, y + 73)
    out += waves(x + 66, y + 102, 44, 40, 8, (SILVER, "#0071bc"), 2)
    out += path(f"M{x + 66} {y + 84}L{x + 88} {y + 73}L{x + 110} {y + 84}V{y + 103}H{x + 104}A8 9 0 0 0 {x + 88 + 1} {y + 103}h-2"
                f"A8 9 0 0 0 {x + 72} {y + 103}H{x + 66}z", GOLD, width=.8)
    out += path(f"M{x + 66} {y + 90}L{x + 88} {y + 79}L{x + 110} {y + 90}M{x + 88} {y + 79}V{y + 103}M{x + 74} {y + 86}V{y + 94}M{x + 102} {y + 86}V{y + 94}", width=.6)
    out += CASTLE.put(x + 73, y + 32, 30, 43) + "</g>" + path(small, width=.8)
    out += path(f"M{x + 66} {y + 22}V{y + 130}", width=.6)
    for fx, fy in ((11, 13), (121, 13), (66, 138)):
        out += group(path(FLEUR, GOLD, width=.7), x + fx, y + fy, .8 if fx != 66 else .65)
    return 750, 500, out + CROWN.put(x - 6, y - 92, 144, 93)


def aragon():
    """Four red bars on gold, and the arms of the four quarters under an open royal crown."""
    out = rect(0, 0, 750, 500, "#fcdd09") + "".join(rect(0, (2 * i + 1) * 500 / 9, 750, 500 / 9, "#da121a") for i in range(4))
    x, y, w, h = 166, 192, 150, 196
    full = shield(x, y, w, h)
    out += f'<clipPath id="a"><path d="{full}"/></clipPath><g clip-path="url(#a)">'
    out += rect(x, y, 75, 84, GOLD) + rect(x + 75, y, 75, 84, BLUE) + rect(x, y + 84, 75, 112, SILVER) + rect(x + 75, y + 84, 75, 112, GOLD)
    out += "".join(rect(x + 75 + (2 * i + 1) * 75 / 9, y + 84, 75 / 9, 112, RED) for i in range(4))
    # the oak of Sobrarbe with its roots, and a red cross on it
    trunk = ("M-4 -4C-3 10 -4 18 -8 22L-17 27L-9 26L-13 31L-5 27L-6 32L-1 28L1 33L3 28L8 32L7 27L15 30L10 25L18 26L8 21C4 17 3 8 4 -4z")
    tree = path(trunk, "#7d4a22", width=.8)
    crown = [(-20, -4, 9), (20, -4, 9), (-9, 2, 9), (9, 2, 9), (-12, -13, 10), (12, -13, 10), (0, -8, 13)]
    tree += "".join(circle(a, b, r + .8, "#063") for a, b, r in crown) + "".join(circle(a, b, r, GREEN) for a, b, r in crown)
    tree += "".join(path(f"M{a} {b}q2.500 -4 5 0q2.500 -3 5 0", line="#063", width=1.1) for a, b in
                    ((-22, -4), (-9, -10), (4, -14), (12, -3), (-4, 1), (-14, -16), (8, -8)))
    out += group(tree + path("M-2 -34h4v7h7v4h-7v14h-4v-14h-7v-4h7z", RED, width=.8), x + 37.500, y + 45, 1)
    # the cross of Íñigo Arista, with a point at its foot
    out += group(path("M-3 -4L-8 -16Q0 -13 8 -16L3 -4L13 -9Q10 0 13 9L3 4L2 18L0 28L-2 18L-3 4L-13 9Q-10 0 -13 -9z", SILVER, width=.8), x + 94, y + 28)
    # Saint George's cross between four heads
    out += rect(x + 33, y + 84, 9, 112, RED) + rect(x, y + 123, 75, 9, RED)
    head = ("M-9 11C-7 8 -7 6 -9 4C-12 -4 -8 -12 1 -12C8 -12 11 -8 10.500 -3L13 2L10.500 3L11 6L9 7L9.500 9C8 11 5 11 3 10L3 13z")
    band = "M-10.500 -3L-10 -7L10 -7.500L11 -3.500z"
    ties = "M-10 -6L-15 -2L-13.500 1L-16 6L-11 2L-9.500 -3z"
    man = path(head, "#1b1b1b", width=.5) + path(ties, "#fff", width=.7) + path(band, "#fff", width=.7) + circle(6, 0, 1.1, "#fff")
    for hx, hy in ((17, 104), (59, 104), (19, 149), (58, 149)):
        out += group(man, x + hx, y + hy, .98)
    out += "</g>" + path(f"M{x + 75} {y}V{y + h}M{x} {y + 84}H{x + w}", width=.8) + path(full, width=1.4)
    return 750, 500, out + OPEN.put(x - 17, y - 81, w + 34, 83)


def cantabria():
    """White over red; the ship that breaks the chain of the tower of Seville, two martyrs, and a Cantabrian stele."""
    out = rect(0, 0, 750, 250, "#fff") + rect(0, 250, 750, 250, "#da121a")
    x, y, w, h = 309, 217, 132, 162
    full = shield(x, y, w, h)
    out += f'<clipPath id="a"><path d="{full}"/></clipPath><g clip-path="url(#a)">'
    out += rect(x, y, w, 84, BLUE) + rect(x, y + 82, w, 90, RED)
    out += tower(x + 101, y + 65, 1.45)
    wood, sail = "#c8672a", SILVER
    ship = path("M-1.500 -44H1.500V0H-1.500z", wood, width=.7) + path("M1.500 -44L12 -41L9 -39L12 -36L1.500 -37z", sail, width=.6)
    ship += path("M-13 -30H13Q9 -18 12 -5Q0 -9 -11 -2Q-17 -16 -13 -30z", sail, width=.8) + rect(-14, -31.5, 28, 2.2, wood, .6)
    ship += path("M-29 -13L-26 -14Q-24 -5 -19 -3Q2 3 13 -1V-13H24V-3Q28 -8 27 -15L30 -15Q31 0 25 6H-21Q-28 0 -29 -13z", wood, width=.8)
    ship += path("M-25 -3Q0 6 28 -3M-23 2Q0 9 26 2", width=.6)
    out += group(ship, x + 42, y + 58, .98)
    out += waves(x, y + 63, w, 20, 5, (SILVER, "#0a5fe0"), 4) + rect(x, y + 83, w, 90, RED) + path(f"M{x} {y + 83}h{w}", width=.8)
    chain = "".join(group(path("M-3.400 0A3.400 2 0 1 1 3.400 0A3.400 2 0 1 1 -3.400 0z", line="#111", width=1.5), a, b, 1) for a, b in
                    ((3, 62), (8, 66), (13, 70), (18, 74), (86, 63), (81, 67), (76, 71)))
    out += group(chain, x, y)
    for hx in (17, 71):  # Saints Emeterius and Celedonius
        out += group(circle(0, 0, 8.3, "#f7e9a0", .8) + path("M-5 -2C-5 -7 5 -7 5 -2C5.500 3 4 8 0 9C-4 8 -5.500 3 -5 -2z", "#d99058", width=.6)
                     + path("M-5.200 0C-6 -9 6 -9 5.200 0L4 -3Q0 -5 -4 -3zM-4.500 3Q0 1.500 4.500 3Q4 9 0 10.500Q-4 9 -4.500 3z", "#3a1d0c", width=0)
                     + circle(-2, .2, .7, "#000") + circle(2, .2, .7, "#000"), x + hx, y + 14)
    cx, cy = x + 66, y + 121
    out += circle(cx, cy, 34, SILVER, 1)
    teeth = "M" + "L".join(f"{f(cx + r * math.cos(k * math.pi / 24))} {f(cy + r * math.sin(k * math.pi / 24))}" for k in range(48) for r in [33.5 if k % 2 else 27.5]) + "z"
    out += path(teeth, width=.9) + "".join(circle(cx, cy, r, "none", .9) for r in (26.5, 21, 3.5))
    for k in range(4):
        out += f'<g transform="translate({f(cx)} {f(cy)}) rotate({90 * k})">' + path("M-11 -15.500Q0 -5 11 -15.500M-7.500 -17Q0 -9.500 7.500 -17z", width=1) + "</g>"
    out += "</g>" + path(full, width=1.8)
    return 750, 500, out + CROWN.put(x - 5, y - 92, w + 10, 93)


def melilla():
    """The arms of the dukes of Medina Sidonia on light blue."""
    out = rect(0, 0, 750, 500, "#0071bc")
    x, y, w, h = 308, 222, 134, 162
    full, inner = shield(x, y, w, h), shield(x + 23, y + 27, w - 46, h - 54)
    for side in (-1, 1):  # the pillars of Hercules
        px = 375 + side * 91
        out += rect(px - 10.5, y + 12, 21, 126, SILVER, .9)
        out += "".join(rect(px - b, y + a, 2 * b, c, SILVER, .9) for a, b, c in ((0, 12.5, 7), (7, 10, 6), (134, 12, 5), (139, 14.500, 5)))
        band = "M-18 14Q0 -2 24 8V-7Q0 -17 -22 0zM-14 13Q-6 24 16 22L20 32Q-6 34 -18 50L-22 66L-13 54Q0 42 20 40V26Q-2 24 -8 12z"
        out += f'<g transform="matrix({-side} 0 0 1 {px} {y + 45})">' + path(band, "#fff", width=.9) + "</g>"
        out += letters("NON PLVS" if side < 0 else "VLTRA", px - side * 3, y + 47, 9.5, "#000", f"rotate({side * 12} {px} {y + 45})", 37 if side < 0 else 32)
    # the border of castles and lions
    out += f'<clipPath id="a"><path d="{full}"/></clipPath><g clip-path="url(#a)">' + rect(x, y, w, h, SILVER)
    cells = [(0, 0, 23, 27, 1), (23, 0, 31, 27, 0), (54, 0, 26, 27, 1), (80, 0, 31, 27, 0), (111, 0, 23, 27, 1)]
    for side in (0, 111):
        cells += [(side, 27, 23, 21, 0), (side, 48, 23, 22, 1), (side, 70, 23, 21, 0), (side, 91, 23, 26, 1)]
    for a, b, c, d, red in cells:
        out += rect(x + a, y + b, c, d, RED if red else SILVER, .7)
        out += castle(x + a + c / 2, y + b + d / 2 + .5, .92) if red else SCARLET.put(x + a + c / 2 - 7.5, y + b + d / 2 - 9.5, 15)
    cx, cy = x + 67, y + 95
    fan = lambda t, r: f"{f(cx + r * math.cos(math.radians(t)))} {f(cy + r * math.sin(math.radians(t)))}"
    pieces = [(18, 46, 0), (46, 74, 1), (74, 106, 0), (106, 134, 1), (134, 162, 0)]
    for t0, t1, red in pieces:
        out += path(f"M{cx} {cy}L{fan(t0, 110)}L{fan(t1, 110)}z", RED if red else SILVER, width=.7)
        t = math.radians((t0 + t1) / 2)
        a, b = cx + 55 * math.cos(t), cy + 55 * math.sin(t)
        turn = f'<g transform="rotate({f((t0 + t1) / 2 - 90)} {f(a)} {f(b)})">'
        out += turn + (castle(a, b, .85) if red else SCARLET.put(a - 7, b - 9, 14)) + "</g>"
    out += "</g>" + path(inner, BLUE, width=.9)
    # two cauldrons full of serpents
    for k in range(2):
        kx, ky = x + 67, y + 60 + 48 * k
        pot = path("M-17 -6A17 15 0 0 1 17 -6", line=GOLD, width=2.4)
        for a, d, s in ((-13, -14, 1), (-6, -13, 1), (1, -14, 1), (6, -13, -1), (13, -14, -1), (-19, -5, 1), (19, -5, -1)):
            pot += path(f"M{a * .6} 0Q{a} -8 {a + s * 0} {d}q{-3 * s} -5 {-7 * s} -1", line="#045c30", width=3.6)
            pot += path(f"M{a * .6} 0Q{a} -8 {a + s * 0} {d}q{-3 * s} -5 {-7 * s} -1", line="#1fa35c", width=2.2)
        bowl = "M-22 -2H22Q20 17 0 18Q-20 17 -22 -2z"
        pot += path(bowl, GOLD, width=1)
        for a, b, c, d in ((-14, -2, 7, 5), (0, -2, 7, 5), (14, -2, 7, 5), (-21, 3, 7, 5), (-7, 3, 7, 5), (7, 3, 7, 5), (-14, 8, 7, 5), (0, 8, 7, 5), (-7, 13, 7, 4.300), (7, 13, 4, 3)):
            pot += rect(a, b, c, d, RED)
        out += group(pot + path(bowl, width=1), kx, ky, 1)
    out += path(full, width=1.4)
    # the crown, and the tower with Guzmán el Bueno, who throws his dagger
    out += path(f"M{x + 48} {y - 25}L{x + 51} {y - 76}H{x + 45}V{y - 90}H{x + 52}V{y - 86}H{x + 58}V{y - 90}H{x + 64}V{y - 86}H{x + 70}V{y - 90}H{x + 76}V{y - 86}H{x + 82}V{y - 90}H{x + 89}V{y - 76}H{x + 83}L{x + 86} {y - 25}z", GOLD, width=1)
    man = path("M-10 0Q-11 -12 -5 -15H5Q11 -12 10 0z", "#c1121f", width=.7) + path("M-4 0V-14H4V0z", SILVER, width=.6)
    man += path("M-6 -14L-15 -19L-13 -22L-4 -16z", SILVER, width=.6) + path("M-15 -19L-19 -27L-16.500 -21z", "#ddd", width=.8)
    man += circle(0, -19, 5, "#e2a877", .6) + path("M-5 -18C-6 -27 6 -27 5 -18L4 -21Q0 -23 -4 -21zM-4 -17Q0 -16 4 -17Q3 -12 0 -11Q-3 -12 -4 -17z", "#2a160b", width=0)
    out += group(man, x + 67, y - 86, 1) + OPEN.put(x - 24, y - 72, w + 48, 73)
    # the ribbon above
    parts = [("PRAEFERE", -86, -82, -24), ("PATRIAM", -45, -101, -14), ("PARENTEM", 45, -101, 14), ("DECET", 86, -82, 24), ("LIBERIS", 0, -122, 0)]
    for a in (-1, 1):
        out += f'<g transform="matrix({a} 0 0 1 {x + 67} {y})">' + path("M94 -66L122 -50L117 -68L108 -84z", "#ddd", width=.9) + "</g>"
    for word, a, b, turn in parts:
        out += f'<g transform="translate({x + 67 + a} {y + b}) rotate({turn})">' + path("M-22 -6Q0 -10 22 -6V8Q0 4 -22 8z", "#fff", width=.9) \
            + letters(word, 0, 3.8, 9, "#000", width=min(37, 7 * len(word))) + "</g>"
    # the dragon below
    dragon = ("M-62 14C-60 6 -56 -2 -46 -8L-34 -14L-37 -5L-28 -3L-38 3C-30 6 -30 14 -22 13C-10 8 6 18 22 14C36 12 40 4 38 -6C36 -16 48 -18 49 -9"
              "C50 -2 44 0 43 -5L46 6C56 8 62 4 66 0L64 -7L75 1L68 9L66 5C60 12 50 14 44 12C38 22 28 28 14 30L10 36L4 31C-6 34 -16 32 -24 30L-32 36L-34 29"
              "C-42 28 -48 22 -48 14L-54 11z")
    return 750, 500, out + group(path(dragon, "#0b9152", "#03482a", 1.2) + circle(-46, -2, 1.5, "#fff", .5), x + 68, y + h - 2, 1)


def andalusia():
    """Green, white and green, with Hercules between two lions, under the arch of his pillars."""
    green, gold, tan, orange = "#006633", "#f5d130", "#fbdcae", "#f7a51b"
    out = rect(0, 0, 750, 500, "#fff") + rect(0, 0, 750, 500 / 3, green) + rect(0, 1000 / 3, 750, 500 / 3, green)
    art = ""
    arch = lambda r: f"M{f(372 - r)} 197A{r} {r} 0 0 1 {f(372 + r)} 197"
    ring = lambda a, b: arch(a) + f"H{f(372 + b)}A{b} {b} 0 0 0 {f(372 - b)} 197z"
    art += path(ring(152, 96), green, width=1.6) + path(ring(133, 113), "#fff", width=.8)
    art += path(arch(96) + "z", "#fff", width=0) + path(arch(96), width=1.6)
    art += curved_text("DOMINATOR HERCVLES FVNDATOR", (372, 197), 115, 1, 179, 21, "#8a6500")
    for px in (252, 494):  # pillars
        art += rect(px - 25, 232, 50, 262, "#e8e8ec", 1.6) + rect(px - 14, 234, 7, 258, "#fff") + rect(px + 10, 234, 14, 258, "#c5c5ce")
        art += path(f"M{px - 34} 198H{px + 34}V210H{px - 34}z", gold, width=1.6)
        for s in (-1, 1):
            art += circle(px + s * 28, 221, 14, gold, 1.6) + circle(px + s * 28, 221, 6.5, "none", 1.6)
        art += path(f"M{px - 16} 210H{px + 16}V232H{px - 16}z", gold, width=1.6)
    # the plinth, in the colours of the flag
    art += path("M222 496Q214 486 232 484H512Q530 486 526 500L520 520V580L532 596Q532 612 514 612H232Q212 612 214 594L226 578V520z", gold, width=2)
    art += path("M250 498H494L516 526V580L496 602H250L232 580V526z", green, width=1.2) + rect(232.6, 539, 282.8, 29, "#fff")
    art += letters("ANDALVCÍA POR SÍ", 373, 533, 28, gold, width=224) + letters("PARA ESPAÑA", 373, 563, 27, "#8a6500", width=168)
    art += letters("Y LA HVMANIDAD", 373, 595, 27, gold, width=224)
    # the lion on the right, sitting
    line = "#4a2600"
    lion = path("M400 470C392 420 396 380 420 345L486 345C494 370 490 392 486 402L512 378L516 392L478 430C468 440 462 446 466 462L470 474H440L424 440L420 474z", orange, line, 3)
    mane = lambda cx, cy, r, n: "M" + "L".join(f"{f(cx + q * math.cos(k * math.pi / n))} {f(cy + q * 1.12 * math.sin(k * math.pi / n))}" for k in range(2 * n) for q in [r if k % 2 else r * .84]) + "z"

    def face(cx, cy, r):
        s = r / 40
        inside = path("M-20 -14C-14 -28 14 -28 20 -14C24 2 14 10 12 20C8 30 -8 30 -12 20C-14 10 -24 2 -20 -14z", orange, line, 2)
        inside += path("M-6 8H6L0 15zM-13 -7L-4 -4L-12 -2zM13 -7L4 -4L12 -2z", line, width=0) + path("M0 15V20M-9 20Q0 26 9 20", line=line, width=2)
        inside += circle(-24, -27, 7, orange, 2, line) + circle(24, -27, 7, orange, 2, line)
        return path(mane(cx, cy, r, 15), "#c87610", line, 2.4) + group(inside, cx, cy, s)
    lion += path(mane(446, 352, 44, 14), "#c87610", line, 2.4) + face(446, 322, 42)
    art += lion
    # Hercules
    art += path("M344 320C340 380 352 430 372 470L368 496H392L396 470C396 420 402 380 402 320z", tan, "#5b3a1a", 2.6)
    art += path("M376 390L378 470", line="#5b3a1a", width=2)
    art += path("M334 316L402 312L406 372L392 388L384 372L374 424L366 384L350 392L344 366L334 362z", "#d95b13", "#5b2a0a", 2.6)
    art += path("M338 246C330 262 340 290 338 318Q370 330 402 314C402 290 410 262 398 246Q368 236 338 246z", tan, "#5b3a1a", 2.6)
    art += path("M336 250C324 268 326 300 318 330L292 378L300 384L330 340C338 316 342 290 346 268zM398 248C414 262 418 290 420 306L446 296L448 306L414 326C404 312 398 290 394 270z", tan, "#5b3a1a", 2.4)
    art += path("M348 276Q368 284 390 276M368 262V318M356 296H380", line="#5b3a1a", width=1.6)
    art += path("M330 244Q366 226 404 244L398 262Q384 258 376 268L366 278L358 266Q346 256 336 262z", "#d95b13", "#5b2a0a", 2.4)
    art += path("M352 206C350 226 358 238 368 240C378 238 384 226 382 206z", tan, "#5b3a1a", 2.4)
    art += path("M348 236C340 212 346 188 368 186C390 188 396 212 388 236L382 210Q368 200 354 210z", "#c87610", line, 2.4)
    art += path("M358 216h6M372 216h6M364 230h8", line="#5b3a1a", width=2)
    # the lion on the left, with its head low
    art += path("M236 480C230 460 246 440 238 420C230 396 256 382 290 382C322 378 350 398 356 430L372 484L426 484V496H340L320 470L276 462L262 474L278 480V492H246z", orange, line, 3)
    art += path("M240 410C226 430 230 460 246 470", line=line, width=5) + face(334, 462, 41)
    out += group(art, 226.56, 117.19, .3985)
    return 750, 500, out


DRAWN = {"ES-AN": andalusia, "ES-AR": aragon, "ES-CB": cantabria, "ES-CE": ceuta, "ES-CL": castile_and_leon, "ES-ML": melilla,
         "ES-RI": rioja, "PT-30": madeira}


def main():
    for code, draw in DRAWN.items():
        width, height, content = draw()
        (FLAGS / f"{code}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}">{content}</svg>\n', "utf-8")
        print(code, len(content))


if __name__ == "__main__":
    main()
