#!/usr/bin/env python3
"""The old flags of the timeline of the map: regions/XH-*.svg.

Those of Europe are plain shapes, as their descriptions give them; the lilies of France are the public-domain figure
that the flags of its provinces use, and the shield of Savoy is a white cross on red under our crown.

XH-A, XH-B and XH-C are the flags of the kings of Portugal; XH-E the Empire of Brazil, XH-M Mozambique from 1975 to
1983, XH-V Cape Verde from 1975 to 1992. The last three are drawn from their descriptions. The book, the hoe and the
rifle of Mozambique, and the black star of Cape Verde, are those of today's flags of Mozambique and Guinea-Bissau in
dist/FlagsRevamp.ttf.

The shield and the armillary sphere are those of today's flag, source/PT-arms.svg, which is in the public domain; the crown is
ours. The kings changed the shape of the shield and of the crown over the years, which these do not follow.
"""
import math
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from shapely.geometry import LineString, box
from shapely.ops import unary_union
import uharfbuzz as hb

from charges import branch, castle, cob, cross_of_christ, shell, star
from draw_flags import circle, group, path, rect
from draw_france import figure
from draw_lands import imperial_crown
from parishes_11 import closed_crown

ROOT = Path(__file__).resolve().parent
BLUE, WHITE = "#0050a0", "#ffffff"


def arms_of_today():
    """(the armillary sphere, the shield): the two groups of source/PT-arms.svg after its fields, about 240, 205."""
    text = (ROOT / "source/PT-arms.svg").read_text("utf-8")
    body = text[text.index("<g"):text.rindex("</svg>")]
    second = [m.start() for m in re.finditer(r"<g[ >]", body)]
    depth = 0
    for m in re.finditer(r"<g[ >]|<g>|</g>", body):
        depth += -1 if m[0] == "</g>" else 1
        if depth == 0:
            return body[:m.end()], body[m.end():].strip()
    raise ValueError(second)


def flag(field, sphere):
    globe, shield = arms_of_today()
    # with the sphere, the arms stand in the middle as they are; alone, the shield is drawn larger
    if sphere:
        emblem = group(globe + shield, 450 - 240 * 1.35, 340 - 200 * 1.35, 1.35)
        crown = group(closed_crown(), 450, 176, 4.4)
    else:
        emblem = group(shield, 450 - 240 * 2.4, 392 - 206 * 2.4, 2.4)
        crown = group(closed_crown(), 450, 178, 6)
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="600" viewBox="0 0 900 600">'
            f"{field}{emblem}{crown}</svg>\n")


def of_font(code, layers, x, y, size, about):
    """Some layers of a flag of the font, its point `about` (in the units of the font) put at x, y."""
    font = TTFont(ROOT / "dist/FlagsRevamp.ttf")
    shaper = hb.Font(hb.Face(hb.Blob.from_file_path(str(ROOT / "dist/FlagsRevamp.ttf"))))
    buffer = hb.Buffer()
    buffer.add_str("".join(chr(0x1F1E6 + ord(c) - 65) for c in code))
    buffer.guess_segment_properties()
    hb.shape(shaper, buffer)
    name = font.getGlyphOrder()[buffer.glyph_infos[0].codepoint]
    colr, palette, glyphs, out = font["COLR"].table, font["CPAL"].palettes[0], font.getGlyphSet(), ""
    record, = [r for r in colr.BaseGlyphRecordArray.BaseGlyphRecord if r.BaseGlyph == name]
    for i in layers:
        layer = colr.LayerRecordArray.LayerRecord[record.FirstLayerIndex + i]
        pen, colour = SVGPathPen(glyphs), palette[layer.PaletteIndex]
        glyphs[layer.LayerGlyph].draw(pen)
        out += path(pen.getCommands(), f"#{colour.red:02x}{colour.green:02x}{colour.blue:02x}", width=0)
    return group(group(out, -about[0], about[1], 1, -1), x, y, size)  # a font has y upwards


def mozambique():
    """Four stripes from the upper hoist, white between them; a white cogwheel with a red star under book, hoe and rifle."""
    # the white is the field showing between the stripes: drawn as lines of its own, the map weaves it into broad bands
    stripes = (("#007168", "900 0L900 180"), ("#d21034", "900 200L900 508"), ("#000000", "900 532L900 600L482 600"), ("#fce100", "456 600L0 600"))
    out = rect(0, 0, 900, 600, WHITE) + "".join(path(f"M0 0L{ends}z", colour, width=0) for colour, ends in stripes)
    teeth = "".join(group(path("M-15 -128h30l6 26h-42z", WHITE, width=0), 200, 185, 1, more="").replace('scale(1.00000 1.00000)', f'rotate({i * 22.5})') for i in range(16))
    out += teeth + circle(200, 185, 108, WHITE) + circle(200, 185, 78, "#007168") + group(star(5, "#d21034", 74), 200, 185, 1)
    return out + of_font("MZ", range(6, 12), 200, 205, .245, (492, 800))


def cape_verde():
    """Yellow over green, a red hoist with the black star over two stalks of maize and a shell."""
    out = rect(0, 0, 900, 300, "#fcd116") + rect(0, 300, 900, 300, "#009e49") + rect(0, 0, 300, 600, "#ce1126")
    for s in (-1, 1):
        stalk = [(150 + s * 25, 420), (150 + s * 95, 370), (150 + s * 108, 290), (150 + s * 80, 215)]
        out += branch(stalk, "#fcd116", "#fcd116", kind="olive", step=22, long=30, seed=2)
        out += group(cob("#fcd116", "#009e49"), 150 + s * 100, 300, 2.2)
    out += of_font("GW", range(3, 13), 150, 260, .33, (700, 830))
    return out + group(shell("#fcd116"), 150, 430, 1.7)


def brazil_empire():
    """Green, a gold rhombus, and the arms: sphere and cross on a green shield, a blue ring of stars, coffee and tobacco."""
    out = rect(0, 0, 900, 600, "#009c3b") + path("M450 34L862 300L450 566L38 300z", "#ffdf00", width=0)
    field, out = out, ""
    coffee = [(425, 452), (330, 420), (292, 340), (300, 250), (335, 205)]
    out += branch(coffee, "#1f7a2e", "#c8102e", stem="#5a3a10", step=20, long=34, seed=4)
    out += branch([(900 - x, y) for x, y in coffee], "#3f8f3a", "#e58fb0", stem="#5a3a10", step=22, long=40, seed=7)
    out += path("M345 215h210v105a105 105 0 0 1 -210 0z", "#009c3b", "#ffdf00", 7)
    globe, _ = arms_of_today()
    out += group(cross_of_christ(), 450, 318, 8.4) + group(globe, 450 - 240 * 1.02, 318 - 205 * 1.02, 1.02)
    out += circle(450, 318, 42, "none", 17, "#002776")
    out += "".join(group(star(5, WHITE, 6.5), 450 + 42 * math.sin(math.tau * i / 19), 318 - 42 * math.cos(math.tau * i / 19), 1) for i in range(19))
    return field + group(out + group(imperial_crown(), 450, 216, .82), -135, -87, 1.3)


def bands(*colours, down=False):
    """Stripes of one width, one above the other, or from left to right."""
    n = len(colours)
    return "".join(rect(i * 900 / n, 0, 900 / n, 600, c) if down else rect(0, i * 600 / n, 900, 600 / n, c) for i, c in enumerate(colours))


def cross(cx, cy, arm, wide, fill):
    return rect(cx - arm, cy - wide / 2, 2 * arm, wide, fill) + rect(cx - wide / 2, cy - arm, wide, 2 * arm, fill)


def burgundy():
    """The red ragged saltire of Burgundy on white: two knotty boughs."""
    out = rect(0, 0, 900, 600, WHITE)
    length, turn = math.hypot(900, 600), math.degrees(math.atan2(600, 900))
    stubs = "".join(path(f"M{x} {s * 20}l{26} {s * 34}h26l-8 {-s * 34}z", "#c8102e", width=0)
                    for s, first in ((-1, -380), (1, -330)) for x in range(first, 360, 100))
    bough = rect(-length / 2 + 40, -24, length - 80, 48, "#c8102e") + stubs
    return out + "".join(f'<g transform="translate(450 300) rotate({a:.2f})">{bough}</g>' for a in (turn, -turn))


def middle_ages():
    """{code: what is in the flag}, each as its description gives it."""
    red, blue, gold, white = "#c8102e", "#0050a0", "#ffd700", rect(0, 0, 900, 600, WHITE)
    lis = lambda x, y, high: figure("lis", x, y, high, [(gold, "#d4af37")])
    # Portugal: five blue shields with white roundels, the two at the sides lying with their points inwards
    dots = "".join(circle(x, y, 9, WHITE) for x, y in ((-22, -34), (22, -34), (0, -8), (-22, 18), (22, 18)))
    quina = path("M-46 -62H46V8Q46 50 0 70Q-46 50 -46 8z", blue, width=0) + dots
    five = lambda k: "".join(f'<g transform="translate({450 + x * k:.1f} {300 + y * k:.1f}) rotate({a}) scale({k})">{quina}</g>'
                             for x, y, a in ((0, 0, 0), (0, -176, 0), (0, 176, 0), (-176, 0, -90), (176, 0, 90)))
    tower = lambda x, y, k: group(castle(gold, blue, brick=False), x, y + 24 * k, k)
    border = rect(0, 0, 900, 600, red) + rect(105, 105, 690, 390, WHITE)
    border += "".join(tower(x, y, 1.55) for y in (52, 548) for x in (70, 260, 450, 640, 830)) + "".join(tower(x, y, 1.55) for x in (52, 848) for y in (217, 383))
    potent = lambda x, y, k: group(cross(0, 0, 100, 26, gold) + "".join(rect(a, b, w, h, gold) for a, b, w, h in ((-45, -113, 90, 26), (-45, 87, 90, 26), (-113, -45, 26, 90), (87, -45, 26, 90))), x, y, k)
    # the four letters, or fire-steels, look away from the cross
    letter = path("M-42 -78H20Q52 -78 52 -42Q52 -12 28 0Q56 12 56 42Q56 78 20 78H-42zM-14 -54V-14H10Q24 -18 24 -34Q24 -52 10 -54zM-14 12V54H12Q28 50 28 33Q28 15 12 12z", gold, width=0, more=' fill-rule="evenodd"')
    bees = "".join(f'<g transform="translate({450 + s * 225} {300 + t * 150}) scale({s} 1)">{letter}</g>' for s in (-1, 1) for t in (-1, 1))
    semy = "".join(lis(75 + 150 * i + 75 * (j % 2), 60 + 120 * j, 96) for j in range(5) for i in range(6 - j % 2))
    return {
        "XH-PTX": white + cross(450, 300, 450, 120, blue),
        "XH-PTV": white + five(1.0),
        "XH-PTW": border + five(.72),
        "XH-CAS": rect(0, 0, 900, 600, red) + group(castle(gold, blue), 450, 300 + 24 * 9, 9),
        "XH-FRS": rect(0, 0, 900, 600, "#1f4fa8") + semy,
        "XH-FRL": rect(0, 0, 900, 600, "#1f4fa8") + "".join(lis(x, y, 230) for x, y in ((270, 170), (630, 170), (450, 430))),
        "XH-KAL": rect(0, 0, 900, 600, "#ffd100") + rect(0, 240, 900, 120, red) + rect(280, 0, 120, 600, red),
        "XH-TEU": white + cross(450, 300, 450, 110, "#000000"),
        "XH-JER": white + potent(450, 300, 2) + "".join(cross(450 + 130 * s, 300 + 130 * t, 42, 20, gold) for s in (-1, 1) for t in (-1, 1)),
        "XH-BYZ": rect(0, 0, 900, 600, red) + cross(450, 300, 450, 80, gold) + bees,
        "XH-HUA": "".join(rect(0, 75 * i, 900, 75, red if i % 2 == 0 else WHITE) for i in range(8)),
        "XH-ABB": rect(0, 0, 900, 600, "#000000"),
    }


def europe():
    """{code: what is in the flag}."""
    red, blue = "#c8102e", "#012169"
    lilies = "".join(figure("lis", x, y, 130, [("#ffd700", "#d4af37")]) for x, y in ((450, 190), (330, 390), (570, 390)))
    union = (rect(0, 0, 900, 600, blue) + path("M0 0L900 600M900 0L0 600", line=WHITE, width=120)
             + cross(450, 300, 450, 200, WHITE) + cross(450, 300, 450, 120, red))
    savoy = (bands("#009246", WHITE, "#ce2b37", down=True) + path("M372 220h156v110q0 80 -78 110q-78 -30 -78 -110z", blue, width=0)
             + path("M386 234h128v96q0 66 -64 92q-64 -26 -64 -92z", red, width=0) + rect(386, 296, 128, 38, WHITE) + rect(431, 234, 38, 170, WHITE)
             + group(closed_crown(), 450, 196, 4.2))
    return {
        "XH-ESB": burgundy(),
        "XH-ESR": bands("#da121a", "#fcdd09", "#6e2c7b"),
        "XH-FRK": rect(0, 0, 900, 600, WHITE) + lilies,
        "XH-GBU": union,
        "XH-NLO": bands("#ff7f00", WHITE, "#21468b"),
        "XH-HAB": bands("#000000", "#ffd700"),
        "XH-DEK": bands("#000000", WHITE, "#dd0000"),
        "XH-ITK": savoy,
        "XH-RUB": bands("#000000", "#ffcc00", WHITE),
        "XH-YUK": bands("#0c4076", WHITE, "#de0000"),
        "XH-CHH": bands("#009e49", "#d52b1e", "#ffd700"),
        "XH-MTK": rect(0, 0, 900, 600, "#c8102e") + cross(450, 300, 450, 120, WHITE),
        "XH-BYW": bands(WHITE, "#d22730", WHITE),
        **middle_ages(),
    }


def crescent(cx, cy, r, inner, off, fill, turn=0):
    """A disc of radius r less one of radius `inner` whose middle is `off` to the right; then turned."""
    x = (off * off + r * r - inner * inner) / (2 * off)
    y = math.sqrt(r * r - x * x)
    body = path(f"M{x:.2f} {-y:.2f}A{r} {r} 0 1 0 {x:.2f} {y:.2f}A{inner} {inner} 0 {int(x > off)} 1 {x:.2f} {-y:.2f}z", fill, width=0)
    return f'<g transform="translate({cx} {cy}) rotate({turn})">{body}</g>'


def at(x, y, size, fill, turn=0):
    """A five-pointed star."""
    return f'<g transform="translate({x:.2f} {y:.2f}) rotate({turn:.2f})">{star(5, fill, size)}</g>'


# The stars of the United States, row by row; each number was the flag from 4 July after the last of its states had come
STARS = {15: (3, 2, 3, 2, 3, 2), 20: (5,) * 4, 24: (6,) * 4, 26: (7, 6, 6, 7), 30: (6,) * 5, 31: (7, 6, 5, 6, 7), 33: (7, 7, 5, 7, 7), 34: (7, 7, 6, 7, 7),
         36: (8, 6, 8, 6, 8), 37: (8, 7, 7, 7, 8), 38: (8, 7, 8, 7, 8), 44: (8, 7, 7, 7, 7, 8), 45: (8, 7, 8, 7, 8, 7), 46: (8, 7, 8, 8, 7, 8), 48: (8,) * 6}


def united_states(n):
    """Thirteen stripes, fifteen for a while, and the stars; the first thirteen in a ring."""
    red, blue, wide = "#b31942", "#0a3161", 1140
    stripes = 15 if n == 15 else 13
    high, deep = 600 / stripes, 8 if n == 15 else 7
    out = rect(0, 0, wide, 600, WHITE) + "".join(rect(0, 2 * i * high, wide, high, red) for i in range((stripes + 1) // 2))
    w, h = wide * .4, deep * high
    out += rect(0, 0, w, h, blue)
    if n == 13:
        return out + "".join(at(w / 2 + h * .36 * math.sin(math.tau * i / 13), h / 2 - h * .36 * math.cos(math.tau * i / 13), 19, WHITE) for i in range(13))
    rows, size = STARS[n], min(19, h / len(STARS[n]) * .42) if n != 15 else 24
    most = max(rows)
    for j, row in enumerate(rows):
        # a shorter row stands between the stars of its neighbours, or is spread out as far as they are
        step = w / (most + .25) if row in (most, most - 1) else w / (row + .25)
        out += "".join(at(w / 2 + (i - (row - 1) / 2) * step, h * (j + .5) / len(rows), size, WHITE) for i in range(row))
    return out


def germany_1935():
    """Red, a white disc, and on it the black hooked cross standing on its corner. Shown in the timeline only, for its own years."""
    hooks = ("x.xxx", "x.x..", "xxxxx", "..x.x", "xxx.x")
    shape = unary_union([box(60 * i - 150, 60 * j - 150, 60 * i - 90, 60 * j - 90) for j, row in enumerate(hooks) for i, c in enumerate(row) if c == "x"])
    assert shape.geom_type == "Polygon"
    outline = "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in list(shape.exterior.coords)[:-1]) + "z"
    cross_ = f'<g transform="translate(500 300) rotate(45)">{path(outline, "#000000", width=0)}</g>'
    return rect(0, 0, 1000, 600, "#dd0000") + circle(500, 300, 200, WHITE) + cross_


def east_germany():
    """Black, red and gold with a hammer and a pair of compasses in a ring of rye."""
    gold = "#ffce00"
    rye = "".join(f'<g transform="translate({500 + s * 128 * math.sin(a):.1f} {300 + 128 * math.cos(a):.1f}) rotate({-s * math.degrees(a) + s * 62:.1f})">'
                  + path("M0 -26Q13 0 0 26Q-13 0 0 -26z", gold, width=0) + "</g>"
                  for s in (-1, 1) for a in (math.radians(18 + 14.5 * i) for i in range(11)))
    hammer = path("M-9 -38h18v128h-18z", gold, width=0) + path("M-48 -74h84l16 18v20h-100z", gold, width=0)
    compasses = circle(0, -52, 13, gold) + path("M-8 -50L-62 74L-54 84L8 -44z", gold, width=0) + path("M8 -50L62 74L54 84L-8 -44z", gold, width=0)
    return (rect(0, 0, 1000, 200, "#000000") + rect(0, 200, 1000, 200, "#dd0000") + rect(0, 400, 1000, 200, gold) + circle(500, 300, 158, "#dd0000") + rye
            + group(hammer, 500, 296, .92) + group(compasses, 500, 306, .92)
            + path("M420 412Q500 452 580 412L586 434Q500 474 414 434z", "#000000", width=0) + path("M450 424Q500 445 550 424L553 434Q500 456 447 434z", "#dd0000", width=0))


def world():
    """{code: what is in the flag}, outside Europe."""
    red, blue, green, yellow, black = "#ce1126", "#012169", "#007a3d", "#fcd116", "#000000"
    union = (rect(0, 0, 900, 600, blue) + path("M0 0L900 600M900 0L0 600", line=WHITE, width=120) + path("M0 0L900 600M900 0L0 600", line="#c8102e", width=40)
             + cross(450, 300, 450, 200, WHITE) + cross(450, 300, 450, 120, "#c8102e"))
    free = "".join(rect(0, i * 600 / 7, 900, 600 / 7, WHITE if i % 2 == 0 else "#ff7900") for i in range(7)) + group(bands("#ae1c28", WHITE, "#21468b"), 0, 0, .43)
    transvaal = rect(225, 0, 675, 200, "#ae1c28") + rect(225, 200, 675, 200, WHITE) + rect(225, 400, 675, 200, "#21468b") + rect(0, 0, 225, 600, green)
    south_africa = (bands("#ff8200", WHITE, "#001f7e") + f'<g transform="translate(330 300) scale(-.2 .2) translate(0 -300)">{union}</g>'
                    + f'<g transform="translate(450 210) rotate(90) scale(.2)  translate(0 -300)">{free}</g>' + f'<g transform="translate(570 240) scale(.2)">{transvaal}</g>')
    ring = lambda n, r, size, fill, x, y: "".join(at(x + r * math.sin(math.tau * i / n), y - r * math.cos(math.tau * i / n), size, fill) for i in range(n))
    arc = "".join(at(450 + 150 * math.sin(a), 372 - 150 * math.cos(a), 24, WHITE, math.degrees(a)) for a in (math.radians(24 * i) for i in range(-3, 4)))
    rwb = bands(red, WHITE, black)
    three = "".join(crescent(x, y, 108, 90, 32, WHITE) + at(x + 42, y, 40, WHITE, 90) for x, y in ((230, 165), (230, 435), (560, 300)))
    kingdom = crescent(440, 300, 190, 152, 62, WHITE) + "".join(at(x, y, 42, WHITE, 90) for x, y in ((498, 215), (498, 385), (572, 300)))
    turkish = crescent(390, 300, 165, 132, 42, WHITE) + at(530, 300, 72, WHITE, -90)
    # Sudan under both: the British flag on the left, the Egyptian on the right, each cut to a square
    def saltire(wide, fill):  # cut with the square, since nothing in a font is cut at its edge
        arms = unary_union([LineString([(-450, y), (1050, 600 - y)]).buffer(wide / 2).intersection(box(0, 0, 600, 600)) for y in (-200, 800)])
        return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in list(arms.exterior.coords)[:-1]) + "z", fill, width=0)
    jack = rect(0, 0, 600, 600, blue) + saltire(120, WHITE) + saltire(40, "#c8102e") + cross(300, 300, 300, 200, WHITE) + cross(300, 300, 300, 120, "#c8102e")
    both = lambda field, charge, by: jack + rect(600, 0, 600, 600, field) + group(charge, 600 - by, 0)
    return {
        "XH-DEN": germany_1935(),
        "XH-SDA": both("#e30a17", turkish, 150),
        "XH-SDB": both("#c8102e", three, 85),
        "XH-SDC": both("#006233", kingdom, 130),
        "XH-EGI": rect(0, 0, 900, 600, "#c8102e") + crescent(400, 300, 190, 152, 62, WHITE) + "".join(at(x, y, 42, WHITE, 90) for x, y in ((458, 215), (458, 385), (532, 300))),
        "XH-DDR": east_germany(),
        **{f"XH-U{n}": united_states(n) for n in (13, *STARS)},
        "XH-ZAU": south_africa,
        "XH-OFS": free,
        "XH-ZAR": transvaal,
        "XH-CNR": "".join(rect(0, 120 * i, 900, 120, c) for i, c in enumerate(("#df1b12", "#ffb600", "#01639d", WHITE, black))),
        "XH-MCK": rect(0, 0, 900, 600, "#fcd116") + "".join(rect(0, 75 * i, 360, 75, c) for i, c in enumerate(("#df1b12", "#01639d", WHITE, black))),
        "XH-EGK": rect(0, 0, 900, 600, "#006233") + kingdom,
        "XH-UAR": rwb + at(300, 300, 82, green) + at(600, 300, 82, green),
        "XH-YEN": rwb + at(450, 300, 88, green),
        "XH-YES": rwb + path("M0 0L390 300L0 600z", "#00a1de", width=0) + at(140, 300, 78, red),
        "XH-IQK": bands(black, WHITE, green) + path("M0 0L300 150V450L0 600z", red, width=0) + at(150, 205, 62, WHITE) + at(150, 395, 62, WHITE),
        "XH-IQT": rwb + "".join(at(x, 300, 72, green) for x in (225, 450, 675)),
        "XH-LYG": rect(0, 0, 900, 600, "#1a8a3a"),
        "XH-RWB": rwb,
        "XH-ETP": bands("#078930", "#fcdd09", "#da121a"),
        "XH-SDO": bands("#0066b3", "#fcdd09", "#00923f"),
        "XH-CGF": rect(0, 0, 900, 600, "#0b5ab5") + at(450, 310, 205, "#fcd116"),
        "XH-CGL": rect(0, 0, 900, 600, "#0b5ab5") + at(510, 310, 190, "#fcd116") + "".join(at(95, 55 + 98 * i, 42, "#fcd116") for i in range(6)),
        "XH-CMF": bands(green, red, yellow, down=True) + at(150, 210, 62, yellow) + at(150, 390, 62, yellow),
        "XH-BJP": rect(0, 0, 900, 600, "#008751") + at(150, 140, 92, red),
        "XH-BFU": bands(black, WHITE, red),
        "XH-MMB": rect(0, 0, 900, 600, "#dd1c2e") + rect(0, 0, 390, 300, "#1f2a78") + at(195, 155, 78, WHITE) + ring(5, 112, 30, WHITE, 195, 150),
        "XH-MRO": rect(0, 0, 900, 600, "#00a95c") + crescent(450, 270, 215, 215, 75, "#ffd700", -90) + at(450, 190, 72, "#ffd700"),
        "XH-VEN": bands("#ffcc00", "#00247d", "#cf142b") + arc,
        "XH-VNS": rect(0, 0, 900, 600, "#ffdd00") + "".join(rect(0, 210 + 70 * i, 900, 38, "#da251d") for i in range(3)),
        "XH-GHN": bands(WHITE, yellow, "#006b3f") + at(450, 300, 100, black),
        "XH-CMN": bands(green, red, yellow, down=True),
        "XH-CYR": rect(0, 0, 900, 600, black) + crescent(430, 300, 105, 88, 30, WHITE) + at(530, 300, 52, WHITE, -18),
        "XH-TGK": rect(0, 0, 900, 600, "#1eb53a") + rect(0, 205, 900, 190, yellow) + rect(0, 232, 900, 136, black),
        "XH-EGS": rect(0, 0, 900, 600, "#c8102e") + three,
        "XH-HEJ": bands(black, green, WHITE) + path("M0 0L330 300L0 600z", "#a3112a", width=0),
        "XH-SYF": bands(green, WHITE, green),
        "XH-CGK": rect(0, 0, 900, 600, "#0b5ab5") + path("M0 600L900 0", line=yellow, width=150) + path("M0 600L900 0", line=red, width=104) + at(150, 145, 105, yellow),
        "XH-RED": rect(0, 0, 900, 600, "#c8102e"),
    }


def main():
    for code, body in (("XH-E", brazil_empire()), ("XH-M", mozambique()), ("XH-V", cape_verde()), *europe().items(), *world().items()):
        wide = 1140 if code.startswith("XH-U") and code[4:].isdigit() else 1200 if code.startswith("XH-SD") and code != "XH-SDO" else 1000 if code in ("XH-DEN", "XH-DDR") else 900
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{wide}" height="600" viewBox="0 0 {wide} 600">'
               f"{body}</svg>\n")
        (ROOT / f"regions/{code}.svg").write_text(svg, "utf-8")
        print(code, len(svg))
    white = rect(0, 0, 900, 600, WHITE)
    for code, svg in (("XH-A", flag(white, False)), ("XH-B", flag(white, True)), ("XH-C", flag(rect(0, 0, 450, 600, BLUE) + rect(450, 0, 450, 600, WHITE), False))):
        (ROOT / f"regions/{code}.svg").write_text(svg, "utf-8")
        print(code, len(svg))


if __name__ == "__main__":
    main()
