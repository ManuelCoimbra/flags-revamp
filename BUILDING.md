# Building Flags Revamp

```sh
pip install -r requirements.txt
python build.py && python web.py && python picker.py && python test_page.py && python translate.py
python tests/test_font.py
python tests/test_styles.py
python tests/test_emoji.py  # every emoji, in every spelling
python tests/test_text.py   # shapes text in every script and compares it with the Noto fonts
python tests/test_text.py Bold   # or Italic, BoldItalic; test_emoji.py takes a file name
```

GitHub runs the font, page and map tests on every pull request (`.github/workflows/tests.yml`). The browser tests need
`npm install --no-save playwright && npx playwright install chromium`, and `pictures.py` is run after a change to a font.

`node tests/render.js DIR && python tests/compare.py DIR` (needs Playwright, Pillow and NumPy) compares each glyph
with its source picture. `python tests/audit.py DIR` does the same for the shapes at 1080 pixels high
and pictures the worst place of every flag in `DIR/sheet.png`; look at that sheet after changing the conversion.

`python tests/test_web.py DIR` compares `dist/web/` with the whole fonts in a browser, and checks what pages fetch.
`python tests/test_firefox.py FIREFOX` draws every emoji and flag in Firefox, with `dist/web/` and with the whole font. Firefox
chooses among those files in its own way, so run it, too, after changing how they are cut.
`node tests/test_picker.js DIR` searches and copies in the picker.

`tests/windows_text.cpp` draws a line with Windows' own text engines, DirectWrite and GDI (`x86_64-w64-mingw32-g++-posix -std=c++17 -static
windows_text.cpp -ld2d1 -ldwrite -lgdi32 -luser32 -lole32 -luuid`). In Wine 9 flags of countries and emojis have their colours; flags of
regions and joined emojis fall apart there with every font.
`python tests/audit_emoji.py DIR` compares every emoji with the picture it was traced from, in a browser.

Google publishes Noto 3D as pictures. `python trace_emojis.py` fetches them and turns each into shapes of about 18 colours,
in `source/emoji/Noto3D.zip`. A font can hold pictures, too, but Qt and Pango then showed nothing of the font but the
emojis: no flags and no text. The script needs [potrace](https://potrace.sourceforge.net), SciPy, Pillow and imagequant; building the
fonts does not.

A font can have 65,535 glyphs (this one has 26 to spare), and every colour of a picture takes one. Equal shapes in the flags share theirs, and shapes of one
colour join when nothing between them is in the way (`painting.py`). If more are needed, lower `COLOURS` in
`trace_emojis.py`. Skin tones take one glyph each: Google draws all tones on the same outlines, so they are the yellow
emoji's shapes in other colours. COLR version 0 has room for 65,535 layers. It holds the tones of single characters and of
some other people; `colr.py` puts the others in COLR version 1, with the yellow emoji in version 0.

To add a flag, put `CODE.svg` in `flags/` and an entry in `flags.json`. With `"redrawn": true` it replaces a flag of the
original font. The tree of `NF.svg` was repaired by hand: the Commons file has a green block among the branches.
`draw_flags.py` draws eight flags after their official descriptions, with parts of public-domain ones; change them there.

`index.html`, `map.html`, `play.html`, `picker.html` and `test.html` in `dist/` are written by hand, and share the colours, the bar and the buttons of
`site.css`. `translate.py` writes the menu and the list of languages into each of them. `picker.py` writes the names of the flags and emojis,
from [emojibase](https://emojibase.dev) (MIT) and [Unicode CLDR](https://cldr.unicode.org) (Unicode License), and `test_page.py`
the pictures of how the samples should look. `translate.py` makes the pages in Portuguese (of
Portugal and of Brazil), Spanish, Catalan and Basque from the English ones and `translations/`, and stops at any text that has changed.
`node tests/test_pages.js DIR` opens the website, the picker, the test page and the games in every language.

`play.py` writes `dist/play.js`, what the games of `play.html` ask about: countries, capitals, populations and regions, from `dist/atlas/facts.js` and the
names of the map. Run it after those change. Its `COVER` says where a flag has its own name written on it, so that the games can hide it;
a new flag with a name needs a line there. `node tests/test_play.js DIR` plays every game and pictures the covered flags.

`node tests/test_speed.js` opens every page as an older phone on 4G does, turns the globe, opens Portugal and plays, and stops when a page
fetches more or takes longer than its budget at the top of the file. Run it with nothing else going on. Two things keep the pages light:
`site.woff2`, a small font that `web.py` cuts for the language menu, the front page and the signs of the games (the flags it holds are in `SITE`),
and `content-visibility`, which leaves the fonts of what is far below until the page is scrolled there.

`python build.py --pictures FILE` writes a font with the flags and emojis but no text (14 MB), for programs that add it to
their own fonts. Its outlines have fewer points (`slim.py`), which shows only above some 200 pixels. It is made from
`dist/FlagsRevamp.ttf` and not kept here.

`python release.py` packs the files of a release; [RELEASING.md](RELEASING.md) has the steps.

## What was added to BabelStone Flags

- all 75 "Unsupported ISO 3166-1 Country Codes" listed on the BabelStone page (AI to ZM)
- the 5 other emoji regions it lacked: Ascension Island (AC), Diego Garcia (DG), Ceuta and Melilla (EA),
  Canary Islands (IC) and Tristan da Cunha (TA)
- the 38 US states it lacked, plus US-AS, US-GU, US-MP and US-VI
- the 10 Canadian provinces and territories it lacked
- the 15 German states and 17 Swiss cantons it lacked
- the 27 Brazilian states with the Federal District, the 15 regions of Spain it lacked with Ceuta and Melilla, 15 of Italy,
  the Azores and Madeira
- a proposed flag for the Levant (Levantine Arabic), at the private code point U+10F000. It is not official.
  [u/AhmedMaherI](https://www.reddit.com/r/vexillology/comments/7ovg5o/a_united_levant_flag/) designed it and allowed its use here under
  the Open Font License (26 December 2026); the drawing here is a redrawing

The original sequences are unchanged, and so are its flags, but for the 28 marked `redrawn` in `flags.json`. Those had lost their
outlines or small parts (Serbia, California and others), had rough shapes (Malaysia, Brazil, Malta) or
wrong colours (the rays of Arizona were blue). Argentina, Arizona and Northern Ireland also got the proportions of their sources. Its ASCII letters gave way to Noto Sans, and its hearts, circles, squares,
rainbow, kangaroo and skull to Google's when they are used by themselves.

A flag is two regional indicators for a country (🇰🇪), or a black flag with tag characters for a region
(`US-OH` = `1F3F4 E0075 E0073 E006F E0068 E007F`), as in the original. Software without colour fonts shows a waving flag with the
code on it.

The scripts besides Latin, Greek and Cyrillic are Arabic, Armenian, Bengali, Canadian Aboriginal syllabics, Cherokee, Devanagari,
Ethiopic, Georgian, Gujarati, Gurmukhi, Hebrew, Kannada, Khmer, Lao, Malayalam, Mongolian, Myanmar, N'Ko, Oriya, Sinhala, Tamil,
Telugu, Thaana, Thai, Tibetan (Noto Serif) and Tifinagh. Noto has italics for Latin, Greek and Cyrillic only, and no bold for
Mongolian, N'Ko and Tifinagh; those use the nearest style.

`FlagsRevamp.ttf` has COLR/CPAL colour tables, and SVG for the flags. The other files have COLR/CPAL only.

## Limits

- COLR version 0 has only solid colours, so gradients are drawn in steps, finer on
  large shapes. The emojis have about 18 colours each. The steps can show when one is drawn very large.
- Software that knows only COLR version 0 shows about half of the skin tones in yellow: those of couples and of many
  people with a gender, a job or a sport. Browsers know version 1, except for older ones and maybe Safari.
- Details smaller than 2 of the font's 2048 units are left out, and lines about that thin can merge. The sea on
  Nicaragua's flag is the main case.
- HM and EA show the flags of Australia and Spain, and DG shows the flag of the British Indian Ocean Territory.
- NC shows the FLNKS (Kanak) flag. New Caledonia also flies the flag of France.
- A stray vowel mark or joiner outside a word may be placed slightly differently than in the Noto fonts.
- Letters that come from two of the web files, such as "Če", lose their kerning.

## The towns fonts (a trial)

`FlagsRevampTowns.ttf` is a separate font, because the main one has almost no room left for more glyphs. It has the 308
municipalities of Portugal. Their look can still change.

```sh
python3 draw_towns.py        # draws towns/*.svg
python3 parishes.py          # draws parishes/*.svg
python3 overseas.py          # draws towns-overseas/*.svg
python3 build_towns.py       # makes dist/FlagsRevampTowns.ttf, FlagsRevampParishes*.ttf, FlagsRevampOverseasTowns.ttf and FlagsRevampRegions.ttf
python3 tests/test_towns.py && node tests/test_towns.js
python3 atlas.py             # makes dist/atlas/, dist/map-arms.webp and dist/map-overseas.webp
python3 translate.py
node tests/test_pictures.js      # every flag saved as a picture against the font, and the buttons for it
python3 bundle.py COPY && node tests/test_bundle.js COPY   # the map in a copy with few files, for hosts that limit their number
node tests/test_map.js DIR       # or, some at a time: node tests/test_map.js DIR 1/6, 2/6 …
```

- A flag is a black flag with the tag characters of `pt` and the number that the statistics office gives the place:
  `pt1512` is Setúbal, and `pt151103`, a parish, is Quinta do Conde. Unicode does not list these, so other fonts show a black flag.
- Where both fonts are used, name this one first: `font-family: "Flags Revamp Towns", "Flags Revamp"`. Flags Revamp
  answers a code that it does not know with a black flag.
- The arms are our own drawings after the official descriptions; `towns.json` names those. They are checked by eye
  against published pictures, which are not in this repository. The descriptions do not fix the shades of the colours.
- `portugal.py` has a line or a function for each municipality, by number. `draw_towns.py` holds the shields, crowns,
  layouts and the first eleven; `charges.py`, `figures.py` and `horses.py` the people, animals and things on them;
  `scrolls.py` the scrolls; `metals.py` the shine of gold and silver.
- The shine is a gradient (COLR version 1). Programs that only know version 0 show the same shapes in flat gold and silver.
- Caldas da Rainha uses arms that were never approved, so there is no official description of them.
- `build_towns.py` needs some ten seconds of computing for each new or changed town and keeps the results in `.cache/`. It
  also makes `dist/towns/`, a small font for each district, which the map fetches when it shows one of its towns, and
  one for each country overseas.
- The districts of Portugal have no flags: on the map, each wears the one of its capital.
- The gold letters of Horta are from [Cinzel](https://github.com/NDISCOVER/Cinzel), and those
  around the shield of Elvas from [Libre Bodoni](https://github.com/googlefonts/Libre-Bodoni), under the same licence as Belleza.
- The letters on the scrolls are from [Belleza](https://github.com/etunni/belleza), under the SIL Open Font License
  (`source/belleza/OFL.txt`).

### Catalan and Basque lands

`python3 lands.py FOLDER` writes their borders, across the borders of states (see the top of `lands.py` for the files it needs).
In Catalonia, Valencia, the Balearic Islands, the Basque Autonomous Community and Navarre, the parts are the comarques and the like of `source/lands/comarques.txt`;
land that belongs to no municipality, such as the Bardenas Reales, goes to the one that has most of its border.
It also writes the municipalities, 2,534 of them, with the same lines (`source/lands/towns-*.json`), and `atlas.py` puts them in a file for each
part (`dist/atlas/XL-CT.js`), which the map fetches when a comarca opens. Their names for the search are in `dist/atlas/parishes.js`. They have no flags yet.

### Facts on the cards

`python3 facts.py` writes `dist/atlas/facts.js`, the capital, people and area of each country and first-level region, from
Wikidata's answers kept in `source/facts.json` (CC0); `python3 facts.py --fetch` asks again.

### Parishes

The fonts `FlagsRevampParishes*.ttf` are for the parishes of Portugal. There are 3,259, and a font has room for about 700: it can
hold 65,535 layers of colour, and a flag has some 93. So there is a font for each part of the country: Minho, Porto, Viseu, Guarda,
Centre, South and Islands. `PARISHES` in `build_towns.py` says which districts each has, so that a parish never moves to another
font, and `build_towns.py` makes those that have a parish that is drawn. To use several, name them one after the other, as with
the towns. `parishes.json` lists those that are drawn, and `parishes.py` draws them, in the same way as
the municipalities: our own drawings after the official descriptions, compared by eye with published pictures. Many parishes,
mostly those joined in 2013, have no arms that are known.

The map has all 3,259 with their borders. `atlas.py` puts them in a file for each district (`dist/atlas/PT-15.js`), which the
map fetches when a municipality opens, with the arms in `dist/arms/`; `dist/atlas/parishes.js` has only the names, for the search.

### Towns of the former colonies

`FlagsRevampRegions.ttf` has the regions that Flags Revamp has no room for, from `regions/` and `regions.json`. It has 910 so far: all of
Japan, Sweden, Australia and the Netherlands (with Friesland in the main font), most of Ethiopia, all of Ukraine, Colombia, South Korea, Bolivia, Belarus, Russia, Malaysia, Lithuania and Liberia, nine of the ten states of South Sudan, the British Antarctic Territory, nearly all of Thailand, Ecuador and Panama, all provinces of Argentina, and parts of Myanmar, Mongolia, Malta, Latvia, Moldova, Hungary (with its cities), El Salvador, Costa Rica, Albania, Finland, Norway, Denmark, Chile, Mexico, Venezuela, Paraguay, Uruguay, Italy, France, French Guiana, Pakistan and the counties of Great Britain. Nineteen counties are traced from the official pictures of the UK Flag Registry, which are free to reuse, with `trace_flags.py`. Where no picture is free for all, `draw_regions.py` (with `draw_sweden.py`, `draw_russia.py`, `draw_africa.py`, `draw_counties.py` and `draw_lands.py`) draws the flag after the law that describes it. `trace_pictures.py`, with `source/traced.json`, traces official pictures of flags that have no copyright: the laws of Moldova and Romania leave the symbols of the state and of its parts out. `python3 build_towns.py regions` makes only this font, and `python3 list_regions.py` the list of its flags for the home page.

`FlagsRevampOverseasTowns.ttf` has 144 cities, towns and villages that were given arms while Portugal ruled them: 53 in
Angola, 13 in Cabo Verde, 9 in Guinea-Bissau, 3 in India, 2 in Macau, 61 in Mozambique, 2 in São Tomé and Príncipe and
1 in East Timor.

- These are historical flags. The names and mottoes on the scrolls are those of the time, and many places now have other
  names and other symbols. `overseas.json` gives both names, and the text that describes the arms.
- A code is today's country and four letters of the name of then: `aonlis` is Nova Lisboa, today Huambo. The letters are
  our own choice. ISO 3166-2 has no code of four letters, so none of them is also a province.
- Where the official text and the published picture differ, the drawing follows the text: the field of Teixeira Pinto
  is blue, not black. No picture of Ribeira Brava was found, so that one is from the text alone.
- Four villages in Angola (Cuimba, Santa Cruz, Noqui, Mucaba) use a later version for which no official text was found.
- `overseas.py` has a line for each town, by code, and `tropics.py` the animals, plants and things on them.
- To use all three fonts: `font-family: "Flags Revamp Towns", "Flags Revamp Overseas Towns", "Flags Revamp"`.
- The font also has the arms of the eight territories (1935), the flags that F. P. de Almeida Langhans proposed for them in 1965, which
  were never approved, and the flag of Macau's government: `territories.py`.
- On the map, old and new are kept apart: today's countries have no colonial towns, which are under "Colonial past" (`PAST` in
  `atlas.py` has the last year of each colony). There a town fills today's municipality around it, since borders of colonial times
  were not found as data, and no provinces are shown, since today's are not those of that time.

## The map

`dist/map.html` goes from the world to its countries, their parts and the towns in them. `dist/map-view.js` draws it.

- The borders are in `source/borders/` and `source/caop/`; their readmes say where they are from. `borders.py` makes the first.
- `nuts.py` writes `dist/atlas/nuts.js`, the NUTS I, II and III of Portugal that the map lays over its municipalities when asked (CAOP 2025 © Direção-Geral do Território, CC BY 4.0).
- `atlas.py` writes `dist/atlas/`: `tree.js` has every place and flag, `names-*.js` the names in each language, and the others the
  borders, which the page loads when it needs them. A new country with parts needs a line in `borders.py` and its file.
- Every country is divided into its first level of today, except those that have none or are too small, such as Monaco. Regions
  that ISO 3166-2 does not list yet have codes of our own that begin with `X` after the country: `AO-XIB`.
- Antarctica is divided into the claims of seven countries and Marie Byrd Land, which nobody claims (`CLAIMS` in `borders.py`). Those of Argentina,
  Chile and the United Kingdom overlap: each has a third of the area there, inside its own claim, and the card says so. All but the British part
  wear a flag the font has already (`WEARS` in `atlas.py`). The globe paints Antarctica as seen from below, on a cap of its own (`paintIce`).
- `flag_fit.py` takes each flag in the font apart into cloth and charges. The page lays the cloth over the land in its own shares (Canada
  stays 1:2:1) and the charges in their own size; what does not fit is cut at the coast. One flag runs over the mainland and its islands,
  except where they are very far away (`FAR`). `CUT`, `COVER` and `LAID` list flags that are used as a whole picture, `FRAME` borders.
  A sign that has no room is left out (end of `settle`), as Georgia's small crosses are: the real flag is on the card.
- Flags have straight lines, on the globe too; only on lands as large as Russia (`BENT`) they bend with it (`lay`). They stand
  upright, crosses have their middle on the land where there is room (`seat`), and only `TURN` leans a flag, on long lands such as Chile.
  A field in the corner, such as the Union Jack, stays whole (`settle`): in the land's own corner where there is one, as in South
  Australia, and otherwise out to the coast.
  In the view of one part of the world, a country that
  goes far beyond it wears its flag on the part that can be seen (`cutOf`): Russia in Europe shows all three stripes, straight.
- The world opens as a globe that turns under the finger (WebGL 2, "The globe" in `map-view.js`), or flat: "Globe | Flat" chooses, and the
  browser remembers it. Without WebGL 2 only the flat map is there.
- `bundle.py COPY` puts the small files of the map together in `COPY/packs/`, for places that allow only some hundreds of files. `map-view.js` and
  `export.js` look in the packs when the page loads `packs.js` before them; `dist/` itself needs none of this.
- `pictures.py` writes every flag as shapes to `dist/pictures/`, and `dist/export.js` makes SVG, PNG, JPEG or WebP of them. Run it
  after a change to a font.

## Mending the sources

`python3 mend.py` fills the gap that the source font misses between two bars in the sun of Kyrgyzstan. It changes the fonts in `source/` and `dist/` and leaves what is already mended alone. Run it again after putting in a new BabelStone Flags.

## The timeline of the map

The states of the world have the borders of their time, in two files: `dist/atlas/history.js` from 1640 on, and
`history-old.js` from 3000 BC until then, which a page fetches only when such a year is chosen. `python3 history_borders.py FOLDER`
writes both from [OpenHistoricalMap](https://www.openhistoricalmap.org/), whose data is in the public domain (CC0), keeping what it
downloads in `FOLDER`; it needs `mapshaper` (`npm install -g mapshaper`). The coasts are those of `source/borders/world-fine.json`,
the finer map of the world (`python3 borders.py FOLDER world-fine`), which the map also fetches when it is brought closer.

- Which flag each state flew, and from which year, is in `history_flags.py`. A state is plain, with its name, where no flag of its is
  drawn. Before about 1100 there were no flags in today's sense.
- `history.py` draws the old flags into `regions/XH-*.svg`. Those with `map_only` in `regions.json` are in the font of the page alone.
- Of the pictures of Peru, two are changed in form alone: in `PE-MOQ.svg` the transforms are written into the paths (as it was, the lines took minutes to convert), in `PE-LOR.svg` the three fades are twelve steps of plain colour each, since the gradients of this font are only for our own gold and silver.
- `NG-AB.svg` and `NG-KN.svg` are traced by `trace_pictures.py` from the free bitmaps. Of the other pictures of Africa, four are changed: `NG-DE.svg` has its seal traced from the bitmap inside the file, `KE-19.svg` its letters as
  shapes (Liberation Serif), `EG-KFS.svg` no `<symbol>`, and `CV-SM.svg` a fourth green link in the chain, as its emblem has.
- `GAPS`, `BACK` and `MORE` in the two files fill years and states that are missing there.
- Lands of Portugal overseas come from their own files, with their towns, in the years of `ARMS`.

## The fonts for code and for more scripts

`build.py` writes `dist/FlagsRevampMono.ttf` and its bold: `mono_font.py` sets each sign into a cell of one width, and flags and
emojis into two. `python3 more_fonts.py` writes `dist/FlagsRevampScripts.ttf`, the writing systems that the main font has no room
for. SignWriting, Duployan shorthand and Chinese, Japanese and Korean signs are in none of them.
`tests/test_mono.py` and `tests/test_scripts.py` check them.
