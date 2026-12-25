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
Thaana, Thai, Tibetan (Noto Serif) and Tifinagh. There is one weight, Regular. Chinese, Japanese and Korean are not
included.

## Fonts

| File in `dist/` | Use |
| --- | --- |
| `FlagsRevamp.ttf` | Install on a computer. COLR/CPAL and SVG colour tables. |
| `FlagsRevamp.woff2`, `.woff` | Web pages. COLR/CPAL only. |
| `FlagsRevampPUA.*` | One Private Use Area character per flag, for software without ligatures. See `PUA_Mappings.txt`. |
| `FlagsRevampOnly.ttf` | Flags without text, to add to a program's own fonts. |
| `index.html` | Shows the added flags. |

The sequences are the same as in BabelStone Flags: two regional indicators for a country (🇰🇪), or a black flag with
tag characters for a subdivision (`US-OH` = `1F3F4 E0075 E0073 E006F E0068 E007F`). Software without colour font
support shows a waving flag with the code on it, as in the original.

## Building

```sh
pip install -r requirements.txt
python build.py && python demo.py
python tests/test_font.py
python tests/test_text.py   # shapes text in every script and compares it with the Noto fonts
```

`node tests/render.js DIR && python tests/compare.py DIR` (needs Playwright, Pillow and NumPy) compares each glyph
with its source picture. `python tests/audit.py DIR` does the same for the shapes at 1080 pixels high
and pictures the worst place of every flag in `DIR/sheet.png`; look at that sheet after changing the conversion.

To add a flag, put `CODE.svg` in `flags/` and an entry in `flags.json`.

## Limits

- COLR version 0 has only solid colours, so gradients are drawn in fine steps.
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

The pictures in `flags/` come from Wikimedia Commons, directly or through the public-domain packages
[svg-country-flags](https://github.com/hjnilsson/country-flags) and
[region-flags](https://github.com/google/region-flags). `flags.json` gives the source, Commons file and licence of
each: public domain or CC0, except Mississippi ("copyrighted free use"). Some flags may have legal limits on their
use that are separate from copyright.
