#!/usr/bin/env python3
"""Write dist/index.html, a page that shows every added flag using the web font."""
import json
import emoji
from build import ROOT, sequence

flags = json.loads((ROOT / "flags.json").read_text())
card = lambda c, f: (f'<li><span class="f">{"".join(f"&#x{x:X};" for x in sequence(c))}</span>'
                     f'<b>{c}</b> {f["name"]}</li>')
part = lambda title, pick: f"<h2>{title}</h2><ul>{''.join(card(c, f) for c, f in flags.items() if pick(c))}</ul>"
PLACES = {
    "ST": "São Tomé e Príncipe", "CI": "Côte d’Ivoire", "VN": "Việt Nam", "GR": "Ελλάδα", "UA": "Україна",
    "SA": "السعودية", "PK": "پاکستان", "IL": "ישראל", "IN": "भारत", "BD": "বাংলাদেশ", "LK": "ශ්‍රී ලංකාව · இலங்கை",
    "TH": "ประเทศไทย", "LA": "ປະເທດລາວ", "KH": "កម្ពុជា", "MM": "မြန်မာ", "AM": "Հայաստան", "GE": "საქართველო",
    "ET": "ኢትዮጵያ", "MV": "ދިވެހިރާއްޖެ", "BT": "འབྲུག་ཡུལ", "CA-NU": "ᓄᓇᕗᑦ", "MN": "ᠮᠣᠩᠭᠣᠯ",
}
groups = {}
listed = {s: g for s, _, g, _ in emoji.listed()}
for full, name in emoji.wanted().values():
    groups.setdefault(listed[full], []).append(
        f'<li title="{name}">{"".join(f"&#x{x:X};" for x in full)}</li>')
titles = {"Component": "Skin tone and hair samples", "Flags": "Other flags"}
emojis = "".join(f'<h2>{titles.get(g, g).replace("&", "&amp;")}</h2><ul class="e">{"".join(items)}</ul>'
                 for g, items in groups.items())
flag = lambda c: "".join(f"&#x{x:X};" for x in sequence(c))
places = "".join(f'<li class="t">{flag(c)} <bdi>{n}</bdi></li>' for c, n in PLACES.items())
sample = f"{flag('GT')}{flag('US-OH')} Hello, São Tomé! Ελλάδα Україна &#x1F600;&#x1F525;"
styles = "".join(f'<li class="t" style="{css}">{sample}<br><small>{name} · <bdi>भारत</bdi> <bdi>مرحبا</bdi> <bdi>ไทย</bdi></small></li>'
                 for name, css in {"Regular": "", "Bold": "font-weight: 700", "Italic": "font-style: italic",
                                   "Bold Italic": "font-weight: 700; font-style: italic"}.items())
(ROOT / "dist/index.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Flags Revamp</title>
<style>
@font-face {{ font-family: "Flags Revamp"; src: url(FlagsRevamp.woff2) format("woff2"), url(FlagsRevamp.woff) format("woff"); }}
@font-face {{ font-family: "Flags Revamp"; font-weight: 700; src: url(FlagsRevamp-Bold.woff2) format("woff2"); }}
@font-face {{ font-family: "Flags Revamp"; font-style: italic; src: url(FlagsRevamp-Italic.woff2) format("woff2"); }}
@font-face {{ font-family: "Flags Revamp"; font-weight: 700; font-style: italic; src: url(FlagsRevamp-BoldItalic.woff2) format("woff2"); }}
body {{ font: 15px/1.4 "Flags Revamp", sans-serif; background: #dcd8cc; color: #222; margin: 2rem auto; max-width: 1200px; padding: 0 1rem; }}
ul {{ list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 1.2rem; }}
.t {{ font: 26px/1.5 "Flags Revamp"; }}
.e {{ font: 40px/1.2 "Flags Revamp"; grid-template-columns: repeat(auto-fill, minmax(54px, 1fr)); gap: .3rem; }}
.f {{ font: 72px/1.15 "Flags Revamp"; display: block; white-space: nowrap; }}
</style>
<h1>Flags Revamp</h1>
<h2>Flags and text in one font</h2><ul style="grid-template-columns: repeat(auto-fill, minmax(260px, 1fr))">{places}</ul>
<h2>Four styles</h2><ul style="grid-template-columns: repeat(auto-fill, minmax(min(100%, 520px), 1fr))">{styles}</ul>
<h1>The {len(flags)} added flags</h1>
{part("Countries and territories", lambda c: "-" not in c)}
{part("United States", lambda c: c.startswith("US-"))}
{part("Canada", lambda c: c.startswith("CA-"))}
{part("Germany", lambda c: c.startswith("DE-"))}
{part("Switzerland", lambda c: c.startswith("CH-"))}
{part("Proposed", lambda c: c.startswith("XL-"))}
<h1>The {len(emoji.wanted())} emojis</h1>
{emojis}
</html>
""", "utf-8")
