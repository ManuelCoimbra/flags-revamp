"""The emojis: Google's Noto 3D as COLR layers, in yellow and in every skin tone.

A toned emoji has the shapes of the yellow one in other colours. COLR version 0 has room for 65,535 layers, which is not
enough for all of them: the rest are in version 1. Software that knows only version 0 shows those in yellow.

source/emoji/ holds the drawings (written by trace_emojis.py), the plain Noto Emoji (the fallback without colour), and
Unicode's list of emojis.
"""
import hashlib, inspect, multiprocessing, pickle, re, zipfile
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables.ttProgram import Program

SOURCE = Path(__file__).resolve().parent / "source/emoji"
COLOUR, PLAIN = SOURCE / "Noto3D.zip", SOURCE / "NotoEmoji-Regular.ttf"
ADVANCE, SIZE = 2550, 2280  # the pictures are square
CURVE_ERROR = 2  # a quarter of a pixel of theirs
LEFT, BOTTOM = (ADVANCE - SIZE) // 2, -440  # centred on the flags and capitals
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


def tones():
    """{sequence with skin tones, without variation selectors: (full sequence, name, the same in yellow)}"""
    result = {}
    for s, status, _, name in listed():
        if status == "fully-qualified" and toned(s):
            yellow = tuple(c for c in bare(s) if c not in TONES)
            result[bare(s)] = s, name, PAIRS.get(yellow, yellow)
    return result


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


# ------------------------------------------------------------------- pictures

def file_name(sequence):
    return "-".join(f"{c:x}" for c in sequence)


def convert(svg):
    """[(rgba, glyph)], and the colours for each skin tone, from a drawing of trace_emojis.py, which has one path for each colour."""
    size, step = map(float, re.search(r'viewBox="0 0 (\d+) .*?matrix\(([\d.]+)', svg, re.S).groups())
    scale, layers, others = SIZE / size * step, [], []
    for colour, alpha, toned_, path in re.findall(r'<path fill="#(\w{6})"(?: fill-opacity="([\d.]+)")?(?: data-tones="([^"]+)")? d="([^"]+)"/>', svg):
        pen = TTGlyphPen(None)
        parse_path(path, TransformPen(Cu2QuPen(pen, CURVE_ERROR, all_quadratic=True), (scale, 0, 0, scale, LEFT, BOTTOM)))
        glyph = pen.glyph()
        glyph.coordinates.toInt()
        glyph.program = Program(); glyph.program.fromBytecode(b"")
        see = round(float(alpha or 1) * 255)
        layers.append(((*bytes.fromhex(colour), see), glyph))
        others.append([(*bytes.fromhex(c), see) for c in toned_.split()])
    return layers, list(zip(*others))


def drawings(cache):
    """{sequence: (advance, plain glyph name, [(rgba, glyph)], {toned sequence: [rgba]})}"""
    code = b"".join(p.read_bytes() for p in (COLOUR, PLAIN, SOURCE / "emoji-test.txt"))
    code += "".join(map(inspect.getsource, (wanted, listed, tones, convert, drawings))).encode()
    code += repr((ADVANCE, SIZE, LEFT, BOTTOM, CURVE_ERROR)).encode()
    hit = cache / ("emoji-" + hashlib.sha256(code).hexdigest())
    if hit.exists():
        return pickle.loads(hit.read_bytes())
    plain, names = shaper(PLAIN), {}
    for sequence, (full, _) in wanted().items():
        names[sequence] = found = min(plain(sequence), plain(full), key=len)
        if len(found) != 1 or ".notdef" in found:
            raise SystemExit(f"{sequence} is not one glyph: {found}")
    with zipfile.ZipFile(COLOUR) as file:
        svgs = [file.read(file_name(s) + ".svg").decode() for s in names]
    with multiprocessing.get_context("fork").Pool() as pool:
        layers = pool.map(convert, svgs, chunksize=16)
    forms = {}
    for s, (_, _, yellow) in tones().items():
        forms.setdefault(yellow, []).append(s)
    result = {s: (ADVANCE, name[0], drawn, dict(zip(forms.get(s, []), others, strict=True)))
              for (s, name), (drawn, others) in zip(names.items(), layers)}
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
    # First, characters lose their variation selector, or get their skin tone.
    first = {(char[c], char[VS16]): g for c, g in single.items()}
    first |= {(char[c], char[t]): glyphs[c, t] for c in tone_bases() for t in TONES}
    # Then sequences are joined. Only keycaps still have a selector here: digits are not emojis by themselves.
    def parts(sequence):
        """The glyphs of a sequence after the first lookup."""
        result = []
        for i, c in enumerate(sequence):
            if c not in TONES or i == 0:
                pair = sequence[i:i + 2]
                result.append(glyphs[pair] if toned(pair[1:]) else single.get(c, char[c]))
        return tuple(result)

    then = {parts(s): g for s, g in glyphs.items() if len(parts(s)) > 1}
    then |= {(char[s[0]], char[VS16], char[KEYCAP]): g for s, g in glyphs.items() if s[-1] == KEYCAP}
    for pair, s in PAIRS.items():
        then[parts(pair)] = glyphs[s]
        for t in TONES:  # two people of the same tone can be one character, too
            both = tuple(x for c in pair for x in ((c, t) if c in tone_bases() and c != HANDS else (c,)))
            then.setdefault(parts(both), glyphs[s[0], t, *s[1:]])
    return [lookup(first), lookup(then)]
