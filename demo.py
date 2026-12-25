#!/usr/bin/env python3
"""Write dist/index.html, a page that shows every added flag using the web font."""
import json
from pathlib import Path
from build import ROOT, sequence

flags = json.loads((ROOT / "flags.json").read_text())
card = lambda c, f: (f'<li><span class="f">{"".join(f"&#x{x:X};" for x in sequence(c))}</span>'
                     f'<b>{c}</b> {f["name"]}</li>')
part = lambda title, pick: f"<h2>{title}</h2><ul>{''.join(card(c, f) for c, f in flags.items() if pick(c))}</ul>"
(ROOT / "dist/index.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Flags Revamp</title>
<style>
@font-face {{ font-family: "Flags Revamp"; src: url(FlagsRevamp.woff2) format("woff2"), url(FlagsRevamp.woff) format("woff"); }}
body {{ font: 15px/1.4 system-ui, sans-serif; background: #dcd8cc; color: #222; margin: 2rem auto; max-width: 1200px; padding: 0 1rem; }}
ul {{ list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 1.2rem; }}
.f {{ font: 72px/1.15 "Flags Revamp"; display: block; white-space: nowrap; }}
</style>
<h1>Flags Revamp: the {len(flags)} added sequences</h1>
{part("Countries and territories", lambda c: "-" not in c)}
{part("United States", lambda c: c.startswith("US-"))}
{part("Canada", lambda c: c.startswith("CA-"))}
{part("Germany", lambda c: c.startswith("DE-"))}
{part("Switzerland", lambda c: c.startswith("CH-"))}
</html>
""", "utf-8")
