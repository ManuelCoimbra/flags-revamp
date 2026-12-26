# Flags Revamp

A font with every country's flag, every emoji in every skin tone, and text in more than 25 scripts.

![Flags, emojis and text set in Flags Revamp](images/preview.png)

- **Flags:** all countries and territories, all states of the US, Brazil, Germany and Austria, Canadian provinces and
  territories and Swiss cantons, the regions of Spain, most of Italy's, and others, such as Scotland, Madeira and Kurdistan.
- **Emojis:** all 1,665, glossy, after Google's Noto 3D, and 2,040 more for the five skin tones.
- **Text:** Noto Sans in Regular, Bold, Italic and Bold Italic. Chinese, Japanese and Korean are not included.

It is a modified version of [BabelStone Flags](https://www.babelstone.co.uk/Fonts/Flags.html) 4.13 by Andrew West, with the
226 flags that were missing there, and 27 of its flags drawn anew in full detail.

## Install

1. Download [`FlagsRevamp.ttf`](dist/FlagsRevamp.ttf). For real bold and italics, also download
   [Bold](dist/FlagsRevamp-Bold.ttf), [Italic](dist/FlagsRevamp-Italic.ttf) and [Bold Italic](dist/FlagsRevamp-BoldItalic.ttf).
2. Open each file and choose **Install**.
3. Restart your program and choose the font **Flags Revamp**.

Phones mostly keep to their own fonts. There, the font works on websites and in apps that let you add a font file.

Others see these flags and emojis only if they have the font too, or if your page or program brings it along.

## Use it on a website

Copy the folder [`dist/web/`](dist/web) to your site, and add:

```html
<link rel="stylesheet" href="web/flags-revamp.css">
<style>body { font-family: "Flags Revamp", sans-serif }</style>
```

Browsers fetch only the files that a page uses:

| A page with | fetches about |
| --- | --- |
| English text | 80 KB |
| and a common smiley | 260 KB |
| or country flags | 840 KB |
| or emojis joined from several characters, such as 👩‍🚀 | 2.4 MB |

## Pages

Download the folder `dist/` to open these in a browser:

- `index.html`: the website, where you can type with the font. Also in Portuguese (`pt.html`, and `pt-br.html` of Brazil),
  Spanish (`es.html`), Catalan (`ca.html`) and Basque (`eu.html`).
- `picker.html`: find a flag or an emoji in English or Portuguese, and copy it.
- `test.html`: checks how the font looks on your device.

## Files in `dist/`

| File | For |
| --- | --- |
| `FlagsRevamp.ttf`, `-Bold`, `-Italic`, `-BoldItalic` | Computers |
| `web/` | Websites |
| `FlagsRevampOnly.ttf` | Flags without text or emojis, to add to a program's own fonts |
| `FlagsRevampPUA.*` | Flags as single Private Use Area characters, listed in `PUA_Mappings.txt`, for software without ligatures |
| `*.woff2`, `*.woff` | Websites that want one file for each style |
| `map.html` | A map of the world with every flag, down to the regions, the 308 municipalities of Portugal and 144 towns of its former colonies |
| `OFL.txt`, `LICENSES.txt` | The licences of the fonts and of the picker's names |

## Good to know

- Older programs show about half of the skin tones in yellow: those of couples and of many people with a job or a sport.
  Hands and faces have their tones everywhere that colour fonts work.
- Emojis are made of flat colours, so steps can show when one is very large.
- ©®™‼⁉ℹ☸⚧ are text, unless a variation selector (U+FE0F) asks for the emoji.
- The Levantine flag is a proposal, not an official flag. It is at U+10F000, a private character that shows only in this font.
- Flags Revamp has no room for more flags. Those of the Dutch provinces and of Apulia, Emilia-Romagna, Sardinia, Tuscany and
  Veneto in Italy are in a font of their own, `FlagsRevampRegions.ttf`; the map shows them all.
- Eight flags are our own drawings after the official descriptions: Andalusia, Aragon, Cantabria, Castile and León, Ceuta, Melilla,
  La Rioja and Madeira. Their coats of arms show what the law describes, in shapes that differ from the usual pictures.
- Some territories share a flag: HM shows Australia's, EA Spain's, and DG that of the British Indian Ocean Territory. NC shows
  the Kanak flag; New Caledonia also flies the flag of France.

[BUILDING.md](BUILDING.md) explains how the fonts are made, how to add a flag, and what the limits are.

## Licence

The fonts are under the [SIL Open Font License 1.1](OFL.txt). "BabelStone" is a Reserved Font Name, so modified
fonts must not use it as their name; that is why this one is called Flags Revamp. It is not made or endorsed by
Andrew West.

The text is from the Noto fonts in `source/noto/`, Copyright 2022 The Noto Project Authors
(<https://github.com/notofonts>), under the same licence. Noto is a trademark of Google LLC.

The emojis are traced from Google's Noto 3D pictures, Copyright 2013-2026 Google LLC. Their
[repository](https://github.com/googlefonts/noto-emoji) is under the same licence, and so are
[the fonts](https://github.com/googlefonts/noto-emoji/blob/main/3D/fonts/LICENSE) that Google makes of them. (As of December 2026
its README still gives Apache 2.0 for "most image resources", but the licence file it links to has been the Open Font License
since July 2024.) For software without colour fonts there is Google's Noto Emoji, also under that licence. `emoji-test.txt` is Unicode's, under the [Unicode License](https://www.unicode.org/license.txt).

The pictures in `flags/` come from Wikimedia Commons, directly or through the public-domain packages
[svg-country-flags](https://github.com/hjnilsson/country-flags) and
[region-flags](https://github.com/google/region-flags), or for Brazil, Spain, Italy and the Azores through the npm package
[hata](https://www.npmjs.com/package/hata), which records where each picture is from. Asturias comes from the
[Open Clip Art Library](https://openclipart.org), and `draw_flags.py` draws eight others. `flags.json` gives the source, Commons file and licence of
each: public domain or CC0, except Mississippi ("copyrighted free use"). Some flags may have legal limits on their
use that are separate from copyright.
