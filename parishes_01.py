"""Parishes of Aveiro. See parishes.py."""
from parishes_03b import *
import tropics

T = {}


# Arouca
def twig_with_acorn_up():
    """A gold oak twig: two leaves below, a gold acorn with white cup above on each of two stalks. 30 wide, 30 high."""
    out = path("M0 14V2M0 4L-2 -5M0 6L8 -1", line=G, width=1.500) + "".join(oak_leaf(0, 6, s * 78, .95, G) for s in (-1, 1))
    nut = path("M-3 -3C-4 -10 4 -10 3 -3z", G, width=.5) + path("M-3.800 -3.500H3.800C3.500 1 -3.500 1 -3.800 -3.500z", S, width=.5)
    return out + f'<g transform="translate(-2 -6)">{nut}</g><g transform="translate(9 -3) rotate(25) scale(.85)">{nut}</g>'


def black_cross_in_rays():
    """A black cross before a star of white rays. 34 wide."""
    out = "".join(turned(path("M-1.700 -6L0 -17L1.700 -6z", S, width=.4), a) for a in range(15, 360, 30)) + "".join(turned(path("M-1.700 -6L0 -14L1.700 -6z", S, width=.4), a) for a in range(0, 360, 30))
    return out + circle(0, 0, 8, S) + path("M-2.500 -14H2.500V-5H10V0H2.500V14H-2.500V0H-10V-5H-2.500z", K, width=.3)


def gold_ox_black_horns():
    """A gold ox that walks to the left, black horns and hooves. """
    return tropics.ox(G, K, K)


T["010402"] = lambda: arms("Q ky", R, 4, "ALVARENGA - AROUCA", (black_cross_in_rays(), 50, 23, 34), *pair(twig_with_acorn_up(), 20, 25, 28), (gold_ox_black_horns(), 50, 65, None, 72), tide(92, [S, B, S], 3, 2.500))


def black_steps_with_river():
    """A black hill with steps at both sides and a flat top; a wavy white river with two blue threads runs down. """
    out = path("M-2 90L10 80L18 70L26 72L30 62L38 58L43 48H57L62 58L70 62L74 72L82 70L90 80L102 90V124H-2z", K, width=.4)
    return out + f'<g transform="translate(0 54)">' + "".join(wavy_piece(x, 4, col, 1.700, 4) for x, col in ((42, S), (46, B), (50, S), (54, B), (58, S))) + "</g>"


T["010422"] = lambda: arms("r", G, 3, "UNIÃO DAS FREGUESIAS\n=DE CABREIROS E ALBERGARIA DA SERRA", *pair(lozenge(B, 18, 23), 18, 22, 23), black_steps_with_river(), (recoloured(tropics.goat(R, S), "#n", R), 50, 28, 40), scroll=S)
T["010407"] = lambda: arms("y", B, 3, "CHAVE", (turned(double_bit_key(), -45), 50, 45, None, 66), (turned(palm(G, 86, 16, 11), 40), 50, 47, None, 60), tide(92, [S, B, S], 2.600, 3), folds="looped")


def double_bit_key():
    """A white key, its bow of three rings below, its bit at the upper right with a cross cut. 22 wide, 84 high."""
    out = path("M-2.300 -36H2.300V24H-2.300z", S, width=.65) + circle(0, -39, 3, S) + f'<circle cy="-39" r="3" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M2.300 -33H7V-36H11V-29H7V-27H11V-20H7V-23H2.300zM-4 -30H-2.300V-26H-4z", S, width=.6)
    rings = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{K}" stroke-width="4"/>' for x, y in ((-6, 30), (6, 30), (0, 38))) + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{S}" stroke-width="2.700"/>' for x, y in ((-6, 30), (6, 30), (0, 38)))
    return rings + out + path("M-4.500 22H4.500V25H-4.500z", S, width=.55)


def white_dolmen():
    """A white dolmen: a sloping slab on three stones with black strokes. 62 wide, 48 high."""
    out = piece(S, [(-12, 0), (-17, 14), (-14, 21)], [(-14, 21), (-8, 21), (-4, 2)], [(-4, 2), (-12, 0)], width=.65) + piece(S, [(-25, 0), (-27, 14), (-31, 23)], [(-31, 23), (-19, 24), (-15, 2)], [(-15, 2), (-25, 0)], width=.7) + piece(S, [(16, -12), (17, 8), (22, 22)], [(22, 22), (32, 24), (30, 6), (26, -14)], [(26, -14), (16, -12)], width=.7)
    out += piece(S, [(-29, -2), (-26, -12), (-8, -19)], [(-8, -19), (12, -24), (26, -21)], [(26, -21), (28, -13), (18, -11)], [(18, -11), (0, -8), (-20, 3)], [(-20, 3), (-29, -2)], width=.7)
    return out + strokes([(-22, -8), (-14, -12)], [(-6, -14), (4, -17)], [(-16, -5), (-8, -8)], [(8, -15), (18, -18)], [(14, -20), (20, -21)], [(22, 0), (24, 8)], [(26, 6), (27, 14)], [(23, 14), (25, 20)], [(-22, 6), (-24, 14)], [(-12, 8), (-13, 14)], width=.9)


T["010409"] = lambda: arms("y", P, 3, "ESCARIZ - AROUCA", *pair(c.bee(G, K, S), 18, 21, 28), (cob(G, G), 50, 21, 33), (white_dolmen(), 50, 78, None, 60))
