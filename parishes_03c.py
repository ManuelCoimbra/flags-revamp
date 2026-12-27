"""Parishes of Braga, third part. See parishes.py."""
from parishes_01 import *
import tropics

T = {}


# Vieira do Minho
def pine_twig_two_cones():
    """An upright green pine twig with needles and two red cones. 26 wide, 44 high."""
    out = tube([(2, 22), (0, 4), (0, -14)], [2.400, 2, 1.200], V, .45)[0]
    out += "".join(turned(path("M-.8 0C-1.200 -4 -.8 -8 0 -11C.8 -8 1.200 -4 .8 0z", V, width=.35), a, 0, y) for y in (-14, -6, 2, 9) for a in (-85, -60, -35, 35, 60, 85)) + turned(path("M-.8 0C-1.200 -4 -.8 -8 0 -11C.8 -8 1.200 -4 .8 0z", V, width=.35), 0, 0, -13)
    nut = path("M0 -5C4 -3 4 3 0 5C-4 3 -4 -3 0 -5z", R, width=.55) + path("M-2.500 -2L2 3M-3 1L0 4M2.500 -2L-2 3M3 1L0 4", width=.5)
    return out + group(nut, -5, 1) + group(nut, 5, 0)


T["031105"] = lambda: arms("r", G, 3, "CANTELÃES", *pair(pine_twig_two_cones(), 16, 25, 40), (black_horse(), 50, 42, 54), mound(74, 100, V, 50, 80), tide(90, [S, B, S], 2.800, 3))


def cross_eight_steps():
    """A plain white cross on a small foot and three steps with cut corners. 44 wide, 74 high."""
    out = path("M-2.300 18V-17H-12V-22H-2.300V-37H2.300V-22H12V-17H2.300V18zM-4 18H4V21H-4z", S, width=.65)
    return out + path("M-10 21H10L12 25H-12zM-12 25H12V28H-12zM-14 28H14L17 32H-17zM-17 32H17V37H-17zM-8 21V25M8 21V25M-9 28V32M9 28V32M-10 32V37M10 32V37", S, width=.55)


T["031107"] = lambda: arms("y", R, 3, "EIRA VEDRA", (turned(palm(G, 70, 15, 11), 84), 50, 15, None, 64), (cross_eight_steps(), 50, 67, 76), *pair(crossed_cobs_below(), 19, 71, 20))
T["031108"] = lambda: arms("Q bw", S, 4, "GUILHOFREI", (bunch(P, V), 23, 25, 36), (turned(black_crook_red_gourd(), 42), 47, 50, 74), (cob(G, V), 85, 66, 36), tide(92, [B, S, B, S], 2.200, 3), folds="looped")


def white_laurel_tree():
    """A white laurel with roots. """
    return leafy_tree(S, w=50, high=62, leaves=80, seed=5, long=7, thick=3)


T["031109"] = lambda: arms("w", V, 3, "LOUREDO - VIEIRA DO MINHO", (c.rose(G, R, R), 50, 19, 30), *pair(white_laurel_tree(), 26, 61, 52), tide(91, [S, B, S], 2.800, 3))


def black_bell_tower():
    """A black tower with white joints: a gate below, two windows above, a cross between two pinnacles. 44 wide, 78 high."""
    out = path("M-19 38V6H-17V-22H-21L-19 -26H19L21 -22H17V6H19V38z", K, width=.3) + "".join(path(f"M{x - 2} -26L{x} -35L{x + 2} -26z", K, width=.3) + circle(x, -35.5, 1, K) for x in (-18, 18)) + path("M-1 -26V-32H-4V-34H-1V-38H1V-34H4V-32H1V-26z", K, width=.2)
    out += path("M-20 -22H20M-19 6H19M-18.500 10H18.500" + "".join(f"M-17 {y}H17" for y in range(-17, 6, 5)) + "".join(f"M-19 {y}H19" for y in range(15, 38, 5)) + "".join(f"M{x + (i % 2) * 4} {-22 + i * 5}v5" for i in range(5) for x in range(-14, 16, 8)) + "".join(f"M{x + (i % 2) * 4} {10 + i * 5}v5" for i in range(6) for x in range(-16, 18, 8)), line=S, width=.6)
    out += "".join(path(f"M{x - 5} 2V-10C{x - 5} -18 {x + 5} -18 {x + 5} -10V2z", G, S, .9) for x in (-7.500, 7.500))
    return out + path("M-7.500 38V26C-7.500 15 7.500 15 7.500 26V38z", G, S, .9)


T["031110"] = lambda: arms("b", G, 4, "MOSTEIRO - VIEIRA DO MINHO", (black_bell_tower(), 50, 47, 76), tide(89, [B, S, B, S], 2.400, 3))


def iron_bridge():
    """A black bridge: a flat deck on a round iron arch with uprights, stone piers with gold joints at the sides."""
    out = path("M9 92C16 58 84 58 91 92L88 92C80 63 20 63 12 92z", K, width=.3) + "".join(path(f"M{x} 60V{y}", line=K, width=1.200) for x, y in ((12, 86), (17, 78), (22, 74), (27, 71), (32, 69), (68, 69), (73, 71), (78, 74), (83, 78), (88, 86)))
    for x in (-2, 91):
        out += rect(x, 56, 11, 42, K, .3) + path("".join(f"M{x} {y}h11" for y in range(61, 98, 5)) + "".join(f"M{x + (3 if i % 2 else 8)} {56 + i * 5}v5" for i in range(8)), line=G, width=.7)
    return out + path("M-2 54H102V60H-2z", K, width=.3) + path("M-2 56.500H102", line=G, width=.7)


def orange_bough_of_four():
    """A bent green orange bough with four oranges. 80 wide, 30 high."""
    out = path("M2 -14C0 -8 8 -6 0 -5C-14 -4 -24 -10 -38 -6M0 -5C14 -8 24 -8 38 -6", line=V, width=2)
    out += "".join(d.leaf(x, y, a, 11, 3.600, V, .5) for x, y, a in ((-37, -6, 170), (-30, -8, -120), (-22, -8, -60), (-26, -7, 120), (-12, -5, -110), (-6, -5, 130), (8, -6, -40), (14, -7, 60), (20, -7, -100), (28, -7, -50), (32, -7, 110), (37, -6, 10), (-16, -6, 60)))
    return out + "".join(path(f"M{x} -6V{y - 5}", line=V, width=1) + circle(x, y, 5.500, "#f08a1d") + f'<circle cx="{x}" cy="{y}" r="5.500" fill="none" stroke="{K}" stroke-width=".6"/>' for x, y in ((-28, 7), (-9, 11), (10, 11), (30, 7)))


T["031111"] = lambda: arms("g", S, 3, "PARADA DO BOURO", (orange_bough_of_four(), 50, 24, None, 86), iron_bridge(), tide(90, [B, S, B], 2.800, 3))


def gold_flat_pine():
    """A gold pine with a broad flat crown, boughs and roots. 60 wide, 52 high."""
    return tube([(0, 24), (0, 6), (-2, -8)], [6, 4, 2.500], G, .55)[0] + path("M0 6C-8 0 -12 -4 -16 -8M0 4C8 0 12 -4 18 -8M0 0C3 -4 4 -8 6 -12", line=K, width=2.800) + path("M0 6C-8 0 -12 -4 -16 -8M0 4C8 0 12 -4 18 -8M0 0C3 -4 4 -8 6 -12", line=G, width=1.700) + "".join(path(f"M{s * 2} 20C{s * 6} 26 {s * 12} 23 {s * 20} 26C{s * 12} 27 {s * 6} 28 {s} 25z", G, width=.5) for s in (-1, 1)) + path("M-28 -6C-34 -12 -28 -18 -22 -17C-22 -24 -10 -26 -6 -23C0 -29 12 -27 14 -22C22 -24 30 -18 28 -13C34 -10 30 -4 24 -5C18 -2 10 -5 4 -5C-4 -2 -12 -6 -18 -4C-22 -2 -26 -3 -28 -6z", G, width=.7) + path("M-22 -12q4 3 8 0M-8 -16q4 3 8 0M6 -12q4 3 8 0M14 -18q3 2 6 0M-16 -20q3 2 6 0", width=.5)


T["031112"] = lambda: arms("y", V, 3, "PINHEIRO - VIEIRA DO MINHO", (c.lis(S), 50, 20, 31), *pair(cob(G, S), 17, 21, 36), (gold_flat_pine(), 50, 67, None, 62), tide(92, [S, B, S], 2.600, 3))


def oak_twig_four():
    """A green oak twig: three leaves, four gold acorns. 54 wide, 58 high."""
    out = path("M0 28V-6M0 0L-16 -12M0 0L16 -12", line=V, width=2) + "".join(oak_leaf(0, y, a, k, V) for y, a, k in ((4, -78, 1.150), (4, 78, 1.150), (-2, 0, 1.350)))
    nut = path("M-3 0C-4 -8 4 -8 3 0z", G, width=.5) + path("M-3.500 0H3.500C3.500 4 -3.500 4 -3.500 0z", V, width=.5)
    return out + "".join(f'<g transform="translate({x} {y}) rotate({a})">{nut}</g>' for x, y, a in ((-19, -9, -80), (-17, -16, -40), (19, -9, 80), (17, -16, 40)))


def kite_bird():
    """A dark kite that sits, its head bent to the left. 34 wide, 28 high."""
    out = path("M-1 8L-3 13M4 8L5 13M-3 13H-7M-3 13L-4 15M-3 13L0 14M5 13L2 14M5 13L6 15.500M5 13L9 14", line=K, width=1.500)
    return out + piece(K, [(-16, -5), (-13, -11), (-7, -11)], [(-7, -11), (2, -11), (11, -3), (17, 8)], [(17, 8), (10, 6), (4, 9)], [(4, 9), (-6, 8), (-9, -2)], [(-9, -2), (-13, -3), (-14, 0), (-17, 0), (-16, -5)], width=.3) + strokes([(-4, -7), (4, -2), (15, 7)], [(-5, -2), (2, 3), (10, 5)], [(-9, -4), (-8, -8)], line=S, width=.55) + circle(-13, -6.500, .7, S)


T["031113"] = lambda: arms("Q wg", S, 4, "ROSSAS - VIEIRA DO MINHO", *pair(M(black_wolf()), 24, 17, 22), (oak_twig_four(), 50, 53, 54), (kite_bird(), 50, 95, 25))


def standing_goat():
    """A black goat that walks to the left, horns bent back, one foreleg raised. 34 wide, 40 high."""
    out = tube([(-5, 4), (-10, 9), (-8, 14)], [5, 3, 2.200], K, .2)[0] + "".join(tube(p, w, K, .2)[0] for p, w in (([(-2, 4), (-2, 12), (-3, 20)], [5, 2.800, 2.200]), ([(9, 3), (13, 11), (12, 20)], [7, 3, 2.200]), ([(12, 2), (15, 10), (16, 20)], [5, 2.600, 2])))
    out += piece(K, [(-6, -5), (2, -4), (12, -5), (16, 0)], [(16, 0), (14, 6), (4, 6), (-4, 8)], [(-4, 8), (-10, 2), (-6, -5)], width=.25) + path("M14 -3L19 -7L17 0z", K, width=.2)
    out += piece(K, [(-9, 3), (-12, -6), (-10, -13)], [(-10, -13), (-15, -10), (-18, -9)], [(-18, -9), (-17, -13), (-12, -18)], [(-12, -18), (-6, -16), (-3, -4)], width=.25) + path("M-16 -9L-15 -4L-13 -9z", K, width=.2) + path("M-11 -17C-10 -23 -3 -24 -1 -18M-13 -17C-14 -24 -8 -26 -5 -23", line=K, width=1.700) + path("M-8 -14L-2 -13L-7 -11z", K, width=.2)
    return out + circle(-12.500, -14, .7, S) + strokes([(-6, -2), (-3, 3)], [(9, -2), (8, 4)], [(-9, -8), (-8, -2)], line=S, width=.5)


T["031115"] = lambda: arms("g", G, 3, "SALAMONDE", *((standing_goat(), x, 25, 34) for x in (18, 51, 84)), path("M-2 72C6 58 20 50 32 52C42 53 48 58 52 62C58 56 70 50 80 54C92 58 98 68 102 74V96H-2z", V, width=.7) + strokes([(52, 62), (44, 68), (34, 71)], width=.6), tide(82, [S, B, S, B], 2.800, 3))


def red_cuirass():
    """A red breastplate with gold straps and buttons, turned a little. 44 wide, 54 high."""
    out = piece(R, [(-12, -25), (-20, -16), (-21, 6)], [(-21, 6), (-19, 10), (-20, 24)], [(-20, 24), (-15, 27), (-12, 20), (-4, 17)], [(-4, 17), (2, 22), (4, 27)], [(4, 27), (14, 25), (20, 18)], [(20, 18), (16, 6), (19, -14)], [(19, -14), (14, -26), (6, -26)], [(6, -26), (4, -18), (-6, -17), (-12, -25)], width=.75)
    out += "".join(path(f"M-20 {y}C-10 {y + 4} 6 {y + 4} 17 {y - 2}", line=G, width=1.300) + circle(-16, y + 1.500, 1.200, G) + circle(12, y + .5, 1.200, G) for y in (-8, -2, 4, 10))
    return out + strokes([(-12, -25), (-14, -16), (-20, -14)], [(6, -26), (10, -18), (18, -14)], [(-2, -17), (0, -6), (-2, 17)], width=.6)


def acorn_twig_pair():
    """A green twig of three oak leaves with two gold acorns. 34 wide, 34 high."""
    out = path("M0 17V0", line=V, width=1.900) + "".join(oak_leaf(0, y, a, k, V) for y, a, k in ((4, -72, .85), (4, 72, .85), (0, 0, .9)))
    nut = path("M-3 0C-4 -8 4 -8 3 0z", G, width=.5) + path("M-3.500 0H3.500C3.500 4 -3.500 4 -3.500 0z", G, width=.5)
    return out + f'<g transform="translate(-5 0) rotate(-24)">{nut}</g><g transform="translate(5 0) rotate(24)">{nut}</g>'


T["031118"] = lambda: arms("r", S, 3, "TABUAÇAS", *pair(acorn_twig_pair(), 21, 24, 34), *pair(acorn_twig_pair(), 22, 80, 34), (red_cuirass(), 50, 52, 46), folds="looped")


def crossed_pine_twigs():
    """Two gold pine twigs, their feet crossed, one upright, one lying, three cones. 60 wide, 66 high."""
    needles = lambda x, y, a: "".join(turned(path("M-.7 0C-1 -5 -.7 -10 0 -14C.7 -10 1 -5 .7 0z", G, V, .4), a + t, x, y) for t in (-40, -20, 0, 20, 40))
    nut = path("M0 -6C5 -4 5 3 0 6C-5 3 -5 -4 0 -6z", G, width=.55) + path("M-3 -2L2 4M-4 1L0 5M3 -2L-2 4M4 1L0 5", width=.5)
    out = tube([(8, 28), (-8, 14), (-18, -4), (-20, -20)], [3.200, 2.800, 2.200, 1.200], G, .5)[0] + tube([(-14, 30), (4, 20), (20, 14), (28, 4)], [3, 2.600, 2, 1.200], G, .5)[0]
    out += needles(-20, -20, 0) + needles(-19, -8, 40) + needles(-19, -8, -50) + needles(-12, 8, 40) + needles(28, 4, 20) + needles(20, 14, 60) + needles(10, 18, 0)
    return out + group(nut, -10, -2) + group(nut, -22, 8) + group(nut, 2, 28)


def road_down():
    """The paved road from the upper left to the lower right."""
    return road_of_stones().replace("translate(50 47) rotate(-45)", "translate(50 48) rotate(45)")


T["031120"] = lambda: arms("y", K, 3, "FREGUESIA DE VIEIRA DO MINHO", road_down(), (shell(G), 76, 24, 31), (crossed_pine_twigs(), 31, 80, 58))
