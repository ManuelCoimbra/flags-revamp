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


# Leiria
def pine_of(crown=V, stem=V, nut=G):
    """A round-headed pine with roots and cones in its crown. 30 wide, 42 high."""
    out = tube([(0, 21), (0, 8), (-1, -4)], [4, 3, 2], stem, .5)[0] + path("M0 6C-4 2 -6 0 -8 -3M0 6C4 2 6 0 8 -3", line=K, width=2.400) + path("M0 6C-4 2 -6 0 -8 -3M0 6C4 2 6 0 8 -3", line=stem, width=1.400) + "".join(path(f"M{s} 18C{s * 4} 21 {s * 6} 20 {s * 10} 22C{s * 6} 23 {s * 3} 23 {s} 21z", stem, width=.45) for s in (-1, 1))
    out += path("M-14 -3C-18 -8 -14 -13 -11 -13C-11 -19 -3 -21 0 -19C4 -21 11 -19 11 -13C15 -13 18 -8 14 -3C9 0 4 -3 0 -2C-4 -3 -9 0 -14 -3z", crown, width=.7) + path("M-11 -10q3 2 5 0M6 -10q3 2 5 0M-3 -16q3 2 6 0M-3 -5q3 2 6 0", width=.5)
    return out + "".join(path(f"M{x} {y - 2.500}C{x + 2} {y - 1} {x + 2} {y + 1.500} {x} {y + 2.500}C{x - 2} {y + 1.500} {x - 2} {y - 1} {x} {y - 2.500}z", nut, width=.45) for x, y in ((-9, -6), (-6, -13), (0, -9), (6, -13), (9, -6)) if nut)


T["100901"] = lambda: arms("w", B, 3, "AMOR - LEIRIA", (gold_flat_pine(), 50, 46, None, 84), (heart(S), 19, 57, 28), (c.rose(G, R, V), 81, 57, 30), tide(90, [S, B, S], 3, 3))


def gold_daisy():
    """A gold daisy with stalk and two leaves. 22 wide, 32 high."""
    out = path("M0 0V16", line=K, width=2.400) + path("M0 0V16", line=G, width=1.400) + "".join(path(f"M0 14C{s * 3} 8 {s * 6} 10 {s * 10} 7C{s * 9} 13 {s * 5} 15 0 16z", G, width=.45) for s in (-1, 1))
    out += "".join(turned(path("M-1.700 0C-2.200 -5 -1.500 -9 0 -10.500C1.500 -9 2.200 -5 1.700 0z", G, width=.4), a, 0, -6) for a in range(0, 360, 24))
    return out + circle(0, -6, 3.400, G) + f'<circle cy="-6" r="3.400" fill="none" stroke="{K}" stroke-width=".55"/>'


def winding_dragon(fill=S, legs=True):
    """A dragon without hind legs, to the left: a long neck, one wing, its tail in a loop with a barb. 84 wide, 84 high."""
    pts = [(-9, -30), (1, -27), (2, -14), (-7, 0), (-8, 16), (4, 29), (20, 28), (27, 16), (19, 9), (13, 18), (24, 29), (37, 20), (39, 8)]
    out = piece(fill, [(-2, 2), (4, -8), (18, -14), (40, -13)], [(40, -13), (34, -8), (35, -3)], [(35, -3), (28, -4), (27, 2)], [(27, 2), (20, 0), (18, 6)], [(18, 6), (10, 4), (4, 10)], [(4, 10), (-2, 2)], width=.7) + strokes([(2, 0), (16, -8), (38, -12)], [(4, 3), (18, -3), (34, -4)], [(5, 6), (14, 1), (26, 1)], width=.55)
    out += path("M36 10L35 -1L39 3L44 0L42 10z", fill, width=.6) + tube(pts, [7, 8.500, 11, 15, 16, 13, 10, 8, 7, 6, 5, 4, 2.500], fill, .7)[0]
    out += strokes(*([(x - 2, y - 1.500), (x, y + .8), (x + 2, y - 1.500)] for x, y in ((0, -21), (2, -16), (-1, -12), (-3, -7), (1, -6), (-7, -2), (-3, -1), (-9, 5), (-5, 5), (-1, 5), (-9, 12), (-5, 12), (-1, 12), (-7, 19), (-3, 19), (1, 18), (-3, 25), (2, 24), (6, 28), (11, 26), (15, 29), (20, 25))), width=.5)
    if legs:
        for q in ([(-6, -2), (-16, -4), (-25, -10)], [(-9, 12), (-18, 10), (-26, 4)]):
            x, y = q[-1]
            out += tube(q, [6, 4, 3], fill, .55)[0] + path(f"M{x + 1} {y - 2}l-6 -2l3.500 2.500l-5 .5l5 1.500l-3 3l5 -1.500z", fill, width=.45)
    out += piece(fill, [(-4, -34), (-10, -40), (-16, -36)], [(-16, -36), (-22, -33), (-28, -33)], [(-28, -33), (-27, -30), (-19, -29)], [(-19, -29), (-24, -27), (-25, -25)], [(-25, -25), (-16, -23), (-6, -25)], [(-6, -25), (-2, -29), (-4, -34)], width=.65)
    return out + path("M-7 -37L-2 -44L-3 -34zM-11 -38L-10 -45L-7 -37z", fill, width=.55) + path("M-19 -28.500C-24 -29 -28 -27 -31 -23M-29 -25L-32 -26", line=K, width=.8) + circle(-13, -34, 1, K)


T["100902"] = lambda: arms("y", B, 3, "ARRABAL - LEIRIA", (turned(palm(G, 76, 17, 10), 8), 15, 55, 88), (winding_dragon(), 57, 61, None, 72), (gold_daisy(), 84, 18, 31))


T["100925"] = lambda: arms("w", V, 3, "BAJOUCA", *pair(gold_pine_with_boughs(), 23, 25, 42), (gold_pine_with_boughs(), 50, 94, 40), (jug(S), 50, 50, 37), folds="looped")


def birch():
    """A green birch with a wavy narrow crown and roots. 22 wide, 50 high."""
    return path("M-1.500 25C-4 24 -6 25 -8 23C-4 22 -2 21 -1.500 14C-8 15 -11 10 -9 5C-13 1 -11 -4 -9 -6C-12 -13 -6 -17 -4 -18C-3 -23 1 -25 3 -25C6 -22 5 -20 8 -18C12 -14 9 -10 10 -7C13 -3 11 2 9 4C11 9 7 15 1.500 14C2 21 4 22 8 23C6 25 4 24 1.500 25z", V, width=.65) + path("M0 14C1 4 -1 -6 1 -16M0 6C-3 2 -5 1 -6 -2M0 0C3 -4 5 -5 6 -9", width=.5)


def brick_kiln():
    """A red chimney on a red oven, gold fire in its mouth. 74 wide, 84 high."""
    out = path("M-36 42L-33 8H-10L-7 -42H7L10 8H33L36 42z", R, width=.75) + path("M-7.500 -35H7.500M-8 -28H8M-8.300 -21H8.300M-8.700 -14H8.700M-9.200 -7H9.200M-9.600 0H9.600M-10 8H10M-33.500 15H33.500M-34.200 22H34.200M-34.800 29H34.800M-35.500 36H35.500" + "".join(f"M{x + (i % 2) * 3.500} {-42 + i * 7}v7" for i in range(7) for x in (-3, 2)) + "".join(f"M{x + (i % 2) * 5} {8 + i * 7}v7" for i in range(4) for x in range(-28, 28, 10)), width=.5)
    out += path("M-11 42V30C-11 15 11 15 11 30V42z", G, width=.75)
    return out + path("M-7 42C-10 34 -4 32 -5 26C-1 28 0 30 0 33C3 30 2 26 5 24C4 29 9 32 7 37C9 37 8 40 7 42z", R, width=.45) + path("M-3 42C-5 37 -1 36 0 34C2 37 4 38 3 42z", G, width=.35)


def red_pine_cone():
    """A red cone on red needles. 20 wide, 24 high."""
    return cone_with_needles().replace(f'"{G}"', f'"{R}"')


T["100926"] = lambda: arms("r", S, 3, "BIDOEIRA DE CIMA", *pair(red_pine_cone(), 20, 17, 22), *pair(birch(), 20, 54, 48), (brick_kiln(), 50, 75, 84), folds="looped")
T["100907"] = lambda: arms("Q gw", S, 4, "CARANGUEJEIRA", (c.lis(V), 50, 21, 31), *pair(pine_of(V, "#9a6532", G), 20, 53, 58), (bunch(P, V), 50, 61, 32), *(bar(y, 5.500, B, 2.400, 3) for y in (92, 104)), folds="looped")
T["100941"] = lambda: arms("w", V, 3, "CARREIRA - LEIRIA", (c.lis(S), 50, 22, 32), *(bar(y, 7.300, col, 2, 3) for y, col in ((48, S), (55, B), (62, S))), *pair(cob(G, G), 25, 86, 32))


def saw_blade():
    """A broad white saw from the lower left to the upper right, its teeth below."""
    teeth = "".join(f"L{-90 + i * 5 + 3.500} 14L{-90 + i * 5 + 5} 8" for i in range(36))
    return f'<g transform="translate(47 47) rotate(-39)">{path(f"M-90 8{teeth}V-10H-90z", S, width=.7)}</g>'


def fishing_boat_of_pedrogao():
    """A white boat like a half moon, its stem high to the right, red planks. 66 wide, 40 high."""
    out = piece(S, [(-33, -1), (-18, 6), (6, 9), (24, -6)], [(24, -6), (30, -13), (29, -20)], [(29, -20), (36, -8), (30, 6)], [(30, 6), (24, 17), (8, 18)], [(8, 18), (-12, 19), (-26, 16)], [(-26, 16), (-33, 8), (-33, -1)], width=.7)
    return out + path("M-32 5C-14 13 12 14 28 0C31 -4 32 -9 31.500 -13C34 -6 32 0 29 6C16 18 -14 16 -30 9.500zM-28 14.500C-10 18.500 12 17.500 22 13C16 17 12 18 8 18C-6 18.600 -18 18 -26 16z", R, width=.5)


def cone_between_needles():
    """A big gold cone that hangs between long needles. 44 wide, 44 high."""
    out = "".join(path(f"M0 -14Q{x * .5:.1f} {-20 + abs(x) * .1:.1f} {x} {y}", line=G, width=1.200) for x, y in ((-21, -8), (-20, -14), (-17, -19), (-11, -21), (21, -8), (20, -14), (17, -19), (11, -21), (-17, -4), (17, -4)))
    out += piece(G, [(-3, -16), (-12, -12), (-12, 8), (0, 22)], [(0, 22), (12, 8), (12, -12), (3, -16)], [(3, -16), (-3, -16)], width=.7)
    return out + strokes(*([(-9 + max(0, i - 5) * 1.2, -8 + i * 4), (0, -13 + i * 5 + 3)] for i in range(7)), *([(9 - max(0, i - 5) * 1.2, -8 + i * 4), (0, -13 + i * 5 + 3)] for i in range(7)), [(-5, -14), (4, 14)], [(5, -14), (-4, 14)], width=.5)


T["100909"] = lambda: arms("w", B, 3, "COIMBRÃO - LEIRIA", saw_blade(), (cone_between_needles(), 23, 26, 44), (fishing_boat_of_pedrogao(), 65, 78, None, 62), tide(94, [S, V, S, V], 2.200, 3))


def apple_garland():
    """Two gold apple twigs whose feet cross. 84 wide, 76 high."""
    out = ""
    for s in (-1, 1):
        pts = [(s * x, y) for x, y in ((-9, 37), (14, 30), (32, 12), (37, -8), (28, -32))]
        out += path(f"M{pts[0][0]} 37C{s * 16} 32 {s * 48} 10 {s * 26} -34", line=K, width=2.600) + path(f"M{pts[0][0]} 37C{s * 16} 32 {s * 48} 10 {s * 26} -34", line=G, width=1.500)
        for x, y, a in ((12, 29, 40), (17, 26, -80), (22, 21, 20), (26, 16, -110), (30, 9, 0), (33, 2, -130), (34, -6, -20), (34, -14, -150), (32, -22, -40), (29, -29, -170), (26, -34, -100)):
            out += d.leaf(s * x, y, a if s > 0 else 180 - a, 11, 4, G, .5)
        out += "".join(circle(s * x, y, 3.400, G) + f'<circle cx="{s * x}" cy="{y}" r="3.400" fill="none" stroke="{K}" stroke-width=".55"/>' for x, y in ((25, 25), (36, 9), (24, 4), (27, -14), (38, -17)))
    return out


def water_wheels_on_waves():
    """Two narrow white waves with three black water wheels on them."""
    return "".join(bar(y, 5, S, 2.200, 3) for y in (95, 106)) + "".join(f'<g transform="translate({x} 99) scale(.62)">{c.mill(K, 8)}</g>' for x in (25, 50, 75))


T["100913"] = lambda: arms("Q wb", B, 4, "VILA DE MACEIRA", (apple_garland(), 50, 45, None, 84), (c.lis(G), 50, 40, 58), water_wheels_on_waves())


def red_winged_serpent():
    """A red serpent with a wing, its tail in a loop."""
    return winding_dragon(R, False)


T["100934"] = lambda: arms("b", S, 3, "UNIÃO DAS FREGUESIAS DE MARRAZES E BAROSA", *pair(sails(B, K), 21, 20, 29), (red_winged_serpent(), 50, 51, None, 38), *pair(leafy_tree(V, w=60, high=74, leaves=100, seed=3, long=8, thick=4), 20, 66, 36), tide(88, [B, S, B, S], 2.400, 3), scroll=S)


def flaming_heart():
    """A red heart with small flames above it. 26 wide, 32 high."""
    flames = path("M-7 -4C-11 -8 -10 -12 -11 -15C-7 -14 -6 -11 -5 -9C-6 -14 -3 -17 -3 -21C1 -18 1 -13 1 -10C2 -13 4 -15 4 -18C7 -15 6 -11 6 -9C7 -11 9 -13 11 -14C11 -10 11 -7 7 -4z", R, width=.6) + path("M-4 -4C-6 -8 -4 -9 -3 -12C-1 -9 0 -8 1 -6C2 -8 3 -9 4 -11C5 -8 5 -6 4 -4z", G, width=.45)
    return flames + group(heart(R), 0, 5, .78)


def king_cob():
    """A red cob upright, its green leaves curled at both sides. 40 wide, 56 high."""
    out = piece(R, [(-6, 14), (-7, -12), (-5, -26), (0, -28)], [(0, -28), (5, -26), (7, -12), (6, 14)], [(6, 14), (-6, 14)], width=.7) + path("M-3 -26V12M0 -27V12M3 -26V12" + "".join(f"M-6 {y}H6" for y in range(-22, 14, 4)), width=.45)
    for s in (-1, 1):
        out += piece(V, [(0, 27), (s * 8, 24), (s * 10, 10), (s * 16, 7)], [(s * 16, 7), (s * 22, 10), (s * 16, 16)], [(s * 16, 16), (s * 21, 16), (s * 22, 6), (s * 16, 2)], [(s * 16, 2), (s * 6, 1), (s * 7, 14), (0, 18)], [(0, 18), (0, 27)], width=.6)
    return out + path("M-1.500 24H1.500V30H-1.500z", V, width=.5)


T["100915"] = lambda: arms("r", G, 3, "MILAGRES", (flaming_heart(), 50, 17, 31), *pair(pine_of(V, V, None), 20, 47, 50), mound(80, 124, V, 24, 52), mound(80, 124, V, 76, 52), (king_cob(), 50, 61, 52), tide(100, [S, B, S], 2.400, 3), folds="looped")
T["100935"] = lambda: arms("Q yp", P, 4, "UNIÃO DAS FREGUESIAS DE MONTE REAL E CARVIDE", (c.lis(G), 50, 17, 27), (white_plain_pillory(), 50, 70, 68), (fountain_with_jets(), 17, 57, 34), (half_open_wheel(), 83, 57, 30), scroll=S)


def white_plain_pillory():
    """A plain white pillory with a rounded head on steps. 32 wide, 70 high."""
    return path("M-3.500 24L-3 -26C-4 -28 -4 -31 -2 -33H2C4 -31 4 -28 3 -26L3.500 24z", S, width=.65) + path("M-5 24H5V27H-5zM-9 27H9V30H-9zM-14 30H14V34H-14z", S, width=.6) + path("M-3 -26H3M-1 -22V20", width=.45)


def half_open_wheel():
    """A gold horizontal mill wheel with paddles, seen from above. """
    return c.mill(G, 8)


def dark_mill_tower():
    """A black round tower with white joints, a domed top and a cross. 28 wide, 56 high."""
    out = path("M-14 28V17H-11L-9 -14H-11V-18C-7 -24 7 -24 11 -18V-14H9L11 17H14V28zM-.8 -22V-28H.8V-22zM-2.500 -26.500H2.500V-25H-2.500z", K, width=.3)
    out += path("M-11 -14H11M-9.500 -8H9.500M-9.800 -2H9.800M-10.200 4H10.200M-10.600 10H10.600M-14 17H14M-14 22.500H14" + "".join(f"M{x + (i % 2) * 3.500} {-14 + i * 6}v6" for i in range(5) for x in (-5, 2)) + "M-10 17V22.500M10 17V22.500M-7 22.500V28M8 22.500V28", line=S, width=.6)
    return out + path("M-6 -4V-10H-3.500V-4zM3.500 -4V-10H6V-4z", S, width=.4) + path("M-3 28V23C-3 19.500 3 19.500 3 23V28z", S, width=.45)


T["100942"] = lambda: arms("w", G, 3, "MONTE REDONDO - LEIRIA", (dark_mill_tower(), 50, 35, 62), mound(62, 100, V, 50, 62), tide(93, [S, B, S], 2.600, 3))


def nettle_twigs():
    """Two green twigs of nettle whose feet cross. 88 wide, 36 high."""
    one = path("M-9 17C10 12 26 2 40 -14", line=V, width=1.900) + "".join(d.leaf(x, y, a, 13, 5, V, .55) + path(f"M{x} {y}l0 0", width=.3) for x, y, a in ((10, 9, -75), (12, 8, 45), (19, 3, -80), (21, 2, 35), (28, -4, -90), (30, -6, 25), (37, -11, -110), (38, -12, 5), (40, -14, -50)))
    return M(one) + one


def purple_daisy():
    """A purple flower with many petals and a gold heart. 28 wide."""
    return "".join(turned(path("M-2 -3C-3.200 -8 -2.500 -12 0 -14C2.500 -12 3.200 -8 2 -3z", P, S, .45), a) for a in range(0, 360, 24)) + circle(0, 0, 3.600, G) + f'<circle r="3.600" fill="none" stroke="{K}" stroke-width=".6"/>'


T["100943"] = lambda: arms("g", S, 3, "ORTIGOSA", *pair(purple_daisy(), 19, 17, 28), (pine_of(V, "#9a6532", G), 50, 47, 68), (nettle_twigs(), 50, 80, None, 86), tide(96, [B, S, B], 2.600, 3), folds="looped")
T["100937"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS DE\n=PARCEIROS E AZOIA", *pair(bunch(P, V), 18, 20, 28), (pine_of_pinheiro().replace(f'"{K}"', f'"{K}"'), 50, 51, 74), tide(92, [B, S, B], 2.800, 3), scroll=S)


def seven_arrows():
    """Seven green arrows in a sheaf, points down, tied red. 34 wide, 42 high."""
    one = path("M-.9 -19H.9V16H-.9zM0 21L-3 14L0 15.500L3 14z", V, width=.4) + path("M-.9 -12L-3.500 -15V-21L0 -18L3.500 -21V-15L.9 -12z", V, width=.4)
    return "".join(turned(one, a) for a in (-54, 54, -36, 36, -18, 18, 0)) + path("M-16 -4L-9 0L-13 2H13L9 -1L16 -3L12 2.500H-9z", R, width=.4) + path("M-5 -1.800H5V1.800H-5z", R, width=.5)


def purple_bridge():
    """A purple bridge of three arches with white joints, from side to side."""
    out = path("M-2 57H31V54H37V57H63V54H69V57H102V96H73C73 76 97 74 98 96H64V96H64C64 72 36 72 36 96H27C27 74 3 76 2 96H-2z", P, width=.6)
    return path("M-2 56H31V53H38V56H62V53H69V56H102V99H98C98 67 73 67 73 99H63C63 67 37 67 37 99H27C27 67 2 67 2 99H-2z", P, width=.7) + path("M-2 61H102M-2 66H102M-2 71H102M-2 76H12M18 76H45M55 76H82M88 76H102M27 81H37M63 81H73M27 86H37M63 86H73M27 91H37M63 91H73" + "".join(f"M{x + (i % 2) * 6} {56 + i * 5}v5" for i in range(3) for x in range(2, 102, 12)) + "M20 71V76M32 71V81M44 71V76M56 71V76M68 71V81M80 71V76M32 86V91M68 86V91", line=S, width=.7)


T["100921"] = lambda: arms("b", S, 3, "REGUEIRA DE PONTES", (seven_arrows(), 28, 26, 40), (bell(R, B), 73, 27, 38), tide(92, [B, S, B, S], 2.200, 3), purple_bridge())


def chestnut_red():
    """A chestnut with a red trunk and red fruits, green leaves. """
    tree = leafy_tree(V, stem=R, w=52, high=68, leaves=130, seed=7, long=8, thick=4.500)
    return tree + "".join(circle(x, y, 2, R) + f'<circle cx="{x}" cy="{y}" r="2" fill="none" stroke="{K}" stroke-width=".4"/>' for x, y in ((-15, -46), (-10, -52), (-9, -43), (-3, -58), (-3, -48), (5, -55), (6, -45), (12, -50), (14, -44), (0, -40)))


T["100944"] = lambda: arms("g", G, 3, "SOUTO DA CARPALHOSA", (c.lis(B), 50, 25, 44), *pair(chestnut_red(), 25, 72, 54))


# Nazaré
def apple_tree_red_fruit():
    """A gold apple tree with a full crown and red apples. 60 wide, 70 high."""
    return leafy_tree(G, w=64, high=70, leaves=130, seed=11, long=9, thick=5) + "".join(circle(x, y, 3, R) + f'<circle cx="{x}" cy="{y}" r="3" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((-20, -46), (-13, -54), (-11, -44), (-3, -60), (-2, -50), (7, -57), (8, -46), (16, -52), (20, -44), (0, -41)))


def three_silver_ears():
    """Three white ears of wheat whose stalks cross. 34 wide, 40 high."""
    return "".join(turned(c.ear(S, stalk=20, beard=6, n=7), a, 0, 6) for a in (-32, 32, 0))


T["101101"] = lambda: arms("y", B, 3, "FAMALICÃO - NAZARÉ", *pair(three_silver_ears(), 15, 64, 36), (apple_tree_red_fruit(), 50, 46, 80), tide(90, [S, V, S, V], 2.400, 3))


def stepped_bend():
    """A black bend whose edges are cut in steps, from the upper left."""
    x, y = -2, -2
    top, low = [], []
    for i in range(11):
        top += [(x + i * 11 + 12, y + i * 7.3), (x + i * 11 + 12, y + i * 7.3 + 7.3)]
        low += [(x + i * 11 - 10, y + i * 7.3 + 8), (x + i * 11 - 10, y + i * 7.3 + 15.3)]
    pts = top + low[::-1]
    return path("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "z", K, width=.3)


def boat_of_nazare():
    """The boat of Nazaré from the front: a high black stem, blue planks edged with gold, green gunwales. 60 wide, 50 high."""
    out = ""
    for s in (-1, 1):
        out += path(f"M0 -14C{s * 8} 2 {s * 18} 9 {s * 30} 10L{s * 24} 25H0z", G, width=.65) + path(f"M{s * 2} -5C{s * 9} 7 {s * 18} 11.500 {s * 27.500} 12.500L{s * 26} 16C{s * 16} 15 {s * 8} 10 {s * 2} 1z", V, width=.45) + path(f"M{s * 2} 4C{s * 8} 12 {s * 16} 17 {s * 25} 18.500L{s * 22} 25H{s * 2}z", B, width=.5) + circle(s * 10, 17.500, 1.500, G)
    return out + path("M0 -25C2 -14 3 -4 5 6L3.500 25H-3.500L-5 6C-3 -4 -2 -14 0 -25z", K, width=.3)


T["101102"] = lambda: arms("g", S, 3, "FREGUESIA DE NAZARÉ", stepped_bend(), (boat_of_nazare(), 50, 73, 46), tide(91, [V, S, V, S], 2.400, 3))
T["101103"] = lambda: arms("Q gw", V, 4, "VALADO DOS FRADES", wavy_band([S], 13, 2.600, 4, 47, (50, 52)), *((c.lis(G), x, y, 25) for x, y in ((55, 16), (84, 16), (84, 46))), *((cob(G, G), x, y, 28) for x, y in ((16, 54), (28, 86), (56, 96))))


# Óbidos
def plait_of_bramble():
    """Two green bramble twigs that cross again and again, purple berries. 22 wide, 52 high."""
    from math import sin, pi
    line_ = lambda s: "M" + "L".join(f"{s * 7 * sin(t * pi / 13):.1f} {26 - t:.1f}" for t in range(0, 53))
    out = "".join(path(line_(s), line=K, width=2.600) + path(line_(s), line=V, width=1.700) for s in (-1, 1))
    out += "".join(path(f"M{x} {y}l{a} {b}", line=V, width=1) for x, y, a, b in ((-7, 19, -2.500, -1), (7, 14, 2.500, -1), (-7, 7, -2.500, 1), (7, -6, 2.500, 1), (-7, -13, -2.500, -1), (7, -19, 2.500, 1), (-5, -3, -2, 1), (5, 3, 2, 1)))
    out += "".join(d.leaf(x, y, a, 8, 3.600, V, .5) for x, y, a in ((-7, 15, 190), (7, 21, -20), (-7, -8, 170), (7, -14, 0), (-6, -24, -150), (6, -25, -30), (6, 5, 10), (-6, 3, 200)))
    return out + "".join(group("".join(circle(a, b, 1.300, P) for a, b in ((0, 0), (-1.800, .5), (1.800, .5), (-.9, 2), (.9, 2), (0, 3.400))) , x, y, 1.150) for x, y in ((0, 17), (0, -8), (-9, 8), (9, -6), (0, 5), (0, -21)))


T["101202"] = lambda: arms("Q bw", S, 3, "AMOREIRA - ÓBIDOS", path("M-2 72C12 72 28 84 38 94C46 102 54 102 62 94C72 84 88 72 102 72V124H-2z", V, width=.7), circle(50, 23, 18, K) + group(c.rose(G, R, V), 50, 23, 1.35), *pair(fountain(), 20, 54, 32), (plait_of_bramble(), 50, 69, 56))


def red_long_vase():
    """A red vase with a wide belly and a small mouth. 32 wide, 56 high."""
    return gold_vase().replace(f'"{G}"', f'"{R}"')


def bramble_frame():
    """Two green bramble twigs that rise at both sides and meet above, purple berries. 96 wide, 86 high."""
    half = "M30 42C24 28 44 24 40 8C36 -6 48 -12 42 -26C36 -38 22 -36 4 -39"
    from math import hypot
    out = path(half, line=K, width=2.600) + path(half, line=V, width=1.700)
    pts = ((29, 38), (31, 29), (38, 22), (41, 12), (38, 2), (41, -8), (44, -17), (41, -28), (33, -34), (23, -36), (13, -38), (5, -39))
    out += "".join(d.leaf(x, y, a, 9, 4, V, .5) for (x, y), a in zip(pts, (20, 160, 30, 200, 20, 190, 10, 170, -60, 80, -80, 70))) + "".join(d.leaf(x + .5, y - 3, a, 8, 3.600, V, .5) for (x, y), a in zip(pts, (150, 0, 200, 10, 170, 10, 200, -30, 100, -100, 100, -110)))
    berry = "".join(circle(a, b, 1.300, P) for a, b in ((0, 0), (-1.800, .5), (1.800, .5), (-.9, 2), (.9, 2), (0, 3.400)))
    out += "".join(group(berry, x, y, 1.200) for x, y in ((35, 14), (45, 2), (36, -14), (30, -30), (14, -33), (36, 32)))
    return M(out) + out


T["101201"] = lambda: arms("b", G, 3, "A DOS NEGROS", (bramble_frame(), 50, 47, None, 92), (red_long_vase(), 50, 57, 56), tide(89, [B, S, B, S, B], 2.200, 3), folds="looped")


def crossed_whitewash_brushes():
    """Two white brushes for whitewash, crossed. 34 wide, 26 high."""
    one = path("M-1.500 -6H1.500V18H-1.500z", S, width=.5) + path("M-6.500 -6V-11C-6.500 -15 6.500 -15 6.500 -11V-6z", S, width=.55) + path("M-6.500 -8.500H6.500M-4 -13V-8.500M-1.300 -14V-8.500M1.300 -14V-8.500M4 -13V-8.500", width=.45)
    return turned(one, 48) + turned(one, -48)


def gold_jay():
    """A gold jay with black wings and tail, to the left. 44 wide, 42 high."""
    out = path("M-3 9L-8 17M-8 17H-14M-8 17L-12 19.500M-8 17L-5 19M2 11L-1 18M-1 18H-6M-1 18L2 20", line=K, width=2) + path("M-3 9L-8 17M-8 17H-14M-8 17L-12 19.500M-8 17L-5 19M2 11L-1 18M-1 18H-6M-1 18L2 20", line=G, width=1.100)
    out += piece(G, [(6, 6), (14, 10), (20, 20)], [(20, 20), (14, 22), (10, 18)], [(10, 18), (6, 12), (2, 8)], [(2, 8), (6, 6)], width=.6) + path("M10 12L15 10M12 16L18 14.500M14 19L20 18", line=K, width=1.600)
    out += piece(G, [(-16, -10), (-15, -18), (-7, -18)], [(-7, -18), (2, -16), (8, -4), (10, 8)], [(10, 8), (4, 12), (-6, 11)], [(-6, 11), (-15, 6), (-12, -4)], [(-12, -4), (-14, -7), (-16, -10)], width=.65)
    out += piece(K, [(-4, -8), (4, -8), (12, 2), (17, 13)], [(17, 13), (10, 12), (2, 8)], [(2, 8), (-4, 2), (-4, -8)], width=.3) + strokes([(-1, -4), (6, 0), (13, 10)], [(-2, 0), (4, 4), (9, 10)], line=G, width=.9)
    return out + path("M-15 -14L-20 -10L-14 -10z", K, width=.3) + circle(-11, -13.500, 1.100, K)


T["101208"] = lambda: arms("Q yg", V, 4, "GAEIRAS", (sails(S, G), 50, 25, 42), (crossed_whitewash_brushes(), 20, 60, 25), (bunch(G, S), 80, 60, 28), (gold_jay(), 52, 88, 40), folds="looped")


def bezant_shield(rows, k=1, edge=None):
    """A small blue shield with white bezants in rows. 24 wide, 28 high."""
    out = path("M-12 -13C-8 -13 -4 -14 0 -15C4 -14 8 -13 12 -13V0C12 8 6 12 0 15C-6 12 -12 8 -12 0z", B, edge or K, 1.500 if edge else .7)
    high = 21 / len(rows)
    for i, n in enumerate(rows):
        out += "".join(circle((j - (n - 1) / 2) * 5.800, -9 + i * high, 2, S) + f'<circle cx="{(j - (n - 1) / 2) * 5.8:.1f}" cy="{-9 + i * high:.1f}" r="2" fill="none" stroke="{K}" stroke-width=".4"/>' for j in range(n))
    return out


def black_pillory_of_obidos():
    """A black turned pillory with white lines, on steps. 32 wide, 60 high."""
    return path("M-3 19L-2.600 -22H2.600L3 19zM-4 -22V-25H4V-22zM-3 -25V-30H3V-25zM-5 19H5V22H-5zM-9 22H9V25.500H-9zM-14 25.500H14V30H-14z", K, width=.3) + path("".join(f"M-2.800 {y}L2.800 {y - 3}" for y in range(-16, 20, 4)) + "M-4 -22H4M-3 -25H3M-5 19H5M-9 22H9M-14 25.500H14", line=S, width=.65)


def aqueduct_of_obidos():
    """A black wall with white joints and three gold arches at the foot."""
    out = path("M-2 80H102V124H77V104C77 94 61 94 61 104V124H58V104C58 94 42 94 42 104V124H39V104C39 94 23 94 23 104V124H-2z", K, width=.3)
    return out + path("M-2 85H102M-2 90H102M-2 95H24M38 95H43M57 95H62M76 95H102M-2 100H22M78 100H102M5 105H22M78 105H95" + "".join(f"M{x + (i % 2) * 5} {80 + i * 5}v5" for i in range(2) for x in range(3, 102, 10)) + "M5 90V95M15 90V95M85 90V95M95 90V95M10 95V100M90 95V100M16 100V105M84 100V105", line=S, width=.6)


T["101210"] = lambda: arms("b", G, 4, "SANTA MARIA, SÃO PEDRO E SOBRAL DA LAGOA", *pair(c.crescent(R), 16, 15, 19), (bezant_shield((2, 3, 3, 2, 1)), 50, 14, 22), *pair(cork_tree_bare(), 20, 55, 44), (black_pillory_of_obidos(), 50, 53, 52), aqueduct_of_obidos(), scroll=S)
T["101203"] = lambda: arms("y", K, 3, "OLHO MARINHO - ÓBIDOS", *pair(c.crescent(S), 18, 20, 25), (bezant_shield((2, 3, 3, 2, 1), edge=S), 50, 19, 31), *pair(fountain(), 18, 54, 24), (fountain(), 50, 94, 24), (doe(G), 50, 58, 42))


T["101209"] = lambda: arms("y", V, 3, "USSEIRA - ÓBIDOS", *pair(c.crescent(S), 18, 17, 22), (bezant_shield((2, 3, 3, 2, 1), edge=S), 50, 17, 25), (apple_tree_red_fruit(), 50, 65, 74), (path("M0 -4C-3 2 -8 4 -10 9M0 -4C-1 4 -3 6 -3 12M0 -4C1 4 3 6 4 12M0 -4C4 2 8 4 11 9M0 -4C-1 6 1 8 0 14", line=S, width=1.700), 50, 107, 15), *pair(M(c.bear("#a8692c", R)), 25, 80, 48))


def oars_on_white():
    """Two black oars crossed, tied red. 24 wide, 62 high."""
    one = path("M-1.300 0H1.300V31H-1.300zM-3.600 0C-4.200 -10 -4 -22 -3 -31H3C4 -22 4.200 -10 3.600 0z", K, width=.3)
    return turned(one, 17) + turned(one, -17) + path("M-8 3C-4 0 4 0 8 3L12 8L7 7C3 5 -3 5 -7 7L-12 8z", R, width=.5)


T["101207"] = lambda: arms("Q gw", S, 3, "VAU", *(bar(y, 11.700, V, 2.200, 3) for y in (17.500, 41, 64.300, 87.700, 111)), path("M35 -2H65V122H35z", S, width=.7), (bezant_shield((3, 2, 3, 2)), 50, 23, 31), (oars_on_white(), 50, 78, 62), *pair(c.crescent(R), 17, 15, 22), folds="looped")


# Pombal
def bull_dart_and_fork():
    """A black dart with blue and red paper frills over a red fork on a black shaft. 66 wide, 40 high."""
    fork = path("M-1.600 -10H1.600V34H-1.600z", K, width=.3) + path("M-1.800 -10V-16C-8 -17 -8 -23 -8 -29L-6 -31L-4.500 -28C-4.500 -23 -3 -20 0 -20C3 -20 4.500 -23 4.500 -28L6 -31L8 -29C8 -23 8 -17 1.800 -16V-10z", R, width=.55)
    dart = path("M-1.400 -32H1.400V26H-1.400zM-1.400 26L0 36L1.400 26zM-4 27L0 36L-1.400 26z", K, width=.3) + "".join(path(f"M-1.400 {y}L-5.500 {y - 2}L-4.500 {y}L-5.500 {y + 1.500}L-1.400 {y + 3}H1.400L5.500 {y + 1.5}L4.500 {y}L5.500 {y - 2}L1.400 {y}z", B if y < 0 else R, width=.35) for y in range(-26, 22, 4))
    return turned(fork, 58) + turned(dart, -58)


T["101501"] = lambda: arms("Q by", G, 4, "ABIUL", (crown_of_mary().replace(f'"{G}"', f'"{R}"').replace("#n", R), 50, 18, 30), mound(80, 124, V, 18, 40), mound(80, 124, V, 82, 40), mound(72, 124, V, 50, 46), (bull_dart_and_fork(), 50, 53, None, 66), tide(101, [S, B, S], 2.400, 3), folds="looped")


def engine_bands():
    """The red bands and lines of the engine."""
    return path("M-26 -28V-13M-13 -28V-13M0 -28V-13M-30 -13H16", line=R, width=1.800)


T["101520"] = lambda: arms("w", V, 3, "ALBERGARIA DOS DOZE", path("M50 9L96 30L93 37L50 17.500L7 37L4 30z", G, width=.7), (white_engine() + engine_bands(), 50, 53, None, 70), (pitcher(G), 50, 94, 36))


def slender_pine():
    """A green pine with tufts on its boughs, roots, gold cones."""
    return pine_of_pinheiro().replace(f'"{K}" stroke="{S}"', f'"{G}" stroke="{K}"')


T["101503"] = lambda: arms("b", S, 3, "ALMAGREIRA - POMBAL", (hoe_blade(B), 22, 19, 25), (hoe_blade(R), 73, 88, 25), (slender_pine(), 21, 77, 46), (slender_pine(), 50, 53, 46), (slender_pine(), 80, 27, 46))


def green_torch():
    """A green torch with red and gold fire. 14 wide, 78 high."""
    return path("M-5 -14H5L3 39H-3zM-6.500 -14V-18H6.500V-14z", V, width=.65) + path("M-6 -18C-10 -26 -3 -28 -4 -38C1 -35 2 -31 1 -28C4 -30 4 -32 4 -34C9 -28 8 -22 5 -18z", R, width=.55) + path("M-3 -18C-5 -23 -1 -25 -1 -30C3 -26 4 -22 2.500 -18z", G, width=.45) + path("M-2.500 -10L-1.500 36M2.500 -10L1.500 36", width=.45)


def trefoil_leaf():
    """A green trefoil with its stalk. 26 wide, 30 high."""
    lobe = path("M0 0C-4 -3 -9 -7 -8 -12C-7 -16 -2 -16 0 -13C2 -16 7 -16 8 -12C9 -7 4 -3 0 0z", V, width=.6)
    return path("M0 0C0 6 1 10 3 15", line=K, width=2.800) + path("M0 0C0 6 1 10 3 15", line=V, width=1.700) + turned(lobe, 0) + turned(lobe, 108) + turned(lobe, -108)


def flat_mill_wheel_red():
    """A red water wheel with paddles. """
    return c.mill(R, 10)


T["101504"] = lambda: arms("g", S, 3, "CARNIDE - POMBAL", *pair(trefoil_leaf(), 23, 21, 30), (green_torch(), 50, 47, 76), *pair(flat_mill_wheel_red(), 23, 60, 36), *(bar(y, 5.500, B, 2.400, 3) for y in (92, 104)), folds="looped")


# Pombal, second part
def needles(x, y, a, long=7, n=5, spread=100):
    """A tuft of green needles that points to a (0 = up)."""
    return "".join(turned(path(f"M-.7 0C-1 {-long * .5} -.6 {-long * .8} 0 {-long}C.6 {-long * .8} 1 {-long * .5} .7 0z", V, width=.3), a + (i / (n - 1) - .5) * spread, x, y) for i in range(n))


def twiggy_pine():
    """A slender green pine whose boughs rise at both sides, tufts of needles, roots. 28 wide, 40 high."""
    out = tube([(0, 19), (0, 0), (0, -14)], [3.200, 2.400, 1.400], V, .45)[0] + "".join(path(f"M{s * .5} 17C{s * 4} 19 {s * 7} 18 {s * 11} 20C{s * 6} 21 {s * 3} 21 {s * .5} 20z", V, width=.4) for s in (-1, 1))
    for y, w in ((8, 10), (-1, 10), (-8, 6)):
        for s in (-1, 1):
            out += tube([(0, y), (s * w * .6, y - 2), (s * w, y - 6)], [2.200, 1.800, 1.200], V, .4)[0] + needles(s * w, y - 5, s * 25, 8) + needles(s * w * .6, y - 2, s * 35, 6, 4, 80)
    return out + needles(0, -13, 0, 8, 6, 130)


def sedge():
    """A green stalk of sedge that bends to the right, with buds and narrow leaves. 22 wide, 46 high."""
    out = path("M9 23C-2 14 -8 -2 -9 -22", line=V, width=1.800) + "".join(d.leaf(x, y, a, 13, 1.900, V, .45) for x, y, a in ((6, 21, 170), (3, 19, -65), (-2, 13, 200), (-3, 11, -60), (-7, 1, -65), (-8, -8, -70), (-9, -20, -80)))
    return out + "".join(path(f"M{x} {y}L{x + dx} {y - 5}", line=V, width=.9) + circle(x + dx, y - 6, 1.700, V) for x, y, dx in ((-1, 15, -6), (-5, 7, -5), (-7, 0, -4), (-8, -7, -4), (-9, -14, -4)))


T["101505"] = lambda: arms("w", S, 3, "CARRIÇO - POMBAL", rect(-2, -2, 104, 40, B, .7), (c.sun(G, visage=False), 50, 19, 34), *pair(M(sedge()), 13, 65, 46), *((twiggy_pine(), x, y, 33) for x, y in ((31, 61), (50, 68), (69, 61))), tide(89, [V, S, V, S, V], 2, 3))


def saw_horse():
    """A gold trestle with a trunk that is being sawn, a white frame saw before its end. 88 wide, 58 high."""
    out = "".join(path(f"M{x} {y}L{x + dx} {y + h}L{x + dx + 4} {y + h}L{x + 4} {y}z", G, width=.6) for x, y, dx, h in ((-20, -2, 2, 23), (12, -16, 10, 36)))
    out += path("M-42 24L-41 19L-22 10L36 -20L41 -12L-18 17z", G, width=.7) + f'<ellipse cx="38.500" cy="-16" rx="4" ry="6" transform="rotate(-28 38.500 -16)" fill="{G}" stroke="{K}" stroke-width=".7"/><ellipse cx="38.500" cy="-16" rx="2" ry="3.200" transform="rotate(-28 38.500 -16)" fill="none" stroke="{K}" stroke-width=".5"/>'
    out += "".join(path(f"M{x} {y}L{x - dx} {y + h}L{x - dx + 4} {y + h}L{x + 4} {y}z", G, width=.6) for x, y, dx, h in ((-17, -4, 9, 28), (18, -22, 12, 46))) + path("M-38 20L36 -17M-30 18L-4 5M4 1L26 -10", width=.45)
    frame = path("M22 -28H44V22H22zM25.500 -24.500V18.500H40.500V-24.500z", S, width=.65, more=' fill-rule="evenodd"') + path("M31 -24.500H34.500V18.500H31" + "".join(f"L28.500 {y}L31 {y - 2.5}" for y in range(16, -24, -5)) + "z", S, width=.45)
    return out + frame


T["101521"] = lambda: arms("Q yg", V, 4, "GUIA - POMBAL", *((cone_with_needles(), x, 20, 25) for x in (18, 50, 82)), (saw_horse(), 50, 61, None, 88), *(bar(y, 5.500, S, 2.200, 3) for y in (97, 108)), folds="looped")


def round_mat():
    """A round green mat of plaited rushes, rings of loops. 36 wide."""
    out = "".join(circle(14.500 * cos_(a), 14.500 * sin_(a), 3.600, V) + f'<circle cx="{14.5 * cos_(a):.1f}" cy="{14.5 * sin_(a):.1f}" r="3.600" fill="none" stroke="{K}" stroke-width=".5"/><circle cx="{14.5 * cos_(a):.1f}" cy="{14.5 * sin_(a):.1f}" r="1.300" fill="{G}" stroke="{K}" stroke-width=".35"/>' for a in range(0, 360, 30))
    out += circle(0, 0, 12, V) + f'<circle r="12" fill="none" stroke="{K}" stroke-width=".5"/>' + "".join(circle(8.500 * cos_(a), 8.500 * sin_(a), 1.200, G) for a in range(15, 375, 30))
    return out + f'<circle r="5.500" fill="none" stroke="{K}" stroke-width=".5"/><circle r="2.200" fill="{G}" stroke="{K}" stroke-width=".5"/>'


def cos_(a):
    from math import cos, radians
    return cos(radians(a))


def sin_(a):
    from math import radians, sin
    return sin(radians(a))


T["101522"] = lambda: arms("b", G, 3, "ILHA - POMBAL", wavy_band([B, S, B, S, B], 5, 2, 5, 45, (52, 44)), (round_mat(), 78, 24, 36), (pine_of_pinheiro(), 28, 81, 58))


def crown_with_purple():
    """A closed royal crown in gold, lined with purple. 40 wide, 34 high."""
    return path("M-14 6C-16 -8 16 -8 14 6z", P, width=.5) + closed_crown(G)


T["101506"] = lambda: arms("Q yb", G, 4, "LOURIÇAL", (crown_with_purple(), 50, 22, 32), *pair(c.ear(V, stalk=12, beard=4, n=9), 16, 34, 38), (c.ear(V, stalk=12, beard=4, n=9), 50, 62, 38), (crossed_laurels(), 50, 85, None, 82))


def crossed_laurels():
    """Two green laurel twigs, their feet crossed and tied blue. 84 wide, 44 high."""
    one = path("M-7 20C10 16 28 4 38 -18", line=V, width=1.800) + "".join(d.leaf(x, y, a, 12, 4.500, V, .5) for x, y, a in ((8, 14, -95), (11, 13, 20), (17, 9, -105), (20, 7, 10), (25, 2, -115), (28, -1, 0), (31, -6, -125), (34, -10, -10), (37, -15, -140), (38, -17, -65)))
    return M(one) + one + path("M0 15C-10 6 -14 16 -2 17L-8 25M0 15C10 6 14 16 2 17L8 25", line=B, width=1.900) + path("M-3 13H3V18.500H-3z", B, width=.5)


T["101523"] = lambda: arms("p", G, 3, "MATA MOURISCA", (purple_lion(), 50, 21, None, 46), *((twiggy_pine(), x, 62, 44) for x in (18, 50, 82)), tide(90, [B, S, B], 2.600, 3))


def purple_lion():
    """A purple lion that walks to the left, red tongue and claws."""
    return lion_that_walks().replace(f'"{S}"', f'"{P}"')


def bent_tile():
    """A white hollow roof tile seen from its end. 28 wide, 26 high."""
    return path("M-14 13C-11 2 -9 -8 -6 -12C-3 -14 3 -14 6 -12C9 -8 11 2 14 13L9 11C7 3 -7 3 -9 11z", S, width=.7) + path("M-13 11C-9 2 9 2 13 11", width=.5)


def car_wheel():
    """A gold steering wheel with three spokes. 38 wide."""
    out = f'<circle r="16" fill="none" stroke="{K}" stroke-width="5.200"/><circle r="16" fill="none" stroke="{G}" stroke-width="3.800"/>'
    return out + path("M-14.500 -3C-8 -5 -4 -4 -2 -3H2C4 -4 8 -5 14.500 -3L14 1C8 0 5 2 3 5L1.500 14.500H-1.500L-3 5C-5 2 -8 0 -14 1z", G, width=.6) + circle(0, 0, 3.300, G) + f'<circle r="3.300" fill="none" stroke="{K}" stroke-width=".6"/>'


T["101515"] = lambda: arms("y", K, 3, "MEIRINHAS", (bent_tile(), 50, 21, 27), *pair(bent_tile(), 22, 47, 27), (car_wheel(), 50, 90, 40), folds="looped")
T["101508"] = lambda: arms("Q yr", V, 3, "FREGUESIA DE PELARIGA", (lamb_with_banner_and_halo(), 50, 26, 40), *(mound(y, 124, G, x, w) for y, x, w in ((62, 16, 40), (62, 84, 40), (52, 50, 46), (78, 32, 42), (78, 68, 42))), bar(96, 6, B, 2.200, 3))


def flying_blue_dove():
    """A blue dove that flies to the left with raised wings, red bill and legs. 32 wide, 36 high."""
    out = path("M-4 12L-8 17M0 12L-3 17M-8 17H-11M-8 17L-9 19M-3 17H-6M-3 17L-4 19", line=R, width=1.400)
    out += piece(B, [(2, 0), (8, -10), (8, -18)], [(8, -18), (15, -12), (16, 0)], [(16, 0), (12, 6), (6, 6)], [(6, 6), (2, 0)], width=.55) + strokes([(8, -4), (11, -8), (11, -14)], [(10, 0), (14, -4), (14, -9)], line=S, width=.45)
    out += piece(B, [(-13, 0), (-9, -5), (-4, 0)], [(-4, 0), (4, 2), (10, 6)], [(10, 6), (17, 10), (16, 15)], [(16, 15), (10, 14), (4, 13)], [(4, 13), (-6, 16), (-10, 6)], [(-10, 6), (-11, 3), (-13, 0)], width=.6)
    out += piece(B, [(-3, 2), (-4, -8), (0, -18)], [(0, -18), (6, -10), (8, 0)], [(8, 0), (6, 6), (1, 7)], [(1, 7), (-3, 2)], width=.55) + strokes([(-1, 0), (0, -7), (1, -13)], [(2, 2), (3, -4), (3.500, -9)], line=S, width=.45)
    return out + path("M-13 0L-17 1L-12 2.500z", R, width=.35) + circle(-9.500, -.5, .9, R)


def red_sword_gold_hilt():
    """An upright red sword with gold hilt and guard."""
    return path("M-1.900 14V-24L0 -29L1.900 -24V14z", R, width=.55) + path("M-8 14H8V16.500H-8zM-1.200 16.500H1.200V24H-1.200z", G, width=.45) + "".join(circle(x, y, 2, G) + f'<circle cx="{x}" cy="{y}" r="2" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((-9, 15.300), (9, 15.300), (0, 26)))


T["101509"] = lambda: arms("b", S, 3, "FREGUESIA DE POMBAL", (cross_of_christ(), 50, 22, 34), (turned(red_sword_gold_hilt(), 180), 15, 61, 50), (red_sword_gold_hilt(), 85, 61, 50), (flying_blue_dove(), 34, 63, 34), (M(flying_blue_dove()), 66, 63, 34), tide(91, [B, S, B, S, B], 2.200, 3))


def red_bridge_of_redinha():
    """A red bridge of two arches with white joints, from side to side."""
    out = path("M-2 72H102V103H86C86 78 56 78 56 103H44C44 78 14 78 14 103H-2z", R, width=.7)
    return out + path("M-2 77H102M-2 82H102M-2 87H15M43 87H57M85 87H102M-2 92H14M44 92H56M86 92H102" + "".join(f"M{x + (i % 2) * 5} {72 + i * 5}v5" for i in range(2) for x in range(2, 102, 10)) + "M3 82V87M10 82V87M48 82V87M52 87V92M92 82V87M97 87V92M5 87V92M11 87V92M89 87V92", line=S, width=.65)


T["101510"] = lambda: arms("Q by", G, 4, "REDINHA", (olive_with_black(), 50, 39, 60), (cross_of_templars(R, G), 16, 48, 28), (cross_of_christ(), 84, 48, 27), red_bridge_of_redinha(), tide(98, [B, S, B], 2.200, 3), folds="looped")


def star_of_six(fill, r=8):
    return "M" + "L".join(f"{(r if i % 2 == 0 else r * .5) * sin_(i * 30):.1f} {-(r if i % 2 == 0 else r * .5) * cos_(i * 30):.1f}" for i in range(12)) + "z"


def bend_with_stars():
    """A red bend between two white lines, three gold stars of six points on it."""
    out = rect(-90, -11, 180, 22, S, .7) + rect(-90, -8.500, 180, 17, R, .5)
    return f'<g transform="translate(50 47) rotate(46)">{out}</g>' + "".join(f'<g transform="translate({x} {y}) rotate(8)">{path(star_of_six(G), G, width=.55)}</g>' for x, y in ((23, 21), (50, 48), (77, 75)))


T["101524"] = lambda: arms("y", V, 3, "SANTIAGO DE LITÉM", bend_with_stars(), (white_horse_up(), 76, 28, 46), (big_pine_of_gold(), 25, 83, 46))


def white_horse_up():
    """The rearing horse in white with black lines."""
    a, b = f'"{K}"', f'"{S}"'
    return black_horse().replace(a, '"#k"').replace(b, a).replace('"#k"', b).replace(f'fill="{S}" stroke="{S}"', f'fill="{S}" stroke="{K}"')


def knotty_staff():
    """A blue staff with knots. 8 wide, 62 high."""
    return path("M-3 -27C-5 -31 5 -32 3.500 -27C2 -20 4 -17 5 -12C3 -8 1.500 -6 2 -2C4 3 5 6 4 10C2 14 2 18 3.500 27C5 32 -5 32 -3 27C-1.500 20 -4 17 -5 12C-3 8 -1.500 6 -2 2C-4 -3 -5 -6 -4 -10C-2 -14 -2 -18 -3 -27z", B, width=.65)


T["101525"] = lambda: arms("b", S, 3, "S. SIMÃO DE LITÉM", path("M-2 -2H102V26" + "".join(f"L{102 - 8 * i - 4} 33L{102 - 8 * i - 8} 26" for i in range(13)) + "z", P, width=.7), (turned(knotty_staff(), 54) + turned(knotty_staff(), -54), 50, 60, None, 60), (path(star_of_six(R, 16), R, width=.65), 50, 97, 31))


def fretted_chevron():
    """A black chevron with a white lattice that lies on it."""
    top = lambda x: 45 + abs(x - 50) * .78
    out = path("M50 44L104 86V118L50 76L-4 118V86z", K, width=.6)
    bars_ = "".join(path(f"M{x} {top(x) - 1:.1f}V{top(x) + 31:.1f}", line=S, width=2.600) for x in (4, 20, 35, 50, 65, 80, 96))
    for y in (60, 72, 84, 96, 108):
        w, inner = (y - 45) / .78, max(0, (y - 76) / .78)
        for s in (-1, 1):
            bars_ += path(f"M{50 + s * inner:.1f} {y}H{50 + s * min(w, 54):.1f}", line=S, width=2.600)
    return out + bars_


T["101513"] = lambda: arms("r", S, 3, "VERMOIL - POMBAL", (c.rose(B, G, V), 50, 21, 34), fretted_chevron(), (big_lyre(R), 50, 98, 28), folds="looped")


def great_ash():
    """A green ash: long boughs with small leaves in pairs, spreading roots. 90 wide, 88 high."""
    out = tube([(0, 26), (0, 8), (0, -8)], [8, 6, 6], V, .6)[0]
    for s in (-1, 1):
        for p in ([(0, 24), (s * 12, 26), (s * 22, 22), (s * 32, 26)], [(0, 26), (s * 9, 32), (s * 18, 32), (s * 28, 38)]):
            out += tube(p, [5, 3.400, 2.400, 1.200], V, .45)[0]
    for a, l in ((-82, 40), (-62, 42), (-42, 42), (-22, 42), (0, 42), (22, 42), (42, 42), (62, 42), (82, 40)):
        twig = path(f"M0 0V{-l}", line=V, width=1.500) + "".join(d.leaf(0, -y, -90 + s * 48, 7.500, 3, V, .4) for y in range(14, l, 5) for s in (-1, 1)) + d.leaf(0, -l + 1, -90, 7, 3, V, .4)
        out += turned(twig, a, 0, -6)
    return out


def red_dog():
    """A red dog that walks to the left, white lines."""
    return black_wolf(None).replace(f'"{K}"', f'"{R}"')


T["101514"] = lambda: arms("r", S, 3, "VILA CÃ", (great_ash(), 50, 43, None, 92), mound(84, 124, V, 14, 40), mound(84, 124, V, 86, 40), mound(76, 124, V, 50, 46), (red_dog(), 49, 60, None, 50), folds="looped")


# Porto de Mós
def staff_of_lilies():
    """A long green stalk with white lilies at its top. 40 wide, 100 high."""
    out = path("M1 50C-1 20 1 0 0 -26", line=K, width=3) + path("M1 50C-1 20 1 0 0 -26", line=V, width=1.900) + "".join(d.leaf(0, y, a, 12, 4, V, .5) for y, a in ((-18, -150), (-18, -30), (-14, 170), (-14, 10)))
    bloom = piece(S, [(0, 4), (-5, -2), (-7, -9)], [(-7, -9), (-3, -7), (0, -12)], [(0, -12), (3, -7), (7, -9)], [(7, -9), (5, -2), (0, 4)], width=.55) + path("M0 2V-8", width=.45)
    for x, y, a in ((-14, -34, -58), (14, -34, 58), (-8, -43, -28), (8, -43, 28), (0, -39, 0)):
        out += path(f"M0 -25L{x * .8} {y + 3}", line=V, width=1.300)
    return out + "".join(f'<g transform="translate({x} {y}) rotate({a})">{bloom}</g>' for x, y, a in ((-14, -34, -58), (14, -34, 58), (-8, -43, -28), (8, -43, 28), (0, -39, 0)))


T["101602"] = lambda: arms("w", B, 3, "ALQUEIDÃO DA SERRA", "".join(rect(-1 + i * 6.375, 37 + j * 6.5, 6.375, 6.5, S if (i + j) % 2 else K, .4) for i in range(16) for j in range(4)), mound(84, 124, G, 15, 42), mound(84, 124, G, 85, 42), mound(76, 124, G, 50, 46), (staff_of_lilies(), 50, 61, 100))


def gold_olive_black_fruit():
    """An upright gold olive twig with black olives. 20 wide, 66 high."""
    out = path("M3 33C0 14 -1 -6 1 -26", line=G, width=1.600) + "".join(d.leaf(x, y, a, 13, 3.600, G, .5) for x, y, a in ((2, 22, -150), (2, 18, -35), (0, 10, -150), (0, 6, -35), (0, -3, -150), (0, -7, -35), (0, -15, -145), (1, -19, -40), (1, -25, -90)))
    return out + "".join(circle(x, y, 2.300, K) for x, y in ((-4, 14), (5, 12), (-5, 1), (5, -1), (-4, -10), (5, -13), (3, 24)))


T["101615"] = lambda: arms("w", R, 3, "UNIÃO DAS FREGUESIAS DE ALVADOS E ALCARIA", (gold_olive_black_fruit(), 18, 49, 68), (calvary(S), 50, 31, 52), (c.ear(G, stalk=22, beard=9, n=9), 83, 49, 66), (sails(S, G), 50, 84, 42), scroll=S)


def small_arch():
    """A white stone arch on two pillars. 34 wide, 40 high."""
    out = path("M-16 20V-13H-17V-17L-13 -20H13L17 -17V-13H16V20H8.500V-2C8.500 -13 -8.500 -13 -8.500 -2V20z", S, width=.7)
    return out + path("M-16 -13H16M-16 -6H-9M-16 1H-8.500M-16 7.500H-8.500M-16 14H-8.500M16 -6H9M16 1H8.500M16 7.500H8.500M16 14H8.500M-12.500 -6V1M12.500 -6V1M-12 7.500V14M12 7.500V14M0 -10.300V-13M-5 -9L-7 -13M5 -9L7 -13", width=.5)


def chisel_and_mallet():
    """A white chisel and a white mallet with a gold handle, crossed. 24 wide, 38 high."""
    chisel = path("M-1.800 -17H1.800V12L0 19L-1.800 12zM-3 -19H3V-16H-3z", S, width=.55)
    mallet = path("M-1.700 -8H1.700V19H-1.700z", G, width=.5) + path("M-5 -8L-7 -19H7L5 -8z", S, width=.6) + path("M-6.300 -15H6.300", width=.45)
    return turned(chisel, 26) + turned(mallet, -26)


T["101616"] = lambda: arms("w", R, 3, "UNIÃO DAS FREGUESIAS DE ARRIMAL E MENDIGA", *(circle(x, y, 4, col) + f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{K}" stroke-width=".55"/>' for x, y, col in ((29, 11, G), (50, 11, G), (71, 11, G), (39.500, 19.500, S), (60.500, 19.500, S), (50, 28, G))), (small_arch(), 50, 60, 46), *pair(chisel_and_mallet(), 17, 59, 38), tide(91, [S, B, S, B], 2.400, 3), scroll=S)


def bleeding_pine():
    """A green pine with red cones; gold resin runs into a red pot at its trunk. 70 wide, 90 high."""
    out = tube([(0, 44), (0, 20), (0, -26)], [9, 7, 3], V, .6)[0] + "".join(path(f"M{s * 2} 40C{s * 8} 44 {s * 14} 41 {s * 22} 45C{s * 13} 47 {s * 7} 48 {s * 2} 46z", V, width=.5) for s in (-1, 1))
    for y, w in ((8, 30), (-6, 28), (-18, 18)):
        for s in (-1, 1):
            out += tube([(0, y), (s * w * .55, y - 3), (s * w, y - 9)], [4, 2.800, 1.500], V, .45)[0] + "".join(needles(s * w * t, y - 2 - 7 * t * t, s * (20 + 40 * t), 12, 6, 130) for t in (.4, .7, 1))
    out += needles(0, -24, 0, 15, 8, 150)
    nut = path("M0 -4C3.500 -2 3.500 2.500 0 4.500C-3.500 2.500 -3.500 -2 0 -4z", R, width=.5) + path("M-2.500 -1L2 2.500M2.500 -1L-2 2.500", width=.4)
    out += "".join(group(nut, x, y) for x, y in ((-22, 2), (-10, 8), (10, 8), (22, 2), (-18, -14), (18, -14), (0, -10)))
    return out + path("M-1.500 14C-3 18 -1 20 -2 26H2C2 20 1 18 0 14z", G, width=.45) + path("M-5 26H5L3.500 35H-3.500z", R, width=.6) + path("M-5.500 25H5.500V27.500H-5.500z", R, width=.5)


T["101605"] = lambda: arms("g", S, 3, "CALVARIA DE CIMA", (turned(c.sword(R, R), -90), 50, 14, None, 66), (bleeding_pine(), 50, 66, 88), (M(jug(R)), 20, 78, 28), (red_cog_open(), 81, 78, 29))


def gold_jar_with_lid():
    """A gold jar with lid and one handle. 20 wide, 38 high."""
    return path("M7 -10C15 -10 14 2 8 3", line=K, width=3.600) + path("M7 -10C15 -10 14 2 8 3", line=G, width=2.300) + path("M-5 -12C-6 -7 -10 -4 -9 3C-8 10 -5 13 -5 18H5C5 13 8 10 9 3C10 -4 6 -7 5 -12zM-6 -15H6V-12H-6zM-4 -15C-3 -18 3 -18 4 -15z", G, width=.65) + circle(0, -18.500, 1.600, G) + f'<circle cy="-18.500" r="1.600" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M-9 1H9", width=.45)


def rush_of_juncal():
    """A gold rush with roots: four stalks that bend up both sides, in flower. 88 wide, 104 high."""
    out = ""
    for s in (-1, 1):
        for p in ([(s * 2, 38), (s * 26, 26), (s * 34, -2), (s * 26, -36)], [(s * 2, 40), (s * 34, 30), (s * 42, 0), (s * 36, -34)]):
            out += tube(p, [2.800, 2.400, 2, 1.200], G, .45)[0]
            x, y = p[-1]
            out += "".join(d.leaf(x, y + i * 3, a, 7, 2.300, G, .4) for i, a in ((0, -90), (0, -40), (0, -140), (1, -25), (1, -155)))
        for p in ([(0, 40), (s * 12, 40), (s * 24, 46)], [(0, 41), (s * 8, 46), (s * 14, 52)], [(0, 38), (s * 18, 34), (s * 36, 38)]):
            out += tube(p, [3.200, 2.200, 1], G, .45)[0]
    return out


T["101606"] = lambda: arms("Q gy", V, 4, "JUNCAL - PORTO DE MÓS", (rush_of_juncal(), 50, 57, 102), (blue_wings().replace(f'"{S}"', '"#q"').replace(f'"{B}"', f'"{S}"').replace('"#q"', f'"{K}"'), 50, 23, None, 46), (M(gold_jar_with_lid()), 37, 58, 36), (gold_jar_with_lid(), 63, 58, 36))


def cloudy_foot():
    """A black field with a cloudy edge: round heads on narrow necks."""
    return rect(-4, 86.500, 108, 38, K, .2) + "".join(rect(x - 3, 82, 6, 8, K, .2) + circle(x - 2.300, 82, 3, K) + circle(x + 2.300, 82, 3, K) for x in range(1, 104, 11))


def gold_shuttle_blue_thread():
    return shuttle().replace(f'"{G}"', '"#q"').replace(f'"{S}"', f'"{G}"').replace('"#q"', f'"{B}"')


T["101608"] = lambda: arms("Q wb", B, 4, "MIRA DE AIRE", (c.rose(G, G, V), 50, 23, 32), path("M-2 72C6 52 16 36 24 37C32 38 42 58 50 66C58 58 68 38 76 37C84 36 94 52 102 72V110H-2z", S, width=.7) + strokes([(50, 66), (46, 71), (43, 73)], width=.6), cloudy_foot(), (gold_shuttle_blue_thread(), 50, 98, None, 52))


def three_arrows_down():
    """Three green arrows, points down: one upright, two crossed. 22 wide, 28 high."""
    one = path("M-.7 -12H.7V11H-.7zM0 15L-2.700 9L0 10.500L2.700 9zM-.7 -8L-2.800 -10.500V-14.500L0 -12L2.800 -14.500V-10.500L.7 -8z", V, width=.4)
    return turned(one, 38) + turned(one, -38) + one


def oak_white_acorns():
    """A green oak with a full crown, white acorns and roots. 66 wide, 74 high."""
    out = tube([(0, 37), (1, 18), (-1, 0)], [8, 6, 5], V, .6)[0] + "".join(path(f"M{s * 2} 33C{s * 7} 37 {s * 11} 35 {s * 19} 38C{s * 11} 40 {s * 6} 40 {s * 2} 39z", V, width=.5) for s in (-1, 1))
    out += path("M-20 6C-30 8 -36 0 -31 -7C-36 -14 -30 -23 -22 -22C-20 -32 -8 -36 0 -31C7 -37 21 -34 23 -24C32 -24 36 -15 31 -8C36 -1 30 8 21 5C15 10 6 8 0 5C-6 9 -15 10 -20 6z", V, width=.75) + strokes([(-1, 5), (-8, -6), (-20, -8)], [(0, 5), (6, -8), (18, -10)], [(-1, 3), (-3, -12), (-8, -20)], [(2, 0), (6, -14), (12, -22)], width=.6)
    nut = path("M-2 1C-3 6.500 3 6.500 2 1z", S, width=.45) + path("M-2.600 1C-2 -2 2 -2 2.600 1z", V, width=.45)
    return out + "".join(group(nut, x, y) for x, y in ((-24, -13), (-24, -2), (-13, -23), (-13, -11), (-11, 0), (0, -26), (1, -14), (12, -27), (12, -15), (13, -2), (24, -14), (24, -3)))


T["101609"] = lambda: arms("g", G, 3, "PEDREIRAS - PORTO DE MÓS", *pair(roof_tile(R), 17, 17, 27), (three_arrows_down(), 50, 17, 27), (oak_white_acorns(), 50, 73, 78))


def gold_millstone():
    """A gold millstone with a square hole."""
    return circle(0, 0, 13, G) + f'<circle r="13" fill="none" stroke="{K}" stroke-width=".8"/><circle r="11" fill="none" stroke="{K}" stroke-width=".4"/>' + path("M-2.300 -2.300H2.300V2.300H-2.300z", V, width=.6)


T["101614"] = lambda: arms("y", V, 4, "PORTO DE MÓS\n=SÃO JOÃO BAPTISTA E SÃO PEDRO", (lamb_with_banner_and_halo(), 50, 27, 42), (crossed_keys(G, S, S, 42), 50, 77, 46), *pair(gold_millstone(), 16, 73, 25), scroll=S)


def olive_twigs_tied():
    """Two green olive twigs with black fruit, their feet crossed, a red ribbon. 90 wide, 46 high."""
    one = path("M-8 21C4 14 16 2 32 -18", line=V, width=1.700) + "".join(d.leaf(x, y, a, 11, 2.900, V, .45) for x, y, a in ((6, 11, -100), (8, 10, 15), (13, 5, -105), (15, 3, 10), (20, -3, -110), (22, -5, 5), (26, -11, -115), (28, -13, 0), (32, -18, -55))) + "".join(circle(x, y, 1.700, K) for x, y in ((8, 5), (14, 7), (17, -3), (22, 0), (25, -7)))
    tie = "".join(path(f"M0 13C{s * 10} 8 {s * 16} 18 {s * 26} 13C{s * 34} 9 {s * 38} 8 {s * 44} 9L{s * 40} 13L{s * 43} 16C{s * 34} 14 {s * 30} 18 {s * 24} 19C{s * 14} 21 {s * 10} 14 0 17z", R, width=.5) for s in (-1, 1))
    return M(one) + one + tie


T["101610"] = lambda: arms("g", S, 3, "S. BENTO - PORTO DE MÓS", (olive_twigs_tied(), 50, 28, None, 86), mound(66, 124, V, 14, 42), mound(66, 124, V, 86, 42), mound(56, 124, V, 50, 48), (c.beast(S, "cow", horn=S, patches=K), 50, 86, None, 60))
T["101613"] = lambda: arms("b", S, 3, "SERRO VENTOSO", *pair(sails(B, K), 24, 24, 34), mound(70, 124, V, 14, 42), mound(70, 124, V, 86, 42), mound(58, 124, V, 50, 48), *(path(f"M{x} {y - 11}L{x + 8.500} {y}L{x} {y + 11}L{x - 8.500} {y}z", G, width=.7) for x, y in ((50, 75), (29, 95), (71, 95))))
