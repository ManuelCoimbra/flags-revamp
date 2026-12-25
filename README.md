# babelstone-revamp

**Flags Revamp** is a modified version of [BabelStone Flags](https://www.babelstone.co.uk/Fonts/Flags.html)
4.13 by Andrew West that adds the flags it does not support yet:

- all 75 "Unsupported ISO 3166-1 Country Codes" listed on the BabelStone page (AI to ZM)
- the 5 other emoji regions it lacked: Ascension Island (AC), Diego Garcia (DG), Ceuta and Melilla (EA),
  Canary Islands (IC) and Tristan da Cunha (TA)
- the 38 US states it lacked, plus US-AS, US-GU, US-MP and US-VI
- the 10 Canadian provinces and territories it lacked

Every flag emoji for a country or region now has a glyph. The original glyphs and sequences are unchanged.

## Fonts

| File in `dist/` | Use |
| --- | --- |
| `FlagsRevamp.ttf` | Install on a computer. COLR/CPAL and SVG colour tables. |
| `FlagsRevamp.woff2`, `.woff` | Web pages. COLR/CPAL only. |
| `FlagsRevampPUA.*` | One Private Use Area character per flag, for software without ligatures. See `PUA_Mappings.txt`. |
| `index.html` | Shows the added flags. |

The sequences are the same as in BabelStone Flags: two regional indicators for a country (🇰🇪), or a black flag with
tag characters for a subdivision (`US-OH` = `1F3F4 E0075 E0073 E006F E0068 E007F`). Software without colour font
support shows a waving flag with the code on it, as in the original.

## Building

```sh
pip install -r requirements.txt
python build.py && python demo.py
python tests/test_font.py
```

`node tests/render.js DIR && python tests/compare.py DIR` (needs Playwright, Pillow and NumPy) compares each glyph
with its source picture. Differences up to about 30 come from thin lines and edges that fall between pixels.

To add a flag, put `CODE.svg` in `flags/` and an entry in `flags.json`.

## Limits

- COLR version 0 has only solid colours, so gradients become their average colour.
- Details smaller than about 1/35 of a pixel at 48 px are left out.
- HM and EA show the flags of Australia and Spain, and DG shows the flag of the British Indian Ocean Territory.
- NC shows the FLNKS (Kanak) flag. New Caledonia also flies the flag of France.

## Licence

The fonts are under the [SIL Open Font License 1.1](OFL.txt). "BabelStone" is a Reserved Font Name, so modified
fonts must not use it as their name; that is why this one is called Flags Revamp. It is not made or endorsed by
Andrew West.

The pictures in `flags/` come from Wikimedia Commons, directly or through the public-domain packages
[svg-country-flags](https://github.com/hjnilsson/country-flags) and
[region-flags](https://github.com/google/region-flags). `flags.json` gives the source, Commons file and licence of
each: public domain or CC0, except Mississippi ("copyrighted free use"). Some flags may have legal limits on their
use that are separate from copyright.
