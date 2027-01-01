#!/usr/bin/env python3
"""The flags of the kings of Portugal, for the timeline of the map: regions/XH-A.svg, XH-B.svg and XH-C.svg.

The shield and the armillary sphere are those of today's flag, flags/PT.svg, which is in the public domain; the crown is
ours. The kings changed the shape of the shield and of the crown over the years, which these do not follow.
"""
import re
from pathlib import Path

from draw_flags import group, rect
from parishes_11 import closed_crown

ROOT = Path(__file__).resolve().parent
BLUE, WHITE = "#0050a0", "#ffffff"


def arms_of_today():
    """(the armillary sphere, the shield): the two groups of flags/PT.svg after its fields, about 240, 205."""
    text = (ROOT / "flags/PT.svg").read_text("utf-8")
    body = text[text.index("<g"):text.rindex("</svg>")]
    second = [m.start() for m in re.finditer(r"<g[ >]", body)]
    depth = 0
    for m in re.finditer(r"<g[ >]|<g>|</g>", body):
        depth += -1 if m[0] == "</g>" else 1
        if depth == 0:
            return body[:m.end()], body[m.end():].strip()
    raise ValueError(second)


def flag(field, sphere):
    globe, shield = arms_of_today()
    # with the sphere, the arms stand in the middle as they are; alone, the shield is drawn larger
    if sphere:
        emblem = group(globe + shield, 450 - 240 * 1.35, 340 - 200 * 1.35, 1.35)
        crown = group(closed_crown(), 450, 176, 4.4)
    else:
        emblem = group(shield, 450 - 240 * 2.4, 392 - 206 * 2.4, 2.4)
        crown = group(closed_crown(), 450, 178, 6)
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="600" viewBox="0 0 900 600">'
            f"{field}{emblem}{crown}</svg>\n")


def main():
    white = rect(0, 0, 900, 600, WHITE)
    for code, svg in (("XH-A", flag(white, False)), ("XH-B", flag(white, True)), ("XH-C", flag(rect(0, 0, 450, 600, BLUE) + rect(450, 0, 450, 600, WHITE), False))):
        (ROOT / f"regions/{code}.svg").write_text(svg, "utf-8")
        print(code, len(svg))


if __name__ == "__main__":
    main()
