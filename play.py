#!/usr/bin/env python3
"""Write dist/play.js, what the games of dist/play.html ask about: countries with their capitals and people, and regions.

python3 play.py, after atlas.py, facts.py and pictures.py
"""
import base64
import gzip
import json
import re
from pathlib import Path

from atlas import WITHIN

DIST = Path(__file__).resolve().parent / "dist"
# The members of the United Nations, its two observers, Kosovo and Taiwan. Everything else counts as a territory
STATES = """AD AE AF AG AL AM AO AR AT AU AZ BA BB BD BE BF BG BH BI BJ BN BO BR BS BT BW BY BZ CA CD CF CG CH CI CL CM CN CO CR CU CV CY CZ DE DJ DK DM DO DZ
EC EE EG ER ES ET FI FJ FM FR GA GB GD GE GH GM GN GQ GR GT GW GY HN HR HT HU ID IE IL IN IQ IR IS IT JM JO JP KE KG KH KI KM KN KP KR KW KZ LA LB LC LI LK LR LS
LT LU LV LY MA MC MD ME MG MH MK ML MM MN MR MT MU MV MW MX MY MZ NA NE NG NI NL NO NP NR NZ OM PA PE PG PH PK PL PS PT PW PY QA RO RS RU RW SA SB SC SD SE SG SI SK
SL SM SN SO SR SS ST SV SY SZ TD TG TH TJ TL TM TN TO TR TT TV TW TZ UA UG US UY UZ VA VC VE VN VU WS XK YE ZA ZM ZW""".split()
ALIKE = [["RO", "TD"], ["ID", "MC"]]  # too alike to ask for one beside the other; equal flags are found below
UNSURE = {"GQ", "YE"}  # the seat of government is not in the capital, or is moving


def data(path):
    text = path.read_text("utf-8")
    return json.loads(text[text.index("{"):text.rindex("}") + 1])


# Where a flag has its own name written on it, for the games to cover until the answer: left, top, width and height,
# in hundred-and-fortieths of the letter size, and a fifth number for a ring of that width. Mottoes stay.
COVER = {
    "SV": [[96, 57, 40, 40, 6]], "NI": [[90, 57, 40, 40, 6]], "PY": [[102, 60, 34, 34, 7]], "DO": [[87, 83, 24, 8]], "GU": [[107, 71, 29, 10]], "VI": [[14, 57, 31, 38], [165, 57, 20, 38]], "YT": [[46, 23, 102, 22]], "BL": [[79, 121, 46, 18]],
    "US-AR": [[62, 63, 75, 18]], "US-CA": [[34, 96, 130, 18]], "US-FL": [[66, 43, 66, 66, 9]], "US-IA": [[76, 100, 42, 17]], "US-ID": [[56, 45, 58, 58, 10], [47, 94, 78, 27]], "US-IL": [[80, 114, 60, 16]], "US-IN": [[83, 29, 33, 18]], "US-KS": [[67, 111, 85, 23]],
    "US-KY": [[83, 33, 82, 82, 13]], "US-MT": [[41, 33, 117, 18]], "US-NC": [[11, 66, 20, 24], [47, 66, 20, 24]], "US-ND": [[50, 106, 70, 27]], "US-NE": [[59, 26, 100, 100, 13]], "US-NH": [[55, 32, 88, 88, 15]], "US-NV": [[34, 53, 26, 12]], "US-OK": [[52, 108, 95, 18]],
    "US-OR": [[33, 20, 155, 32]], "US-SD": [[58, 28, 94, 94, 16]], "US-VA": [[79, 41, 36, 14]], "US-VT": [[82, 106, 68, 14]], "US-WA": [[69, 35, 82, 82, 12]], "US-WI": [[47, 20, 108, 25]], "US-WV": [[80, 39, 88, 18]],
    "BR-PR": [[77, 55, 38, 17]], "BR-RS": [[74, 91, 42, 17]], "BR-SC": [[62, 87, 60, 18]], "IT-45": [[72, 93, 55, 13]], "IT-62": [[24, 108, 146, 22]], "IT-65": [[72, 101, 56, 16]], "IT-67": [[59, 83, 78, 33]], "IT-78": [[62, 30, 76, 18], [59, 107, 81, 18]],
    "AL-02": [[51, 34, 84, 84, 14]], "AL-12": [[42, 106, 103, 20]], "CD-KN": [[62, 66, 76, 40]], "CL-LI": [[58, 106, 82, 18]], "CL-VS": [[67, 99, 65, 22]], "DK-81": [[44, 109, 133, 17]], "DK-83": [[22, 90, 155, 27]], "EG-BNS": [[72, 102, 46, 15]],
    "EG-GH": [[59, 99, 84, 22]], "EG-GZ": [[8, 82, 58, 14]], "EG-PTS": [[49, 109, 108, 25]], "ET-AA": [[53, 30, 92, 92, 13]], "ET-DD": [[92, 38, 76, 76, 12]], "FR-HDF": [[54, 96, 97, 26]], "HU-BE": [[83, 116, 53, 15]], "CO-CUN": [[73, 50, 52, 52, 8]],
    "KR-26": [[43, 87, 115, 38]], "KR-27": [[65, 73, 50, 16], [42, 98, 115, 27]], "KR-28": [[60, 99, 80, 23]], "KR-30": [[53, 105, 94, 26]], "KR-31": [[52, 97, 96, 27]], "KR-41": [[64, 86, 77, 32]], "KR-43": [[62, 99, 76, 28]], "KR-44": [[54, 83, 92, 44]],
    "KR-47": [[40, 100, 119, 30]], "KR-48": [[51, 100, 98, 30]], "KR-49": [[54, 27, 94, 45], [51, 91, 100, 23]], "KR-50": [[29, 92, 142, 34]], "KZ-35": [[64, 41, 70, 70, 10]], "KZ-71": [[104, 96, 52, 19]], "MM-06": [[49, 110, 101, 27]], "MM-07": [[68, 45, 62, 62, 9]],
    "ME-18": [[97, 34, 68, 15]], "MX-TLA": [[21, 112, 123, 18]], "MX-CHH": [[81, 25, 68, 19]], "NG-GO": [[79, 20, 148, 24]], "RO-BV": [[46, 110, 108, 18]], "RO-IL": [[68, 27, 60, 17], [63, 97, 69, 29]], "NO-03": [[47, 41, 66, 66, 10]], "AR-S": [[99, 30, 62, 92, 12]],
    "SB-CT": [[89, 35, 82, 82, 12]], "SS-BN": [[54, 24, 92, 27], [56, 101, 88, 31]], "SS-JG": [[61, 101, 78, 26]], "SS-LK": [[33, 105, 133, 27]], "SS-NU": [[59, 91, 81, 30]], "SS-UY": [[57, 92, 86, 27]], "SS-WR": [[59, 104, 82, 21]],
    "SV-CH": [[13, 64, 196, 26]], "SV-SV": [[72, 39, 74, 74, 12]], "UY-LA": [[95, 55, 94, 22]], "UY-RO": [[85, 56, 29, 13]],
    "TH-10": [[72, 41, 58, 22]], "TH-11": [[68, 89, 61, 27]], "TH-12": [[75, 93, 48, 23]], "TH-17": [[74, 91, 50, 20]], "TH-19": [[77, 101, 45, 18]], "TH-22": [[53, 102, 93, 28]], "TH-25": [[43, 91, 51, 20]], "TH-33": [[54, 93, 91, 35]],
    "TH-34": [[33, 88, 133, 33]], "TH-35": [[79, 96, 42, 18]], "TH-42": [[73, 102, 52, 21]], "TH-45": [[73, 88, 54, 26]], "TH-46": [[61, 93, 77, 31]], "TH-47": [[46, 100, 108, 26]], "TH-51": [[50, 101, 99, 28]], "TH-53": [[78, 91, 44, 20]],
    "TH-57": [[66, 98, 68, 23]], "TH-71": [[91, 37, 78, 78, 13]], "TH-73": [[53, 90, 92, 40]], "TH-76": [[63, 81, 74, 34]], "TH-80": [[73, 88, 52, 19]], "TH-84": [[74, 93, 50, 20]], "TH-85": [[43, 95, 51, 22]], "TH-90": [[60, 88, 80, 36]],
}
ONLY_A_NAME = "DK-82 KR-42 KR-45 MM-03".split()  # nothing is left of these flags without their writing


def main():
    facts, names = data(DIST / "atlas/facts.js")["places"], data(DIST / "atlas/names-en.js")
    flags = json.loads(gzip.decompress(base64.b64decode(json.loads((DIST / "pictures/world.json").read_text())["gzip"])))["flags"]
    countries, same = {}, {}
    for code in sorted({c for part in WITHIN.values() for c in part.split()} & names.keys() & flags.keys()):
        one, row = facts.get(code, {}), {"in": [n for n, part in WITHIN.items() if code in part.split()]}
        if code in STATES:
            row["state"] = 1
        # A capital that gives its country away, such as Guatemala City, is not asked for
        capital = one.get("c")
        if capital and capital[0] and code not in UNSURE and not any(w[:5].lower() in names[code].lower() for w in re.findall(r"\w{4,}", capital[0])):
            row["capital"] = capital
        if one.get("p"):
            row["people"] = one["p"][0]
        countries[code] = row
        same.setdefault(json.dumps(flags[code]), []).append(code)
    assert set(STATES) <= countries.keys() and len(STATES) == 197, set(STATES) - countries.keys()
    regions = [r for file in ("picker.js", "regions.js") for r in re.findall(r'"([A-Z]{2}-[A-Z0-9]{1,3})"', (DIST / file).read_text("utf-8"))]
    regions = sorted({r for r in regions if r[:2] in STATES and r in names and r not in ONLY_A_NAME})
    assert COVER.keys() <= countries.keys() | set(regions), COVER.keys() - countries.keys() - set(regions)
    extra = sorted(set(re.findall(r'"([A-Z]{2}-[A-Z0-9]{1,3})"', (DIST / "regions.js").read_text("utf-8"))) & set(regions))
    out = {"countries": countries, "same": ALIKE + [s for s in same.values() if len(s) > 1], "regions": regions, "extra": extra, "cover": COVER}
    (DIST / "play.js").write_text("// Written by play.py. Capitals and people: Wikidata (CC0).\nconst PLAY = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace('},"', '},\n"') + ";\n", "utf-8")
    print(len(countries), "countries and territories,", sum("capital" in c for c in countries.values()), "capitals,", len(regions), "regions; equal flags:", out["same"])


if __name__ == "__main__":
    main()
