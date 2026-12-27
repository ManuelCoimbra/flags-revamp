#!/usr/bin/env python3
"""Draw the plain flags of British counties after their descriptions. They are our own shapes. draw_regions.py writes them into regions/.

Counties: the descriptions are those of the UK Flag Registry. The flags are 3:5. The other counties are traced from the official pictures (trace_flags.py).
"""
import math

import charges as c
from draw_flags import f, group, path, rect

W, H = 1000, 600
WHITE, BLACK = "#fff", "#111"


def cross(x, y, broad, fill, w=W, h=H):
    return rect(x - broad / 2, 0, broad, h, fill) + rect(0, y - broad / 2, w, broad, fill)


def poly(points, fill, line=BLACK, width=0):
    return path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in points) + "z", fill, line, width)


# ---------------------------------------------------------------- counties


def gloucestershire():
    """2008, the Severn Cross: blue edged cream on green."""
    return W, H, rect(0, 0, W, H, "#8abd54") + cross(500, 300, 268, "#ffebb5") + cross(500, 300, 132, "#006adb")


def sutherland():
    """2018: a black saltire over a black cross on white; where they meet a gold sun."""
    x, y = 300, 300
    out = rect(0, 0, W, H, WHITE) + cross(x, y, 120, "#000")
    for a in (45, -45):
        out += c.turned(rect(-60, -700, 120, 1400, "#000"), a, x, y)
    a, b, n = 60, 60 + 60 * math.sqrt(2), 60 * math.sqrt(2)  # its points lie where the edges of the bars meet
    sun = poly([(-a, -b), (0, -n), (a, -b), (a, -a), (b, -a), (n, 0), (b, a), (a, a), (a, b), (0, n), (-a, b), (-a, a), (-b, a), (-n, 0), (-b, -a), (-a, -a)], "#ffd000")
    return W, H, out + group(sun, x, y)


# ---------------------------------------------------------------- French regions; 2:3


DRAWN = {"GB-GLS": gloucestershire, "GB-XSU": sutherland}
