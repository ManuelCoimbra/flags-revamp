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
Google's glossy [Noto 3D](https://design.google/library/noto-3d-emoji-design) set, in yellow only: a skin tone is accepted, but shows the
yellow emoji. The original's own hearts, circles, squares, rainbow, kangaroo and skull gave way to Google's when they are
used by themselves. ©®™‼⁉ℹ☸⚧ are text unless a variation selector (U+FE0F) asks for the emoji.

## Fonts

| File in `dist/` | Use |
| --- | --- |
| `FlagsRevamp.ttf` | Install on a computer. Flags, text and emojis. COLR/CPAL colour tables, and SVG for the flags. |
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

Browsers fetch only the files that a page uses. In Chromium, English text takes about 80 KB, Ukrainian 125 KB, text with
a common smiley 270 KB, and country flags add 590 KB, instead of 13 MB for each style. Emojis joined from several characters
(👩‍🚀) are in one file of 2.2 MB. Letters that come from two files, such as "Če", lose their kerning.

`dist/picker.html` is a page to search for a flag or an emoji, in English or Portuguese, and copy it. It needs `picker.js` and
`web/` beside it. The names come from [emojibase](https://emojibase.dev) (MIT) and [Unicode CLDR](https://cldr.unicode.org)
(Unicode License).

## Building

```sh
pip install -r requirements.txt
python build.py && python web.py && python demo.py && python picker.py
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
`node tests/test_picker.js DIR` searches and copies in the picker.
`python tests/audit_emoji.py DIR` compares every emoji with the picture it was traced from, in a browser.

Google publishes Noto 3D as pictures. `python trace_emojis.py` fetches them and turns each into shapes of about 18 colours,
in `source/emoji/Noto3D.zip`. A font can hold pictures, too, but Qt and Pango then showed nothing of the font but the
emojis: no flags and no text. The script needs [potrace](https://potrace.sourceforge.net), SciPy, Pillow and imagequant; building the
fonts does not.

A font can have 65,535 glyphs, and every colour of a picture takes one. If more are needed, lower `COLOURS` in
`trace_emojis.py`.

To add a flag, put `CODE.svg` in `flags/` and an entry in `flags.json`.

## Limits

- COLR version 0 has only solid colours, so gradients are drawn in steps, finer on
  large shapes. The emojis have about 18 colours each. The steps can show when one is drawn very large.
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

The emojis are traced from Google's Noto 3D pictures. Google calls the set
["entirely open source"](https://design.google/library/noto-3d-emoji-design) and free for the creative community to use, but
its site does not name a licence for these pictures. For software without colour fonts there is Noto Emoji, Copyright 2013-2026
Google LLC, under the SIL Open Font License. `emoji-test.txt` is Unicode's, under the [Unicode License](https://www.unicode.org/license.txt).

The pictures in `flags/` come from Wikimedia Commons, directly or through the public-domain packages
[svg-country-flags](https://github.com/hjnilsson/country-flags) and
[region-flags](https://github.com/google/region-flags). `flags.json` gives the source, Commons file and licence of
each: public domain or CC0, except Mississippi ("copyrighted free use"). Some flags may have legal limits on their
use that are separate from copyright.
