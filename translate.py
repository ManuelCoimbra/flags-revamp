#!/usr/bin/env python3
"""Write the website, the picker and the test page in other languages, from the English pages in dist/ and translations/.

Each text in translations/ has to be in its page exactly once, so a text that changes in English stops this until its
translations are changed, too. Also puts the links between the languages into the English pages.
"""
import json
import re
from pathlib import Path

from picker import CACHE, territories
from test_page import SAMPLES

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
PAGES = {"site": "index", "picker": "picker", "test": "test", "map": "map", "play": "play"}
region = lambda code: "\U0001F3F4" + "".join(chr(0xE0000 + ord(c)) for c in code) + "\U000E007F"
LANGUAGES = {"en": ("🇺🇸", "English"), "pt": ("🇵🇹", "Português"), "pt-BR": ("🇧🇷", "Português (Brasil)"), "es": ("🇪🇸", "Español"),
             "ca": (region("esct"), "Català"), "eu": (region("espv"), "Euskara")}
LINKS = "<!-- languages -->", "<!-- /languages -->"
BAR = "<!-- menu -->", "<!-- /menu -->"
MENU = [("Flags", "index", "#flags"), ("Map", "map", ""), ("Play", "play", ""), ("Find and copy", "picker", ""), ("Roadmap", "index", "#next"), ("Test your device", "test", "")]
PLACES = {"Ethiopia": "ET", "Greece": "GR", "Ukraine": "UA", "Saudi Arabia": "SA", "Israel": "IL", "India": "IN", "Bangladesh": "BD",
          "Sri Lanka": "LK", "Thailand": "TH", "Laos": "LA", "Cambodia": "KH", "Myanmar": "MM", "Armenia": "AM", "Georgia": "GE",
          "Maldives": "MV", "Bhutan": "BT", "Vietnam": "VN"}
# Texts that are the same in every language, but not in every page
FIXED = {
    "site": {},
    "picker": {'aria-pressed="${!query && t === tab}">${t}</button>': 'aria-pressed="${!query && t === tab}">${GROUPS[t]}</button>',
               ": grid(tab, mine))": ": grid(GROUPS[tab], mine))"},
    "test": {},
    "map": {},
    "play": {},
}
# The language's names go first; the English ones, and Portugal's in Brazil, can still be searched for.
SWAP = """<script>
{
const NAMES = %s, COUNTRY = new Map(ITEMS.filter(i => i[2] === "Countries").map(i => [i[1], NAMES(i)[0] || i[1]]));
for (const i of ITEMS) {
  const [name, words] = NAMES(i);
  if (name) [i[1], i[4], i[5], i[7]] = [name, i[1], `${i[5]} ${i[4]} ${words || ""}`, name === i[7] ? i[4] : i[7]];
  if (i[2] === "Regions") i[6] = COUNTRY.get(i[6]) || i[6];
}
}
</script>
"""
SOURCES = {"pt": "i => [i[4]]", "pt-BR": "i => [i[7] || i[4]]"}  # other languages have a file of names


def address(page, lang):
    if lang == "en":
        return page + ".html"
    return f"{lang.lower()}.html" if page == "index" else f"{page}-{lang.lower()}.html"


def menu(page, lang, words):
    """The logo and the links to the other pages, for the bar at the top."""
    at = lambda to, part: part if to == page and part else address(to, lang) + part
    return BAR[0] + f'<a class="logo" href="{at("index", "#top")}" aria-label="Flags Revamp"><img src="brand/flags-revamp-badge.svg" width="826" height="332" alt=""></a><nav>' + "".join(
        f'<a href="{at(to, part)}"{" aria-current=page" if to == page and not part else ""}>{words.get(name, name)}</a>' for name, to, part in MENU) + "</nav>" + BAR[1]


def links(page, current, words):
    flag, name = LANGUAGES[current]
    return LINKS[0] + f'<details class="languages"><summary><span aria-hidden="true">{flag}</span><span>{name}</span></summary><div>' + "".join(
        f'<a href="{address(page, lang)}" hreflang="{lang}" lang="{lang}"{" aria-current=page" if lang == current else ""}>'
        f'<span aria-hidden="true">{flag}</span> {name}</a>' for lang, (flag, name) in LANGUAGES.items()) + "</div></details>" + (
        "" if page == "map" else f'<a class="pill" href="{"" if page == "index" else address("index", current)}#get">{words.get("Download", "Download")}</a>') + LINKS[1]


def with_links(text, page, current, words={}):
    for (start, end), new in ((BAR, menu(page, current, words)), (LINKS, links(page, current, words))):
        text, count = re.subn(f"{start}.*?{end}", new, text)
        assert count == 1, page
    return text


def translate(page, text, pairs):
    places = []
    for english, other in pairs.items():
        count = text.count(english)
        assert count == 1, f"{page}: found {count} times: {english}"
        places.append((text.index(english), english, other))
    out, at = [], 0
    for start, english, other in sorted(places):
        assert start >= at, f"{page}: overlaps another text: {english}"
        out += text[at:start], other
        at = start + len(english)
    return "".join(out) + text[at:]


def main():
    used = {json.loads(line.rstrip(",\n"))[2] for line in (DIST / "picker.js").read_text("utf-8").splitlines() if line.startswith('["')}
    hints = {t for name, _, _, hint in SAMPLES for t in (name, hint) if t}
    english = {}
    for page in PAGES.values():
        path = DIST / f"{page}.html"
        english[page] = with_links(path.read_text("utf-8"), page, "en")
        path.write_text(english[page], "utf-8")
    first = None
    for lang in [l for l in LANGUAGES if l != "en"]:
        texts = json.loads((ROOT / f"translations/{lang}.json").read_text("utf-8"))
        first = first or texts
        assert {k: v.keys() for k, v in texts.items()} == {k: v.keys() for k, v in first.items()}, lang
        assert texts["groups"].keys() == used and texts["samples"].keys() == hints, lang
        names = SOURCES.get(lang, "i => LOCAL[i[0]] || []")
        items = '<script src="picker.js"></script>\n'
        swap = items + ("" if lang in SOURCES else f'<script src="names-{lang}.js"></script>\n') + SWAP % names
        as_json = lambda x: json.dumps(x, ensure_ascii=False)
        samples = '<script src="test.js"></script>\n'
        scripts = {
            "index": {items: swap},
            "picker": {items: swap + f"<script>const GROUPS = {as_json(texts['groups'])};</script>\n"},
            "map": {"names-en.js": f"names-{lang}.js"},
            "play": {"names-en.js": f"names-{lang}.js"},
            "test": {samples: samples + "<script>\n{\n" + f"const TEXTS = {as_json(texts['samples'])};\n"
                     "for (const s of SAMPLES) [s.name, s.hint] = [TEXTS[s.name], TEXTS[s.hint] || \"\"];\n}\n</script>\n"}}
        countries = territories(lang)
        for part, page in PAGES.items():
            pairs = {'<html lang="en">': f'<html lang="{lang}">\n<!-- Written by translate.py -->', **texts[part], **FIXED[part], **scripts[page]}
            if part == "site":
                pairs.update({f'"{en}"': as_json(countries[code]) for en, code in PLACES.items()})
            text = translate(page, english[page], pairs)
            for other in PAGES.values():
                text = text.replace(f'href="{other}.html"', f'href="{address(other, lang)}"')
            (DIST / address(page, lang)).write_text(with_links(text, page, lang, texts["menu"]), "utf-8")
        print(lang, *(address(page, lang) for page in PAGES.values()))


if __name__ == "__main__":
    main()
