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


def fansome(*steps):
    """Raw drawings one after another."""
    return "".join(steps)


# Águeda
def gold_perfume_vase():
    """A gold vase with a lid and two high handles. 40 wide, 40 high."""
    side = tube([(9, 3), (19, -4), (18, -13), (10, -9)], [2, 2.600, 2.600, 1.600], G, .5)[0]
    out = side + M(side) + piece(G, [(-8, -11), (-13, -4), (-12, 6), (-3, 12)], [(-3, 12), (3, 12)], [(3, 12), (12, 6), (13, -4), (8, -11)], [(8, -11), (-8, -11)], width=.65)
    out += path("M-3 12H3L4 15L8 18V20H-8V18L-4 15z", G, width=.6) + path("M-10 -13H10V-10H-10zM-9 -13C-7 -17 7 -17 9 -13zM-1.500 -16L-2.500 -18L0 -21L2.500 -18L1.500 -16z", G, width=.6)
    return out + strokes([(-12.500, -2), (0, 0), (12.500, -2)], [(-11, 4), (-6, 7), (-2, 12)], [(11, 4), (6, 7), (2, 12)], [(0, 5), (0, 12)], width=.5)


T["010128"] = lambda: arms("y", V, 3, "AGADÃO", (gold_perfume_vase(), 50, 24, 33), (fountain(), 50, 73, 47), folds="looped")


def water_with_strokes():
    """A blue wavy band full of short white waves."""
    out = bar(53, 24, B, 1.700, 7)
    return out + "".join(path(f"M{x} {y}c2 -2.400 4 -2.400 6 0s4 2.400 6 0c-2 3.600 -4 3.600 -6 1.200s-4 -2.400 -6 -1.200z", S, width=.3) for i, y in enumerate((45.5, 50, 54.5, 59)) for x in range(-6 + (i % 2) * 7, 100, 14))


T["010129"] = lambda: arms("b", G, 4, "AGUADA DE BAIXO", *pair(bunch(P, V), 23, 20, 34), water_with_strokes(), *(path(f"M{x - 10} {y - 6}h20v12h-20z", R, width=.6) for x, y in ((29, 78), (71, 78), (50, 100))))


def wavy_lattice():
    """Six thin wavy threads, white blue white, that cross as a net."""
    out = ""
    for slope in (-52, 52):
        for off in (-41, 0, 41):
            for wide, col in ((6.2, K), (5.2, S), (1.9, B)):
                wave = "M-90 0" + "".join(f"q4.500 {4 if i % 2 else -4} 9 0" for i in range(20))
                out += f'<g transform="translate({50 + off} 57) rotate({slope})">' + path(wave, line=col, width=wide) + "</g>"
    return out


def twisted_pillory():
    """A gold twisted pillar on two steps, a ball on its head. 52 wide, 92 high."""
    out = path("M-5 26L-4 -34H4L5 26z", G, width=.65) + path("".join(f"M-4.{5 + i // 3} {-24 + i * 9}C-1 {-27 + i * 9} 2 {-31 + i * 9} 4.{3 + i // 3} {-34 + i * 9}" for i in range(6)), width=.6)
    out += path("M-6 -38H6V-34H-6z", G, width=.6) + circle(0, -42, 4.500, G) + f'<circle cy="-42" r="4.500" fill="none" stroke="{K}" stroke-width=".6"/>'
    return out + path("M-6 26H6V30H-6zM-9 30H9V41H-9zM-17 41H17V44H-17zM-26 44H26V49H-26z", G, width=.65)


T["010103"] = lambda: arms("Q bw", V, 4, "AGUADA DE CIMA", wavy_lattice(), (twisted_pillory(), 50, 57, 88))


def scoop_wheel():
    """The black iron wheel of a chain pump seen askew, small cups on its rim. 24 wide, 36 high."""
    out = "".join(circle(10.500 * math.sin(math.radians(a)), 16.500 * math.cos(math.radians(a)), 1.500, K) for a in range(0, 360, 30))
    out += f'<ellipse rx="9" ry="15" fill="none" stroke="{K}" stroke-width="2.600"/>' + path("".join(f"M0 0L{9 * math.sin(math.radians(a)):.1f} {15 * math.cos(math.radians(a)):.1f}" for a in range(0, 360, 36)), line=K, width=1.300)
    return out + circle(0, 0, 2.400, K)


T["010130"] = lambda: arms("r", S, 3, "ÁGUEDA", (bunch(P, V), 50, 14, 22), (big_oak(V), 50, 57, 58), (scoop_wheel(), 19, 65, 31), (wheel_with_teeth(R, 16), 81, 65, 27), tide(88, [B, S, B, S], 2.400, 3.500), folds="looped")


def rice_bundle():
    """Green ears of rice in a low bundle, a red ribbon. 34 wide, 26 high."""
    ears = "".join(turned(path("M0 8V-6", line=V, width=1.200) + "".join(d.leaf(s * .6, y, -90 + s * 32, 5, 1.800, V, .35) for y in (-13, -10, -7, -4) for s in (-1, 1)) + d.leaf(0, -14, -90, 5, 1.800, V, .35), a, 0, 6) for a in (-66, 66, -44, 44, -22, 22, 0))
    return ears + path("M-3 9L-5 16M0 9V17M3 9L5 16", line=V, width=1.400) + path("M-4 8H4V11H-4zM-4 9.500C-9 5 -13 11 -17 8L-15 12C-11 13 -8 10 -4 10.500zM4 9.500C9 5 13 11 17 8L15 12C11 13 8 10 4 10.500z", R, width=.5)


# The text says red wheels; on black, and with a yellow and red flag, they are the gold ones that the parish shows.
T["010131"] = lambda: arms("Q yr", S, 4, "BARRÔ", *pair(bunch(P, V), 21, 16, 26), path("M-2 33H102V62H-2z", K, width=.6), *pair(wheel_with_teeth(G, 20, 6), 28, 47.5, 20), (wheel_with_teeth(G, 24, 6), 50, 47.5, 25), (rice_bundle(), 50, 77, 25), tide(88, [B, S, B, S], 2.400, 3))


def orange_with_leaves():
    """One orange under three green leaves. 24 wide, 26 high."""
    return path("M0 -2V-9", line=V, width=1.500) + "".join(d.leaf(0, -7, a, 12, 4.500, V, .55) for a in (-150, -92, -28)) + circle(0, 5, 8.500, "#f08a1d") + f'<circle cy="5" r="8.500" fill="none" stroke="{K}" stroke-width=".65"/>'


T["010132"] = lambda: arms("y", R, 3, "BELAZAIMA DO CHÃO", *pair(orange_with_leaves(), 20, 27, 30), (crossed_keys(G, S, None, 44), 50, 26, 26), (big_oak(G), 50, 79, 52))


def bicycle_wheel(tyre=K, spoke=K):
    """Its tyre, eighteen thin spokes. 40 wide."""
    out = f'<circle r="18" fill="none" stroke="{K}" stroke-width="4"/>' + (f'<circle r="16.300" fill="none" stroke="{tyre}" stroke-width="1.700"/>' if tyre != K else "")
    out += path("".join(f"M{2 * math.sin(math.radians(a + 40)):.1f} {2 * math.cos(math.radians(a + 40)):.1f}L{16 * math.sin(math.radians(a)):.1f} {16 * math.cos(math.radians(a)):.1f}" for a in range(0, 360, 20)), line=spoke, width=.8)
    return out + circle(0, 0, 2.600, spoke) + circle(0, 0, 1, S)


T["010133"] = lambda: arms("r", S, 3, "BORRALHA - ÁGUEDA", *pair(c.crescent(R), 20, 20, 24), (bicycle_wheel(), 50, 52, 44), tide(82, [B, S, B], 3, 2.500))


def chestnut_of_vouga():
    """A green chestnut with long leaves and white burrs that open red. 60 wide, 66 high."""
    burr = "".join(turned(path("M-.9 -3L0 -5.500L.9 -3z", S, width=.3), a) for a in range(0, 360, 36)) + circle(0, 0, 3.400, S) + f'<circle r="3.400" fill="none" stroke="{K}" stroke-width=".45"/>' + path("M-1 -3L1 0L-1 3L0 3.300L2.500 0L0 -3.300z", R, width=.3)
    return leafy_tree(V, w=66, high=70, leaves=120, seed=4, long=11, thick=5.500) + "".join(f'<g transform="translate({x} {y})">{burr}</g>' for x, y in ((-22, -47), (-11, -44), (2, -45), (14, -44), (23, -49), (-15, -57), (-4, -56), (9, -56), (-7, -67), (5, -68)))


def doe(fill=R):
    """A doe that walks to the left. 30 wide, 40 high."""
    out = "".join(tube(p, w, fill, .5)[0] for p, w in (([(-6, 0), (-6, 10), (-9, 20)], [5, 2.600, 2]), ([(9, 0), (13, 10), (11, 20)], [6, 2.800, 2])))
    out += piece(fill, [(-9, -5), (0, -5), (10, -7), (15, -3)], [(15, -3), (15, 4), (8, 5)], [(8, 5), (0, 5), (-7, 4)], [(-7, 4), (-12, 1), (-9, -5)], width=.6)
    out += "".join(tube(p, w, fill, .5)[0] for p, w in (([(-8, 0), (-9, 8), (-12, 13), (-9, 18)], [5.500, 2.800, 2.200, 2]), ([(12, 0), (10, 9), (15, 13), (15, 21)], [7, 3, 2.200, 2])))
    out += piece(fill, [(-11, 1), (-13, -8), (-11, -16)], [(-11, -16), (-18, -14), (-18, -17), (-12, -21), (-8, -20)], [(-8, -20), (-5, -14), (-3, -5)], width=.6) + path("M-11 -20L-15 -28L-9 -24zM-9 -20L-7 -29L-5 -22z", fill, width=.5) + path("M14 -4C18 -5 19 0 17 3C15 2 14 -1 14 -4z", fill, width=.45)
    return out + circle(-12, -18, .7, K)


T["010134"] = lambda: arms("g", G, 4, "CASTANHEIRA DO VOUGA", *pair(doe(), 18, 21, 34, True), (chestnut_of_vouga(), 50, 54, 66), tide(92, [B, S, B, S], 2.200, 3.500))


def flying_duck():
    """A white wild duck that flies to the left, both wings up. 40 wide, 30 high."""
    out = piece(S, [(2, 0), (4, -12), (14, -20)], [(14, -20), (14, -10), (9, 1)], [(9, 1), (2, 0)], width=.6) + strokes([(6, -4), (12, -15)], [(9, -3), (13, -11)], width=.5)
    out += piece(S, [(-20, -5), (-15, -9), (-11, -5)], [(-11, -5), (-6, 0), (2, -2), (12, 3)], [(12, 3), (21, 6), (20, 8), (12, 8)], [(12, 8), (2, 10), (-7, 6)], [(-7, 6), (-12, 2), (-15, -4)], [(-15, -4), (-20, -3), (-20, -5)], width=.65)
    return out + piece(S, [(-3, 2), (-2, -10), (4, -20)], [(4, -20), (8, -13), (9, -4), (6, 4)], [(6, 4), (2, 5), (-3, 2)], width=.65) + strokes([(1, 0), (4, -14)], [(3, 1), (6, -9)], [(5, 2), (7, -4)], [(10, 5), (18, 7)], width=.5) + circle(-15.5, -6.500, .7, K)


T["010109"] = lambda: arms("Q yb", B, 3, "FERMENTELOS - ÁGUEDA", (big_lyre(G), 50, 56, 42), (flying_duck(), 50, 17, 23), (flying_duck(), 21, 43, 23), (flying_duck(), 79, 43, 23), tide(92, [S, B, S, B, S], 2, 4), (recoloured(M(big_fish(R)), "#n", R), 50, 101, None, 42))


T["010112"] = lambda: arms("Q by", G, 4, "MACINHATA DO VOUGA", (circle(0, 0, 14, P) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".7"/><circle r="12.500" fill="none" stroke="{K}" stroke-width=".4"/>' + rect(-1.600, -2, 3.200, 4, G, .5), 50, 16, 23), *pair(green_eucalyptus(), 17, 47, 58), (locomotive(), 50, 59, None, 47), tide(80, [B, S, B, S, B], 2.400, 3))


def green_eucalyptus():
    """Its trunk, boughs and hanging leaves green. 40 wide, 60 high."""
    return eucalyptus_of_moure().replace(f'"{K}" stroke-width="1.5"', f'"{V}" stroke-width="2"').replace(f'fill="{K}"', f'fill="{V}"')


def gold_distaff_white():
    """A gold distaff wound with white wool, spirals on its stick. 10 wide, 64 high."""
    out = path("M-1.300 -26H1.300V32H-1.300z", G, width=.5) + path("".join(f"M-1.300 {y}L1.300 {y - 3}" for y in range(6, 32, 4)), width=.7) + path("M0 -32L2.200 -27H-2.200z", G, width=.5)
    return out + piece(S, [(-2, 0), (-5, -8), (-5, -17), (-2, -23)], [(-2, -23), (2, -23)], [(2, -23), (5, -17), (5, -8), (2, 0)], [(2, 0), (-2, 0)], width=.6) + path("M-4.500 -17L5 -11M-5.200 -12L4 -5M4.500 -18L-5 -9M5.200 -13L-3.500 -4", width=.6) + path("M-5.300 -13L5.300 -9V-7L-5.300 -11z", G, width=.45)


T["010119"] = lambda: arms("Q yg", V, 4, "VALONGO DO VOUGA", (big_oak(G), 50, 39, 72), (bunch(G, S), 20, 53, 28), (gold_distaff_white(), 85, 51, 44), tide(77, [S, B, S, B, S, B, S], 2.200, 3.500), scroll=S)


# Anadia
def hazelnuts():
    """A white twig: a hanging leaf below, three gold hazelnuts in white husks. 40 wide, 44 high."""
    nut = piece(G, [(-5, 2), (-5, -5), (0, -8)], [(0, -8), (5, -5), (5, 2)], [(5, 2), (0, 5), (-5, 2)], width=.6) + path("M-2 -6V3M2 -6V3", width=.4) + path("M-5 4L-9 -3L-7 -9L-4.500 -2L0 1L4.500 -2L7 -9L9 -3L5 4L0 6z", S, width=.6)
    leaf_ = path("M0 -1C-9 -4 -12 6 -9 12C-6 17 -2 18 0 22C2 18 6 17 9 12C12 6 9 -4 0 -1z", S, width=.6) + path("M0 0V20M0 4L-7 8M0 4L7 8M0 9L-6 13M0 9L6 13", width=.5)
    stalk = path("M0 4C0 -2 -6 -4 -9 -5M0 4C0 -2 6 -4 9 -5M0 4V-12", line=K, width=2.200) + path("M0 4C0 -2 -6 -4 -9 -5M0 4C0 -2 6 -4 9 -5M0 4V-12", line=S, width=1.300)
    return stalk + leaf_ + turned(nut, -28, -11, -6) + turned(nut, 28, 11, -6) + f'<g transform="translate(0 -15)">{nut}</g>'


def road_of_stones():
    """A white band from lower left to upper right, black paving stones in three rows."""
    import random
    dice, out = random.Random(5), path("M-80 -11H80V11H-80z", S, width=.8)
    for y in (-10, -3.300, 3.400):
        x = -78 + dice.random() * 5
        while x < 78:
            w = dice.uniform(5, 9.500)
            out += path(f"M{x + 1:.1f} {y + .6}L{x + w - .8:.1f} {y}L{x + w:.1f} {y + 4.6}L{x + w - 1.500:.1f} {y + 6}L{x:.1f} {y + 5.600}z", K, K, .3)
            x += w + 1.200
    return f'<g transform="translate(50 47) rotate(-45)">{out}</g>'


T["010304"] = lambda: arms("Q yb", B, 4, "AVELÃS DE CAMINHO", road_of_stones(), (hazelnuts(), 26, 25, 42), (hazelnuts(), 73, 81, 42))


def gold_pine_with_boughs():
    """A gold pine: bare boughs with tufts of needles, five cones, spread roots. 74 wide, 88 high."""
    out = tube([(0, 38), (0, 18), (0, -6), (0, -22)], [9, 6, 4.500, 2.500], G, .6)[0]
    roots = "".join(path(f"M{s * 3} 34C{s * 6} 39 {s * 12} 36 {s * 20} 40C{s * 12} 41 {s * 8} 44 {s * 2} 41z", G, width=.5) for s in (-1, 1)) + path("M-3 36L-5 46L0 42L4 47L3 36z", G, width=.5)
    ends = []
    for s in (-1, 1):
        for pts in ([(0, 8), (s * 12, 2), (s * 26, -6), (s * 32, -14)], [(0, -2), (s * 10, -10), (s * 20, -22), (s * 22, -30)], [(0, -10), (s * 6, -20), (s * 8, -27), (s * 8, -34)]):
            out += tube(pts, [4, 3, 2.200, 1.400], G, .5)[0]
            ends += [pts[-1], pts[-2]]
    ends += [(0, -24)]
    tuft = "".join(turned(path("M-.6 0L0 -10L.6 0z", G, width=.35), a) for a in range(-75, 90, 25))
    nut = path("M0 -5C4 -3 4 3 0 5C-4 3 -4 -3 0 -5z", G, width=.55) + path("M-2.500 -2L2 3M-3 1L0 4M2.500 -2L-2 3M3 1L0 4", width=.5)
    out += "".join(turned(tuft, x * 1.700, x, y) for x, y in ends)
    return roots + out + "".join(f'<g transform="translate({x} {y})">{nut}</g>' for x, y in ((-21, -8), (21, -8), (-9, -18), (9, -18), (0, -30)))


T["010305"] = lambda: arms("Q wg", V, 4, "AVELÃS DE CIMA", (gold_pine_with_boughs(), 50, 56, 92), (hazelnuts(), 20, 75, 31), (wheel_with_teeth(S, 14), 82, 75, 29))


def blue_book_with_quill():
    """A blue open book with white pages below, a white quill across it. 50 wide, 30 high."""
    out = path("M-25 -10C-16 -14 -6 -13 0 -9C6 -13 16 -14 25 -10V13C16 10 6 11 0 15C-6 11 -16 10 -25 13z", S, width=.65) + path("M-22 -12C-14 -15 -5 -14 0 -10C5 -14 14 -15 22 -12V9C14 6 5 7 0 11C-5 7 -14 6 -22 9z", B, width=.6) + path("M0 -10V11", line=S, width=.7)
    return out + piece(S, [(16, 5), (4, 3), (-12, -5), (-17, -12)], [(-17, -12), (-4, -11), (8, -3), (16, 5)], width=.55) + strokes([(-13, -10), (2, -2), (18, 8)], [(-8, -9), (-6, -5)], [(-2, -7), (0, -2)], [(4, -4), (5, 1)], width=.5)


T["010307"] = lambda: arms("w", V, 3, "MOITA - ANADIA", (blue_book_with_quill(), 50, 17, None, 38), *pair(green_eucalyptus().replace(f'"{V}"', f'"{G}"'), 25, 56, 54), (fountain(), 50, 93, 25), folds="looped")


def bent_vine(fruit=P, leaf=V):
    """A bent vine with roots, leaves and tendrils and three bunches. 40 wide, 62 high."""
    wood = tube([(2, 27), (4, 14), (-3, 4), (2, -8), (0, -18), (-6, -26)], [6, 4.500, 4, 3.200, 2.400, 1.200], leaf, .5)[0] + tube([(-1, 5), (-10, -3), (-13, -10)], [3, 2, 1.200], leaf, .5)[0] + tube([(2, -6), (10, -12), (14, -18)], [2.800, 2, 1.200], leaf, .5)[0]
    root = path("M0 25L-14 31L-4 29L-6 34L1 29L6 35L5 29L15 32L5 25z", leaf, width=.5)
    curl = path("M-6 -26c-4 -4 -9 0 -6 3M14 -18c3 -5 8 -3 6 1M-13 -10c-5 -3 -8 1 -5 4", line=leaf, width=1)
    out = curl + root + wood
    for x, y, t in ((-6, -25, -30), (7, -23, 30), (-14, -9, -60), (14, -16, 60), (3, -14, 20), (-7, -2, -20)):
        out += f'<g transform="translate({x} {y}) rotate({t}) scale(.55)">{c.vine_leaf(leaf)}</g>'
    return out + "".join(f'<g transform="translate({x} {y}) scale(.48)">{bunch(fruit, leaf)}</g>' for x, y in ((-6, -15), (-14, 3), (13, -5)))


T["010309"] = lambda: arms("Q bw", S, 4, "SANGALHOS", (bicycle_wheel(G, G), 50, 19, 29), *pair(bent_vine(), 17, 48, 58), tide(79, [B, S, B], 3.200, 2.500))
T["010310"] = lambda: arms("Q yp", G, 4, "S. LOURENÇO DO BAIRRO", path("M-2 34.600H102V37.400H-2zM-2 69.600H102V72.400H-2zM31.600 -2H34.400V124H31.600zM65.600 -2H68.400V124H65.600z", K, width=0), *pair(bunch(P, V), 16, 18, 25), *pair(bunch(P, V), 20, 85, 24), (closed_open_crown(), 50, 54, None, 29))


def closed_open_crown():
    """An old open red crown with five leaves. 40 wide, 24 high."""
    leaf3 = path("M-1.500 0L-2 -5L-6 -4L-5 -8L-2.500 -8L0 -13L2.500 -8L5 -8L6 -4L2 -5L1.500 0z", R, width=.5)
    out = "".join(f'<g transform="translate({x} {y}) rotate({x * .9}) scale({k})">{leaf3}</g>' for x, y, k in ((-17, 1, .75), (17, 1, .75), (-9, 3, .9), (9, 3, .9), (0, 4, 1)))
    return out + path("M-17 0C-8 5 8 5 17 0L14 10C7 14 -7 14 -14 10z", R, width=.6) + strokes([(-16, 3), (0, 8), (16, 3)], [(-15, 7), (0, 11), (15, 7)], width=.5)


def burning_sword():
    """A red wavy sword in a gold glory with points. 26 wide, 60 high."""
    glow = "M" + "L".join(f"{(13 if i % 2 else 9) * math.sin(math.radians(i * 10)):.1f} {(30 if i % 2 else 25) * -math.cos(math.radians(i * 10)):.1f}" for i in range(36)) + "z"
    blade = path("M-2.200 12" + "".join(f"q{-2 if i % 2 else 2} -3.500 0 -7" for i in range(4)) + "L0 -25L2.200 -16" + "".join(f"q{2 if i % 2 else -2} 3.500 0 7" for i in range(4)) + "z", R, width=.5)
    return path(glow, G, width=.55) + blade + path("M-6.500 9C-3 13 3 13 6.500 9L6 13C3 15 -3 15 -6 13zM-1.300 14H1.300V22H-1.300z", R, width=.5) + circle(0, 23, 1.900, R)


T["010312"] = lambda: arms("Q wb", B, 4, "VILA NOVA DE MONSARROS", wavy_band([S, B, S], 9, 2.600, 5), (burning_sword(), 17, 30, 47), (bent_vine(G, S), 71, 81, 60))
T["010313"] = lambda: arms("Q py", G, 4, "VILARINHO DO BAIRRO - ANADIA", *pair(bunch(P, V, tendrils=True), 23, 21, 32), *pair(bunch(P, V, tendrils=True), 26, 88, 32), (red_balance_white_pans().replace(f'"{R}"', f'"{P}"'), 50, 54, None, 46))


# Arouca, second part
def white_tongs():
    """White pincers, half open, their jaws round. 14 wide, 62 high."""
    return "".join(path(f"M{s * 1} -14C{s * 9} -18 {s * 8} -30 0 -30", line=K, width=3.600) + path(f"M{s * 1} -14C{s * 9} -18 {s * 8} -30 0 -30", line=S, width=2.300) + path(f"M{-s * 1} -15L{s * 1} -12L{s * 5} 30L{s * 2.5} 31L{-s * 1.5} -10z", S, width=.55) for s in (-1, 1)) + circle(0, -13, 1.300, K)


T["010413"] = lambda: arms("y", V, 3, "MANSORES - AROUCA", (turned(white_tongs(), 62), 48, 18, None, 46), (turned(palm(G, 60, 15, 11), -66), 50, 17, None, 50), (castle(S, R), 50, 55, None, 56), (f'<g transform="translate(-5 0) rotate(62)">{c.ear(G, stalk=20, beard=4, n=9)}</g><g transform="translate(5 0) rotate(-62)">{c.ear(G, stalk=20, beard=4, n=9)}</g>', 50, 93, None, 78), folds="looped")
T["010414"] = lambda: arms("y", B, 3, "MOLDES", (turned(palm(G, 60, 15, 11), -52), 50, 26, None, 50), *pair(gold_mill_wheel_askew(), 29, 72, 42), tide(88, [S, B, S], 3, 2.500), folds="looped")


def river_fork():
    """White rivers from both upper corners that meet and run down, a blue thread in them."""
    out = ""
    for wide, col in ((13.6, K), (12.2, S), (4, B)):
        out += path("M-6 -8C2 2 8 6 10 14C13 22 22 22 25 31C27 38 37 38 41 47C44 53 50 54 50 62M106 -8C98 2 92 6 90 14C87 22 78 22 75 31C73 38 63 38 59 47C56 53 50 54 50 62M50 60C46 68 46 72 50 78C54 84 54 90 50 96C46 102 46 108 50 124", line=col, width=wide)
    return out


T["010415"] = lambda: arms("w", V, 3, "ROSSAS - AROUCA", mound(76, 112, G, 50, 66), river_fork(), (cross_of_malta_big(S), 50, 20, 32))


def gold_bell_stand():
    """A low broad bell tower of gold stone, its bell beam in an arched opening. 40 wide, 42 high."""
    out = path("M-19 21V17H-16V12H-14V-15H-17V-19H17V-15H14V12H16V17H19V21z", G, width=.7) + path("M-17 -19V-22H-13V-19zM17 -19V-22H13V-19zM-3 -19V-21H3V-19z", G, width=.5)
    out += path("M-8 9V-4C-8 -12 8 -12 8 -4V9z", V, width=.6) + path("M-8 -1H8V2C4 5 -4 5 -8 2z", G, width=.55)
    return out + path("M-14 -10H-6M6 -10H14M-14 -4H-8M8 -4H14M-14 2H-8M8 2H14M-14 8H-8M8 8H14M-16 12H16M-16 17H16M-10 -15V-10M0 -15V-10M10 -15V-10M-11 -4V2M11 -4V2M-11 8V12M0 9V12M11 8V12M-8 12V17M4 12V17M-12 17V21M0 17V21M12 17V21M-14 -15H14", width=.5)


T["010416"] = lambda: arms("y", V, 3, "SANTA EULÁLIA - AROUCA", (dove_of_the_ghost(), 50, 19, None, 44), (gold_bell_stand(), 25, 55, 38), (bunch(P, S, tendrils=True), 76, 54, 36), tide(79, [S, B, S], 3.200, 2.500))


def gorse():
    """A green gorse: stiff stems with thorns, gold flowers at their tips. 74 wide, 66 high."""
    out = ""
    for a, h in ((-62, 40), (-38, 50), (-14, 58), (10, 60), (34, 52), (58, 42)):
        stem = path(f"M0 0L0 {-h}", line=V, width=2) + path("".join(f"M0 {-y}L{s * 4.5} {-y - 4}L0 {-y - 2}z" for y in range(8, h - 4, 5) for s in (-1, 1)), V, width=.35)
        flower = "".join(path(f"M0 {-h + dy}c{s * 1} -3 {s * 4} -5 {s * 5} -8c{s * -4} 0 {s * -6} 4 {s * -5} 8z", G, width=.45) for dy in (0, 7) for s in (-1, 1)) + path(f"M0 {-h}C-2 {-h - 3} -1 {-h - 6} 0 {-h - 8}C1 {-h - 6} 2 {-h - 3} 0 {-h}z", G, width=.45)
        out += turned(stem + flower, a)
    return out + path("M-1 -2C-6 2 -12 0 -20 3C-12 4 -8 4 -4 4L-9 8L-1 5L0 10L2 5L9 8L5 4C10 4 14 4 20 3C12 0 6 2 1 -2z", V, width=.5)


T["010417"] = lambda: arms("b", S, 3, "S. MIGUEL DO MATO - AROUCA", (balance_on_sword(R, B), 50, 20, None, 46), (gorse(), 50, 76, 68))


def olive_boughs():
    """Two green olive boughs with black olives that bend up both sides, a red bow below. 90 wide, 74 high."""
    out = ""
    for s in (-1, 1):
        pts = [(s * 3, 33), (s * 18, 28), (s * 31, 12), (s * 37, -8), (s * 34, -34)]
        out += tube(pts, [2, 1.800, 1.600, 1.300, .8], V, .4)[0]
        soft_ = figures.soft(pts, 5)
        for i in range(2, len(soft_) - 1, 2):
            (x, y), (x2, y2) = soft_[i], soft_[i + 1]
            a = math.degrees(math.atan2(y2 - y, x2 - x))
            out += d.leaf(x, y, a + 42, 12, 2.600, V, .45) + d.leaf(x, y, a - 42, 12, 2.600, V, .45)
            if i % 4 == 0:
                out += circle(x + s * 3, y - 3, 1.700, K) + circle(x - s * 3, y + 1, 1.700, K)
        out += d.leaf(s * 34, -34, -90 + s * 8, 10, 2.600, V, .45)
    return out + path("M-3 31C-9 25 -16 28 -14 31C-12 34 -7 33 -3 32zM3 31C9 25 16 28 14 31C12 34 7 33 3 32zM-2 33L-10 39L-7 40L0 35L7 40L10 39L2 33zM-3 30H3V34H-3z", R, width=.5)


T["010418"] = lambda: arms("r", S, 3, "TROPEÇO", *(path(f"M{x - 2} 10h4v7h7v4h-7v7h-4v-7h-7v-4h7z", B, width=.4) for x in (19, 50, 81)), (olive_boughs(), 50, 74, None, 90), (red_millstone(G).replace(f'"{G}"', f'"{S}"'), 50, 60, 33))


def double_belfry():
    """A red bell gable with two arches, a blue bell in each, a gold door, a cross. 46 wide, 50 high."""
    out = path("M-22 25V7H-17V-14H-20V-18H20V-14H17V7H22V25z", R, width=.7) + path("M-17 -18V-22H-13V-18zM13 -18V-22H17V-18zM-4 -18L0 -21L4 -18z", R, width=.5) + path("M-1 -20V-24H-4V-26H-1V-29H1V-26H4V-24H1V-20z", R, width=.4)
    out += path("M-22 7H22M-22 13H22M-22 19H22M-17 -10H17M-17 -4H17M-17 2H17M-15 7V13M-7 7V13M1 7V13M9 7V13M17 7V13M-19 13V19M-11 13V19M11 13V19M19 13V19M-15 19V25M-8 19V25M8 19V25M15 19V25M-12 -14V-10M0 -14V-10M12 -14V-10M-15 -10V-4M15 -10V-4M-14 2V7M-4 2V7M4 2V7M14 2V7", width=.5)
    bell_ = path("M-4 5C-3 2 -3 -2 0 -4C3 -2 3 2 4 5zM-1 -4V-6H1V-4z", B, width=.45) + circle(0, 6, 1, B)
    for x in (-8, 8):
        out += path(f"M{x - 5.5} 4V-4C{x - 5.5} -11 {x + 5.5} -11 {x + 5.5} -4V4z", G, width=.6) + f'<g transform="translate({x} -2) scale(.95)">{bell_}</g>'
    return out + path("M-3 25V19C-3 15 3 15 3 19V25z", G, width=.6)


T["010419"] = lambda: arms("r", G, 3, "URRÔ - AROUCA", (double_belfry(), 50, 26, 46), *pair(cob(G, V), 15, 58, 36), mound(83, 110, V, 12, 30), mound(83, 110, V, 88, 30), mound(76, 112, V, 50, 42), folds="looped")


def dry_wall(top=82):
    """Black stones with white joints from side to side."""
    import random
    dice, out = random.Random(3), rect(-2, top, 104, 124 - top, S, .6)
    for i, y in enumerate(range(top + 1, 122, 7)):
        x = -4 - dice.random() * 6
        while x < 102:
            w = dice.uniform(9, 18)
            out += path(f"M{x + 1:.1f} {y + .8}L{x + w - 2:.1f} {y}L{x + w - .8:.1f} {y + 2}L{x + w - 1.300:.1f} {y + 5.500}L{x + 2:.1f} {y + 6}L{x:.1f} {y + 4}z", K, K, .4)
            x += w
    return out


T["010420"] = lambda: arms("r", G, 3, "VÁRZEA - AROUCA", (red_globe_with_gold(S), 21, 21, 32), (cross_of_christ(R, S), 78, 21, 28), *(bar(y, 7.500, col, 2, 3.5) for y, col in ((50, B), (57.5, S), (65, B))), dry_wall())


# Castelo de Paiva
def hanging_half_wheel():
    """The lower half of a gold mill wheel with bent paddles. 76 wide, 42 high."""
    out = "".join(turned(path("M-1.500 24H1.500V31L6 33V36.500L-1.500 34z", G, width=.5), a) for a in (-84, -60, -36, -12, 12, 36, 60, 84))
    out += path("M-26 0A26 26 0 0 0 26 0H22A22 22 0 0 1 -22 0z", G, width=.65) + path("M-26 -1.500H26V2H-26z", G, width=.55)
    out += "".join(turned(path("M-1.300 3H1.300V22H-1.300z", G, width=.5), a) for a in (-68, -45, -22, 0, 22, 45, 68))
    return out + circle(0, 0, 5.500, G) + f'<circle r="5.500" fill="none" stroke="{K}" stroke-width=".6"/>' + circle(0, 0, 2, R)


T["010612"] = lambda: arms("y", R, 3, "BAIRROS - CASTELO DE PAIVA", (big_lyre(G), 21, 19, 30), (bunch(G, S), 78, 20, 30), *(bar(y, 7.500, col, 2.400, 3) for y, col in ((46, S), (53.5, B), (61, S))), (hanging_half_wheel(), 50, 89, None, 68))


def black_furnace():
    """A black oven of stone with white joints on a low foot, a gold mouth and red flames. 40 wide, 26 high."""
    out = path("M-20 13V9H-16C-17 -18 17 -18 16 9H20V13z", K, width=.4) + path("M-16 9H16", line=S, width=.7) + path("M-12.500 -4L-9 -1.500M-9 -9L-6.500 -5.500M-3 -11.500L-2 -7.500M3 -11.500L2 -7.500M9 -9L6.500 -5.500M12.500 -4L9 -1.500M-14 3L-10.500 3M14 3L10.500 3M-12 9V13M-4 9V13M4 9V13M12 9V13", line=S, width=.7)
    out += path("M-10 9C-11 -10 11 -10 10 9z", G, width=.5)
    return out + piece(R, [(-8, 9), (-9, 4), (-6, 0)], [(-6, 0), (-5, 3), (-3, 4)], [(-3, 4), (-4, 0), (-1, -5)], [(-1, -5), (0, -1), (2, 3)], [(2, 3), (3, 1), (5, -1)], [(5, -1), (7, 3), (8, 9)], [(8, 9), (-8, 9)], width=.45) + piece(G, [(-3, 9), (-2, 5), (0, 3)], [(0, 3), (3, 6), (3, 9)], [(3, 9), (-3, 9)], width=.3)


def lamprey():
    """A black lamprey to the left, seven white gill dots, a red eye. 58 wide, 14 high."""
    pts = [(-27, 0), (-18, -4), (-8, -1), (2, 4), (12, 2), (22, -4), (28, -4)]
    return tube(pts, [4.500, 5.500, 5.500, 5, 4.500, 3.500, 1], K, .4)[0] + path("M8 -1C14 -6 20 -8 25 -7L22 -4L12 1z", K, width=.3) + path("M-14 -1C-4 2 2 6 12 3C18 1 22 -3 26 -4", line=S, width=.7) + "".join(circle(-21 + i * 1.900, -2.500 + i * .1, .6, S) for i in range(6)) + circle(-25, -1.500, 1, R)


T["010602"] = lambda: arms("r", G, 3, "FORNOS - CASTELO DE PAIVA", *pair(black_furnace(), 24, 18, 26), (black_furnace(), 50, 54, 26), bar(80, 14, B, 2.600, 3), bar(95, 16, S, 2.600, 3), tide(103, [B], 2.600, 3), (lamprey(), 50, 95, None, 58))


def fire_mountain():
    """A black disc in the middle of a ring of red and gold flames. 30 wide, 36 high."""
    def fire(k):
        return f"M{-13 * k} {14 * k + 2 * (1 - k)}C{-17 * k} {6 * k} {-13 * k} {0} {-10 * k} {-4 * k}L{-7 * k} {2 * k}L{-5 * k} {-12 * k}L{-2 * k} {-6 * k}L0 {-20 * k}L{2 * k} {-6 * k}L{5 * k} {-12 * k}L{7 * k} {2 * k}L{10 * k} {-4 * k}C{13 * k} 0 {17 * k} {6 * k} {13 * k} {14 * k}C{7 * k} {19 * k} {-7 * k} {19 * k} {-13 * k} {14 * k}z"
    return path(fire(1), R, width=.6) + path(fire(.76), G, width=.45) + circle(0, 7, 6, K)


T["010613"] = lambda: arms("Q kw", S, 3, "PARAÍSO - CASTELO DE PAIVA", path("M-2 -2H102V36H-2z", B, width=.7), (crossed_keys(G, S, G, 74), 50, 18, None, 84), (lozenge(B, 30, 34), 25, 57, 34), (lozenge(R, 30, 34), 75, 57, 34), (fire_mountain(), 50, 91, 34))


def white_harp():
    """A white harp, a head at the top of its pillar. 34 wide, 40 high."""
    out = piece(S, [(-13, -12), (-9, -4), (-10, 8), (-6, 17)], [(-6, 17), (-2, 19), (6, 18), (9, 14)], [(9, 14), (14, 0), (17, -13)], [(17, -13), (14, -14), (10, 0), (4, 13)], [(4, 13), (-2, 14), (-5, 8)], [(-5, 8), (-3, -2), (-7, -13)], [(-7, -13), (-13, -12)], width=.65)
    out += path("".join(f"M{-5 + i * 3.2} {-9 + i * .4 - (i % 2)}L{-3 + i * 2} {13 - i * 1.6}" for i in range(6)), line=S, width=.8) + piece(S, [(-7, -11), (2, -7), (10, -13), (17, -12)], [(17, -12), (16, -15), (9, -16), (2, -11), (-6, -15)], [(-6, -15), (-7, -11)], width=.55)
    return out + piece(S, [(-7, -11), (-5, -17), (-10, -21)], [(-10, -21), (-16, -20), (-18, -15)], [(-18, -15), (-14, -14), (-13, -10)], [(-13, -10), (-7, -11)], width=.6) + circle(-12.500, -17.500, .6, K)


def gold_pine_twig():
    """A gold pine twig upright, tufts of needles, two cones. 30 wide, 44 high."""
    fan = "".join(turned(path("M-.6 0L0 -12L.6 0z", G, width=.35), a) for a in range(-80, 90, 20))
    nut = path("M0 -5C4 -3 4 3 0 5C-4 3 -4 -3 0 -5z", G, width=.55) + path("M-2.500 -2L2 3M-3 1L0 4M2.500 -2L-2 3M3 1L0 4", width=.5)
    return tube([(1, 22), (0, 8), (0, -8), (2, -20)], [2.600, 2, 1.600, 1], G, .45)[0] + group(turned(fan, 180), 0, 2) + turned(fan, -70, -1, 0) + turned(fan, 70, 1, 0) + group(fan, 0, -4) + group(nut, -6, -4) + group(nut, 6, -4)


def truss_bridge():
    """A gold bridge of iron lattice on two stone pillars, from side to side."""
    out = "".join(path(f"M{x - 5} 62H{x + 5}L{x + 6} 90H{x - 6}z", G, width=.6) + path(f"M{x - 5} 68H{x + 5}M{x - 5} 74H{x + 5}M{x - 5} 80H{x + 5}M{x} 62V68M{x - 2} 68V74M{x + 2} 74V80M{x - 1} 80V88", width=.45) for x in (17, 83))
    out += path("M-2 54H102V62H-2z", G, width=.7) + path("M-2 56H102M-2 60H102", width=.45)
    return out + path("".join(f"M{x} 56L{x + 8} 60M{x + 8} 56L{x} 60" for x in range(-4, 104, 8)), width=.6)


T["010614"] = lambda: arms("y", V, 3, "PEDORIDO", (white_harp(), 24, 26, 33), (gold_pine_twig(), 77, 25, 35), truss_bridge(), tide(83, [S, B, S, B, S], 2.600, 3), folds="looped")
T["010615"] = lambda: arms("g", G, 3, "RAIVA - CASTELO DE PAIVA", *pair(shell(R), 24, 20, 25), mound(48, 80, V, 14, 34), mound(48, 80, V, 86, 34), mound(42, 80, V, 50, 40), (stone_bridge([(-22, 11, 12), (22, 11, 12)], 23, 6, S, V, 5), 50, 78, None, 104), tide(86, [B, S, B, S], 2.600, 3))
T["010606"] = lambda: arms("p", S, 3, "REAL - CASTELO DE PAIVA", path("M-2 -2H102V34H-2z", R, width=.7), (open_royal_crown(G), 50, 17, None, 56), *pair(c.crescent(P), 21, 52, 26), (c.crescent(P), 50, 69, 26), *pair(c.crescent(P), 26, 91, 26))


def turned_chevron():
    """A chevron that hangs from both upper corners, its point down: blue with a white wavy middle."""
    out = ""
    for wide, col in ((25, K), (23.600, B), (8.400, K), (7, S)):
        out += path("M-10 -12C-4 -8 0 -1 6 1C14 3 15 11 22 14C30 17 32 27 40 31L50 47L60 31C68 27 70 17 78 14C85 11 86 3 94 1C100 -1 104 -8 110 -12", line=col, width=wide)
    return out


T["010607"] = lambda: arms("b", G, 3, "SANTA MARIA DE SARDOURA", mound(62, 118, V, 72, 78), mound(62, 118, V, 28, 78), turned_chevron())


def running_fox():
    """A red fox that runs to the left, its brush up. 78 wide, 36 high."""
    out = piece(R, [(18, -4), (26, -10), (36, -18), (40, -17)], [(40, -17), (38, -8), (29, -2)], [(29, -2), (20, 2), (18, -4)], width=.6)
    for p, w in (([(-12, 2), (-20, 8), (-30, 7), (-33, 10)], [6, 3.400, 2.600, 2]), ([(14, 2), (16, 9), (25, 13), (24, 17)], [7, 3.600, 2.600, 2])):
        out += tube(p, w, R, .55)[0]
    out += piece(R, [(-22, -4), (-10, -7), (4, -5), (17, -6)], [(17, -6), (22, -1), (18, 5)], [(18, 5), (10, 6), (0, 3), (-12, 7)], [(-12, 7), (-20, 5), (-22, -4)], width=.65)
    for p, w in (([(-13, 3), (-16, 11), (-23, 15), (-26, 17)], [6, 3.200, 2.600, 2]), ([(13, 2), (9, 10), (14, 15), (12, 19)], [8, 3.800, 2.600, 2])):
        out += tube(p, w, R, .55)[0]
    out += piece(R, [(-15, -3), (-17, -11), (-24, -13)], [(-24, -13), (-30, -10), (-38, -4)], [(-38, -4), (-36, -1), (-29, -2)], [(-29, -2), (-24, 4), (-18, 6)], [(-18, 6), (-15, -3)], width=.6) + path("M-26 -12L-30 -20L-22 -14zM-21 -13L-20 -21L-16 -10z", R, width=.5)
    return out + circle(-28, -8, .8, K) + circle(-38, -3, 1.100, K) + strokes([(-10, -3), (0, -1)], [(12, -3), (9, 3)], width=.5)


T["010608"] = lambda: arms("r", S, 3, "S. MARTINHO DE SARDOURA", bar(35, 6, B, 2, 4), bar(49, 13, B, 2, 4), bar(63, 6, B, 2, 4), (running_fox(), 50, 89, None, 70))


def bulhoes_cross():
    """A red cross, three little balls at each end. 32 wide."""
    return path("M-4 -12H4V-4H12V4H4V12H-4V4H-12V-4H-4z", R, width=.6) + "".join(turned(path("M-6 -12H6V-14H-6zM-1 -14H1V-16H-1z", R, width=.45) + circle(0, -17, 1.300, R) + circle(-6.500, -13, 1.300, R) + circle(6.500, -13, 1.300, R), a) for a in (0, 90, 180, 270))


def blue_memorial():
    """The memorial of Sobrado: a low arch of blue stone between two walls, a round cross on each. 60 wide, 42 high."""
    out = path("M-30 -4L-22 -8H12L30 -6V20L14 22L-30 18z", B, width=.6) + path("M-14 -5H8V9C0 10 -8 12 -14 15z", G, width=.55)
    out += path("M-30 -4L-26 -2V18.500M-26 -2H14M14 -6V22M14 -2L30 -5M-14 15C-6 12 2 11 14 12M14 5H30M-26 7H-14M-26 12H-14", line=S, width=.8)
    return out + "".join(circle(x, y, r, B) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width=".5"/>' + path(f"M{x} {y - r * .65}V{y + r * .65}M{x - r * .55} {y}H{x + r * .55}", line=S, width=1.200) for x, y, r in ((-19, -12, 6), (21, -13, 8)))


T["010616"] = lambda: arms("b", G, 3, "SOBRADO - CASTELO DE PAIVA", (c.rose(R, G, V), 24, 24, 28), (bulhoes_cross(), 75, 24, 29), (blue_memorial(), 50, 74, None, 58))


# Espinho
def long_cross_of_christ():
    """The cross of Christ with a long lower arm. 50 wide, 76 high."""
    return path("M-13 -38H13L6 -25V-19L12 -19L25 -26V-1L12 -7H6V25L13 38H-13L-6 25V-7H-12L-25 -1V-26L-12 -19H-6V-25z", R, width=.7) + path("M-2.500 -27H2.500V-15.500H15V-10.500H2.500V27H-2.500V-10.500H-15V-15.500H-2.500z", S, width=.6)


T["010708"] = lambda: arms("g", G, 3, "GUETIM", (long_cross_of_christ(), 50, 43, 74), *pair(cob(R, V), 13, 22, 34), *pair(bunch(P, V), 17, 63, 33), tide(83, [V, S, V, S, V, S], 2.200, 3.500), folds="looped")


def lion_face(fill=S):
    """The head of a lion that looks at us: a mane of locks, a red tongue. 30 wide, 34 high."""
    mane = "M" + "L".join(f"{(15 if i % 2 else 11) * math.sin(math.radians(i * 12)):.1f} {(18 if i % 2 and 90 < i * 12 < 270 else 15 if i % 2 else 11.5) * -math.cos(math.radians(i * 12)):.1f}" for i in range(30)) + "z"
    out = path(mane, fill, width=.65) + "".join(path(f"M{s * 4} -8C{s * 5} -13 {s * 10} -12 {s * 8.5} -6z", fill, width=.5) for s in (-1, 1))
    out += piece(fill, [(-8, -5), (-4, -9), (0, -8), (4, -9), (8, -5)], [(8, -5), (8, 2), (5, 5), (4, 9)], [(4, 9), (0, 11), (-4, 9)], [(-4, 9), (-5, 5), (-8, 2), (-8, -5)], width=.6)
    out += path("M-2.500 7.500H2.500C2 13 -2 13 -2.500 7.500z", R, width=.45) + path("M-2.200 2.500H2.200L0 5.200z", K, width=.2) + circle(-3.800, -2, 1, K) + circle(3.800, -2, 1, K)
    return out + path("M0 5V7C-1.500 8 -3.500 7.500 -4 6.500M0 7C1.500 8 3.500 7.500 4 6.500M-6 -4.500L-2.500 -3.500M6 -4.500L2.500 -3.500M-1.500 -4L-2 2M1.500 -4L2 2", width=.55) + "".join(path(f"M{s * 9} {y}L{s * 12} {y + 2}", width=.5) for s in (-1, 1) for y in (-3, 1, 5))


def leopard_with_crescent():
    """A white lion that walks to the left and looks at us, a red crescent on its shoulder."""
    head = f'<g transform="translate(-13 -31) scale(.95)">{head_of_lion(S)}</g>'
    body = lion_that_walks()
    assert head in body
    return body.replace(head, f'<g transform="translate(-13 -33)">{lion_face()}</g>') + f'<g transform="translate(4 -22) scale(.34)">{c.crescent(R)}</g>'


T["010704"] = lambda: arms("w", B, 3, "PARAMOS - ESPINHO", (leopard_with_crescent(), 50, 32, None, 78), bar(73, 6, S, 2.600, 2.500), bar(85, 6, S, 2.600, 2.500), (lying_tun(G, K), 50, 103, None, 26), folds="looped")


def black_boat_white_sail():
    """A black boat with a high bow and stern, one big white sail. 62 wide, 58 high."""
    out = path("M-4 -29L-2 -30L2 22H0z", K, width=.3) + path("M-22 14C-14 0 -7 -14 -2 -28L18 -26C22 -10 24 0 28 12C12 9 -4 9 -22 14z", S, width=.7) + strokes([(3, -26), (6, -8), (6, 9)], [(12, -26), (16, -8), (18, 9)], width=.5)
    return out + path("M-31 13L-27 12C-22 20 18 22 26 14L31 10C28 22 18 28 0 28C-16 28 -26 24 -31 13z", K, width=.4)


def coiled_rope():
    """A red rope coiled in a ring. 28 wide."""
    out = "".join(f'<circle r="{r}" fill="none" stroke="{K}" stroke-width="3.300"/><circle r="{r}" fill="none" stroke="{R}" stroke-width="2.300"/><circle r="{r}" fill="none" stroke="{K}" stroke-width="2.300" stroke-dasharray=".35 1.500"/>' for r in (12, 8.700, 5.400, 2.100))
    return path("M9 9L15 13", line=K, width=3.300) + path("M9 9L15 13", line=R, width=2.300) + out


T["010705"] = lambda: arms("y", B, 3, "SILVALDE", *(bar(y, 5, S, 1.800, 5) for y in (44, 56, 68, 80, 92, 104)), path("M-2 -2H102V36H-2z", S, width=.7), (cob(G, V), 17, 18, 29), (shell(G), 50, 18, 27), (coiled_rope(), 82, 18, 28), (black_boat_white_sail(), 50, 78, None, 72))


# Santa Maria da Feira
def white_monument():
    """A white obelisk with a ball on its top, on a high pedestal with a broad foot. 40 wide, 88 high."""
    out = path("M-3.800 6L-2 -38H2L3.800 6z", S, width=.65) + circle(0, -41, 2.800, S) + f'<circle cy="-41" r="2.800" fill="none" stroke="{K}" stroke-width=".55"/>'
    out += path("M-5 6H5V9H-5zM-5.500 9L-6 26H6L5.500 9zM-7 26H7V29H-7zM-7 29L-7.500 40H7.500L7 29zM-20 44L-7.500 40H7.500L20 44z", S, width=.6) + path("M0 1a2 3 0 1 0 .1 0zM0 31a2.500 3 0 1 0 .1 0z", K, width=.2)
    return out + path("M-2.300 -30H2.300M-3 -12H3M-3.400 -4H3.400", width=.5) + path("M0 16a2.500 2.500 0 1 0 .1 0", width=.6)


def crown_of_mary():
    """The closed gold crown with a star on it instead of the globe."""
    return closed_crown() + f'<g transform="translate(0 -13) scale(.24)">{c.star(5, G)}</g>'


def white_cross_florence():
    """A white cross with lilies at its ends, a thin red cross in it. 34 wide."""
    out = "".join(turned(path("M-3 0V-9C-7 -9 -8 -13 -5 -14C-4 -14 -3.500 -13 -3.500 -12L-2 -12.500L0 -18L2 -12.500L3.500 -12C3.500 -13 4 -14 5 -14C8 -13 7 -9 3 -9V0z", S, width=.6), a) for a in (0, 90, 180, 270)) + rect(-2.700, -2.700, 5.400, 5.400, S, 0)
    return out + path("M-1.200 -10H1.200V-1.200H10V1.200H1.200V10H-1.200V1.200H-10V-1.200H-1.200z", R, width=.5)


T["010902"] = lambda: arms("Q wr", B, 4, "ARRIFANA - SANTA MARIA DA FEIRA", (white_monument(), 50, 57, 94), (crown_of_mary(), 21, 46, 32), (white_cross_florence(), 79, 46, 33))


def tall_boot():
    """A high gold boot, its toe to the left. 30 wide, 36 high."""
    return piece(G, [(-3, -18), (3, -17), (9, -18)], [(9, -18), (8, -4), (9, 8), (9, 13)], [(9, 13), (2, 13), (-2, 12)], [(-2, 12), (-10, 14), (-17, 13)], [(-17, 13), (-17, 8), (-8, 6), (-3, 0)], [(-3, 0), (-2, -8), (-3, -18)], width=.7) + path("M-17 13C-10 14.500 -6 13 -2 12.500H9V17H2V14.500C-3 15 -8 16.500 -17 15.500z", G, width=.6) + strokes([(-2.500, -13), (3, -12), (8.500, -13)], [(-4, 2), (0, 4), (0, 8)], [(4, -8), (5, 4)], width=.5)


T["010904"] = lambda: arms("y", R, 3, "ESCAPÃES", (mitre(S, R), 50, 19, 31), (cross_of_malta_big(S), 50, 58, 37), *pair(cob(G, G), 17, 60, 36), (tall_boot(), 50, 97, 31), folds="looped")


def green_rye_sheaf():
    """Six green ears of wheat in a low fan, a red ribbon. 52 wide, 34 high."""
    out = "".join(turned(c.ear(V, stalk=14, beard=3, n=7), a, 0, 8) for a in (-56, 56, -34, 34, -12, 12))
    return out + path("M-3 6H3V10H-3zM-3 8C-10 2 -15 12 -24 6L-22 11C-15 16 -10 9 -3 9.500zM3 8C10 2 15 12 24 6L22 11C15 16 10 9 3 9.500z", R, width=.5)


T["010908"] = lambda: arms("b", G, 3, "FORNOS - SANTA MARIA DA FEIRA", (blue_globe_with_white(), 50, 21, 33), *pair(white_dolmen().replace(f'"{K}"', '"#n"').replace(f'"{S}"', f'"{K}"').replace('"#n"', f'"{S}"'), 25, 54, 28), (green_rye_sheaf(), 50, 91, 36))


def blue_glory_with_balance():
    """A blue sun of points with a gold balance on an upright white sword. 50 wide."""
    ray = "M" + "L".join(f"{(25 if i % 2 else 20.5) * math.sin(math.radians(i * 7.5)):.1f} {(25 if i % 2 else 20.5) * -math.cos(math.radians(i * 7.5)):.1f}" for i in range(48)) + "z"
    return path(ray, B, width=.6) + f'<g transform="translate(0 0) scale(.55)">{balance_on_sword(S, G)}</g>'


T["010914"] = lambda: arms("g", S, 3, "MILHEIRÓS DE POIARES", (blue_glory_with_balance(), 50, 21, 36), *pair(high_maize(), 16, 63, 64), (wheel_with_teeth(R, 14, 4), 50, 69, 41))


def big_pine_of_gold():
    out = ""
    for x, y, k in ((0, -30, 1.1), (-11, -26, 1), (11, -26, 1), (-20, -17, 1), (20, -17, 1), (-26, -6, .95), (26, -6, .95), (-8, -17, 1), (8, -17, 1), (-17, -5, .95), (17, -5, .95), (-24, 5, .85), (24, 5, .85), (-13, 5, .85), (13, 5, .85), (0, -10, 1), (0, -21, 1)):
        out += f'<g transform="translate({x} {y}) rotate({x * 1.6}) scale({k})">' + "".join(turned(path("M-1.500 0C-2.200 -4 -1 -8 0 -11C1 -8 2.200 -4 1.500 0z", G, width=.4), a) for a in range(-100, 120, 25)) + "</g>"
    out += tube([(0, 32), (0, 14), (0, -14)], [7, 5, 1.500], G, .6)[0] + path("M0 14L-14 2M0 14L14 2M0 4L-9 -8M0 4L9 -8M0 -4V-20", line=K, width=2.400) + path("M0 14L-14 2M0 14L14 2M0 4L-9 -8M0 4L9 -8M0 -4V-20", line=G, width=1.500)
    return out + "".join(path(f"M{s * 2} 28C{s * 6} 33 {s * 14} 30 {s * 24} 33C{s * 15} 35 {s * 9} 38 {s} 34z", G, width=.5) for s in (-1, 1)) + path("M-2 30L-5 39L0 35L4 40L3 30z", G, width=.5)


T["010916"] = lambda: arms("Q yr", R, 4, "MOZELOS - SANTA MARIA DA FEIRA", (cross_of_malta_big(S), 50, 19, 29), *(path(f"M{x - 1.4} {y - 4}h2.800v2.600h2.600v2.800h-2.600v2.600h-2.800v-2.600h-2.600v-2.800h2.600z", S, width=.45) for x, y in ((9, 9), (91, 9), (9, 47), (91, 47), (11, 82), (89, 82), (50, 107))), (big_pine_of_gold(), 50, 67, 66))


# Estarreja
def milk_can():
    """A white milk can with two handles. 26 wide, 38 high."""
    out = "".join(path(f"M{s * 11} -8C{s * 15} -8 {s * 14} -3 {s * 13} 0", line=K, width=2.600) + path(f"M{s * 11} -8C{s * 15} -8 {s * 14} -3 {s * 13} 0", line=S, width=1.500) for s in (-1, 1))
    return out + path("M-12 19V-4C-12 -9 -7 -10 -6 -13H6C7 -10 12 -9 12 -4V19zM-7 -13V-19H7V-13z", S, width=.7) + path("M-12 14H12M-7 -16H7M-12 -4C-6 -2 6 -2 12 -4", width=.5)


T["010801"] = lambda: arms("Q wb", B, 4, "AVANCA", (rod_with_snake().replace(f'"{S}"', f'"{G}"'), 50, 46, 80), (milk_can(), 18, 48, 34), (recoloured(anvil(), "#n", S), 82, 46, None, 30), bar(92, 6, S, 2.400, 3), bar(105, 6, S, 2.400, 3))


def blue_disc():
    """A blue millstone, its round hole gold. 28 wide."""
    return circle(0, 0, 14, B) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(0, 0, 4, G) + f'<circle r="4" fill="none" stroke="{K}" stroke-width=".6"/>'


def flat_bridge():
    """A black bridge with a flat road, white joints and two arches, from side to side."""
    out = rect(-2, 64, 104, 34, K, .4) + path("M-2 68H102" + "".join(f"M-2 {y}H102" for y in range(73, 98, 5)) + "".join(f"M{x + (i % 2) * 5} {68 + i * 5}v5" for i in range(6) for x in range(0, 102, 10)), line=S, width=.6)
    for x in (27, 73):
        out += path(f"M{x - 14} 99V86C{x - 14} 70 {x + 14} 70 {x + 14} 86V99z", K, S, 1) + path(f"M{x - 11} 99V86C{x - 11} 73 {x + 11} 73 {x + 11} 86V99z", G, width=.6)
    return out


T["010810"] = lambda: arms("p", G, 3, "BEDUÍDO", (shell(P), 50, 24, 34), (wheel_with_teeth(B, 14), 17, 40, 27), (blue_disc(), 83, 40, 25), flat_bridge(), bar(101, 10, B, 2.600, 3))


def moliceiro(hull=G, trim=K, sail=S, line=G):
    """A boat of the lagoon of Aveiro to the left: its long bow curls up, a high pointed sail. 86 wide, 78 high."""
    out = path("M-16 26L4 -40", line=K, width=2) + path("M-4 26L6 -40", line=trim if hull == G else hull, width=1.600)
    out += path("M-32 4L-14 -9M-30 6L-12 -5M-14 -9L4 -36", line=line, width=.8)
    out += path("M6 -40C10 -18 10 4 14 27C6 24 -6 24 -12 26C-10 2 -2 -18 6 -40z", sail, width=.7) + strokes([(4, -30), (3, 0), (6, 25)], [(1, -14), (-4, 8), (-3, 24)], width=.5)
    out += path("M-42 6C-42 -2 -36 -6 -30 -4C-36 -2 -37 3 -35 9C-30 20 -18 25 0 26C16 27 26 27 32 24V14H37V18H42V34C20 40 -8 38 -20 33C-34 27 -42 18 -42 6z", hull, width=.75)
    out += path("M-40 5C-39 0 -36 -3 -32 -3.500C-37 -1 -38 4 -36 10C-31 21 -18 27 0 28C16 29 28 29 34 26V30C16 33 -8 32 -20 28C-32 23 -39 15 -40 5z", trim, width=.4)
    return out + path("M35 20L36 31M39 20V31", line=trim, width=1.100)


T["010805"] = lambda: arms("y", R, 3, "PARDILHÓ - ESTARREJA", (crossed_keys(G, S, None, 58), 50, 16, None, 44), *pair(path("M-6 -11H6V11H-6z", G, width=.6) + path("M-4 -9H4V9H-4z", B, width=.5), 14, 18, 23), (moliceiro(), 50, 55, None, 68), tide(83, [S, B, S, V, S], 2.200, 3))


def white_stork():
    """A white stork that stands on one leg, to the left, its bill long. 36 wide, 66 high."""
    out = path("M4 14V34M4 34L-1 36M4 34L9 36M0 13L-9 20L-1 21", line=K, width=2.600) + path("M4 14V34M4 34L-1 36M4 34L9 36M0 13L-9 20L-1 21", line=S, width=1.600)
    out += piece(S, [(-3, -22), (-6, -27), (-2, -32), (3, -30)], [(3, -30), (6, -24), (1, -17), (2, -12)], [(2, -12), (12, -8), (18, 4), (20, 21)], [(20, 21), (14, 14), (9, 14)], [(9, 14), (0, 16), (-8, 7)], [(-8, 7), (-10, -2), (-5, -10), (-3, -22)], width=.7)
    out += path("M-5.500 -29L-23 -20L-22 -18.500L-4 -24z", S, width=.55) + circle(-1.500, -27.500, 1.300, R) + circle(-1.500, -27.500, .5, K)
    return out + strokes([(6, -5), (5, 4), (10, 12), (15, 18)], [(9, -4), (9, 4), (15, 12)], [(12, -2), (13, 4), (17, 10)], [(-3, -2), (-3, 5)], width=.6)


T["010806"] = lambda: arms("Q yg", V, 4, "SALREU", (mitre(S, R), 50, 16, 30), (white_stork(), 50, 64, 68), *pair(cob(G, G), 16, 58, 36), tide(92, [S, B, S], 2.600, 3), folds="looped")


def vair_waves():
    """A wavy band of white and blue bells in three rows."""
    out = bar(57, 25, S, 2.200, 3.500)
    wave = lambda x, y: y + 2.200 * -math.sin(x / 100 * 2 * math.pi * 3.5)
    for i in range(3):
        y = 44.800 + i * 8.200
        for x in range(-4, 108, 12):
            q = x + (6 if i % 2 else 0)
            w = wave(q, y)
            out += path(f"M{q - 2} {w}h4v2.700c0 2.300 2 2.500 2 5.500h-8c0 -3 2 -3.200 2 -5.500z", B, width=.4)
    return out


def red_book_and_knife():
    """An open white book with a red edge, a red knife with a black grip across it. 66 wide, 34 high."""
    out = path("M-21 -15H21V16H-21z", R, width=.7) + path("M-19 -14C-12 -16 -4 -16 0 -13C4 -16 12 -16 19 -14V13C12 11 4 11 0 14C-4 11 -12 11 -19 13z", S, width=.6) + path("M0 -13V14", line=R, width=.8)
    return out + path("M-34 1L-26 -2H19V4H-28C-31 4 -33 3 -34 1z", R, width=.6) + path("M19 -5H22V7H19zM22 -1C27 -4 32 -4 34 -1C35 3 31 5 27 3L22 3z", K, width=.3)


T["010811"] = lambda: arms("r", G, 3, "VEIROS - ESTARREJA", (red_book_and_knife(), 50, 21, None, 64), vair_waves(), (big_oak(V), 50, 94, 40))


# Ílhavo
T["011007"] = lambda: arms("b", S, 3, "GAFANHA DO CARMO", *pair(sails(B, K), 19, 18, 31), (moliceiro(K, G, R, K), 50, 48, None, 84), tide(83, [V, S, B, S, V], 2.400, 3))


def painted_bow():
    """The black bow of a moliceiro to the right, painted with flowers and a red house, its tip red. 46 wide, 70 high."""
    out = path("M-34 33L-18 14L-8 -4C2 -14 -4 -26 -20 -34L-22 -38C0 -34 14 -18 10 0C7 12 2 22 -4 33z", K, K, .5)
    out += path("M-22 -38C-12 -37 -4 -33 0 -28L-4 -27C-8 -31 -14 -33 -20 -34z", R, width=.5) + path("M3 -22C9 -12 8 0 4 10C0 20 -4 26 -8 32M-14 12C-8 2 0 -4 1 -14", line=S, width=1.300)
    out += "".join(circle(x, y, 1.500, R) + circle(x, y, .55, G) for x, y in ((5, -16), (7, -8), (6, 1), (3, 9), (-1, 17), (-5, 25)))
    out += "".join(d.leaf(x, y, a, 3.500, 1.300, V, .2) for x, y, a in ((6, -12, -80), (7, -3, -90), (5, 5, -70), (1, 13, -60), (-3, 21, -60)))
    return out + turned(path("M-6 5V-3L0 -8L6 -3V5z", R, S, .8) + path("M-6 -1H6M-6 2H6M-2 -5V5M2 -5V5", line=S, width=.5), 14, -5, 10) + path("M-34 33L-18 14L-14 17L-24 33z", S, width=.5)


T["011005"] = lambda: arms("Q gy", G, 4, "GAFANHA DA ENCARNAÇÃO", (closed_crown(B), 50, 20, 31), *pair(painted_bow(), 23, 55, 68), tide(82, [V, S, B, S, V], 2.200, 3))


def flower_border():
    """Fourteen red flowers with green leaves between them, along the edge of the shield."""
    line = [(8, 8), (36, 8), (64, 8), (92, 8), (93, 36), (93, 64), (86, 90), (66, 107), (50, 111), (34, 107), (14, 90), (7, 64), (7, 36), (8, 8)]
    leaves = flowers = ""
    for (x, y), (x2, y2) in zip(line, line[1:]):
        a = math.degrees(math.atan2(y2 - y, x2 - x))
        n = 3 if math.hypot(x2 - x, y2 - y) > 20 else 1
        for i in range(n):
            t = (i + .8) / (n + .6)
            leaves += "".join(d.leaf(x + (x2 - x) * t, y + (y2 - y) * t, a + s * 38, 8, 2.400, V, .4) for s in (-1, 1))
        flowers += f'<g transform="translate({x} {y})">' + "".join(turned(circle(0, -2.700, 2.500, R) + f'<circle cy="-2.700" r="2.500" fill="none" stroke="{K}" stroke-width=".4"/>', t) for t in range(0, 360, 72)) + circle(0, 0, 1.800, G) + "</g>"
    return leaves + flowers


T["011006"] = lambda: arms("G wb", S, 5, "GAFANHA DA NAZARÉ", flower_border(), (c.threemaster(B, B, K, S), 50, 56, None, 66))


def phoenician_ship():
    """A red ship with a ram and a curled stern, one square red sail, six gold oars and a gold rudder. 76 wide, 62 high."""
    out = "".join(path(f"M{x} 14L{x - 7} 27L{x - 9} 30L{x - 5} 28L{x + 1.4} 14z", G, width=.45) for x in range(-14, 22, 6)) + path("M28 10L22 29L27 29L31 12z", G, width=.5)
    out += path("M1 -30V12M-22 -22H24M1 -30L-26 8M1 -30L32 2M24 -22L30 4", line=R, width=1.100) + path("M-20 -23C-28 -12 -28 -4 -21 5C-8 1 6 1 16 5C10 -4 10 -13 20 -23C8 -20 -8 -20 -20 -23z", R, width=.7) + strokes([(-8, -21), (-14, -10), (-9, 1)], [(6, -21), (0, -10), (4, 1)], width=.5)
    out += path("M-38 14L-27 10L-24 6L-22 10C-6 14 16 14 26 8L30 0C32 -6 38 -8 38 -12C38 -16 33 -15 34 -12C30 -14 34 -20 39 -17C44 -12 37 -4 36 2C34 12 28 18 20 19H-20L-28 17z", R, width=.7)
    return out + path("M-24 14C-6 17 16 17 30 11", width=.6) + "".join(circle(x, 13.500, 1.300, G) for x in range(-14, 22, 6))


T["011008"] = lambda: arms("p", G, 3, "ÍLHAVO - S. SALVADOR", (blue_globe_with_white().replace(f'"{B}"', f'"{P}"').replace(f'"{S}"', f'"{P}"'), 50, 13, 21), (phoenician_ship(), 50, 55, None, 68), tide(78, [V, S, V, S, V, S], 2.200, 3))


# Mealhada
def gold_dolmen_of_three():
    """A gold dolmen: a slab like a cap on three stones. 34 wide, 26 high."""
    out = "".join(path(f"M{x - 3} -3L{x - 4} 12C{x - 3} 14 {x + 3} 14 {x + 4} 12L{x + 3} -3z", G, width=.6) + path(f"M{x - 1} 0L{x - 1.5} 9", width=.5) for x in (-10, 0, 10))
    return out + piece(G, [(-17, -3), (-14, -8), (-4, -12), (6, -12)], [(6, -12), (15, -8), (17, -4)], [(17, -4), (8, -1), (-8, -1), (-17, -3)], width=.65) + strokes([(-11, -6), (0, -9), (8, -8)], [(-6, -4), (6, -5)], width=.5)


T["011110"] = lambda: arms("w", R, 3, "ANTES", wavy_band([S, B, S, B, S], 4.6, 2.400, 6, at=(56, 55)), (M(bent_vine(G, S)), 24, 30, 54), (gold_dolmen_of_three(), 82, 62, None, 27), (gold_dolmen_of_three(), 55, 92, None, 27), folds="looped")


def crossed_vines():
    """Two white vine boughs, crossed below, leaves and gold bunches above. 92 wide, 62 high."""
    one = tube([(-26, 29), (-6, 18), (12, 8), (24, -4), (24, -18), (34, -27)], [3.600, 3.400, 3, 2.400, 1.900, 1], S, .55)[0] + tube([(20, 2), (34, -2), (40, -10)], [2.200, 1.600, 1], S, .5)[0] + tube([(24, -12), (14, -20), (13, -26)], [1.800, 1.400, .9], S, .5)[0]
    out = "".join(f'<g transform="translate({x} {y}) rotate({t}) scale(.72)">{c.vine_leaf(S)}</g>' for x, y, t in ((13, -26, -20), (36, -28, 40), (41, -10, 60), (30, 4, 120), (12, -8, -60), (24, -22, 10), (34, -14, 40)))
    return M(one) + one + out + M(out) + "".join(f'<g transform="translate({s * x} {y}) scale(.5)">{bunch(G, S)}</g>' for s in (-1, 1) for x, y in ((17, -12), (34, 6), (32, -14)))


T["011102"] = lambda: arms("w", B, 3, "BARCOUÇO", (crossed_vines(), 50, 38, None, 92), mound(80, 112, G, 50, 64))


def piglet_on_spit(fill=R):
    """A red piglet that lies on a black spit, its head to the right. 80 wide, 22 high."""
    out = path("M-40 0L-38 -1.500H40V1.500H-38z", K, width=.3) + path("M-40 -2.500H-29V2.500H-40z", K, width=.3)
    leg = lambda x, y, dx: tube([(x, y), (x + dx * .6, y + 6), (x + dx, y + 10)], [5, 3.200, 2.600], fill, .55)[0] + path(f"M{x + dx - 1} {y + 10}l3 1.500l1 -2.500z", K, width=.2)
    out += leg(-14, 2, -7) + leg(13, 2, 8)
    out += piece(fill, [(-26, -2), (-20, -7), (-6, -6), (8, -8)], [(8, -8), (17, -9), (23, -6), (33, -3)], [(33, -3), (34, 2), (26, 4)], [(26, 4), (12, 6), (0, 5), (-16, 7)], [(-16, 7), (-25, 5), (-26, -2)], width=.7)
    out += leg(-19, 2, -8) + leg(9, 2, 6)
    out += path("M14 -7L19 0L23 -6C20 -9 17 -9.500 14 -7z", fill, width=.5) + circle(26, -2.800, .8, K) + path("M33 -3L34 2", width=.6) + path("M27 2C29 3 31 2.500 32 1.500", width=.5) + f'<path d="M-26 0c-4 -3 -6 1 -3 2s4 3 1 4" fill="none" stroke="{fill}" stroke-width="1.300"/>'
    return out + strokes([(-14, -3), (-10, 0), (-12, 5)], [(8, -5), (6, 1)], width=.5)


def olive_twig_of_comba():
    """A bent green olive twig with black olives. 40 wide, 34 high."""
    out = path("M-20 14C-4 14 10 4 18 -14", line=V, width=1.500)
    out += "".join(d.leaf(x, y, a + s * 32, 12, 2.600, V, .5) for x, y, a in ((-8, 12, -14), (1, 8, -28), (8, 2, -44), (13, -5, -56)) for s in (-1, 1)) + d.leaf(18, -14, -68, 12, 2.600, V, .5)
    return out + "".join(circle(x, y, 2.100, K) for x, y in ((-3, 6), (5, 9), (11, 4), (6, -4), (17, -4)))


T["011103"] = lambda: arms("Q rw", S, 3, "CASAL COMBA", bar(13, 9, B, 2, 3.500), (bunch(P, V), 23, 37, 30), (turned(piglet_on_spit(), -45), 53, 58, 72), (olive_twig_of_comba(), 74, 88, None, 44))


def gliding_eagle():
    """A black eagle with gold lines: it flies to the left, both wings spread wide, its claws down. 84 wide, 34 high."""
    out = ""
    for s, quills in ((-1, ((-88, 36), (-80, 38), (-71, 38), (-61, 35), (-50, 30), (-38, 24))), (1, ((86, 40), (78, 42), (69, 42), (59, 39), (48, 34), (36, 27)))):
        for a, h in quills:
            out += turned(path(f"M-2 0C-4 {-h * .4:.1f} -3 {-h * .8:.1f} 0 {-h}C3 {-h * .8:.1f} 3 {-h * .4:.1f} 2 0z", K, G, .55), a + (22 if s < 0 else -14), s * 3, 0)
    out += "".join(turned(path("M-1.500 0C-3 5 -3 11 0 15C3 11 3 5 1.500 0z", K, G, .5), a, 14, 7) for a in (-78, -62, -46))
    out += path("M0 9L-2 15M4 9L5 15M-2 15L-6 16M-2 15L-3 19M-2 15L1 18M5 15L1 17M5 15L5 19M5 15L8 17", line=K, width=1.800)
    out += piece(K, [(-19, 5), (-14, 0), (-6, -3), (6, -2), (17, 6)], [(17, 6), (10, 11), (-1, 11), (-8, 8), (-13, 7)], [(-13, 7), (-16, 9), (-19, 5)], width=.3)
    return out + path("M-19 4.500L-23 7L-21 10.500L-17 8z", G, width=.4) + circle(-14.500, 3.800, .8, G) + path("M-9 1C-4 1 2 2 8 5M-6 5C-2 5 3 6 7 8M-11 4L-8 6", line=G, width=.6)


T["011104"] = lambda: arms("y", B, 4, "LUSO", (gliding_eagle(), 50, 22, None, 80), (c.spouting(G, S), 50, 83, None, 76), folds="looped")


def black_old_vine():
    """A black vine whose two boughs bend round to the top, green leaves and purple bunches. 84 wide, 92 high."""
    one = tube([(3, 36), (6, 24), (22, 14), (32, 0), (31, -18), (22, -34)], [4.500, 4, 3.200, 2.600, 2, 1.200], K, .3)[0] + tube([(30, -4), (38, -14), (36, -22)], [2, 1.400, .8], K, .3)[0] + tube([(18, 17), (28, 20), (33, 26)], [2.400, 1.600, .9], K, .3)[0]
    leaves = "".join(f'<g transform="translate({x} {y}) rotate({t}) scale(.72)">{c.vine_leaf(V)}</g>' for x, y, t in ((20, -36, -30), (27, -26, 30), (32, -36, 50), (38, -22, 70), (24, 4, -50), (38, 6, 60), (24, 26, -120), (35, 24, 40)))
    fruit = "".join(f'<g transform="translate({x} {y}) scale(.52)">{bunch(P, V)}</g>' for x, y in ((20, -22), (39, -8), (31, 36)))
    roots = path("M-4 34C-8 42 -16 40 -26 44L-14 43L-18 48L-6 43L0 50L6 43L18 48L14 43L26 44C16 40 8 42 4 34z", K, width=.3)
    return roots + one + M(one) + path("M-6 38L-4 24H4L6 38z", K, width=.2) + leaves + M(leaves) + fruit + M(fruit)


T["011111"] = lambda: arms("g", S, 3, "FREGUESIA DE MEALHADA", (black_old_vine(), 50, 57, 100), (M(piglet_on_spit()), 50, 47, None, 58))


def clay_moringue():
    """A clay jug with a ring on its top and a spout. 26 wide, 32 high."""
    clay = "#e8792b"
    out = f'<path d="M-6 -9C-8 -18 8 -18 6 -9" fill="none" stroke="{K}" stroke-width="3.200"/><path d="M-6 -9C-8 -18 8 -18 6 -9" fill="none" stroke="{clay}" stroke-width="2"/>'
    out += path("M-9 -6L-13 -11L-10 -12L-6 -8zM9 -6L12 -10L9 -11L6 -8z", clay, width=.5)
    return out + piece(clay, [(-6, -9), (-12, -3), (-10, 7), (-5, 14)], [(-5, 14), (5, 14)], [(5, 14), (10, 7), (12, -3), (6, -9)], [(6, -9), (-6, -9)], width=.65) + path("M-6 14H6V17H-6z", clay, width=.55) + strokes([(-10, 0), (0, 2), (10, 0)], width=.5)


def engine_red_wheels():
    """The black engine to the left with red wheels."""
    return locomotive().replace(f'r="4.700" fill="{S}"', f'r="4.700" fill="{R}"')


T["011106"] = lambda: arms("Q gw", S, 4, "VILA DE PAMPILHOSA", *pair(bunch(P, V), 19, 20, 30), (clay_moringue(), 50, 20, 30), (engine_red_wheels(), 50, 58, None, 72), (turned(group(c.crosier(G), 0, 20), -62) + turned(M(group(c.crosier(G), 0, 20)), 62), 50, 92, None, 70))


def white_arch_bridge():
    """A white bridge with one round arch, its stones around the arch only."""
    out = path("M-2 66C20 60 80 60 102 66V104H-2z", S, width=.7) + path("M27 104V88C27 64 73 64 73 88V104z", S, width=.6) + path("M33 104V88C33 71 67 71 67 88V104z", V, width=.65)
    return out + path("M27 88H33M67 88H73M29 79L34.500 82M34 73L38.500 77.500M42 70L44.500 75M50 69V74.500M58 70L55.500 75M66 73L61.500 77.500M71 79L65.500 82M8 66C14 68 14 74 14 78V96M92 66C86 68 86 74 86 78V96", width=.55)


T["011112"] = lambda: arms("y", V, 3, "VENTOSA DO BAIRRO", *pair(bunch(G, S), 19, 19, 31), (gold_disc_of_mill(), 50, 41, 34), white_arch_bridge(), tide(93, [S, B, S, B], 2.200, 3))


# Oliveira de Azeméis
def white_thistle():
    """A white thistle: a round prickly head, two toothed leaves. 24 wide, 28 high."""
    out = path("M0 14V-2", line=K, width=2.400) + path("M0 14V-2", line=S, width=1.400) + "".join(path(f"M0 10L{s * 5} 7L{s * 5} 3L{s * 8} 4L{s * 9} -1L{s * 13} -3L{s * 11} 2L{s * 12} 5L{s * 8} 7L{s * 8} 10L{s * 4} 10z", S, width=.5) for s in (-1, 1))
    return out + path("M-4.500 -9L-6 -15L-3 -13L-1.500 -16L0 -13L1.500 -16L3 -13L6 -15L4.500 -9z", S, width=.5) + circle(0, -6, 4.500, S) + f'<circle cy="-6" r="4.500" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M-3 -8L2 -3M-1 -10L4 -5M3 -8L-2 -3M1 -10L-4 -5", width=.45)


T["011301"] = lambda: arms("Q ry", V, 4, "CARREGOSA", (c.rose(G, R, G), 50, 17, 26), *pair(white_thistle(), 20, 17, 26), (mitre(S, R), 50, 49, 34), (open_royal_crown(G), 50, 76, None, 36), tide(92, [S, B, S, B], 2.200, 3))


def tower_of_cesar():
    """A square white tower with a row of merlons, two red windows, a red gate with a black grid. 36 wide, 48 high."""
    out = rect(-17, -18, 34, 42, S, .7) + path("M-18 -18V-24" + "".join(f"h4v3h2.400v-3" for _ in range(5)) + "h4V-18z", S, width=.65)
    out += path("".join(f"M-17 {y}H17" for y in range(-13, 24, 5)) + "".join(f"M{x + (i % 2) * 3} {-18 + i * 5}v5" for i in range(8) for x in range(-14, 16, 6)), width=.45)
    out += "".join(rect(x - 2.500, -9, 5, 8, R, .55) for x in (-8, 8)) + path("M-8 24V16C-8 10 -3 9 0 5C3 9 8 10 8 16V24z", S, width=.6) + path("M-6 24V16C-6 12 -2 11 0 8C2 11 6 12 6 16V24z", R, width=.5)
    return out + path("M-6 15H6M-6 19H6M-3.500 11V24M0 8V24M3.500 11V24", width=.8)


def cob_in_half_wheel():
    """Half a gold cob with its leaves on the left joined to half a gold cog on the right. 34 wide, 34 high."""
    half_cog = "".join(turned(path("M-1.700 -12V-16H1.700V-12z", G, width=.45), a) for a in (12, 38, 64, 90, 116, 142, 168)) + path("M0 -13A13 13 0 0 1 0 13V9.500A9.500 9.500 0 0 0 0 -9.500z", G, width=.6) + "".join(turned(path("M-1 0V-10H1V0z", G, width=.45), a) for a in (45, 90, 135))
    half_cob = path("M0 -18C-5 -14 -6 -4 -5 6L0 10z", G, width=.6) + path("".join(f"M0 {y}L-5 {y + 1}" for y in range(-12, 8, 3)) + "M-2.500 -15V8", width=.5)
    return half_cog + half_cob + path("M0 16C-10 14 -16 4 -13 -8C-11 0 -7 2 -4 4C-6 -2 -6 -6 -4 -8C-3 0 0 4 0 9z", G, width=.6)


def sword_and_sabre():
    """A white straight sword and a curved Moorish one, crossed, gold hilts below. 34 wide, 44 high."""
    straight = turned(path("M-1.500 10V-20L0 -24L1.500 -20V10z", S, width=.5) + path("M-5 10H5V12H-5zM-1.200 12H1.200V18H-1.200z", G, width=.45) + circle(0, 19.500, 1.700, G), 32)
    curved = turned(piece(S, [(-1.5, 10), (0, -4), (-3, -14), (-8, -21)], [(-8, -21), (3, -16), (4, -4), (1.5, 10)], [(1.5, 10), (-1.5, 10)], width=.5) + path("M-5 10H5V12H-5zM-1.200 12H1.200V18H-1.200z", G, width=.45) + circle(0, 19.500, 1.700, G), -32)
    return straight + curved


T["011302"] = lambda: arms("Q rw", B, 3, "CESAR", (crown_of_mary(), 50, 18, 28), (tower_of_cesar(), 50, 58, 52), (crossed_keys(G, S, None, 34), 16, 53, 40), (sword_and_sabre(), 85, 53, 40), (cob_in_half_wheel(), 50, 100, 28), folds="looped")


T["011319"] = lambda: arms("w", K, 4, "VILA DE CUCUJÃES", (shield_with_five(), 50, 15, 25), (c.lion(S), 56, 68, 82), (c.crosier(G), 19, 56, 88), scroll=R)


def apple_tree_gold():
    """A green apple tree with gold apples and roots. """
    return leafy_tree(V, w=54, high=78, leaves=80, seed=6, long=8, thick=5) + "".join(circle(x, y, 3.200, G) + f'<circle cx="{x}" cy="{y}" r="3.200" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((-17, -57), (-6, -50), (7, -52), (18, -58), (-10, -68), (3, -64), (12, -70), (0, -77)))


def red_lion_with_shell():
    """A red lion to the left with a white shell on its shoulder."""
    return c.lion(R, R) + f'<g transform="translate(2 -2) scale(.38)">{shell(S)}</g>'


T["011305"] = lambda: arms("g", S, 3, "MACIEIRA DE SARNES", (apple_tree_gold(), 50, 54, 88), *pair(red_lion_with_shell(), 78, 70, 50))


def red_jug_gold_edge():
    """A red jug with a handle, its outline gold. 28 wide, 36 high."""
    body = "M-12 -17H9C8 -8 10 -2 9 6C8 12 7 14 7 17H-9C-9 13 -11 10 -12 5C-13 -2 -8 -8 -12 -17z"
    hand = "M8 -13C18 -18 18 -4 9 4"
    return path(hand, line=K, width=5.400) + path(hand, line=G, width=4.400) + path(hand, line=R, width=1.400) + path(body, G, width=.6) + path("M-9.500 -14.500H6.500C5.500 -7 7.500 -2 6.500 5C6 10 5 12 4.500 14.500H-6.500C-6.500 12 -8.500 9 -9.500 5C-10.500 -2 -6 -8 -9.500 -14.500z", R, width=.4)


def book_and_leaf_quill():
    """An open white book with red edges, a broad gold quill over it. 58 wide, 40 high."""
    out = path("M-29 12L-20 -9C-10 -12 -4 -11 0 -7C6 -11 14 -12 21 -9L29 12C18 10 8 11 2 16H-2C-8 11 -18 10 -29 12z", R, width=.65) + path("M-25 10L-17 -10C-9 -13 -3 -12 0 -8C5 -12 12 -13 18 -10L25 10C16 8 7 9 0 14C-7 9 -16 8 -25 10z", S, width=.6) + path("M0 -8V14", width=.5)
    return out + piece(G, [(-13, 21), (-10, 6), (0, -8), (15, -20)], [(15, -20), (14, -4), (4, 8), (-13, 21)], width=.65) + strokes([(-13, 21), (0, 2), (13, -16)], [(-5, 8), (-6, 2)], [(2, 0), (2, -7)], [(-3, 6), (4, 5)], [(4, -4), (10, -4)], width=.55)


T["011310"] = lambda: arms("Q bw", V, 3, "OSSELA", *pair(red_jug_gold_edge(), 20, 19, 32), (book_and_leaf_quill(), 50, 52, None, 54), (stone_bridge([(-20, 11, 12), (20, 11, 12)], 24, 1, S, V, 6), 50, 82, None, 104), tide(90, [S, B, S, B, S], 2, 3.500), folds="looped")


def cone_with_needles():
    """A gold cone over gold needles. 24 wide, 26 high."""
    out = "".join(turned(path("M0 0C5 2 9 2 12 0", line=G, width=1.300), a, 0, 4) for a in (0, 22, 44, 66, 114, 136, 158, 180))
    return out + path("M0 -13C6 -9 6 0 3 4H-3C-6 0 -6 -9 0 -13z", G, width=.6) + path("M-4 -7L3 1M-5 -3L0 3M-1 -11L5 -4M4 -7L-3 1M5 -3L0 3M1 -11L-5 -4", width=.5)


T["011324"] = lambda: arms("Q rw", V, 3, "PINDELO", (c.star(5, S), 50, 14, 20), (crosier_with_cloth(), 50, 69, 82), *pair(cone_with_needles(), 17, 16, 24), *pair(cone_with_needles(), 17, 53, 24), *pair(cone_with_needles(), 26, 91, 24), folds="looped")


# Oliveira do Bairro
def tower_with_vane():
    """A red tower with six sides under a pointed roof, a blue vane. 20 wide, 66 high."""
    out = path("M-9 33L-8 -10H8L9 33z", R, width=.65) + path("M-9.500 -10H9.500V-13H-9.500zM-9 9H9V12H-9z", R, width=.5) + path("M-9 -13L0 -28L9 -13z", R, width=.6) + path("M-3 -13L0 -28L3 -13M-3.500 -10V33M3.500 -10V33", width=.5)
    out += "".join(path(f"M{x - 1.3} {y}V{y - 6}C{x - 1.3} {y - 8.5} {x + 1.3} {y - 8.5} {x + 1.3} {y - 6}V{y}z", S, width=.45) for x, y in ((-5.8, 5), (0, 5), (5.8, 5), (-6, 26), (6, 26))) + path("M-2.200 33V23C-2.200 20 2.200 20 2.200 23V33z", S, width=.5)
    return out + path("M0 -28V-36", line=K, width=1) + path("M0 -36L-4 -34.500L0 -33z", B, width=.4)


def stacked_dolmen():
    """A black dolmen: a slab on two piles of stones. 64 wide, 30 high."""
    out = "".join(piece(K, [(x - w, y), (x - w * .8, y - 3.5), (x + w * .8, y - 3.5), (x + w, y)], [(x + w, y), (x + w * .8, y + 3.5), (x - w * .8, y + 3.5), (x - w, y)]) for s in (-1, 1) for x, y, w in ((s * 18, -4, 9), (s * 20, 4, 11), (s * 21, 12, 11.5)))
    out += piece(K, [(-22, -11), (-16, -16), (0, -17), (18, -15), (22, -10)], [(22, -10), (12, -7), (-12, -7), (-22, -11)])
    return out.replace(f'stroke="{K}"', f'stroke="{S}"')


def daphne_twig():
    """A green upright twig close with narrow leaves. 14 wide, 68 high."""
    out = path("M0 34V-26", line=V, width=1.500)
    return out + "".join(d.leaf(0, y, -90 + s * 24, 11, 2.200, V, .4) for y in range(-22, 24, 5) for s in (-1, 1)) + d.leaf(0, -24, -90, 11, 2.200, V, .4)


T["011407"] = lambda: arms("Q wr", S, 4, "UNIÃO DAS FREGUESIAS DE BUSTOS,\n=TROVISCAL E MAMARROSA", (tower_with_vane(), 50, 36, 66), *pair(daphne_twig(), 16, 42, 62), (stacked_dolmen(), 50, 87, None, 64), (bunch(P, V), 50, 98, 20), scroll=S)


def old_gold_olive():
    """An old gold olive: a thick cleft trunk, bare boughs with small leaves. 42 wide, 42 high."""
    out = piece(G, [(-7, 20), (-5, 10), (-6, 2)], [(-6, 2), (0, -1), (6, 2)], [(6, 2), (5, 10), (8, 20)], [(8, 20), (3, 18), (0, 21), (-3, 18), (-7, 20)], width=.55) + strokes([(-2, 17), (-2, 8), (-3, 3)], [(2, 17), (2, 9), (3, 4)], width=.5)
    tips = []
    for x, y in ((-18, -4), (-15, -12), (-7, -18), (0, -20), (7, -18), (15, -12), (18, -4)):
        out += path(f"M{x * .25:.1f} 3Q{x * .4:.1f} {y * .6:.1f} {x} {y}", line=G, width=1.500)
        tips += [(x, y), (x * .7, y * .75 - 1), (x * .5, y * .45)]
    return out + "".join(d.leaf(x, y, a, 5, 1.300, G, .3) for x, y in tips for a in (-150, -100, -60, -20))


def gold_water_lily():
    """A gold water lily, open. 36 wide, 22 high."""
    petal = lambda a, h: turned(path(f"M0 0C-6 {-h * .3} -5 {-h * .7} 0 {-h}C5 {-h * .7} 6 {-h * .3} 0 0z", G, width=.6), a, 0, 10)
    return petal(-68, 18) + petal(68, 18) + petal(-46, 19) + petal(46, 19) + petal(-22, 20) + petal(22, 20) + petal(0, 21)


T["011403"] = lambda: arms("Q bw", K, 4, "OIÃ", *pair(old_gold_olive(), 24, 24, 38), (gold_water_lily(), 50, 47, None, 32), *(bar(y, 5.500, col, 2, 3) for y, col in ((55.5, S), (61, B), (66.5, S))), (old_gold_olive(), 50, 93, 38))


def white_pot():
    """A white round pot with a narrow neck and a broad rim. 36 wide, 40 high."""
    return piece(S, [(-7, -13), (-9, -7), (-18, -1), (-17, 9)], [(-17, 9), (-13, 17), (-7, 20)], [(-7, 20), (7, 20)], [(7, 20), (13, 17), (17, 9)], [(17, 9), (18, -1), (9, -7), (7, -13)], [(7, -13), (-7, -13)], width=.7) + path("M-11 -20H11C10 -16 8 -15 7 -13H-7C-8 -15 -10 -16 -11 -20z", S, width=.65) + strokes([(4, 16), (11, 13), (14, 6)], [(6, 12), (10, 9), (12, 4)], [(-7, -13), (0, -11), (7, -13)], width=.5)


def rice_crossed():
    """Two gold ears of rice crossed below, bent outward. 40 wide, 34 high."""
    one = path("M-3 17C0 4 6 -8 14 -13M5 -2C9 -3 14 -4 18 -2M9 -8C14 -10 18 -10 20 -7", line=G, width=1.100) + "".join(d.leaf(x, y, a, 4.600, 1.900, G, .4) for x, y, a in ((14, -13, -20), (12, -12, -80), (10, -10, -120), (8, -7, -130), (6, -4, -140), (11, -9, 10), (15, -9.500, -40), (18, -9, 20), (19, -8, 70), (13, -9.500, 60), (8, -3, 40), (12, -3.500, -40), (15, -3, 30), (17, -2.500, -10), (4, 0, -120)))
    return M(one) + one


T["011404"] = lambda: arms("y", P, 3, "FREGUESIA DE OLIVEIRA DO BAIRRO", *pair(rice_crossed(), 22, 18, 29), (white_pot(), 50, 52, 36), (bunch(G, S), 50, 93, 31))


def green_wheat_with_leaves():
    """One green ear of wheat with leaves at its foot. 34 wide, 44 high."""
    out = "".join(piece(V, [(0, 20), (s * 6, 10), (s * 10, y)], [(s * 10, y), (s * 15, y + 3), (s * 17, y + 9)], [(s * 17, y + 9), (s * 11, y + 6), (0, 20)], width=.5) for s in (-1, 1) for y in (0, 6))
    return out + group(c.ear(V, stalk=16, beard=5, n=9), 0, 10)


T["011405"] = lambda: arms("b", S, 4, "PALHAÇA", (crossed_keys(B, B, None, 42), 50, 20, 32), path("M45 21C37 16 33 25 23 20L26 24C34 28 38 21 45 24.500zM55 21C63 16 67 25 77 20L74 24C66 28 62 21 55 24.500zM45 20.500H55V25H45z", R, width=.5), *pair(bunch(P, V), 25, 57, 36), (green_wheat_with_leaves(), 50, 91, 40), folds="looped")


# Ovar
def apple_twig():
    """A green twig with leaves, a red apple hangs from it. 36 wide, 36 high."""
    out = tube([(12, 17), (8, 6), (-4, -4), (-14, -10)], [2.600, 2.200, 1.600, 1], V, .45)[0] + path("M3 1C0 3 -2 4 -2 7", line=V, width=1.300)
    out += "".join(d.leaf(x, y, a, h, 3.800, V, .5) for x, y, a, h in ((-13, -10, -160, 12), (-10, -9, -80, 13), (0, -2, -75, 14), (6, 4, -30, 13), (9, 9, 30, 11), (-7, -6, 160, 11), (10, 12, 160, 8)))
    return out + path("M-2 8C-9 4 -12 10 -10 15C-8 20 -4 20 -2 18.500C0 20 4 20 6 15C8 10 5 4 -2 8z", R, width=.6) + path("M4 11C4.500 13 4 15 3 16", line=G, width=.9)


T["011504"] = lambda: arms("y", S, 3, "MACEDA", *pair(apple_twig(), 20, 21, 32), (cross_of_malta_big(R), 50, 62, 46), bar(94, 6.500, V, 2.300, 3), bar(107, 6.500, V, 2.300, 3), folds="looped")


# Santa Maria da Feira, second part
def fighting_dragon():
    """A green dragon on its back, its head up to the left with a red tongue. 78 wide, 36 high."""
    out = tube([(8, 10), (24, 14), (36, 6), (32, -4), (38, -8)], [10, 7, 4, 2.500, 1.500], V, .55)[0] + path("M36 -10L43 -13L41 -5z", V, width=.5)
    out += piece(V, [(-24, 4), (-34, -4), (-38, -16)], [(-38, -16), (-28, -14)], [(-28, -14), (-20, -12), (-14, -4)], [(-14, -4), (-12, 4), (-24, 4)], width=.6) + strokes([(-20, 0), (-28, -6), (-36, -14)], [(-18, 0), (-24, -8), (-28, -13)], width=.5)
    out += piece(V, [(-22, 8), (-8, 2), (6, 4), (18, 8)], [(18, 8), (16, 16), (2, 18)], [(2, 18), (-14, 18), (-22, 8)], width=.65)
    for pts in ([(0, 6), (4, -4), (10, -6)], [(12, 8), (18, 0), (24, -2)], [(-8, 14), (-14, 20), (-20, 20)]):
        out += tube(pts, [5, 3, 2], V, .5)[0]
    out += piece(V, [(-20, 14), (-32, 16), (-40, 10)], [(-40, 10), (-44, 4), (-38, 2)], [(-38, 2), (-30, 6), (-18, 6)], [(-18, 6), (-20, 14)], width=.6) + path("M-44 5L-50 3L-46 7L-50 9L-42 8z", R, width=.4) + circle(-36, 6, 1, R) + path("M-32 5L-28 -1L-29 7z", V, width=.4)
    return out + strokes([(-12, 6), (-10, 12)], [(-4, 5), (-2, 12)], [(4, 6), (6, 13)], [(12, 8), (13, 13)], width=.5)


def saint_george_of_caldas():
    """White knight on a rearing white horse with red harness, a red cape, a lance down into the green dragon."""
    import horses
    return f'<g transform="translate(-5 -1) scale(1.08)">{fighting_dragon()}</g>' + f'<g transform="translate(6 2)">{horses.rider(S, R, rear=True, mantle=R)}</g>'


T["010937"] = lambda: arms("Q yb", G, 3, "CALDAS DE S. JORGE", path("M-2 -2H102V28H-2z", B, width=.7), (fountain_with_jets(), 50, 14, 24), (saint_george_of_caldas(), 50, 71, 82))
T["010938"] = lambda: arms("y", B, 4, "CANEDO - SANTA MARIA DA FEIRA", (crossed_keys(G, S, None, 58), 50, 24, None, 66), *((cob(G, G), x, 65, 36) for x in (20, 50, 80)), tide(92, [S, B, S], 2.600, 3))


def white_shepherd_staff():
    """A thin white staff, its hook at the top right. 8 wide, 70 high."""
    return path("M0 36V-30C0 -37 -7 -37 -6 -31", line=K, width=2.900) + path("M0 35.500V-30C0 -37 -7 -37 -6 -31", line=S, width=1.700) + path("M-1.500 -22H1.500V-20H-1.500zM-1.500 26H1.500V28H-1.500z", S, width=.4)


T["010940"] = lambda: arms("y", V, 3, "GUISANDE - SANTA MARIA DA FEIRA", (white_shepherd_staff(), 50, 58, 64), (M(recoloured(lion_that_walks(), S, G)), 30, 57, None, 29), (recoloured(lion_that_walks(), S, G), 70, 57, None, 29), *((cob(G, S), x, y, 18) for x, y in ((11, 11), (37, 11), (63, 11), (89, 11), (11, 34), (89, 34), (11, 57), (89, 57), (13, 80), (87, 80), (25, 98), (75, 98), (42, 107), (58, 107))))


def white_clog():
    """A white clog, its toe to the left, black nails along the sole. 52 wide, 26 high."""
    out = piece(S, [(-26, 4), (-20, -2), (-6, -6), (3, -12)], [(3, -12), (8, -13), (12, -9)], [(12, -9), (18, -8), (24, -13)], [(24, -13), (27, -4), (24, 5)], [(24, 5), (6, 6), (-10, 10), (-26, 4)], width=.7) + path("M-26 4C-18 10 -8 9 0 7L24 5V13H14L12 9C2 9 -6 14 -14 13C-20 12 -25 9 -26 4z", S, width=.65)
    return out + piece(K, [(4, -11), (8, -6), (18, -5), (24, -12)], [(24, -12), (17, -8), (11, -8), (4, -11)], width=.3) + "".join(circle(x, y, .9, K) for x, y in ((-20, 7.5), (-15, 9), (-10, 9.5), (-5, 9), (0, 8), (5, 7.3), (10, 7), (15, 6.8), (20, 6.8)))


T["010943"] = lambda: arms("w", R, 3, "MOSTEIRÓ - SANTA MARIA DA FEIRA", *((c.ear(G, stalk=12, beard=5, n=8), x, 23, 37) for x in (17, 50, 83)), (white_clog(), 50, 56, None, 38), (turned(white_pickhammer(), 50) + turned(M(white_pickhammer()), -50), 50, 92, None, 46))


def gold_candle():
    """A thick gold candle, wax runs down, its flame white with red. 12 wide, 44 high."""
    out = path("M-5.500 20V-6H5.500V20z", G, width=.65) + path("M-6.500 -7C-3 -9 4 -9 6.500 -7C7 -4 5 -4 4.500 -5C3 -3 -2 -4 -3 -4C-3 0 -6 1 -6 -3C-6.500 -4 -7 -6 -6.500 -7z", G, width=.5)
    return out + path("M0 -8V-11", width=1) + path("M0 -9C-6 -13 -3 -18 1 -24C5 -18 5 -12 0 -9z", R, width=.55) + path("M0 -10.500C-3.500 -13 -1.500 -16 .7 -20C3 -16 3 -13 0 -10.500z", S, width=.35)


T["010919"] = lambda: arms("w", B, 4, "PAÇOS DE BRANDÃO", *((gold_candle(), x, y, 36) for x, y in ((25, 25), (75, 25), (50, 47), (25, 69), (75, 69))), tide(93, [S, B, S], 2.400, 3))


def mitre_of_romariz():
    """A tall red mitre with a white cross of bands and black crosslets, red ribbons. 66 wide, 60 high."""
    tail = piece(R, [(6, 18), (16, 24), (26, 19)], [(26, 19), (33, 19), (34, 30)], [(34, 30), (30, 28), (26, 31)], [(26, 31), (27, 26), (16, 29)], [(16, 29), (4, 24), (6, 18)], width=.55) + path("M27 29V32M30 28V31M33 29V32", line=S, width=1)
    out = tail + M(tail) + path("M-18 20C-24 2 -20 -14 0 -30C20 -14 24 2 18 20C8 15 -8 15 -18 20z", R, width=.75) + path("M-4 16.500V-26.500L0 -30L4 -26.500V16.500zM-21 -6H-4V2H-21.300zM21 -6H4V2H21.300z", S, width=.55) + path("M-4 -6H4V2H-4z", S, S, .3)
    return out + "".join(path(f"M{x} {y - 3}V{y + 3}M{x - 3} {y}H{x + 3}", width=1.700) for x, y in ((0, -21), (0, -2), (0, 11), (-13, -2), (13, -2)))


def green_hoe_iron():
    """The green iron of a hoe, askew, its eye rolled over at the top. 32 wide, 40 high."""
    return turned(path("M-13 -10L13 -10L15 17L-12 17z", V, width=.7) + path("M-13 -10C-10 -15 10 -15 13 -10L10 -9C2 -11 -4 -11 -10 -8z", V, width=.6) + path("M2 -10C3 -2 4 2 6 4M8 -13C6 -12 6 -10 8 -9.500", width=.6), -14)


def black_torque():
    """A black neck ring, open above, knobs at its ends, a white dotted line. 40 wide, 40 high."""
    ring_ = "M-13 -16C-22 2 -14 17 0 17C14 17 22 2 13 -16"
    return path(ring_, line=K, width=5.400) + path(ring_, line=S, width=.9, more=' stroke-dasharray="1.200 1.800"') + "".join(path(f"M{s * 9} -20H{s * 17}L{s * 16} -14H{s * 10}z", K, S, .5) for s in (-1, 1))


T["010922"] = lambda: arms("g", G, 3, "ROMARIZ", (mitre_of_romariz(), 50, 32, 58), (green_hoe_iron(), 27, 82, 38), (black_torque(), 71, 82, 34))


def saint_eulalia():
    """The saint in a white tunic, a red cloak over her shoulder, one hand raised. 34 wide, 78 high."""
    skin = "#f3c9a5"
    out = path("M-6 34L-7 38H-1L-1 34zM3 34L4 38H10L8 34z", skin, width=.5) + piece(S, [(-6, -18), (-11, -2), (-10, 18), (-11, 35)], [(-11, 35), (0, 37), (12, 35)], [(12, 35), (12, 10), (13, -4), (9, -18)], [(9, -18), (-6, -18)], width=.7)
    out += tube([(-5, -15), (-12, -20), (-14, -30)], [6, 5, 4], S, .55)[0] + tube([(-14, -31), (-16, -36)], [2.600, 1.600], skin, .45)[0]
    out += piece(R, [(-6, -17), (-2, -14), (3, 0), (13, 6)], [(13, 6), (13, 20), (9, 32)], [(9, 32), (0, 29), (-9, 30)], [(-9, 30), (-12, 14), (-11, 0), (-6, -17)], width=.7) + strokes([(-6, -10), (-6, 8), (-7, 28)], [(-2, -8), (0, 10), (-1, 28)], [(2, 2), (6, 14), (5, 30)], width=.55)
    out += tube([(9, -14), (15, -4), (6, -7)], [6, 5, 3], S, .55)[0] + circle(4, -8.500, 1.900, skin)
    out += piece(K, [(-4, -20), (-5, -30), (1, -35), (7, -30)], [(7, -30), (8, -20), (5, -16), (-4, -20)], width=.3) + piece(skin, [(-3, -28), (1, -31), (5, -28)], [(5, -28), (4, -20), (1, -18), (-3, -28)], width=.5)
    return out + "".join(circle(x, -26, .5, K) for x in (-.6, 2.6)) + path("M0 -21.500H2.400", line=R, width=.8)


def gold_leafy_twig():
    """A slender gold twig with pointed leaves in pairs. 18 wide, 58 high."""
    out = path("M4 28C3 14 1 0 -2 -20", line=G, width=1.400)
    return out + "".join(d.leaf(4 - i * .85, 16 - i * 6, -90 + s * 48 - 4, 10, 2.600, G, .45) for i in range(6) for s in (-1, 1)) + d.leaf(-2, -19, -96, 11, 2.800, G, .45)


T["010924"] = lambda: arms("Q py", P, 3, "SANGUEDO", (saint_eulalia(), 50, 42, 72), *pair(gold_leafy_twig(), 16, 42, 56), (crossed_cobs_below().replace(f'"{S}"', f'"{G}"'), 50, 95, None, 58))
T["010925"] = lambda: arms("Q bw", S, 4, "SANTA MARIA DE LAMAS", (swapped(crown_of_mary(), G, B), 50, 20, 29), *pair(cork_planks(), 24, 55, 25), (wheel_with_teeth(R, 14, 4), 50, 93, 33))


def red_wall_of_mayor():
    """A red wall with nine merlons, wider below, a door open to the shield. 80 wide, 32 high."""
    out = path("M-41 16L-34 -11V-16" + "".join("h4.800v4h3.200v-4" for _ in range(8)) + "h4.800V-11L41 16z", R, width=.7)
    out += path("M-35.500 -5H35.500M-37 2H37M-38.500 9H38.500" + "".join(f"M{x + (i % 2) * 5} {-11 + i * 6.8}v6.500" for i in range(4) for x in range(-32, 34, 10)), line=S, width=.6)
    return out + path("M-4 16V3H4V16z", S, width=.6)


def four_cobs_fan():
    """Four gold cobs in green leaves in a fan, a red ribbon. 72 wide, 44 high."""
    out = "".join(turned(f'<g transform="translate(0 -18) scale(.8)">{cob(G, V)}</g>' + path("M0 0V18", line=V, width=2.200), a, 0, 8) for a in (-58, 58, -20, 20))
    return out + path("M-4 5H4V11H-4zM-4 7C-12 0 -18 12 -30 5L-27 11C-18 17 -11 9 -4 10zM4 7C12 0 18 12 30 5L27 11C18 17 11 9 4 10z", R, width=.55)


T["010947"] = lambda: arms("r", S, 3, "VILA MAIOR - SANTA MARIA DA FEIRA", (red_wall_of_mayor(), 50, 20, None, 76), *(bar(y, 6.500, col, 2.300, 3.500) for y, col in ((47, B), (53.5, S), (60, B))), (four_cobs_fan(), 50, 91, None, 66))
