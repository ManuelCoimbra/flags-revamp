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
