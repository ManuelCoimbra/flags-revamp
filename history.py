#!/usr/bin/env python3
"""The old flags of the timeline of the map: regions/XH-*.svg.

Those of Europe are plain shapes, as their descriptions give them; the lilies of France are the public-domain figure
that the flags of its provinces use, and the shield of Savoy is a white cross on red under our crown.

XH-A, XH-B and XH-C are the flags of the kings of Portugal; XH-E the Empire of Brazil, XH-M Mozambique from 1975 to
1983, XH-V Cape Verde from 1975 to 1992. The last three are drawn from their descriptions. The book, the hoe and the
rifle of Mozambique, and the black star of Cape Verde, are those of today's flags of Mozambique and Guinea-Bissau in
dist/FlagsRevamp.ttf.

The shield and the armillary sphere are those of today's flag, flags/PT.svg, which is in the public domain; the crown is
ours. The kings changed the shape of the shield and of the crown over the years, which these do not follow.
"""
import math
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
import uharfbuzz as hb

from charges import branch, cob, cross_of_christ, shell, star
from draw_flags import circle, group, path, rect
from draw_france import figure
from draw_lands import imperial_crown
from parishes_11 import closed_crown

ROOT = Path(__file__).resolve().parent
BLUE, WHITE = "#0050a0", "#ffffff"


def arms_of_today():
    """(the armillary sphere, the shield): the two groups of flags/PT.svg after its fields, about 240, 205."""
    text = (ROOT / "flags/PT.svg").read_text("utf-8")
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
    }


def main():
    for code, body in (("XH-E", brazil_empire()), ("XH-M", mozambique()), ("XH-V", cape_verde()), *europe().items()):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="600" viewBox="0 0 900 600">'
               f"{body}</svg>\n")
        (ROOT / f"regions/{code}.svg").write_text(svg, "utf-8")
        print(code, len(svg))
    white = rect(0, 0, 900, 600, WHITE)
    for code, svg in (("XH-A", flag(white, False)), ("XH-B", flag(white, True)), ("XH-C", flag(rect(0, 0, 450, 600, BLUE) + rect(450, 0, 450, 600, WHITE), False))):
        (ROOT / f"regions/{code}.svg").write_text(svg, "utf-8")
        print(code, len(svg))


if __name__ == "__main__":
    main()
