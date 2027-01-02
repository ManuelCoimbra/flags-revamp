#!/usr/bin/env python3
"""Trace free official pictures of flags (PNG, GIF, JPEG) into flat shapes.

python3 trace_pictures.py PICTURES OUT [CODE ...]: PICTURES holds MD-OR.jpg and so on; regions.json names the page each came from.
source/traced.json may give a flag "crop" (left, top, right, bottom, in parts of a hundred), "colours" (from the field up) and "ratio".
"weave" is a part with fine lines: left, top, right, bottom, and the numbers of its light and dark colour.
Only for pictures that are in the public domain, or official symbols in countries whose law keeps those out of copyright.
Needs numpy, scipy, Pillow and potracer.
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

from trace_flags import paths

SPEC = Path(__file__).resolve().parent / "source" / "traced.json"
SPEC = json.loads(SPEC.read_text("utf-8")) if SPEC.exists() else {}


def palette(a, most=9):
    """The flat colours of a picture, the commonest first."""
    s = a[:: max(1, a.shape[0] // 500), :: max(1, a.shape[1] // 750)].astype(np.int32)
    calm = (np.abs(np.diff(s, axis=0, append=s[-1:])).sum(2) < 24) & (np.abs(np.diff(s, axis=1, append=s[:, -1:])).sum(2) < 24)
    rest = s[calm]
    total, out = s.shape[0] * s.shape[1], []
    while len(rest) and len(out) < most:
        q = (rest // 12).dot([1, 100, 10000])
        v, n = np.unique(q, return_counts=True)
        middle = np.median(rest[q == v[n.argmax()]], axis=0)
        near = ((rest - middle) ** 2).sum(1) < 52 ** 2
        if near.sum() < total * .0009:
            break
        colour = np.median(rest[near], axis=0)
        if all(((colour - o) ** 2).sum() > 58 ** 2 for o in out):
            out.append(colour)
        rest = rest[~near]
    snap = lambda c: (255, 255, 255) if min(c) > 232 else (17, 17, 17) if max(c) < 42 else tuple(int(x) for x in c)
    return [snap(c) for c in out]


def one(job):
    picture, target, spec = job
    im = Image.open(picture).convert("RGBA")
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    if "crop" in spec:
        l, t, r, b = spec["crop"]
        im = im.crop((round(im.width * l / 100), round(im.height * t / 100), round(im.width * r / 100), round(im.height * b / 100)))
    if "rim" in spec:
        im = im.crop((spec["rim"], spec["rim"], im.width - spec["rim"], im.height - spec["rim"]))
    if im.width > 2000:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    k = 1 if im.width > 1400 else 2 if im.width > 800 else 3 if im.width > 420 else 5
    if str(picture).endswith(("jpg", "jpeg")):
        im = im.filter(ImageFilter.MedianFilter(3))
    colours = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in spec["colours"].split()] if "colours" in spec else palette(np.asarray(im))
    w, h = im.size
    a = np.asarray(im.resize((w * k, h * k), Image.BICUBIC)).astype(np.int32)
    away = np.stack([((a - np.array(c)) ** 2).sum(2) for c in colours])
    n, d = away.argmin(0), away.min(0)
    sure = d < spec.get("sure", 900)
    # what is no colour of the flag is a mixture: of the nearest sure colour and of the one that explains it best
    i = nd.distance_transform_edt(~sure, return_distances=False, return_indices=True)
    base = n[i[0], i[1]]
    dark = [q for q, c in enumerate(colours) if sum(c) < 150]
    table = np.array(colours, dtype=np.float32)
    y, x = np.where(~sure)
    pixel, under = a[y, x].astype(np.float32), table[base[y, x]]
    best, choice = ((pixel - under) ** 2).sum(1) ** .5, base[y, x].copy()
    for q, c in enumerate(table):
        near = nd.maximum_filter(sure & (n == q), 10 * k + 1)[y, x]
        way = c - under
        t = np.clip(((pixel - under) * way).sum(1) / np.maximum((way ** 2).sum(1), 1), 0, 1)
        cost = ((pixel - under - t[:, None] * way) ** 2).sum(1) ** .5 + np.where(near, 0, 9)
        better = (cost < best) & (base[y, x] != q)
        best = np.where(better, cost, best)
        choice = np.where(better, np.where(t > (spec.get("dark", spec.get("thin", .33)) if q in dark else spec.get("thin", .45)), q, base[y, x]), choice)
    n = n.copy()
    n[y, x] = choice
    if "weave" in spec:  # a pattern of fine lines: what is darker than its surroundings is a line
        l, t, r, b, light, line = spec["weave"]
        box = np.s_[round(h * k * t / 100):round(h * k * b / 100), round(w * k * l / 100):round(w * k * r / 100)]
        part, grey = n[box], a[box].sum(2).astype(np.float32)
        yellow = (a[box][..., 0] - a[box][..., 2] > 90) & (a[box][..., 0] > a[box][..., 1])
        seen = np.maximum(nd.uniform_filter(yellow.astype(np.float32), 9 * k), .01)
        part[yellow] = np.where(grey < nd.uniform_filter(grey * yellow, 9 * k) / seen - 22, line, light)[yellow]
    # a rim of a third colour along an edge of two is no part of the picture
    for q in range(len(colours)):
        if q in dark:
            continue
        m = n == q
        if not m.any():
            continue
        lab, _ = nd.label(m)
        core = nd.binary_erosion(m, iterations=max(1, k - 1))
        bad = m & ~np.isin(lab, np.unique(lab[core]))
        if bad.any() and not bad.all():
            j = nd.distance_transform_edt(bad, return_distances=False, return_indices=True)
            n = n[j[0], j[1]]
    order = list(range(len(colours)))
    out = f'<path fill="#%02x%02x%02x" d="M0 0H{w}V{h}H0z"/>' % colours[0]
    for q in order[1:]:
        m = n == q
        if m.sum() < 6 * k * k:
            continue
        m = m | (nd.binary_dilation(m, iterations=k) & (n > q))  # reaches under what lies above, so that no gaps show
        out += '<path fill="#%02x%02x%02x" d="%s"/>' % (*colours[q], paths(m, k, 3 * k * k))
    wide = round(h * spec["ratio"], 1) if "ratio" in spec else w
    if wide != w:
        out = f'<g transform="scale({wide / w:.5f} 1)">{out}</g>'
    Path(target).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wide} {h}">{out}</svg>\n', "utf-8")
    return Path(target).stem, len(out), " ".join("%02x%02x%02x" % c for c in colours)


if __name__ == "__main__":
    pictures, out, codes = Path(sys.argv[1]), Path(sys.argv[2]), set(sys.argv[3:])
    jobs = [(p, out / f"{p.stem}.svg", SPEC.get(p.stem, {})) for p in sorted(pictures.iterdir()) if p.suffix in (".png", ".gif", ".jpg", ".jpeg", ".PNG") and (not codes or p.stem in codes)]
    with ProcessPoolExecutor(3) as pool:
        for r in pool.map(one, jobs):
            print(*r)
