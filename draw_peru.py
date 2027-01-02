#!/usr/bin/env python3
"""Draw the plain flags of regions of Peru after their descriptions. They are our own shapes. draw_regions.py writes them into regions/.
"""
import math

from draw_flags import group, letters, path, rect
from draw_lands import star, starred

WHITE = "#fff"


def junin():
    """A snowy mountain with a green one before it, on blue, under nine suns, one for each province."""
    w, h = 750, 500
    suns = [(375 + s * dx, y) for dx, y in ((94, 117), (175, 170), (245, 236), (297, 322)) for s in (-1, 1)] + [(375, 92)]
    return w, h, rect(0, 0, w, h, "#0d48af") + path(f"M0 {h}L375 135L{w} {h}z", WHITE, width=0) + path(f"M0 {h}L375 330L{w} {h}z", "#256f20", width=0) + starred(suns, 26, "#f5dc16", points=12, inner=.76)


def piura():
    """White, red and white, with eight gold stars on green at the hoist, one for each province."""
    w, h = 750, 510
    stars = [(28 + 57.5 * x, 36) for x in (0, 1, 2)] + [(57 + 57.5 * x, 84) for x in (0, 1)] + [(28 + 57.5 * x, 132) for x in (0, 1, 2)]
    return w, h, rect(0, 0, w, h, WHITE) + rect(0, 166, w, 179, "#cb0000") + rect(0, 0, 166, 166, "#007c2f") + starred([(x + 2, y) for x, y in stars], 20, "#fed700")


def puno():
    """Ordinance 003 of 2012: the stepped cross of the Andes, green over dark blue, edged white, with a golden sun, on blue."""
    w, h = 750, 500
    def steps(s, m, l):
        q = [(s, l), (s, m), (m, m), (m, s), (l, s)]
        ring = q + [(x, -y) for x, y in q[::-1]] + [(-x, -y) for x, y in q] + [(-x, y) for x, y in q[::-1]]
        return "M" + "L".join(f"{x} {y}" for x, y in ring) + "z"
    out = path(steps(32, 81.5, 131), WHITE, width=0) + path(steps(25, 74.3, 124), "#0b8b1b", width=0)
    out += path("M-124 0H124V25H74.3V74.3H25V124H-25V74.3H-74.3V25H-124z", "#000156", width=0) + star(60, "#fd0", points=13, inner=.52, turn=9)
    return w, h, rect(0, 0, w, h, "#0917d3") + group(out, w / 2, h / 2)


def tumbes():
    """A green ray between gold lines from a gold quarter with the name, on blue, edged gold at the hoist and above."""
    w, h, gold = 750, 500, "#ffce00"
    out = rect(0, 0, w, h, "#00319c") + path("M0 0L750 462V500H350z", gold, width=0) + path("M60 60L740 500H385z", "#009c31", width=0)
    out += rect(0, 0, w, 35, gold) + rect(0, 0, 33, h, gold) + path("M0 0H202A202 202 0 0 1 0 202z", gold, width=0)
    for i, char in enumerate("TUMBES"):  # read upwards, the heads of the letters to the corner
        a = math.radians((78, 65, 50, 36, 24.500, 13)[i])
        out += letters(char, 0, 0, 56, "#000", f"translate({170 * math.cos(a):.1f} {170 * math.sin(a):.1f}) rotate({math.degrees(a) - 90:.1f})")
    return w, h, out


DRAWN = {"PE-JUN": junin, "PE-PIU": piura, "PE-PUN": puno, "PE-TUM": tumbes}
