"""Check the coding fonts: every letter takes one cell, and every flag and emoji two."""
import json
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import emoji  # noqa: E402
from build import sequence  # noqa: E402
from mono_font import CELL, WIDE  # noqa: E402

flags = [c for c, f in json.loads((ROOT / "flags.json").read_text("utf-8")).items() if not f.get("same_glyph")]
for style in ("", "-Bold"):
    path = ROOT / f"dist/FlagsRevampMono{style}.ttf"
    font, shaper = TTFont(path), hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))

    def shape(text, **features):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(shaper, buffer, features)
        return [(i.codepoint, p.x_advance) for i, p in zip(buffer.glyph_infos, buffer.glyph_positions)]

    assert font["name"].getDebugName(1) == "Flags Revamp Mono" and font["post"].isFixedPitch and font["OS/2"].panose.bProportion == 9
    assert font["OS/2"].usWeightClass == (700 if style else 400) and font["OS/2"].xAvgCharWidth == CELL
    assert {w for w, _ in font["hmtx"].metrics.values()} <= {0, CELL, WIDE}
    for text in (chr(c) for c in range(0x20, 0x7F)), "\u00e1\u00e7\u00f5\u00df\u0416\u03a9\u2192\u2500\u2502\u253c\u2588\ue0b0\u2764\u2713":
        for c in text:
            assert [w for _, w in shape(c)] == [CELL], (c, shape(c))
    code = "if (a != b && c >= 10) { return 'fi fl ffi' => x; } // ===="
    assert [w for _, w in shape(code)] == [CELL] * len(code)  # nothing joined: a cursor can stand before every sign
    for code in flags:
        glyphs = shape("".join(map(chr, sequence(code))))
        assert [w for _, w in glyphs if w] == [WIDE] and len(glyphs) == 1, (code, glyphs)
    signs = [s for s in ("\U0001f600", "\u2764\ufe0f", "\U0001f44d\U0001f3fd", "\U0001f469\u200d\U0001f4bb", "1\ufe0f\u20e3", "\U0001f3f3\ufe0f\u200d\U0001f308")]
    for sign in signs:
        assert shape(sign)[0][1] == WIDE and len(shape(sign)) == 1, (ascii(sign), shape(sign))
    print(path.name, len(flags), "flags,", len(font.getBestCmap()), "characters")
print("ok")
