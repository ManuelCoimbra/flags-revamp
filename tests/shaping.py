"""Shape text with HarfBuzz and compare the results of two fonts: for test_text.py and test_scripts.py."""
import uharfbuzz as hb

UPEM = 2048
# Each source is rounded from 1000 units. In an outline two such roundings add up: accent and letter, or both edges.
TOLERANCE = [0] + [3] * 4 + [4] * 4  # cluster, advances and offsets, outline


def load(path):
    font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
    font.scale = (UPEM, UPEM)
    return font


def shape(font, text, script=None):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    if script:
        buf.script = script
    hb.shape(font, buf)
    out = []
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        e = font.get_glyph_extents(i.codepoint)
        out.append((i.cluster, p.x_advance, p.y_advance, p.x_offset, p.y_offset, e.x_bearing, e.y_bearing, e.width, e.height))
    return out


def valid(font, text):
    counts = []
    for flag in (hb.BufferFlags.DEFAULT, hb.BufferFlags.DO_NOT_INSERT_DOTTED_CIRCLE):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.flags = flag
        hb.shape(font, buf)
        counts.append([i.codepoint for i in buf.glyph_infos])
    return counts[0] == counts[1]


def same(a, b):
    return len(a) == len(b) and all(all(abs(p - q) <= t for p, q, t in zip(x, y, TOLERANCE)) for x, y in zip(a, b))
