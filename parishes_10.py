"""Parishes of Leiria. See parishes.py."""
from shapely.geometry import Polygon, box as square

from parishes_03c import *

T = {}


def outline_of(shape):
    """The outline of a shape of shapely as path data."""
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in shape.exterior.coords[:-1]) + "z"


# Alcobaça
def cistercian_shield(edge=S, tip=False):
    """The arms of the Order of Cister: blue, a bend of red and white squares between two gold lilies. 24 wide, 28 high."""
    from shapely import affinity
    pts = [(-12, -14), (12, -14), (12, 4), (10.500, 8), (7, 11), (0, 14), (-7, 11), (-10.500, 8), (-12, 4)]
    if tip:
        pts = [(-12, -14), (12, -14), (12, 7), (0, 14), (-12, 7)]
    body = Polygon(pts)
    out = path(outline_of(body), B, edge, 2.600) + path(outline_of(body.buffer(1.300, join_style=2)), line=K, width=.5)
    for i in range(-6, 7):
        for j in range(2):
            cell = affinity.rotate(square(i * 4, (j - 1) * 4, i * 4 + 4, j * 4), 48, origin=(0, 0)).intersection(body)
            if cell.area > .5:
                out += path(outline_of(cell), R if (i + j) % 2 else S, width=.35)
    return out + group(c.lis(G), 6, -7, .34) + group(c.lis(G), -5.500, 6.500, .34)


def ring_brooch():
    """A gold ring brooch: an open ring with a slanting needle. 32 wide, 32 high."""
    ring = f'<circle r="13" fill="none" stroke="{K}" stroke-width="3.400"/><circle r="13" fill="none" stroke="{G}" stroke-width="2.200"/>'
    return ring + path("M-10.500 13L8 -13L13 -16L14.500 -11L-9 13.500z", G, width=.55) + circle(11.500, -12.500, .9, K)


def oak_sprig_edged():
    """Three green oak leaves edged with gold and three acorns between them. 50 wide, 26 high."""
    leaves = "".join(oak_leaf(0, 9, a, k, V) for a, k in ((-74, 1.500), (74, 1.500), (0, 1.300))).replace(f'stroke="{K}"', f'stroke="{G}"')
    nut = path("M-2.600 0C-3.500 -8 3.500 -8 2.600 0z", "#a8692c", G, .6) + path("M-3 0H3C3 3.500 -3 3.500 -3 0z", V, G, .5)
    return leaves + "".join(f'<g transform="translate({x} {y}) rotate({a})">{nut}</g>' for x, y, a in ((-6, 3, -38), (6, 3, 38), (0, 9, 0)))


# The text calls the squares white and blue; the Order's arms have them white and red, as in Turquel's text.
T["100104"] = lambda: arms("w", R, 3, "BÁRRIO - ALCOBAÇA", (ring_brooch(), 50, 19, 33), (cistercian_shield(), 50, 57, 40), *pair(c.ear(G, stalk=16, beard=7, n=9), 18, 59, 56), (oak_sprig_edged(), 50, 98, None, 50))


def open_white_hand():
    """An open white hand, upright. 24 wide, 34 high."""
    out = "".join(tube(p, w, S, .6)[0] for p, w in (([(-6, 0), (-8, -9), (-9, -14)], [5, 4.400, 3.200]), ([(-2.500, -1), (-3, -11), (-3, -18)], [5, 4.600, 3.400]), ([(2, -1), (2.500, -11), (3, -17)], [5, 4.500, 3.400]), ([(6, 1), (7.500, -7), (8.500, -12)], [4.600, 3.800, 2.800]), ([(-5, 10), (-11, 5), (-14, -1)], [6, 4.600, 3.200])))
    out += piece(S, [(-8, -2), (0, -4), (8, -1)], [(8, -1), (9, 7), (5, 12)], [(5, 12), (5, 17)], [(5, 17), (-5, 17)], [(-5, 17), (-5, 13), (-9, 9), (-8, -2)], width=.6)
    return out + strokes([(-5, 11), (-2, 6), (-1, 1)], [(-3, 3), (2, 4), (6, 2)], [(1, 8), (4, 7), (7, 5)], [(-5, 14), (5, 14)], width=.5)


def gold_apple_bough():
    """A gold apple twig with leaves and four apples. 30 wide, 34 high."""
    out = path("M10 15C4 6 -2 -2 -10 -14M2 4C6 0 9 -4 10 -9M5 8C0 10 -4 10 -8 8", line=G, width=1.400)
    out += "".join(d.leaf(x, y, a, 8, 3.200, G, .45) for x, y, a in ((-10, -14, -110), (-6, -8, 175), (-3, -4, -60), (10, -9, -70), (8, -4, 0), (0, 2, 160), (-2, 9, 110), (7, 11, 10)))
    return out + "".join(circle(x, y, 4, G) + f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{K}" stroke-width=".55"/>' + path(f"M{x - 1.5} {y - 3}q1.500 1.500 3 0", width=.5) for x, y in ((-4, -13), (9, -13), (-9, 6), (3, 13)))


T["100106"] = lambda: arms("Q wb", B, 4, "CELA - ALCOBAÇA", *pair(gold_apple_bough(), 20, 23, 36), (open_white_hand(), 50, 22, 36), (tower_of_cela(), 50, 80, 58))


def tower_of_cela():
    """A white tower with a sloping foot, black gate and two windows. 40 wide, 58 high."""
    out = path("M-20 29L-17 6L-15 2V-18H-18V-29H-12.500V-25H-8V-29H-2.500V-25H2.500V-29H8V-25H12.500V-29H18V-18H15V2L17 6L20 29z", S, width=.75)
    out += path("M-17.500 -21H17.500M-15 -18H15M-15 -13H15M-15 -8H15M-15 -3H15M-15 2H15M-17 7H17M-17.600 12.500H17.600M-18.400 18H18.400M-19.200 23.500H19.200" + "".join(f"M{x + (i % 2) * 4} {-18 + i * 5}v5" for i in range(5) for x in (-10, -2, 6)) + "".join(f"M{x + (i % 2) * 4} {7 + i * 5.5:.1f}v5.500" for i in range(4) for x in (-14, 9)), width=.45)
    return out + path("M-6 29V18C-6 9 6 9 6 18V29z", K, S, .8) + path("M-7 -6V-13H-3.500V-6zM3.500 -6V-13H7V-6z", K, S, .5)


T["100108"] = lambda: arms("Q bw", S, 4, "ÉVORA DE ALCOBAÇA", (shell(R), 50, 18, 27), path("M46 40H54V53H67V61H54V74H46V61H33V53H46z", B, width=.7), (olive_boughs(), 50, 77, None, 86))


def two_row_bend(broad=15, step=7.500, at=(50, 50), angle=46):
    """A bend of two rows of red and white squares, from the upper left."""
    out = "".join(rect(i * step, (j - 1) * broad / 2, step, broad / 2, R if (i + j) % 2 else S, .5) for i in range(-13, 14) for j in range(2))
    return f'<g transform="translate({at[0]} {at[1]}) rotate({angle})">{out}{path(f"M-95 {-broad / 2}H95M-95 {broad / 2}H95", width=.7)}</g>'


T["100109"] = lambda: arms("Q rw", S, 4, "MAIORGA", two_row_bend(), (twisted_pillory().replace(f'stroke="{K}"', f'stroke="{V}"'), 50, 58, 94), folds="looped")


def gold_caravel():
    """A gold caravel with red rigging, four masts, furled white sails, an anchor at its bow. 86 wide, 90 high."""
    masts = ((-26, -22, 14), (-8, -42, 17), (8, -36, 16), (24, -28, 12))
    out = "".join(path(f"M{x - .9} 22L{x - .5} {t}H{x + .5}L{x + .9} 22z", R, width=.35) for x, t, _ in masts)
    out += path("M-26 -16L-42 18M-26 -16L-14 20M-8 -36L-22 20M-8 -36L6 20M8 -30L-4 20M8 -30L22 18M24 -22L12 18M24 -22L40 10M-30 20V-8M-22 20V-8", line=R, width=.8)
    out += path("M-37 -9H-15V-11H-37z", R, width=.4) + path("M-36 -9C-34 -5 -31 -7 -29 -6C-27 -5 -24 -7 -22 -6C-20 -5 -17 -6 -16 -9z", S, width=.5)
    for x, t, w in masts[1:]:
        out += turned(path(f"M-{w + 4} -1H{w + 4}V.6H-{w + 4}z", R, width=.35) + path(f"M-{w} .6C-{w - 3} 5 -{w - 7} 2.500 -{w - 10} 4.500C-2 6 2 3 5 4.500C{w - 6} 5 {w - 3} 4 {w} .6z", S, width=.5), -62, x, t + 16)
    out += piece(G, [(-44, 16), (-34, 22), (-18, 24), (10, 22)], [(10, 22), (12, 13), (22, 11)], [(22, 11), (32, 9), (44, 3)], [(44, 3), (43, 24), (30, 40)], [(30, 40), (10, 44), (-16, 43)], [(-16, 43), (-34, 36), (-44, 16)], width=.75)
    out += strokes([(-40, 22), (-20, 29), (10, 28), (40, 14)], [(-36, 27), (-18, 34), (12, 33), (38, 22)], [(-30, 33), (-14, 38.500), (12, 38), (35, 30)], width=.55) + path("M12 13L44 5M16 17V12M22 16V11M28 14.500V9.500M34 13V7.500M40 10.500V5.500", width=.5)
    return out + group(c.anchor(G), -35, 34, .34)


T["100112"] = lambda: arms("Q yr", V, 4, "VILA DE S. MARTINHO DO PORTO", (gold_caravel(), 50, 54, 88))
T["100114"] = lambda: arms("Q by", V, 4, "TURQUEL", (white_dolmen(), 20, 46, None, 35), (twisted_pillory(), 50, 55, 92), (cistercian_shield(S, True), 81, 46, 33), folds="looped")


def long_white_arrow():
    """A white arrow that points down. 12 wide, 92 high."""
    return path("M-1.100 -30H1.100V38H-1.100z", S, width=.5) + path("M0 47L-6 35L-1.100 38H1.100L6 35z", S, width=.6) + path("M0 -28L-5.500 -35V-51L0 -45L5.500 -51V-35z", S, width=.6) + path("M0 -45V-28", width=.5)


T["100116"] = lambda: arms("w", V, 3, "VIMEIRO - ALCOBAÇA", (turned(long_white_arrow(), 41) + turned(long_white_arrow(), -41), 50, 45, 78), (c.lis(G), 16, 46, 32), (open_book(S, K), 84, 46, None, 26), tide(88, [S, B, S, B, S], 2.200, 3), folds="looped")


# Ansião
def tall_blue_tower():
    """A slender blue tower of three storeys with white joints, windows and gate, four pinnacles. 34 wide, 80 high."""
    out = path("M-14 40V-32H-17V-37L-15 -41L-13 -37V-35H-9V-38H-5V-35H-2V-38H2V-35H5V-38H9V-35H13V-37L15 -41L17 -37V-32H14V40z", B, width=.7)
    out += path("M-15.500 -32H15.500M-14 -12H14M-14 10H14" + "".join(f"M-14 {y}H14" for y in (-27, -22, -17, -7, -2, 4, 15, 20, 25, 30, 35)) + "".join(f"M{x + (i % 2) * 3.500} {-32 + i * 5}v5" for i in range(14) for x in (-11, 7)), line=S, width=.6)
    return out + "".join(path(f"M-4 {y}V{y - 9}C-4 {y - 14} 4 {y - 14} 4 {y - 9}V{y}z", S, width=.55) for y in (-15, 7)) + path("M-1.500 21V15H1.500V21z", S, width=.4) + path("M-5 40V28C-5 22 5 22 5 28V40z", S, width=.55)


T["100301"] = lambda: arms("b", G, 3, "ALVORGE", path("M46 5H54V14H64V21H54V34H46V21H36V14H46z", R, width=.7), (tall_blue_tower(), 50, 77, 74), folds="looped")


def gold_church_tower():
    """A gold bell tower with one red arch, a stepped top and a cross. 22 wide, 62 high."""
    out = path("M-9 31V-10H9V31z", G, width=.65) + path("M-11 -10V-13H11V-10z", G, width=.55) + path("M-8 -13V-22H8V-13zM-10 -22V-25H10V-22z", G, width=.55) + path("M-6 -25L-3 -28H3L6 -25z", G, width=.5) + path("M-.700 -28V-31H-2.500V-32H-.700V-34H.700V-32H2.500V-31H.700V-28z", G, width=.35)
    out += "".join(path(f"M{x - 1} -25L{x} -30L{x + 1} -25z", G, width=.4) for x in (-9, 9))
    return out + path("M-5 7V-3C-5 -8 5 -8 5 -3V7z", R, width=.55) + path("M-6.500 7H6.500V9H-6.500z", G, width=.45) + path("M4 16h3v3h-3z", K, width=.2) + path("M-6.500 -10V31M6.500 -10V31", width=.35)


def bridge_of_ansiao():
    """A white bridge of two arches from side to side, a breast wall in the middle."""
    out = path("M-2 72C16 70 28 68 28 68V64H33V66H40V64H47V66H53V64H60V66H67V64H72V68C72 68 84 70 102 72V97H88C88 84 58 84 58 97H42C42 84 12 84 12 97H-2z", S, width=.7)
    return out + path("M-2 77C18 74 30 73 50 73S82 74 102 77M-2 83H20M80 83H102M36 83H64M4 77V83M16 75V83M28 74V80M40 73V83M52 73V83M64 73V83M74 74V81M86 75V83M97 77V83M8 83V92M92 83V92M50 83V97M45 90H55M-2 90H12M88 90H102", width=.45)


T["100309"] = lambda: arms("Q pw", P, 4, "FREGUESIA DE ANSIÃO", (gold_church_tower(), 24, 34, 60), (leafy_tree(G, w=60, high=70, leaves=110, seed=9, long=6, thick=3), 72, 34, 58), tide(94, [S, B, S], 2.200, 3), bridge_of_ansiao())


def hazel_tree():
    """A gold hazel tree with roots and red nuts. 56 wide, 64 high."""
    tree = leafy_tree(G, w=60, high=66, leaves=85, seed=6, long=9, thick=5)
    return tree + "".join(circle(x, y, 2.600, R) + f'<circle cx="{x}" cy="{y}" r="2.600" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((-22, -34), (-24, -44), (-14, -52), (-13, -40), (-4, -60), (-5, -47), (5, -54), (6, -42), (14, -51), (16, -38), (24, -43), (22, -32), (0, -36)))


T["100303"] = lambda: arms("Q yb", B, 4, "AVELAR - ANSIÃO", (dove_of_the_ghost(), 50, 22, 40), *pair(distaff(S, S), 15, 66, 54), (hazel_tree(), 50, 77, 64))


def painters_palette():
    """A red palette with dabs of paint and a brush. 34 wide, 26 high."""
    out = path("M-15 1C-17 -8 -6 -12 3 -11C13 -10 18 -3 14 4C11 9 5 6 2 7C-1 8 1 11 -4 11C-10 11 -14 7 -15 1z", R, width=.7)
    out += "".join(circle(x, y, 2, f_) + f'<circle cx="{x}" cy="{y}" r="2" fill="none" stroke="{K}" stroke-width=".4"/>' for x, y, f_ in ((-10, 0, V), (-7, -5, G), (0, -6, S), (9, -4, B), (10, 3, P)))
    return out + circle(-6, 5, 1.800, G) + path("M-4 9L7 -12L8.500 -11.300L-2.500 9.600z", "#8a5a2b", width=.4) + path("M7 -12L10 -17L10.500 -11.500L8.500 -11.300z", K, width=.3)


T["100304"] = lambda: arms("Q gy", G, 4, "CHÃO DE COUCE", (painters_palette(), 50, 17, 26), (chestnut_of_couce(), 50, 59, 56), mound(97, 124, V, 26, 40), mound(97, 124, V, 74, 40), mound(90, 124, V, 50, 44))


def chestnut_of_couce():
    """A green chestnut tree with roots and white burrs."""
    burr = "".join(turned(path("M-.6 -2L0 -4L.6 -2z", S, width=.25), a) for a in range(0, 360, 45)) + circle(0, 0, 2.400, S) + f'<circle r="2.400" fill="none" stroke="{K}" stroke-width=".45"/>'
    return leafy_tree(V, w=58, high=66, leaves=95, seed=4, long=10, thick=4.500) + "".join(group(burr, x, y) for x, y in ((-21, -36), (-15, -48), (-9, -38), (-3, -56), (0, -44), (9, -52), (10, -37), (18, -46), (22, -34)))


def red_madonna_lily():
    """A green plant with narrow leaves and a red flower with white threads. 26 wide, 36 high."""
    out = path("M0 17V-4", line=V, width=1.800) + "".join(piece(V, [(0, 16), (s * 5, 6), (s * 12, y)], [(s * 12, y), (s * 8, 8), (0, 18)], width=.5) for s, y in ((-1, -2), (1, -4), (-1, 5), (1, 4)))
    out += piece(R, [(-1, -4), (-9, -6), (-9, -14)], [(-9, -14), (-5, -18), (-2, -14)], [(-2, -14), (0, -20), (2, -14)], [(2, -14), (5, -18), (9, -14)], [(9, -14), (9, -6), (1, -4)], [(1, -4), (-1, -4)], width=.6)
    return out + path("M0 -6V-13M-1 -6L-4 -12M1 -6L4 -12", line=S, width=.9) + "".join(circle(x, y, .9, S) for x, y in ((0, -13.500), (-4.200, -12.500), (4.200, -12.500)))


def sails_with_gourds():
    """Blue mill sails on a black frame, blue gourds along its rim. 42 wide."""
    return sails(B, K) + "".join(turned(circle(0, -30.500, 1.900, B) + circle(0, -33.500, 1.300, B), a) for a in range(0, 360, 45))


def olive_and_oak():
    """A green olive twig and a green oak twig with red acorns, their feet crossed and tied red. 72 wide, 40 high."""
    olive = path("M4 18C-10 14 -22 4 -32 -16", line=V, width=1.700) + "".join(d.leaf(x, y, a, 10, 2.800, V, .45) for x, y, a in ((-6, 14, 200), (-6, 13, -100), (-13, 9, 205), (-13, 8, -95), (-20, 2, 215), (-20, 1, -85), (-26, -6, 225), (-26, -7, -75), (-32, -16, -115))) + "".join(circle(x, y, 1.800, K) for x, y in ((-10, 7), (-16, 10), (-17, 1), (-23, 3), (-28, -10)))
    oak = path("M-4 18C10 14 22 4 32 -16", line=V, width=1.700) + "".join(oak_leaf(x, y, a, .55, V) for x, y, a in ((8, 13, 0), (8, 14, 130), (16, 8, -10), (16, 9, 120), (23, 1, -20), (24, 1, 110), (29, -8, -30), (30, -8, 95), (32, -15, 20)))
    nut = path("M-2 0C-2.600 -6 2.600 -6 2 0z", R, width=.45) + path("M-2.300 0H2.300C2.300 2.600 -2.300 2.600 -2.300 0z", V, width=.4)
    return olive + oak + "".join(f'<g transform="translate({x} {y}) rotate({a})">{nut}</g>' for x, y, a in ((12, 7, -20), (19, 9, 100), (20, 0, -20), (27, 3, 90), (26, -10, -20))) + path("M-3 15C-10 10 -12 20 -4 18L-9 23M3 15C10 10 12 20 4 18L9 23M-3 14.500H3V18.500H-3z", R, width=.5)


T["100306"] = lambda: arms("Q gy", G, 4, "POUSAFLORES - ANSIÃO", *pair(red_madonna_lily(), 18, 23, 36), (sails_with_gourds(), 50, 54, 44), (olive_and_oak(), 50, 93, None, 72))


def maize_with_tassel():
    """A gold cob in its husk with a tassel of leaves above. 26 wide, 46 high."""
    return group(cob(G, G), 0, 6, 1.0) + "".join(path(f"M0 -8Q{x * .4:.1f} -20 {x} {y}", line=K, width=1.900) + path(f"M0 -8Q{x * .4:.1f} -20 {x} {y}", line=G, width=1.100) for x, y in ((-11, -14), (-6, -21), (0, -26), (6, -21), (11, -14)))


def tower_of_santiago():
    """A square white tower with black joints, green windows and gate. 40 wide, 60 high."""
    out = path("M-19 30V-24H-20V-30H-16V-26.500H-12V-30H-8V-26.500H-4V-30H0V-26.500H4V-30H8V-26.500H12V-30H16V-26.500H19.500V-24H19V30z", S, width=.7)
    out += path("M-19.500 -24H19.500" + "".join(f"M-19 {y}H19" for y in range(-19, 30, 5)) + "".join(f"M{x + (i % 2) * 4} {-24 + i * 5}v5" for i in range(11) for x in (-15, -7, 1, 9)), width=.42)
    return out + path("M-3 -9V-16C-3 -21 3 -21 3 -16V-9zM-9 11V5C-9 0 -3 0 -3 5V11zM4 30V18H13V30z", V, width=.6)


T["100307"] = lambda: arms("w", P, 3, "SANTIAGO DA GUARDA", (shell(G), 50, 18, 29), *pair(maize_with_tassel(), 15, 64, 50), (tower_of_santiago(), 50, 73, 64))


# Bombarral
def keep_of_carvalhal():
    """A broad black tower with white joints; gate and two windows show the gold of the field. 50 wide, 76 high."""
    out = path("M-22 38V8L-19 4V-25H-22V-38H-15V-33H-9V-38H-2V-33H2V-38H9V-33H15V-38H22V-25H19V4L22 8V38z", K, width=.3)
    out += path("M-22 -28H22M-19 -25H19" + "".join(f"M-19 {y}H19" for y in (-19, -13, -7, -1)) + "M-20 5H20M-22 11H22M-22 17H22M-22 23H22M-22 29H22" + "".join(f"M{x + (i % 2) * 5} {-25 + i * 6}v6" for i in range(5) for x in (-14, -4, 6)) + "".join(f"M{x + (i % 2) * 5} {5 + i * 6}v6" for i in range(5) for x in (-18, -10, 10)), line=S, width=.65)
    return out + path("M-7.500 38V28C-7 19 -3 15 0 11C3 15 7 19 7.500 28V38zM-11 -8V-17H-5V-8zM5 -8V-17H11V-8z", G, S, .9)


def tall_oak_bough():
    """An upright green oak bough with acorns. 22 wide, 60 high."""
    nut = path("M-2 0C-2.600 -6 2.600 -6 2 0z", V, width=.45) + path("M-2.300 0H2.300C2.300 2.600 -2.300 2.600 -2.300 0z", V, width=.4)
    out = path("M6 30C-1 18 -3 4 0 -20", line=V, width=1.800) + "".join(oak_leaf(x, y, a, .72, V) for x, y, a in ((2, 24, -75), (1, 20, 70), (-1, 12, -75), (-1, 8, 70), (-2, 0, -70), (-1, -5, 65), (-1, -12, -55), (0, -16, 50), (0, -19, 0)))
    return out + "".join(f'<g transform="translate({x} {y}) rotate({a})">{nut}</g>' for x, y, a in ((-6, 14, -50), (6, 11, 50), (-7, 2, -50), (6, -3, 50), (-6, -10, -45)))


T["100502"] = lambda: arms("g", G, 3, "CARVALHAL", *pair(tall_oak_bough(), 14, 50, 62), (keep_of_carvalhal(), 50, 56, 82), folds="looped")
T["100505"] = lambda: arms("r", S, 3, "PÓ - BOMBARRAL", path("M-8 -2H8L50 44L92 -2H108L59 54L108 108L100 118L50 64L0 118L-8 108L41 54z", P, width=.7), f'<circle cx="50" cy="19" r="9" fill="none" stroke="{K}" stroke-width="4.600"/><circle cx="50" cy="19" r="9" fill="none" stroke="{R}" stroke-width="3.400"/>', *pair(c.vine_leaf(V), 18, 54, 27), (c.vine_leaf(V), 50, 92, 27), folds="looped")


def dragon_leopard():
    """A gold leopard with the wing of a dragon, on its hind legs, blue claws. """
    wing = piece(G, [(2, 6), (8, -10), (30, -34)], [(30, -34), (29, -22), (34, -14)], [(34, -14), (27, -13), (29, -2)], [(29, -2), (22, -4), (22, 6)], [(22, 6), (14, 2), (6, 10)], [(6, 10), (2, 6)], width=.7) + strokes([(6, 4), (16, -14), (30, -34)], [(8, 4), (20, -8), (34, -14)], [(9, 6), (20, -1), (29, -2)], width=.55)
    return group(wing, 4, -8) + c.lion(G, B)


def broken_laurel():
    """A gold laurel wreath, broken open above. 44 wide, 26 high."""
    from math import cos, sin, radians
    arc = [(22 * cos(radians(a)), 12 * sin(radians(a))) for a in range(-40, -345, -22)]
    out = path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in arc), line=G, width=2)
    for i, (x, y) in enumerate(arc[:-1]):
        a = -40 - 22 * i - 90
        out += "".join(d.leaf(x, y, a + s * 32, 9, 3, G, .45) for s in (-1, 1))
    return out


T["100503"] = lambda: arms("y", R, 3, "ROLIÇA", (broken_laurel(), 50, 94, 30), (dragon_leopard(), 51, 42, 74))


# Batalha
def portal_of_batalha():
    """A gold doorway: pillars, a three-lobed arch, a door of panels. 28 wide, 36 high."""
    out = path("M-14 18V-15H-15V-18H15V-15H14V18z", G, width=.7) + path("M-14 -15H14M-10 18V-9H10V18", width=.6) + path("M-8.500 18V-4C-8.500 -8 -4 -8 -4 -6C-4 -11 4 -11 4 -6C4 -8 8.500 -8 8.500 -4V18z", G, width=.7)
    return out + path("M0 -9.500V18M-8.500 1H8.500M-8.500 9H8.500M-6.500 3H-2V7.500H-6.500zM2 3H6.500V7.500H2zM-6.500 11H-2V16H-6.500zM2 11H6.500V16H2zM-12 -12V16M12 -12V16", width=.45) + path("M-8.500 -4C-8.500 -8 -4 -8 -4 -6C-4 -11 4 -11 4 -6C4 -8 8.500 -8 8.500 -4L8.500 -2C6 -4 4 -3 3 -2C2 -5 -2 -5 -3 -2C-4 -3 -6 -4 -8.500 -2z", K, width=.2)


def hilted_sword():
    """A white sword with a gold hilt, point up. 18 wide, 86 high."""
    return path("M-2.200 22V-38L0 -43L2.200 -38V22z", S, width=.55) + path("M0 -38V20", width=.4) + path("M-9 22H9V25H-9zM-1.600 25H1.600V36H-1.600z", G, width=.5) + circle(0, 38.500, 2.800, G) + f'<circle cy="38.500" r="2.800" fill="none" stroke="{K}" stroke-width=".5"/>'


T["100401"] = lambda: arms("w", V, 3, "FREGUESIA DA BATALHA", (turned(hilted_sword(), 52) + turned(hilted_sword(), -52), 50, 49, None, 82), (d.quinas(), 50, 19, 29), (portal_of_batalha(), 50, 90, 38))


def wicker_chest():
    """A blue wicker chest with white lines, two white locks, handles. 52 wide, 32 high."""
    out = rect(-24, -15, 48, 30, B, .8) + path("M-24 -4L-29 3M24 -4L29 3", line=K, width=2.600) + path("M-24 -4L-29 3M24 -4L29 3", line=B, width=1.500)
    out += path("".join(f"M{-24 + i * 6 + (3 if j % 2 else 0)} {-15 + j * 5}v5" for i in range(8) for j in range(6) if -24 + i * 6 + (3 if j % 2 else 0) > -24) + "".join(f"M-24 {-15 + j * 5}h48" for j in range(1, 6)), line=S, width=.75) + path("M-24 -5H24", line=S, width=1.300)
    return out + "".join(path(f"M{x - 3} -8H{x + 3}V-3L{x} 0L{x - 3} -3z", S, width=.55) + path(f"M{x} -6V-3", width=.8) for x in (-12, 12))


def sheaf_of_golpilheira():
    """Two gold cobs with green leaves between four ears of wheat, tied red below. 84 wide, 46 high."""
    ears = "".join(turned(c.ear(G, stalk=22, beard=5, n=9), a, 0, 20) for a in (-62, -44, 44, 62))
    blades = "".join(piece(V, [(0, 20), (s * 10, 4), (s * x, y)], [(s * x, y), (s * (x * .5 + 7), 10), (0, 20)], width=.5) for s in (-1, 1) for x, y in ((28, -2), (18, -14), (6, -18)))
    return ears + blades + "".join(f'<g transform="translate({s * 8} 0) rotate({s * 22}) scale(.95)">{cob(G, V)}</g>' for s in (-1, 1)) + path("M0 20L-6 27M0 20L6 27M0 20V28", line=V, width=1.800) + path("M-2 18C-10 13 -11 25 -2 22M2 18C10 13 11 25 2 22M-2.500 17.500H2.500V22.500H-2.500z", R, width=.55)


T["100404"] = lambda: arms("b", G, 3, "GOLPILHEIRA", (wicker_chest(), 50, 20, 31), path("M-2 42H102V67H-2z", S, width=.7) + path("M-2 48.200H102M-2 54.500H102M-2 60.700H102M-2 42.400H102M-2 66.600H102" + "".join(f"M{x + (i % 2) * 8} {42 + i * 6.25:.2f}v6.250" for i in range(4) for x in range(0, 102, 16)), line=R, width=1.300), (sheaf_of_golpilheira(), 50, 91, None, 82), folds="looped")


def white_frond():
    """A white fern frond, bent to the left at its top. 34 wide, 70 high."""
    out = path("M16 35C0 28 -8 6 -5 -34", line=S, width=1.700)
    for i in range(13):
        u = i / 12
        x = (1 - u) ** 3 * 4 + 3 * (1 - u) ** 2 * u * -5 + 3 * (1 - u) * u * u * -8 + u ** 3 * -5
        y = 26 - 60 * u
        w = 16 * (1 - u * .82)
        out += "".join(path(f"M{x:.1f} {y:.1f}L{x + s * w * .5:.1f} {y - w * .3 - 1.600:.1f}L{x + s * w:.1f} {y - w * .55:.1f}L{x + s * w * .55:.1f} {y - w * .3 + 1.300:.1f}z", S, width=.35) for s in (-1, 1))
    return out


T["100402"] = lambda: arms("y", R, 3, "REGUENGO DO FETAL", (turned(white_frond(), -14, -17, 0) + turned(M(white_frond()), 14, 17, 0), 50, 42, 74), (antique_open_crown(G), 50, 21, None, 32), (plough(G), 50, 90, None, 76))


def pine_white_green():
    """A white umbrella pine with green cones. 26 wide, 38 high."""
    return umbrella_pine().replace(f'"{V}"', f'"{S}"')


T["100403"] = lambda: arms("y", B, 3, "S. MAMEDE - BATALHA", *pair(pine_of_smamede(), 18, 25, 42), (sails(S, K), 50, 52, 46), (leopard_walking(), 50, 93, None, 40))


def pine_of_smamede():
    """A white pine with roots, green cones in its crown. 30 wide, 42 high."""
    out = tube([(0, 21), (0, 8), (-1, -4)], [4, 3, 2], S, .5)[0] + path("M0 6C-4 2 -6 0 -8 -3M0 6C4 2 6 0 8 -3", line=K, width=2.400) + path("M0 6C-4 2 -6 0 -8 -3M0 6C4 2 6 0 8 -3", line=S, width=1.400) + "".join(path(f"M{s} 18C{s * 4} 21 {s * 6} 20 {s * 10} 22C{s * 6} 23 {s * 3} 23 {s} 21z", S, width=.45) for s in (-1, 1))
    out += path("M-14 -3C-18 -8 -14 -13 -11 -13C-11 -19 -3 -21 0 -19C4 -21 11 -19 11 -13C15 -13 18 -8 14 -3C9 0 4 -3 0 -2C-4 -3 -9 0 -14 -3z", S, width=.7)
    return out + "".join(path(f"M{x} {y - 2.500}C{x + 2} {y - 1} {x + 2} {y + 1.500} {x} {y + 2.500}C{x - 2} {y + 1.500} {x - 2} {y - 1} {x} {y - 2.500}z", V, width=.45) for x, y in ((-10, -7), (-5, -13), (0, -7), (5, -13), (10, -7)))


def leopard_walking():
    """A gold lion that walks to the left."""
    return lion_that_walks().replace(f'"{S}"', f'"{G}"')


# Caldas da Rainha
T["100601"] = lambda: arms("b", S, 3, "A DOS FRANCOS", (c.lis(B), 50, 19, 32), *pair(c.lis(B), 17, 60, 32), (big_lyre(R), 50, 63, 46), *(bar(y, 5.500, B, 2.400, 2.500) for y in (93, 104)), folds="looped")


def lily_blue_heart():
    """The lily of Florence in gold, its middle leaf open and blue. """
    return c.lis(G) + path("M0 -15C3 -11 3.500 -7 2 -2H-2C-3.500 -7 -3 -11 0 -15z", B, width=.5)


T["100602"] = lambda: arms("Q wr", V, 4, "ALVORNINHA", (lily_blue_heart(), 50, 21, 33), "".join(rect(i * 10, 42 + j * 9.667, 10, 9.667, R if (i + j) % 2 else S, .55) for i in range(10) for j in range(3)), circle(50, 92, 17, S) + f'<circle cx="50" cy="92" r="17" fill="none" stroke="{K}" stroke-width=".8"/>' + circle(50, 92, 3.600, V) + f'<circle cx="50" cy="92" r="3.600" fill="none" stroke="{K}" stroke-width=".6"/>')


def bloody_spear():
    """An upright white spear, its point with drops of blood. 10 wide, 106 high."""
    return path("M-1.600 -33H1.600V53H-1.600z", S, width=.6) + path("M-3 -36H3V-33H-3z", S, width=.5) + path("M0 -53L5 -42L2 -36H-2L-5 -42z", S, width=.6) + path("M0 -53L5 -42L3 -38L2 -41L0 -37L-2 -41L-3 -38L-5 -42z", R, width=.4) + "".join(path(f"M{x} {y - 2}C{x + 1.300} {y} {x + 1} {y + 1.300} {x} {y + 1.300}C{x - 1} {y + 1.300} {x - 1.300} {y} {x} {y - 2}z", R, width=.25) for x, y in ((0, -31), (.6, -26)))


T["100604"] = lambda: arms("w", B, 3, "CARVALHAL BENFEITO", *pair(white_oak_gold_leaves(), 24, 58, 50), (bloody_spear(), 50, 57, 104))


def white_oak_gold_leaves():
    """A white oak with roots, small gold leaves. 60 wide, 66 high."""
    return leafy_tree(G, stem=S, w=62, high=68, leaves=130, seed=12, long=7, thick=4.500)


def foz_waves():
    """Gold above, wavy bars of green and white below; a disc with its fields exchanged."""
    from math import sin, pi
    wave = lambda y, x0=-2, x1=102: [(x, y + 2.200 * sin((x + 6) * 2 * pi / 33.3)) for x in range(x0, x1 + 1, 2)]
    band_ = lambda y0, y1: Polygon(wave(y0) + wave(y1)[::-1])
    top, disc = Polygon([(-2, -2), (102, -2)] + wave(37)[::-1]), __import__("shapely.geometry", fromlist=["Point"]).Point(48, 38).buffer(23, 24)
    out = path(outline_of(top), G, width=.7)
    for y in (46, 60, 74, 88, 102):
        out += path(outline_of(band_(y, y + 7)), S, width=.6)
    upper, lower = disc.intersection(top), disc.difference(top)
    out += path(outline_of(upper), V, width=.7) + path(outline_of(lower), G, width=.7)
    return out + path(outline_of(band_(23, 30).intersection(disc)), S, width=.6) + path(outline_of(disc.difference(Polygon())), line=K, width=.8)


def boat_with_red_oars():
    """A gold boat seen from the bow, red edges, its two red oars lifted. 84 wide, 36 high."""
    out = "".join(turned(path("M-1 0H1V26H-1zM-2.600 26H2.600L2.200 42H-2.200z", R, width=.5), a, s * 8, 6) for s, a in ((1, -112), (-1, 112)))
    return out + path("M0 -14C6 2 14 3 22 2C19 12 14 17 8 20H-8C-14 17 -19 12 -22 2C-14 3 -6 2 0 -14z", G, width=.7) + path("M-1.600 -14H1.600V20H-1.600zM1.600 -6C7 3 15 4 22 2L21.500 4.500C14 7 6 5 1.600 -1zM-1.600 -6C-7 3 -15 4 -22 2L-21.500 4.500C-14 7 -6 5 -1.600 -1z", R, width=.5) + path("M3 5C5 12 7 16 9 19M8 7C10 12 12 14 14 16M-3 5C-5 12 -7 16 -9 19M-8 7C-10 12 -12 14 -14 16", width=.5)


T["100606"] = lambda: arms("Q gy", V, 4, "FOZ DO ARELHO", foz_waves(), (boat_with_red_oars(), 50, 85, None, 88), folds="looped")


def gold_quail():
    """A gold quail, red bill and legs."""
    return partridge().replace("#8a4b1f", G)


T["100607"] = lambda: arms("w", V, 3, "LANDAL", (wings_joined(S), 50, 23, None, 58), (c.lis(G), 50, 20, 32), (cross_of_malta_big(S), 50, 60, 32), *pair(M(gold_quail()), 17, 60, 27), (white_oak_red_acorn(G, G, G), 50, 96, 28), folds="looped")


def shrimp_net(cloth=P):
    """A shrimp net: a bow above, two cords, a bent hoop with its net below. 48 wide, 54 high."""
    cord = lambda p, w=1.700: path(p, line=K, width=w + 1) + path(p, line=cloth, width=w)
    out = cord("M-22 12C-16 30 16 30 22 12") + cord("M-22 12H22") + path("M-14 13L-6 24M-6 13L3 25.500M3 13L11 23M11 13L17 19M14 13L6 24M6 13L-3 25.500M-3 13L-11 23M-11 13L-17 19", line=cloth, width=1.100)
    return out + cord("M-22 12L0 -14L22 12M0 -14V12", 1.400) + cord("M0 -16C-8 -26 -20 -22 -14 -17C-10 -14 -4 -15 0 -16C8 -26 20 -22 14 -17C10 -14 4 -15 0 -16M0 -16C-8 -12 -14 -14 -20 -10M0 -16C8 -12 14 -14 20 -10", 1.500) + "".join(path(f"M{x - 2.2} {y}a2.200 2.200 0 1 0 4.400 0a2.200 2.200 0 1 0 -4.400 0z", cloth, width=.4) for x, y in ((-22, 12), (22, 12), (0, -15)))


T["100608"] = lambda: arms("b", S, 3, "NADADOURO", *(bar(y, 5.500, B, 2.200, 3) for y in (10, 21)), *pair(shell(R), 14, 55, 22), (shrimp_net(), 50, 57, 56), *(bar(y, 5.500, V, 2.200, 3) for y in (91, 102)), folds="looped")


def blue_millstone():
    """A blue millstone with a square hole. """
    return circle(0, 0, 15, B) + f'<circle r="15" fill="none" stroke="{K}" stroke-width=".8"/>' + path("M-3 -3H3V3H-3z", S, width=.6)


T["100609"] = lambda: arms("g", S, 4, "SALIR DE MATOS", (cross_of_twelve(R), 50, 19, 33), *pair(bunch(P, V), 18, 49, 32), (shrimp_net(), 50, 61, 38), (blue_millstone(), 50, 97, 30), folds="looped")


def razor_wheel_askew():
    """A gold wheel seen askew with white curved blades around it. 36 wide, 56 high."""
    from math import cos, sin, radians
    out = ""
    for a in range(20, 380, 45):
        x, y = 13 * cos(radians(a)), 22 * sin(radians(a))
        out += turned(path("M-2.500 1C-2.500 -4 0 -7 6 -7C3 -4 3 -2 3 1z", S, width=.5), a + 90, x, y)
    ring = lambda dx, w, col: f'<ellipse cx="{dx}" rx="12" ry="21" fill="none" stroke="{col}" stroke-width="{w}"/>'
    out += ring(3.500, 5, K) + ring(3.500, 3.800, G) + ring(0, 5, K) + ring(0, 3.800, G)
    for a in range(0, 360, 45):
        out += path(f"M0 0L{10.500 * cos(radians(a)):.1f} {19 * sin(radians(a)):.1f}", line=K, width=2.200) + path(f"M0 0L{10.500 * cos(radians(a)):.1f} {19 * sin(radians(a)):.1f}", line=G, width=1.200)
    return out + circle(0, 0, 3.200, G) + f'<circle r="3.200" fill="none" stroke="{K}" stroke-width=".5"/>'


def old_sword_down():
    """An old curved white sword with a gold hilt, its point down. 16 wide, 58 high."""
    return piece(S, [(-2.500, -16), (0, 4), (-2, 16), (5, 29)], [(5, 29), (5, 14), (4, 0), (2.500, -16)], width=.6) + path("M-8 -19C-5 -17 5 -17 8 -19L8 -16C5 -14.500 -5 -14.500 -8 -16z", G, width=.5) + path("M-1.500 -18H1.500V-27H-1.500z", G, width=.45) + circle(0, -28, 2.300, G) + f'<circle cy="-28" r="2.300" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M2 -27C8 -27 9 -22 7.500 -18", line=K, width=1.900) + path("M2 -27C8 -27 9 -22 7.500 -18", line=G, width=1)


T["100611"] = lambda: arms("Q ry", R, 4, "VILA DE SANTA CATARINA", (gold_apple(), 17, 20, 25), (shrimp_net(G), 50, 21, 34), (pear(G).replace(f'"{V}"', f'"{G}"'), 83, 20, 27), (old_sword_down(), 19, 72, 58), (razor_wheel_askew(), 50, 78, 62), (palm(S, 60, 17, 10), 83, 72, 54))
T["100619"] = lambda: arms("Q wb", B, 4, "UNIÃO DAS FREGUESIAS DE TORNADA E SALIR DO PORTO", (antique_open_crown(G), 50, 17, None, 40), (castle(S, B), 50, 56, None, 42), *pair(c.anchor(G), 14, 58, 30), (c.anchor(G), 50, 97, 30), scroll=S)


def shield_of_vidais():
    """A small pointed white shield with a blue cross to its edges. 28 wide, 32 high."""
    return path("M-13 -16H13V2C13 9 6 13 0 16C-6 13 -13 9 -13 2z", S, width=.7) + path("M-2.600 -16H2.600V-4.600H13V.600H2.600V14.800L0 16L-2.600 14.800V.600H-13V-4.600H-2.600z", B, width=.5)


def vine_of_vidais():
    """A white vine with roots, tendrils and seven leaves, three gold bunches. 92 wide, 80 high."""
    out = "".join(path(f"M{s} 32C{s * 6} 38 {s * 10} 36 {s * 16} 40C{s * 9} 41 {s * 5} 41 {s} 38z", S, width=.5) for s in (-1, 1))
    out += tube([(0, 38), (3, 26), (-2, 16), (1, 6)], [7, 5, 4.500, 4], S, .55)[0]
    boughs = ([(1, 8), (12, -2), (26, -4), (38, -12)], [(1, 8), (14, 0), (18, -14), (30, -26)], [(1, 8), (18, 2), (30, 8), (40, 14)], [(1, 8), (6, -8), (10, -20), (6, -30)])
    for s in (-1, 1):
        for p in boughs:
            out += tube([(s * x, y) for x, y in p], [3, 2.400, 1.800, 1.200], S, .45)[0]
    out += "".join(f'<g transform="translate({s * x} {y}) rotate({s * a}) scale({k})">{c.vine_leaf(S)}</g>' for s in (-1, 1) for x, y, a, k in ((42, -15, 60, 1.5), (34, -31, 30, 1.5), (43, 17, 100, 1.5), (9, -33, 10, 1.2)))
    return out + "".join(group(bunch(G, S), x, y, k) for x, y, k in ((-24, 20, .8), (24, 20, .8), (0, -14, .8)))


T["100615"] = lambda: arms("w", V, 3, "VIDAIS", (shield_of_vidais(), 50, 19, 32), (vine_of_vidais(), 50, 74, None, 86), folds="looped")
