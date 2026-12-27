"""Gold and silver with a sheen, as arms are usually printed: from side to side of each charge, whatever its parts are."""

from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
from lxml import etree
from picosvg.svg_transform import Affine2D

GOLD, SILVER = "#ffd21c", "#f4f5f7"  # what a program without gradients shows
SHEEN = {GOLD: ((0, "#dba812"), (.34, "#fdf490"), (.68, "#cd9705"), (1, "#fdc80c")),
         SILVER: ((0, "#bcbec3"), (.45, "#e4e5e8"), (.82, "#ffffff"), (1, "#ffffff"))}
NS = "{http://www.w3.org/2000/svg}"


class Sheen:
    """Collects the gradients of one picture."""

    def __init__(self):
        self.found = {}

    def __call__(self, content, span=None):
        """Content with its gold and silver shaded, over a span from left to right or over all that is of metal."""
        root = etree.fromstring(f'<g xmlns="{NS[1:-1]}">{content}</g>')
        parts = []

        def walk(element, place):
            if element.get("transform"):
                place = place.transform(Transform(*Affine2D.fromstring(element.get("transform"))))
            if element.get("fill") in SHEEN and element.get("d"):
                pen = BoundsPen(None)
                parse_path(element.get("d"), pen)
                if pen.bounds:
                    x0, y0, x1, y1 = pen.bounds
                    xs = [place.transformPoint(p)[0] for p in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
                    parts.append((element, place, min(xs), max(xs)))
            for child in element:
                walk(child, place)

        walk(root, Transform())
        if not parts:
            return content
        low, high = span or (min(p[2] for p in parts), max(p[3] for p in parts))
        for element, place, _, _ in parts:
            key = element.get("fill"), round(low, 1), round(high, 1), tuple(round(v, 4) for v in place.inverse())
            element.set("fill", f"url(#{self.found.setdefault(key, f'm{len(self.found)}')})")
        etree.cleanup_namespaces(root)
        return "".join(etree.tostring(e).decode().replace(f' xmlns="{NS[1:-1]}"', "") for e in root)

    def defs(self):
        out = ""
        for (metal, low, high, place), name in self.found.items():
            stops = "".join(f'<stop offset="{at}" stop-color="{colour}"/>' for at, colour in SHEEN[metal])
            out += (f'<linearGradient id="{name}" gradientUnits="userSpaceOnUse" x1="{low:g}" y1="0" x2="{high:g}" y2="0" '
                    f'gradientTransform="matrix({" ".join(f"{v:g}" for v in place)})">{stops}</linearGradient>')
        return f"<defs>{out}</defs>" if out else ""
