#!/usr/bin/env python3
"""French regions and provinces whose pictures on Wikimedia Commons ask for more than these fonts can keep to.

The fields follow the descriptions; the figures are not drawn here but taken from public-domain flags, see source/figures/.
"""
import math
import re
from pathlib import Path

from draw_flags import group, path, rect

FIGURES = Path(__file__).resolve().parent / "source" / "figures"


def clipped(shape, content, name):
    return f'<clipPath id="{name}"><path d="{shape}"/></clipPath><g clip-path="url(#{name})">{content}</g>'


def figure(name, x, y, high, recolour=()):
    """A free figure with its middle at x, y."""
    text = (FIGURES / f"{name}.svg").read_text("utf-8")
    left, top, w, h = map(float, re.search(r'viewBox="([^"]+)"', text)[1].split())
    body = re.sub(r"<!--.*?-->|^<svg[^>]*>|</svg>\s*$", "", text, flags=re.S).strip()
    for a, b in recolour:
        body = body.replace(a, b)
    s = high / h
    return group(body, round(x - s * (left + w / 2), 2), round(y - s * (top + h / 2), 2), round(s, 5))


def crown(x, y, wide, fill):
    """Five points on a band, standing on x, y."""
    s = wide / 20
    return group(path("M-8 0L-10 -11L-5.500 -5L-4 -12.500L0 -6L4 -12.500L5.500 -5L10 -11L8 0z", fill, width=0), x, y, s)


def provence_alpes_cote_dazur():
    """1999: Provence at the hoist, gold with four red pales; then the dolphin of Dauphiné above the crowned eagle of Nice."""
    red, gold, blue = "#ed2939", "#ffd203", "#002395"
    at = 552
    mid = (at + 900) / 2
    out = rect(0, 0, 900, 600, gold) + "".join(rect(round(at / 9 * n, 2), 0, round(at / 9, 2), 600, red) for n in (1, 3, 5, 7))
    out += rect(at, 300, 900 - at, 300, "#fff") + figure("dolphin", mid, 150, 250)
    x = mid - 86
    hills = f"M{x} 556c0-22 14-40 30-40 12 0 20 8 25 18 4-20 16-34 31-34s27 14 31 34c5-10 13-18 25-18 16 0 30 18 30 40z"
    out += path(hills, "#000", width=0)
    for y in (560, 574):
        out += path(f"M{x} {y}" + "q10.750 -9 21.500 0t21.500 0 21.500 0 21.500 0 21.500 0 21.500 0 21.500 0 21.500 0v7" + "q-10.750 9 -21.500 0t-21.500 0 -21.500 0 -21.500 0 -21.500 0 -21.500 0 -21.500 0 -21.500 0z", blue, width=0)
    return 900, 600, out + figure("eagle", mid, 420, 184, [("#da121a", red)]) + crown(mid + 1, 334, 26, red)


def sown(what, w, h, dx, dy, x0, y0):
    """Rows of a figure, every other row moved by half a step."""
    out, row, y = "", 0, y0
    while y < h + dy / 2:
        x = x0 - (dx / 2 if row % 2 else 0)
        while x < w + dx / 2:
            out += what(x, y)
            x += dx
        y, row = y + dy, row + 1
    return out


def burgundy_franche_comte():
    """The arms shown to the public on 12 July 2017, as a banner: modern Burgundy, twice the lion of Franche-Comté, old Burgundy."""
    blue, red, gold = "#0066cc", "#ed2939", "#ffd203"
    w, h, d = 500, 300, 53
    lis = lambda x, y: figure("lis", x, y, 78, [("#ffd700", gold)])
    new = rect(0, 0, w, h, "#fff") + clipped(f"M{d} {d}h{w - 2 * d}v{h - 2 * d}h{2 * d - w}z", rect(0, 0, w, h, blue) + sown(lis, w - d, h - d, 88, 65, 118, 86), "a")
    out = "".join(path(f"M{l} 0H{r}L{min(r, w - d)} {d}H{max(l, d)}z", red, width=0) for l, r in ((d - 53, 98), (174, 250), (326, 402)))
    out += "".join(path(f"M{l} {h}H{r}V{h - d}H{l}z", red, width=0) for l, r in ((98, 174), (250, 326), (402, w)))
    out += rect(0, 107, d, 86, red) + path(f"M{w} 0V107H{w - d}V{d}z", red, width=0) + rect(w - d, 193, d, h - 193, red)
    old = rect(0, 0, w, h, red) + clipped(f"M{d} {d}h{w - 2 * d}v{h - 2 * d}h{2 * d - w}z", rect(0, 0, w, h, gold) + "".join(path(f"M{x} {d}h134l394 194h-134z", blue, width=0) for x in (-343, -77, 189)), "b")
    billets = sown(lambda x, y: rect(x - 11, y - 23, 22, 46, gold), w, h, 96, 67, 44, 84 - 67)

    def comte(n):
        lion = figure("lion", 254, 164, 246, [("#f90000", gold)])
        return clipped(f"M0 0h{w}v{h}h{-w}z", rect(0, 0, w, h, blue) + billets + lion + crown(275, 52, 42, gold), n)

    return 1000, 600, new + out + group(comte("c"), w, 0) + group(comte("d"), 0, h) + group(old, w, h)


# The three provinces of the Basque lands in France, each as a banner of its arms, after their blazons
def labourd():
    """Per pale: gold with a red lion that holds a dart, point up; blue with a gold lily."""
    red, blue, gold = "#da121a", "#0055a4", "#ffd203"
    dart = path("M88 520V120h16v400z", red, width=0) + path("M96 44L138 150L96 124L54 150z", red, width=0)
    return 900, 600, rect(0, 0, 450, 600, gold) + rect(450, 0, 450, 600, blue) + dart + figure("lion", 250, 316, 400, [("#f90000", red)]) + figure("lis", 675, 300, 380, [("#ffd700", gold)])


def soule():
    """Red, a gold lion."""
    return 900, 600, rect(0, 0, 900, 600, "#da121a") + figure("lion", 450, 300, 480, [("#f90000", "#ffd203")])


def lower_navarre():
    """Red with the chains of Navarre in gold: a border, a cross and a saltire, and an emerald where they meet."""
    red, gold = "#da121a", "#ffd203"
    x0, y0, x1, y1, cx, cy = 210, 60, 690, 540, 450, 300
    out = rect(0, 0, 900, 600, red)
    lines = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    lines += [((cx, cy), end) for end in ((x0, y0), (cx, y0), (x1, y0), (x1, cy), (x1, y1), (cx, y1), (x0, y1), (x0, cy))]
    for (ax, ay), (bx, by) in lines:
        long = math.hypot(bx - ax, by - ay)
        n = round(long / 40)
        out += path(f"M{ax} {ay}L{bx} {by}", line=gold, width=9)
        for i in range(n + 1):
            x, y = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
            out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="{red}" stroke="{gold}" stroke-width="11"/>'
    return 900, 600, out + path(f"M{cx - 34} {cy - 46}h68l18 20v52l-18 20h-68l-18 -20v-52z", "#009b48", gold, 9)


DRAWN = {"FR-BFC": burgundy_franche_comte, "FR-PAC": provence_alpes_cote_dazur, "FR-XLA": labourd, "FR-XNB": lower_navarre, "FR-XSO": soule}
