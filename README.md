# babelstone-revamp

**Flags Revamp** is a modified version of [BabelStone Flags](https://www.babelstone.co.uk/Fonts/Flags.html)
4.13 by Andrew West that adds the flags it does not support yet:

- all 75 "Unsupported ISO 3166-1 Country Codes" listed on the BabelStone page (AI to ZM)
- the 5 other emoji regions it lacked: Ascension Island (AC), Diego Garcia (DG), Ceuta and Melilla (EA),
  Canary Islands (IC) and Tristan da Cunha (TA)
- the 38 US states it lacked, plus US-AS, US-GU, US-MP and US-VI
- the 10 Canadian provinces and territories it lacked
- the 15 German states and 17 Swiss cantons it lacked
- a proposed flag for the Levant (Levantine Arabic), at the private code point U+10F000. It is not official, and
  its designer is not known; the drawing here is a redrawing

Every flag emoji for a country or region now has a glyph. The original flags and sequences are unchanged.

It also replaces the original's ASCII letters with [Noto Sans](https://notofonts.github.io): accented Latin, Greek and
Cyrillic, plus Arabic, Armenian, Bengali, Canadian Aboriginal syllabics, Cherokee, Devanagari, Ethiopic, Georgian,
Gujarati, Gurmukhi, Hebrew, Kannada, Khmer, Lao, Malayalam, Mongolian, Myanmar, N'Ko, Oriya, Sinhala, Tamil, Telugu,
Thaana, Thai, Tibetan (Noto Serif) and Tifinagh. There are four styles: Regular, Bold,
Italic and Bold Italic. Noto has italics for Latin, Greek and Cyrillic only, and no bold for Mongolian, N'Ko and Tifinagh;
those use the nearest style. Flags and emojis are the same in all four. Chinese, Japanese and Korean are not
included.

`FlagsRevamp` also has all 1,665 emojis of Unicode's list that are not flags of places, from
[Noto Color Emoji](https://github.com/googlefonts/noto-emoji), in yellow only: a skin tone is accepted, but shows the
yellow emoji. The original's own hearts, circles, squares, rainbow, kangaroo and skull gave way to Noto's when they are
used by themselves. ©®™‼⁉ℹ☸⚧ are text unless a variation selector (U+FE0F) asks for the emoji.

## Fonts

| File in `dist/` | Use |
| --- | --- |
| `FlagsRevamp.ttf` | Install on a computer. Flags, text and emojis. COLR/CPAL and SVG colour tables. |
| `FlagsRevamp-Bold.ttf`, `-Italic`, `-BoldItalic` | Install these as well for real bold and italics. COLR/CPAL colour tables only. |
| `web/` | Web pages: small files and a style sheet, see below. COLR/CPAL only. |
| `FlagsRevamp*.woff2`, `FlagsRevamp.woff` | Web pages, one file for each style. |
| `FlagsRevampPUA.*` | No emojis. One Private Use Area character per flag, for software without ligatures. See `PUA_Mappings.txt`. |
| `FlagsRevampOnly.ttf` | Flags without text or emojis, to add to a program's own fonts. |
| `index.html` | Shows the added flags and the emojis. |

The sequences are the same as in BabelStone Flags: two regional indicators for a country (🇰🇪), or a black flag with
tag characters for a subdivision (`US-OH` = `1F3F4 E0075 E0073 E006F E0068 E007F`). Software without colour font
support shows a waving flag with the code on it, as in the original.

## Web pages

Copy the folder `dist/web/` to the site, and:

```html
<link rel="stylesheet" href="web/flags-revamp.css">
<style>body { font-family: "Flags Revamp", sans-serif }</style>
```

Browsers fetch only the files that a page uses. In Chromium, English text takes about 50 KB, Ukrainian 100 KB, text with
a smiley 200 KB, and country flags add 580 KB, instead of 4.8 MB for each style. Emojis joined from several characters
(👩‍🚀) are in one file of 580 KB. Letters that come from two files, such as "Če", lose their kerning.

## Building

```sh
pip install -r requirements.txt
python build.py && python web.py && python demo.py
python tests/test_font.py
python tests/test_styles.py
python tests/test_emoji.py  # every emoji, in every spelling
python tests/test_text.py   # shapes text in every script and compares it with the Noto fonts
python tests/test_text.py Bold   # or Italic, BoldItalic; test_emoji.py takes a file name
```

`node tests/render.js DIR && python tests/compare.py DIR` (needs Playwright, Pillow and NumPy) compares each glyph
with its source picture. `python tests/audit.py DIR` does the same for the shapes at 1080 pixels high
and pictures the worst place of every flag in `DIR/sheet.png`; look at that sheet after changing the conversion.

`python tests/test_web.py DIR` compares `dist/web/` with the whole fonts in a browser, and checks what pages fetch.
`python tests/audit_emoji.py DIR` compares every emoji with Noto Color Emoji in a browser.

`source/emoji/NotoColorEmoji-Yellow.ttf` is a part of the published `NotoColorEmoji-Regular.ttf` (without skin tones
and flags), written by `python emoji.py FILE`.

A font can have 65,535 glyphs, and every colour of a picture takes one. Some 3,000 are free. If more are needed, raise
the numbers in `STEPS` in `emoji.py`.

To add a flag, put `CODE.svg` in `flags/` and an entry in `flags.json`.

## Limits

- COLR version 0 has only solid colours, so gradients are drawn in steps, finer on
  large shapes. The steps can show when an emoji is drawn very large.
- Details smaller than 2 of the font's 2048 units are left out, and lines about that thin can merge. The sea on
  Nicaragua's flag is the main case.
- HM and EA show the flags of Australia and Spain, and DG shows the flag of the British Indian Ocean Territory.
- NC shows the FLNKS (Kanak) flag. New Caledonia also flies the flag of France.

- A stray vowel mark or joiner outside a word may be placed slightly differently than in the Noto fonts.

## Licence

The fonts are under the [SIL Open Font License 1.1](OFL.txt). "BabelStone" is a Reserved Font Name, so modified
fonts must not use it as their name; that is why this one is called Flags Revamp. It is not made or endorsed by
Andrew West.

The text is from the Noto fonts in `source/noto/`, Copyright 2022 The Noto Project Authors
(<https://github.com/notofonts>), under the same licence. Noto is a trademark of Google LLC.

The emojis are from Noto Color Emoji and, for software without colour fonts, Noto Emoji, Copyright 2013-2026 Google LLC,
under the same licence. `emoji-test.txt` is Unicode's, under the [Unicode License](https://www.unicode.org/license.txt).

The pictures in `flags/` come from Wikimedia Commons, directly or through the public-domain packages
[svg-country-flags](https://github.com/hjnilsson/country-flags) and
[region-flags](https://github.com/google/region-flags). `flags.json` gives the source, Commons file and licence of
each: public domain or CC0, except Mississippi ("copyrighted free use"). Some flags may have legal limits on their
use that are separate from copyright.
