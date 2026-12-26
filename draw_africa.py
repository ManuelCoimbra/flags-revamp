#!/usr/bin/env python3
"""Draw flags of regions of Africa after their descriptions. They are our own shapes. draw_regions.py writes them into regions/.

Liberia: nine counties got their flags from President Tubman on 29 November 1965, the others as they were made, until 2008. All are hoisted at the
president's office. Each has the flag of Liberia in the corner.
"""
import math
from pathlib import Path

import charges as c
from draw_flags import circle, f, group, letters, path, rect
from draw_lands import laurel, star
from horses import fused, limb

RED, BLUE, GREEN, WHITE, BROWN, INK = "#c8102e", "#0a1a5c", "#0a9a1e", "#fff", "#8a5a14", "#2a1a08"
W, H = 600, 400


def liberia(wide=156, x=0, y=0):
    """Eleven stripes, and a star on a blue square as high as five of them."""
    high = wide / 1.560
    s = high / 11
    out = rect(0, 0, wide, high, WHITE) + "".join(rect(0, round(i * s, 2), wide, round(s, 2), "#bf0a30") for i in range(0, 11, 2))
    return group(out + rect(0, 0, round(5 * s, 2), round(5 * s, 2), "#002868") + group(star(1.900 * s, WHITE), 2.500 * s, 2.600 * s), x, y)


def flag(content, canton=None):
    return W, H, content + (liberia() if canton is None else canton)


def palm(high, leaves=8, trunk=BROWN, green=GREEN, broad=9):
    """Its foot on 0,0: a straight trunk with hanging leaves."""
    out = path(f"M{-broad} 0L{f(-broad * .8)} {-high}H{f(broad * .8)}L{broad} 0z", trunk, width=0)
    for i in range(leaves // 2):
        y, long, drop = -high * (1.020 - i * .115), high * .330, high * (.100 + i * .012)
        for s in (-1, 1):
            out += path(f"M0 {f(y)}C{f(s * long * .4)} {f(y - drop * .9)} {f(s * long * .85)} {f(y - drop * .5)} {f(s * long)} {f(y + drop)}"
                        f"C{f(s * long * .8)} {f(y + drop * .25)} {f(s * long * .45)} {f(y + drop * .2)} 0 {f(y + drop * .5)}z", green, width=0)
    return out


def tree(high, green=GREEN, trunk="#5a3208", line=None):
    """A round crown on a short trunk, its foot on 0,0."""
    h = high / 100
    edge = dict(line=line, width=1.200) if line else dict(width=0)
    out = path(f"M{f(-14 * h)} 0C{f(-6 * h)} {f(-14 * h)} {f(-8 * h)} {f(-34 * h)} {f(-14 * h)} {f(-50 * h)}H{f(14 * h)}C{f(8 * h)} {f(-34 * h)} {f(6 * h)} {f(-12 * h)} {f(16 * h)} 0z", trunk, **edge)
    crown = "M-30 -44C-48 -42 -54 -60 -42 -68C-44 -84 -26 -94 -14 -88C-6 -102 18 -100 22 -88C38 -92 50 -78 42 -66C54 -56 44 -40 30 -45C20 -36 6 -38 0 -44C-8 -36 -22 -36 -30 -44z"
    return out + f'<g transform="scale({h:.4f})">{path(crown, green, **edge)}</g>'


def rays(n, r0, r1, wide, fill, start=-90, end=90):
    """Pointed rays from r0 out to r1 (every second one a little shorter), from one angle to another."""
    return "".join(c.turned(path(f"M{-wide} {f(-r0)}L0 {f(-(r1 if i % 2 == 0 else r1 * .930))}L{wide} {f(-r0)}z", fill, width=0), start + (end - start) * (i + .5) / n) for i in range(n))


def disc(name, x, y, r, content):
    return f'<clipPath id="{name}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{name})">{content}</g>'


def bong():
    """The dawn of a new county, purple and orange; hammers for iron mining on a white shield."""
    hill = path("M0 252C28 226 34 236 62 210C84 200 96 224 116 210C146 190 164 164 190 152C214 144 236 162 260 176C290 194 326 226 362 228C396 226 418 192 448 196C474 202 490 230 520 224C550 214 574 200 600 192V400H0z", "#e8306a", width=0)
    nail = path("M-7 -31C-8 -36 9 -40 10 -33L9 -27L5 -26L4 34H-4L-3 -25z", "#3a1408", width=0)
    form = "M477 58C492 60 526 60 541 58C534 74 540 96 539 120C536 134 518 138 508 146C498 138 482 134 479 120C478 96 484 74 477 58z"
    return flag(rect(0, 0, W, H, "#ff9a00") + hill + path(form, WHITE, "#6b2a10", 2) + group(c.turned(nail, 12), 500, 96) + group(c.turned(nail, 12), 519, 107, .85))


def bomi():
    """Purple; on light blue five trees on a brown mount."""
    fir = path("M-5 0L-4 -56L-20 -54L-3 -106L18 -56L4 -57L6 0z", GREEN, width=0)
    trees = "".join(group(c.turned(group(fir, 0, 0, k), a), x, y) for x, y, k, a in ((334, 252, .98, -8), (371, 246, 1.020, -3), (402, 244, 1.020, 0), (430, 246, .98, 4), (459, 252, .92, 9)))
    return flag(rect(0, 0, W, H, "#8e0a96") + circle(394, 200, 113, "#55cbff") + disc("bm", 394, 200, 113, trees + path("M270 270C310 246 330 240 352 242C390 232 430 236 450 246C480 246 500 262 520 280V330H270z", BROWN, width=0)))


def grand_cape_mount():
    """The mountain at the coast, seen from the sea."""
    mount = path("M72 284C90 266 122 276 140 262C164 250 190 244 206 222C214 206 228 208 236 190C250 172 268 166 292 164C306 172 304 196 324 214C340 216 346 206 354 196C364 180 398 178 410 186C420 202 426 216 442 212C458 206 474 206 486 214C496 236 520 260 548 280C500 286 420 274 380 282C330 292 270 288 200 282C150 280 110 286 72 284z", GREEN, width=0)
    return flag(rect(0, 0, W, H, GREEN) + rect(25, 25, 550, 350, WHITE) + mount, liberia(156, 37, 37))


def grand_gedeh():
    """The sun behind Mount Gedeh, under blue for peace and on white for purity of heart."""
    hill = path("M0 252C40 248 90 262 124 246C150 234 170 252 204 256C236 250 256 214 284 198C304 188 316 194 334 182C356 164 378 162 400 140C420 120 440 116 460 118C484 118 498 134 512 152C524 170 536 164 548 184C560 206 580 196 600 224V400H0z", GREEN, width=0)
    sun = group("".join(c.turned(path("M-2 -34L-3 -62H3L2 -34z", "#f07d1a", width=0), a) for a in (-68, -51, -34, -17, 0, 17, 34, 51, 68)) + circle(0, 0, 24, "#f07d1a"), 474, 122)
    return flag(rect(0, 0, W, 134, "#0b93f5") + rect(0, 133, W, 267, WHITE) + sun + hill)


def grand_kru():
    """A palm on white, between upright stripes of green and yellow."""
    yellow = "#ffe600"
    out = rect(0, 0, W, H, WHITE) + "".join(rect(x, 0, 31.500, H, k) for x, k in ((0, GREEN), (31.500, yellow), (94, GREEN), (125.500, yellow), (443, yellow), (474, GREEN), (537, yellow), (568.500, GREEN)))
    return flag(out + path("M229 337C250 320 320 312 370 336z", GREEN, width=0) + group(palm(236, 8), 300, 322))


def gbarpolu():
    """Red, with a shining diamond and a tree."""
    navy = "#0a1a5c"
    gem = path("M-58 -36L-30 -62H30L58 -36L0 64z", WHITE, navy, 6) + path("M-58 -36H58M-30 -62L-22 -36L0 64L22 -36L30 -62M0 -62V-36M-22 -36L0 -62L22 -36", line=navy, width=5)
    shine = path("M-42 -90L-32 -72L-26 -90M42 -90L32 -72L26 -90M-106 -42L-72 -34L-94 -22M106 -42L72 -34L94 -22", line=navy, width=5)
    return flag(rect(0, 0, W, H, "#cc0a14") + group(gem + shine, 368, 134) + group(tree(122), 512, 322))


def lofa():
    """An arm that holds a bundle of sticks, across the forest and the Lofa River."""
    out = rect(0, 0, W, H, GREEN) + path("M0 116C70 214 150 190 236 210C330 232 380 246 440 300C490 350 540 372 566 400", line="#36a0a4", width=34)
    sticks = "".join(rect(x, -66 + abs(i - 1.500) * 3, 11, 130, k, 1.600, INK) for i, (x, k) in enumerate(((-22, "#6b4a1c"), (-11, "#8a6326"), (0, "#6b4a1c"), (11, "#8a6326"))))
    arm = path("M172 236C214 200 256 166 282 118C286 104 296 92 312 92C326 96 330 112 324 124C312 146 280 176 256 204C236 226 214 250 202 268z", "#a96b22", INK, 2.500)
    fingers = "".join(path(f"M288 {y}C296 {y - 7} 316 {y - 7} 326 {y}C328 {y + 6} 324 {y + 9} 318 {y + 8}C308 {y + 5} 298 {y + 6} 291 {y + 9}z", "#a96b22", INK, 1.800) for y in (94, 105, 116, 127))
    return flag(out + arm + group(c.turned(sticks, 6), 308, 120) + fingers)


def margibi():
    """Green over red; on the disc a brown beehive and a white flower."""
    flower = path("M405 210V186", line=GREEN, width=5) + "".join(circle(405 + dx, 160 + dy, 15, WHITE) for dx, dy in ((-14, -12), (14, -12), (-14, 12), (14, 12))) + path("M385 164L405 146L425 164L405 184z", GREEN, width=0) + circle(405, 160, 6, "#ffd21f")
    inside = rect(300, 90, 210, 111, BLUE) + rect(300, 200, 210, 46, GREEN) + rect(300, 245, 210, 70, WHITE) + path("M350 210C356 180 364 150 372 136C384 116 424 116 434 134C444 150 452 184 460 210z", "#a06a10", width=0)
    return flag(rect(0, 0, W, 201, GREEN) + rect(0, 200, W, 200, "#cc0a14") + disc("mg", 405, 200, 101, inside + flower))


def montserrado():
    """Blue and red, old and new ways that met on Providence Island."""
    sky = "#66ccff"
    big = path("M-6 0C-4 -30 -10 -48 -14 -58H10C6 -40 4 -20 10 0z", "#5a3208", width=0) + "".join(path(d, GREEN, width=0) for d in (
        "M-40 -58C-36 -70 -18 -66 -8 -72C6 -74 30 -70 32 -60C20 -52 6 -58 -6 -54C-20 -50 -34 -50 -40 -58z", "M-46 -34C-40 -46 -22 -42 -12 -44C4 -48 26 -44 30 -36C16 -28 -2 -32 -14 -28C-28 -24 -42 -24 -46 -34z", "M-34 -80C-28 -92 -4 -96 14 -92C30 -88 36 -80 28 -76C12 -70 -20 -72 -34 -80z"))
    small = path("M-5 0C-3 -14 -6 -22 -10 -28H10C6 -20 4 -10 7 0z", "#5a3208", width=0) + path("M-26 -30L-14 -36L-22 -46L-8 -46L0 -58L6 -46L24 -48L14 -36L26 -26L6 -28L-6 -22z", GREEN, width=0)
    isle = path("M224 226C222 214 238 210 262 212C300 216 340 210 366 214C376 218 376 228 364 230H236z", "#5a3208", width=0) + path("M290 214V202L302 194L314 202V214z", "#7a4a1a", width=0)
    return flag(rect(0, 0, W, H, BLUE) + path("M600 0V400H0z", "#cc0a14", width=0) + circle(300, 200, 89, sky) + isle + group(big, 268, 216, .98) + group(small, 346, 216, 1.050))


def maryland():
    """Yellow stripes, as in the flag of the Republic of Maryland until 1857; a tree and the lighthouse on Cape Palmas."""
    yellow = "#ffee00"
    out = rect(0, 0, W, H, "#0a989a") + path("M0 192C50 178 90 200 140 208C200 212 240 200 300 204C340 216 380 228 414 238C426 250 434 258 444 268H0z", GREEN, "#1a3a10", 2)
    beams = "".join(path(f"M{270 + s * 22} {206 + dy * .4}L{270 + s * 76} {198 + dy * 1.500}", line=WHITE, width=4) for s in (-1, 1) for dy in (-18, -7, 4, 15))
    light = path("M252 248L259 200H281L288 248z", WHITE, INK, 2) + path("M258 200L270 184L282 200z", WHITE, INK, 2) + rect(265, 208, 10, 8, WHITE, 1.600, INK) + rect(264, 224, 12, 9, WHITE, 1.600, INK)
    crown = "".join(path(d, "#0a7a1a", INK, 1.200) for d in ("M0 -90C-20 -108 -40 -96 -42 -70C-30 -84 -18 -84 0 -80z", "M0 -90C20 -110 38 -96 36 -78C26 -88 14 -84 0 -80z", "M0 -88C-16 -86 -28 -70 -26 -50C-18 -66 -8 -70 2 -76z", "M0 -88C16 -84 26 -70 24 -52C16 -66 8 -70 -2 -76z", "M-4 -96C-8 -108 10 -110 14 -98L2 -78z"))
    palm_ = path("M-12 4C-6 -20 -6 -50 -5 -80H6C6 -50 8 -20 16 4z", "#8a5a14", INK, 1.200) + crown
    return flag(out + rect(0, 0, W, 134, yellow) + rect(0, 267, W, 133, yellow) + beams + light + group(palm_, 180, 252, 1.050))


def nimba():
    """Red, white and blue for valour, purity and fidelity; the mountain, a tree and the sun."""
    inside = rect(200, 100, 200, 200, "#aebfe4") + path("M190 160C214 130 236 130 252 148C260 170 254 196 280 212C298 222 296 240 300 262H190z", "#7a4a10", INK, 1.500)
    inside += path("M190 240C230 250 260 236 290 248C330 256 360 244 410 250V310H190z", "#3f9016", INK, 1.500)
    inside += group("".join(c.turned(path("M-2 -14L0 -24L2 -14z", "#ff3b12", width=0), a) for a in range(-80, 81, 20)) + path("M-12 0A12 12 0 0 1 12 0z", "#ff3b12", width=0), 376, 189) + path("M330 189H400", line=INK, width=1.500)
    inside += path("M296 270C304 250 318 226 312 200L322 200C326 230 316 252 314 272z", "#8a5a14", INK, 1.500) + "".join(path(d, "#2e8a1a", INK, 1.300) for d in (
        "M292 152C286 136 304 126 318 132C330 120 344 132 338 142C356 140 366 154 356 164C340 170 326 160 314 164C302 166 294 162 292 152z", "M302 180C304 168 324 166 332 172C346 170 350 184 340 190C326 194 306 192 302 180z", "M296 204C300 194 318 194 326 200C336 200 338 212 328 214C314 218 298 214 296 204z"))
    out = rect(0, 0, W, 134, "#fa3208") + rect(0, 133, W, 134, WHITE) + rect(0, 267, W, 133, "#2f4aa8")
    return flag(out + disc("ni", 300, 200, 95, inside) + circle(300, 200, 95, "none", 2, INK), rect(0, 0, 160, 104, WHITE) + liberia())


def river_gee():
    """The sun rises over the forest; the Gee River begins under a tree."""
    navy, dark = "#0a0aa0", "#05700a"
    out = rect(0, 0, W, H, navy) + group(rays(15, 44, 72, 6.500, "#ffc91f") + circle(0, 0, 54, navy) + circle(0, 0, 50, "#ffc91f"), 495, 104)
    out += path("M0 106C120 100 180 112 230 104C260 96 280 108 310 102C350 94 380 110 420 100C450 96 470 106 500 100C540 96 570 104 600 98V400H0z", dark, width=0)
    out += path("M238 250C290 246 330 270 380 294C420 312 450 306 490 312C530 316 560 330 600 340V400H440C424 372 400 366 370 346C330 316 300 290 270 274C256 268 244 266 238 264z", navy, width=0)
    trees = group(tree(74, "#0c4a10", "#4a1408", "#000"), 246, 82) + group(tree(74, "#0c4a10", "#4a1408", "#000"), 410, 82) + group(tree(134, "#0c4a10", "#4a1408", "#000"), 214, 276)
    return flag(out + trees, liberia(206))


def river_cess():
    """Light blue, white and light blue; a golden sun and a palm."""
    sky, gold = "#6cc6f8", "#ffc60a"
    sun = rays(27, 60, 136, 9, gold, -90, 90) + circle(0, 0, 88, gold) + path("M-88 0A88 88 0 0 1 88 0L70 0A70 70 0 0 0 -70 0z", WHITE, width=0) + circle(0, 0, 70, gold)
    out = rect(0, 0, W, H, WHITE) + group(sun, 404, 300) + rect(0, 0, W, 101, sky) + rect(0, 300, W, 100, sky)
    return flag(out + group(palm(148, 6, broad=7), 160, 276) + path("M140 279C146 262 176 262 182 279z", GREEN, width=0))


# ---------------------------------------------------------------- South Sudan: the ten states of February 2020, each with its emblem in the middle

def below(text, x, y, r, size, fill, step=.62):
    """Letters along the lower side of a circle, read from the left."""
    turn = math.degrees(step * size / r)
    return "".join(letters(a, 0, 0, size, fill, f"translate({f(x + r * math.sin(math.radians(q)))} {f(y + r * math.cos(math.radians(q)))}) rotate({f(-q)})") for a, q in ((a, (i - (len(text) - 1) / 2) * turn) for i, a in enumerate(text)) if a != " ")


def arabic_above(text, x, y, r, size, fill):
    """Arabic letters, joined, along the upper side of a circle."""
    import uharfbuzz as hb
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    file = Path(__file__).parent / "source/noto/NotoSansArabic-Bold.ttf"
    font, glyphs = hb.Font(hb.Face(file.read_bytes())), TTFont(file)
    line = hb.Buffer()
    line.add_str(text)
    line.guess_segment_properties()
    hb.shape(font, line)
    k, shapes = size / glyphs["head"].unitsPerEm, glyphs.getGlyphSet()
    at, pen = -sum(p.x_advance for p in line.glyph_positions) * k / 2, SVGPathPen(shapes, ntos=f)
    for info, p in zip(line.glyph_infos, line.glyph_positions):
        q = (at + p.x_advance * k / 2) / r
        cos, sin, left = math.cos(q), math.sin(q), -p.x_advance * k / 2 + p.x_offset * k
        shapes[glyphs.getGlyphName(info.codepoint)].draw(TransformPen(pen, (k * cos, k * sin, k * sin, -k * cos, x + r * math.sin(q) + left * cos + p.y_offset * k * sin, y - r * math.cos(q) + left * sin - p.y_offset * k * cos)))
        at += p.x_advance * k
    return path(pen.getCommands(), fill, width=0)


def oval(x, y, a, b, fill, width=0, line="#000"):
    return path(f"M{x - a} {y}A{a} {b} 0 1 1 {x + a} {y}A{a} {b} 0 1 1 {x - a} {y}z", fill, line, width)


def rhinoceros(fill):
    """Walking to the right. 260 wide."""
    body = "M-128 -34C-118 -52 -96 -60 -70 -56C-44 -52 -20 -46 6 -54C26 -62 44 -64 58 -54C66 -50 72 -44 78 -40L80 -54C84 -60 90 -54 90 -42C96 -34 100 -30 104 -26C106 -34 108 -40 112 -46C114 -34 113 -26 111 -18C118 -22 124 -34 130 -54C134 -30 130 -4 116 8C110 14 100 10 92 8C84 14 76 12 66 14C58 16 52 26 46 30C44 40 46 50 44 58L54 70L52 76H30C28 62 24 50 22 40L14 38L10 66L16 76H-2C-6 62 -8 48 -12 34C-36 42 -66 40 -84 32C-86 44 -88 56 -86 66L-78 76H-98C-102 60 -102 46 -104 36C-108 48 -112 58 -110 68L-104 76H-122C-126 56 -124 40 -120 24C-128 8 -130 -14 -128 -34z"
    return path(body, fill, width=0) + path("M-116 -26C-120 -8 -122 10 -120 24", line=fill, width=5)


def central_equatoria():
    """A rhinoceros in a white oval, on green."""
    return W, H, rect(0, 0, W, H, "#009a35") + oval(300, 200, 150, 121, WHITE) + group(rhinoceros("#6e6e6e"), 298, 196, .98)


def unity():
    """An oil derrick with its flame, between green branches; the name of the state on a white ribbon."""
    out = rect(0, 0, W, H, "#fbce04")
    legs = path("M292 120H308L336 282H264z", line="#000", width=5) + path("M289 140L314 164L284 190L320 218L272 248L332 278M311 140L286 164L316 190L280 218L328 248L268 278M287 164H313M283 190H317M278 218H322M272 248H328", line="#000", width=3.500)
    mast = rect(294, 104, 12, 34, "#000") + path("M250 280C270 274 330 274 350 280V292H250z", "#000", width=0) + path("M300 104C288 92 294 78 310 66C312 80 312 94 300 104z", "#e11f26", width=0)
    branch = group(laurel(8, 120, 233, 304, 27, "#0b8a34"), 300, 190)
    branch += f'<g transform="translate(600 0) scale(-1 1)">{branch}</g>'
    end = path("M172 262L214 268L210 294L172 284L184 274z", WHITE, "#e11f26", 4)
    band = path("M206 272C268 296 332 296 394 272L388 306C330 330 270 330 212 306z", WHITE, "#e11f26", 4)
    return W, H, out + branch + legs + mast + end + f'<g transform="translate(600 0) scale(-1 1)">{end}</g>' + band + below("UNITY STATE", 300, 46, 266, 23, "#000", .68)


def upper_nile():
    """A shield before two crossed spears, on the blue of the Nile."""
    spear = path("M0 86V-120", line="#000", width=5) + path("M0 -168C-9 -146 -9 -134 0 -116C9 -134 9 -146 0 -168z", "#c9b27a", "#000", 2)
    shield = path("M300 82C318 116 350 170 352 216C352 254 328 280 300 280C272 280 248 254 248 216C250 170 282 116 300 82z", WHITE, "#000", 3) + path("M300 90V276", line="#000", width=2.500)
    shield += path("M300 172C306 188 320 194 320 202C320 210 306 216 300 232C294 216 280 210 280 202C280 194 294 188 300 172z", "#000", width=0) + circle(300, 202, 5.500, WHITE) + "".join(oval(300, y, 5, 8, "#000") for y in (112, 130, 154, 250, 266))
    band = path("M208 258C262 304 338 304 392 258L420 288C346 352 254 352 180 288z", "#000", width=0)
    return W, H, rect(0, 0, W, H, "#0038a8") + group(c.turned(spear, -26), 300, 200) + group(c.turned(spear, 26), 300, 200) + shield + band + below("Upper Nile State", 300, 158, 158, 23, WHITE, .60)


def warrap():
    """White; the head of an ox with a bell on its horn over three waves, between plants of sorghum: Warrap means river of sorghum."""
    blue, green = "#0060b6", "#0f5c4c"
    head = path("M300 214C286 214 278 212 270 200C262 206 252 206 242 212C246 226 256 232 270 230C278 240 284 256 286 270C288 282 312 282 314 270C316 256 322 240 330 230C344 232 354 226 358 212C348 206 338 206 330 200C322 212 314 214 300 214z", WHITE, width=0)
    head += path("M288 210L300 262L312 210C306 216 294 216 288 210z", blue, width=0) + "".join(oval(x, 226, 3.500, 5.500, blue) for x in (281, 319)) + "".join(oval(x, 268, 2.600, 2.200, blue) for x in (294, 306))
    head += path("M296 206C258 204 236 186 238 160C240 138 258 126 278 124C262 134 254 148 260 164C266 180 284 186 296 188zM304 206C342 204 364 186 362 160C360 138 342 126 322 124C338 134 346 148 340 164C334 180 316 186 304 188z", WHITE, width=0)
    head += path("M280 126V142", line=WHITE, width=2) + path("M275 142H285L288 158H272z", WHITE, width=0)
    wave = "".join(path(f"M200 {y}q14 -9 28 0t28 0 28 0 28 0 28 0 28 0 28 0", line=WHITE, width=5) for y in (288, 299, 310))
    spots = [(300 + 116 * math.sin(math.radians(q)), 210 - 116 * math.cos(math.radians(q)), q) for q in range(212, 322, 6)]
    plant = path("M" + "L".join(f"{f(x)} {f(y)}" for x, y, _ in spots), line=green, width=3.500)
    for x, y, q in spots[1:-1:2]:
        plant += "".join(group(c.turned(path("M0 0C-7 -7 -7 -18 0 -26C7 -18 7 -7 0 0z", WHITE, green, 3), q + 90 + k), x, y) for k in (-36, 36))
    plant += group(c.turned(path("M0 0C-12 -8 -12 -26 0 -40C12 -26 12 -8 0 0z", "#7a2c3c", width=0), 66), 228, 108)
    end = path("M176 304L216 300V334L176 344L186 324z", WHITE, green, 3)
    band = path("M210 312C270 318 330 318 390 312V346C330 352 270 352 210 346z", WHITE, green, 3)
    mirror = lambda q: f'<g transform="translate(600 0) scale(-1 1)">{q}</g>'
    return W, H, rect(0, 0, W, H, WHITE) + plant + mirror(plant) + circle(300, 210, 103, blue) + disc("wr", 300, 210, 100, wave) + head + end + mirror(end) + band + letters("WARRAP STATE", 300, 340, 23, green, width=164)


def gazelle():
    """Standing to the right on 0,0. 100 high, reddish brown."""
    coat = "#b5470f"
    far = fused([limb([(-20, -44), (-25, -26), (-22, 0)], [11, 5, 4]), limb([(16, -42), (12, -20), (13, 0)], [9, 4.500, 4])], "#8c340a", 0)
    body = fused([limb([(-28, -52), (-6, -52), (16, -54), (27, -66), (32, -84)], [23, 24, 23, 15, 10]), limb([(27, -83), (36, -84), (48, -79)], [12, 10, 5]), limb([(-26, -46), (-34, -24), (-31, 0)], [14, 5.500, 4]), limb([(20, -46), (22, -22), (21, 0)], [10, 5, 4])], coat, 0)
    more = path("M-36 -58C-42 -54 -42 -44 -39 -38L-34 -50z", coat, width=0) + path("M28 -88L16 -95L26 -82z", coat, width=0) + path("M-18 -42C-6 -38 8 -40 16 -46", line=WHITE, width=4)
    horns = path("M31 -88C26 -100 24 -108 30 -122M36 -88C38 -100 42 -108 38 -122", line="#22120a", width=3.500)
    return far + body + more + horns + circle(37, -85, 1.600, "#22120a")


def western_bahr_el_ghazal():
    """The sea of gazelles: one before the sun, on a white mountain and blue."""
    gold = "#ffcc05"
    inside = rect(150, 50, 300, 300, "#0053a0") + path("M300 68L436 350H164z", WHITE, width=0) + group("".join(c.turned(path(f"M-19 -58L0 {-r}L19 -58z", gold, width=0), a) for a, r in zip(range(-120, 121, 20), (120, 146, 118, 150, 122, 154, 126, 154, 122, 150, 118, 146, 120))), 300, 246)
    low = circle(300, 246, 76, gold) + circle(300, 246, 67, WHITE) + disc("gz", 300, 246, 67, rect(230, 284, 140, 40, "#5f9a2e"))
    return W, H, rect(0, 0, W, H, WHITE) + disc("bw", 300, 200, 139, inside + low) + circle(300, 200, 139, "none", 2.500, "#0053a0") + group(gazelle(), 296, 296, .92)


def western_equatoria():
    """A pineapple on a green disc."""
    leaves = ""
    for y, n, spread, long in ((168, 7, 78, 58), (160, 7, 58, 74), (150, 5, 36, 80)):
        for i in range(n):
            a = -spread + 2 * spread * i / (n - 1)
            leaves += group(c.turned(path(f"M-7 0C-10 {-long * .5} -4 {-long * .8} {f(a * .16)} {-long}C5 {-long * .8} 10 {-long * .5} 7 0z", "#5f9e2a", "#0d2a08", 1.800), a), 300, y + 26)
    form = "M300 190C330 188 344 216 342 250C340 286 326 310 300 310C274 310 260 286 258 250C256 216 270 188 300 190z"
    lines = "".join(path(f"M{x} 180L{x + 90} 320M{x + 90} 180L{x} 320", line="#6b3f0a", width=2) for x in range(180, 340, 17))
    eyes = "".join(circle(255 + 17 * i + (8.500 if j % 2 else 0), 196 + 13.200 * j, 1.900, "#6b3f0a") for i in range(6) for j in range(9))
    fruit = path(form, "#f0b03a", width=0) + f'<clipPath id="pine"><path d="{form}"/></clipPath><g clip-path="url(#pine)">{lines}{eyes}</g>' + path(form, "none", "#3a2206", 2.500)
    return W, H, rect(0, 0, W, H, WHITE) + circle(300, 200, 120, "#19783e") + leaves + fruit


def crowned_crane():
    """The grey crowned crane, to the left, its feet on 0,0. 190 high."""
    legs = path("M2 -70L-2 -34L0 -2M12 -70L-14 -40L-6 -22M0 -2L-14 2M0 -2L12 2M-6 -22L-18 -18M-6 -22L2 -16", line="#1a1a1a", width=4)
    body = path("M-24 -122C-8 -130 14 -126 26 -108C38 -92 42 -66 40 -44C32 -48 26 -54 24 -60C8 -58 -10 -66 -20 -82C-28 -94 -30 -110 -24 -122z", "#e9e6e2", "#1a1a1a", 2.500)
    wing = path("M-10 -112C10 -116 26 -100 32 -78C36 -64 38 -54 38 -46C28 -56 22 -58 18 -66C4 -70 -8 -86 -10 -112z", "#3a2a26", width=0) + path("M-2 -106C10 -100 18 -88 22 -74M4 -108C18 -100 26 -86 30 -70", line=WHITE, width=3)
    neck = path("M-28 -108C-38 -124 -42 -146 -34 -164C-30 -176 -16 -178 -10 -168C-6 -160 -16 -158 -20 -150C-26 -138 -14 -126 0 -120z", "#e9e6e2", "#1a1a1a", 2.500)
    head = path("M-34 -160C-34 -176 -14 -180 -9 -168C-10 -160 -24 -152 -34 -160z", "#c8141e", "#1a1a1a", 1.500) + path("M-33 -168L-50 -160L-32 -158z", "#1a1a1a", width=0) + circle(-24, -168, 2.200, WHITE)
    crown = "".join(group(c.turned(path("M-2 0L-3 -22H3L2 0z", "#f7c90a", width=0), a), -20, -174) for a in (-32, -16, 0, 16, 32))
    return crown + legs + body + wing + neck + head


def northern_bahr_el_ghazal():
    """A grey crowned crane in a wreath, with the name of the state on yellow ribbons, above in Arabic."""
    gold, green = "#ffe014", "#5c9a2a"
    wreath = group(laurel(15, 118, 205, 340, 24, green, "#1f3a0a"), 300, 196)
    wreath += f'<g transform="translate(600 0) scale(-1 1)">{wreath}</g>'
    scene = rect(190, 90, 220, 220, "#7db9d2") + path("M190 268H410V310H190z", "#6fae2a", width=0)
    top = path("M194 66C262 26 338 26 406 66L396 94C332 62 268 62 204 94z", gold, "#000", 2.500) + path("M204 84L160 74L170 92L162 112L212 104zM396 84L440 74L430 92L438 112L388 104z", gold, "#000", 2)
    low = path("M190 292C262 318 338 318 410 292L416 316C392 326 372 352 344 366C314 376 286 376 256 366C228 352 208 326 184 316z", gold, "#000", 2.500)
    arabic = arabic_above("ولاية شمال بحر الغزال", 300, 238, 188, 19, "#000")
    return W, H, rect(0, 0, W, H, WHITE) + wreath + circle(300, 196, 98, WHITE, 2.500, "#000") + disc("bn", 300, 196, 94, scene + group(crowned_crane(), 304, 280, .88)) + circle(300, 196, 94, "none", 2, "#000") + top + arabic + low \
        + circle(222, 332, 13, "#000") + circle(378, 332, 13, "#000") + below("NORTHERN BAHR EL-GHAZAL", 300, 10, 322, 12.500, "#000", .66) + below("STATE", 300, 160, 200, 17, "#000", 1.100)


def shoebill():
    """Standing to the right, its feet on 0,0. 210 high."""
    dark, plum = "#352c3c", "#574a63"
    legs = path("M-4 -66L4 -30L2 0M10 -66L16 -32L16 0M2 0L-8 3M2 0L12 3M16 0L8 4M16 0L28 3", line=dark, width=5)
    body = path("M-60 -16C-52 -44 -48 -72 -34 -98C-20 -122 6 -128 20 -142C26 -150 22 -164 24 -176C22 -194 36 -204 52 -198C58 -196 60 -190 60 -186C62 -176 54 -166 48 -156C46 -138 44 -118 36 -98C28 -78 14 -62 -6 -58C-22 -52 -44 -36 -60 -16z", plum, dark, 2.500)
    wing = path("M-54 -24C-44 -56 -34 -82 -14 -98C0 -106 14 -104 18 -92C14 -72 -6 -64 -22 -54C-36 -44 -46 -34 -54 -24z", dark, width=0) + path("M-40 -44C-26 -66 -14 -80 6 -90M-32 -46C-18 -62 -6 -72 12 -80", line=plum, width=3)
    bill = path("M50 -194C64 -192 74 -178 78 -158C66 -156 54 -160 46 -168C42 -178 44 -188 50 -194z", "#b7a8a0", dark, 2.500) + path("M47 -170C58 -170 68 -166 77 -160", line=dark, width=2) + path("M30 -198L20 -210L36 -202L34 -214L44 -201z", plum, width=0)
    return legs + body + wing + bill + circle(44, -186, 3.600, "#ffd75e", 1.500, dark)


def lakes():
    """A shoebill at the water, on light blue; the name of the state below it."""
    scene = rect(160, 10, 280, 280, WHITE) + rect(160, 178, 280, 30, "#7f9a4a") + rect(160, 194, 280, 100, "#3f6aa0") + "".join(path(f"M{x} {y}h{w}", line="#86a8cf", width=3) for x, y, w in ((196, 212, 60), (330, 206, 70), (208, 236, 44), (344, 232, 54), (240, 256, 40)))
    scene += "".join(group(c.turned(path("M-5 0L0 -26L5 0z", "#3f8a2a", width=0), a), x, y) for x, y in ((236, 262), (356, 254), (210, 226)) for a in (-60, -30, 0, 30, 60))
    return W, H, rect(0, 0, W, H, "#66ade6") + circle(300, 149, 131, "#000") + circle(300, 149, 126, WHITE) + circle(300, 149, 120, "#000") + disc("lk", 300, 149, 117, scene + group(shoebill(), 290, 262, 1.020)) \
        + rect(87, 299, 426, 74, "#000") + rect(92.500, 304.500, 415, 63, WHITE) + letters("LAKES STATE", 300, 354, 50, "#000", width=384)


def cow(high=1.0):
    """A white cow with long horns, to the right, its feet on 0,0; the lines black."""
    body = fused([limb([(-88, -88), (-80, -89), (-66, -91), (-34, -92), (2, -94), (34, -96), (52, -95)], [16, 32, 42, 48, 50, 46, 32]), limb([(44, -100), (62, -106), (76, -104)], [34, 28, 24]), limb([(72, -106), (84, -92), (92, -76), (94, -71)], [26, 21, 17, 9]),
                  limb([(-72, -84), (-80, -46), (-78, -4)], [30, 12, 9]), limb([(-54, -76), (-56, -42), (-52, -4)], [24, 12, 9]), limb([(24, -80), (22, -42), (24, -4)], [24, 12, 9]), limb([(42, -84), (48, -44), (46, -4)], [24, 12, 9])], WHITE, 3.500, "#000")
    horn = path("M66 -112C44 -132 44 -162 50 -190C52 -164 56 -140 78 -122zM84 -116C108 -132 112 -164 100 -196C120 -170 122 -132 92 -104z", WHITE, "#000", 2.500)
    more = path("M-90 -104C-98 -84 -92 -60 -98 -36", line="#000", width=7) + path("M-90 -104C-98 -84 -92 -60 -98 -36", line=WHITE, width=3.500) + path("M94 -110L112 -114L100 -98zM62 -108L50 -98L66 -98z", WHITE, "#000", 2) + circle(82, -100, 2.600, "#000")
    hoofs = "".join(rect(x - 5.500, -6, 11, 8, "#000") for x in (-78, -52, 24, 46))
    return body + horn + more + hoofs


def jonglei():
    """A cow that nurses its calf, on grass before hills; the name of the state below."""
    scene = rect(150, 40, 300, 280, "#9cc6e4") + path("M160 96C200 80 250 100 290 86C330 74 380 96 440 84V118C380 126 340 112 290 122C240 130 200 112 160 124z", "#dcebf5", width=0)
    scene += path("M150 208C190 190 230 206 270 198C320 188 380 204 450 192V240H150z", "#2f5a3a", width=0) + rect(150, 226, 300, 100, "#5c9a34")
    calf = f'<g transform="translate(304 284) scale(-.58 .5)">{fused([limb([(-66, -82), (-58, -83), (-46, -84), (-10, -84), (24, -86), (38, -88)], [12, 24, 30, 32, 31, 22]), limb([(30, -92), (50, -104), (72, -110), (80, -110)], [24, 20, 16, 8]), limb([(-54, -76), (-60, -40), (-56, -2)], [20, 11, 9]), limb([(-38, -74), (-38, -40), (-34, -2)], [18, 11, 9]), limb([(24, -76), (20, -40), (22, -2)], [18, 11, 9]), limb([(38, -76), (44, -40), (42, -2)], [18, 11, 9])], WHITE, 5, "#000")}</g>'
    return W, H, rect(0, 0, W, H, WHITE) + disc("jo", 300, 180, 134, scene + group(cow(), 284, 278, .94) + calf) + circle(300, 180, 134, "none", 3, "#000") + below("JONGLEI STATE", 300, 178, 172, 28, "#000", .66)


SOUTH_SUDAN = {"SS-EC": central_equatoria, "SS-UY": unity, "SS-NU": upper_nile, "SS-WR": warrap, "SS-BW": western_bahr_el_ghazal, "SS-EW": western_equatoria, "SS-BN": northern_bahr_el_ghazal, "SS-LK": lakes, "SS-JG": jonglei}
DRAWN = {"LR-BG": bong, "LR-BM": bomi, "LR-CM": grand_cape_mount, "LR-GG": grand_gedeh, "LR-GK": grand_kru, "LR-GP": gbarpolu, "LR-LO": lofa, "LR-MG": margibi, "LR-MO": montserrado,
         "LR-MY": maryland, "LR-NI": nimba, "LR-RG": river_gee, "LR-RI": river_cess} | SOUTH_SUDAN
