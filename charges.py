"""Charges that many arms share, in any colours: buildings, plants, animals, crosses, water and tools.

Each is drawn around 0, 0 (or upwards from it) in a size of its own; Arms.put() fits it into its place. These are our
own shapes for what the descriptions name.
"""
import math
import random
import re

import figures as fig
from draw_flags import circle, f, group, path, rect
from figures import along, piece, strokes, tube
from metals import GOLD, SILVER

RED, BLUE, GREEN, PURPLE, BLACK, SKIN = "#df0d14", "#0b2c9b", "#0d6a24", "#571072", "#16161a", "#f6d3b3"
BROWN, EARTH, DARK, WHITE, TAWNY = "#6b3f14", "#6e4413", "#0a3d14", "#fff", "#9a6230"


def ink(fill, soft="#8a9099"):
    """The colour of the lines inside a shape: those on black would not be seen if they were black."""
    return soft if fill == BLACK else "#3d3000" if fill == GOLD else "#3f4552" if fill == SILVER else BLACK


def tint(content, **colours):
    """The same figure in other colours: tint(lion(), gold=RED)."""
    names = {"gold": GOLD, "silver": SILVER, "red": RED, "blue": BLUE, "green": GREEN, "purple": PURPLE, "black": BLACK}
    for i, (old, new) in enumerate(colours.items()):
        content = content.replace(f'fill="{names[old]}"', f'fill="#new{i}"')
    for i, new in enumerate(colours.values()):
        content = content.replace(f'fill="#new{i}"', f'fill="{new}"')
    return content


def turned(content, angle, x=0, y=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(angle)})">{content}</g>'


def flipped(content):
    return group(content, 0, 0, -1, 1)


# ---------------------------------------------------------------- buildings; they stand on y = 0

def teeth(x0, x1, y, n, high, sharp=False):
    unit, d = (x1 - x0) / (2 * n - 1), ""
    for i in range(n):
        x = x0 + 2 * i * unit
        d += f"L{f(x)} {f(y - high)}" + (f"L{f(x + unit / 2)} {f(y - high * 1.6)}" if sharp else "") + f"L{f(x + unit)} {f(y - high)}"
        d += f"L{f(x + unit)} {f(y)}L{f(x + 2 * unit)} {f(y)}" if i < n - 1 else ""
    return d


def courses(x0, x1, y0, y1, fill, step=3, brick=5, slant=0, avoid=()):
    """The joints of a wall; with a slant its sides draw in upwards. avoid: boxes without joints, such as a gate."""
    rows = max(1, round((y1 - y0) / step))
    step, d = (y1 - y0) / rows, ""
    free = lambda x, y: not any(a < x < b and c < y < e for a, c, b, e in avoid)
    for i in range(rows):
        y = y1 - i * step
        a, b = x0 + slant * i / rows, x1 - slant * i / rows
        n = max(1, round((b - a) / brick))
        for j in range(n):  # stone by stone, so that a gate interrupts them
            u, v = a + j * (b - a) / n, a + (j + 1) * (b - a) / n
            if i and free((u + v) / 2, y):
                d += f"M{f(u)} {f(y)}H{f(v)}"
            x = u + (.5 if i % 2 else 0) * (b - a) / n
            if a + .4 < x < b - .4 and free(x, y - step / 2):
                d += f"M{f(x)} {f(y)}v{f(-step)}"
    return path(d, line=ink(fill), width=.32)


def gate(x, y, w, h, fill, pointed=False, frame=None, line=BLACK):
    top = f"C{f(x - w / 2)} {f(y - h + w * .3)} {f(x - w * .2)} {f(y - h + w * .1)} {f(x)} {f(y - h)}C{f(x + w * .2)} {f(y - h + w * .1)} {f(x + w / 2)} {f(y - h + w * .3)} {f(x + w / 2)} {f(y - h + w * .7)}" \
        if pointed else f"a{f(w / 2)} {f(w / 2)} 0 0 1 {f(w)} 0"
    foot = f"M{f(x - w / 2)} {f(y)}V{f(y - h + w * .7)}" if pointed else f"M{f(x - w / 2)} {f(y)}V{f(y - h + w / 2)}"
    out = gate(x, y, w + 1.8, h + .9, frame, pointed) if frame else ""
    return out + path(foot + top + f"V{f(y)}z", fill, line, .45)


def slot(x, y, w, h, fill, round_=False):
    return gate(x, y + h / 2, w, h, fill) if round_ else rect(x - w / 2, y - h / 2, w, h, fill, .4, BLACK)


def turret(x, foot, top, w, fill, light=None, n=3, brick=True, head=1.3, flare=5, windows=(), gates=(), sharp=False, slant=0, edge=.7):
    """One tower: its shaft, and a head with n merlons that stands out. windows: (part of the height, width, height)."""
    line = "#50535b" if fill == BLACK else BLACK
    a, b, neck = x - w / 2, x + w / 2, top + flare
    d = f"M{f(a - slant)} {f(foot)}L{f(a)} {f(neck + 1.6)}L{f(a - head)} {f(neck)}L{f(a - head)} {f(top + 2.4)}{teeth(a - head, b + head, top + 2.4, n, 2.4, sharp)}L{f(b + head)} {f(neck)}L{f(b)} {f(neck + 1.6)}L{f(b + slant)} {f(foot)}z"
    out = path(d, fill, line, edge)
    holes = [(x + dx * w, foot - part * (foot - top), ww, hh) for part, ww, hh, *rest in windows for dx in (rest[0] if rest else (0,))]
    avoid = [(u - ww / 2 - .3, v - hh / 2 - .5, u + ww / 2 + .3, v + hh / 2 + .5) for u, v, ww, hh in holes] + [(x - gw / 2 - 1, foot - gh - 1, x + gw / 2 + 1, foot + 1) for gw, gh in gates]
    if brick:
        out += courses(a - slant, b + slant, neck + 1.6, foot, fill, slant=slant, avoid=avoid) + courses(a - head, b + head, top + 2.4, neck, fill, step=2.6)
    out += path(f"M{f(a - head)} {f(neck)}H{f(b + head)}" + ("" if brick else f"M{f(a)} {f(neck + 1.6)}H{f(b)}"), line=line, width=.45)
    out += "".join(slot(u, v, ww, hh, light, True) for u, v, ww, hh in holes)
    return out + "".join(gate(x, foot, gw, gh, light, frame=fill) for gw, gh in gates)


def castle(fill, light, brick=True, gates=1, foot=True, tall=46, w=60, windows=1, sharp=False, pointed=False, n=3, bearing=""):
    """Three towers on a foot that stands out, the middle one the highest. 60 wide, 46 high unless told otherwise."""
    line = "#50535b" if fill == BLACK else BLACK
    side, base, k = tall * .74, tall * .3 if foot else 0, w / 60
    out = ""
    for s in (-1, 1):  # the walls between the towers
        a, b = sorted((s * 5 * k, s * 17 * k))
        top = -tall * .52
        out += path(f"M{f(a)} {f(-base)}L{f(a)} {f(top)}{teeth(a, b, top, 3, 2.2, sharp)}L{f(b)} {f(-base)}z", fill, line, .6)
        out += courses(a, b, top, -base, fill) if brick else ""
    open_ = lambda high: ((.68, 2.4 * k, 4.6),) if windows == 1 else ((.76, 2.3 * k, 4), (.52, 2.3 * k, 4)) if windows == 2 else ()
    for x in (-21 * k, 21 * k):
        out += turret(x, -base, -side, 11 * k, fill, light, n, brick, windows=open_(side), sharp=sharp)
    out += turret(0, -base, -tall, 12.4 * k, fill, light, n, brick, windows=open_(tall), sharp=sharp)
    places = {1: (0,), 3: (-21 * k, 0, 21 * k), 0: ()}[gates]
    big = lambda x: (8.4 * k if x == 0 else 6.4 * k, base * .82 if x == 0 else base * .68)
    if foot:
        out += path(f"M{f(-30 * k)} 0V{f(-base)}H{f(30 * k)}V0z", fill, line, .7)
        out += courses(-30 * k, 30 * k, -base, 0, fill, avoid=[(x - big(x)[0] / 2 - .6, -big(x)[1] - .6, x + big(x)[0] / 2 + .6, 1) for x in places]) if brick else path(f"M{f(-10.5 * k)} {f(-base)}V0M{f(10.5 * k)} {f(-base)}V0", line=line, width=.5)
    for x in places:
        gw, gh = big(x) if foot else (6.4 * k, tall * .26)
        out += gate(x, 0, gw, gh, light, pointed, None if fill == BLACK else fill)
    return out + (group(bearing, 0, -tall * .7) if bearing else "")


def tower(fill, light, brick=True, levels=2, windows=2, w=30, tall=48, slant=2.4, sharp=False, n=4):
    """A tower; with two levels a slimmer one rises from it (torre torreada)."""
    out = ""
    if levels == 1:
        return turret(0, 0, -tall, w * .8, fill, light, n + 1, brick, 1.8, 6, ((.62, 3, 5.4, (-.24, .24)),) if windows else (), ((w * .3, tall * .32),), sharp, slant)
    low = tall * .56
    out += turret(0, -low + 3, -tall, w * .56, fill, light, n, brick, 1.6, 5, ((.42, 2.8, 5, (-.24, .24) if windows == 2 else (0,)),) if windows else (), (), sharp, .8)
    return out + turret(0, 0, -low, w * .84, fill, light, n + 1, brick, 1.7, 5, ((.58, 3, 5, (-.33, .33)),) if windows else (), ((w * .29, low * .52),), sharp, slant)


def bridge(fill, arches=3, w=100, tall=22, brick=True, water="none", crenels=True, middle=1.0, pier=3.4):
    """From side to side, its road on y = -tall; one arch may be wider. The arches are open: water is their colour."""
    line, n = "#50535b" if fill == BLACK else BLACK, arches
    x0, total = -w / 2, n - 1 + middle
    span, d, x, spans = (w - pier * (n + 1)) / total, "", x0 + pier, []
    for i in range(n):
        own = span * (middle if i == n // 2 else 1)
        spans.append((x, x + own))
        x += own + pier
    d = f"M{f(x0)} 0V{f(-tall)}" + (teeth(x0, w / 2, -tall, max(5, round(w / 7)), 2.6) if crenels else f"H{f(w / 2)}") + f"L{f(w / 2)} 0"
    high = lambda a, b: min(max((b - a) / 2, tall * .56), tall * .74)
    for a, b in spans[::-1]:
        d += f"L{f(b)} 0A{f((b - a) / 2)} {f(high(a, b))} 0 0 0 {f(a)} 0"
    out = path(d + "z", fill, line, .6)
    if brick:
        ring = "".join(f"M{f(a - 1.2)} 0A{f((b - a) / 2 + 1.2)} {f(high(a, b) + 1.4)} 0 0 1 {f(b + 1.2)} 0" for a, b in spans)
        inside = lambda x, y: any(((x - (a + b) / 2) / ((b - a) / 2 + 1.4)) ** 2 + (y / (high(a, b) + 1.6)) ** 2 < 1 for a, b in spans)
        rows, joints = max(2, round(tall / 3)), ""
        for r in range(rows):
            y, m = -r * tall / rows, max(4, round(w / 5))
            for j in range(m):
                u = x0 + j * w / m
                if r and not inside(u + w / m / 2, y) and not inside(u, y) and not inside(u + w / m, y):
                    joints += f"M{f(u)} {f(y)}h{f(w / m)}"
                v = u + (.5 if r % 2 else 0) * w / m
                if v > x0 + .5 and not inside(v, y) and not inside(v, y - tall / rows):
                    joints += f"M{f(v)} {f(y)}v{f(-tall / rows)}"
        out += path(joints + f"M{f(x0)} {f(-tall)}H{f(w / 2)}", line=ink(fill), width=.32) + path(ring, line=line, width=.35)
    return out


def fountain(fill, water=SILVER):
    """Two basins on a foot, with water that rises and falls. 44 wide, 50 high."""
    out = ""
    for s in (-1, 1):
        for far, up, w in ((17, 40, 3.2), (10, 44, 3)):
            out += path(f"M0 -34C{s * 2} {-up - 4} {s * far} {-up - 4} {s * far} -30V-13H{s * (far - w)}V-29C{s * (far - w)} {-up + 1} {s * 3} {-up + 1} 0 -30z", water, width=.4)
            out += path(f"M{s * (far - w / 2)} -14V-29C{s * (far - w / 2)} {-up - 1} {s * 3} {-up - 1} {s} -32", line="#5b7fd0", width=.5)
    out += path("M-2 -12L-1.400 -24H1.400L2 -12zM-9 -27C-8 -22 -3 -21.500 -1.800 -21H1.800C3 -21.500 8 -22 9 -27zM-1.200 -27L-1.800 -33H1.800L1.200 -27z", fill, width=.6)
    out += path("M-10 -28.600H10V-26.600H-10z", fill, width=.5)
    return out + path("M-18 -11H18L17 -2H-17z", fill, width=.6) + path("M-20.500 -13.600H20.500V-10.600H-20.500zM-20.500 -2.600H20.500V0H-20.500z", fill, width=.6) + path("M-15.500 -8.500L-14.600 -4.500M15.500 -8.500L14.600 -4.500", line=ink(fill), width=.35)


# ---------------------------------------------------------------- water and ground, for a whole shield (100 wide)

def ripple(y, amp=2.6, n=3, x0=0, x1=100, start=True, back=False):
    """A wavy line from side to side, of n waves (or n and a half)."""
    w = (x1 - x0) / n
    sx, w = (x1, -w) if back else (x0, w)
    halves = round(2 * n)
    amp = -amp if back and halves % 2 == 0 else amp
    return f"{'M' if start else 'L'}{f(sx)} {f(y)}" + f"q{f(w / 4)} {f(-amp * 2)} {f(w / 2)} 0t{f(w / 2)} 0" + f"t{f(w / 2)} 0" * (halves - 2)


def bar(y, high, fill, amp=2.6, n=3, x0=0, x1=100, line=.35):
    """One wavy bar with its middle on y."""
    return path(ripple(y - high / 2, amp, n, x0, x1) + ripple(y + high / 2, amp, n, x0, x1, False, True) + "z", fill, width=line)


def bars(top, foot, colours, amp=2.4, n=3, close=True):
    """Wavy bars that touch, from top to foot; the last one fills what is left."""
    step = (foot - top) / len(colours)
    out = ""
    for i, colour in enumerate(colours):
        out += path(ripple(top + i * step, amp, n) + ("V122H0z" if i == len(colours) - 1 and close else ripple(top + (i + 1) * step, amp, n, start=False, back=True) + "z"), colour, width=.4)
    return out


def ground(top, fill, rough=1.2, seed=1, light=None):
    """Earth from side to side, with a few tufts or cracks."""
    r = random.Random(seed)
    points = [(x, top + r.uniform(-rough, rough)) for x in range(0, 101, 10)]
    out = path("M0 122L" + fig.spline(points)[1:] + "L100 122z", fill, width=.6)
    line = light or ink(fill, "#0d6a24")
    d = ""
    for _ in range(26):
        x, y = r.uniform(3, 97), top + 3 + r.random() * (116 - top)
        d += f"M{f(x)} {f(y)}q{f(r.uniform(1.5, 3))} {f(r.uniform(-1.6, .4))} {f(r.uniform(4, 8))} {f(r.uniform(-.8, .8))}"
    return out + path(d, line=line, width=.45)


def rocks(fill, w=80, high=30, light=None, seed=3, peak=0.0, flat=.3):
    """A heap of rocks on y = 0, highest around its peak (from -1 to 1), each stone with its own edge."""
    r, out, line = random.Random(seed), "", light or ink(fill, "#aeb3bd")
    height = lambda x: high * max(0, 1 - max(0, abs(x / (w / 2) - peak) - flat) / (1 - flat + abs(peak) * (1 if x * peak < 0 else -1))) ** .8
    edge, x = [(-w / 2, 0)], -w / 2
    while x < w / 2 - 4:
        x += r.uniform(3.5, 6.5)
        edge += [(x, -max(0, height(x) + r.uniform(-1.4, 1.2)))]
    edge += [(w / 2, 0)]
    out = path("M" + "L".join(f"{f(a)} {f(b)}" for a, b in edge) + "V60H" + f(-w / 2) + "z", fill, width=.7)
    d = ""
    for a, b in edge[1:-1]:  # cracks that run down from the edge
        x, y = a, b
        for _ in range(int(-b / 5) + 1):
            u, v = x + r.uniform(-3, 3), y + r.uniform(3, 5.4)
            if v > -.5:
                break
            d += f"M{f(x)} {f(y)}L{f(u)} {f(v)}" + (f"L{f(u + r.uniform(2.5, 5))} {f(v - r.uniform(-1, 1.6))}" if r.random() < .6 else "")
            x, y = u, v
    return out + path(d, line=line, width=.45, more=' stroke-linecap="round"')


# ---------------------------------------------------------------- plants

def crown_of_leaves(w, h, fill, dark=BLACK, seed=1, lobes=13, tufts=22):
    """The top of a tree: a cloud of leaves around 0, 0."""
    r = random.Random(seed)
    points = []
    for i in range(lobes):
        a = 2 * math.pi * i / lobes
        points.append((w / 2 * math.cos(a) * r.uniform(.9, 1), h / 2 * math.sin(a) * r.uniform(.9, 1)))
    d = f"M{f(points[0][0])} {f(points[0][1])}"
    for i in range(lobes):
        (x0, y0), (x1, y1) = points[i], points[(i + 1) % lobes]
        long = math.hypot(x1 - x0, y1 - y0) * .58
        d += f"A{f(long)} {f(long)} 0 0 1 {f(x1)} {f(y1)}"
    out = path(d + "z", fill, width=.7)
    marks = ""
    for _ in range(tufts):
        a, k = r.uniform(0, 2 * math.pi), math.sqrt(r.random()) * .84
        x, y = w / 2 * k * math.cos(a), h / 2 * k * math.sin(a)
        s = min(w, h) * .055
        marks += f"M{f(x - 2 * s)} {f(y)}q{f(s * .9)} {f(s * 1.5)} {f(s * 2)} {f(s * .2)}q{f(s * .9)} {f(s * 1.5)} {f(s * 2)} {f(-s * .1)}"
    return out + path(marks, line=dark, width=.55, more=' stroke-linecap="round"')


def trunk(high, w, fill, roots=True, forks=3, spread=16, seed=2):
    """From y = 0 up; roots spread below it."""
    r = random.Random(seed)
    out = ""
    for i in range(forks):
        a = (i - (forks - 1) / 2) / max(1, forks - 1) * 2
        out += tube([(0, -high * .6), (a * spread * .35, -high * .85), (a * spread * .6, -high * 1.18)], [w * .7, w * .5, w * .28], fill, .5)[0]
    if roots:
        for s, far, down in ((-1, 1, .1), (1, 1, .12), (-1, .7, .45), (1, .66, .48), (-.2, .5, .62)):
            x = s * spread * far * .72
            out += tube([(s * w * .2, -1.5), (x * .5, 1.5 + down * spread * .3), (x * .8, 1 + down * spread * .5), (x, 2.4 + down * spread * .62)], [w * .55, w * .3, w * .18, w * .06], fill, .35)[0]
    body = piece(fill, [(-w * .62, .6), (-w * .42, -high * .16), (-w * .4, -high * .7)], [(-w * .4, -high * .7), (0, -high * .8), (w * .4, -high * .7)], [(w * .4, -high * .7), (w * .42, -high * .16), (w * .62, .6)], [(w * .62, .6), (0, 1.8), (-w * .62, .6)], width=.55)
    return out + body + strokes([(-w * .12, -2), (-w * .2, -high * .3), (0, -high * .55)], [(w * .18, -high * .1), (w * .12, -high * .4)], line=ink(fill), width=.35)


def spots(w, h, n, seed=5):
    """n places inside an oval, well apart."""
    r, got = random.Random(seed), []
    best = math.sqrt(w * h / n) * .74
    while len(got) < n:
        a, k = r.uniform(0, 2 * math.pi), math.sqrt(r.random()) * .8
        x, y = w / 2 * k * math.cos(a), h / 2 * k * math.sin(a)
        if all(math.hypot(x - u, y - v) > best for u, v in got):
            got.append((x, y))
        best *= .996
    return got


def tree(fill=GREEN, fruit=None, stem=BLACK, roots=True, w=46, h=26, high=24, thick=4.6, n=9, size=1.7, shape="round", seed=1, cork=None):
    """Oak, cork oak, olive, orange: a crown on a trunk. cork: the colour of the part without bark."""
    y = -high - h * .36
    out = trunk(high, thick, stem, roots, 4, w * .42, seed)
    if cork:
        out += piece(cork, [(-thick * .5, -high * .08), (-thick * .42, -high * .5)], [(-thick * .42, -high * .5), (0, -high * .46), (thick * .42, -high * .5)], [(thick * .42, -high * .5), (thick * .5, -high * .08)], [(thick * .5, -high * .08), (0, -high * .04), (-thick * .5, -high * .08)], width=.4)
    out += group(crown_of_leaves(w, h, fill, DARK if fill == GREEN else ink(fill), seed, 15 if shape == "round" else 19, int(w * h / 42)), 0, y)
    if fruit:
        out += "".join(circle(x, y + b, size, fruit, .4, BLACK) for x, b in spots(w * .94, h * .86, n, seed + 4))
    return out


def fir(fill=GREEN, fruit=None, stem=BLACK, roots=True, tall=52, w=24, rows=7):
    """A pine with whorls of branches that point up."""
    out = trunk(tall * .62, 2.8, stem, roots, 1, 10)
    out += path(f"M0 {f(-tall * .3)}V{f(-tall * .97)}", line=stem, width=1)
    r, needles, twigs = random.Random(3), "", ""
    for i in range(rows):
        y, half = -tall * (.34 + .54 * i / (rows - 1)), w / 2 * (1 - .78 * i / (rows - 1))
        for s in (-1, 1):
            tip = (s * half, y - half * .62)
            twigs += f"M0 {f(y)}Q{f(s * half * .6)} {f(y - half * .1)} {f(tip[0])} {f(tip[1])}"
            for j in range(1, 6):  # its needles, in tufts
                t = j / 5
                x, v = tip[0] * t, y + (tip[1] - y) * t ** 1.5
                for turn in (-150, -110, -60, -20) if s > 0 else (-30, -70, -120, -160):
                    long = 3.4 * (1 - .35 * i / rows)
                    a = math.radians(turn + r.uniform(-8, 8))
                    needles += f"M{f(x)} {f(v)}l{f(long * math.cos(a) + .5)} {f(long * math.sin(a))}"
    out += path(twigs, line=stem, width=.7) + path(needles, line=fill, width=1, more=' stroke-linecap="round"')
    out += path(f"M0 {f(-tall)}L1.600 {f(-tall * .88)}H-1.600z", fill, line=fill, width=.6)
    if fruit:
        out += "".join(turned(cone(fruit), 0, s * w * k, -tall * y) for s, k, y in ((-1, .27, .43), (1, .27, .43), (-1, .2, .6), (1, .2, .6), (0, 0, .52), (0, 0, .74)))
    return out


def cone(fill=GOLD, k=1):
    """A pine cone. 5 high."""
    out = path("M0 -2.800C2 -2.200 2.300 .8 0 2.800C-2.300 .8 -2 -2.200 0 -2.800z", fill, width=.4)
    return group(out + path("M-1.600 -.9L.8 1.600M-1.500 .7L-.2 1.900M-1 -1.900L1.500 .5M1.600 -.9L-.8 1.600M1 -1.900L-1.500 .5", line=ink(fill), width=.25), 0, 0, k)


def vine_leaf(fill=GREEN, line=None):
    """Five lobes with teeth, its stalk at 0, 0 and its tip up. 15 wide, 14 high."""
    half = "M0 0L1.500 -1.200L4.600 .6L4.700 -1.500L7.200 -1.800L6 -3.900L7.700 -5.800L5.400 -6.600L5.900 -9L3.700 -8.600L2.900 -10.300L1.900 -9.700L1.400 -12.400L0 -14.300"
    left = re.sub(r"L(-?[\d.]+) (-?[\d.]+)", lambda m: f"L{f(-float(m[1]))} {m[2]}", half)
    points = re.findall(r"L(-?[\d.]+) (-?[\d.]+)", left)[::-1]
    shape = half + "".join(f"L{a} {b}" for a, b in points) + "z"
    return path(shape, fill, width=.45) + path("M0 -.4V-11.600M0 -2L4.600 -6.600M0 -2L-4.600 -6.600M0 -1L5 -1.100M0 -1L-5 -1.100M0 -6.500L1.900 -8.700M0 -6.500L-1.900 -8.700", line=line or (DARK if fill == GREEN else ink(fill)), width=.4)


def bunch(fruit=PURPLE, leaf=GREEN, leaves=2, stalk=None, tendrils=True):
    """A bunch of grapes under vine leaves. About 30 wide, 34 high."""
    stalk, out = stalk or leaf, ""
    shine = "#a878bd" if fruit == PURPLE else WHITE if fruit in (GOLD, SILVER, GREEN) else "#ffb0a8"
    out += path("M0 -7C.6 -10 -1.200 -12 .8 -16", line=BLACK, width=2.1) + path("M0 -7C.6 -10 -1.200 -12 .8 -16", line=stalk, width=1.3)
    if tendrils:
        out += path("M.4 -12C5 -18 9 -17 8 -14.500C7 -12.500 5 -14.500 7 -16.500C9 -18.500 12 -18 13 -16", line=stalk, width=.7)
    if leaves:
        out += turned(group(vine_leaf(leaf), 0, 0, 1.450), -72, -2, -7) + turned(group(vine_leaf(leaf), 0, 0, 1.450), 72, 2, -7)
    rows = ((-5, (-7.6, -2.6, 2.6, 7.6)), (-1, (-9.6, -4.900, 0, 4.900, 9.6)), (3.2, (-7.2, -2.4, 2.4, 7.2)), (7.4, (-4.6, 0, 4.6)), (11.4, (-2.3, 2.3)), (15.200, (0,)))
    for y, xs in rows[::-1]:
        for x in xs:
            out += circle(x, y, 2.9, fruit, .5, BLACK) + path(f"M{f(x - 1.700)} {f(y - .3)}q.1 -1.200 1.200 -1.500", line=shine if fruit == PURPLE else ink(fruit), width=.45)
    if leaves == 3:
        out += turned(group(vine_leaf(leaf), 0, 0, .8), 0, 0, -5)
    return out


def ear(fill=GOLD, stalk=30, beard=9, leaf=None, n=7):
    """An ear of wheat that stands on 0, 0."""
    out = path(f"M0 0V{f(-stalk)}", line=BLACK, width=1.3) + path(f"M0 0V{f(-stalk - 2)}", line=fill, width=.8)
    top = -stalk - n * 2.500
    if beard:
        out += path("".join(f"M{f(s * 1.2)} {f(-stalk - i * 2.500 - 1.5)}L{f(s * (2.600 + (n - i) * .45))} {f(-stalk - i * 2.500 - 3 - beard)}" for i in range(n) for s in (-1, 1)) + f"M0 {f(top)}V{f(top - beard)}", line=fill if fill != SILVER else "#c3c8d0", width=.5)
    for i in range(n):
        y, k = -stalk - i * 2.500, 1 - .3 * abs(i - n * .4) / n
        for s in (-1, 1):
            out += path(f"M0 {f(y)}C{f(s * 3.400 * k)} {f(y - .4)} {f(s * 3.800 * k)} {f(y - 3)} {f(s * 2 * k)} {f(y - 4.800)}C{f(s * .8)} {f(y - 4)} 0 {f(y - 2)} 0 {f(y)}z", fill, width=.4)
    out += path(f"M0 {f(top + 1)}C1.700 {f(top)} 1.400 {f(top - 3)} 0 {f(top - 4.400)}C-1.400 {f(top - 3)} -1.700 {f(top)} 0 {f(top + 1)}z", fill, width=.4)
    if leaf:
        out += path(f"M0 {f(-stalk * .3)}C3 {f(-stalk * .5)} 6 {f(-stalk * .7)} 8.500 {f(-stalk * .55)}C6 {f(-stalk * .55)} 3 {f(-stalk * .3)} 0 {f(-stalk * .15)}z", leaf, width=.4)
    return out


def cob(fill=GOLD, leaf=GREEN, n=4, stalk=0):
    """An ear of maize among its leaves, around 0, 0. 20 wide, 34 high."""
    out = path(f"M0 8V{f(17 + stalk)}", line=BLACK, width=2.2) + path(f"M0 8V{f(17 + stalk)}", line=leaf, width=1.5)
    for s in (-1, 1):
        out += path(f"M0 13C{s * 6} 10 {s * 6.500} 0 {s * 9} -5C{s * 11} -1 {s * 9} 11 0 16z", leaf, width=.5) + path(f"M{s * 1} 13C{s * 6.500} 10 {s * 7.500} 2 {s * 8.800} -3", line=ink(leaf), width=.3)
    out += path("M0 -17C4.200 -14 5.200 -4 4.600 6C4 11 -4 11 -4.600 6C-5.200 -4 -4.200 -14 0 -17z", fill, width=.55)
    grains = ""
    for i in range(10):
        y = -13.500 + i * 2.300
        half = 4.400 * math.sqrt(max(0, 1 - max(0, (-4 - y) / 13.5) ** 2))
        grains += f"M{f(-half)} {f(y)}Q0 {f(y + 1.200)} {f(half)} {f(y)}"
    out += path(grains + "M0 -16.500V8M-2.300 -14C-2.800 -6 -2.800 0 -2.400 8M2.300 -14C2.800 -6 2.800 0 2.400 8", line=ink(fill), width=.35)
    for s in (-1, 1):
        out += path(f"M0 14C{s * -1} 8 {s * 3} 2 {s * 5.600} -2C{s * 7.500} 3 {s * 6} 12 0 15.500z", leaf, width=.5) + path(f"M{s * .6} 13C{s * 1.5} 8 {s * 3.500} 4 {s * 5.400} 0", line=ink(leaf), width=.3)
    return out


def bow(fill=RED, k=1):
    """A ribbon tied in a bow around stalks. 22 wide."""
    out = ""
    for s in (-1, 1):
        out += path(f"M0 0C{s * 3} 3 {s * 5} 6 {s * 9} 6.500L{s * 7.600} 8L{s * 9.500} 9.800C{s * 5} 9.500 {s * 1} 5 {-s * .5} 1z", fill, width=.4)
        out += path(f"M0 0C{s * 3} -5 {s * 9} -6 {s * 10.500} -3C{s * 11.500} 0 {s * 6} 2.500 0 .6z", fill, width=.45) + path(f"M{s * 2} -.2C{s * 4} -2 {s * 7} -2.800 {s * 8.500} -2", line=ink(fill), width=.35)
    return group(out + path("M-1.800 -1.700H1.800V1.700H-1.800z", fill, width=.45), 0, 0, k)


def sheaf(plants, tie=RED, angle=16, cross=10):
    """Plants that stand on 0, 0, spread like a fan and tied where they cross, `cross` above their feet."""
    n, out = len(plants), ""
    order = sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2))
    for i in order:
        a = (i - (n - 1) / 2) * angle
        x, y = -cross * math.sin(math.radians(a)), -cross + cross * math.cos(math.radians(a))
        out += turned(plants[i], a, x, y)
    return out + (group(bow(tie), 0, -cross) if tie else "")


def blade(long, broad, fill, line=None, toothed=0):
    """A leaf from 0, 0 to the right."""
    if toothed:  # a leaf of oak or chestnut
        d, back = "M0 0", ""
        for i in range(toothed):
            t0, t1 = i / toothed, (i + 1) / toothed
            h = broad * math.sin(math.pi * (t0 + t1) / 2) + broad * .15
            d += f"Q{f(long * t0)} {f(-h * 1.300)} {f(long * (t0 + t1) / 2)} {f(-h)}Q{f(long * t1)} {f(-h * 1.100)} {f(long * t1)} {f(-h * .55 if i < toothed - 1 else 0)}"
        for i in range(toothed - 1, -1, -1):
            t0, t1 = i / toothed, (i + 1) / toothed
            h = broad * math.sin(math.pi * (t0 + t1) / 2) + broad * .15
            back += f"Q{f(long * t1)} {f(h * 1.300)} {f(long * (t0 + t1) / 2)} {f(h)}Q{f(long * t0)} {f(h * 1.100)} {f(long * t0)} {f(h * .55 if i else 0)}"
        shape = d + back + "z"
    else:
        shape = f"M0 0C{f(long * .25)} {f(-broad)} {f(long * .7)} {f(-broad * .9)} {f(long)} 0C{f(long * .7)} {f(broad * .9)} {f(long * .25)} {f(broad)} 0 0z"
    return path(shape, fill, width=.4) + path(f"M{f(long * .05)} 0H{f(long * .85)}", line=line or (DARK if fill == GREEN else ink(fill)), width=.3)


def branch(points, fill=GREEN, fruit=BLACK, stem=None, kind="olive", step=5.2, long=9, seed=1, first=.12):
    """A branch along a line of points, with leaves on both sides and fruit between them."""
    stem = stem or fill
    r, fine = random.Random(seed), []
    p = [points[0], *points, points[-1]]
    for i in range(len(points) - 1):
        a, b, c, e = p[i:i + 4]
        for s in range(12):
            t = s / 12
            fine.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - e[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + e[j]) * t ** 3) for j in (0, 1)))
    fine.append(points[-1])
    total, places, run, last = sum(math.dist(a, b) for a, b in zip(fine, fine[1:])), [], 0, None
    want = total * first
    for a, b in zip(fine, fine[1:]):
        run += math.dist(a, b)
        if run >= want:
            places.append((b[0], b[1], math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))))
            want += step
    if kind in ("oak", "chestnut", "orange"):
        places = places[::2]
    n = len(points)
    out = tube(points, [1.7 - 1.1 * i / (n - 1) for i in range(n)], stem, .35)[0]
    broad, toothed, open_ = {"olive": (1.7, 0, 42), "laurel": (2.3, 0, 40), "oak": (2.500, 4, 52), "orange": (2.700, 0, 50), "chestnut": (2.300, 5, 45)}[kind]
    for i, (x, y, a) in enumerate(places):
        for s in (-1, 1):
            out += turned(blade(long * r.uniform(.88, 1.06), broad * long / 9, fill, toothed=toothed), a + s * open_ + r.uniform(-7, 7), x, y)
        if fruit and i % 2 == 0:
            for s in ((-1, 1) if i % 4 else (1,)):
                t = math.radians(a + s * 88)
                u, v = x + 4.600 * math.cos(t), y + 4.600 * math.sin(t)
                out += path(f"M{f(x)} {f(y)}L{f(u)} {f(v)}", line=stem, width=.6)
                out += turned(acorn(fruit, stem), math.degrees(t) + 90, u, v) if kind == "oak" else circle(u, v, 2.900 if kind == "orange" else 1.5, fruit, .4, BLACK)
    x, y, a = *points[-1], places[-1][2]
    return out + turned(blade(long, broad * long / 9, fill, toothed=toothed), a, x, y)


def acorn(fill=GOLD, cup=GREEN, k=1):
    out = path("M-1.500 0C-1.500 -2.500 -.6 -3.600 0 -4.200C.6 -3.600 1.500 -2.500 1.500 0z", fill, width=.35) + path("M-1.900 .4C-1.900 -1.200 1.900 -1.200 1.900 .4C1.400 2.200 -1.400 2.200 -1.900 .4z", cup, width=.35)
    return group(out, 0, 0, k)


def big_acorn(fill=GREEN, leaf=GREEN):
    """An acorn in its cup, between two leaves of oak on a stalk. 24 wide, 26 high."""
    out = path("M0 6V15", line=BLACK, width=2) + path("M0 6V15", line=leaf, width=1.300)
    out += "".join(turned(blade(15, 2.900, leaf, toothed=4), a, 0, 11) for a in (-150, -30))
    out += path("M-4.800 -1C-5.200 -7 -2.200 -10 -.7 -10.800L0 -13L.7 -10.800C2.200 -10 5.200 -7 4.800 -1z", fill, width=.55)
    return out + path("M-6 0C-6 -3.500 6 -3.500 6 0C5.500 6.500 -5.500 6.500 -6 0z", leaf, width=.55) + path("M-5 0L-2 4.500M-2.300 -1.800L2.300 4.500M1.300 -2.300L4.600 2.500M5 0L2 4.500M2.300 -1.800L-2.300 4.500M-1.300 -2.300L-4.600 2.500", line=ink(leaf, "#c3c8d0") if fill != leaf else "#4f9a5b", width=.4)


def garland(x0=0, spread=26, high=40, fill=GREEN, fruit=BLACK, kind="olive", other=None, tie=RED, **more):
    """Two branches with their feet crossed on 0, 0 that rise at both sides. other: (kind, fruit) of the one at the right."""
    line = [(-6, 7), (4, 1), (spread * .55, -high * .16), (spread * .9, -high * .45), (spread, -high * .75), (spread * .84, -high)]
    kind2, fruit2 = other or (kind, fruit)
    out = flipped(branch(line, fill, fruit, kind=kind, **more)) + branch(line, fill, fruit2, kind=kind2, **more)
    return out + (group(bow(tie), 0, 3.500) if tie else "")


def palm(fill=GREEN, long=46, n=17, reach=None):
    """A leaf of palm that stands on 0, 0. reach: how long its leaves are."""
    reach = reach or long * .24
    out = path(f"M0 0V{f(-long)}", line=BLACK, width=1.7) + path(f"M0 0V{f(-long)}", line=fill, width=1.1)
    d = ""
    for i in range(n):
        t = i / (n - 1)
        y, far = -long * (.2 + .78 * t), reach * math.sin(math.pi * (.2 + .72 * t))
        for s in (-1, 1):
            d += f"M0 {f(y)}L{f(s * far)} {f(y - far * 1.050)}L{f(s * far * .5)} {f(y - far * .3)}L0 {f(y + 1.400)}z"
    return out + path(d, fill, width=.3) + path(f"M0 {f(-long * .96)}L1.200 {f(-long * 1.030)}L0 {f(-long * 1.120)}L-1.200 {f(-long * 1.030)}z", fill, width=.3)


def pomegranate(fill=GOLD, seeds=RED, leaf=None, down=False):
    """Split open to show its seeds. 16 wide, 22 high without its leaves."""
    out = ""
    if leaf:
        out += path("M0 7V14", line=BLACK, width=2) + path("M0 7V14", line=leaf, width=1.300)
        for s in (-1, 1):
            out += turned(blade(12, 3.600, leaf), -22 if s > 0 else 202, 0, 11)
    fruit = path("M-2.500 -6.500L-5 -11.500L-2 -9.800L0 -12.500L2 -9.800L5 -11.500L2.500 -6.500z", fill, width=.5) + circle(0, 0, 7.600, fill, .55, BLACK)
    fruit += path("M0 -6.200C4.600 -3 4.600 3 0 6.500C-4.600 3 -4.600 -3 0 -6.200z", seeds, width=.45)
    fruit += "".join(circle(x, y, .62, "none", .3, "#3c0207" if seeds == RED else "#c79fd6") for x, y in ((0, -4), (-1.300, -2.300), (1.300, -2.300), (0, -1), (-2.200, -.3), (2.200, -.3), (-1.200, 1), (1.200, 1), (0, 2.500), (-1.500, 3), (1.500, 3), (0, 4.600)))
    return out + (group(fruit, 0, 0, 1, -1) if down else fruit)


def lis(fill=GOLD, line=BLACK):
    """A fleur-de-lis. 24 wide, 30 high."""
    side = "M2 3C2.500 -4 5 -9 9 -9.500C12.500 -9.800 13.500 -5.500 11 -3.200C10.800 -5 9.500 -5.800 8 -5C5.600 -3.600 5.200 0 5 3z"
    left = path(side, fill, line, .55)
    foot = path("M1.600 6C2 9 4.500 11.500 7.500 10C6.500 13 3 13 1.200 10.500z", fill, line, .5)
    out = left + flipped(left) + foot + flipped(foot) + path("M0 -16C3.500 -11.500 4.500 -8 2.800 -3C2 -.5 2 1.500 2 3H-2C-2 1.500 -2 -.5 -2.800 -3C-4.500 -8 -3.500 -11.500 0 -16zM-1.600 6H1.600C1.600 9 1 12 0 14.500C-1 12 -1.600 9 -1.600 6z", fill, line, .55)
    return out + path("M-5.500 3H5.500V6H-5.500z", fill, line, .5) + path("M0 -12V1", line=ink(fill), width=.35)


def rose(fill=RED, seed=GOLD, leaf=GREEN):
    """The rose of heraldry: five petals, seeded and with leaves between. 24 wide."""
    out = ""
    for i in range(5):
        out += turned(path("M0 -6L1.700 -12L0 -13.200L-1.700 -12z", leaf, width=.35), 36 + 72 * i)
    for i in range(5):
        out += turned(path("M0 0L-5.300 -6.800C-6.800 -9.600 -4.600 -11.200 -2.800 -11C-1.500 -10.900 -.5 -10.300 0 -9.500C.5 -10.300 1.500 -10.900 2.800 -11C4.600 -11.200 6.800 -9.600 5.300 -6.800z", fill, width=.5), 72 * i)
    for i in range(5):
        out += turned(path("M0 0L-2.900 -3.800C-3.600 -5.200 -2.400 -6 -1.400 -5.900C-.7 -5.800 -.3 -5.500 0 -5C.3 -5.500 .7 -5.800 1.400 -5.900C2.400 -6 3.600 -5.200 2.900 -3.800z", fill, width=.4), 72 * i + 36)
    return out + circle(0, 0, 1.900, seed, .4, BLACK)


# ---------------------------------------------------------------- the sky

def sun(fill=GOLD, n=16, visage=True):
    """24 wide, with a face."""
    points = []
    for k in range(2 * n):
        a, r = math.pi * k / n, (12 if k % 4 == 0 else 10.300) if k % 2 == 0 else 6.900
        points.append(f"{f(r * math.sin(a))} {f(-r * math.cos(a))}")
    out = path("M" + "L".join(points) + "z", fill, width=.45) + circle(0, 0, 6.200, fill, .45, BLACK)
    return out + (path("M-3.200 -1.700q1.100 -.9 2.200 0M1 -1.700q1.100 -.9 2.200 0M.2 -1.500L.8 .8L-.3 1M-1.700 2.700q1.700 1.200 3.400 0", line=BLACK, width=.45) + circle(-2.100, -1, .45, BLACK) + circle(2.100, -1, .45, BLACK) if visage else "")


def moon(fill=SILVER, visage=True):
    """A moon that grows to the left, with a face. 15 high."""
    out = path("M2.500 -7.500A7.500 7.500 0 1 0 5.500 5.500C1.500 6.500 -2 4 -1.800 1.500L-3.600 .8L-1.600 -1.500C-1.800 -4 0 -6.500 2.500 -7.500z", fill, width=.45)
    return out + (path("M-4.500 -2.200q1 -.8 1.900 0M-3.600 3.200q1 .5 1.900 -.2", line=BLACK, width=.4) + circle(-3.600, -1.500, .4, BLACK) if visage else "")


def star(points=5, fill=GOLD, r=10, k=None):
    k = k or {4: .3, 5: .382, 6: .577, 7: .5, 8: .5}[points]
    d = "M" + "L".join(f"{f(r * (k if i % 2 else 1) * math.sin(math.pi * i / points))} {f(-r * (k if i % 2 else 1) * math.cos(math.pi * i / points))}" for i in range(2 * points)) + "z"
    return path(d, fill, width=.45)


def crescent(fill=SILVER, turn=0):
    """Its horns up. 14 wide."""
    return turned(path("M-3.500 -6A6.900 6.900 0 1 0 3.500 -6A4.700 4.700 0 1 1 -3.500 -6z", fill, width=.45), turn)


# ---------------------------------------------------------------- crosses, about 24 wide

def cross_of_christ(fill=RED, inner=WHITE):
    arm = "L2.600 -8.300L6.400 -10V-12H-6.400V-10L-2.600 -8.300"
    d = "M-2.600 -2.600"
    for i in range(4):
        c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        for x, y in ((-2.600, -8.300), (-6.400, -10), (-6.400, -12), (6.400, -12), (6.400, -10), (2.600, -8.300), (2.600, -2.600)):
            d += f"L{f(x * c - y * s)} {f(x * s + y * c)}"
    return path(d + "z", fill, width=.5) + (path("M-.9 -9H.9V-.9H9V.9H.9V9H-.9V.9H-9V-.9H-.9z", inner, width=.35) if inner else "")


def cross_pattee(fill=RED, curved=True):
    """The cross of the Temple: arms that grow wide, with round ends."""
    return path("".join(f"M{f(1.100 * (c - s))} {f(1.100 * (s + c))}" for c, s in ()) + "M-1.300 -1.300Q-2 -6 -7 -9.800A12 12 0 0 1 7 -9.800Q2 -6 1.300 -1.300Q6 -2 9.800 -7A12 12 0 0 1 9.800 7Q6 2 1.300 1.300Q2 6 7 9.800A12 12 0 0 1 -7 9.800Q-2 6 -1.300 1.300Q-6 2 -9.800 7A12 12 0 0 1 -9.800 -7Q-6 -2 -1.300 -1.300z", fill, width=.5)


def cross_of_malta(fill=SILVER):
    d, first = "", True
    for i in range(4):
        c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        for x, y in ((-1, -1), (-5.600, -12), (0, -8.300), (5.600, -12)):
            d += f"{'M' if first else 'L'}{f(x * c - y * s)} {f(x * s + y * c)}"
            first = False
    return path(d + "z", fill, width=.5)


def cross_fleury(fill=GREEN, long=12, slim=1.500, foot=None, inner=None):
    """The cross of Avis: each arm ends in a fleur-de-lis. foot: how far its lower arm reaches."""
    def arm(long):
        k = long
        return [(slim, -k + 5.500), ("Q", slim + 1.600, -k + 6.800, 5, -k + 6.600), ("Q", 5.900, -k + 3.200, 3.700, -k + 3.100), ("Q", 3.500, -k + 4.600, 2.200, -k + 4.200), ("Q", 2.900, -k + 1.800, 0, -k)]

    d = f"M{f(slim)} {f(-slim)}"
    for i in range(4):
        c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        place = lambda x, y: f"{f(x * c - y * s)} {f(x * s + y * c)}"
        right = arm(foot if i == 2 and foot else long)
        pts = [right[0]] + [(p[1:]) for p in right[1:]]
        d += ("L" if i == 0 else "") + ("" if i == 0 else f"L{place(-slim, -slim)}")
        if i == 0:
            d = f"M{place(-slim, -slim)}"
        mirrored = [(-x, y) for x, y in [pts[0]]]
        d += f"L{place(-pts[0][0], pts[0][1])}"
        for q in pts[1:]:
            d += f"Q{place(-q[0], q[1])} {place(-q[2], q[3])}"
        ends = [pts[0]] + [(q[2], q[3]) for q in pts[1:]]
        for j in range(len(pts) - 1, 0, -1):
            q = pts[j]
            d += f"Q{place(q[0], q[1])} {place(*ends[j - 1])}"
        d += f"L{place(slim, -slim)}"
    out = path(d + "z", fill, width=.5)
    low = foot or long
    return out + (path(f"M0 {f(-long + 5)}V{f(low - 5)}M{f(-long + 5)} 0H{f(long - 5)}", line=inner, width=slim * .9) if inner else "")


def plain_cross(fill, w=100, h=122, broad=18, x=50, y=50):
    """From edge to edge of the shield."""
    return path(f"M{f(x - broad / 2)} 0h{f(broad)}V{f(y - broad / 2)}H100v{f(broad)}H{f(x + broad / 2)}V122h{f(-broad)}V{f(y + broad / 2)}H0v{f(-broad)}H{f(x - broad / 2)}z", fill, width=.5)


# ---------------------------------------------------------------- animals

def feather(long, broad, fill, line):
    return path(f"M0 {f(-broad * .5)}C{f(long * .4)} {f(-broad * .8)} {f(long * .85)} {f(-broad * .7)} {f(long)} 0C{f(long * .85)} {f(broad * .6)} {f(long * .4)} {f(broad * .7)} 0 {f(broad * .5)}z", fill, width=.4, line=line) + path(f"M{f(long * .15)} 0H{f(long * .82)}", line=line, width=.25)


def wing_up(fill, line, arm, fan, long=17, n=10):
    """A spread wing on the right: a bone along arm, and feathers from fan[0] to fan[1] degrees."""
    out, inner = "", ""
    p = [arm[0], *arm, arm[-1]]
    at = lambda t: (lambda i, u: tuple(arm[i][j] + (arm[i + 1][j] - arm[i][j]) * u for j in (0, 1)))(min(len(arm) - 2, int(t * (len(arm) - 1))), t * (len(arm) - 1) - min(len(arm) - 2, int(t * (len(arm) - 1))))
    for i in range(n):  # from the body outwards, the outer ones on top
        t = i / (n - 1)
        x, y = at(min(1, .12 + t * .95))
        a = fan[1] + (fan[0] - fan[1]) * t ** 1.150
        out += turned(feather(long * (.62 + .5 * math.sin(math.pi * min(.8, t * .9 + .05)) ** .8), 3.500, fill, line), a, x, y)
        inner += turned(feather(long * .42, 2.900, fill, line), a, x, y)
    return out + inner + tube(arm, [4.200 - 1.900 * i / (len(arm) - 1) for i in range(len(arm))], fill, .5)[0].replace(f'stroke="{fig.BLACK}"', f'stroke="{line}"')


def talon(x, y, turn, fill, claw=BLACK):
    out = "".join(tube([(0, 0), (s * 1.800, 2), (s * 2.600, 4.400)], [1.500, 1.300, .8], fill, .35)[0] + path(f"M{f(s * 2.200 - .5)} 4.200Q{f(s * 3)} 5.600 {f(s * 2.400)} 7Q{f(s * 3.800)} 5.800 {f(s * 2.600 + .7)} 4z", claw, width=.2) for s in (-1.300, 0, 1.300))
    return turned(out, turn, x, y)


def head_of_eagle(fill, beak, line, eye=WHITE):
    """Looks to the left. Its neck ends at 0, 0."""
    out = piece(fill, [(-3.600, 2), (-3.200, -3), (-4.400, -5.600), (-3, -8.600), (.4, -9.200), (3, -6.800), (3.600, -2.600), (4, 2)], [(4, 2), (0, 3.400), (-3.600, 2)], width=.5)
    out += piece(beak, [(-3.700, -7.600), (-6.600, -7.600), (-8, -5.600), (-7.700, -3.800)], [(-7.700, -3.800), (-6.600, -5), (-4.200, -4.800)], [(-4.200, -4.800), (-3.700, -7.600)], width=.4)
    out += path("M-4 -4.600L-6 -3.800L-3.700 -3.300z", beak, width=.3)
    out = out.replace(f'stroke="{fig.BLACK}"', f'stroke="{line}"')
    return out + circle(-1.800, -6.500, .75, eye, .3, BLACK) + circle(-1.900, -6.500, .35, BLACK) + path("M2 -5.500L3.300 -4.800M1 -3.500L2.500 -2.500M-1.500 -3L-.4 -1.500M2.300 -1.500L3.400 -.4M-2.500 -1L-1.600 .6M.2 -1.500L1.300 0M-3.200 -7.700Q-1.800 -8.500 -.6 -7.700", line=line, width=.35)


def eagle(fill=BLACK, beak=None, claw=None, pose="up", breast="", legs=None):
    """Displayed, its head to the left. pose: wings "up", "down" (voo abatido) or "wide" (it flies). About 50 wide."""
    line = "#aeb3bd" if fill == BLACK else BLACK
    beak, claw, legs = beak or (GOLD if fill == TAWNY else fill), claw or (BLACK if fill != BLACK else fill), legs or fill
    arm, fan, long = {"up": ([(3, -7), (9, -11), (14, -17), (15.500, -23)], (-74, 78), 16),
                      "down": ([(3, -8), (9, -14), (15, -15), (18, -10)], (76, 104), 19),
                      "wide": ([(3, -6), (11, -10), (19, -11), (25, -14)], (-22, 88), 16)}[pose]
    wing = wing_up(fill, line, arm, fan, long, 11)
    out = wing + flipped(wing)
    for s in (-1, 1):  # legs
        out += tube([(s * 3, 6), (s * 6.500, 10), (s * 8.500, 13.500)], [4.600, 3, 1.500], legs, .4)[0].replace(f'stroke="{fig.BLACK}"', f'stroke="{line}"') + talon(s * 8.700, 13.200, -s * 26, legs if legs != fill else fill, claw)
    out += "".join(turned(feather(15 - abs(i) * 1.300, 3.400, fill, line), 90 - i * 13, 0, 8) for i in (-3, 3, -2, 2, -1, 1, 0))
    out += path("M-4.500 -8C-7 -2 -6.500 6 0 13C6.500 6 7 -2 4.500 -8z", fill, line, .5)
    out += path("".join(f"M{f(x - .9)} {f(y)}q.9 1.500 1.800 0" for y in range(-7, 9, 2) for x in ([-3, 0, 3] if y % 4 == 1 else [-1.600, 1.600])), line=line, width=.35)
    return out + group(breast, 0, 0) + group(head_of_eagle(fill, beak, line), 0, -9)


def hawk(fill=TAWNY, burden="", beak=GOLD, legs=GOLD):
    """The goshawk of the Azores: it flies towards us and holds something in its claws. 60 wide."""
    return group(burden, 0, 15) + eagle(fill, beak, BLACK, "wide", legs=legs)


def bee(fill=GOLD, stripe=BLACK, wings=None):
    """From above, its head up. 18 wide, 18 high."""
    wings = wings or fill
    line = "#8a6a00" if fill == GOLD else BLACK if fill != BLACK else "#c9a227"
    out = path("M-1.500 -4L-6 -6.500L-7.500 -9M1.500 -4L6 -6.500L7.500 -9M-2 -1L-6 2.500L-7 6M2 -1L6 2.500L7 6M-1 -7L-2.600 -10M1 -7L2.600 -10", line=fill if fill != SILVER else "#8a9099", width=.65)
    for s in (-1, 1):
        out += path(f"M{s * 1.500} -3.500C{s * 5} -7.500 {s * 10} -7.500 {s * 10.500} -5C{s * 10} -2 {s * 5} -1.500 {s * 1.500} -2.500z", wings, width=.45) + path(f"M{s * 1.500} -2.500C{s * 5} -2.500 {s * 8.500} 0 {s * 8} 1.800C{s * 6.500} 3 {s * 3} 1 {s * 1.500} -1.500z", wings, width=.45)
        out += path(f"M{s * 2.500} -3.500L{s * 9} -5M{s * 4} -3.200L{s * 8.500} -3.200M{s * 2.500} -1.800L{s * 7} .9", line=line, width=.3)
    out += path("M0 -1.500C3.600 0 3.400 5 0 9.500C-3.400 5 -3.600 0 0 -1.500z", fill, width=.5) + path("M-2.300 1.500Q0 2.700 2.300 1.500M-2.400 3.600Q0 4.800 2.400 3.600M-1.700 5.700Q0 6.700 1.700 5.700", line=stripe if fill != BLACK else line, width=.8)
    return out + circle(0, -3.500, 2.200, fill, .45, BLACK) + circle(0, -6.700, 1.600, fill, .45, BLACK)


def trout(fill=SILVER, line=BLACK, dots=False):
    """A fish that swims to the left. 26 long."""
    out = path("M9 -.8L13.500 -4.200C12.500 -1.500 12.500 1.500 13.500 4.200L9 .8z", fill, line, .45) + path("M-2.500 -3.900L1.500 -6.200L4.500 -2.900zM-3.500 3.700L-1.500 6L1 3.100zM4 2.300L6.500 4.300L7 1.500z", fill, line, .4)
    out += path("M-13 .4C-9.500 -4.500 -1 -6 10 -.9V.9C-1 5.500 -9.500 4.600 -13 .4z", fill, line, .5)
    out += path("M-8.200 -2.900C-6.700 -1 -6.700 1.200 -8.200 3.200M-12.600 .7L-10.500 .9M-6 .2H8", line=line, width=.4) + circle(-10, -.9, .65, line)
    out += path("".join(f"M{f(x)} {f(y - .8)}q.9 .8 0 1.600" for x in range(-5, 7, 2) for y in ((-1.900, 2) if x % 4 == 3 else (-1.300, 1.500))), line=line, width=.28)
    return out + ("".join(circle(x, y, .6, c) for x, y, c in ((-5, -2.500, RED), (-2, -3, GOLD), (1, -2.700, RED), (4, -2, GOLD), (-3.500, -1.300, GOLD), (-.5, -1.500, RED), (2.500, -1.200, GOLD))) if dots else "")


def dolphin(fill=GOLD):
    """As on old maps: a big head low at the left, its tail raised. 26 wide, 34 high."""
    body, (a, b) = tube([(-7, 9), (0, 9.500), (6, 5), (8, -2), (5.500, -9), (3, -14)], [11, 11.500, 9.500, 7, 4.600, 2.600], fill, .6)
    out = piece(fill, [(3, -13), (-1, -15), (-5, -20), (-1, -19.500), (2.500, -18.500), (5, -21.500), (9, -22), (6.500, -17), (4.500, -13)], [(4.500, -13), (3, -13)], width=.5)
    out += piece(fill, [(9, 2), (13, 1), (14, -3), (15, 3), (12, 7), (6.500, 8)], [(6.500, 8), (9, 2)], width=.45) + body
    out += piece(fill, [(-3, 14), (-1, 18), (-5, 19), (-7, 14.500)], [(-7, 14.500), (-3, 14)], width=.45)
    out += piece(fill, [(-4, 3.500), (-8, 3.500), (-10, 6.500), (-14, 7.500), (-15, 9.500), (-11.500, 9.800)], [(-11.500, 9.800), (-9, 10.500), (-13.500, 12), (-13, 14), (-8, 14.600), (-3, 14.700)], [(-3, 14.700), (-1.500, 9), (-4, 3.500)], width=.55)
    out += circle(-7, 7, 1, WHITE, .35, BLACK) + circle(-7.200, 7, .45, BLACK) + strokes([(-9, 5.500), (-7, 5), (-5, 5.700)], [(-3.500, 5), (-2, 9), (-3.500, 13)], width=.45)
    return out + strokes(*[[a[i], ((a[i][0] + b[i][0]) / 2 + .8, (a[i][1] + b[i][1]) / 2 + .4), b[i]] for i in range(10, min(len(a), 30), 3)], width=.3)


def beast(fill, kind="cow", horn=GOLD, line=None, patches=None):
    """An animal that walks to the left on y = 0. kind: cow, bull, boar, sheep, wolf, deer. About 44 wide."""
    line = line or ink(fill)
    fat = {"cow": 1, "bull": 1.120, "boar": .95, "sheep": 1, "deer": .82, "wolf": .74}[kind]
    leg = {"cow": 1, "bull": .95, "boar": .62, "sheep": .7, "deer": 1.250, "wolf": .95}[kind]
    L, out = 15 * leg, ""
    deep = 12 * fat
    top = -L - deep
    def limb(x, front, lift=0):
        s = -1
        return tube([(x, -L - 2), (x + (.3 if front else 1.600), -L * .55), (x + (0 if front else .2) + s * lift, -L * .3), (x + s * lift * .7 - .2, -1.300 - lift * .5)], [5.200 * fat, 3.200, 2.300, 2.300], fill, .45)[0] \
            + path(f"M{f(x + s * lift * .7 - 1.900)} {f(-lift * .5)}l.5 -1.900h2.600l.5 1.900z", BLACK if fill != BLACK else line, width=.3)
    out += limb(-9, True, 3) + limb(12.500, False, -2)
    tail = {"cow": [(17, top + 3), (20.500, top + 6), (20, top + 14), (21, top + 19)], "bull": [(17, top + 3), (22, top), (24, top + 7), (23, top + 15)], "boar": [(17, top + 3), (20, top), (21, top + 3), (19.500, top + 4)], "sheep": [(17, top + 4), (20, top + 7), (19.500, top + 12)], "deer": [(17, top + 2), (19.500, top + 3), (19, top + 6)], "wolf": [(17, top + 4), (22, top + 8), (24, top + 14), (23, top + 19)]}[kind]
    out += tube(tail, [1.800 if kind != "wolf" else 3, 1.400 if kind != "wolf" else 4.200, 1.100 if kind != "wolf" else 4, 2.400 if kind in ("cow", "bull") else 1][:len(tail)], fill, .4)[0]
    hump = 2.500 if kind == "bull" else 3 if kind == "boar" else 0
    out += piece(fill, [(-14, top + 1), (-10, top - hump), (-4, top - hump * .3), (4, top + 1), (12, top), (17, top + 2.500), (18, -L), (15, -L + 2)], [(15, -L + 2), (8, -L + 1), (0, -L + 2.500 * fat), (-8, -L + 2), (-13, -L)], [(-13, -L), (-15, top + 6), (-14, top + 1)], width=.6)
    out += limb(-12, True) + limb(15, False)
    if patches:
        out += piece(patches, [(-6, top + 1), (-1, top + .800), (1, top + 4), (-3, top + 7), (-7, top + 5), (-6, top + 1)], width=.3) + piece(patches, [(8, top + 2), (14, top + 1.500), (16, top + 6), (12, top + 9), (7, top + 6), (8, top + 2)], width=.3) + piece(patches, [(-12, top + 6), (-8, top + 8), (-9, -L), (-13, -L), (-12, top + 6)], width=.3)
    if kind == "cow":
        out += path(f"M5 {f(-L + 1)}Q6 {f(-L + 5)} 8 {f(-L + 4.500)}Q10.500 {f(-L + 4.500)} 11 {f(-L + 1)}z", fill, width=.4)
    if kind in ("sheep",):
        out += path("".join(f"M{f(x)} {f(y)}q1.300 -1.700 2.600 0q1.200 1 -.3 1.700" for x in range(-12, 15, 4) for y in (top + 3, top + 6.500, top + 10)), line=line, width=.45)
    else:
        out += strokes([(-9, top + 4), (-7, top + 8), (-9, -L - 1)], [(12, top + 3), (10, top + 7), (12, -L + 1)], line=line, width=.4)
    if kind == "boar":
        out += path("".join(f"M{f(x)} {f(top - 2.300 + abs(x + 8) * .13)}l1.800 -2.600" for x in (-13, -11, -9, -7, -5, -3, -1, 1, 3, 5)) + "".join(f"M{x} {f(top + y)}l1.700 .7" for x, y in ((-10, 4), (-6, 3), (-2, 5), (2, 4), (6, 6), (10, 4), (-8, 8), (-4, 9), (0, 9), (5, 9), (9, 8), (13, 7), (-12, 10))), line=line if fill == BLACK else BLACK, width=.55)
    # head and neck
    hx, hy, turn, k = {"cow": (-18, top + 1, 0, 1), "bull": (-18.500, top + 4, 8, 1.050), "boar": (-15, top + 6.500, -4, 1), "sheep": (-17, top - 1, 0, .85), "deer": (-17, top - 9, 0, .8), "wolf": (-18, top + 1, 0, .9)}[kind]
    out += piece(fill, [(-9, top + 1), (hx + 2, hy - 4)], [(hx + 2, hy - 4), (hx - 1, hy + 3)], [(hx - 1, hy + 3), (-13, top + 10)], [(-13, top + 10), (-7, top + 7), (-9, top + 1)], width=0) + strokes([(-9, top + .7), (hx + 5, hy - 3 if kind != "deer" else hy + 1), (hx + 2, hy - 4)], [(hx - .5, hy + 4), (-14.500, top + 9), (-14.500, top + 12)], line=BLACK if fill != BLACK else BLACK, width=.55)
    snout = {"boar": (-13.500, 1.500), "wolf": (-9.500, 1.700), "deer": (-8.500, 1.900)}.get(kind, (-7.500, 2.700))
    head = piece(fill, [(3, -4), (-1, -4.300), (snout[0] * .6, -1.800), (snout[0], 2)], [(snout[0], 2), (snout[0] - .4, 2 + snout[1])], [(snout[0] - .4, 2 + snout[1]), (snout[0] * .6, 5.400), (-1, 4.800), (3, 3)], [(3, 3), (3, -4)], width=.55)
    head += circle(-1.800, -1.400, .75, WHITE, .3, BLACK) + circle(-1.900, -1.400, .4, BLACK) + path(f"M{f(snout[0] + .3)} {f(2.200)}h.9M{f(snout[0] + .2)} {f(1.300 + snout[1])}q1.500 .8 3 0", line=line, width=.45)
    ear_ = path("M2 -3.600C4.500 -6.500 7.500 -6 8 -4.500C6.500 -2.500 4 -2 2.200 -2.300z", fill, width=.45) if kind not in ("boar", "wolf") else path("M1 -3.800L3.500 -8.500L5 -3z", fill, width=.45)
    if kind in ("cow", "bull"):
        head = path("M.5 -4C-1 -8 -4 -8.500 -5.500 -11C-1.500 -10.500 1.800 -8.500 2.500 -4z", horn, width=.45) + head + ear_ + path("M1.500 -3.800C2.500 -8 .5 -9.500 .5 -12.500C4 -10.500 5 -7.500 3.700 -3.800z", horn, width=.45)
    elif kind == "boar":
        head = ear_ + head + path("M-8.500 4.700C-9.200 3 -9.600 1.500 -9.300 -.6C-7.500 .8 -6.900 3 -6.800 4.900z", WHITE, width=.35) + path(f"M{f(snout[0] + 1.100)} 1.400L{f(snout[0] + .6)} 4", line=line, width=.6)
    elif kind == "deer":
        horns = "".join(tube(p, w, horn, .35)[0] for s in (1, 1.350) for p, w in (([(1, -4), (0 + 3 * (s - 1), -9), (4 * s, -14), (3 * s, -20)], [1.700, 1.500, 1.200, .5]), ([(1.200 * s, -10), (-3.500, -12.500), (-4, -15)], [1.200, .9, .3]), ([(3.500 * s, -14), (8 * s, -16), (9 * s, -19)], [1.200, .9, .3])))
        head = horns + head + ear_
    elif kind == "sheep":
        head = head + ear_ + path("M-1 -4q1.500 -2.500 3 -.5q1.500 -1 1.500 1", fill, width=.4)
    else:
        head = head + ear_
    return out + turned(group(head, 0, 0, k), turn, hx, hy)


def ox_head(fill=BLACK, horn=None, line=None):
    """From the front, with horns. 30 wide, 30 high."""
    horn, line = horn or fill, line or ink(fill, "#e8eaee")
    out = ""
    for s in (-1, 1):
        out += path(f"M{s * 4} -9C{s * 9} -9.500 {s * 13} -9 {s * 12.500} -16C{s * 16} -11 {s * 15.500} -5 {s * 4.500} -5.500z", horn, width=.5) + path(f"M{s * 5} -5C{s * 9} -7 {s * 12} -5.500 {s * 13} -2.500C{s * 9} -.5 {s * 6} -1.500 {s * 4.500} -2.500z", fill, width=.45)
    out += path("M0 -11C3.500 -11 6 -9 6 -5C6 0 4 4 4 9C4.500 12.500 2.500 14 0 14C-2.500 14 -4.500 12.500 -4 9C-4 4 -6 0 -6 -5C-6 -9 -3.500 -11 0 -11z", fill, width=.55)
    out += path("M-4.800 -3.500L-1.800 -2M4.800 -3.500L1.800 -2M-1.500 1L-2 8M1.500 1L2 8M-3 -8q1 2 0 4M0 -10q1 2.500 0 5M3 -8q-1 2 0 4", line=line, width=.6)
    return out + path("M-3.500 8.500C-3 13.500 3 13.500 3.500 8.500C2 7.500 -2 7.500 -3.500 8.500z", line if fill == BLACK else fill, width=.4) + path("M-2.300 9.800l1.200 .8M2.300 9.800l-1.200 .8M-1.500 12.300h3", line=BLACK, width=.6)


def owl(fill=TAWNY):
    """Perched on 0, 0, it looks at us. 14 wide, 24 high."""
    out = path("M2 -4L6 1.500L2 1L0 -3z", fill, width=.4) + path("M-1 -23C-6 -23 -7.500 -19.500 -6.800 -16C-8.500 -10 -6 -4 -1 -1.500C4 -2 7 -8 6 -14C5.500 -20 4 -23 -1 -23z", fill, width=.55)
    out += path("M2 -15C7 -12 7.500 -5 4 -1C0 -4 -1 -10 2 -15z", fill, width=.45) + path("M2.600 -12L5 -9M1.600 -10L5 -6M1.500 -7L4.300 -3.500M-5 -13q1.500 1 3 0M-5.500 -10.500q1.500 1 3 0M-5 -8q1.500 1 3 0M-4 -5.500q1.500 1 3 0", line=BLACK, width=.35)
    out += "".join(circle(x, -18.500, 2.200, "#ecd9b8", .35, BLACK) + circle(x, -18.500, .9, BLACK) for x in (-3.800, .9)) + path("M-1.500 -17.500L-.6 -15L-2.400 -15.200z", GOLD, width=.3)
    return out + path("M-3 -1.800v2M-1 -1.500v2M-4 .3h4.500", line=BLACK, width=.8)


def swan(fill=SILVER, beak=GOLD, breast=""):
    """It swims to the left, its wings raised. 40 wide, 36 high."""
    out = ""
    for dx, dy, turn in ((5, -3, 9), (0, 0, 0)):  # the far wing, then the near one
        wing = "".join(turned(feather(19 - i * 1.500, 4.200, fill, BLACK), -74 + i * 15, i * 1.100 - 1, -8 + i * 1.200) for i in range(6))
        wing += "".join(turned(feather(9 - i * .6, 3.600, fill, BLACK), -70 + i * 17, i * 1.100 - 1.500, -7 + i * 1.200) for i in range(5))
        out += turned(wing, turn, dx, dy)
        if dx:
            out += piece(fill, [(-13, -7), (-9, -10), (0, -9), (9, -7), (15, -8), (20, -12)], [(20, -12), (18, -4), (12, 1), (0, 3), (-9, 1), (-13, -7)], width=.6)
    out += tube([(-8, -3), (-13, -8), (-11, -16), (-7, -22), (-9, -27.500), (-13, -27)], [9, 6.500, 4.400, 3.600, 3.800, 4.200], fill, .55)[0]
    out += piece(beak, [(-14.500, -28.500), (-20, -24)], [(-20, -24), (-17.500, -23.300), (-14, -25)], [(-14, -25), (-14.500, -28.500)], width=.4) + circle(-13, -27.300, .6, BLACK)
    return out + strokes([(-9, 0), (0, 1), (9, -1)], width=.35) + group(breast, -9, -5)


def dove(fill=SILVER, beak=RED, down=False):
    """It flies towards us, seen from above, its wings and tail spread. 34 wide."""
    out = ""
    for s in (-1, 1):
        wing = "".join(turned(feather(15 - abs(i - 2) * .9, 3.300, fill, BLACK), -46 + i * 17, 2 + (6 - i) * .8, -3.500 - (3 - i) * .5) for i in range(6, -1, -1))
        out += group(wing, 0, 0, s, 1)
    out += "".join(turned(feather(11, 3, fill, BLACK), a, 0, 5) for a in (62, 118, 76, 104, 90))
    out += path("M0 -13C2.500 -12.500 2.800 -9.500 2.200 -8C5 -5 4.500 3 0 8C-4.500 3 -5 -5 -2.200 -8C-2.800 -9.500 -2.500 -12.500 0 -13z", fill, width=.5) + path("M-.9 -12.500L0 -15.500L.9 -12.500z", beak, width=.3) + circle(-1.200, -10.800, .4, BLACK) + circle(1.200, -10.800, .4, BLACK)
    return turned(out, 180) if down else out


def lion(fill=GOLD, tongue=RED):
    return tint(fig.lion(), gold=fill, purple=tongue) if fill != BLACK else tint(fig.lion(), gold=fill, purple=tongue).replace(f'stroke="{BLACK}"', 'stroke="#aeb3bd"')


# ---------------------------------------------------------------- people

def head_of_king(beard="#2a1d12", metal=GOLD):
    """A bearded king from the front. 18 wide, 30 high."""
    out = piece(beard, [(-7.500, -2), (-8.500, 3), (-7.500, 9), (-4, 13), (0, 15.500), (4, 13), (7.500, 9), (8.500, 3), (7.500, -2)], [(7.500, -2), (0, -7), (-7.500, -2)], width=.45)
    out += piece(SKIN, [(-5, -5), (-5.300, 0), (-4, 4), (0, 7), (4, 4), (5.300, 0), (5, -5)], [(5, -5), (-5, -5)], width=.35)
    out += piece(beard, [(-5.300, 1), (-3.500, 3), (-2.500, 2.600), (0, 3), (2.500, 2.600), (3.500, 3), (5.300, 1), (4.800, 6), (0, 11), (-4.800, 6), (-5.300, 1)], width=0)
    out += path("M-1.700 4.600Q0 3.700 1.700 4.600Q0 5.800 -1.700 4.600z", "#c04a42", width=.25) + strokes([(-3.900, -2.900), (-2.400, -3.600), (-1, -2.700)], [(3.900, -2.900), (2.400, -3.600), (1, -2.700)], width=.65)
    out += "".join(circle(x, -1.500, .55, BLACK) + path(f"M{f(x - 1.300)} -1.400Q{x} -2.700 {f(x + 1.300)} -1.400", line=BLACK, width=.3) for x in (-2.300, 2.300)) + strokes([(.3, -1.500), (.8, 1.100), (-.4, 1.500)], width=.35)
    out += strokes([(-6.500, 3), (-6, 7), (-4, 10)], [(6.500, 3), (6, 7), (4, 10)], [(-2, 8), (-1.500, 11), (0, 13)], [(2, 8), (1.500, 11)], line="#7b6a58", width=.3)
    crown = path("M-7 -5L-8.500 -13L-5 -9.500L-3.500 -14L0 -9.500L3.500 -14L5 -9.500L8.500 -13L7 -5C3 -3.800 -3 -3.800 -7 -5z", metal, width=.55) + path("M-7 -6.800C-3 -5.600 3 -5.600 7 -6.800", line=ink(metal), width=.35)
    return out + crown + "".join(circle(x, y, .9, metal, .35, BLACK) for x, y in ((-8.500, -13.500), (-3.500, -14.500), (3.500, -14.500), (8.500, -13.500))) + "".join(circle(x, -5.300, .6, c) for x, c in ((-4, RED), (0, BLUE), (4, RED)))


def head_of_moor(skin="#8a5a34", cloth=SILVER):
    """A bearded man in a turban whose cloth falls to his shoulder. 20 wide, 30 high."""
    out = piece(cloth, [(-6, -4), (-8, 3), (-8.500, 10), (-6, 15)], [(-6, 15), (0, 14), (6, 15.500), (9.500, 12), (8, 4), (6, -4)], [(6, -4), (-6, -4)], width=.5)
    out += piece(skin, [(-4.800, -5), (-5, 0), (-4, 4.500), (0, 8), (4, 4.500), (5, 0), (4.800, -5)], [(4.800, -5), (-4.800, -5)], width=.35)
    out += piece(BLACK, [(-5, .5), (-3.300, 2.900), (0, 2.700), (3.300, 2.900), (5, .5), (4.500, 6), (0, 11), (-4.500, 6), (-5, .5)], width=0) + path("M-1.600 4.300Q0 3.500 1.600 4.300Q0 5.400 -1.600 4.300z", "#a5564a", width=.2)
    out += strokes([(-3.800, -2.700), (-2.300, -3.400), (-1, -2.500)], [(3.800, -2.700), (2.300, -3.400), (1, -2.500)], width=.7) + "".join(circle(x, -1.300, .8, WHITE, .2, BLACK) + circle(x, -1.300, .5, BLACK) for x in (-2.300, 2.300)) + strokes([(.3, -1.400), (.8, 1.100), (-.4, 1.500)], width=.35)
    out += piece(cloth, [(-7.500, -3.500), (-9, -8), (-6, -12.500), (0, -14.500), (6, -12.500), (9, -8), (7.500, -3.500)], [(7.500, -3.500), (3, -5.500), (-3, -5.500), (-7.500, -3.500)], width=.55)
    out += strokes([(-8.300, -6), (-2, -7.500), (5, -12.500)], [(-7.500, -9.500), (-1, -10), (3, -13.600)], [(-5, -5), (2, -7.500), (8.300, -9.500)], [(1, -5.500), (6, -6.200), (8.500, -7)], width=.4)
    return out + strokes([(-6.500, 2), (-6.500, 8), (-4.500, 13)], [(6, 0), (7, 6), (5, 13)], [(7.500, 4), (8.500, 9)], [(-3, 14), (0, 10.500)], width=.4)


# ---------------------------------------------------------------- ships

def hull(fill, trim, w=40):
    k = w / 40
    d = f"M{f(-20 * k)} -8C{f(-14 * k)} -4.500 {f(8 * k)} -4.500 {f(13 * k)} -7L{f(20 * k)} -11L{f(17.500 * k)} 0C{f(10 * k)} 3.500 {f(-10 * k)} 3.500 {f(-15 * k)} 0z"
    return path(d, fill, width=.6) + path(f"M{f(-18 * k)} -5.500C{f(-12 * k)} -2 {f(8 * k)} -2 {f(18.500 * k)} -7M{f(-16 * k)} -2.500C{f(-9 * k)} .8 {f(8 * k)} .8 {f(18 * k)} -3.500", line=trim, width=.7)


def caravel(fill=BLACK, trim=GOLD, sail=SILVER, rope=BLACK, square=False, badge="", flag=None):
    """Two masts with pointed sails that swell to the left, or one with square ones. 46 wide, 50 high."""
    out = path("M-4 -5V-46M9 -7V-36M-19 -8L-26 -14", line=BLACK, width=1.500) + path("M-4 -5V-46M9 -7V-36M-19 -8L-26 -14", line=fill if fill != BLACK else "#4a3517", width=.9)
    out += path("M-4 -46L-20 -8M-4 -46L9 -8M9 -36L19 -10", line=rope if rope != BLACK else "#5c5f66", width=.35)
    if square:
        for x, y, w, h in ((-4, -26, 21, 17), (-4, -40, 14, 10), (10, -20, 14, 13)):
            out += piece(sail, [(x - w * .42, y - h / 2), (x + w * .5, y - h / 2)], [(x + w * .5, y - h / 2), (x + w * .36, y), (x + w * .56, y + h / 2)], [(x + w * .56, y + h / 2), (x, y + h * .36), (x - w * .56, y + h / 2)], [(x - w * .56, y + h / 2), (x - w * .72, y), (x - w * .42, y - h / 2)], width=.5)
            out += strokes([(x - w * .2, y - h * .4), (x - w * .34, y), (x - w * .22, y + h * .34)], [(x + w * .2, y - h * .4), (x + w * .08, y), (x + w * .24, y + h * .34)], width=.3)
        out += group(badge, -6, -26)
    else:
        for x, y, k in ((6.500, -31, .8), (-6, -41, 1)):
            out += group(piece(sail, [(0, 0), (-9, 9), (-15, 20), (-16, 33)], [(-16, 33), (-5, 29), (9, 31)], [(9, 31), (3, 22), (3, 10), (0, 0)], width=.55) + strokes([(-1, 4), (-7, 14), (-10, 29)], [(1, 7), (-1, 17), (0, 28)], width=.35) + path("M1 -3L-17 34", line=BLACK, width=.9) + (group(badge, -4, 21) if badge else ""), x, y, k)
    if flag:
        out += path("M-4 -46C-9 -48 -11 -44 -16 -46L-13 -43.500L-16 -41.500C-11 -40 -9 -43.500 -4 -42z", flag, width=.4)
    return out + hull(fill, trim, 44)


def rowing_boat(fill=BLACK, oars=None, w=34):
    out = "".join(path(f"M{x} -8L{x - 7} 6l-1.500 3.500l2.600 -.6l.6 -2.500z", oars, width=.4) for x in (-6, 2, 10)) if oars else ""
    return path(f"M{f(-w / 2)} -8C{f(-w / 4)} -5 {f(w / 4)} -5 {f(w / 2)} -9C{f(w * .42)} 1 {f(w * .3)} 2.500 0 2.500C{f(-w * .3)} 2.500 {f(-w * .42)} 1 {f(-w / 2)} -8z", fill, width=.6) + path(f"M{f(-w * .44)} -4.500C{f(-w / 4)} -2 {f(w / 4)} -2 {f(w * .45)} -5", line=ink(fill, GOLD), width=.5) + out


# ---------------------------------------------------------------- things

def key(fill=GOLD, line=BLACK):
    """Its bow below, its bit at the top left. 14 wide, 40 high."""
    out = path("M-1.300 6V-20H1.300V6z", fill, line, .5) + path("M-1.300 -19H-8.500V-16.500H-6V-14.500H-8.500V-9H-6V-11H-4V-9H-1.300z", fill, line, .5)
    out += path("M0 5C2.500 7.500 6.500 7 6.500 10.500C6.500 13.500 3.500 14.500 2.500 13.500C4.500 17 2.500 20 0 20C-2.500 20 -4.500 17 -2.500 13.500C-3.500 14.500 -6.500 13.500 -6.500 10.500C-6.500 7 -2.500 7.500 0 5zM0 8.500C-1 9.500 -4 9.500 -4 10.800C-4 12 -2 11.500 0 11.500C2 11.500 4 12 4 10.800C4 9.500 1 9.500 0 8.500zM0 13C-1.500 14.500 -1.500 17.500 0 17.500C1.500 17.500 1.500 14.500 0 13z", fill, line, .45, ' fill-rule="evenodd"')
    return out + path("M-2.600 2.500H2.600V4.500H-2.600z", fill, line, .4)


def sword(fill=SILVER, hilt=GOLD):
    """Its point up. 14 wide, 52 high."""
    out = path("M-1.700 10V-27L0 -31L1.700 -27V10z", fill, width=.5) + path("M0 9V-26", line=ink(fill), width=.35)
    return out + path("M-7.500 9.500C-4 10.500 4 10.500 7.500 9.500V12C4 13 -4 13 -7.500 12z", hilt, width=.45) + path("M-1.200 12.500H1.200V18H-1.200z", hilt, width=.45) + circle(0, 19.800, 2, hilt, .45, BLACK)


def arrow(fill=GOLD, long=44):
    """Its point up, its foot on 0, 0."""
    return path(f"M-.6 -2V{f(-long + 5)}H.6V-2z", fill, width=.4) + path(f"M0 {f(-long)}L3.500 {f(-long + 8)}L0 {f(-long + 6)}L-3.500 {f(-long + 8)}z", fill, width=.45) + path("M0 -1L-2.600 1.500V-6L0 -9L2.600 -6V1.500z", fill, width=.45) + path("M0 -8V0", line=ink(fill), width=.3)


def horn(fill=BLACK, lining=RED, strap=False):
    """A hunting horn: one turn, its mouth to the right. 34 wide, 20 high."""
    out = path("M-14 -7C-10 -9.500 -6 -9.500 -2 -8.500C5 -6.500 9 -5.500 16 -8V8.500C11 2 6 1 3.500 .5A7.200 7.200 0 1 1 -4.500 -6.500C-8 -7.500 -11 -6.500 -13.300 -5.200zM-2.500 -3.500A4.600 4.600 0 1 0 1 .2C1 -2 -.5 -3.200 -2.500 -3.500z", fill, width=.55, more=' fill-rule="evenodd"')
    out += path("M16 -8.300C18.500 -8 19.500 -4 19.500 0C19.500 4.500 18 8.500 16 8.700C13.800 8 13 4 13 0C13 -4 14 -8 16 -8.300z", fill, width=.5) + path("M16.300 -6.500C17.700 -6 18.200 -3 18.200 0C18.200 3.500 17.500 6.500 16.200 7C14.900 6 14.500 3 14.500 0C14.500 -3 15 -6 16.300 -6.500z", lining, width=.35)
    return out + (path("M-9 -7.500C-6 -16 6 -16 9 -6.500", line=lining, width=1) if strap else "")


def wheel(fill=RED, spokes=8, cogs=16, hub=True):
    """A wheel with teeth. 28 wide."""
    out = "".join(turned(rect(-1.500, -14, 3, 3.600, fill, .45, BLACK), 360 * i / cogs) for i in range(cogs))
    out += path("M-11.500 0A11.500 11.500 0 1 1 11.500 0A11.500 11.500 0 1 1 -11.500 0zM-8.600 0A8.600 8.600 0 1 0 8.600 0A8.600 8.600 0 1 0 -8.600 0z", fill, width=.5, more=' fill-rule="evenodd"')
    out += "".join(turned(rect(-.9, -9.200, 1.800, 9, fill, .4, BLACK), 360 * i / spokes) for i in range(spokes))
    return out + circle(0, 0, 2.700, fill, .5, BLACK) + circle(0, 0, 1, WHITE, .3, BLACK)


def millstone(fill=RED, hole=WHITE):
    """20 wide."""
    out = circle(0, 0, 10, fill, .6, BLACK) + circle(0, 0, 8.400, "none", .35, ink(fill))
    return out + path("".join(f"M{f(3.500 * math.cos(a))} {f(3.500 * math.sin(a))}L{f(8.300 * math.cos(a + .25))} {f(8.300 * math.sin(a + .25))}" for a in (math.pi * i / 6 for i in range(12))), line=ink(fill), width=.35) + circle(0, 0, 2.400, hole, .5, BLACK)


def ring(fill=GOLD, stone=None):
    """20 wide."""
    out = path("M-10 0A10 10 0 1 1 10 0A10 10 0 1 1 -10 0zM-7.800 0A7.800 7.800 0 1 0 7.800 0A7.800 7.800 0 1 0 -7.800 0z", fill, width=.5, more=' fill-rule="evenodd"')
    return out + (path("M-3.500 -9L-2.500 -12.500H2.500L3.500 -9z", fill, width=.45) + path("M-3 -12.300C-3 -16 3 -16 3 -12.300z", stone, width=.45) if stone else "")


def anchor(fill=GOLD):
    """24 wide, 32 high."""
    out = path("M-1.300 -10H1.300V11H-1.300z", fill, width=.5) + path("M-8 -8.500H8V-6H-8z", fill, width=.5)
    out += path("M0 15C-6 14.500 -10 11 -10.500 5L-13 6.500L-10 -.5L-6 5L-8.200 5C-7.500 8.500 -4 11 0 11C4 11 7.500 8.500 8.200 5L6 5L10 -.5L13 6.500L10.500 5C10 11 6 14.500 0 15z", fill, width=.55)
    return out + path("M-3.500 -13.500A3.500 3.500 0 1 1 3.500 -13.500A3.500 3.500 0 1 1 -3.500 -13.500zM-1.800 -13.500A1.800 1.800 0 1 0 1.800 -13.500A1.800 1.800 0 1 0 -1.800 -13.500z", fill, width=.45, more=' fill-rule="evenodd"')


def hand(x=0, y=0, cuff=None, turn=0):
    """A closed hand that holds something upright; its wrist below."""
    out = piece(SKIN, [(-3.200, 9), (-3.600, 3), (-3.800, -2.500), (-1, -4), (3, -3.500), (4, -1), (3.600, 4), (3.200, 9)], [(3.200, 9), (-3.200, 9)], width=.5)
    out += strokes([(-3.600, -1.500), (0, -1.900), (3.400, -1.200)], [(-3.700, .4), (0, .2), (3.700, .6)], [(-3.500, 2.400), (0, 2.200), (3.700, 2.600)], width=.4)
    return turned(out + (path("M-4.500 8H4.500V14H-4.500z", cuff, width=.5) if cuff else ""), turn, x, y)


def chief(fill, high=29, line=True):
    return rect(0, 0, 100, high, fill) + (path(f"M0 {high}H100", width=1) if line else "")


AROUND = [(12, 14), (50, 14), (88, 14), (12, 50), (88, 50), (18, 85), (82, 85), (50, 104)]  # the places of eight charges in a border


# ---------------------------------------------------------------- horsemen and saints

def horse(fill=SILVER, tack=RED, rear=False, mane=None):
    """To the left, on y = 0; it walks or rears. 66 wide, 58 high."""
    mane, line = mane or fill, ink(fill)
    leg = lambda points, k=1: tube(points, [7.500 * k, 4.200, 3, 2.800], fill, .5)[0] + turned(path("M-1.900 -1.500H1.700L2.300 2H-3z", BLACK if fill != BLACK else line, width=.35), 0, *points[-1])
    hind = leg([(21, -32), (15, -21), (21, -12), (17.500, -2)] if not rear else [(20, -29), (13, -19), (18, -11), (13, -2)], 1.250)
    near = leg([(19, -31), (18, -20), (25, -11), (23, -2)] if not rear else [(20, -28), (18, -18), (25, -10), (22, -2)], 1.350)
    tail = tube([(24, -38), (30, -38), (33, -28), (30, -17), (32, -11)], [3, 5, 5.500, 4, 1], mane, .5)[0] + strokes([(27, -37), (31, -28), (29.500, -17)], [(29, -36.500), (32, -27)], line=line, width=.35)
    front = leg([(-11, -29), (-19, -24), (-17, -15), (-21, -12)] if not rear else [(-12, -30), (-23, -30), (-24, -20), (-28, -19)])
    body = piece(fill, [(-15, -40), (-4, -39), (8, -39), (18, -42), (25, -38), (26, -30)], [(26, -30), (21, -25), (8, -25), (-6, -24), (-15, -28), (-18, -34), (-15, -40)], width=.6)
    neck = piece(fill, [(-3, -39), (-10, -47), (-16, -57), (-23, -60)], [(-23, -60), (-24, -50), (-19, -42), (-17.500, -32)], [(-17.500, -32), (-8, -30), (-3, -39)], width=.55)
    head = piece(fill, [(-20, -61), (-25, -61), (-30, -56), (-36, -48), (-37.500, -45)], [(-37.500, -45), (-35.500, -42.500), (-32, -43.500)], [(-32, -43.500), (-28, -47.500), (-23, -49), (-19.500, -53), (-20, -61)], width=.55)
    head += path("M-21.500 -60.500L-21 -65.500L-18 -60z", fill, width=.5) + circle(-28, -54.500, .8, BLACK) + path("M-36 -46.500h.8M-36.500 -44.300q2 .8 3.500 0M-24 -53q1.500 1.500 1 3.500", line=line, width=.45)
    locks = "".join(piece(mane, [(-20 + i * 2.600, -61 + i * 3.600), (-16 + i * 2.600, -58 + i * 3.500), (-15.500 + i * 2, -51 + i * 3.300)], [(-15.500 + i * 2, -51 + i * 3.300), (-19 + i * 2.300, -56 + i * 3.500), (-20 + i * 2.600, -61 + i * 3.600)], width=.4) for i in range(6))
    reins = path("M-33.500 -49.500L-29.500 -46.500M-24 -59.500L-26 -48M-30 -57.500L-24.500 -53.500M-31 -46.500Q-20 -40 -4 -42", line=tack, width=1) if tack else ""
    saddle = piece(tack, [(-5, -40.500), (3, -39.500), (10, -41)], [(10, -41), (11, -31), (4, -29), (-4, -31), (-5, -40.500)], width=.45) + path("M-15 -39Q-19 -33 -13 -28M10 -38Q20 -38 25.500 -33", line=tack, width=1.300) if tack else ""
    fore = leg([(-12, -30), (-14, -18), (-12, -10), (-13, -2)] if not rear else [(-11, -28), (-20, -25), (-17, -15), (-21, -12)])
    top = front + body + neck + head + locks + reins + saddle + fore
    if rear:  # everything but the hind legs turns about the hip
        a = 27
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        place = lambda g: f'<g transform="matrix({c:.4f} {s:.4f} {-s:.4f} {c:.4f} {f(20 - 20 * c - 32 * s)} {f(-32 - 20 * s + 32 * c)})">{g}</g>'
        return hind + place(tail + top) + near, place
    return hind + tail + near + top, lambda g: g


def rider(fill=SILVER, tack=RED, rear=False, steel=SILVER, badge="", blade=60, mantle=None):
    """A knight in armour with a drawn sword, and a shield if there is something on it."""
    under, place = horse(fill, tack, rear)
    lean = -22 if rear else 0
    out = ""
    if mantle:
        out += piece(mantle, [(0, -63), (10, -60), (17, -48), (16, -34)], [(16, -34), (9, -38), (4, -42), (0, -63)], width=.5)
    out += tube([(3, -63), (-5, -66), (-9, -73)], [4.600, 3.800, 3], steel, .45)[0] + turned(group(sword(SILVER, GOLD), 0, -13, .66), 62 if rear else 8, -9, -74) + circle(-9, -74.500, 2.100, steel, .4, BLACK)
    out += piece(steel, [(-3, -62), (2, -65), (7, -62), (8, -52), (7, -40)], [(7, -40), (-2, -40)], [(-2, -40), (-3.500, -51), (-3, -62)], width=.55)
    out += path("M-3 -47H7.600M-3 -44H7.300M2 -63V-48", line=ink(steel), width=.35)
    out += tube([(3, -42), (-6, -36), (-4, -25), (-5, -19)], [7, 5.500, 4, 3], steel, .5)[0] + path("M-6.500 -20.500L-12 -17.500L-3 -17z", steel, width=.45) + path("M-8.500 -36.500L-3 -34M-6.600 -28H-2.200", line=ink(steel), width=.4)
    out += piece(steel, [(-3.500, -65), (-3.800, -71), (-1, -75), (3, -75), (5.500, -71), (5, -65)], [(5, -65), (1, -63.500), (-3.500, -65)], width=.5) + path("M-3.800 -70.500H1.500V-69.300H-3.800z", BLACK, width=0) + path("M-3.500 -67.500L1 -67.800M1.800 -74.500V-65", line=ink(steel), width=.4)
    if badge:
        out += path("M3 -62H19V-50C19 -43 14 -39 11 -37C8 -39 3 -43 3 -50z", steel, width=.55) + group(badge, 11, -51)
    else:
        out += tube([(6, -61), (8, -54), (0, -47)], [4.600, 4, 3], steel, .45)[0]
    turn_ = lambda g: f'<g transform="translate(4 -40) rotate({lean}) translate(-4 40)">{g}</g>' if lean else g
    return under + place(turn_(out))


def halo(r, fill=GOLD, rays=0):
    return path("M" + "L".join(f"{f(r * (1 if i % 2 else .8) * math.cos(math.pi * i / rays))} {f(r * (1 if i % 2 else .8) * math.sin(math.pi * i / rays))}" for i in range(2 * rays)) + "z", fill, width=.4) if rays else circle(0, 0, r, fill, .45, BLACK)


def robed(robe=RED, mantle=BLUE, veil=None, child=False, crown=None, nimbus=None, hair="#6a3f1c", trim=GOLD, hands="together", beard=None, bust=False, holds="", man=False):
    """A saint or a lady from the front, on y = 0, 62 high; or only her bust. Her child sits on her left arm."""
    out = ""
    if nimbus:
        out += group(halo(9, nimbus), 0, -53)
    if not bust:
        out += piece(robe, [(-7, -38), (-8, -20), (-10.500, -1)], [(-10.500, -1), (-5, .8), (0, -.4), (5, .8), (10.500, -1)], [(10.500, -1), (8, -20), (7, -38)], [(7, -38), (-7, -38)], width=.5)
        out += strokes([(-3, -30), (-4, -14), (-6, -.4)], [(0, -26), (0, -12), (-.6, -.6)], [(3, -30), (4, -14), (5.500, -.2)], line=ink(robe, "#b9bfca"), width=.4) + path("M-4 .4q2 2.400 3.500 .2zM.6 .4q2 2.400 3.600 0z", BLACK, width=0)
        for s in (-1, 1):  # the mantle falls at both sides
            out += piece(mantle, [(s * 2.500, -43.500), (s * 8, -41.500), (s * 11.500, -30), (s * 13, -14), (s * 14.500, -2.500)], [(s * 14.500, -2.500), (s * 10.500, -1.800), (s * 7.500, -3)], [(s * 7.500, -3), (s * 7.500, -16), (s * 5, -28), (s * 2.500, -43.500)], width=.5)
            out += strokes([(s * 8, -36), (s * 10, -20), (s * 11, -3)], [(s * 6.500, -30), (s * 8.500, -16)], line=ink(mantle, "#b9bfca"), width=.4)
            if trim:
                out += strokes([(s * 2.700, -42), (s * 5.200, -28), (s * 7.700, -16), (s * 7.800, -3.500)], line=trim, width=.7)
        base = -26
    else:
        out += piece(mantle, [(-3, -45), (-9, -42), (-14, -36), (-15.500, -28)], [(-15.500, -28), (0, -26), (15.500, -28)], [(15.500, -28), (14, -36), (9, -42), (3, -45)], width=.5)
        out += piece(robe, [(-4, -44), (-5, -34), (-3, -27.300)], [(-3, -27.300), (3, -27.300)], [(3, -27.300), (5, -34), (4, -44)], width=.45) + strokes([(-9, -40), (-10, -34), (-9, -28)], [(9, -40), (10, -34), (9, -28)], line=ink(mantle, "#b9bfca"), width=.4)
    if veil:
        out += piece(veil, [(0, -62), (5.500, -59), (6.800, -52), (7.500, -44), (10, -37)], [(10, -37), (0, -40), (-10, -37)], [(-10, -37), (-7.500, -44), (-6.800, -52), (-5.500, -59), (0, -62)], width=.5)
    out += fig.face(0, -53, 1.050, 0, None if veil or man else hair)
    if man:
        out += piece(hair, [(-3.400, -52), (-4, -57), (0, -60.500), (4, -57), (3.400, -52)], [(3.400, -52), (2.200, -56), (0, -57), (-2.200, -56), (-3.400, -52)], width=.35)
    elif veil:
        out += piece(veil, [(-3.600, -50), (-4, -56), (0, -60.500), (4, -56), (3.600, -50)], [(3.600, -50), (2.700, -55), (0, -57.700), (-2.700, -55), (-3.600, -50)], width=.4)
    if beard:
        out += piece(beard, [(-3, -52.300), (-1.300, -50.600), (1.300, -50.600), (3, -52.300)], [(3, -52.300), (2.600, -47.500), (0, -44.500), (-2.600, -47.500), (-3, -52.300)], width=.35) + strokes([(-.8, -50), (0, -49.700), (.8, -50)], line="#a3222a", width=.5)
    if not bust:
        if hands == "together" and not child:
            for s in (-1, 1):
                out += piece(robe, [(s * 7, -39), (s * 8.500, -31), (s * 1.500, -29)], [(s * 1.500, -29), (s * 2.500, -32.500), (s * 5, -35), (s * 7, -39)], width=.45)
            out += path("M-1.600 -29.500C-1.800 -33 -.8 -36 0 -37.500C.8 -36 1.800 -33 1.600 -29.500z", SKIN, width=.4) + path("M0 -37V-29.600", line=BLACK, width=.3)
        elif hands == "open":
            for s in (-1, 1):
                out += piece(robe, [(s * 6, -41), (s * 13, -40), (s * 19, -44)], [(s * 19, -44), (s * 20, -38), (s * 13, -33), (s * 7, -34)], [(s * 7, -34), (s * 6, -41)], width=.5) + piece(SKIN, [(s * 19, -43), (s * 23, -45.500), (s * 25, -44)], [(s * 25, -44), (s * 22.500, -40.500), (s * 19.500, -39.500), (s * 19, -43)], width=.4)
        else:  # his right hand (left for us) and his left hand hold something; or she holds the child
            for s in (-1, 1):
                out += piece(robe, [(s * 7, -40), (s * 11, -34), (s * 10, -29)], [(s * 10, -29), (s * 7, -29.500), (s * 5, -34), (s * 7, -40)], width=.45) + circle(s * 10, -28.500, 2, SKIN, .4, BLACK)
    if child:
        out += fig.child(7, -36, 1)
        out += piece(robe, [(-7, -39), (-8.500, -31), (2, -27.500), (9, -28.500)], [(9, -28.500), (9, -31), (0, -31), (-5, -34), (-7, -39)], width=.45) + piece(SKIN, [(9, -28.500), (12, -29.500), (12, -31), (9, -31)], [(9, -31), (9, -28.500)], width=.35)
    if crown:
        out += group(path("M-7 -5L-8.500 -13L-5 -9.500L-3.500 -14L0 -9.500L3.500 -14L5 -9.500L8.500 -13L7 -5C3 -3.800 -3 -3.800 -7 -5z", crown, width=.9), 0, -56.500, .5)
    return out + holds


def gull(fill=SILVER, tips=BLACK):
    """It flies to the left. 34 wide, 20 high."""
    out = piece(fill, [(2, 1), (6, -8), (14, -13), (21, -14)], [(21, -14), (17, -8), (11, -2), (8, 3)], [(8, 3), (2, 1)], width=.5) + piece(tips, [(13, -12.700), (21, -14)], [(21, -14), (17, -8), (14.500, -5.500)], [(14.500, -5.500), (13, -12.700)], width=.35)
    out += piece(fill, [(-13, 2), (-10, -.8), (-4, -.5), (6, .5), (14, 3)], [(14, 3), (15, 6)], [(15, 6), (4, 7), (-6, 5.500), (-11, 3.500), (-13, 2)], width=.55) + path("M-12.500 1L-17 3L-12 3.500z", GOLD, width=.35) + circle(-10.300, 1.300, .5, BLACK)
    return out + piece(fill, [(-3, 2), (-5, -7), (-3, -14), (2, -18)], [(2, -18), (3, -11), (5, -4), (5, 2)], [(5, 2), (-3, 2)], width=.5) + piece(tips, [(-3.800, -12), (2, -18)], [(2, -18), (2.600, -13), (3, -10)], [(3, -10), (-3.800, -12)], width=.35)


def netting(rope_=RED, step=14, width=1.300, top=0, foot=122, knots=True):
    """A net over the whole shield, or over a part of it."""
    d, k = "", ""
    r = range(-10, 20)
    for i in r:
        x = i * step
        d += f"M{f(x)} {top}L{f(x + (foot - top))} {foot}M{f(x)} {top}L{f(x - (foot - top))} {foot}"
        for j in range(int((foot - top) / step * 2) + 1):
            u, v = x + (step / 2 if j % 2 else 0), top + j * step / 2
            if -2 < u < 102 and knots:
                k += f"M{f(u - 1.300)} {f(v)}L{f(u)} {f(v - 1.300)}L{f(u + 1.300)} {f(v)}L{f(u)} {f(v + 1.300)}z"
    return path(d, line=BLACK, width=width + .5) + path(d, line=rope_, width=width) + (path(k, rope_, width=.4) if knots else "")


def pickaxe(fill=BLACK, shaft=None):
    """24 wide, 32 high."""
    return path("M-1.200 -12H1.200V17H-1.200z", shaft or fill, width=.4) + path("M-13 -9.500C-8 -14.500 8 -14.500 13 -9.500C7 -11.500 3 -11.500 0 -11.300C-3 -11.500 -7 -11.500 -13 -9.500z", fill, width=.5)


def hammer(fill=SILVER, shaft=None):
    """14 wide, 26 high."""
    return path("M-1 -8H1V15H-1z", shaft or fill, width=.45) + path("M-7 -12.500H5L7 -10.500L5 -8H-7z", fill, width=.5)


def quinas_of_old(k=1, few=True):
    """The five blue shields without a silver one around them. 23 wide."""
    from draw_towns import quina
    return group("".join(group(quina(t, few), x, y) for x, y, t in ((0, 0, 0), (0, -9.600, 0), (0, 9.600, 0), (-9, 0, -90), (9, 0, 90))), 0, 0, k)


def shell(fill=PURPLE):
    from draw_towns import scallop
    return scallop(fill)


def burr(fill=GOLD, nut=RED, k=1):
    """The prickly husk of a chestnut, open or closed. 18 wide."""
    out = path("M" + "L".join(f"{f((9 if i % 2 else 6.300) * math.sin(math.pi * i / 17))} {f(-(9 if i % 2 else 6.300) * math.cos(math.pi * i / 17))}" for i in range(34)) + "z", fill, width=.4)
    out += path("".join(f"M{f(x)} {f(y)}l{f(x * .3 + .3)} {f(y * .3 - .3)}" for x, y in ((-3, -2), (0, -4), (3, -2), (4, 1), (2, 4), (-1, 4.500), (-4, 2))), line=ink(fill), width=.4)
    return group(out + (path("M0 -5C3.800 -2.500 3.800 2.500 0 5C-3.800 2.500 -3.800 -2.500 0 -5z", nut, width=.45) if nut else ""), 0, 0, k)


def threemaster(fill=SILVER, sail=SILVER, rope=BLACK, trim=BLUE):
    """A ship with three masts and square sails, to the left. 62 wide, 50 high."""
    masts = "M-12 -5V-44M4 -5V-48M20 -5V-42M-28 -8L-40 -16"
    out = path(masts, line=BLACK, width=1.700) + path(masts, line=fill, width=.9)
    out += piece(sail, [(-39, -15), (-30, -20), (-15, -38)], [(-15, -38), (-19, -20), (-17, -10)], [(-17, -10), (-28, -11), (-39, -15)], width=.5)
    for x, tops in ((-12, ((-43, 9, 10), (-32, 12, 17))), (4, ((-47, 10, 11), (-35, 14, 20))), (20, ((-41, 9, 10), (-30, 12, 16)))):
        for y, w, h in tops[::-1]:
            out += piece(sail, [(x - w * .55, y), (x + w * .55, y + .6)], [(x + w * .55, y + .6), (x + w * .36, y + h * .5), (x + w * .6, y + h)], [(x + w * .6, y + h), (x, y + h * .86), (x - w * .7, y + h)], [(x - w * .7, y + h), (x - w * .78, y + h * .5), (x - w * .55, y)], width=.45)
    out += piece(fill, [(-31, -10), (-20, -6.500), (10, -5.500), (30, -10)], [(30, -10), (28, -1), (24, 3)], [(24, 3), (0, 4.500), (-20, 2.500), (-31, -10)], width=.6)
    return out + path("M-26 -6.500C-15 -2.500 14 -1.500 29 -5.500", line=trim, width=.8)


def leafy_tree(fill=GREEN, stem=None, fruit=None, w=60, high=70, leaves=70, seed=2, long=7, thick=4, kind="laurel", dark=None):
    """A tree of which every leaf is seen: an orange, a laurel, a chestnut. On y = 0."""
    stem, r = stem or fill, random.Random(seed)
    top, h = high * .56, high * .52
    out = trunk(high * .52, thick, stem, True, 1, w * .3, seed)
    ends = [(math.radians(a), k) for a, k in ((-172, .78), (-150, .92), (-126, .95), (-103, 1), (-77, 1), (-54, .95), (-30, .92), (-8, .78))]
    for a, k in ends:
        out += tube([(0, -high * .4), (w * .22 * math.cos(a), -top + h * .18 * math.sin(a)), (w * .42 * k * math.cos(a), -top + h * .62 * k * math.sin(a) - h * .1)], [thick * .7, thick * .4, thick * .15], stem, .4)[0]
    places = []
    while len(places) < leaves:
        a, k = r.uniform(-math.pi, .12 * math.pi if len(places) % 5 else 0), math.sqrt(r.uniform(.1, 1))
        x, y = w * .47 * k * math.cos(a), -top - h * .12 + h * .72 * k * math.sin(a)
        if all(math.hypot(x - u, y - v) > long * .42 for u, v, _ in places) or r.random() < .04:
            places.append((x, y, math.degrees(math.atan2(y + top * .8, x)) + r.uniform(-40, 40)))
    if kind == "oak" or kind == "chestnut":
        out += "".join(turned(blade(long * r.uniform(.85, 1.1), long * .26, fill, dark, 4), a, x, y) for x, y, a in places)
    else:
        out += "".join(turned(blade(long * r.uniform(.85, 1.1), long * .24, fill, dark), a, x, y) for x, y, a in places)
    if fruit:
        out += "".join(fruit if not fruit.startswith("#") else circle(x, y, long * .36, fruit, .45, BLACK) for x, y in ()) if False else "".join((turned(fruit, 0, x, y) if fruit.startswith("<") else circle(x, y, long * .38, fruit, .45, BLACK)) for x, y in ((-w * .33, -top - h * .06), (w * .33, -top - h * .06), (-w * .17, -top - h * .32), (w * .17, -top - h * .32), (-w * .15, -top + h * .02), (w * .15, -top + h * .02), (0, -top - h * .5)))
    return out


def statue(robe=RED, stone=SILVER):
    """A man in a toga with a wreath, on a foot. 60 high."""
    out = path("M-9 0H9V-4H-9zM-8 -4H8V-6H-8z", stone, width=.5)
    out += piece(stone, [(-6, -46), (-7, -34), (-5, -20), (-5, -6.500)], [(-5, -6.500), (4, -6.500)], [(4, -6.500), (6, -20), (7, -34), (6, -46)], [(6, -46), (-6, -46)], width=.5)
    out += piece(robe, [(6, -47), (8, -36), (3, -31), (-7, -31)], [(-7, -31), (-8, -20), (-7, -10)], [(-7, -10), (0, -16), (5, -26), (9, -30)], [(9, -30), (9, -40), (6, -47)], width=.5) + strokes([(-5, -29), (-4, -20), (-5, -13)], [(0, -30), (0, -23), (-3, -15)], [(5, -43), (6, -36), (2, -29)], width=.35)
    out += strokes([(-3, -44), (-1, -38), (-4, -33)], [(1, -45), (2, -39), (0, -34)], [(1, -18), (1, -12), (0, -7)], width=.35) + tube([(-6, -44), (-9, -37), (-1, -34)], [3, 2.600, 2.200], stone, .4)[0]
    return out + group(fig.face(0, 0, .82).replace(SKIN, stone), .5, -52) + "".join(turned(blade(3, 1, GREEN), a, .5 + 3 * math.cos(math.radians(a)), -54 + 3.500 * math.sin(math.radians(a))) for a in range(-190, 20, 22))


def filigree(x0, y0, x1, y1, step=11):
    """Curls of gold wire that fill a box."""
    d, r = "", 0
    curl = "c3 -4 8 -2 6.500 1.500c-1 2.500 -4.500 2 -4 -.4M0 0c-3 4 -8 2 -6.500 -1.500c1 -2.500 4.500 -2 4 .4"
    y = y0 + step / 2
    while y < y1:
        x = x0 + step / 2 + (step / 2 if r % 2 else 0)
        while x < x1:
            a = curl.replace("M0 0", f"M{f(x)} {f(y)}")
            d += f"M{f(x)} {f(y)}" + a + f"M{f(x)} {f(y)}c1.500 2 1 4 -1 {f(step * .5)}"
            x += step
        y, r = y + step * .62, r + 1
    return path(d, line=GOLD, width=.8, more=' stroke-linecap="round"')


def iris(fill=GOLD, vein=PURPLE):
    """A fleur-de-lis that opens in curls, each with a vein of another colour. 40 wide, 52 high."""
    def curl(points, widths):
        inner_ = [w * .3 for w in widths]
        widths = [w * 1.250 for w in widths]
        return tube(points, widths, fill, .6)[0] + tube(points, inner_, vein, .25)[0]

    out = ""
    for s in (1, -1):
        half = curl([(2, 6), (6, -4), (14, -9), (20, -4), (19, 4), (14, 6), (12, 2)], [3, 5, 6.500, 6, 4.600, 3, 1.400])
        half += curl([(9, -6), (16, -14), (14, -20), (17, -27)], [3, 4.500, 3.400, .8]) + curl([(2, 6), (3, -4), (9, -13), (8, -22), (2, -26), (4, -30)], [3, 5, 6, 5.500, 4, 1.400])
        half += curl([(1, 9), (8, 13), (15, 13), (17, 19), (13, 22)], [3, 5, 5.500, 4, 1.500]) + curl([(1, 9), (4, 16), (3, 23), (6, 26)], [3, 4, 3, 1])
        out += group(half, 0, 0, s, 1)
    out += piece(fill, [(0, -20), (3, -12), (2, 4)], [(2, 4), (-2, 4)], [(-2, 4), (-3, -12), (0, -20)], width=.5) + path("M0 -15V2", line=vein, width=1)
    return out + path("M-6 5C-3 7 3 7 6 5V9C3 11 -3 11 -6 9z", fill, width=.6) + path("M-4.500 7.300C-2 8.600 2 8.600 4.500 7.300", line=vein, width=.9)


def spur(fill=SILVER):
    """A star of six points with round holes: the rowel of a spur. 20 wide."""
    return path("M" + "L".join(f"{f((10 if i % 2 == 0 else 4.200) * math.sin(math.pi * i / 6))} {f(-(10 if i % 2 == 0 else 4.200) * math.cos(math.pi * i / 6))}" for i in range(12)) + "z", fill, width=.45) + "".join(circle(3.300 * math.sin(math.pi * i / 3), 3.300 * math.cos(math.pi * i / 3), 1.150, BLACK) for i in range(6))


def pears(fill=GREEN):
    """Two pears under their leaves. 26 wide, 34 high."""
    out = path("M0 -17C1 -12 -4 -9 -5 -4M0 -14C2 -10 5 -9 6 -4", line=fill, width=1.500) + "".join(turned(blade(13, 3.400, fill), a, 0, -13) for a in (-170, -140, -40, -10, 25, 155))
    for x in (-6.500, 6.500):
        out += piece(fill, [(x, -5), (x + 2, -2), (x + 3, 3), (x + 6, 8), (x + 4, 13.500), (x, 14.500), (x - 4, 13.500), (x - 6, 8), (x - 3, 3), (x - 2, -2), (x, -5)], width=.6) + strokes([(x + 3, 6), (x + 4, 9), (x + 2.500, 12)], line=DARK, width=.4)
    return out


def big_key(fill=SILVER):
    """A key of the smith's best work: its bow above, its bit at the lower left. 24 wide, 84 high."""
    out = path("M-2.300 -14H2.300V38C2.300 41 1.500 42 0 44C-1.500 42 -2.300 41 -2.300 38z", fill, width=.6) + path("M0 -12V38", width=.35)
    out += path("M-2.300 21H-10V25H-7.500V27H-10V31H-7.500V33H-10V38H-6V35.500H-2.300z", fill, width=.6) + path("M-3 -14H3L4.500 -18H-4.500z", fill, width=.6)
    out += path("M-4.500 -18C-8 -17 -13 -20 -12 -25C-11.500 -28 -8 -29 -6 -28C-8.500 -33 -5 -39 0 -40C5 -39 8.500 -33 6 -28C8 -29 11.500 -28 12 -25C13 -20 8 -17 4.500 -18z", fill, width=.8)
    out += "".join(circle(x, y, r, BLACK, 0) for x, y, r in ((-8, -23.500, 2.200), (8, -23.500, 2.200), (0, -34.500, 2.400), (-2.600, -28.500, 1.300), (2.600, -28.500, 1.300), (0, -22, 1.700)))
    return out + strokes([(-4, -20), (-3, -25), (0, -26), (3, -25), (4, -20)], width=.5)


def dagger(fill=SILVER):
    """A short sword whose point is down, with a bent guard. 24 wide, 84 high."""
    out = path("M-2.600 -20L0 44L2.600 -20z", fill, width=.6) + path("M0 -18V38", width=.4)
    out += piece(fill, [(-12, -13), (-10, -20), (-5, -23), (0, -22), (5, -23), (10, -20), (12, -13)], [(12, -13), (6, -18), (0, -17.500), (-6, -18), (-12, -13)], width=.6) + strokes([(-8, -18.500), (0, -19.700), (8, -18.500)])
    return out + path("M-2 -22L-1.500 -35H1.500L2 -22z", BLACK, width=.5) + path("M-1.700 -25H1.700M-1.500 -28.500H1.500M-1.500 -32H1.500", line=fill, width=.8) + circle(0, -37.500, 3, fill, .6) + circle(0, -37.500, 1.200, BLACK, 0)


def cord(points, width=2.200, colour=RED):
    return fig.rope(fig.soft(points, 4), width).replace("#d9a520", colour)


def swallow(fill=BLACK, light=WHITE):
    """It flies to the left. 40 wide, 26 high."""
    out = piece(fill, [(-6, 1), (2, -8), (10, -13), (22, -17)], [(22, -17), (12, -8), (6, 0)], [(6, 0), (-6, 1)], width=.4) + piece(fill, [(-9, 0), (-10, -8), (-6, -16), (-2, -20)], [(-2, -20), (-1, -10), (2, 0)], [(2, 0), (-9, 0)], width=.4)
    out += piece(fill, [(-20, 5), (-16, 2), (-10, 0), (0, 0), (10, 3), (22, 5)], [(22, 5), (13, 5), (9, 5.500)], [(9, 5.500), (15, 9), (20, 11)], [(20, 11), (8, 9), (0, 7), (-10, 7), (-16, 6), (-20, 5)], width=.4)
    out += piece(light, [(-15, 5.500), (-8, 4.500), (0, 5), (6, 6)], [(6, 6), (-2, 6.700), (-10, 6.500), (-15, 5.500)], width=0)
    return out + strokes([(-4, -2), (4, -8), (14, -13)], [(-8, -4), (-6, -11), (-4, -15)], line=light, width=.5) + circle(-16, 3.600, .5, light, 0)


def basket(fill=RED):
    """A low basket full of flowers. 72 wide, 28 high."""
    out = "".join(turned(blade(12, 2.600, GREEN), a, x, -13) for x, a in [(x, -90 + x * 2.300) for x in range(-32, 34, 5)] + [(x, x * 3 + 90) for x in (-30, -26, 26, 30)])
    r = random.Random(4)
    kinds = (("#8f2ff0", WHITE), (RED, GOLD), (WHITE, GOLD), (GOLD, RED), ("#8f2ff0", GOLD), ("#d8a9c9", RED))
    for i, x in enumerate(range(-31, 33, 4)):
        for j, y in enumerate((-11, -15.500, -20) if abs(x) < 26 else (-12, -16.500)):
            petal, heart = kinds[(i * 2 + j * 5 + i // 3) % 6]
            u, v = x + r.uniform(-1, 1), y - 1.500 + r.uniform(-.8, .8) + abs(x) * .03
            out += "".join(circle(u + 1.500 * math.cos(math.tau * n / 5 + i), v + 1.500 * math.sin(math.tau * n / 5 + i), 1.250, petal, .25) for n in range(5)) + circle(u, v, .9, heart, .2)
    out += path("M-19 -10.500H19L15 1H-15z", fill, width=.6) + path("".join(f"M{x} -10.500L{f(x * .8 + 4)} 1M{x} -10.500L{f(x * .8 - 4)} 1" for x in range(-15, 17, 5)), width=.4)
    return out + path("M-20.500 -12H20.500V-9.500H-20.500zM-16.500 -.5H16.500V2H-16.500z", fill, width=.6)


def schooner(fill=BLACK, sail=SILVER, trim=GOLD):
    """Four masts, their sails full of wind from the right. 66 wide, 56 high."""
    out = path("M-15 -4V-49M-1 -4V-52M13 -4V-51M26 -5V-46M-15 -48L-1 -51L13 -50L26 -45", line=BLACK, width=.9)
    for x0, x1, top, low in ((-15, -26, -46, -9), (-15, -33, -44, -8)):
        out += piece(sail, [(x0, top), (x0 - 3, -26), (x0 - 2, -9)], [(x0 - 2, -9), (x1, low)], [(x1, low), (x0 - 8, -24), (x0, top)], width=.5)
    for x, top, w in ((-14, -44, 12), (0, -49, 12), (14, -47, 11)):
        out += piece(sail, [(x, top + 4), (x + 6, top)], [(x + 6, top), (x + 8, -30), (x + w + 1, -8)], [(x + w + 1, -8), (x + 5, -9.500), (x, -8)], [(x, -8), (x - 1.500, -25), (x, top + 4)], width=.5) + strokes([(x + 3, top + 4), (x + 4, -28), (x + 7, -10)], width=.3)
    out += piece(fill, [(-36, -10), (-24, -6), (0, -4), (20, -5), (33, -9)], [(33, -9), (30, -2), (26, 2)], [(26, 2), (0, 3), (-18, 1.500), (-24, -2), (-36, -10)], width=.4)
    return out + path("M-28 -5.500C-14 -2 14 -1.500 31 -6", line=trim, width=1)


def frying_pan(fill=BLACK, ring_=GOLD):
    """A flat iron with cut corners, on a short handle with a ring. 26 wide, 30 high."""
    out = path("M-12 -15C-6 -12.500 6 -12.500 12 -15L13 -11C11.500 -6 11.500 -4 13 1C9 1.500 5 3 2.500 5V10H-2.500V5C-5 3 -9 1.500 -13 1C-11.500 -4 -11.500 -6 -13 -11z", fill, width=.5)
    return out + f'<ellipse cx="0" cy="12.500" rx="6.500" ry="3.200" fill="none" stroke="{BLACK}" stroke-width="1.600"/><ellipse cx="0" cy="12.500" rx="6.500" ry="3.200" fill="none" stroke="{ring_}" stroke-width=".8"/>'


def bomb(fill=GOLD, fire=RED):
    """A round grenade that burns. 20 wide, 40 high."""
    out = piece(fire, [(-3, -9), (-9, -16), (-8, -25)], [(-8, -25), (-5, -21), (-4, -28)], [(-4, -28), (-1, -24), (0, -31)], [(0, -31), (2, -24), (4, -28)], [(4, -28), (5, -21), (8, -25)], [(8, -25), (9, -16), (3, -9)], [(3, -9), (-3, -9)], width=.5)
    out += strokes([(-3, -10), (-5, -16), (-4, -23)], [(0, -10), (0, -26)], [(3, -10), (5, -16), (4, -23)], width=.35)
    return out + circle(0, 5, 10, fill, .6) + path("M-4 -9H4V-6.500H-4zM-2.600 -6.500H2.600V-4H-2.600z", fill, width=.5)


def hexagram(fill=GOLD, r=14, broad=2.400):
    """Two triangles of ribbon, woven together."""
    def triangle(turn):
        points = [[(k * math.cos(math.radians(turn + a)), k * math.sin(math.radians(turn + a))) for a in (0, 120, 240)] for k in (r, r - broad * 2)]
        return "".join("M" + "L".join(f"{f(x)} {f(y)}" for x, y in p) + "z" for p in points)
    return f'<path d="{triangle(-90)}" fill="{fill}" stroke="{BLACK}" stroke-width=".5" fill-rule="evenodd"/><path d="{triangle(90)}" fill="{fill}" stroke="{BLACK}" stroke-width=".5" fill-rule="evenodd"/>'


def hobble():
    """A bar of iron between two bows, with which horses were tied. 9 wide, 34 high."""
    bow_ = "M-4.500 0V-1.500A4.500 4.500 0 0 1 4.500 -1.500V0z"
    return path("M-1.300 -12V12H1.300V-12z", BLACK, width=.3) + "".join(group(path(bow_, SILVER, width=1), 0, 0).replace("<g", f'<g transform="translate(0 {y}) rotate({a})"><g', 1) + "</g>" for y, a in ((-12, 0), (12, 180)))


def full_moon(fill=SILVER):
    """Round, with a face that looks to the left. 20 wide."""
    out = circle(0, 0, 10, fill, .6) + strokes([(-6, -4), (-4, -5), (-2, -4)], [(2, -4), (4, -5), (6, -3.500)], [(-1, -3), (-2.500, 1), (0, 1.500)], [(-4, 5), (-1, 4), (3, 5)], [(-3, 6.300), (0, 6), (2, 6.300)], [(7, -5), (8, 0), (6, 5)], width=.5)
    return out + circle(-4, -2.700, .8, BLACK, 0) + circle(4, -2.500, .8, BLACK, 0)


def arms_of_old(castles=GOLD, border=RED, points=False):
    """Portugal's shield with its border of castles. points: the ends of the cross of Avis show in the border. 32 wide, 37 high."""
    out = path("M-16 -18H16V2C16 11 8 16 0 19C-8 16 -16 11 -16 2z", border, width=.6)
    if points:
        out += "".join(path("M-3 -3L0 1L3 -3V0L0 3.500L-3 0z", GREEN, width=.25).replace("<path", f'<path transform="translate({x} {y}) rotate({a})"') for x, y, a in ((0, -14, 0), (0, 14, 180), (-12.500, -1, -90), (12.500, -1, 90)))
    for x, y in ((-12, -14), (-5.500, -14), (5.500, -14), (12, -14), (-12.500, -6), (12.500, -6), (-10.500, 7), (10.500, 7), (-5, 12.500), (5, 12.500)) + (() if points else ((0, -14), (0, 15), (-12.500, 1), (12.500, 1))):
        out += path(f"M{f(x - 2)} {f(y + 2.200)}V{f(y - 2)}h1.200v1h1v-1.600h-.4h1v1.600h.6v-1h.6v4.200z", castles, width=.3)
    out += path("M-9 -10H9V1C9 7 4 9.500 0 11.500C-4 9.500 -9 7 -9 1z", SILVER, width=.5)
    small = path("M-1.900 -2H1.900V.6C1.900 1.800 .8 2.300 0 2.700C-.8 2.300 -1.900 1.800 -1.900 .6z", BLUE, width=.25) + "".join(circle(x, y, .38, WHITE, 0) for x, y in ((-1, -1), (1, -1), (0, 0), (-.9, 1), (.9, 1)))
    return out + "".join(group(small, x, y) for x, y in ((0, -6.500), (0, 0), (0, 6.300), (-5, 0), (5, 0)))


def block(fill=SILVER):
    """A square block of dressed stone, seen from its corner. 24 wide, 18 high."""
    out = path("M-12 -4L2 -1V9L-12 6zM2 -1L12 -5V5L2 9zM-12 -4L-3 -8.500L12 -5L2 -1z", fill, width=.6)
    return out + path("M-12 -.8L2 2.300L12 -1.700M-12 2.600L2 5.700L12 1.700M-7 -3V.3M-2 -1.900V1.400M-9 .1V3.200M-4 1.200V4.300M-7 3.700V7M-2 4.800V8M7 -3V.3M5 1V4.300M9 -.6V2.700M7 3.700V7M-7.500 -6.300L7 -3M-4 -2.300L5 -6.600", width=.35)


def letters(text, high, fill=GOLD, air=.6):
    """Letters in a row, with their middle on 0, 0."""
    import draw_towns as d
    all_ = list(d.outlines(text, high / d.CAPITALS))
    x, out = -(sum(w for _, w in all_) + air * (len(all_) - 1)) / 2, ""
    for shape, w in all_:
        out += f'<path d="{shape}" fill="{fill}" stroke="{fill}" stroke-width=".25" transform="translate({f(x + w / 2)} {f(high / 2)})"/>'
        x += w + air
    return out


def flower(fill=SILVER, heart=GOLD, k=1, turn=0):
    """Five petals. 8 wide."""
    return group("".join(f'<ellipse cx="0" cy="-2.300" rx="1.450" ry="2" fill="{fill}" stroke="{BLACK}" stroke-width=".3" transform="rotate({turn + a})"/>' for a in range(0, 360, 72)) + circle(0, 0, .8, heart, .25), 0, 0, k)


def basin(fill=SILVER):
    """One wide basin on a foot, its water in three streams. 52 wide, 74 high."""
    out = piece(fill, [(-20, -34), (-24, -40), (-19, -49), (-15, -58), (-13, -68), (-7, -74), (0, -73), (7, -74), (13, -68), (15, -58), (19, -49), (24, -40), (20, -34)], [(20, -34), (11, -35)], [(11, -35), (9, -52), (4, -64)], [(4, -64), (3, -50), (4, -35)], [(4, -35), (-4, -35)], [(-4, -35), (-3, -50), (-4, -64)], [(-4, -64), (-9, -52), (-11, -35)], [(-11, -35), (-20, -34)], width=.7)
    out += strokes([(-17, -37), (-17, -47), (-9, -60), (-6, -68)], [(-13, -37), (-13, -48), (-7, -62)], [(17, -37), (17, -47), (9, -60), (6, -68)], [(13, -37), (13, -48), (7, -62)], [(0, -37), (0, -70)], [(-2, -37), (-1.500, -60)], [(2, -37), (1.500, -60)], width=.4)
    out += path("M-26 -35H26V-32.500H-26zM-24 -32.500H24C21 -27 12 -26 6 -26H-6C-12 -26 -21 -27 -24 -32.500z", fill, width=.7) + path("M-3 -26H3C2 -17 3 -9 5.500 -3H-5.500C-3 -9 -2 -17 -3 -26z", fill, width=.7)
    return out + path("M-13.500 -3H13.500V0H-13.500zM-7 -26H7V-24H-7z", fill, width=.6)


def lateen(fill=GOLD, sails=2, sail=SILVER, eye=True, w=1.0):
    """A boat of the Algarve: long slanting yards from the prow at the left to high behind. 80 wide, 62 high."""
    out = path("M-8 -5V-24M-8 -24L-20 -8M-8 -24L6 -6", line=BLACK, width=1) + path("M14 -5L10 -30M10 -30L24 -7", line=BLACK, width=1)
    for (ax, ay), (bx, by), deep in (((-30, -10), (32, -50), 1), ((-10, -9), (36, -46), 1))[-sails:]:
        out += piece(sail, [(ax, ay), (bx, by)], [(bx, by), (bx - 5, by + 16), (bx - 12, by + 30)], [(bx - 12, by + 30), (ax + 26, ay - 3), (ax, ay)], width=.6)
        for t in (.3, .45, .6, .75, .88):
            x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            out += strokes([(x, y), (x - 1, y + 14 * t), (x - 6 * t, min(ay - 2, y + 30 * t))], width=.35)
        out += path(f"M{f(ax - 3)} {f(ay + 2)}L{f(bx + 4)} {f(by - 2.600)}", line=BLACK, width=1.300)
    out += piece(fill, [(-40, -13), (-34, -8), (-10, -5), (14, -5), (32, -9)], [(32, -9), (31, -2), (28, 3)], [(28, 3), (0, 4), (-26, 3), (-34, -2), (-40, -13)], width=.6) + strokes([(-35, -5.500), (-10, -1.800), (14, -1.800), (31, -5)], width=.45)
    return out + (path("M-32 -.5C-29 -4 -25 -4 -22 -.5C-25 2 -29 2 -32 -.5z", WHITE, width=.5) + circle(-27, -.8, 1.500, BLACK, 0) if eye else "")


def dragon(fill=GREEN, tongue=RED, held=""):
    """It stands with both wings up, its head to the left and its tail in a curl; it holds something before its breast. 62 wide, 96 high."""
    out = ""
    for s in (1, -1):
        wing_ = piece(fill, [(3, -52), (12, -62), (17, -76), (20, -92)], [(20, -92), (25, -80), (26, -68), (31, -66)], [(31, -66), (27, -58), (27, -52), (31, -48)], [(31, -48), (26, -42), (26, -34), (29, -28)], [(29, -28), (24, -24), (21, -14), (22, -6)], [(22, -6), (14, -20), (8, -30), (4, -36)], [(4, -36), (3, -52)], width=.6)
        out += group(wing_ + strokes([(20, -88), (17, -66), (8, -42)], [(29, -65), (18, -56), (8, -42)], [(29, -47), (18, -44), (8, -40)], [(27, -28), (18, -34), (8, -38)], width=.45), 0, 0, s, 1)
    spine = [(-4, -70), (4, -72), (7, -64), (4, -54), (1, -42), (2, -28), (-2, -14), (-1, -2), (8, 3), (14, -3), (12, -10), (6, -10), (5, -5)]
    body, (right, left) = tube(spine, [7, 8, 9.500, 12, 14, 13, 10, 8, 6.500, 5.500, 4.500, 3.500, 2], fill, .6)
    for i in range(3, len(right) - 14, 4):
        (x, y), (u, v) = right[i], right[i + 2]
        a, b = (x + u) / 2, (y + v) / 2
        dx, dy = a - (left[i][0] + left[i + 2][0]) / 2, b - (left[i][1] + left[i + 2][1]) / 2
        n = math.hypot(dx, dy) or 1
        out += path(f"M{f(x)} {f(y)}L{f(a + dx / n * 3)} {f(b + dy / n * 3)}L{f(u)} {f(v)}z", fill, width=.45)
    out += path("M5 -5L2 -9L9 -11z", fill, width=.4) + body + "".join(strokes([left[i], ((left[i][0] + right[i][0]) / 2, (left[i][1] + right[i][1]) / 2 + 1)], width=.35) for i in range(6, len(left) - 8, 2))
    out += path("M-11 -68L-20 -65L-15 -64L-19 -61", line=tongue, width=1.300)
    out += piece(fill, [(4, -77), (-3, -80), (-9, -77), (-17, -73)], [(-17, -73), (-18, -70), (-14, -69.500)], [(-14, -69.500), (-8, -69)], [(-8, -69), (-13, -65), (-9, -63), (-2, -64)], [(-2, -64), (5, -66), (4, -77)], width=.55) + piece(fill, [(0, -77), (6, -84), (10, -84)], [(10, -84), (6, -78), (5, -73)], width=.5) + circle(-6, -74.500, 1, WHITE, .4) + path("M-14 -69.500l-.8 2l-1 -2.200M-10.500 -69l-.8 2.200l-1.200 -2.200", WHITE, width=.3)
    return out + (group(held, 0, -38) if held else "") + "".join(tube([(s * 7, -47), (s * 11, -42), (s * 8, -36)], [4.500, 4, 3], fill, .5)[0] + path("".join(f"M{f(s * 7 + dx)} -36l.6 4l1.200 -4" for dx in (-3, -1, 1)), WHITE, width=.35) for s in (1, -1))


def crags(line, fill=GREEN, dark=BLACK, seed=1, n=26, rough=1.6, size=1.0, foot=122):
    """Rocks from side to side: their edge follows a line of points, and dark folds (or light ones) run down their faces."""
    r, edge = random.Random(seed), []
    for (a, b), (c, d) in zip(line, line[1:]):
        steps = max(1, round(math.hypot(c - a, d - b) / 6))
        edge += [(a + (c - a) * i / steps + (r.uniform(-rough, rough) if i else 0), b + (d - b) * i / steps + (r.uniform(-rough, rough) if i else 0)) for i in range(steps)]
    edge.append(line[-1])
    top = lambda x: next((b + (d - b) * (x - a) / (c - a or 1) for (a, b), (c, d) in zip(line, line[1:]) if a <= x <= c), foot)
    out = path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in edge) + f"V{foot}H{f(line[0][0])}z", fill, width=.7)
    marks, spots_ = "", []
    for _ in range(500):  # cracks that run down and branch, wide above and thin below
        x = r.uniform(line[0][0], line[-1][0])
        y = r.uniform(top(x) + 1, foot)
        if len(spots_) >= n or y > foot - 3 or any(math.hypot(x - u, (y - v) * .8) < 7.500 * size for u, v in spots_):
            continue
        spots_.append((x, y))
        for side in ((r.choice((-1, 1)),) if r.random() < .4 else (-1, 1)):
            points, w = [(x, y)], r.uniform(1.600, 3) * size
            for i in range(r.randint(2, 4)):
                u, v = points[-1]
                points.append((u + side * r.uniform(1.200, 4.500) * size, v + r.uniform(1.500, 5) * size))
            m = len(points) - 1
            marks += "M" + "L".join(f"{f(u)} {f(v)}" for u, v in points) + "L" + "L".join(f"{f(u - side * w * (1 - i / m) ** .7 * r.uniform(.6, 1.300))} {f(v + w * (1 - i / m) * .9)}" for i, (u, v) in reversed(list(enumerate(points[:-1])))) + "z"
    return out + path(marks, dark, width=0)


def solid(content):
    """Small black charges have no light lines inside."""
    return content.replace('stroke="#8a9099"', f'stroke="{BLACK}"')


def mill(fill=RED, n=10, spokes=None, turn=1.0, rim=None):
    """A water wheel with n paddles, seen a little from the side (turn: how wide). 36 high."""
    spokes = spokes or n
    out = "".join(turned(path("M-2.500 -17.500H2.500V-13H-2.500z", fill, width=.5), a * 360 / n) for a in range(n)) + circle(0, 0, 14, "none", 3.800) + circle(0, 0, 14, "none", 2.800, fill)
    out += "".join(turned(path("M-.8 -13V-2H.8V-13z", fill, width=.35), a * 360 / spokes) for a in range(spokes)) + circle(0, 0, 2.800, fill, .5)
    if rim:
        out = group(circle(0, 0, 14, "none", 4.200) + circle(0, 0, 14, "none", 3.200, rim), 4, 0) + out
    return f'<g transform="scale({turn} 1)">{out}</g>'


def clover(fill=GREEN):
    """Four leaves on a stalk. 16 wide."""
    leaf_ = "M0 0C-2.500 -1.500 -4.500 -4 -3.500 -6.500C-2.800 -8.200 -.8 -8 0 -6.500C.8 -8 2.800 -8.200 3.500 -6.500C4.500 -4 2.500 -1.500 0 0z"
    return path("M0 0C2 3 4 6 7.500 8", line=BLACK, width=1.600) + path("M0 0C2 3 4 6 7.500 8", line=fill, width=1) + "".join(turned(path(leaf_, fill, width=.45) + path("M0 -1V-5", width=.3), a) for a in (-45, 45, 135, 225))


def pigeon(fill=SILVER, beak=GOLD):
    """It stands and looks to the left. 22 wide, 18 high."""
    out = strokes([(-1, -4), (-1.500, 0)], [(2, -4), (2, 0)], [(-3.500, .3), (0, 0)], [(.5, .3), (3.800, 0)], line=BLACK, width=1)
    out += piece(fill, [(-8, -15), (-7, -18), (-4, -18), (-2.500, -15), (0, -12), (5, -10), (14, -5)], [(14, -5), (15, -2.500), (8, -4)], [(8, -4), (4, -2.500), (-2, -3), (-6, -7), (-7, -12), (-8, -15)], width=.55)
    out += piece(fill, [(-2, -11), (3, -10.500), (11, -6)], [(11, -6), (5, -5), (0, -6), (-2, -11)], width=.4) + strokes([(1, -9), (7, -6.500)], [(0, -7.500), (5, -5.800)])
    return out + path("M-7.900 -15.600L-10.500 -14.500L-7.600 -14.200z", beak, width=.35) + circle(-5.600, -16, .55, BLACK, 0)


def kingfisher(fill=SILVER, dark=BLACK):
    """It sits upright and looks to the right, with a long bill. 26 wide, 32 high."""
    out = piece(fill, [(2, -26), (-3, -26), (-6, -20), (-9, -12), (-9, -3)], [(-9, -3), (-12, 4), (-7, 3)], [(-7, 3), (-2, -1), (4, -4), (6, -12), (4, -18), (7, -21)], [(7, -21), (16, -30)], [(16, -30), (6, -25.500), (2, -26)], width=.6)
    out += piece(dark, [(-4, -21), (1, -16), (0, -8), (-9, 1)], [(-9, 1), (-9, -8), (-4, -21)], width=.3) + piece(dark, [(-3, -26), (2, -27), (6, -25)], [(6, -25), (1, -23.500), (-4, -22)], [(-4, -22), (-3, -26)], width=.3) + piece(dark, [(5, -22.500), (15, -29.500)], [(15, -29.500), (6, -24), (5, -22.500)], width=.2)
    out += strokes([(-3, -17), (-6, -5)], [(-1, -13), (-5, -3)], line=fill, width=.6) + strokes([(3, -14), (2, -6)], [(1, -11), (0, -5)], width=.4) + path("M0 -2V1M3 -3V1M-2 1H5", line=dark, width=1)
    return out + circle(1.800, -23.800, .7, fill, .3)


def oak_plant(fill=GREEN):
    """A young oak with its roots, leaves of oak on both sides. 34 wide, 100 high."""
    out = tube([(0, 14), (1, -10), (-1, -40), (3, -64)], [4, 3.400, 3, 1.600], fill, .5)[0]
    for p in ([(0, 4), (-6, 8), (-12, 12), (-13, 24)], [(0, 6), (-3, 14), (-9, 22), (-8, 34)], [(0, 10), (1, 20), (-2, 30), (2, 38)], [(0, 6), (5, 14), (10, 20), (9, 32)], [(0, 4), (7, 7), (13, 10), (15, 20)]):
        out += tube(p, [3, 2, 1.300, .4], fill, .4)[0]
    leaf_ = "M0 0C2 -3 4 -4 6 -2.500C7 -5.500 10 -6 11.500 -3C13 -5.500 16 -5 17 -2C19 -3 21 -1.500 22 0C21 1.500 19 3 17 2C16 5 13 5.500 11.500 3C10 6 7 5.500 6 2.500C4 4 2 3 0 0z"
    for y, a in ((-64, -100), (-58, -160), (-54, -25), (-40, -165), (-36, -20), (-22, -160), (-18, -25), (-6, -150)):
        out += turned(path(leaf_, fill, width=.45) + path("M0 0H19", width=.35), a, 0, y)
    return out


def haystack(fill=GREEN, light=GOLD, top=SILVER):
    """A tall stack of corn, an ear on its top. 44 wide, 88 high."""
    out = piece(fill, [(-19, 0), (-23, -18), (-16, -42), (0, -56), (16, -42), (23, -18), (19, 0)], [(19, 0), (0, 3), (-19, 0)], width=.7)
    r = random.Random(2)
    for i in range(-6, 7):
        out += strokes([(i * 3, 1 - abs(i) * .2), (i * 3.500, -18), (i * 2.400, -42 + abs(i) * .7), (i * .5, -54)], width=.6)
        if i % 2:
            out += path("".join(f"M{f(i * 3.300)} {f(y)}v{f(-r.uniform(3, 5))}" for y in range(-4 - (i % 4), -40, -9)), line=light, width=1.300)
    out += "".join(turned(blade(17, 3, fill), a, 0, -55) for a in (-155, -25, 170, 10))
    return out + group(ear(top, 2, 10, None, 5), 0, -56)


def knot_of_rope():
    """A cord tied in a loose knot, with a tassel. 30 wide, 30 high."""
    out = cord([(14, -13), (6, -12), (-4, -14), (-12, -10), (-14, -2), (-8, 3), (0, 0), (2, -7), (-4, -10), (-10, -5), (-11, 4), (-11, 13)], 2.200, "#e0b030") + cord([(-13, -6), (-6, -4), (4, 1), (8, -5)], 2.200, "#e0b030")
    return out + path("M-13 12H-9L-8 19H-14z", GOLD, width=.5) + path("M13 -15V-11L18 -10V-16z", GOLD, width=.5)


def dunes(top=78, fill=GOLD):
    out = path(f"M-4 {top + 4}C10 {top - 4} 20 {top - 2} 30 {top + 4}C40 {top - 1} 56 {top - 2} 66 {top + 3}C78 {top - 6} 92 {top - 4} 104 {top + 2}V122H-4z", fill, width=.6)
    return out + strokes([(0, top + 12), (12, top + 8), (28, top + 18)], [(20, top + 10), (36, top + 6), (56, top + 18)], [(46, top + 9), (62, top + 7), (80, top + 14)], [(66, top + 12), (82, top + 4), (100, top + 10)], [(8, top + 24), (26, top + 17), (46, top + 26)], [(40, top + 24), (58, top + 18), (78, top + 24)], [(64, top + 20), (84, top + 14), (98, top + 20)], [(24, top + 34), (48, top + 27), (72, top + 34)], width=.45)


def dog(fill=BLACK):
    """A hound that lies and looks to the left, one paw over the other. 44 wide, 22 high."""
    line = "#9aa0ab"
    out = piece(fill, [(-14, -12), (-6, -14), (4, -13), (14, -11), (20, -6), (21, -1)], [(21, -1), (12, 1), (0, 1), (-10, .5), (-20, 1), (-23, -.5), (-19, -3), (-13, -3.500)], [(-13, -3.500), (-14, -12)], width=.3)
    out += piece(fill, [(-10, -13), (-11, -19), (-14, -22), (-18, -21), (-22, -17), (-23, -15), (-19, -14), (-15, -12)], [(-15, -12), (-15, -5), (-8, -3), (-10, -13)], width=.3) + piece(fill, [(18, -3), (24, 0), (28, -1)], [(28, -1), (24, 2), (16, 1), (18, -3)], width=.3)
    return out + strokes([(-13, -21), (-10, -17), (-11, -13), (-13.500, -17)], [(-21, -15.500), (-18, -16)], [(8, -11), (6, -5), (12, -1)], [(-18, -2.500), (-10, -2.500), (-5, -1.500)], [(-4, -12), (-3, -7)], line=line, width=.5) + circle(-18, -18.600, .5, line, 0)


def bear(fill=BLACK, claw=RED):
    """It stands up and looks to the left. 50 wide, 88 high."""
    line = "#8a9099"
    leg = lambda p, w: tube(p, w, fill, .3)[0]
    claws = lambda x, y, a: turned("".join(path(f"M{i * 1.800} 0q1 2.500 -.8 4q-1.600 -1.500 -.8 -4z", claw, width=.3) for i in (-1.500, -.5, .5, 1.500)), a, x, y)
    out = claws(-19, -39, 60) + claws(-20, -1.500, 50) + claws(11, 1.500, 40) + claws(-12, -49, 70)
    out += leg([(10, -30), (16, -20), (12, -10), (14, -3), (8, 0)], [18, 16, 10, 9, 6]) + leg([(0, -28), (-8, -20), (-9, -12), (-12, -5), (-18, -4)], [17, 14, 10, 9, 6]) + leg([(-2, -54), (-8, -46), (-15, -42), (-19, -40)], [12, 10, 8, 6])
    out += piece(fill, [(-6, -72), (-4, -60), (-8, -50), (-6, -38), (-4, -24), (8, -18), (18, -24), (20, -40), (17, -58), (10, -70)], [(10, -70), (-6, -72)], width=.3)
    out += piece(fill, [(-8, -64), (-12, -70), (-21, -73)], [(-21, -73), (-23, -76), (-20, -79)], [(-20, -79), (-14, -81), (-11, -85), (-8, -87)], [(-8, -87), (-5, -90), (-2, -87)], [(-2, -87), (3, -88), (4, -84), (3, -82), (10, -72), (8, -62)], [(8, -62), (-8, -64)], width=.3)
    out += path("M-21 -73.500L-14 -73L-17 -70.500z", claw, width=.3) + path("M-20 -73.600l.8 1.600l.8 -1.600M-17.500 -73.300l.8 1.400l.8 -1.400", WHITE, width=.2) + circle(-12, -80, .8, WHITE, .2) + strokes([(-7, -84), (-4, -86), (-3, -83)], [(-8, -76), (-4, -70), (-3, -64)], [(0, -78), (4, -70)], [(6, -60), (10, -48), (8, -34)], [(-2, -56), (2, -46), (0, -34)], [(12, -50), (14, -38)], [(4, -26), (10, -20)], [(-6, -24), (-2, -16)], [(-6, -48), (-10, -44)], line=line, width=.6)
    r = random.Random(3)  # rough hair along the back
    return out + path("".join(f"M{f(x)} {f(y)}l{f(3)} {f(1.500)}l-3 2z" for x, y in ((8, -78), (10.500, -73), (13, -68), (15, -63), (17, -57), (18.500, -51), (19.500, -45), (20, -39), (20, -33), (19, -27), (17, -21))), fill, width=.2)


def heart_of_filigree(fill=BLUE, wire=GOLD):
    """The heart of Viana, whose point turns aside. 40 wide, 48 high."""
    shape = [[(0, -13), (-4, -18), (-11, -18), (-18, -12), (-19, -3), (-14, 6), (-6, 12), (-2, 19), (-8, 27)], [(-8, 27), (2, 24), (8, 17), (13, 9), (18, 3), (19.500, -6), (17, -14), (10, -18), (4, -18), (0, -13)]]
    out = piece(fill, *shape, width=2.200) + re.sub(r'stroke="[^"]*" stroke-width="[^"]*"', f'stroke="{wire}" stroke-width="1.300"', piece("none", *shape))
    curls = ""
    for x, y, s, k in ((-10, -9, 1, 1.200), (10, -9, -1, 1.200), (-10, 2, -1, 1), (9, 2, 1, 1.100), (0, -4, 1, .9), (0, 8, -1, 1), (3, 17, 1, .75), (-15, -4, 1, .5), (15, -3, -1, .5)):
        curls += group(strokes([(0, 4), (4, 3), (4.500, -2), (1, -4.500), (-3, -3), (-3.500, .5), (-1, 2), (1, .8), (.6, -1)], line=wire, width=.8), x, y, k * s, k)
    top = "".join(circle(x, y, r, fill, .6) + circle(x, y, r, "none", .7, wire) for x, y, r in ((0, -21, 4), (-4.500, -25, 2.600), (4.500, -25, 2.600), (0, -28, 2.600)))
    return top + out + curls


def spouting(bowl=GOLD, water=SILVER):
    """A low bowl under a high broad fan of water. 88 wide, 42 high."""
    out = piece(water, [(-44, -2), (-42, -18), (-30, -30), (-22, -34)], [(-22, -34), (-14, -40), (-4, -36)], [(-4, -36), (0, -42), (6, -40), (8, -34)], [(8, -34), (18, -38), (28, -31)], [(28, -31), (40, -20), (44, -2)], [(44, -2), (0, -4), (-44, -2)], width=.6)
    out += path("".join(f"M{f(s * x)} -1L{f(s * (x - 1.500))} {f(-10 - (i % 3) * 3)}L{f(s * (x - 3))} -1z" for s in (-1, 1) for i, x in enumerate(range(20, 44, 4))), BLACK, width=0) + strokes(*[[(s * 3, -30), (s * a, -30), (s * b, -14)] for s in (-1, 1) for a, b in ((14, 24), (20, 34), (8, 17))], width=.5)
    out += "".join(turned(blade(14, 3, BLACK), a, 0, -14) for a in range(-165, 0, 30))
    return out + piece(bowl, [(-18, -16), (-14, -9), (-5, -6)], [(-5, -6), (-4, -2), (-9, 0)], [(-9, 0), (9, 0)], [(9, 0), (4, -2), (5, -6)], [(5, -6), (14, -9), (18, -16)], [(18, -16), (0, -14.500), (-18, -16)], width=.6) + path("M-19 -17.500H19V-15.500H-19z", bowl, width=.5) + strokes([(-12, -12), (0, -8.500), (12, -12)])


def old_dolphin(fill=BLACK, line=GOLD):
    """As a carver would make it: a beaked head low at the left, the body in a bow, the tail curled to both sides. 36 wide, 46 high."""
    body = [(-15, 11), (-6, 8), (4, 5), (9, -3), (5, -11), (-1, -18), (-1, -27)]
    curls = [[(s_ * 1 - 1, -25), (s_ * 5 - 1, -31), (s_ * 11 - 1, -31), (s_ * 13 - 1, -26), (s_ * 9 - 1, -24)] for s_ in (-1, 1)]
    beak = "M-14 6C-18 6 -20 10 -19 15C-17 13 -15 15 -13 15L-11 12L-16 11z"
    d = [(body, (8, 13, 15, 13, 9, 6, 5))] + [(c, (4.500, 5, 4.500, 3.500, 2)) for c in curls]
    out = "".join(tube(p, [w + 2 for w in ws], line, 0)[0] for p, ws in d) + path(beak, line, line, 1.800) + "".join(tube(p, ws, fill, 0)[0] for p, ws in d) + path(beak, fill, width=.2)
    return out + strokes([(-10, 6), (-8, 3), (-5, 4), (-7, 7), (-10, 6)], [(-4, 9), (2, 10), (12, 5)], [(-1, 7), (5, 7), (13, 1)], [(2, 4), (8, 4), (14, -3)], [(1, -12), (4, -14)], line=line, width=.8) + circle(-7.500, 5, .9, line, 0) + path("M7 -12l3 -3.500M9.500 -9l3.500 -3M11.500 -6l4 -2.500", line=line, width=1)


def rosary_anchor():
    """An anchor whose stem is a knotty cross, with a rosary that hangs from its ring. 76 wide, 88 high."""
    out = piece(SILVER, [(0, 45), (-10, 40), (-22, 34), (-31, 21)], [(-31, 21), (-35, 23), (-39, 5)], [(-39, 5), (-26, 18), (-28.500, 20)], [(-28.500, 20), (-18, 30), (-4, 31)], [(-4, 31), (4, 31)], [(4, 31), (18, 30), (28.500, 20)], [(28.500, 20), (26, 18), (39, 5)], [(39, 5), (35, 23), (31, 21)], [(31, 21), (22, 34), (10, 40), (0, 45)], width=.8)
    out += path("M-2 27V-40H2V-24H9L7 -28H14V-24.500H11V-21H14V-17H7L9 -20H2V-6L5.500 -9V-3L2 -1V8L5 6V11L2 13V27z", GOLD, width=.7) + path("M-2 -24H-9L-7 -28H-14V-24.500H-11V-21H-14V-17H-7L-9 -20H-2zM-2 -8L-5.500 -10V-5L-2 -3zM-2 4L-5 2V7L-2 9zM-2 15L-5 14V19L-2 20z", GOLD, width=.6) + path("M-5 27H5V30H-5z", GOLD, width=.6)
    for s in (-1, 1):
        q = fig.soft([(s * 4, -45), (s * 13, -42), (s * 18, -30), (s * 20, -12), (s * 21, 6), (s * 21, 24)], 6)
        out += path(spline_(q), line=BLACK, width=1.800) + path(spline_(q), line=GOLD, width=.9)
        far, last = 0, q[0]
        for p in q[1:]:
            far += math.dist(p, last)
            last = p
            if far > 6.600:
                far = 0
                out += circle(*p, 3, GOLD, .6)
        out += path(f"M{s * 21} 25C{s * 20} 34 {s * 22} 42 {s * 16} 40C{s * 10} 36 {s * 8} 22 {s * 12} 20C{s * 17} 20 {s * 14} 32 {s * 6} 34", line=BLACK, width=1.900) + path(f"M{s * 21} 25C{s * 20} 34 {s * 22} 42 {s * 16} 40C{s * 10} 36 {s * 8} 22 {s * 12} 20C{s * 17} 20 {s * 14} 32 {s * 6} 34", line=GOLD, width=1)
    return out + circle(0, -45, 6, "none", 3.400) + circle(0, -45, 6, "none", 2.300, GOLD)


def spline_(points):
    from scrolls import spline
    return spline(points)


def crosier(fill=GOLD):
    """The staff of an abbot. 18 wide, 84 high."""
    out = path("M-1.700 0V-60H1.700V0zM-3 -60H3V-63H-3zM-2.500 0H2.500V3H-2.500z", fill, width=.6)
    curl = [(0, -63), (-6, -68), (-8, -76), (-2, -83), (6, -81), (8, -74), (4, -69), (0, -71)]
    out += "".join(circle(*p, 1.600, fill, .5) for p in fig.soft(curl, 3)[2:-6:2]) + tube(curl, [2.500, 3, 3.200, 3.200, 3, 2.600, 2, 1.200], fill, .6)[0]
    return out + path("M0 -79V-72M-3 -76H3", line=BLACK, width=2) + path("M0 -79V-72M-3 -76H3", line=fill, width=1.100)


def propeller():
    """Of an aeroplane, in front of a wind sock on its pole. 92 wide, 32 high."""
    sock = path("M-34 -11L6 -5L32 9C34 11 32 14 29 13L4 5L-32 3C-36 2 -38 -10 -34 -11z", SILVER, width=.6) + f'<ellipse cx="-33.500" cy="-4" rx="5" ry="7.200" fill="{SILVER}" stroke="{BLACK}" stroke-width=".7"/>' + path("M-33.500 -11V3M-38 -4H-29M-37 -9L-30 1", width=.6) + path("M-44.500 -8V16H-42.500V-8z", GOLD, width=.4) + circle(-43.500, -9, 3, GOLD, .6) + path("M-41 -9L-36 -9", line=GOLD, width=1)
    blade_ = piece(GOLD, [(1, -3), (12, -9), (28, -13), (37, -12), (38, -9)], [(38, -9), (32, -4), (16, 0), (2, 3)], [(2, 3), (1, -3)], width=.6)
    return sock + group(blade_ + turned(blade_, 180) + path("M-7 -4C-3 -7 3 -7 6 -4C8 0 6 4 3 5C-3 7 -8 4 -8 1z", RED, width=.5) + circle(0, 0, 4.500, GOLD, .7) + circle(0, 0, 2.500, BLACK, .3) + circle(0, 0, 1.200, GOLD, 0), 6, 0)


def cog(fill=GOLD, n=12, r=12):
    d = "M" + "L".join(f"{f((r if i % 4 in (0, 1) else r * .82) * math.sin(math.tau * (i + .5) / (4 * n)))} {f(-(r if i % 4 in (0, 1) else r * .82) * math.cos(math.tau * (i + .5) / (4 * n)))}" for i in range(4 * n)) + "z"
    k = r * .38
    return f'<path d="{d}M{f(k)} 0A{f(k)} {f(k)} 0 1 0 {f(-k)} 0A{f(k)} {f(k)} 0 1 0 {f(k)} 0z" fill="{fill}" stroke="{BLACK}" stroke-width=".6" fill-rule="evenodd"/>' + circle(0, 0, r * .58, "none", .5)


def cross_of_malta_big(fill=SILVER):
    """Its arms reach far. 100 wide."""
    return group(cross_of_malta(fill), 0, 0, 1)


def vine(points, fruit=PURPLE, leaf=GREEN, stem=None, bunches=(.35, .7), size=1.0, step=9, high=16):
    """A vine along a line of points: leaves on both sides, tendrils, and a few bunches."""
    q = fig.soft(points, 6)
    out = path(spline_(q), line=BLACK, width=2 * size) + path(spline_(q), line=stem or leaf, width=1.200 * size)
    total, far, last, side = sum(math.dist(a, b) for a, b in zip(q, q[1:])), 0, q[0], 1
    gone, due = 0, sorted(bunches)
    for i, p in enumerate(q[1:], 1):
        gone += math.dist(p, last)
        a = math.degrees(math.atan2(p[1] - last[1], p[0] - last[0]))
        last = p
        if gone - far > step * size:
            far, side = gone, -side
            t = math.radians(a + side * 90)
            out += group(turned(vine_leaf(leaf), a + side * 90 + 90 - side * 25), p[0] + 1.500 * math.cos(t), p[1] + 1.500 * math.sin(t), size * .88)
        if due and gone / total > due[0]:
            due.pop(0)
            out += group(bunch(fruit, leaf, 0, stem or leaf, False), p[0] - side * 3 * size, p[1] + 5 * size, high / 26 * size)
    return out


def mallet(fill=BLACK, light=GOLD):
    """A tanner's: a thick head seen a little from its end, and a handle that widens below. 26 wide, 38 high."""
    out = path("M-9 -34H8V-24H-9C-11.500 -25 -11.500 -33 -9 -34z", fill, width=.4) + f'<ellipse cx="9" cy="-29" rx="4" ry="5" fill="{fill}" stroke="{light}" stroke-width=".7"/>' + circle(9, -29, 2, "none", .6, light) + path("M-8.500 -31.500H4", line=light, width=.6)
    return out + path("M-1.700 -24H1.700L2 -14C3.500 -8 3.500 -3 1.500 3H-1.500C-3.500 -3 -3.500 -8 -2 -14z", fill, light, .6)


def bugle(fill=RED, lining=BLACK):
    """A thin horn of one round turn, its bell low at the left. 30 wide, 24 high."""
    ring_ = lambda w, c: path("M-11 7C-3 5 -3 -3 -1 -7C1 -12 9 -13 12 -8C15 -2 11 5 5 4C0 3 0 -3 3 -7L11 -13", line=c, width=w)
    return ring_(3.600, BLACK) + ring_(2.600, fill) + piece(fill, [(-15, 1), (-9, 2), (-4, 1)], [(-4, 1), (-5, 7), (-11, 12)], [(-11, 12), (-16, 8), (-15, 1)], width=.5) + f'<g transform="translate(-13 6.500) rotate(-30)"><ellipse rx="3.200" ry="6.200" fill="{lining}" stroke="{BLACK}" stroke-width=".4"/></g>'


def sheep(fill=GOLD, look=False):
    """It walks to the left, its wool in curls. 44 wide, 32 high."""
    line = ink(fill)
    leg = lambda x, bend: tube([(x, -12), (x + bend, -6), (x + bend * .4, -1)], [4, 2.400, 2], fill, .4)[0] + path(f"M{f(x + bend * .4 - 1.600)} 0l.4 -1.500h2.200l.4 1.500z", BLACK, width=.2)
    out = leg(-9, -1.500) + leg(14, 1.500) + piece(fill, [(-15, -22), (-8, -27), (4, -27), (14, -27), (20, -22), (19, -13), (12, -9), (0, -8.500), (-10, -9), (-16, -14), (-15, -22)], width=.6)
    out += tube([(18, -23), (22, -18), (21.500, -9)], [3, 4.500, 2], fill, .45)[0]
    r = random.Random(4)
    out += path("".join(f"M{f(x + r.uniform(-.8, .8))} {f(y)}q1.500 -2 3 0q.8 1.500 -.8 1.900" for i, y in enumerate((-23.500, -20, -16.500, -13)) for x in [-13 + 4.200 * j + 2 * (i % 2) for j in range(7)]), line=line, width=.5)
    out += leg(-12, .5) + leg(11, -1)
    out += piece(fill, [(-9, -26), (-13, -31), (-19, -31), (-24, -25), (-26, -21)], [(-26, -21), (-24, -18.500), (-20, -20)], [(-20, -20), (-17, -17), (-11, -18), (-9, -26)], width=.6)
    return out + path("M-17 -29C-13 -33 -8 -29 -10 -24C-13 -22 -15 -25 -13.500 -27", fill, width=.6) + circle(-20, -26, .8, BLACK, 0) + strokes([(-25.500, -20.800), (-23.500, -21)], line=line, width=.4)


def lizard(fill=GREEN):
    """It crawls to the left, its tail curled back below. 78 wide, 36 high."""
    def paw_(x, y, a):
        return "".join(turned(tube([(0, 0), (3, .6), (6, 0)], [1.400, 1, .4], fill, .3)[0], a + t, x, y) for t in (-40, -14, 12, 38))
    out = tube([(8, -4), (18, -8), (25, -13)], [6, 4, 3], fill, .4)[0] + paw_(25, -13, -20) + tube([(-16, 0), (-20, 6), (-24, 9)], [5, 4, 3], fill, .4)[0] + paw_(-24, 9, 170)
    out += tube([(-37, -8), (-32, -10), (-24, -8), (-12, -4), (4, -1), (18, -1), (29, 3), (34, 11), (28, 19), (12, 22), (-8, 22.500), (-27, 24)], [3, 8, 9, 11, 13, 10, 8, 5.500, 3.500, 2.200, 1.300, .4], fill, .6)[0]
    out += tube([(-8, 1), (-4, 8), (-11, 11)], [6, 4, 3], fill, .4)[0] + paw_(-11, 11, 160) + tube([(12, 2), (6, 8), (0, 13)], [7, 5, 3], fill, .4)[0] + paw_(0, 13, 150)
    return out + circle(-32, -11, 1.300, WHITE, .4) + circle(-32, -11, .6, BLACK, 0) + strokes([(-37, -7), (-31, -6.500), (-27, -7)], [(-24, -11), (-23, -5)], [(-14, -7), (0, -5), (14, -4), (28, 2)], [(-10, -2), (2, 2)], width=.5)


def barge(sail_fill=SILVER, flag=RED):
    """A flat boat of the Tejo: one leaning sail and a high mast. 60 wide, 86 high."""
    out = path("M2 0V-86", line=BLACK, width=3) + path("M2 0V-86", line=GOLD, width=2) + path("M2 -66L28 -4M4 -64L34 -30", line=BLACK, width=1.800) + path("M2 -66L28 -4", line=GOLD, width=.9)
    out += piece(sail_fill, [(20, -58), (4, -42), (-10, -28), (-20, -8)], [(-20, -8), (-10, -4), (4, -5)], [(4, -5), (12, -20), (16, -40), (20, -58)], width=.6) + strokes([(8, -44), (0, -26), (-2, -6)], [(14, -46), (10, -24), (3, -5)], [(-8, -28), (-10, -14), (-12, -6)], width=.4) + path("M2 -5V-86", line=GOLD, width=1.500)
    out += path("M2 -72C-3 -73 -4 -68 -11 -71L-8 -66.500C-4 -66 -2 -68 2 -67z", flag, width=.4)
    out += piece(BLACK, [(-25, -9), (-16, -5), (0, -3), (18, -5), (29, -10)], [(29, -10), (27, -2), (20, 4)], [(20, 4), (0, 6), (-18, 4)], [(-18, 4), (-23, -2), (-25, -9)], width=.5) + strokes([(-23, -4), (0, 1), (26, -5)], [(-20, 0), (0, 4), (23, 0)], line=GOLD, width=.7)
    return out + "".join(path(f"M{x} {y}l2.500 -4h3.500l-1 5z", GOLD, width=.3) for x, y in ((-14, -4), (-6, -3), (4, -3), (13, -4)))


def cask(fill=SILVER):
    return piece(fill, [(-6, -10), (0, -10.800), (6, -10)], [(6, -10), (7.600, -5), (7.600, 5), (6, 10)], [(6, 10), (0, 10.800), (-6, 10)], [(-6, 10), (-7.600, 5), (-7.600, -5), (-6, -10)], width=.6) + path("M-6.500 -7.500H6.500M-7.400 -3.500H7.400M-7.400 3.500H7.400M-6.500 7.500H6.500", line=BLACK, width=1.300) + path("M-2.500 -10V10M2.500 -10V10", width=.4)


def armillary(fill=GOLD):
    """The sphere of the kings. 26 wide."""
    rings = ""
    for w, c in ((2.600, BLACK), (1.700, fill)):
        rings += circle(0, 0, 11.600, "none", w, c) + "".join(path(f"M{f(-math.sqrt(134 - y * y))} {y}H{f(math.sqrt(134 - y * y))}", line=c, width=w) for y in (-6.500, 0, 6.500)) + f'<ellipse rx="4.500" ry="11.500" fill="none" stroke="{c}" stroke-width="{w * .8}"/>'
    return rings + path("M-10.500 -7.500L7.500 10.500L10.500 7.500L-7.500 -10.500z", fill, width=.6) + strokes([(-7, -7), (7, 7)], width=.4)


def muleta(sail=RED, boat=BLACK, trim=GOLD):
    """The fishing boat of the Tejo: a big slanting sail, and a small round one before the prow. 70 wide, 46 high."""
    out = path("M1 -4V-36M1 -34L-34 -20M1 -34L-26 -4M1 -34L24 -5M-14 -8L-34 -30M-17 -5L-35 -16M-20 -5L-36 -9", line=BLACK, width=.8) + path("M1 -4V-35", line=BLACK, width=2)
    out += piece(sail, [(-10, -8), (6, -24), (20, -38), (36, -48)], [(36, -48), (30, -36), (31, -18), (28, -7)], [(28, -7), (10, -7), (-10, -8)], width=.6) + strokes([(12, -29), (16, -18), (15, -8)], [(24, -40), (24, -22), (22, -8)], width=.4) + path("M-13 -5L37 -49", line=BLACK, width=1.100)
    out += piece(sail, [(-28, -35), (-34, -28), (-33, -18), (-22, -10), (-12, -8)], [(-12, -8), (-20, -13), (-27, -20), (-28, -35)], width=.6) + piece(sail, [(-35, -20), (-33, -11), (-24, -7), (-15, -6)], [(-15, -6), (-24, -12), (-35, -20)], width=.5)
    out += piece(boat, [(-23, -9), (-12, -4), (6, -4), (20, -5), (33, -9)], [(33, -9), (31, 0), (27, 4)], [(27, 4), (4, 5), (-16, 4)], [(-16, 4), (-21, -1), (-23, -9)], width=.5) + strokes([(-20, -3), (4, 0), (31, -3)], [(-18, 1), (4, 3), (29, 1)], line=trim, width=.6)
    return out


def rudder(fill=BLACK, iron=GOLD):
    """With its long tiller to the right. 34 wide, 62 high."""
    out = path("M-4 -46L22 -58", line=BLACK, width=2) + f'<g transform="translate(24 -59) rotate(-25)"><ellipse rx="4" ry="2" fill="{BLACK}"/></g>'
    out += path("M-5 -52H4V-14C10 -10 13 -6 12 2C11 8 6 10 0 10H-5z", fill, width=.5)
    return out + "".join(path(f"M-6 {y}H{w}V{y + 4}H-6z", iron, width=.6) + circle(-3.500, y + 2, .6, BLACK, 0) for y, w in ((-52, 5), (-34, 5), (3, 11)))


def fallen(cloth_=SILVER):
    """A Moor who lies on the ground, his head to the right, his sword before him. 74 wide, 20 high."""
    out = piece(cloth_, [(-36, 1), (-30, -4), (-20, -6), (-6, -9), (10, -10), (20, -8)], [(20, -8), (22, 0), (18, 4)], [(18, 4), (0, 6), (-16, 5), (-26, 6)], [(-26, 6), (-28, 3), (-36, 1)], width=.6) + strokes([(-26, -2), (-10, -3), (6, -3)], [(-20, 3), (-4, 1), (12, 2)], [(4, -9), (6, -2), (3, 5)], width=.45)
    out += piece(cloth_, [(12, 0), (22, 5), (30, 9)], [(30, 9), (28, 13), (18, 10), (8, 5)], [(8, 5), (12, 0)], width=.5) + circle(31, 11, 2, SKIN, .4) + turned(piece(SILVER, [(0, -1), (8, -4), (16, -8)], [(16, -8), (11, 1), (2, 2), (0, -1)], width=.5), 18, 32, 11) + path("M31 8l2 6", width=1)
    out += piece(cloth_, [(20, -6), (28, -4), (34, -1)], [(34, -1), (32, 2), (24, 0), (18, -1)], [(18, -1), (20, -6)], width=.5) + circle(34, .600, 1.600, SKIN, .4)
    return out + circle(24, -6, 4.300, SKIN, .5) + piece(BLACK, [(24, -4), (28, -5), (27, -.5), (23, -1.500)], [(23, -1.500), (24, -4)], width=.2) + piece(cloth_, [(18, -8), (20, -13), (26, -13), (29, -9), (25, -8), (18, -5)], [(18, -5), (18, -8)], width=.5)


def axe(fill=GOLD):
    """Its edge at the left. 12 wide, 56 high."""
    return path("M-1.600 26C-2.500 28 -2 30 0 30C2.500 30 2.800 27 1.600 25V-26H-1.600z", fill, width=.6) + piece(fill, [(3, -25), (3, -16)], [(3, -16), (-4, -15.500), (-11, -10)], [(-11, -10), (-10, -20), (-11, -29)], [(-11, -29), (-4, -25.500), (3, -25)], width=.6)


def sickle(blade_=SILVER):
    """A big half moon with a white grip that points down to the right. 40 wide, 84 high."""
    return piece(blade_, [(-4, -84), (-16, -64), (-18, -40), (-8, -20), (8, -14), (20, -16)], [(20, -16), (18, -20), (8, -20)], [(8, -20), (-6, -28), (-12, -44), (-10, -64), (-4, -84)], width=.7) + turned(path("M-2.300 0H2.300L3.200 17C3.200 20 -3.200 20 -3.200 17z", blade_, width=.7) + path("M-2.500 3H2.500", width=.5), -42, 19, -17)


def galleon():
    """Big round sails, a high carved stern, a lantern, an anchor on the bow. 84 wide, 62 high."""
    out = path("M-26 -10L-34 -46M-4 -8L-8 -58M22 -14L18 -50M-24 -12L-40 -24", line=BLACK, width=1.600)
    out += "".join(path(f"M-7 -52L{x} -10", line=BLACK, width=.6) for x in (-12, -4, 4, 12)) + path("M18 -46L10 -12M18 -46L26 -14", line=BLACK, width=.6)
    out += piece(SILVER, [(-8, -58), (4, -55), (14, -59), (26, -55)], [(26, -55), (14, -53), (4, -51), (-8, -54)], [(-8, -54), (-8, -58)], width=.4) + path("M-34 -46h8l-2 2l2 2h-7z", SILVER, width=.4)
    out += piece(SILVER, [(-20, -56), (-6, -53), (8, -54)], [(8, -54), (3, -46), (6, -36)], [(6, -36), (-8, -36), (-22, -41)], [(-22, -41), (-17, -48), (-20, -56)], width=.6)
    out += piece(SILVER, [(-34, -39), (-24, -42), (-14, -36)], [(-14, -36), (-22, -26), (-20, -12)], [(-20, -12), (-32, -12), (-40, -20)], [(-40, -20), (-41, -31), (-34, -39)], width=.6)
    out += piece(SILVER, [(-22, -37), (-8, -33), (10, -33)], [(10, -33), (2, -22), (6, -9)], [(6, -9), (-8, -9), (-24, -15)], [(-24, -15), (-16, -26), (-22, -37)], width=.7)
    out += piece(SILVER, [(30, -48), (26, -38), (30, -26), (16, -18)], [(16, -18), (24, -30), (20, -40), (30, -48)], width=.5)
    out += "".join(turned(quinas_of_old(1, True), 14, 0, 0) for _ in range(0))
    out += piece(BLACK, [(-36, -14), (-28, -8), (-14, -5), (8, -4), (20, -9), (26, -16), (36, -20)], [(36, -20), (34, -6), (28, 5)], [(28, 5), (0, 7), (-28, 5)], [(-28, 5), (-34, -2), (-36, -14)], width=.4)
    out += strokes([(-34, -9), (-20, -1), (6, 0), (32, -7)], [(-33, -5), (-18, 3), (6, 4), (30, -1)], [(20, -8), (35, -16)], [(24, -13), (35.500, -18.500)], line=GOLD, width=.8) + "".join(path(f"M{x} {y}h2v2h-2z", GOLD, width=0) for x, y in ((-12, .600), (-4, 1), (4, 1), (12, 0), (20, -2), (24, -5), (28, -11), (32, -13)))
    return out + path("M35 -20V-25M33 -25H37L38 -30H32z", SILVER, width=.5) + turned(group(anchor(GOLD), 0, 0, .28), -12, -27, 2)


def stag(fill=GOLD, horn=SILVER, held=""):
    """It walks to the left and looks at us, one leg raised; between its horns there is room. 70 wide, 98 high."""
    leg = lambda pts: tube(pts, [9, 6, 4, 3.400], fill, .5)[0] + path(f"M{f(pts[-1][0] - 2.200)} {f(pts[-1][1] + 2.500)}l.8 -4h3l1 4z", horn, width=.4)
    out = leg([(28, -32), (22, -22), (30, -13), (26, -1)]) + leg([(-12, -30), (-22, -32), (-24, -22), (-19, -14)])
    out += tube([(29, -44), (33, -48), (31, -53)], [4, 4, 2], fill, .5)[0]
    out += piece(fill, [(-18, -56), (-10, -48), (4, -46), (20, -48), (30, -44)], [(30, -44), (33, -34), (28, -28)], [(28, -28), (14, -29), (0, -25), (-10, -24)], [(-10, -24), (-18, -34), (-22, -46), (-18, -56)], width=.6)
    out += leg([(27, -34), (28, -22), (36, -13), (34, -1)]) + leg([(-10, -30), (-10, -18), (-11, -8), (-11, -1)])
    out += piece(fill, [(-14, -62), (-10, -50), (-8, -42)], [(-8, -42), (-16, -38), (-22, -44)], [(-22, -44), (-24, -54), (-22, -62)], [(-22, -62), (-14, -62)], width=0) + strokes([(-13, -60), (-10, -50), (-4, -45)], [(-23.500, -58), (-23, -48), (-20, -40)], width=.6)
    for s in (-1, 1):
        for p, w in (([(s * 3, -66), (s * 9, -70), (s * 12, -80), (s * 10, -94)], [3, 2.600, 2.200, .6]), ([(s * 11, -76), (s * 17, -82), (s * 18, -90)], [2.200, 1.600, .5]), ([(s * 9, -71), (s * 16, -72), (s * 20, -78)], [2, 1.500, .5])):
            out += tube([(x - 17, y) for x, y in p], w, horn, .45)[0]
        out += piece(fill, [(s * 4 - 17, -64), (s * 10 - 17, -67), (s * 15 - 17, -65)], [(s * 15 - 17, -65), (s * 10 - 17, -61), (s * 4 - 17, -61)], [(s * 4 - 17, -61), (s * 4 - 17, -64)], width=.5)
    out += piece(fill, [(-22.500, -66), (-17, -67.500), (-11.500, -66)], [(-11.500, -66), (-12, -58), (-14, -51)], [(-14, -51), (-17, -49), (-20, -51)], [(-20, -51), (-22, -58), (-22.500, -66)], width=.6)
    out += "".join(circle(-17 + s * 3, -60, .9, BLACK, 0) + strokes([(-17 + s * 1.500, -62), (-17 + s * 4.500, -61.500)], [(-17 + s * 1.600, -59), (-17 + s * 1.800, -53)], width=.5) for s in (-1, 1)) + path("M-19 -52.500H-15L-17 -50.500z", BLACK, width=.2)
    return out + group(held, -17, -80)


def boar():
    """Rough and black, with a white tusk, to the left. 48 wide, 28 high."""
    line = "#8a9099"
    leg = lambda p: tube(p, [5, 3, 2.200], BLACK, .3)[0]
    out = leg([(-10, -8), (-13, -4), (-12, 0)]) + leg([(15, -9), (18, -5), (18, 0)]) + piece(BLACK, [(-24, -8), (-20, -13), (-14, -20), (-6, -24), (6, -23), (15, -21), (19, -14)], [(19, -14), (17, -7), (8, -5), (-6, -5), (-12, -5)], [(-12, -5), (-18, -5), (-24, -5)], [(-24, -5), (-25, -6.500), (-24, -8)], width=.3)
    out += leg([(-6, -8), (-8, -4), (-6, 0)]) + leg([(11, -9), (13, -5), (12, 0)]) + path("M18 -18C22 -22 23 -18 21 -18M-14 -19L-13 -24L-10 -21z", BLACK, BLACK, .8)
    r = random.Random(1)
    out += path("".join(f"M{f(x)} {f(y)}l2 .9" for x, y in [(r.uniform(-14, 15), r.uniform(-20, -8)) for _ in range(34)]) + "M-12 -18C-9 -14 -10 -9 -12 -7", line=line, width=.45) + path("".join(f"M{x} {f(-23.300 + abs(x - 1) * .13)}l1.800 -2.200l.6 2.600z" for x in range(-9, 14, 2)), BLACK, width=0)
    return out + path("M-21 -6C-21.500 -8.500 -20.500 -10 -19 -10.500C-19.500 -9 -19.500 -7.500 -19 -6z", WHITE, width=.2) + circle(-16, -13.500, .8, WHITE, 0)


def acor(fill=TAWNY, line=None, held="", k=1.0):
    """The goshawk of the Azores in flight, seen from the front: long level wings, its head to the left, something in its claws. 88 wide, 34 high."""
    line = line or (BLACK if fill != BLACK else "#9aa0ab")
    wing = piece(fill, [(2, -5), (10, -10), (20, -11), (32, -13), (44, -14)], [(44, -14), (41, -11.500)], [(41, -11.500), (43, -10.500)], [(43, -10.500), (38, -8.500)], [(38, -8.500), (40, -7)], [(40, -7), (34, -5.500)], [(34, -5.500), (35.500, -3.500)], [(35.500, -3.500), (28, -3)], [(28, -3), (29, -.5)], [(29, -.5), (21, -.5)], [(21, -.5), (21, 2)], [(21, 2), (14, 1.500)], [(14, 1.500), (13, 4)], [(13, 4), (7, 3), (3, 6)], [(3, 6), (2, -5)], width=.6)
    wing += strokes([(6, -5), (18, -8), (40, -11.500)], [(8, -2), (20, -5), (38, -8.500)], [(12, -.5), (20, -2.500), (33, -5.500)], [(10, -8), (9, -4), (10, 1)], [(15, -9.500), (14, -5), (15.500, 0)], [(21, -10), (20, -6), (22, -1)], [(27, -11), (26.500, -8), (29, -4)], [(33, -12), (33, -9), (35, -6.500)], line=line, width=.5)
    tail = "".join(turned(piece(fill, [(-1.500, 0), (-2.400, 13), (0, 15)], [(0, 15), (2.400, 13), (1.500, 0)], [(1.500, 0), (-1.500, 0)], width=.45), a, 0, 5) for a in (34, -34, 22, -22, 11, -11, 0))
    body = piece(fill, [(-4.500, -7), (-6, 0), (-4, 7), (0, 10)], [(0, 10), (4, 7), (6, 0), (4.500, -7)], [(4.500, -7), (0, -9), (-4.500, -7)], width=.5) + strokes([(-3, -3), (-1.500, -1), (0, -3), (1.500, -1), (3, -3)], [(-3.500, 1), (-1.700, 3), (0, 1), (1.700, 3), (3.500, 1)], line=line, width=.45)
    head = piece(fill, [(1, -5), (3, -9), (0, -13), (-4.500, -13), (-7, -10)], [(-7, -10), (-5.500, -8.500), (-5, -5)], [(-5, -5), (1, -5)], width=.5) + path("M-6.500 -11.500C-9.500 -11 -10 -9 -9.300 -7.500C-8.500 -9 -7 -9 -6 -8.500z", GOLD, width=.35) + circle(-4, -10.800, .8, GOLD, .3) + circle(-4, -10.800, .35, BLACK, 0)
    legs = "".join(tube([(s * 2.500, 6), (s * 3.500, 10)], [4, 2.500], fill, .4)[0] for s in (-1, 1))
    claws = "".join(path(f"M{s * 3.500 + i * 1.700 - .5} 10l-.4 4l1.600 -3.500z", GOLD if fill == BLACK else BLACK, width=.25) for s in (-1, 1) for i in (-1, 0, 1))
    out = wing + flipped(wing) + tail + body + head
    return out.replace(f'stroke="{BLACK}"', f'stroke="{line}"') + legs + group(held, 0, 17.500) + claws


def leopard(fill=RED, k=1, held=""):
    """It walks to the left and looks at us, the tail over its back; one paw is raised. 62 wide, 34 high."""
    line = ink(fill)
    leg = lambda p, w=(8, 6, 5, 5): tube(p, w, fill, .5)[0] + strokes([(p[-1][0] - 2.500, p[-1][1]), (p[-1][0] - 1.500, p[-1][1] + 2)], [(p[-1][0], p[-1][1]), (p[-1][0] + .5, p[-1][1] + 2)], line=line, width=.4)
    out = tube([(22, -16), (28, -20), (26, -27), (16, -27), (12, -31), (20, -34), (28, -32)], [3, 3, 2.800, 2.600, 2.600, 3, 5], fill, .5)[0]
    out += leg([(-6, -11), (-3, -6), (-5, -2)]) + leg([(14, -12), (10, -7), (13, -2)])
    out += piece(fill, [(-18, -20), (-8, -21), (4, -19), (14, -21), (23, -18), (25, -11)], [(25, -11), (20, -7), (10, -9), (0, -8), (-10, -6), (-18, -10)], [(-18, -10), (-20, -15), (-18, -20)], width=.6)
    out += leg([(20, -12), (24, -8), (21, -2)]) + leg([(-15, -12), (-22, -8), (-28, -10)] if not held else [(-15, -13), (-23, -13), (-28, -18)])
    if fill == RED:
        out += path("".join(turned("M0 -9L2.600 -13L3.600 -8z", 0) if False else f"M{f(-20 + 9 * math.sin(math.radians(a - 9)))} {f(-19 - 9 * math.cos(math.radians(a - 9)))}L{f(-20 + 13 * math.sin(math.radians(a)))} {f(-19 - 13 * math.cos(math.radians(a)))}L{f(-20 + 9 * math.sin(math.radians(a + 9)))} {f(-19 - 9 * math.cos(math.radians(a + 9)))}z" for a in range(0, 360, 24)), fill, line, .4) + circle(-20, -19, 9.500, fill, .4, line)
    out += "".join(circle(-20 + s * 5.500, -25.500, 2.400, fill, .5, line if fill == RED else BLACK) for s in (-1, 1)) + piece(fill, [(-26.500, -22), (-20, -27), (-13.500, -22)], [(-13.500, -22), (-15, -15), (-20, -11.500), (-25, -15), (-26.500, -22)], width=.5)
    out += "".join(circle(-20 + s * 2.800, -20.500, .9, WHITE, .3) + circle(-20 + s * 2.800, -20.500, .4, BLACK, 0) for s in (-1, 1)) + path("M-21.500 -17.500H-18.500L-20 -15.800z", BLACK, width=0) + strokes([(-20, -16), (-20, -14.500), (-22.500, -14)], [(-20, -14.500), (-17.500, -14)], line=line, width=.45)
    return out + strokes([(-10, -18), (-8, -13), (-10, -8)], [(14, -18), (12, -13), (15, -9)], line=line, width=.45) + held


def hook(fill=RED):
    """For fish: its shank up, the point at the left with a barb. 12 wide, 19 high."""
    return path("M3 -9.500H6V3C6 8 3 9.500 0 9.500C-4 9.500 -6 6.500 -6 0L-1.500 3L-3.500 3.500C-3 6 -1.500 7 0 7C2 7 3 5.500 3 3z", fill, width=.5)


def shad(fill=BLUE):
    """A big scaly fish to the left. 60 wide, 20 high."""
    line = "#7f93d8" if fill == BLUE else BLACK
    out = piece(fill, [(20, -2), (26, -8), (31, -10)], [(31, -10), (27, 0), (30, 8)], [(30, 8), (24, 4), (20, 2)], width=.5) + piece(fill, [(-2, -8), (4, -11), (8, -7)], [(8, -7), (-2, -8)], width=.4) + piece(fill, [(-6, 7), (-2, 11), (2, 7)], [(2, 7), (-6, 7)], width=.4) + piece(fill, [(10, 5), (15, 9), (16, 4)], [(16, 4), (10, 5)], width=.4)
    out += piece(fill, [(-30, 1), (-24, -5), (-12, -8.500), (4, -8), (16, -4), (23, -2)], [(23, -2), (23, 2.500)], [(23, 2.500), (12, 6), (-4, 8), (-18, 7), (-27, 4)], [(-27, 4), (-30, 1)], width=.6)
    out += strokes([(-17, -7), (-14, 0), (-17, 6.500)], [(-29, 2.500), (-25, 2)], [(-13, 0), (4, .5), (20, 0)], line=line, width=.5) + "".join(strokes([(x, -5.500 + abs(x) * .08), (x + 1.500, -3.500), (x, -1.500)], [(x, 1.500), (x + 1.500, 3.500), (x, 5 - abs(x) * .1)], line=line, width=.4) for x in range(-10, 18, 4))
    return out + circle(-23, -1.500, 1.500, WHITE, .4) + circle(-23, -1.500, .7, BLACK, 0)


def crossbow(fill=RED):
    """Its bow above, its stock down. 34 wide, 40 high."""
    out = strokes([(-16, -9), (0, -4), (16, -9)], width=.6) + piece(fill, [(-17, -9), (-10, -15), (0, -18), (10, -15), (17, -9)], [(17, -9), (9, -12), (0, -14.500), (-9, -12), (-17, -9)], width=.5)
    out += piece(fill, [(-2.600, -19), (2.600, -19)], [(2.600, -19), (3, -4), (2, 12), (1.500, 20)], [(1.500, 20), (-1.500, 20)], [(-1.500, 20), (-2, 12), (-3, -4), (-2.600, -19)], width=.5)
    return out + circle(0, -19.500, 2.600, fill, .5) + circle(0, -19.500, 1.100, BLACK, 0) + path("M3 0C7 1 4 8 6 12", line=BLACK, width=1.800) + path("M3 0C7 1 4 8 6 12", line=fill, width=1.100) + strokes([(-2, -2), (2, -2)], [(-1.700, 6), (1.700, 6)], width=.5)


def rabelo():
    """The boat of the Douro, loaded with casks: its long oar, one square sail. 84 wide, 62 high."""
    out = path("M-8 -6V-56", line=BLACK, width=2.200) + path("M-28 -54L14 -44M-8 -55L-22 -10M-8 -55L28 -14", line=BLACK, width=1.300)
    out += piece(SILVER, [(-28, -53), (-10, -49), (8, -45)], [(8, -45), (17, -30), (9, -13)], [(9, -13), (0, -12), (-10, -14)], [(-10, -14), (-9, -30), (-28, -53)], width=.7) + strokes([(-14, -48), (-2, -34), (-3, -15)], [(0, -46), (8, -30), (3, -14)], width=.4)
    out += path("M-42 6C-34 2 -36 -10 -24 -16", line=BLACK, width=2.200) + path("M-42 6C-34 2 -36 -10 -24 -16", line=GOLD, width=1.300)
    out += path("M-22 -14H-13V-3H-22zM-22 -10H-13M-22 -7H-13M-19 -14V-3M-16 -14V-3", BLACK, width=.6) + "".join(circle(x, y, 3.300, "#3a3a40", .7, "#9aa0ab") for x, y in ((-2, -4), (5, -4), (12, -4), (2, -9.500), (9, -9.500)))
    out += piece(BLACK, [(-34, -10), (-24, -3), (-8, 0), (14, 0), (30, -6), (42, -18)], [(42, -18), (36, -4), (26, 5)], [(26, 5), (0, 7), (-22, 4)], [(-22, 4), (-30, -2), (-34, -10)], width=.5)
    return out + piece(GOLD, [(-29, -4), (-14, 1), (6, 2.500), (28, -2)], [(28, -2), (24, 3), (0, 5), (-20, 2.500)], [(-20, 2.500), (-29, -4)], width=.4) + path("M-34 -10H-24V-4", line=GOLD, width=.8)


def scales(fill=GOLD):
    """A balance with two pans. 60 wide, 34 high."""
    out = path("M-20 0C-12 -5 -6 -3 0 -4C6 -3 12 -5 20 0L18 2C10 -1 6 0 0 0C-6 0 -10 -1 -18 2z", fill, width=.5) + path("M-1.200 -10H1.200V-3H-1.200z", fill, width=.4)
    for x in (-19, 19):
        out += path(f"M{x} 1L{x - 11} 23M{x} 1L{x + 11} 23M{x} 1V23", line=BLACK, width=1) + path(f"M{x} 1L{x - 11} 23M{x} 1L{x + 11} 23M{x} 1V23", line=fill, width=.5) + path(f"M{x - 13} 23H{x + 13}C{x + 11} 27 {x + 4} 28 {x} 28C{x - 4} 28 {x - 11} 27 {x - 13} 23z", fill, width=.6) + circle(x, 1, 1.600, fill, .5)
    return out


def seal():
    """A monk seal that stands on its tail and looks to the right, its hind flippers above its head... as the arms of Câmara de Lobos have it. 40 wide, 100 high."""
    fur = "#c3c7cd"
    out = piece(fur, [(-3, 36), (4, 40), (12, 46), (14, 54)], [(14, 54), (8, 50), (4, 50)], [(4, 50), (4, 54), (-2, 48)], [(-2, 48), (-6, 42), (-3, 36)], width=.5) + piece(fur, [(-6, 34), (4, 34), (16, 38), (20, 46)], [(20, 46), (12, 43), (6, 42)], [(6, 42), (-2, 40), (-6, 34)], width=.5)
    out += piece(fur, [(-12, -28), (-9, -34), (-2, -36), (4, -32), (6, -26)], [(6, -26), (2, -24), (0, -20), (4, -8), (7, 6), (4, 18), (-1, 28), (-1, 38)], [(-1, 38), (-8, 34), (-13, 20), (-16, 2), (-15, -16), (-12, -28)], width=.7)
    out += piece(fur, [(1, -6), (10, -8), (18, -2), (22, 10)], [(22, 10), (18, 6), (16, 12)], [(16, 12), (12, 6), (10, 12)], [(10, 12), (6, 4), (2, 4)], [(2, 4), (1, -6)], width=.6)
    r = random.Random(3)
    out += "".join(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r.uniform(.5, 1.100))}" ry="{f(r.uniform(.8, 1.700))}" fill="{BLACK}"/>' for x, y in [(r.uniform(-13, -2) + (y0 + 10) * .04, y0) for y0 in [r.uniform(-20, 26) for _ in range(38)]])
    return out + circle(-3, -29, 1.100, BLACK, 0) + strokes([(5, -26.500), (1, -25)], [(3, -28), (9, -31)], [(3, -27.500), (10, -28.500)], width=.45) + circle(5.500, -27.500, .9, BLACK, 0)


def sugar_loaf():
    """Gold, wound with purple, its foot purple. 16 wide, 26 high."""
    d = "M-8 12C-8 0 -6 -13 0 -13C6 -13 8 0 8 12C5 14 -5 14 -8 12z"
    out = path(d, GOLD, width=.6) + path("M-8 9.500C-4 11.500 4 11.500 8 9.500L8 12C5 14 -5 14 -8 12z", PURPLE, width=.4)
    return out + "".join(path(f"M{f(-a)} {y}C{f(-a * .3)} {y + 2.500} {f(a * .5)} {y + 3.500} {f(b)} {y + 2.500}L{f(b)} {y + 4.500}C{f(a * .5)} {y + 5.500} {f(-a * .3)} {y + 4.500} {f(-a)} {y + 1.500}z", PURPLE, width=.3) for y, a, b in ((-9, 4.200, 5.800), (-3.500, 6.300, 7), (2, 7.200, 7.700)))


def sugar_cane(leaf=GREEN, head=GOLD, stem=None, roots=False):
    """A cane with long bent leaves and a flower at its top. 44 wide, 84 high."""
    stem = stem or leaf
    out = path("M-1.300 42V-28H1.300V42z", stem, width=.5)
    for i, y in enumerate((30, 20, 10, 0, -9, -17)):
        s, w = (1 if i % 2 else -1), 21 - i * 1.500
        for t, dy in ((s, 0), (-s, 5)):
            out += piece(leaf, [(0, y + dy), (t * w * .4, y + dy - 11), (t * w * .8, y + dy - 11), (t * w, y + dy - 5)], [(t * w, y + dy - 5), (t * w * .75, y + dy - 7), (t * w * .4, y + dy - 6), (0, y + dy + 4)], [(0, y + dy + 4), (0, y + dy)], width=.45)
    out += piece(head, [(-3.500, -28), (-4.500, -35), (-2, -41), (0, -43)], [(0, -43), (2, -41), (4.500, -35), (3.500, -28)], [(3.500, -28), (-3.500, -28)], width=.5) + strokes([(-4, -34), (4, -34)], [(-3.700, -31), (3.700, -31)], [(-3, -38), (3, -38)], width=.4)
    if roots:
        out += "".join(tube([(0, 40), (s * 5, 42), (s * a, 46)], [2, 1.500, .5], stem, .4)[0] for s in (-1, 1) for a in (5, 11))
    return out


def hydrangea(fill=PURPLE, n=21, seed=2):
    """A ball of little flowers of four petals. 24 wide."""
    one = "".join(circle(x, y, 1.500, fill, .35) for x, y in ((-1.400, 0), (1.400, 0), (0, -1.400), (0, 1.400))) + circle(0, 0, .5, WHITE, .1)
    return circle(0, 0, 10.500, fill, .5) + "".join(group(one, x * 1.150, y * 1.150) for x, y in spots(19, 19, n, seed))


def dragon_tree(fill=GREEN):
    """Its thick stem parts in three, with tufts of swords. 76 wide, 70 high."""
    out = tube([(0, 0), (0, -14), (0, -30)], [13, 9, 10], fill, .6)[0] + "".join(tube([(0, -26), (s * 8, -34), (s * 18, -38), (s * 24, -42)], [8, 7, 6, 5], fill, .5)[0] for s in (-1, 1)) + tube([(0, -26), (0, -40), (0, -54)], [9, 7, 6], fill, .5)[0]
    out += "".join(tube([(s * 4, -3), (s * 9, 0), (s * a, 3)], [4, 3, 1], fill, .4)[0] for s in (-1, 1) for a in (8, 14)) + path("M-4 -24L4 -24L0 -30z", fill, width=0)
    tuft = "".join(turned(blade(17 if i % 2 else 14, 1.900, fill), a) for i, a in enumerate(range(-200, 30, 13)))
    return out + "".join(group(tuft, x, y, k) for x, y, k in ((-24, -43, .92), (24, -43, .92), (-12, -42, .6), (12, -42, .6), (0, -56, 1.050)))


def flames(n=5, seed=1, hot=RED):
    """A fire. 22 wide, 24 high."""
    out = piece(GOLD, [(-9, 0), (-11, -6), (-8, -12), (-9, -17)], [(-9, -17), (-5, -12)], [(-5, -12), (-3, -17), (-4, -23)], [(-4, -23), (1, -17), (1, -12)], [(1, -12), (4, -16), (4, -21)], [(4, -21), (8, -15), (7, -10)], [(7, -10), (10, -12), (10, -15)], [(10, -15), (12, -8), (9, 0)], [(9, 0), (0, 2), (-9, 0)], width=.5)
    return out + "".join(piece(hot, [(x, y), (x + b * 1.500, y - h * .5), (x + b, y - h)], [(x + b, y - h), (x + b * 1.500 + 2.500, y - h * .4), (x + 2.500, y)], [(x + 2.500, y), (x, y)], width=.35) for x, y, h, b in ((-8, -1, 9, -.6), (-4, -1, 14, .8), (0, -.5, 10, -.8), (4, -1, 13, 1), (7, -1.500, 7, .6)))


def whale(fill=BLACK, line=GOLD):
    """A sperm whale to the left, its tail up. 88 wide, 38 high."""
    def shape(w, c):
        return piece(fill, [(-44, 8), (-44, -6), (-38, -10), (-20, -11), (0, -10), (14, -6)], [(14, -6), (17, -9), (20, -5), (28, -4), (32, -10), (31, -18)], [(31, -18), (24, -21), (20, -26)], [(20, -26), (28, -26), (33, -22)], [(33, -22), (37, -26), (45, -28)], [(45, -28), (42, -20), (36, -16)], [(36, -16), (38, -4), (32, 5), (18, 9), (-4, 10), (-24, 9), (-40, 11)], [(-40, 11), (-42, 9.500), (-44, 8)], width=w).replace(f'stroke="{BLACK}"', f'stroke="{c}"')
    return shape(1.900, line) + strokes([(-41, 7.500), (-32, 6), (-26, 6.500)], [(-18, 9), (-12, 14), (-8, 9.500)], line=line, width=.9) + circle(-24, 1, .9, line, 0) + strokes([(-38, -11), (-38, -20), (-42, -26)], [(-38, -20), (-36, -25), (-33, -27)], [(-38, -20), (-39, -28)], line=BLACK, width=.7)


def volcano():
    """A black cone, smoke of gold and silver above it. 76 wide, 74 high."""
    out = path("M-38 0C-22 -6 -12 -18 -9 -36H9C12 -18 22 -6 38 0z", BLACK, width=.4) + path("M-5 -36C-8 -18 -16 -6 -22 -1M5 -36C8 -18 16 -6 22 -1M0 -36V-4", line="#e0e4ea", width=.7)
    r, puffs = random.Random(5), ""
    for x, y, w in ((0, -40, 6), (-8, -46, 7), (9, -47, 7), (-1, -50, 7), (-18, -52, 7), (19, -53, 7), (-9, -56, 7), (10, -57, 7), (-27, -57, 6), (28, -58, 6), (0, -59, 6), (-18, -60, 6), (21, -62, 6), (30, -64, 4.500), (-31, -62, 4.500)):
        c = SILVER if (x + int(y)) % 3 else GOLD
        puffs += circle(x, y, w, c, .5) + path(f"M{f(x - w * .5)} {y}a{f(w * .5)} {f(w * .5)} 0 1 1 {f(w * .6)} {f(w * .4)}", GOLD if c == SILVER else SILVER, width=.45)
    return out + puffs


def winged_arm(flesh=SKIN):
    """From the left, a wing at its shoulder; the fist is at 50, 0. 60 wide, 42 high."""
    out = tube([(8, 2), (20, 12), (28, 12), (40, 3), (47, 0)], [12, 11, 9, 7, 6], flesh, .6)[0]
    out += "".join(turned(feather(22 - i, 5, GOLD, BLACK), 112 - i * 3, 10 - i * .5, -14 + i * 5) for i in range(5)) if False else "".join(piece(GOLD, [(14 - i * 3, -16 + i * 4), (4 - i * 1.500, -10 + i * 5), (2, 6 + i * 4)], [(2, 6 + i * 4), (8 - i, 4 + i * 4), (15 - i * 3, -10 + i * 4)], [(15 - i * 3, -10 + i * 4), (14 - i * 3, -16 + i * 4)], width=.5) for i in range(4))
    return piece(GOLD, [(0, -26), (8, -24), (15, -16), (16, -6)], [(16, -6), (10, 4), (2, 16)], [(2, 16), (0, -26)], width=.6) + out + strokes([(0, -20), (8, -18), (13, -10)], [(0, -14), (7, -12), (11, -4)], width=.5) + piece(flesh, [(45, -5), (50, -6), (54, -4)], [(54, -4), (55, 3), (51, 5)], [(51, 5), (46, 4), (45, -5)], width=.5) + strokes([(48, -3), (54, -3)], [(48, -.5), (54.500, -.5)], [(48, 2), (54, 2)], width=.4)


def armed_arm(sleeve=SILVER, turn=0, flesh=None):
    """An arm in armour, bent, that holds a sword aslant to the right. 40 wide, 60 high."""
    out = turned(sword(SILVER, SILVER), 62, 0, -26)
    out += tube([(6, 14), (-6, 4), (-10, -4), (-6, -14), (-1, -23)], [12, 11, 10, 8, 6.500], sleeve, .6)[0] + circle(-9, -2, 4, sleeve, .6) + strokes([(0, 13), (6, 6)], [(-6, 8), (0, 2)], [(-12, -9), (-4, -7)], [(-9, -16), (-1, -13)], width=.5)
    return out + piece(flesh or sleeve, [(-5, -24), (-3, -29), (2, -30), (5, -26)], [(5, -26), (3, -22), (-2, -21), (-5, -24)], width=.5) + strokes([(-2, -28), (0, -24)], [(0, -29), (2, -25)], [(2, -29), (4, -25)], width=.4)
