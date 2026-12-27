"""The shapes of every flag, for saving a flag as an SVG: dist/pictures/*.json, taken from the fonts, so that both are always the same.

One file for the countries (world), one for each country with flags of its regions, one for each Portuguese district, one for the parishes of each municipality. Shapes that
several flags share are in it once. dist/export.js puts the SVG together in the browser; PNG, JPEG and WebP it draws with the font.
python3 pictures.py
"""
import base64
import gzip
import json
import re
from concurrent.futures import ProcessPoolExecutor
from types import SimpleNamespace
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

from build_towns import parish_family

ROOT = Path(__file__).parent
OUT = ROOT / "dist/pictures"


def tag(code):
    return "\U0001f3f4" + "".join(chr(0xE0000 + ord(c)) for c in code.replace("-", "").lower()) + "\U000e007f"


def sequence(code):
    if "-" not in code and len(code) > 2:  # a flag without a code goes by the numbers of its characters
        return "".join(chr(int(c, 16)) for c in code.split("_"))
    return "".join(chr(0x1F1A5 + ord(c)) for c in code) if len(code) == 2 else tag(code)


def short(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Short(BasePen):
    """A path in whole units of the font, each step from the last point: about half as long as usual."""

    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.out, self.last, self.at = [], "", (0, 0)

    def step(self, letter, *points):
        row = []
        for x, y in points:
            row += [round(x) - self.at[0], -round(y) - self.at[1]]
        text = "".join(("" if i == 0 or v < 0 else " ") + str(v) for i, v in enumerate(row))
        self.out.append((letter if letter != self.last else "" if text[0] == "-" else " ") + text)
        self.last, self.at = letter, (round(points[-1][0]), -round(points[-1][1]))

    def _moveTo(self, p):
        self.start = (round(p[0]), -round(p[1]))
        self.step("m", p)

    def _lineTo(self, p):
        self.step("l", p)

    def _qCurveToOne(self, a, b):
        self.step("q", a, b)

    def _closePath(self):
        self.out.append("z")
        self.last, self.at = "", self.start


class Flags:
    """The flags of one font, by their text."""

    def __init__(self, path):
        self.font = TTFont(path)
        self.shaper, self.order, self.glyphs = hb.Font(hb.Face(hb.Blob.from_file_path(str(path)))), self.font.getGlyphOrder(), self.font.getGlyphSet()
        table, self.palette = self.font["COLR"].table, self.font["CPAL"].palettes[0]
        self.paints = {r.BaseGlyph: r.Paint for r in table.BaseGlyphList.BaseGlyphPaintRecord}
        self.plain = {r.BaseGlyph: table.LayerRecordArray.LayerRecord[r.FirstLayerIndex:r.FirstLayerIndex + r.NumLayers] for r in (table.BaseGlyphRecordArray.BaseGlyphRecord if table.BaseGlyphRecordArray else [])}
        self.layers, self.known = table.LayerList.Paint, {}

    def colour(self, i, alpha=1):
        c = self.palette[i]
        text = f"#{c.red:02x}{c.green:02x}{c.blue:02x}"
        text = f"#{text[1]}{text[3]}{text[5]}" if text[1::2] == text[2::2] else text
        return text, alpha * c.alpha / 255

    def find(self, text):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.shaper, buffer)
        return self.order[buffer.glyph_infos[0].codepoint] if len(buffer.glyph_infos) == 1 else None

    def shape(self, name):
        if name not in self.known:
            pen, bounds = Short(self.glyphs), BoundsPen(self.glyphs)
            self.glyphs[name].draw(pen)
            self.glyphs[name].draw(bounds)
            self.known[name] = "".join(pen.out), bounds.bounds
        return self.known[name]

    def fill(self, paint):
        """A colour, or the inside of a linearGradient."""
        if paint.Format == 2:
            colour, alpha = self.colour(paint.PaletteIndex, paint.Alpha)
            return colour if alpha == 1 else f"{colour if len(colour) == 7 else '#' + ''.join(2 * c for c in colour[1:])}{round(alpha * 255):02x}"
        stops = "".join(f'<stop offset="{short(s.StopOffset * 100)}%" stop-color="{(c := self.colour(s.PaletteIndex, s.Alpha))[0]}"' + (f' stop-opacity="{c[1]:.2f}"' if c[1] < 1 else "") + "/>" for s in paint.ColorLine.ColorStop)
        # the line of equal colour goes from point 0 to point 2: SVG has it square to the gradient
        x0, y0, dx, dy = paint.x0, paint.y0, paint.y2 - paint.y0, paint.x0 - paint.x2
        t = ((paint.x1 - x0) * dx + (paint.y1 - y0) * dy) / ((dx * dx + dy * dy) or 1)
        x1, y1 = (x0 + dx * t, y0 + dy * t) if dx or dy else (paint.x1, paint.y1)
        return f'x1="{x0}" y1="{-y0}" x2="{short(x1)}" y2="{short(-y1)}">{stops}'

    def parts(self, name):
        """[(shape, fill)] from below to above."""
        if name in self.plain:
            return [(layer.LayerGlyph, self.fill(SimpleNamespace(Format=2, PaletteIndex=layer.PaletteIndex, Alpha=1))) for layer in self.plain[name]]
        out = []

        def walk(paint):
            if paint.Format == 1:
                for p in self.layers[paint.FirstLayerIndex:paint.FirstLayerIndex + paint.NumLayers]:
                    walk(p)
            else:
                assert paint.Format == 10 and paint.Paint.Format in (2, 4), (name, paint.Format)
                out.append((paint.Glyph, self.fill(paint.Paint)))

        walk(self.paints[name])
        return out


def file_of(code):
    return "world" if len(code) == 2 else "others" if "-" not in code else code[:7] if len(code) == 9 and code.startswith("PT-") else code[:5] if code.startswith("PT-") and len(code) > 5 else code[:2]


def write(job):
    """The part of the files that comes from one font: {file: {flags, shapes, fills}}."""
    path, rows = job
    font, missing, out = Flags(ROOT / "dist" / path), [], {}
    for code in rows:
        glyph = font.find(sequence(code))
        if glyph not in font.plain and glyph not in font.paints:
            missing.append(code)
            continue
        pack = out.setdefault(file_of(code), {"flags": {}, "shapes": {}, "fills": {}})
        box, row = None, []
        try:
            parts = font.parts(glyph)
        except AssertionError:  # an emoji of Google's, painted in ways an SVG has not
            missing.append(code)
            continue
        for shape, fill in parts:
            d, b = font.shape(shape)
            if b:
                box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
                row += [pack["shapes"].setdefault(d, len(pack["shapes"])), pack["fills"].setdefault(fill, len(pack["fills"]))]
        pack["flags"][code] = [[round(v) for v in (box[0], -box[3], box[2] - box[0], box[3] - box[1])], row]
    return missing, out


def wanted():
    """{font: [code]} of every flag on the map and in the picker."""
    tree = json.loads(re.search(r"\{.*\}", (ROOT / "dist/atlas/tree.js").read_text(encoding="utf-8"), re.S)[0])
    out, towns = {}, {code for code, *_ in tree["tree"]}
    for code in tree["flags"]:
        if not code.endswith("~"):
            out.setdefault("FlagsRevampRegions.ttf" if code in tree["apart"] else "FlagsRevamp.ttf", []).append(code)
    for code in sorted(towns | {c for row in tree["more"].values() for c in row}):
        if len(code) > 6 and code[2] == "-" or code not in towns:
            out.setdefault("FlagsRevampTowns.ttf" if code.startswith("PT-") else "FlagsRevampOverseasTowns.ttf", []).append(code)
    for code in sorted(json.loads((ROOT / "parishes.json").read_text())):
        out.setdefault(parish_family(code).replace(" ", "") + ".ttf", []).append(code)
    rows = [json.loads(line.rstrip(",\n")) for line in (ROOT / "dist/picker.js").read_text("utf-8").splitlines() if line.startswith('["')]
    main_font = out["FlagsRevamp.ttf"]
    for text, _, group, code, *_ in rows:
        if group in ("Countries", "Regions", "Flags"):
            code = code or "_".join(f"{ord(c):x}" for c in text)
            if code == "XL-LEV":
                continue  # its designer allowed it in the font; not asked yet about pictures of it alone
            if code not in main_font and code not in out["FlagsRevampRegions.ttf"]:
                main_font.append(code)
    return out


def main():
    OUT.mkdir(exist_ok=True)
    packs, missing = {}, []
    with ProcessPoolExecutor() as pool:
        for gone, found in pool.map(write, wanted().items()):
            missing += gone
            for name, new in found.items():  # the regions of a country can be in two fonts
                pack = packs.setdefault(name, {"flags": {}, "shapes": {}, "fills": {}})
                shape, fill = ([pack[k].setdefault(v, len(pack[k])) for v in new[k]] for k in ("shapes", "fills"))
                for code, (box, row) in new["flags"].items():
                    pack["flags"][code] = [box, [(fill if i % 2 else shape)[v] for i, v in enumerate(row)]]
    for name, pack in packs.items():
        data = json.dumps({"flags": pack["flags"], "shapes": list(pack["shapes"]), "fills": list(pack["fills"])}, separators=(",", ":"))
        packed = base64.b64encode(gzip.compress(data.encode(), 9, mtime=0)).decode()
        (OUT / f"{name}.json").write_text(json.dumps({"gzip": packed}) + "\n")
    for old in OUT.glob("*"):
        if old.name.removesuffix(".json") not in packs:
            old.unlink()
    print(f"{sum(len(p['flags']) for p in packs.values())} flags in {len(packs)} files, {sum(f.stat().st_size for f in OUT.glob('*')) / 1e6:.1f} MB; without a glyph: {' '.join(missing) or 'none'}")


if __name__ == "__main__":
    main()
