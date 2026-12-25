"""The emojis: Noto Color Emoji's drawings as COLR version 0 layers, in yellow only.

source/emoji/ holds the two fonts, colour (gradients, COLR version 1) and plain (the fallback without colour), and
Unicode's list of emojis. The colour font there is a part of the published one: see subset_source.
"""
import hashlib, inspect, multiprocessing, pickle, re, sys
from pathlib import Path

import pathops
import uharfbuzz as hb
from fontTools.misc.transform import Identity, Transform
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables

import painting
import shapes

SOURCE = Path(__file__).resolve().parent / "source/emoji"
COLOUR, PLAIN = SOURCE / "NotoColorEmoji-Yellow.ttf", SOURCE / "NotoEmoji-Regular.ttf"
SCALE = 2  # from its 1024 units to our 2048
# Colour change between two steps of a gradient, for shapes of at least this size: bands show most on large ones.
STEPS = ((1000, 14), (600, 20), (300, 28), (0, 48))
VS16, ZWJ, KEYCAP = 0xFE0F, 0x200D, 0x20E3
TONES = range(0x1F3FB, 0x1F400)
WOMAN, MAN, HANDS = 0x1F469, 0x1F468, 0x1F91D
MALE, FEMALE, PERSON, HEART, KISS, RABBIT, FIGHT = 0x2642, 0x2640, 0x1F9D1, 0x2764, 0x1F48B, 0x1F430, 0x1FAEF
# Two people with a tone each are a sequence; the same two in yellow are one character.
PAIRS = {
    (WOMAN, ZWJ, HANDS, ZWJ, WOMAN): (0x1F46D,), (MAN, ZWJ, HANDS, ZWJ, MAN): (0x1F46C,),
    (WOMAN, ZWJ, HANDS, ZWJ, MAN): (0x1F46B,), (0x1FAF1, ZWJ, 0x1FAF2): (HANDS,),
    (PERSON, ZWJ, HEART, ZWJ, PERSON): (0x1F491,), (PERSON, ZWJ, HEART, ZWJ, KISS, ZWJ, PERSON): (0x1F48F,),
    **{(who, ZWJ, sign, ZWJ, who): (both, *end) for sign, both in ((RABBIT, 0x1F46F), (FIGHT, 0x1F93C))
       for who, end in ((PERSON, ()), (MAN, (ZWJ, MALE)), (WOMAN, (ZWJ, FEMALE)))}}


def listed():
    """[(sequence, status, group, name)] from Unicode's list."""
    result, group = [], None
    for line in (SOURCE / "emoji-test.txt").read_text("utf-8").splitlines():
        if line.startswith("# group:"):
            group = line[9:].strip()
        m = re.match(r"([0-9A-F ]+?)\s*; (\S+)\s*# \S+ E[\d.]+ (.*)", line)
        if m:
            result.append((tuple(int(x, 16) for x in m[1].split()), m[2], group, m[3]))
    return result


def bare(sequence):
    return tuple(c for c in sequence if c != VS16)


def toned(sequence):
    return any(c in TONES for c in sequence)


def wanted():
    """{sequence without variation selectors: (full sequence, name)}. The flags are ours, but for the three that are not of a place."""
    return {bare(s): (s, name) for s, status, group, name in listed()
            if status in ("fully-qualified", "component") and (not toned(s) or len(s) == 1)
            and (group != "Flags" or s[0] in (0x1F3C1, 0x1F6A9, 0x1F38C))}


def shaper(path):
    """A function from a sequence to the names of its glyphs."""
    font, order = hb.Font(hb.Face(hb.Blob.from_file_path(str(path)))), TTFont(path).getGlyphOrder()

    def shape(sequence):
        buf = hb.Buffer()
        buf.add_codepoints(list(sequence))
        buf.guess_segment_properties()
        buf.flags |= hb.BufferFlags.REMOVE_DEFAULT_IGNORABLES
        hb.shape(font, buf)
        return [order[i.codepoint] for i in buf.glyph_infos]
    return shape


# -------------------------------------------------------- COLR version 1 -> 0

class Pieces(list):
    def add(self, colour, path):
        self.append((colour, path))


class Reader:
    def __init__(self, path):
        self.font = TTFont(path)
        table = self.font["COLR"].table
        self.base = {r.BaseGlyph: r.Paint for r in table.BaseGlyphList.BaseGlyphPaintRecord}
        self.list, self.glyphs = table.LayerList.Paint, self.font.getGlyphSet()
        self.palette = self.font["CPAL"].palettes[0]

    def colour(self, index, alpha):
        c = self.palette[index]
        return c.red, c.green, c.blue, round(c.alpha * alpha)

    @staticmethod
    def transform(paint):
        kind = paint.getFormatName()
        if kind == "PaintTransform":
            t = paint.Transform
            return Transform(t.xx, t.yx, t.xy, t.yy, t.dx, t.dy)
        if kind == "PaintTranslate":
            return Transform(1, 0, 0, 1, paint.dx, paint.dy)
        if kind == "PaintScale":
            return Transform(paint.scaleX, 0, 0, paint.scaleY, 0, 0)
        if kind == "PaintScaleAroundCenter":
            return Identity.translate(paint.centerX, paint.centerY).scale(paint.scaleX, paint.scaleY).translate(
                -paint.centerX, -paint.centerY)
        raise ValueError(f"{kind} is not supported")

    def paint(self, paint, place, alpha, stack):
        kind = paint.getFormatName()
        if kind == "PaintColrLayers":
            for layer in self.list[paint.FirstLayerIndex:paint.FirstLayerIndex + paint.NumLayers]:
                self.paint(layer, place, alpha, stack)
        elif kind == "PaintColrGlyph":
            self.paint(self.base[paint.Glyph], place, alpha, stack)
        elif kind == "PaintComposite":  # used for one thing only: to make a group see-through
            if paint.CompositeMode.name != "SRC_IN" or paint.BackdropPaint.getFormatName() != "PaintSolid":
                raise ValueError("this composite is not supported")
            group = Pieces()
            self.paint(paint.SourcePaint, place, 1, group)
            for colour, piece in painting.flattened(group, alpha * paint.BackdropPaint.Alpha):
                stack.add(colour, piece)
        elif kind == "PaintGlyph":
            self.fill(paint, place, alpha, stack)
        else:
            self.paint(paint.Paint, place.transform(self.transform(paint)), alpha, stack)

    def fill(self, paint, place, alpha, stack):
        shape = pathops.Path()
        self.glyphs[paint.Glyph].draw(TransformPen(shape.getPen(), place))
        if not any(map(painting.visible, shape.contours)):
            return
        fill = paint.Paint
        while not fill.getFormatName().endswith(("Solid", "Gradient")):
            place = place.transform(self.transform(fill))
            fill = fill.Paint
        kind = fill.getFormatName()
        if kind == "PaintSolid":
            pieces = [(self.colour(fill.PaletteIndex, fill.Alpha * alpha), shape)]
        else:
            stops = [(s.StopOffset, self.colour(s.PaletteIndex, s.Alpha * alpha)) for s in fill.ColorLine.ColorStop]
            x0, y0, x1, y1 = shape.bounds
            step = next(step for size, step in STEPS if ((x1 - x0) * (y1 - y0)) ** .5 >= size)
            if fill.ColorLine.Extend.name != "PAD":
                raise ValueError("repeating gradients are not supported")
            if kind == "PaintLinearGradient":
                # Point 2 gives the direction in which the colour stays the same.
                x0, y0, dx, dy = fill.x0, fill.y0, fill.x1 - fill.x0, fill.y1 - fill.y0
                nx, ny = -(fill.y2 - y0), fill.x2 - x0
                k = (dx * nx + dy * ny) / ((nx * nx + ny * ny) or 1)
                split = painting.gradient(stops, step, place, line=(x0, y0, x0 + nx * k, y0 + ny * k))
            elif kind == "PaintRadialGradient":
                split = painting.gradient(stops, step, place,
                                          circles=(fill.x0, fill.y0, fill.r0, fill.x1, fill.y1, fill.r1))
            else:
                raise ValueError(f"{kind} is not supported")
            pieces = split(shape)
        for colour, piece in pieces:
            if colour[3]:
                stack.add(colour, piece)

    def convert(self, name):
        """[(rgba, glyph, svg path)]"""
        stack = painting.Stack()
        self.paint(self.base[name], Transform(SCALE, 0, 0, SCALE, 0, 0), 1, stack)
        return stack.glyphs(Identity)


reader = None


def convert(name):
    return reader.convert(name)


def drawings(cache):
    """{sequence: (advance, plain glyph name, [(rgba, glyph, svg path)])}"""
    global reader
    code = b"".join(Path(m).read_bytes() for m in (shapes.__file__, painting.__file__, COLOUR, PLAIN,
                                                   SOURCE / "emoji-test.txt"))
    code += "".join(map(inspect.getsource, (Pieces, Reader, wanted, listed, drawings))).encode() + repr((SCALE, STEPS)).encode()
    hit = cache / ("emoji-" + hashlib.sha256(code).hexdigest())
    if hit.exists():
        return pickle.loads(hit.read_bytes())
    colour, plain, names = shaper(COLOUR), shaper(PLAIN), {}
    for sequence, (full, _) in wanted().items():
        names[sequence] = one, two = [min(f(sequence), f(full), key=len) for f in (colour, plain)]
        if len(one) != 1 or len(two) != 1 or ".notdef" in one + two:
            raise SystemExit(f"{sequence} is not one glyph: {one} {two}")
    reader = Reader(COLOUR)
    todo = sorted({one[0] for one, _ in names.values()})
    with multiprocessing.get_context("fork").Pool() as pool:  # so that the workers share the font read here
        layers = dict(zip(todo, pool.map(convert, todo, chunksize=8)))
    result = {s: (reader.font["hmtx"][one[0]][0] * SCALE, two[0], layers[one[0]]) for s, (one, two) in names.items()}
    hit.write_bytes(pickle.dumps(result))
    return result


# ------------------------------------------------------------------ sequences

def tone_bases():
    """The characters that take a skin tone."""
    return sorted({s[i - 1] for s, *_ in listed() for i in range(1, len(s)) if s[i] in TONES})


def lookup(ligatures):
    """A GSUB lookup from {(glyph, glyph, ...): glyph}."""
    table, result = otTables.LigatureSubst(), otTables.Lookup()
    table.ligatures = {}
    for (first, *rest), glyph in sorted(ligatures.items(), key=lambda item: (-len(item[0]), item[0])):
        lig = otTables.Ligature()
        lig.Component, lig.CompCount, lig.LigGlyph = rest, len(rest) + 1, glyph
        table.ligatures.setdefault(first, []).append(lig)
    result.LookupType, result.LookupFlag, result.SubTable, result.SubTableCount = 4, 0, [table], 1
    return result


def lookups(char, glyphs):
    """The two lookups that make the sequences. char: {character: glyph}, glyphs: {sequence: glyph}."""
    single = {s[0]: g for s, g in glyphs.items() if len(s) == 1}
    # First, characters lose their variation selector, or their skin tone.
    first = {(char[c], char[VS16]): g for c, g in single.items()}
    first |= {(char[c], char[t]): single[c] for c in tone_bases() for t in TONES}
    # Then sequences are joined. Only keycaps still have a selector here: digits are not emojis by themselves.
    then = {tuple(single.get(c, char[c]) for c in s): g for s, g in glyphs.items() if len(s) > 1}
    then |= {(char[s[0]], char[VS16], char[KEYCAP]): g for s, g in glyphs.items() if s[-1] == KEYCAP}
    then |= {tuple(single.get(c, char[c]) for c in pair): glyphs[s] for pair, s in PAIRS.items()}
    return [lookup(first), lookup(then)]


# --------------------------------------------------------------------- source

def subset_source(published):
    """Write COLOUR from the published NotoColorEmoji-Regular.ttf, without skin tones, places' flags and SVG."""
    from fontTools import subset
    options = subset.Options(layout_features=["*"], layout_closure=False, notdef_outline=True, name_IDs=["*"],
                             name_languages=["*"], drop_tables=["SVG ", "vhea", "vmtx"], glyph_names=False)
    shape, sequences = shaper(published), wanted()
    font = TTFont(published)
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes={c for s in sequences for c in s}, glyphs={g for s in sequences for g in shape(s)})
    subsetter.subset(font)
    font.save(COLOUR)


if __name__ == "__main__":
    subset_source(sys.argv[1])
