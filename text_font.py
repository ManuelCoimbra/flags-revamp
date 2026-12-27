"""Merge the Noto fonts in source/noto/ into one text font for build.py to add."""
import hashlib
import re
import tempfile
import unicodedata
from pathlib import Path

from fontTools import merge, subset
from fontTools import unicodedata as ud
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem

NOTO = Path(__file__).resolve().parent / "source/noto"
MAIN = "NotoSans"
JOINERS = {0x034F, *range(0x200B, 0x2010), 0x2060, *range(0xFE00, 0xFE10)}
EUROPEAN = {"DFLT", "latn", "cyrl", "grek"}
UPEM = 2048  # as in the flag font


def sources(style="Regular"):
    """The fonts for a style. Only Noto Sans has italics; a font without the style lends its nearest one."""
    files = []
    for regular in sorted(NOTO.glob("*-Regular.ttf")):
        found = [regular.with_stem(regular.stem.replace("Regular", s))
                 for s in (style, "Bold" if style.startswith("Bold") else "Regular", "Regular")]
        files.append(next(f for f in found if f.exists()))
    return sorted(files, key=lambda f: f.stem.split("-")[0] != MAIN)  # Noto Sans first: it wins shared characters


def european(cp):
    return cp < 0x250 and unicodedata.category(chr(cp))[0] in "LNPS"


def own_scripts(font, main):
    """Keep only the layout rules for the font's own scripts, so that fonts do not change each other's text."""
    for tag in ("GSUB", "GPOS"):
        if tag not in font or not font[tag].table.ScriptList:
            continue
        scripts = font[tag].table.ScriptList
        own = [r for r in scripts.ScriptRecord if (r.ScriptTag in EUROPEAN) == main]
        if own:  # a few fonts have nothing but the default script
            scripts.ScriptRecord, scripts.ScriptCount = own, len(own)


OPTIONS = subset.Options(layout_features=["*"], glyph_names=True, hinting=False, notdef_outline=True, name_IDs=["*"],
                         drop_tables=["STAT", "gasp", "prep", "fpgm", "cvt ", "DSIG", "MATH", "vhea", "vmtx", "VORG"])


def prepare(path, out, main, only=None):
    font = TTFont(path)
    own_scripts(font, main)
    # The script fonts carry a copy of basic Latin; Noto Sans provides that.
    keep = {cp for cp in font.getBestCmap()
            if not 0xE000 <= cp <= 0xF8FF 
            and (ud.script(cp) != "Deva" if main else not european(cp) or cp == 0x20)}
    if only is not None:
        keep = only
    sub = subset.Subsetter(OPTIONS)
    sub.populate(unicodes=keep)
    sub.subset(font)
    scale_upem(font, UPEM)
    font.save(out)


def name_joiners(path):
    """Give the invisible joiners recognisable names, so that unify_joiners can find them after the merge."""
    font = TTFont(path)
    names = {}
    for cp, glyph in font.getBestCmap().items():
        if cp in JOINERS:
            if glyph in names:
                raise ValueError(f"{path}: one glyph for two joiners")
            names[glyph] = f"joiner{cp:04X}"
    font = TTFont(path)
    font.setGlyphOrder([names.get(g, g) for g in font.getGlyphOrder()])  # before any table is read
    for tag in font.keys():
        if tag != "GlyphOrder":
            font[tag].ensureDecompiled(recurse=True) if hasattr(font[tag], "ensureDecompiled") else font[tag]
    font.save(path)


def unify_joiners(font):
    """Point every font's layout rules at the one joiner glyph that text reaches."""
    fix = lambda s: re.sub(r"^(joiner[0-9A-F]{4})\.\d+$", r"\1", s) if isinstance(s, str) else s
    seen, renamed = set(), []

    def walk(x):
        if isinstance(x, (str, int, float, type(None))) or id(x) in seen:
            return
        seen.add(id(x))
        if isinstance(x, dict):
            for k in list(x):
                walk(x[k])
                x[fix(k)] = fix(x.pop(k))
        elif isinstance(x, list):
            for v in x:
                walk(v)
            x[:] = [fix(v) for v in x]
        elif isinstance(x, tuple):
            for v in x:
                walk(v)
        elif hasattr(x, "__dict__"):
            if getattr(x, "glyphs", None) and any(fix(g) != g for g in x.glyphs):
                renamed.append(x)
            for k, v in list(vars(x).items()):
                walk(v)
                if isinstance(v, str) and fix(v) != v:
                    setattr(x, k, fix(v))

    for tag in ("GSUB", "GPOS", "GDEF"):
        font[tag].ensureDecompiled(recurse=True)
        walk(font[tag].table)
    # These are plain sets (contexts and mark filters), which have to be in glyph order.
    for coverage in renamed:
        coverage.glyphs = sorted(set(coverage.glyphs), key=font.getGlyphID)
    # A few fonts class these two as marks, which would stop marks attaching across them in the others.
    for name in ("joiner200C", "joiner200D"):
        font["GDEF"].table.GlyphClassDef.classDefs.pop(name, None)


def make(cache, style):
    text_font(cache, style).close()


def text_font(cache, style="Regular"):
    """Return the merged font of a style, from the cache when nothing has changed."""
    files = sources(style)
    key = hashlib.sha256(b"".join(f.read_bytes() for f in files) + Path(__file__).read_bytes()).hexdigest()
    hit = cache / f"text-{key}.ttf"
    if not hit.exists():
        with tempfile.TemporaryDirectory() as tmp:
            parts = []
            for i, f in enumerate(files):
                parts.append(f"{tmp}/{i:02}.ttf")
                prepare(f, parts[-1], i == 0)
                name_joiners(parts[-1])
            # Noto's italics lack a few characters: lend them the upright ones.
            upright = files[0].with_stem(files[0].stem.replace("BoldItalic", "Bold").replace("Italic", "Regular"))
            lent = TTFont(upright).getBestCmap().keys() - TTFont(files[0]).getBestCmap().keys()
            if lent:
                parts.append(f"{tmp}/lent.ttf")
                prepare(upright, parts[-1], True, lent)
            font = merge.Merger().merge(parts)
            unify_joiners(font)
            # The parts share characters, such as a space: only one of each can be reached.
            sub = subset.Subsetter(OPTIONS)
            sub.populate(unicodes=font.getBestCmap())
            sub.subset(font)
            font.save(hit)
    return TTFont(hit)


if __name__ == "__main__":
    font = text_font(NOTO.parent.parent / ".cache")
    print(len(font.getGlyphOrder()), "glyphs", len(font.getBestCmap()), "characters",
          sorted(s.ScriptTag for s in font["GSUB"].table.ScriptList.ScriptRecord))
