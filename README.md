<div align="center">

<img src="dist/brand/flags-revamp-stacked.svg" width="420" alt="">

# Flags Revamp

**The whole world in a font.**<br>
2,693 flags · every emoji in every skin tone · text in more than 25 scripts

### 🌐 [Open the website](https://manuelcoimbra.github.io/flags-revamp/)

<a href="https://manuelcoimbra.github.io/flags-revamp/dist/map.html"><img src="images/globe.webp" width="420" alt="A turning globe on which every country wears its flag"></a>

[Website](https://manuelcoimbra.github.io/flags-revamp/) · [Find and copy](https://manuelcoimbra.github.io/flags-revamp/dist/picker.html) · [Flag map](https://manuelcoimbra.github.io/flags-revamp/dist/map.html) · [Test your device](https://manuelcoimbra.github.io/flags-revamp/dist/test.html)

[Install](#install) · [On a website](#use-it-on-a-website) · [The flag map](#the-flag-map) · [What is in it](#what-is-in-it) · [How it is made](BUILDING.md)

</div>

Most fonts stop at the country flags, and Windows shows none at all. This one goes on: to Ohio, Geneva and Hokkaido, and in Portugal
down to every town hall and, step by step, to the parishes.

![Flags, emojis and text set in Flags Revamp](images/preview.png)

## What is in it

| | |
| --- | --- |
| 🌍 **Countries** | Every country and territory, and flags such as the rainbow and pirate flags |
| 🗺️ **Regions** | All states of the US, Brazil, Germany, Austria and Australia, all of Canada, Switzerland, Spain, Italy and the Netherlands, the 47 prefectures of Japan, the 21 counties of Sweden, all provinces of Argentina, all of Ukraine, Colombia, South Korea, Bolivia, Belarus, Russia, Malaysia and Lithuania, nearly all of Thailand, Ecuador and Panama, many regions of Myanmar, Mongolia, Malta, Latvia, Albania, Finland, Norway, Denmark, Chile, Mexico, Venezuela, Paraguay and Uruguay, and more in Ethiopia, the United Kingdom (32 historic counties), France, Pakistan and elsewhere |
| 🏰 **Towns** | All 308 municipalities of Portugal and 144 towns of its former colonies, their arms drawn by us after the law that describes them |
| ⛪ **Parishes** | The first 953 of Portugal's 3,259 parishes, drawn by us in the same way. The districts of Setúbal, Lisbon, Porto, Braga, Aveiro, Leiria and Santarém are done, as far as their arms are known |
| 😀 **Emojis** | All 1,665, glossy, after Google's Noto 3D, and 2,040 more for the five skin tones |
| ✍️ **Text** | Noto Sans in Regular, Bold, Italic and Bold Italic. Chinese, Japanese and Korean are not included |

It began as [BabelStone Flags](https://www.babelstone.co.uk/Fonts/Flags.html) 4.13 by Andrew West, with the 226 flags that were
missing there and 27 of its flags drawn anew in full detail.

## The flag map

Open `dist/map.html` and turn the world with a finger. Every country wears its flag, and a tap opens its states, then its towns, and in Portugal its parishes.

![Europe, the United States, Brazil, Australia, Japan and the district of Lisbon, each place filled with its flag](images/maps.webp)

- **Globe or flat**, as you like. Almost every country is divided into its regions of today.
- **Flags that look right:** upright, with their real proportions, one flag over a land and its islands.
- **Save flags as pictures:** SVG, PNG, JPEG or WebP, up to 4,096 pixels wide.
- **Then and now stay apart:** the colonial past has a map of its own.
- **In six languages**, and made to run on older phones too.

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

Download the folder `dist/` to open these in a browser. All are also in Portuguese, Brazilian Portuguese, Spanish, Catalan and Basque.

| Page | What it does |
| --- | --- |
| `index.html` | The website, where you can type with the font |
| `map.html` | The flag map |
| `picker.html` | Find a flag or an emoji, copy it, or save a flag as a picture |
| `test.html` | Checks how the font looks on your device |

## Files in `dist/`

| File | For |
| --- | --- |
| `FlagsRevamp.ttf`, `-Bold`, `-Italic`, `-BoldItalic` | Computers |
| `web/` | Websites |
| `FlagsRevampRegions.ttf` | 812 more regions: Japan, Sweden, Ukraine, Russia, Thailand, Argentina, Colombia, South Korea, Mexico, Australia, the Netherlands, Ethiopia, Liberia, South Sudan and others. The main font has no room left |
| `FlagsRevampParishesMinho.ttf`, `…Porto`, `…Viseu`, `…Centre`, `…South` | The first 953 parishes of Portugal, out of 3,259, in a font for each part of the country |
| `FlagsRevampTowns.ttf`, `FlagsRevampOverseasTowns.ttf` | Portugal's municipalities, and the towns and territories of its former colonies |
| `FlagsRevampOnly.ttf` | Flags without text or emojis, to add to a program's own fonts |
| `FlagsRevampPUA.*` | Flags as single Private Use Area characters, listed in `PUA_Mappings.txt`, for software without ligatures |
| `*.woff2`, `*.woff` | Websites that want one file for each style |
| `OFL.txt`, `LICENSES.txt` | The licences of the fonts and of the picker's names |

## What comes next

These are plans, without dates yet:

- **A font for coding:** every letter equally wide, with the flags and emojis built in.
- **More scripts:** writing systems that are still missing, in an extra font.
- **The remaining flags:** more regions of the world, more historic counties of the United Kingdom, and more of Portugal's parishes.
- **Catalan and Basque lands:** the map now shows each whole; their comarques and towns come next, and then the regions of France.
- **A timeline:** The flag map now has a slider from 1640 to today, with the borders of the time for Europe, and the lands Portugal ruled; the rest of the world comes next.
- **Facts about each place:** the map now shows capital, population and area; history and what makes it special come next.
- **Perfect border drawings:** finer and more exact borders and coastlines on the flag map.

## Good to know

- Older programs show about half of the skin tones in yellow: those of couples and of many people with a job or a sport.
  Hands and faces have their tones everywhere that colour fonts work.
- Emojis are made of flat colours, so steps can show when one is very large.
- ©®™‼⁉ℹ☸⚧ are text, unless a variation selector (U+FE0F) asks for the emoji.
- The Levantine flag, designed by [u/AhmedMaherI](https://www.reddit.com/r/vexillology/comments/7ovg5o/a_united_levant_flag/), is a proposal, not an official flag. It is at U+10F000, a private character that shows only in this font.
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

The Levantine flag is a design by u/AhmedMaherI, used with their permission under the same licence.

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

The borders on the maps, also in the pictures above, are from Natural Earth, geoBoundaries, the Portuguese Direção-Geral do Território,
© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and others.
[`dist/atlas/borders.txt`](dist/atlas/borders.txt) and the foot of the map give their licences.
