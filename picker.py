#!/usr/bin/env python3
"""Write the data of dist/picker.html, a page to search for a flag or an emoji and copy it: dist/picker.js.

Names and search words are in English and Portuguese: emojis and countries from emojibase-data (MIT), regions from
Unicode CLDR (Unicode License). Those are Brazilian; where CLDR has another name for Portugal, that is the one shown, and
both are searched. The files are fetched once, into .cache/names.
"""
import io
import json
import re
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
import emoji
from build import PRIVATE, ROOT, lookup_glyphs

CACHE = ROOT / ".cache/names"
EMOJIBASE = "https://cdn.jsdelivr.net/npm/emojibase-data@18.0.0/{}/compact.json"
CLDR = "https://unicode.org/Public/cldr/48/core.zip"
LANGUAGES = "en", "pt"
TRANSLATED = "es", "ca", "eu"  # languages of the website that get a file of names of their own, from CLDR
FOLDERS = "main", "annotations", "annotationsDerived"  # of CLDR, with names of countries and emojis
GROUPS = {0: "Smileys", 1: "People", 3: "Nature", 4: "Food", 5: "Travel", 6: "Activities", 7: "Objects", 8: "Symbols"}
# Different codes for a flag that is there under another one.
TWICE = {"XE", "XN", "XS", "XW", "GBCYM", "GBYNM", "GBFFL", "GBFYN", "GBBNF", "GBBMG", "NLBQ1", "NLBQ2", "NLBQ3", "NLAW", "NLCW", "NLSX",
         "CNHK", "CNMO", "USPR", "USUM"}
# Former countries, which Unicode no longer names
FORMER = {"CS": ("Czechoslovakia", "Checoslováquia Tchecoslováquia"), "DD": ("East Germany", "Alemanha Oriental DDR GDR RDA"),
          "SU": ("Soviet Union", "União Soviética USSR URSS CCCP"), "YU": ("Yugoslavia", "Jugoslávia Iugoslávia")}
# Where CLDR has no name, or not the usual one.
NAMES = {"GBXBR": "Breconshire", "GBXCA": "Caithness", "GBXCR": "Caernarfonshire", "GBXKD": "Kirkcudbrightshire",
         "GBXME": "Merionethshire", "IQKR": "Kurdistan"}
WORDS = {"IQKR": "Curdistão kurdish curdo", "XL-LEV": "Levantine Arabic árabe levantino Levant Levante Syria Lebanon",
         "GBCON": "Cornualha", "BEWAL": "Valônia", "DENI": "Saxônia", "DEST": "Saxônia", "TW": "Formosa", "GB": "UK England", "US": "USA EUA America", "NL": "Holland Holanda"}
REGIONS_OF_PORTUGAL = {"BEWAL": "Valónia", "DENI": "Baixa Saxónia", "DEST": "Saxónia-Anhalt"}
OTHER = {  # flags made of an emoji sequence, and the names of those that Unicode does not list
    "🏴": None, "🏳️": None, "🏳️‍🌈": None, "🏳️‍⚧️": None, "🏴‍☠️": None,
    "🏴‍🦘": ("Australian Aboriginal flag", "bandeira aborígene australiana"),
    "🏳‍🟧‍⬛‍🟧": ("Refugee Nation flag", "bandeira dos refugiados"),
}


def fetch():
    """The files of names, from the cache when they are there."""
    CACHE.mkdir(parents=True, exist_ok=True)
    for lang in LANGUAGES:
        if not (path := CACHE / f"{lang}.json").exists():
            path.write_bytes(urllib.request.urlopen(EMOJIBASE.format(lang), timeout=60).read())
    files = [("subdivisions", lang) for lang in (*LANGUAGES, *TRANSLATED)]
    files += [(folder, lang) for folder in FOLDERS for lang in ("pt", "pt_PT", *TRANSLATED)]
    if missing := [f for f in files if not cldr(*f).exists()]:
        core = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(CLDR, timeout=100).read()))
        for folder, lang in missing:
            cldr(folder, lang).write_bytes(core.read(f"common/{folder}/{lang}.xml"))


def cldr(folder, lang):
    return CACHE / f"{folder}-{lang}.xml"


def names_in(lang, folders=FOLDERS, kind="tts"):
    """{emoji or country's code: its name}, where CLDR has one."""
    names = {}
    for folder in folders:
        for e in ET.parse(cldr(folder, lang)).iter("territory" if folder == "main" else "annotation"):
            if not e.get("alt") and "↑" not in (e.text or "↑") and (folder == "main" or e.get("type") == kind):
                names[e.get("type") if folder == "main" else e.get("cp").replace("\ufe0f", "")] = e.text
    return names


def territories(lang):
    """{country's code: its name} in a language of the website."""
    if lang == "pt":
        return names_in("pt", ["main"]) | names_in("pt_PT", ["main"])
    return names_in(lang.split("-")[0], ["main"]) | (own_names(lang) if lang in TRANSLATED else {})


def own_names(lang):
    """Names that CLDR lacks, or not the usual ones."""
    return json.loads((ROOT / f"translations/names-{lang}.json").read_text("utf-8"))


def subdivisions(lang):
    return {e.get("type").upper(): e.text.rstrip("²³") for e in ET.parse(cldr("subdivisions", lang)).iter("subdivision")}


def in_language(lang, rows):
    """{what to copy: [name, more words]} in a language that picker.js does not have."""
    names, words_of, parts = names_in(lang), names_in(lang, FOLDERS[1:], None), subdivisions(lang)
    own = own_names(lang)
    out, missing = {}, []
    for text, english, group, code, *_ in rows:
        key = text.replace("\ufe0f", "")
        if group == "Regions":
            name = own.get(code) or clean(lang, parts.get(code.replace("-", ""), "")) or names.get(code[3:])  # US-GU is GU, too
        elif group == "Countries":
            name = own.get(code) or names.get(code)
        else:
            name = own.get(key) or names.get(key)
        if not name:
            missing.append(f"{code or text} {english}")
            continue
        if code:
            name = name[0].upper() + name[1:]
        out[text] = [name] + ([more] if (more := words(words_of.get(key, "").replace("|", " "))) else [])
    assert not missing, f"{lang} has no name for {'; '.join(missing)}"
    return out


def clean(lang, name):
    """A region's name without the word for what it is."""
    name = re.sub(r" \(.*", "", name)
    if lang == "es":
        return re.sub(r"^(Estado|Provincia|Cantón|Condado|Región|Distrito|Comunidad) (libre |autónoma )?(del? |de la )", "", name)
    if lang == "ca":
        return re.sub(r"^(Estat|Província|Cantó|Comtat|Regió|Districte|Comunitat) (lliure |autònoma )?(del? |d[’']|de la )", "", name)
    return re.sub(r" kantonamendua$", "", name)


def words(*texts):
    """The words of some texts, each once."""
    return " ".join(dict.fromkeys(re.findall(r"[^\s,:()]+", " ".join(texts).lower())))


def main():
    fetch()
    english, portuguese = ({e["unicode"].replace("\ufe0f", ""): e for e in json.loads((CACHE / f"{lang}.json").read_text())}
                           for lang in LANGUAGES)
    regions = [subdivisions(lang) for lang in LANGUAGES]
    regions[1].update(REGIONS_OF_PORTUGAL)
    portugal = names_in("pt_PT")
    added = json.loads((ROOT / "flags.json").read_text())
    font = TTFont(ROOT / "dist/FlagsRevamp.ttf")
    sequences = list(lookup_glyphs(font)[1])
    cmap = {}
    for code, glyph in font.getBestCmap().items():
        cmap.setdefault(glyph, code)
    rows = []

    # Emojis, in the order and with the spelling of Unicode; joined ones come after the other smileys, as their
    # web file is large
    toned = {"".join(map(chr, yellow)) for _, _, yellow in emoji.tones().values()}
    ours = {"".join(map(chr, full)).replace("\ufe0f", "") for full, _ in emoji.wanted().values()}
    for key in sorted(ours, key=lambda k: ("\u200d" in k and english[k]["group"] == 0, english.get(k, {}).get("order", 9999))):
        e, p = english.get(key), portuguese.get(key)
        if e is None or e.get("group") not in GROUPS and e.get("group") != 9:
            continue  # the samples of skin tones and hair
        group = GROUPS.get(e["group"], "Flags")
        rows.append([e["unicode"], e["label"], group, "", portugal.get(key, p["label"]), words(*e.get("tags", []), *p.get("tags", [])),
                     int(key in toned), p["label"]])

    # Flags
    countries, parts = {}, {}
    for names in sequences:
        codes = [cmap.get(n) for n in names] if isinstance(names[0], str) else list(names)
        if None in codes:
            continue
        if len(codes) == 2 and all(0x1F1E6 <= c < 0x1F200 for c in codes):
            countries["".join(chr(c - 0x1F1E6 + 65) for c in codes)] = codes
        elif codes[-1] == 0xE007F:
            parts["".join(chr(c - 0xE0000) for c in codes[1:-1]).upper()] = codes
    for code, codes in PRIVATE.items():
        parts[code] = [codes]
    label = lambda table, code: table["".join(chr(ord(c) + 0x1F1A5) for c in code)]["label"].split(": ")[-1]
    named, missing = {}, []
    for code, codes in countries.items():
        if code in TWICE:
            continue
        en, pt = FORMER.get(code) or (label(english, code), label(portuguese, code))
        brazilian, pt = pt, portugal.get(code, pt)
        named[code] = en, pt
        rows.append(["".join(map(chr, codes)), en, "Countries", code, pt, words(WORDS.get(code, "")), 0, brazilian])
    for code, codes in parts.items():
        if code in TWICE:
            continue
        country = code[:2]
        dashed = code if "-" in code else f"{country}-{code[2:]}"
        en = NAMES.get(code) or added.get(dashed, {}).get("name") or regions[0].get(code)
        if en is None:
            missing.append(code)
            continue
        en = re.sub(r" \((canton|proposal)\)$", "", en)
        home = named.get(country, ("Proposed", "proposta"))
        rows.append(["".join(map(chr, codes)), en, "Regions", dashed,
                     re.sub(r" \(.*|^(Comunidade autónoma do|Comunidade de|Região de|Região Autónoma da) ", "", regions[1].get(code, "")), words(WORDS.get(code, ""), *home), home[0]])
    for text, name in OTHER.items():
        key = text.replace("\ufe0f", "")
        en, pt, *tags = name or (*(t[key]["label"] for t in (english, portuguese)), *english[key]["tags"], *portuguese[key]["tags"])
        rows.append([text, en, "Flags", "", pt, words(*tags), 0, pt])
    order = {g: i for i, g in enumerate([*GROUPS.values(), "Flags", "Countries", "Regions"])}
    plain = lambda s: s.replace("Å", "A").replace("Ã", "A")
    rows.sort(key=lambda r: (order[r[2]], *((r[6] or "", plain(r[1])) if order[r[2]] > order["Flags"] else ("", ""))))
    assert not missing, missing
    for row in rows:  # the Brazilian name only where it is another one, and no empty ends
        if row[-1] == row[4] and len(row) == 8:
            row.pop()
        if row[-1] == 0:
            row.pop()
    print(len(rows), "entries")
    (ROOT / "dist/picker.js").write_text(
        "// Written by picker.py: what to copy, name, group, code, Portuguese name, more words to search for, country of a region\n"
        "// or 1 for an emoji that comes in skin tones, and the name in Brazil if it is another one.\n"
        "// Names: emojibase-data (MIT) and Unicode CLDR (Unicode License).\nconst TONE_BASES = " + json.dumps("".join(map(chr, emoji.tone_bases())), ensure_ascii=False) + ";\nconst ITEMS = [\n"
        + "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + ",\n" for r in rows) + "];\n", "utf-8")
    for lang in TRANSLATED:
        names = in_language(lang, rows)
        (ROOT / f"dist/names-{lang}.js").write_text(
            f"// Written by picker.py: the names in picker.js in another language, and more words to search for. Unicode CLDR (Unicode License).\nconst LOCAL = {{\n"
            + "".join(f"{json.dumps(k, ensure_ascii=False)}:{json.dumps(v, ensure_ascii=False, separators=(',', ':'))},\n" for k, v in names.items())
            + "};\n", "utf-8")


if __name__ == "__main__":
    main()
