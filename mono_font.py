"""The text of the font for coding: Noto Sans Mono, with every character exactly one cell wide.

build.py adds the flags and emojis, two cells wide. Noto Sans Mono gives some letters, such as \u01c4 and \u1f8a, two or three
cells; here they are as narrow as the others. Signs that it lacks (Braille, keys, check marks) come from Noto Sans Symbols,
made to fit a cell, and those that terminals build status lines from (Powerline) are drawn here.
"""
import hashlib
import tempfile
from pathlib import Path

from fontTools.misc.transform import Transform
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

import emoji
import text_font

SOURCE = Path(__file__).resolve().parent / "source/noto-mono"
SYMBOLS = ("NotoSansSymbols2", "NotoSansSymbols")
CELL = 1229  # 600 of Noto's 1000 units
WIDE = 2 * CELL
MIDDLE = 731  # of a capital
UP, DOWN = 2189, -600  # the height of a line: Powerline's signs fill it, and touch each other
LENT = [*range(0x2190, 0x2200), *range(0x2300, 0x2400), *range(0x2460, 0x2500), *range(0x25A0, 0x27C0), *range(0x27F0, 0x2900), *range(0x2B00, 0x2C00)]


def main(style):
    return SOURCE / f"NotoSansMono-{style}.ttf"


def powerline(bold):
    """{code: [contour]} of points, clockwise; a third value makes a point a control point."""
    w, h, line = CELL, UP - DOWN, 200 if bold else 130
    middle = (UP + DOWN) / 2
    left = lambda shape: [[(w - x, *rest) for x, *rest in reversed(c)] for c in shape]
    arrow = [[(0, DOWN), (0, UP), (w, middle)]]
    slant = line * 1.3
    chevron = [[(0, UP), (slant, UP), (w, middle), (slant, DOWN), (0, DOWN), (w - slant, middle)]]
    k = h / 2 * .414  # an eighth of a circle, as a curve
    a, b = w * .707, h / 2 * .707
    round_ = [[(0, DOWN), (0, UP), (w * .414, UP, 0), (a, middle + b), (w, middle + k, 0), (w, middle), (w, middle - k, 0), (a, middle - b), (w * .414, DOWN, 0)]]
    box = lambda x, y, X, Y: [(x, y), (x, Y), (X, Y), (X, y)]
    hole = lambda c: c[::-1]
    t = line
    x, X, y, Y = 330, 900, 0, 1462  # a branch: two dots on a trunk, and a twig to a third
    dot = lambda cx, cy, r: [(cx - r, cy), (cx - r, cy + r * .414, 0), (cx - r * .707, cy + r * .707), (cx - r * .414, cy + r, 0), (cx, cy + r), (cx + r * .414, cy + r, 0), (cx + r * .707, cy + r * .707), (cx + r, cy + r * .414, 0),
                             (cx + r, cy), (cx + r, cy - r * .414, 0), (cx + r * .707, cy - r * .707), (cx + r * .414, cy - r, 0), (cx, cy - r), (cx - r * .414, cy - r, 0), (cx - r * .707, cy - r * .707), (cx - r, cy - r * .414, 0)]
    branch = [box(x - t / 2, y, x + t / 2, Y), dot(x, y + 60, 190), dot(x, Y - 60, 190), dot(X, 1080, 190),
              [(X - t / 2, 1080), (X + t / 2, 1080), (X + t / 2, 480, 0), (x, 400), (x, 400 + t), (X - t / 2, 400 + t + 60, 0)]]
    lock = [box(200, 0, w - 200, 800), [(300, 800), (300, 1100), (300, 1420, 0), (w / 2, 1420), (w - 300, 1420, 0), (w - 300, 1100), (w - 300, 800), (w - 300 - t, 800), (w - 300 - t, 1100), (w - 300 - t, 1420 - t, 0), (w / 2, 1420 - t), (300 + t, 1420 - t, 0), (300 + t, 1100), (300 + t, 800)],
            hole(box(w / 2 - 70, 250, w / 2 + 70, 560))]
    return {0xE0A0: branch, 0xE0A2: lock, 0xE0B0: arrow, 0xE0B1: chevron, 0xE0B2: left(arrow), 0xE0B3: left(chevron), 0xE0B4: round_, 0xE0B6: left(round_)}


def drawn(contours):
    pen = TTGlyphPen(None)
    for c in contours:
        first = next(i for i, p in enumerate(c) if len(p) == 2)
        c = c[first:] + c[:first]
        pen.moveTo(c[0])
        i = 1
        while i < len(c):
            if len(c[i]) == 3:
                pen.qCurveTo(c[i][:2], c[(i + 1) % len(c)][:2])
                i += 2
            else:
                pen.lineTo(c[i])
                i += 1
        pen.closePath()
    return pen.glyph()


def moved(font, name, matrix):
    """A glyph on its own, without components, after a transformation."""
    found, pen = DecomposingRecordingPen(font.getGlyphSet()), TTGlyphPen(None)
    font.getGlyphSet()[name].draw(found)
    found.replay(TransformPen(pen, matrix))
    return pen.glyph()


def add(font, code, glyph):
    name = f"mono{code:04X}"
    glyph.recalcBounds(font["glyf"])
    font.setGlyphOrder(font.getGlyphOrder() + [name]) if name not in font["glyf"].glyphs else None
    font["glyf"].glyphs[name] = glyph
    font["hmtx"][name] = (CELL, glyph.xMin if glyph.numberOfContours else 0)
    for table in font["cmap"].tables:
        if table.isUnicode() and (code <= 0xFFFF or table.format == 12):
            table.cmap[code] = name


def make(style):
    with tempfile.TemporaryDirectory() as tmp:
        text_font.prepare(main(style), f"{tmp}/0.ttf", True)
        text_font.name_joiners(f"{tmp}/0.ttf")
        font = TTFont(f"{tmp}/0.ttf")
        wide = {name: moved(font, name, Transform(CELL / width, 0, 0, 1, 0, 0))
                for name, (width, _) in font["hmtx"].metrics.items() if width > CELL}
        for name, glyph in wide.items():
            glyph.recalcBounds(font["glyf"])
            font["glyf"].glyphs[name] = glyph
            font["hmtx"][name] = (CELL, glyph.xMin if glyph.numberOfContours else 0)
        # Lines and blocks of neighbouring rows touch
        block = font["glyf"][font.getBestCmap()[0x2588]]
        k = (UP - DOWN) / (block.yMax - block.yMin)
        for code, name in font.getBestCmap().items():
            if 0x2500 <= code < 0x25A0:
                add(font, code, moved(font, name, Transform(1, 0, 0, k, 0, DOWN - k * block.yMin)))
        have, pictures = set(font.getBestCmap()), {s[0] for s, status, *_ in emoji.listed() if len(s) == 1 and status == "fully-qualified"}  # those that are always an emoji
        for i, source in enumerate(SYMBOLS, 1):
            text_font.scale_upem(other := TTFont(SOURCE / f"{source}-Regular.ttf"), text_font.UPEM)
            for code, name in sorted(other.getBestCmap().items()):
                if code not in LENT or code in have or code in pictures:
                    continue
                glyph, advance = other["glyf"][name], other["hmtx"][name][0]
                if not glyph.numberOfContours and not 0x2800 == code:
                    continue
                ink = (glyph.xMin, glyph.yMin, glyph.xMax, glyph.yMax) if glyph.numberOfContours else (0, 0, 1, 1)
                wide, tall = ink[2] - ink[0], ink[3] - ink[1]
                braille = 0x2800 <= code < 0x2900
                k = CELL / advance if braille else min(1, .94 * CELL / wide, 1700 / tall)
                up = min(1, 1.5 * k) if 0x2190 <= code < 0x2200 else k
                x = 0 if braille else CELL / 2 - k * (ink[0] + ink[2]) / 2
                y = MIDDLE - up * (MIDDLE if braille or tall < 500 else (ink[1] + ink[3]) / 2)  # small signs keep their height
                add(font, code, moved(other, name, Transform(k, 0, 0, up, x, y)))
                have.add(code)
        for code, contours in powerline("Bold" in style).items():
            add(font, code, drawn(contours))
        font["glyf"].glyphOrder = font.getGlyphOrder()
        return font


def text(cache, style="Regular"):
    """The font of a style, from the cache when nothing has changed."""
    files = [*sorted(SOURCE.glob("*.ttf")), Path(__file__), Path(text_font.__file__)]
    hit = cache / f"mono-{hashlib.sha256(style.encode() + b''.join(f.read_bytes() for f in files)).hexdigest()}.ttf"
    if not hit.exists():
        make(style).save(hit)
    return TTFont(hit)
