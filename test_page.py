#!/usr/bin/env python3
"""Write dist/test.js, the samples of dist/test.html with the pictures of how they should look, as Chromium draws them."""
import base64
import json
import subprocess
import tempfile
from pathlib import Path

from build import PRIVATE, ROOT

WIDTH, HEIGHT, SIZE = 640, 72, 40
SAMPLES = [  # name, text, style, what it means if it looks different
    ("Country flags", "🇬🇹 🇵🇹 🇧🇷 🇺🇸 🇯🇵 🇮🇳 🇳🇮 🇰🇪", "", "Letters instead of flags mean that the font is not used."),
    ("Regions", "🏴󠁵󠁳󠁯󠁨󠁿 🏴󠁵󠁳󠁴󠁸󠁿 🏴󠁣󠁡󠁱󠁣󠁿 🏴󠁤󠁥󠁢󠁹󠁿 🏴󠁣󠁨󠁧󠁥󠁿 🏴󠁧󠁢󠁳󠁣󠁴󠁿", "", "Black flags mean that this program does not join tag characters."),
    ("Special flags", "🏳️‍🌈 🏴‍☠️ 🏴‍🦘 " + chr(next(iter(PRIVATE.values()))), "", "Two pictures instead of one mean that joining does not work."),
    ("Emojis", "😀 😂 ❤️ 🔥 🎉 🐶 🍕 🚀 🫧", "", "Another style means that this program prefers its own emojis."),
    ("Skin tones", "👍 👍🏻 👍🏼 👍🏽 👍🏾 👍🏿 🙏🏽 👋🏿 👩🏻", "", "Coloured squares mean that tones are not joined."),
    ("Couples in two tones", "👩🏻‍❤️‍👨🏿 🧑🏾‍🤝‍🧑🏼 💏🏽 🏃🏾‍♀️", "", "All yellow is expected in older programs."),
    ("Joined emojis", "👩‍🚀 🧑‍💻 👨‍👩‍👧 🧜‍♀️ ❤️‍🔥 🐻‍❄️", "", "Two pictures instead of one mean that joining does not work."),
    ("Signs", "1️⃣ #️⃣ © ©️ ™ ‼️ 1 2 3 #", "", "Plain digits must stay text."),
    ("Regular", "São Tomé Ελλάδα Україна 123", "", ""),
    ("Bold", "São Tomé Ελλάδα Україна 123", "bold", ""),
    ("Italic", "São Tomé Ελλάδα Україна 123", "italic", ""),
    ("Other scripts", "العربية भारत ไทย ქართული မြန်မာ", "", ""),
]
SCRIPT = """
const { chromium } = require('playwright'), fs = require('fs'), [, input, output] = process.argv;
(async () => {
  const j = JSON.parse(fs.readFileSync(input)), browser = await chromium.launch(), page = await browser.newPage();
  const face = (file, css) => `@font-face{font-family:F;src:url(data:font/x;base64,${fs.readFileSync(j.dist + file).toString('base64')});${css}}`;
  await page.setContent(`<style>${face('FlagsRevamp.woff2', '')}${face('FlagsRevamp-Bold.woff2', 'font-weight:700')}${face('FlagsRevamp-Italic.woff2', 'font-style:italic')}</style>`);
  fs.writeFileSync(output, JSON.stringify(await page.evaluate(async j => {
    const result = [];
    for (const [, text, style] of j.samples) {
      const c = document.createElement('canvas'), x = c.getContext('2d'); [c.width, c.height] = [j.width * 2, j.height * 2];
      const font = `${style} ${j.size * 2}px F`; await document.fonts.load(font, text);
      x.fillStyle = '#fff'; x.fillRect(0, 0, 1e4, 1e4); x.fillStyle = '#000'; x.font = font; x.fillText(text, 8, j.height * 1.48);
      result.push([c.toDataURL().split(',')[1], x.measureText(text).width]);
    }
    return result;
  }, j)));
  await browser.close();
})();
"""


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "in.json").write_text(json.dumps({"dist": f"{ROOT}/dist/", "samples": SAMPLES, "width": WIDTH, "height": HEIGHT, "size": SIZE}))
        subprocess.run(["node", "-e", SCRIPT, tmp / "in.json", tmp / "out.json"], check=True)
        drawn = json.loads((tmp / "out.json").read_text())
    rows = []
    for (name, text, style, hint), (picture, width) in zip(SAMPLES, drawn, strict=True):
        assert 100 < width < 2 * WIDTH - 16, (name, width)
        assert base64.b64decode(picture)[:4] == b"\x89PNG"
        rows.append({"name": name, "text": text, "style": style, "hint": hint, "picture": "data:image/png;base64," + picture})
    (ROOT / "dist/test.js").write_text(
        f"// Written by test_page.py\nconst WIDTH = {WIDTH}, HEIGHT = {HEIGHT}, SIZE = {SIZE};\nconst SAMPLES = [\n"
        + "".join(json.dumps(r, ensure_ascii=False) + ",\n" for r in rows) + "];\n", "utf-8")
    print(len(rows), "samples")


if __name__ == "__main__":
    main()
