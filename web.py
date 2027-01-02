#!/usr/bin/env python3
"""Write dist/web/: the fonts cut into small files, and a style sheet that lets browsers fetch only what a page uses.

A browser goes through the faces from the last in the style sheet to the first, fetching each that has any character it
still needs. So where files share a character, the one that should be fetched for it alone comes later. All emojis that
are joined with U+200D are in one file, and it comes after the scripts that use the same joiner, except for Sinhala, where
that is in many words.

Firefox instead takes the last file that has the first character, and stays with it for what is joined to that. So a file
with the first half of a joined emoji must have all of it, unless a later one does.
"""
import multiprocessing
import os
import shutil
import tempfile
from pathlib import Path

import uharfbuzz
from fontTools import subset
from fontTools import unicodedata as ud
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont

import emoji
import text_font
from build import FAMILY, PRIVATE, ROOT, STYLES

OUT = ROOT / "dist/web"
JOINERS = {0x200C, 0x200D}
MARKS = set(range(0x300, 0x370))
DOTTED = {0x25CC}  # shown under a stray mark
LATIN = {*range(0x100), 0x131, 0x152, 0x153, 0x2BB, 0x2BC, 0x2C6, 0x2DA, 0x2DC, *range(0x2000, 0x2070), 0x20AC, 0x2122,
         0x2191, 0x2193, 0x2212, 0x2215, 0xFEFF, 0xFFFD}
EUROPEAN = ("cyrillic", "greek", "latin-ext", "latin")
CSS = {"Regular": ("normal", 400), "Bold": ("normal", 700), "Italic": ("italic", 400), "BoldItalic": ("italic", 700)}
# The groups of Unicode's list. People that are in no sequence are mostly hands.
GROUPS = {"Flags": "symbols", "Symbols": "symbols", "Objects": "objects", "Travel & Places": "travel",
          "Activities": "travel", "Food & Drink": "nature", "Animals & Nature": "nature", "Component": "people",
          "People & Body": "people",
          "Smileys & Emotion": "faces"}
PICTURES = ("flags", "flags-regions", "emoji-nature", "emoji-travel", "emoji-objects", "emoji-symbols", "emoji-joined",
            "emoji-pairs", "emoji-people", "emoji-faces", "emoji-hands", "emoji-smileys")
AFTER_JOINED = ("emoji-people", "emoji-faces", "emoji-hands", "emoji-smileys")
CHUNK = 60  # emojis in a file, at some 8 KB each
# The most used ones have files of their own, so that a page with one of them does not fetch much.
COMMON = {"emoji-smileys": "\u2764\u263a😀😂🤣😊😍🥰😘😭🥺😅😁😎🤔😉😢😡😱🙄😴🥳🤩😏😋🙂😆😄😃💕💔💯💀🎉✨",
          "emoji-hands": "👍👎👏🙏👋👌💪🙌🤝✌🤞👉👈👆👇✋👊✊🫶👀🔥💨💫🗨"}
# Characters that are text or emoji, depending on U+FE0F. Both forms are with the basic letters, and so are keycaps.
DUAL = {0xA9, 0xAE, 0x203C, 0x2049, 0x2122, 0x2139, 0x2638, 0x26A7}


def picture_slices():
    """{name: characters} for the flags and emojis."""
    group = {emoji.bare(s): g for s, _, g, _ in emoji.listed()}
    slices = {name: {emoji.VS16} for name in PICTURES}
    joined, single = slices["emoji-joined"], []
    joined.update(emoji.TONES, *emoji.PAIRS, *emoji.PAIRS.values())
    # The white flag's sequences: rainbow, transgender and one more. (The black flag's are with the regions.)
    joined.update((emoji.ZWJ, 0x1F3F3, 0x1F308, 0x26A7, 0x1F7E7, 0x2B1B))
    for sequence in emoji.wanted():
        if emoji.ZWJ in sequence:
            # Few faces are joined with something, so they and the heart are in a small file with that
            starts_with_face = GROUPS[group[sequence]] == "faces"
            (slices["emoji-pairs"] if starts_with_face else joined).update(sequence)
        else:
            single.append(sequence)
    faces = {s[0] for s in emoji.wanted() if emoji.ZWJ in s and GROUPS[group[s]] == "faces"}
    for sequence in single:
        name = "emoji-" + GROUPS[group[sequence]]
        if name == "emoji-people" and sequence[0] in joined and sequence[0] not in emoji.TONES:
            name = "emoji-hands" if chr(sequence[0]) in COMMON["emoji-hands"] else None  # fetched for the joined ones anyway
        name = next((n for n, chars in COMMON.items() if chr(sequence[0]) in chars), name)
        if name and sequence[0] not in faces:
            slices[name].update(sequence)
    slices["emoji-symbols"] -= DUAL | set(range(0x80)) | {emoji.KEYCAP}
    slices["emoji-hands"].update(emoji.TONES)
    slices["flags"].update(range(0x1F1E6, 0x1F200), PRIVATE.values())
    slices["flags-regions"].update(range(0xE0020, 0xE0080), (0x1F3F4, emoji.ZWJ, 0x2620, 0x1F998))
    # With both halves of a joined emoji, a file fetched earlier would show them next to each other.
    for name in AFTER_JOINED:
        for sequence in emoji.wanted():
            assert emoji.ZWJ not in sequence or set(sequence) - {emoji.ZWJ} - slices[name], (name, sequence)
            assert emoji.ZWJ not in sequence or sequence[0] not in slices[name], (name, sequence)
    # Cut the large ones up, in the order of Unicode's list, where similar emojis are together.
    place = {c: i for i, sequence in enumerate(emoji.wanted()) for c in sequence[:1]}
    result, tone_bases = {}, set(emoji.tone_bases())  # a tone must be in the same file
    for name, chars in slices.items():
        if name in ("flags", "flags-regions", "emoji-joined", "emoji-pairs", *COMMON):
            result[name] = chars
            continue
        chars = sorted(chars - {emoji.VS16}, key=lambda c: (place.get(c, -1), c))
        count = -(-len(chars) // CHUNK)
        for i in range(count):
            part = {emoji.VS16, *chars[i * len(chars) // count:(i + 1) * len(chars) // count]}
            result[f"{name}-{i + 1}"] = part | (set(emoji.TONES) if part & tone_bases else set())
    return result


def text_slices(characters):
    """{name: characters} for the text: European scripts, then one for each other script font."""
    names = {}  # script -> file
    for path in text_font.sources():
        name = path.stem.split("-")[0]
        if name == text_font.MAIN:
            names |= {"Latn": "latin-ext", "Grek": "greek", "Cyrl": "cyrillic"}
            continue
        count = {}
        for c in TTFont(path).getBestCmap():
            count[ud.script(chr(c))] = count.get(ud.script(chr(c)), 0) + (c > 0x2FF)
        script = max((s for s in count if s not in ("Zyyy", "Zinh", "Zzzz", "Latn")), key=count.get)
        names[script] = name.replace("NotoSans", "").replace("NotoSerif", "").lower()
    slices = {name: set() for name in names.values() if name not in EUROPEAN} | {name: set() for name in EUROPEAN}
    for c in characters:
        found = {names[s] for s in ud.script_extension(chr(c)) if s in names}
        for name in found or {"latin-ext"}:
            slices[name].add(c)
    slices["latin"] = (LATIN | MARKS | DUAL | {emoji.VS16, emoji.KEYCAP}) & characters
    slices["latin-ext"] = slices["latin-ext"] - LATIN - DUAL - {emoji.VS16, emoji.KEYCAP} | MARKS & characters
    for name, chars in slices.items():
        if name in ("greek", "cyrillic"):
            chars |= MARKS & characters
        elif name not in EUROPEAN:
            chars |= (JOINERS | DOTTED | {0x20}) & characters
    slices["myanmar"].add(0xFE00)  # dotted forms
    return slices


def cut(source, characters, out):
    font = TTFont(source)
    if "SVG " in font:
        del font["SVG "]
    options = subset.Options(layout_features=["*"], hinting=False, notdef_outline=True, name_IDs=["*"],
                             recalc_bounds=False, prune_unicode_ranges=False)
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=characters)
    subsetter.subset(font)
    font.flavor = "woff2" if out.suffix == ".woff2" else None
    font.save(out)


# What the pages in dist/ show before anything is asked for: the languages in the menu, the lines to try on the front page, and the signs of the games.
# In a font of their own, they do not fetch whole files of flags and emojis.
SITE = ("🇺🇸 🇵🇹 🇧🇷 🇪🇸 🏴󠁥󠁳󠁣󠁴󠁿 🏴󠁥󠁳󠁰󠁶󠁿 👋🏽 🇸🇹 🏴󠁵󠁳󠁯󠁨󠁿 🔥 🇰🇮 🇧🇹 🇸🇨 🇲🇰 🇵🇬 🇧🇧 📅 🔎 🏛️ 🗺️ 👥 🏴󠁵󠁳󠁣󠁡󠁿").split()


def site(source, out):
    """A font with only SITE. Other flags of the same letters are not in it, so text that can change must not use it."""
    font, face = TTFont(source), uharfbuzz.Face(uharfbuzz.Blob.from_file_path(str(source)))
    names, cmap, rules, whole = font.getGlyphOrder(), font.getBestCmap(), [], set()
    for text in SITE:
        buffer = uharfbuzz.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        uharfbuzz.shape(uharfbuzz.Font(face), buffer)
        glyphs = [names[g.codepoint] for g in buffer.glyph_infos]
        drawn = [g for g in glyphs if g not in {cmap.get(emoji.VS16)} and font["hmtx"][g][0]]
        assert len(drawn) == 1, (text, glyphs)
        whole.add(drawn[0])
        parts = [cmap[ord(c)] for c in text]
        if len(parts) > 1:
            rules.append(f"sub {' '.join(parts)} by {drawn[0]};")
    for table in ("SVG ", "GSUB", "GPOS", "GDEF"):
        if table in font:
            del font[table]
    options = subset.Options(layout_features=[], hinting=False, notdef_outline=True, glyph_names=True, recalc_bounds=False)
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes={ord(c) for text in SITE for c in text}, glyphs=whole)
    subsetter.subset(font)
    addOpenTypeFeaturesFromString(font, "feature ccmp {\n" + "\n".join(rules) + "\n} ccmp;")
    font["post"].formatType = 3
    font.recalcTimestamp = False
    font.flavor = "woff2"
    font.save(out)


def unicode_range(characters):
    parts, todo = [], sorted(characters)
    while todo:
        n = 1
        while n < len(todo) and todo[n] == todo[0] + n:
            n += 1
        parts.append(f"U+{todo[0]:X}" + (f"-{todo[n - 1]:X}" if n > 1 else ""))
        todo = todo[n:]
    return ", ".join(parts)


def main():
    site(ROOT / "dist/FlagsRevamp.ttf", ROOT / "dist/site.woff2")
    font_file = lambda style: ROOT / f"dist/FlagsRevamp{'' if style == 'Regular' else '-' + style}.ttf"
    characters = set(TTFont(font_file("Regular"), lazy=True).getBestCmap())
    pictures = picture_slices()
    drawn = set().union(*pictures.values()) - set(range(0x80)) - DUAL - {emoji.VS16, emoji.ZWJ}
    text = text_slices(characters - drawn)

    borrowed = {}  # (style, slice): the style whose file has the same letters
    has = {}
    for style in STYLES:
        for path in text_font.sources(style):
            family, own = path.stem.split("-")
            for name in EUROPEAN if family == text_font.MAIN else [
                    family.replace("NotoSans", "").replace("NotoSerif", "").lower()]:
                has[style, name] = own
    for key, own in has.items():
        borrowed[key] = own
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, multiprocessing.Pool(min(4, os.cpu_count())) as pool:
        every = set().union(*text.values())
        jobs = [(font_file(s), every, Path(tmp) / f"{s}.ttf") for s in STYLES]
        jobs.append((font_file("Regular"), set().union(*pictures.values()), Path(tmp) / "pictures.ttf"))
        pool.starmap(cut, jobs, chunksize=1)
        new = Path(tmp) / "web"
        new.mkdir()
        jobs = [(Path(tmp) / "pictures.ttf", chars, new / f"{name}.woff2") for name, chars in pictures.items()]
        jobs += [(Path(tmp) / f"{style}.ttf", text[name], new / f"{name}-{style.lower()}.woff2")
                 for style, name in borrowed if borrowed[style, name] == style]
        pool.starmap(cut, jobs, chunksize=1)
        shutil.rmtree(OUT)
        shutil.copytree(new, OUT)

    others = [n for n in text if n not in EUROPEAN and n != "sinhala"]
    late = [n for n in pictures if n.startswith(AFTER_JOINED)]
    order = [*others, *(n for n in pictures if n not in late), "sinhala", *late, *EUROPEAN]
    assert sorted(order) == sorted([*pictures, *text])
    faces = ["/* Flags Revamp, cut into small files. Browsers fetch those that a page uses. SIL Open Font License 1.1. */"]
    for style, (slant, weight) in CSS.items():
        for name in order:
            chars = pictures.get(name) or text[name]
            if name != "latin":  # all emoji files have it, but listing it would make browsers fetch them all
                chars = chars - {emoji.VS16}
            file = name if name in pictures else f"{name}-{borrowed[style, name].lower()}"
            faces.append(f'@font-face {{ font-family: "{FAMILY}"; font-style: {slant}; font-weight: {weight}; '
                         f'font-display: swap; src: url({file}.woff2) format("woff2"); '
                         f"unicode-range: {unicode_range(chars & characters)}; }}")
    (OUT / "flags-revamp.css").write_text("\n".join(faces) + "\n", "utf-8")
    shutil.copy(ROOT / "OFL.txt", OUT)  # it has to go with every copy
    for p in sorted(OUT.iterdir(), key=lambda p: -p.stat().st_size):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
