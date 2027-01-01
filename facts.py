"""Capital, people and area of the countries and their regions, for the cards of the map.

From Wikidata, whose facts are free to use (CC0). `python3 facts.py --fetch` asks Wikidata again and keeps the answers in
source/facts.json; without it, dist/atlas/facts.js is written from what is kept. Countries are found by their ISO 3166-1 code,
regions by their ISO 3166-2 code, and a region whose name there is not ours is left out, in case the code means another place.
"""
import difflib
import json
import pathlib
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).parent
KEPT, OUT = ROOT / "source/facts.json", ROOT / "dist/atlas/facts.js"
LANGS = {"en": "en", "pt": "pt", "pt-BR": "pt-br", "es": "es", "ca": "ca", "eu": "eu"}
WORDS = {"en": ["Capital", "Population", "Area"], "pt": ["Capital", "População", "Área"], "pt-BR": ["Capital", "População", "Área"],
         "es": ["Capital", "Población", "Superficie"], "ca": ["Capital", "Població", "Superfície"], "eu": ["Hiriburua", "Biztanleak", "Azalera"]}


def tree():
    """{code: name} of the countries and their first-level regions, as the map has them."""
    script = "global.TREE=null;" + (ROOT / "dist/atlas/tree.js").read_text().replace("const TREE", "TREE") + ";const n={};" + \
        (ROOT / "dist/atlas/names-en.js").read_text().replace("const ", "var ") + ";process.stdout.write(JSON.stringify(TREE.tree.map(([c,u,name])=>[c,name||NAMES[c]||''])))"
    every = json.loads(subprocess.run(["node"], input=script, capture_output=True, text=True, check=True).stdout)
    return {c: n for c, n in every if re.fullmatch(r"[A-Z]{2}(-[A-Z0-9]{1,3})?", c)}


def ask(query):
    data = urllib.parse.urlencode({"query": query}).encode()
    request = urllib.request.Request("https://query.wikidata.org/sparql", data, {"User-Agent": "flag-facts/1.0", "Accept": "application/sparql-results+json"})
    for wait in (5, 20, 60, None):
        try:
            with urllib.request.urlopen(request, timeout=90) as answer:
                return json.load(answer)["results"]["bindings"]
        except Exception as error:
            if wait is None or getattr(error, "code", None) in (403, 401):
                raise
            time.sleep(max(wait, int(getattr(error, "headers", {}).get("Retry-After", 0) or 0)))


def fetch(codes):
    found = {}
    for prop, some in (("P297", [c for c in codes if "-" not in c]), ("P300", [c for c in codes if "-" in c])):
        for i in range(0, len(some), 150):
            values = " ".join(f'"{c}"' for c in some[i:i + 150])
            base = f"VALUES ?code {{ {values} }} ?item wdt:{prop} ?code. FILTER NOT EXISTS {{ ?item wdt:P576 ?gone }}"
            for row in ask(f"SELECT ?code ?item ?links ?pop ?when ?m2 WHERE {{ {base} ?item wikibase:sitelinks ?links. "
                           "OPTIONAL { ?item p:P1082 ?s. ?s a wikibase:BestRank; ps:P1082 ?pop. OPTIONAL { ?s pq:P585 ?when } } "
                           "OPTIONAL { ?item p:P2046 ?a. ?a a wikibase:BestRank; psn:P2046/wikibase:quantityAmount ?m2 } }"):
                get = lambda k: row.get(k, {}).get("value")
                code, item, links = get("code"), get("item").rsplit("/", 1)[1], int(get("links"))
                place = found.get(code)
                if not place or links > place["links"]:
                    place = found[code] = {"item": item, "links": links, "capitals": {}, "names": []}
                if place["item"] != item:
                    continue
                if get("pop") and (get("when") or "")[:4] >= place.get("year", ""):
                    place["people"], place["year"] = round(float(get("pop"))), (get("when") or "")[:4]
                if get("m2"):
                    place["km2"] = float(get("m2")) / 1e6
            time.sleep(1)
        items = {p["item"]: p for c, p in found.items() if c in some}
        for i in range(0, len(items), 100):
            values = " ".join(f"wd:{q}" for q in list(items)[i:i + 100])
            langs = " ".join(f'"{l}"' for l in LANGS.values())
            for row in ask(f"SELECT ?item ?capital ?label WHERE {{ VALUES ?item {{ {values} }} ?item wdt:P36 ?capital. ?capital rdfs:label ?label. "
                           f"FILTER(LANG(?label) IN ({', '.join(chr(34) + l + chr(34) for l in LANGS.values())})) }}"):
                place = items[row["item"]["value"].rsplit("/", 1)[1]]
                place["capitals"].setdefault(row["capital"]["value"].rsplit("/", 1)[1], {})[row["label"]["xml:lang"]] = row["label"]["value"]
            for row in ask(f"SELECT ?item ?name WHERE {{ VALUES ?item {{ {values} }} ?item rdfs:label|skos:altLabel ?name. "
                           f"FILTER(LANG(?name) IN (\"en\", \"pt\", \"es\", \"ca\", \"eu\", \"mul\")) }}"):
                items[row["item"]["value"].rsplit("/", 1)[1]]["names"].append(row["name"]["value"])
            time.sleep(1)
    return found


def bare(name):
    name = "".join(c for c in unicodedata.normalize("NFD", name.lower()) if not unicodedata.combining(c))
    name = re.sub(r"\b(province|region|state|county|district|department|governorate|prefecture|canton|of|the|de|da|do)\b", " ", name)
    return "".join(c for c in name if c.isalnum())


def same(ours, theirs):
    a = bare(ours)
    return any(b and (a in b or b in a or difflib.SequenceMatcher(None, a, b).ratio() > .75) for b in map(bare, theirs))


def main():
    codes = tree()
    if "--fetch" in sys.argv:
        KEPT.write_text(json.dumps(fetch(codes), ensure_ascii=False, indent=0, sort_keys=True) + "\n")
    kept, facts, other = json.loads(KEPT.read_text()), {}, []
    for code, place in kept.items():
        if code not in codes:
            continue
        if "-" in code and not same(codes[code], place["names"]):
            other.append(f"{code} {codes[code]}")
            continue
        capitals = [{lang: c.get(q) or c.get(q.split("-")[0]) or c.get("en") for lang, q in LANGS.items()} for _, c in sorted(place["capitals"].items())]
        if code in ("IL", "PS"):  # Jerusalem is disputed, and the map takes no side
            capitals = []
        if re.fullmatch(r"PT-[01]\d", code):  # Wikidata has the people of the city for most districts
            place.pop("people", None)
        one = {}
        if capitals and len(capitals) <= 3:
            one["c"] = [", ".join(c[lang] for c in capitals if c[lang]) for lang in LANGS]
        if place.get("people"):
            one["p"] = [place["people"], int(place["year"] or 0)]
        if place.get("km2"):
            one["a"] = round(place["km2"], 1 if place["km2"] < 100 else None)
        if one:
            facts[code] = one
    OUT.write_text("// Written by facts.py, from Wikidata (CC0).\nATLAS.facts(" +
                   json.dumps({"langs": list(LANGS), "words": WORDS, "places": facts}, ensure_ascii=False, separators=(",", ":")) + ")\n")
    print(len(facts), "of", len(codes), "places;", len(other), "left out, their names differ:", "; ".join(other[:40]))


if __name__ == "__main__":
    main()
