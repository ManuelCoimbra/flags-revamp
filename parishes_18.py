"""The parishes of the district of Viseu."""
from parishes_14 import *
from parishes_14 import cos_, sin_


# Armamar
def blue_lis_white_line():
    """A blue lily with a white line inside. 32 wide, 40 high."""
    return c.lis(B) + path("M0 -14V2M-3 -5C-3.500 -1 -2 1 -1 3M3 -5C3.500 -1 2 1 1 3", line=S, width=.9)


def wreath(leaf=V, fruit=None, long=12, broad=3.600, nut=1.600):
    """Two twigs crossed below that bend round to a wreath, open at the top. 64 wide, 62 high."""
    side = twig([(-12, 31), (6, 26), (24, 12), (28, -6), (20, -26)], leaf, fruit or leaf, stem=leaf, step=5.500, long=long, broad=broad, nut=nut if fruit else .1, bare=.15)
    return M(side) + side


def horn_up(fill=R):
    """A long horn with one turn, its mouth up at the left, a green cord. 40 wide, 24 high."""
    out = tube([(-15, -5), (-4, 3), (12, 7), (19, 7)], [8, 4.600, 3.200, 2.600], fill, .5)[0]
    out += "".join(f'<ellipse cx="6" cy="0" rx="8" ry="4.500" transform="rotate(20 6 0)" fill="none" stroke="{q}" stroke-width="{w}"/>' for q, w in ((K, 2.700), (fill, 1.700)))
    out += path("M-22 -13C-17 -12 -13 -9 -11 -4L-17 0C-20 -3 -22 -8 -22 -13z", fill, width=.55)
    return out + path("M8 6C10 10 13 9 14 13M10 6C13 9 16 9 18 12M13.500 13V16M18 12V15", line=V, width=1.100)


T["180101"] = lambda: arms("g", G, 3, "ALDEIAS - ARMAMAR", (wreath(), 50, 38, 62), (blue_lis_white_line(), 50, 35, 42), (horn_up(), 32, 84, None, 40), (M(horn_up()), 68, 84, None, 40))
T["180120"] = lambda: arms("g", G, 4, "FREGUESIA DE ARMAMAR", *(rect(x, y, 34, 38.500, V, .6) for x, y in ((33, -2), (-1, 36.500), (67, 36.500), (33, 75))), (cross_of_christ(), 16.500, 18, 25), (round_templar_cross(), 83.500, 18, 25), (c.bunch(P), 50, 55.500, 27), *((red_apple_leaf(), x, 91, 22) for x in (21, 79)), scroll=S)


def purple_mitre():
    """A purple bishop's cap edged with gold. 28 wide, 36 high."""
    out = path("M-13 16C-15 4 -11 -10 0 -19C11 -10 15 4 13 16C5 20 -5 20 -13 16z", P, width=.75) + path("M-13.500 10C-5 14 5 14 13.500 10V15.500C5 19.500 -5 19.500 -13.500 15.500zM-1.700 -17.500H1.700V12.500H-1.700z", G, width=.45)
    return out + "".join(path(f"M{x - 1} {y - 3}H{x + 1}V{y - 1}H{x + 3}V{y + 1}H{x + 1}V{y + 3}H{x - 1}V{y + 1}H{x - 3}V{y - 1}H{x - 1}z", G, width=.35) for x, y in ((-7, 2), (7, 2))) + path("M-10 -8C-5 -12 -2 -16 0 -19C2 -16 5 -12 10 -8", line=G, width=1)


def chestnut_bough():
    """A green chestnut twig: toothed leaves, long catkins, open burrs with gold nuts. 34 wide, 88 high."""
    out = tube([(16, 44), (4, 32), (-3, 10), (0, -34)], [2.600, 2.200, 1.800, 1], V, .4)[0]
    for x, y, a, l in ((8, 36, 200, 17), (1, 26, -10, 17), (-1, 14, 205, 17), (-2, 0, -20, 17), (-1, -12, 210, 16), (0, -24, -30, 15), (0, -30, -100, 17)):
        out += d.leaf(x, y, a, l * 1.150, 6, V, .5) + path(f"M{x} {y}L{x + l * .85 * cos_(a):.1f} {y + l * .85 * sin_(a):.1f}", line=K, width=.4)
    for x, y in ((-7, 21), (6, 6), (-6, -5), (5, -15)):
        out += path("M" + "L".join(f"{x + r * cos_(a):.1f} {y + r * sin_(a):.1f}" for i, a in enumerate(range(0, 360, 18)) for r in ((5.200 if i % 2 else 3.700),)) + "z", V, width=.4) + path(f"M{x - 2.600} {y + .8}C{x - 1.500} {y - 3.500} {x + 1.500} {y - 3.500} {x + 2.600} {y + .8}C{x + 1} {y + 2} {x - 1} {y + 2} {x - 2.600} {y + .8}z", G, width=.4)
    return out + "".join(path(f"M{x} {y}C{x + s * 7} {y - 8} {x + s * 12} {y - 18} {x + s * 11} {y - 30}", line=V, width=1.700) for x, y, s in ((-2, 6, -1), (0, -4, 1)))


T["180104"] = lambda: arms("r", G, 3, "CIMBRES - ARMAMAR", (crosier(R), 50, 52, 96), (purple_mitre(), 50, 53, 38), *pair(chestnut_bough(), 24, 60, 92), folds="looped")


def brown_vine():
    """An old vine with a brown stem, two boughs, leaves and four purple bunches, roots. 92 wide, 60 high."""
    brown = "#a0683c"
    out = "".join(tube(p, w, brown, .5)[0] for p, w in (([(0, 30), (-1, 16), (2, 6)], [9, 7, 7]), ([(1, 8), (-12, -4), (-38, -16)], [6, 4, 2]), ([(1, 8), (14, -4), (38, -18)], [6, 4, 2]), ([(0, 28), (-12, 27), (-24, 31)], [5, 3, .8]), ([(0, 28), (12, 27), (24, 31)], [5, 3, .8]), ([(-1, 29), (-6, 33), (-12, 36)], [4, 2.500, .8]), ([(1, 29), (6, 33), (10, 36)], [4, 2.500, .8])))
    for x, y, k in ((-37, -2, .62), (-17, 7, .62), (17, 7, .62), (37, -4, .62)):
        out += group(c.bunch(P), x, y, k)
    return out + "".join(group(c.vine_leaf(V), x, y, .8) for x, y in ((-44, -16), (-34, -24), (-23, -18), (-11, -12), (10, -14), (22, -20), (33, -26), (44, -18)))


T["180106"] = lambda: arms("b", S, 3, "FOLGOSA - ARMAMAR", (brown_vine(), 50, 46, None, 90), tide(80, [B, S, B, S, B], 2.600, 3))


def sitting_hound():
    """A gold hound that sits, green collar, a burning white torch in its mouth. 40 wide, 60 high. It looks to the left."""
    out = path("M10 24C18 26 24 20 22 10C21 6 23 5 24 8C28 20 20 30 9 28z", G, width=.6)
    out += piece(G, [(-7, -12), (-10, -2), (-8, 8)], [(-8, 8), (-8, 18), (-10, 25)], [(-10, 25), (-14, 26), (-14, 29)], [(-14, 29), (-8, 30), (-4, 29)], [(-4, 29), (-3, 20), (-1, 14)], [(-1, 14), (0, 22), (0, 25)], [(0, 25), (-4, 26), (-3, 29)], [(-3, 29), (6, 30), (13, 28)], [(13, 28), (18, 20), (13, 10)], [(13, 10), (7, -2), (6, -14)], [(6, -14), (-1, -15), (-7, -12)], width=.7)
    out += piece(G, [(-7, -12), (-9, -16), (-12, -18)], [(-12, -18), (-18, -18), (-18, -21)], [(-18, -21), (-15, -25), (-10, -26)], [(-10, -26), (-4, -31), (3, -27)], [(3, -27), (7, -22), (6, -13)], [(6, -13), (0, -11), (-7, -12)], width=.7)
    out += piece(G, [(0, -27), (6, -26), (8, -17)], [(8, -17), (6, -13), (3, -15)], [(3, -15), (0, -20), (0, -27)], width=.6) + circle(-7, -24, .9, K) + circle(-17.500, -21, 1, K)
    out += path("M-8 -13C-3 -10 2 -10 6.500 -13.500V-10C2 -7 -4 -7 -8.500 -9.500z", V, width=.5) + strokes([(4, 6), (0, 12), (1, 22)], [(-12, -18), (-9, -18), (-7, -20)], width=.6)
    return out + turned(path("M-1.700 0H1.700L1.200 14H-1.200z", S, width=.5) + group(tall_flames(G, R), 0, -5, .3), -28, -16, -29)


def chalice_white():
    """A plain white cup on a foot. 14 wide, 24 high."""
    return path("M-7 -12H7C7.500 -4 4 0 1.300 1L1.300 7C2 9 6 9.500 6 12H-6C-6 9.500 -2 9 -1.300 7L-1.300 1C-4 0 -7.500 -4 -7 -12z", S, width=.65) + '<ellipse cy="3.500" rx="2.500" ry="1.300" fill="#fff" stroke="%s" stroke-width=".5"/>' % K + path("M-7 -12C-4 -10.500 4 -10.500 7 -12", width=.5)


T["180107"] = lambda: arms("Q gw", R, 4, "FONTELO - ARMAMAR", (c.cross_of_malta(S), 50, 17, 27), (sitting_hound(), 51, 56, 62), *pair(chalice_white(), 16, 65, 30), tide(84, [S, B, S, B, S], 2.400, 4))


def keys_white_bow():
    """A gold key and a white key crossed, tied with a white band whose ends fly. 60 wide, 40 high."""
    band = piece(S, [(3, -3), (14, -8), (22, 2)], [(22, 2), (26, 5), (30, 1)], [(30, 1), (29, 7), (31, 10)], [(31, 10), (22, 12), (18, 4)], [(18, 4), (12, -2), (3, 3)], width=.55)
    return crossed_keys(S, G, S, 42) + band + M(band) + path("M-4 -3H4V3H-4z", S, width=.5)


T["180109"] = lambda: arms("y", R, 3, "QUEIMADA", (keys_white_bow(), 50, 25, 42), path("M-4 78C6 68 24 68 34 80M66 80C76 68 94 68 104 78V124H-4V78C6 68 24 68 34 80L50 100L66 80z", S, width=.75), path("M20 124C22 92 30 72 50 72C70 72 78 92 80 124z", S, width=.75), (tall_flames(R, G), 50, 89, None, 40), folds="looped")


def white_oven():
    """A baker's oven of white stones with a gold mouth. 46 wide, 30 high."""
    out = path("M-19 10C-19 -20 19 -20 19 10z", S, width=.75) + "".join(path(f"M{r0 * cos_(a):.1f} {8 + r0 * .95 * sin_(a):.1f}L{r1 * cos_(a):.1f} {8 + r1 * 1.080 * sin_(a):.1f}", width=.55) for a in range(195, 346, 15) for r0, r1 in ((12, 18.500),))
    out += path("M-12 10V7C-12 -6 12 -6 12 7V10z", G, width=.7) + path("M-9 10V8C-9 -2 9 -2 9 8V10", width=.5)
    return out + path("M-23 10H23V15H-23z", S, width=.65) + path("M-15 10V15M-7 10V15M1 10V15M9 10V15M17 10V15", width=.5)


def cart_with_casks():
    """A gold ox cart that carries two white casks. 72 wide, 34 high."""
    cask = path("M-8 -7C-3 -9 3 -9 8 -7C10 -3 10 3 8 7C3 9 -3 9 -8 7C-10 3 -10 -3 -8 -7z", S, width=.6) + path("M-4.500 -8.300C-5.500 -3 -5.500 3 -4.500 8.300M4.500 -8.300C5.500 -3 5.500 3 4.500 8.300", line=K, width=1.100)
    out = group(cask, 6, -8) + group(turned(cask, 90), 24, -8.500, .92)
    out += path("M-36 -2L-32 -3L-32 -1L-6 1H33V5H-6L-32 1L-33 3L-36 3z", G, width=.6)
    return out + circle(13, 6, 10, G) + f'<circle cx="13" cy="6" r="10" fill="none" stroke="{K}" stroke-width=".7"/><circle cx="13" cy="6" r="7.500" fill="none" stroke="{K}" stroke-width=".5"/>' + circle(13, 6, 1.600, K) + path("M9 0C6 3 6 9 9 12zM17 0C20 3 20 9 17 12z", R, width=.5)


T["180110"] = lambda: arms("y", R, 3, "QUEIMADELA - ARMAMAR", (cart_with_casks(), 48, 26, None, 70), (white_oven(), 50, 62, None, 50), (recoloured(big_lyre(), S, G), 50, 95, 34))


def lidded_jar():
    """A gold pharmacy jar on a foot, with a lid. 20 wide, 40 high."""
    out = path("M-9 -11H9C9 -2 7 7 2 11L2 14C3 16 7 16 7 19.500H-7C-7 16 -3 16 -2 14L-2 11C-7 7 -9 -2 -9 -11z", G, width=.65)
    return out + path("M-10 -11C-9 -16 -3 -16 -1.500 -18.500H1.500C3 -16 9 -16 10 -11z", G, width=.6) + circle(0, -20, 1.900, G) + f'<circle cy="-20" r="1.900" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M-5 -8C-5 -2 -4 4 -1.500 9M5 -8C5 -2 4 4 1.500 9M0 -8V10M-9 -8.500H9", width=.5)


def bold_tower():
    """A white tower with four merlons that widens at the foot, green door and two windows. 40 wide, 58 high."""
    out = path("M-20 29V25L-15 12V-17H15V12L20 25V29z", S, width=.75) + "".join(rect(x, -29, 6.300, 9, S, .65) for x in (-18, -8.500, 2.200, 11.700)) + path("M-18 -21H18V-17H-18z", S, width=.65)
    out += path("".join(f"M{-15 - max(0, y - 12) * .38:.1f} {y}H{15 + max(0, y - 12) * .38:.1f}" for y in range(-11, 26, 6)) + "".join(f"M{x + (i % 2) * 4} {-17 + 6 * i}v6" for i in range(7) for x in range(-12, 12, 8)), width=.45)
    return out + path("M-5 29V19C-5 12 5 12 5 19V29z", V, width=.65) + "".join(path(f"M{x - 2} -2V-7C{x - 2} -10 {x + 2} -10 {x + 2} -7V-2z", V, width=.55) for x in (-6, 6))


T["180114"] = lambda: arms("Q wr", R, 4, "S. COSMADO - ARMAMAR", (bold_tower(), 50, 40, 56), *pair(lidded_jar(), 16, 41, 40), (c.bunch(P, S), 50, 93, 38))


def ring_of_oak():
    """A ring of green oak leaves with gold acorns. 72 wide."""
    out = "".join(path(f"M{29 * cos_(a):.1f} {29 * sin_(a):.1f}A29 29 0 0 1 {29 * cos_(a + 175):.1f} {29 * sin_(a + 175):.1f}", line=V, width=1.500) for a in (0, 175))
    for i in range(24):
        a = i * 15
        for s in (-1, 1):
            out += oak_leaf(29 * cos_(a + s), 29 * sin_(a + s), a + 135 + s * 45 + (0 if s > 0 else -5), .62, V)
    return out + "".join(group(turned(acorn(G, V), a + 90), r * cos_(a), r * sin_(a), 1.150) for a, r in [(x, 34.500) for x in range(8, 368, 45)])


T["180111"] = lambda: arms("Q wg", K, 3, "SANTA CRUZ - ARMAMAR", path("M39 -2H61V38H102V60H61V124H39V60H-2V38H39z", S, width=.75), (ring_of_oak(), 50, 49, 78))


def goose_with_red_eye():
    """A white goose that looks to the right, black lines, red eye. 32 wide, 48 high."""
    out = path("M-3 14L-4 21L-8 23M-4 21L0 23M3 14L3 21L-1 23M3 21L7 23", line=K, width=2.200) + path("M-3 14L-4 21L-8 23M-4 21L0 23M3 14L3 21L-1 23M3 21L7 23", line=S, width=1.200)
    out += piece(S, [(-17, 6), (-10, 2), (-3, -2)], [(-3, -2), (3, -5), (3, -11)], [(3, -11), (2, -20), (8, -23)], [(8, -23), (12, -24), (13, -21)], [(13, -21), (17, -20), (18, -18.500)], [(18, -18.500), (13, -18), (10, -18.500)], [(10, -18.500), (6, -16), (8, -9)], [(8, -9), (12, 0), (9, 8)], [(9, 8), (4, 16), (-5, 14)], [(-5, 14), (-11, 11), (-17, 6)], width=.7)
    return out + circle(10.500, -21.300, 1, R) + strokes([(-15, 6), (-4, 8), (5, 2)], [(-12, 9), (-3, 12), (5, 6)], [(-10, 4), (-2, 3), (3, -1)], [(13, -21), (13.500, -19.500), (13, -18)], width=.6)


T["180115"] = lambda: arms("Q wg", V, 4, "S. MARTINHO DAS CHÃS", path("M37 6H63V24C63 33 57 37 50 39C43 37 37 33 37 24z", S, width=.75), (cross_of_christ(), 50, 21, 24), *pair(goose_with_red_eye(), 25, 63, 44), (recoloured(red_apple_leaf(), R, G).replace(V, S), 50, 93, 27))


def flax_blue_white():
    """A blue flax flower with four broad petals, white lines and stamens. 30 wide."""
    out = "".join(turned(path("M0 0C-9 -3 -9 -12 -3 -15C-1 -14 1 -14 3 -15C9 -12 9 -3 0 0z", B, width=.6) + path("M0 -3V-12M-2 -4L-4.500 -11M2 -4L4.500 -11", line=S, width=.6), a) for a in (20, 110, 200, 290))
    return out + "".join(circle(5 * cos_(a), 5 * sin_(a), 1.300, S) for a in range(30, 360, 60)) + circle(0, 0, 1.600, S)


T["180118"] = lambda: arms("p", G, 3, "VACALAR", *pair(flax_blue_white(), 20, 20, 32), (recoloured(purple_cask(), G, S), 50, 54, None, 46), tide(76, [B, S, B], 3, 4), folds="looped")


def milestone():
    """A white boundary stone with a round head. 14 wide, 24 high."""
    return path("M-6 12V-7C-6 -13 4 -13 4 -7V12z", S, width=.65) + path("M4 12V-7C4 -10.500 1 -12 -1 -12H1.500C5 -12 7 -10 7 -7V12z", S, width=.55)


T["180123"] = lambda: arms("Q yg", V, 4, "UNIÃO DAS FREGUESIAS DE\n=VILA SECA E SANTO ADRIÃO", (wreath(G, K, 9, 2.400), 50, 48, 38), (milestone(), 50, 13, 22), *pair(milestone(), 14, 46, 22), masonry(square(-2, 72, 102, 112), [arch(30, 93, 11, 114), arch(70, 93, 11, 114)], 6, 13, fill=G, top=72), arch_ring(30, 93, 11, 3.500, G), arch_ring(70, 93, 11, 3.500, G), tide(94, [S, B, S], 2.300, 3), scroll=S)


# Castro Daire
def rayed_dove():
    """The dove of the Holy Ghost with gold rays all round, gold halo. 56 wide, 52 high."""
    out = "".join(path(f"M{9 * cos_(a - 14):.1f} {9 * sin_(a - 14):.1f}L{r * cos_(a):.1f} {r * sin_(a):.1f}L{9 * cos_(a + 14):.1f} {9 * sin_(a + 14):.1f}z", G, width=.4) for a, r in ((a, 27 if a % 45 == 0 else 20) for a in range(0, 360, 15)))
    return out + circle(0, -11, 4.500, G) + f'<circle cy="-11" r="4.500" fill="none" stroke="{K}" stroke-width=".5"/>' + group(c.dove(S, G), 0, 0, 1.250)


def white_leaf_cob():
    """A gold cob with white leaves. 18 wide, 30 high."""
    return recoloured(cob(G), V, S)


T["180301"] = lambda: arms("w", V, 3, "ALMOFALA - CASTRO DAIRE", (dove_of_the_ghost(), 50, 29, 48), *pair(white_leaf_cob(), 12, 23, 34), masonry(square(-2, 61, 102, 112), [arch(50, 101, 25, 114)], 6.500, 13, fill=S, top=61), arch_ring(50, 101, 25, 5.500, S), tide(92, [S, B, S, B, S], 2.200, 4))


def gold_goat():
    """A gold goat with bent horns and a short beard, black lines, looking to the right. 40 wide, 46 high."""
    out = path("M4 -13C5 -23 -3 -25 -7 -19C-4 -21 1 -20 1 -13zM8 -14C10 -22 4 -26 0 -24C5 -23 6 -19 5 -14z", G, width=.55)
    out += piece(G, [(-18, -2), (-20, -6), (-22, -4)], [(-22, -4), (-21, 1), (-18, 3)], [(-18, 3), (-16, 9), (-19, 14)], [(-19, 14), (-17, 18), (-17, 22)], [(-17, 22), (-15, 23.500), (-13, 22)], [(-13, 22), (-13, 17), (-14, 14)], [(-14, 14), (-10, 11), (-8, 7)], [(-8, 7), (-2, 9), (4, 8)], [(4, 8), (4, 14), (3, 22)], [(3, 22), (5, 23.500), (7, 22)], [(7, 22), (8, 14), (9, 8)], [(9, 8), (12, 0), (11, -5)], [(11, -5), (11, -7), (13, -8)], [(13, -8), (18, -6), (18, -9)], [(18, -9), (14, -15), (7, -15)], [(7, -15), (2, -14), (1, -10)], [(1, -10), (-2, -4), (-8, -4)], [(-8, -4), (-14, -4), (-18, -2)], width=.7)
    out += path("M12 -7L11 -2L14 -7z", G, width=.45) + path("M4 -13L-1 -11L3 -9.500z", G, width=.5) + circle(11, -11.500, .9, K) + path("M-15 22H-12.500V24H-15.500zM3 22H7V24H3zM-17 22H-13V24H-17z", K, K, .3)
    return out + strokes([(-14, 0), (-12, 4), (-13, 9)], [(5, 1), (7, 4), (6, 9)], [(-6, 6), (0, 5), (3, 6)], [(3, -8), (3, -4), (6, -2)], width=.6) + path("M8 7L13 12L10 15L12 17L16 12L11 5z", G, width=.55)


T["180303"] = lambda: arms("Q wg", V, 4, "CABRIL - CASTRO DAIRE", *pair(gold_goat(), 29, 54, 44), *((c.star(5, S), x, y, 14) for x, y in ((10, 11), (50, 11), (90, 11), (10, 49), (90, 49), (17, 90), (83, 90), (50, 108))))


def bean_leaf(x, y, a, k=1, fill=S):
    """A leaf of the bean plant: broad at its foot, pointed."""
    return turned(group(path("M0 0C-5 -1 -5.500 -6 0 -11C5.500 -6 5 -1 0 0z", fill, width=.6 / k) + path("M0 -1V-7", width=.4 / k), 0, 0, k), a, x, y)


def bean_orle():
    """A white flowering bean plant that runs round the shield. 90 wide, 108 high."""
    half = [(0, 54), (-20, 48), (-36, 30), (-39, 6), (-39, -22), (-34, -44), (-20, -50), (-4, -51)]
    line = tube(half, [2.300, 2, 1.900, 1.700, 1.600, 1.400, 1.200, .8], S, .4)[0]
    side = line
    for i, (x, y, a) in enumerate(((-12, 52, 0), (-25, 45, 0), (-34, 33, 0), (-38, 18, 0), (-39, 4, 0), (-39, -10, 0), (-39, -24, 0), (-36, -38, 0), (-27, -48, 0), (-15, -50, 0))):
        inward = {0: 20, 1: 30, 2: 60, 3: 75, 4: 85, 5: 90, 6: 95, 7: 130, 8: 165, 9: 178}[i]
        side += bean_leaf(x, y, inward - 25, .85) + bean_leaf(x, y, inward + 180 + 15, .85)
    side += "".join(path(f"M{x} {y}C{x - 2.500} {y + 6} {x - 1} {y + 12} {x + 1} {y + 15}C{x + 3} {y + 10} {x + 2.500} {y + 5} {x} {y}z", S, width=.5) for x, y in ((-44, -48), (-31, -30), (-30, 4)))
    return side + M(side) + path("M0 50V60", line=S, width=2)


def castro_fountain():
    """A tall white fountain: a column on a basin, leaves of water at the top. 40 wide, 60 high."""
    out = piece(S, [(-15, 24), (0, 21), (15, 24)], [(15, 24), (15, 30), (11, 31)], [(11, 31), (0, 32), (-11, 31)], [(-11, 31), (-15, 30), (-15, 24)], width=.65) + path("M-11 24.500C-5 23 5 23 11 24.500", line=B, width=1.500)
    out += path("M-8 23H8V19H5L4 4H-4L-5 19H-8zM-5 4H5V0H-5zM-3 0H3V-10H-3zM-6 -10H6V-13H-6z", S, width=.65) + path("M-2 6L-2.500 18M2 6L2.500 18M-4.500 14C-1 9 1 9 4.500 14", width=.5)
    out += "".join(turned(path("M0 0C-4 -6 -3 -12 0 -16C3 -12 4 -6 0 0z", S, width=.55), a, 0, -12) for a in (-75, -45, 45, 75, -18, 18, 0))
    return out + "".join(path(f"M{s * 6} -11C{s * 12} -16 {s * 19} -18 {s * 17} -10M{s * 5} -11C{s * 10} -12 {s * 14} -12 {s * 13} -7", line=q, width=w) for s in (-1, 1) for q, w in ((K, 2.300), (S, 1.400)))


T["180304"] = lambda: arms("w", V, 3, "FREGUESIA DE CASTRO DAIRE", (bean_orle(), 50, 56, 108), (castro_fountain(), 50, 53, 62))


def bean_plant_red():
    """A green bean plant on one root that parts in two, red flowers, red pods with white beans. 88 wide, 104 high."""
    half = [(0, 48), (-14, 40), (-31, 24), (-34, 0), (-30, -24), (-18, -44), (-10, -48)]
    side = tube(half, [2.800, 2.400, 2.100, 1.900, 1.600, 1.300, .8], V, .4)[0] + path("M-18 -44C-24 -50 -32 -50 -31 -45C-30 -42 -26 -44 -28 -46M-30 -24C-38 -34 -43 -42 -38 -46C-35 -47 -35 -43 -38 -43", line=V, width=1)
    for x, y, a in ((-10, 43, -30), (-22, 33, 10), (-29, 25, -80), (-33, 12, 40), (-34, 4, -70), (-34, -8, 45), (-32, -18, -60), (-28, -28, 60), (-24, -36, -50), (-16, -45, 70)):
        side += bean_leaf(x, y, a, .95, V)
    for x, y, a in ((-18, 36, -70), (-34, 14, 30), (-33, -4, -25), (-29, -22, 25), (-22, -38, -5), (-36, -30, 10)):
        pod = path("M0 0C-3 5 -3 12 0 17C3 12 3 5 0 0z", R, width=.5) + "".join(circle(0, q, 1.050, S) for q in (5, 8.500, 12))
        side += turned(pod, a, x, y)
    side += "".join(circle(x, y, 1.900, R) + circle(x, y, .8, S) for x, y in ((-26, 38), (-42, 20), (-26, 10), (-42, -8), (-25, -12), (-39, -20), (-16, -36), (-32, -42)))
    roots = "".join(tube(p, [2, 1.200, .5], V, .3)[0] for p in ([(0, 47), (-6, 50), (-12, 51)], [(0, 47), (6, 50), (12, 51)], [(0, 47), (-3, 52), (-5, 55)], [(0, 47), (3, 52), (5, 55)]))
    return roots + side + M(side)


def crossed_black_picks():
    """Two black stone picks with red hafts, crossed. 28 wide, 24 high."""
    one = path("M-1.200 -10H1.200V13H-1.200z", R, width=.5) + path("M-9 -9L-4 -12H4L9 -9L4 -7H-4z", K, S, .3)
    return turned(one, 45) + turned(one, -45)


T["180305"] = lambda: arms("b", G, 3, "CUJÓ - CASTRO DAIRE", (bean_plant_red(), 50, 57, 108), (recoloured(crown_of_mary(), G, B), 50, 33, 24), (crossed_black_picks(), 50, 56, 22), (crossed_black_picks(), 50, 79, 22))
T["180309"] = lambda: arms("Q yg", V, 3, "GOSENDE", *(wavy_band([S, B, S], 7, 1.600, 8, 45, (48, 50)),), (crossed_keys(S, G, S, 40), 75, 25, None, 36), (recoloured(white_plain_pillory(), S, G), 33, 82, 46), folds="looped")


def blue_flax_bough():
    """A long green flax plant with five blue flowers. 26 wide, 92 high; it bends to the right at its foot."""
    pts = [(26, 45), (10, 36), (-3, 12), (-6, -16), (-3, -38)]
    out = tube(pts, [2.200, 2, 1.700, 1.400, 1], V, .4)[0] + "".join(d.leaf(x, y, a, 14, 3, V, .4) for x, y, a in ((14, 39, 175), (6, 31, -30), (0, 20, 200), (-3, 8, -40), (-5, -4, 215), (-6, -14, -50)))
    return out + "".join(group(flax_bloom(), x, y, .42) for x, y in ((-10, 20), (7, 6), (-12, -8), (4, -20), (-10, -28), (1, -42)))


def blue_cup_fountain():
    """A blue fountain with two cups, water jets blue and white. 44 wide, 46 high."""
    out = "".join(path(f"M0 -15C{s * a} -26 {s * b} -20 {s * b} {y}", line=q, width=w, ) for s in (-1, 1) for a, b, y in ((3, 6, -7), (6, 11, -2), (10, 17, 6)) for q, w in ((B, 1.500), (S, .5)))
    out += path("M-10 -7H10C9 -3 4 -2 2 -2V6H-2V-2C-4 -2 -9 -3 -10 -7zM-1.200 -7V-15H1.200V-7z", B, width=.55) + path("M-22 6H22C21 12 8 13 4 13C4 17 7 19 9 23H-9C-7 19 -4 17 -4 13C-8 13 -21 12 -22 6z", B, width=.65)
    return out + path("M-18 8.500H18", line=S, width=.8)


T["180323"] = lambda: arms("Q ky", G, 4, UNION + "MAMOUROS, ALVA E RIBOLHOS", *pair(blue_flax_bough(), 19, 58, 92), (post_horn_up(), 36, 20, None, 28), (black_pitcher(), 67, 20, 26), (blue_cup_fountain(), 50, 74, 44), scroll=S)


def post_horn_up():
    """A curved red hunting horn, mouth up at the right. 30 wide, 16 high."""
    return tube([(-13, -6), (-9, 4), (2, 6), (9, -4)], [1.600, 2.400, 4.500, 7.500], R, .55)[0] + turned(f'<ellipse rx="4.800" ry="1.900" fill="{G}" stroke="{K}" stroke-width=".6"/>', 25, 10.300, -5.500) + circle(-13, -6.500, 1.500, R)


def black_pitcher():
    """A black clay pitcher with one handle, white lines. 20 wide, 28 high."""
    return path("M5 -10C12 -11 12 0 7 1", line=K, width=1.800) + piece(K, [(-4, -13), (0, -14.500), (4, -13)], [(4, -13), (2.500, -10), (3, -7)], [(3, -7), (9, -2), (7, 5)], [(7, 5), (5, 11), (4, 13)], [(4, 13), (0, 14), (-4, 13)], [(-4, 13), (-5, 11), (-7, 5)], [(-7, 5), (-9, -2), (-3, -7)], [(-3, -7), (-2.500, -10), (-4, -13)], width=.5) + path("M-3 -8H3M-6.500 -1C-3 1 3 1 6.500 -1", line=S, width=.6)


def cob_and_rye():
    """A red cob between two ears of green rye, tied red with flying ends. 50 wide, 34 high."""
    rye = c.ear(V, stalk=12, beard=5, n=7)
    out = turned(rye, -38, -6, 0) + turned(rye, 38, 6, 0) + group(recoloured(cob(G), G, R), 0, -4, .95)
    band = piece(R, [(2, 12), (9, 5), (15, 11)], [(15, 11), (19, 14), (23, 6)], [(23, 6), (22, 14), (24, 18)], [(24, 18), (16, 19), (12, 13)], [(12, 13), (8, 10), (2, 15)], width=.45)
    return out + band + M(band) + rect(-3, 11, 6, 4, R, .45)


T["180324"] = lambda: arms("r", G, 3, UNION + "MEZIO E MOURA MORTA", (cob_and_rye(), 50, 21, None, 58), (red_shuttle_with_white(), 50, 52, None, 56), masonry(square(-2, 70, 102, 124), [arch(50, 100, 21, 124)], 6, 12, fill=K, line=S, top=70), arch_ring(50, 100, 21, 5, K).replace(f'stroke="{K}"', f'stroke="{S}"'), tide(95, [B, S, B, S], 2, 4), scroll=S)


def rocky_ridge():
    """Five green rocky hills with gold marks, side to side."""
    out = path("M-2 88L5 77L13 82L22 70L33 79L41 72L50 66L60 78L68 73L78 82L87 74L95 81L102 78V124H-2z", V, width=.75)
    return out + "".join(path(f"M{x} {y}l2.500 -4l3 2l.5 3.500l-3 2z", G, width=.5) for x, y in ((10, 88), (20, 80), (29, 88), (39, 80), (48, 75), (53, 86), (64, 82), (75, 89), (85, 82)))


T["180312"] = lambda: arms("Q bw", S, 4, "MÕES - CASTRO DAIRE", *((c.lis(B), x, y, 25) for x, y in ((50, 16), (18, 35), (82, 35), (50, 53))), rocky_ridge(), tide(93, [S, B, S], 2, 4, foot=108))
T["180313"] = lambda: arms("b", G, 3, "MOLEDO - CASTRO DAIRE", (c.star(7, B), 50, 20, 34), masonry(square(-2, 44, 102, 74), [], 7.500, 16, fill=R, line=S, top=44), (black_cask().replace(G, S), 50, 94, None, 42))


def broom_twig():
    """A bushy green broom twig. 34 wide, 44 high."""
    out = tube([(3, 22), (1, 8), (0, -8)], [2.400, 1.900, 1.300], V, .3)[0]
    for x0, y0, a, l in ((2, 12, -160, 15), (2, 10, -18, 15), (2, 6, -148, 18), (1, 4, -34, 18), (1, 0, -134, 18), (1, -1, -48, 18), (0, -5, -118, 17), (0, -6, -64, 17), (0, -8, -92, 14)):
        x1, y1 = x0 + l * cos_(a), y0 + l * sin_(a)
        out += path(f"M{x0} {y0}L{x1:.1f} {y1:.1f}", line=V, width=1.300)
        for t in (.3, .5, .7, .85, 1):
            for s in (-35, 35, 0):
                out += d.leaf(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, a + s, 4, 1.100, V, .15)
    return out


T["180314"] = lambda: arms("g", G, 3, "MONTEIRAS", path("M41 -2H59V43H102V61H59V124H41V61H-2V43H41z", B, width=.75), (broom_twig(), 21, 22, 38), (broom_twig(), 78, 83, 38), (c.ear(V, stalk=6, beard=6, n=7), 78, 22, 38), (c.ear(V, stalk=6, beard=6, n=7), 22, 83, 38), folds="looped")


def five_ears_red():
    """Five green ears spread like a fan, tied red. 58 wide, 36 high."""
    one = path("M0 0V-14", line=V, width=1.300) + group(c.ear(V, stalk=2, beard=3, n=7), 0, -20, 1.350)
    return "".join(turned(one, a, 0, 12) for a in (-64, 64, -33, 33, 0)) + rect(-5, 8, 10, 4, R, .5) + path("M-4 12L-6 19M-1 12L-1.500 20M2 12L3 20M4 12L6 18", line=V, width=1.500)


T["180317"] = lambda: arms("g", G, 3, "PEPIM - CASTRO DAIRE", (five_ears_red(), 50, 26, None, 62), (recoloured(long_saw(), S, R), 50, 65, None, 62), tide(88, [B, S, B], 2.600, 3))


def small_flax_white():
    """A white flax flower with blue lines. 14 wide."""
    return "".join(turned(path("M0 0C-4 -2 -4 -6 0 -7C4 -6 4 -2 0 0z", S, width=.4) + path("M0 -2V-5.500", line=B, width=.6), a) for a in range(0, 360, 72)) + circle(0, 0, 1.200, B)


T["180326"] = lambda: arms("r", G, 3, UNION + "PICÃO E ERMIDA", (cross_of_christ(), 50, 19, 28), *pair(M(sheep(K)), 18, 53, 21), path("M10 124V100C22 92 32 78 40 66C46 57 54 57 60 66C68 78 78 92 90 100V124z", V, width=.75), *((small_flax_white(), x, y, 11) for x, y in ((50, 68), (41, 81), (59, 81), (31, 93), (50, 93), (69, 93))), tide(101, [S, B, S], 2, 4), scroll=S)


def chisel_and_maul():
    """A red mason's hammer on a black haft and a red chisel, crossed. 36 wide, 34 high."""
    maul = path("M-1.700 -8H1.700V21H-1.700z", K, K, .4) + path("M-5.500 -18C-3 -20 3 -20 5.500 -18L4 -8C2 -6.500 -2 -6.500 -4 -8z", R, width=.6)
    chisel = path("M-3 -20H3V-17H2V12L0 20L-2 12V-17H-3z", R, width=.6) + path("M0 -14V10", width=.45)
    return turned(maul, 45) + turned(chisel, -45)


T["180319"] = lambda: arms("Q ry", G, 4, "PINHEIRO - CASTRO DAIRE", wavy_band([B, S, B], 7, 1.700, 7, -45, (54, 50)), (cross_of_christ(), 22, 23, 34), (chisel_and_maul(), 73, 85, 36))


def basket_of_oranges():
    """A blue wicker basket heaped with oranges. 34 wide, 34 high."""
    out = "".join(circle(x, y, 3.700, "#f28c1e") + f'<circle cx="{x}" cy="{y}" r="3.700" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((0, -14), (-6, -10), (5, -11), (-11, -5), (-4, -6), (3, -5), (10, -6), (-13, 0), (-7, -1), (0, 0), (7, -1), (13, 0)))
    out += path("M-16 1H16L12 17H-12z", B, width=.7) + path("M-17 0H17V4H-17z", B, width=.6)
    return out + path("M-14 7.500H14M-13 11H13M-12.500 14.500H12.500" + "".join(f"M{x} {y}v3.500" for y, xs in ((4, (-12, -6, 0, 6, 12)), (7.500, (-9, -3, 3, 9)), (11, (-10, -5, 0, 5, 10))) for x in xs), line=S, width=.45)


T["180327"] = lambda: arms("g", S, 4, UNION + "RERIZ E GAFANHÃO", (recoloured(crown_of_mary(), G, B), 50, 20, 32), *((standing_sheaf(V, V), x, 56, 27) for x in (17, 50, 83)), (basket_of_oranges(), 50, 92, 36), scroll=S)


def tall_granary():
    """A green maize store on one foot, black bars, a small cross on its roof. 20 wide, 52 high."""
    out = path("M-10 -17L0 -25L10 -17V-13H-10z", V, width=.65) + path("M-8 -13H8V12H-8z", V, width=.65) + path("M-4.500 -10H4.500V9H-4.500z", G, width=.55) + path("M-2.500 -10V9M0 -10V9M2.500 -10V9M-4.500 -4H4.500M-4.500 3H4.500", line=K, width=.9)
    return out + path("M-10 12H10V16H-10zM-5 16H5V26H-5z", V, width=.65)


def ox_yoke_red():
    """A red ox yoke, black lines. 66 wide, 14 high."""
    out = "M-33 6V-4H-29V-6H-25V-4H-14C-12 -7 -4 -8 0 -7C4 -8 12 -7 14 -4H25V-6H29V-4H33V6H29V4H27C25 -1 17 -1 15 4V5H9C7 1 -7 1 -9 5H-15V4C-17 -1 -25 -1 -27 4H-29V6z"
    return path(out, R, width=.65) + path("M-10 -3H10", width=.55)


T["180322"] = lambda: arms("g", G, 3, "S. JOANINHO - CASTRO DAIRE", (blue_lamb(), 50, 41, 60), *pair(tall_granary(), 16, 54, 50), (ox_yoke_red(), 50, 94, None, 64))


def blue_lamb():
    """The Lamb in blue with a black cross-staff and the white banner with its red cross."""
    out = path("M-1 -26H1V26H-1zM-5 -21H5V-19H-5z", K, K, .3)
    flag = piece(S, [(1.500, -17), (8, -14), (13, -17)], [(13, -17), (12, -10), (16, -4)], [(16, -4), (8, -6), (1.500, -4)], [(1.500, -4), (1.500, -10), (1.500, -17)], width=.55) + path("M1.500 -11C6 -9 10 -10 13 -10.500M7 -15V-5", line=R, width=1.700)
    return sheep(B) + turned(group(out + flag, 0, 0, 1.250), 18, 2, -12)


# Cinfães
def crossed_banner():
    """A gold cross-staff with a long white banner, red cross; its end waves. 34 wide, 108 high."""
    out = path("M-1.800 -48H-12V-44H-1.800V54H1.800V-44H12V-48H1.800V-54H-1.800z", G, width=.6)
    flag = piece(S, [(-18, -38), (-2, -33), (15, -38)], [(15, -38), (14, -28), (17, -20)], [(17, -20), (20, -4), (12, 6)], [(12, 6), (4, 16), (-8, 12)], [(-8, 12), (0, 8), (-3, 4)], [(-3, 4), (-14, 0), (-17, -12)], [(-17, -12), (-19, -26), (-18, -38)], width=.75)
    out += flag + path("M-3.500 -34.800H1.500C1 -27 1 -25 1.500 -21.500C7 -21.500 12 -22.500 16.300 -23.500L17.200 -18.500C12 -17.500 7 -16.800 2.500 -16.800C4 -8 9 -4 13.500 3.500L10 8C2 0 -2.500 -8 -3 -16.800C-8 -17 -13 -17.500 -17.500 -19L-18 -24C-13 -22 -8 -21.500 -3.500 -21.500C-4 -26 -4 -30 -3.500 -34.800z", R, width=.5)
    return out + path("M-18 -38C-16 -42 -12 -44 -10 -44M15 -38C14 -42 12 -44 10 -44", line=K, width=1.600) + path("M-18 -38C-16 -42 -12 -44 -10 -44M15 -38C14 -42 12 -44 10 -44", line=S, width=.8)


T["180403"] = lambda: arms("w", V, 3, "FREGUESIA DE CINFÃES", bar(14, 9, S, 2.600, 3), *(bar(y, 9.500, q, 2.600, 3) for y, q in ((48, S), (57.500, B), (67, S))), bar(101, 9, S, 2.600, 3), (crossed_banner(), 50, 57, 108))


def gold_log():
    """A lying gold log with stubs of its boughs. 42 wide, 20 high."""
    return recoloured(recoloured(cut_trunk(), V, G), "#8a5a34", G) + path("M-6 7L-2 12H3L2 7M10 -8L13 -12L17 -10L15 -6", G, width=.6) + path("M-10 -3C-4 -1 2 -4 8 -2M-6 3C0 5 8 2 14 4", width=.5)


T["180404"] = lambda: arms("w", V, 3, "ESPADANEDO - CINFÃES", (gold_log(), 50, 18, None, 40), (gold_log(), 24, 50, None, 40), (gold_log(), 76, 50, None, 40), tide(74, [S, B, S], 2.600, 3, foot=122), (trout(), 50, 96, None, 42))


def smiths_bellows():
    """A red smith's bellows, its folds spread, nozzle down at the right. 34 wide, 32 high."""
    out = path("M16 15L-16 -15L-14 -8L-17 -5L-13 0L-16 4L-11 7L-13 12L-8 11z", R, width=.65)
    return out + path("M16 15L-14 -8M16 15L-13 0M16 15L-11 7M16 15L-17 -5M16 15L-16 4", width=.6) + path("M11 10L17 13V17L9 15z", R, width=.6) + path("M-17 -17L-14 -16L14 13", line=R, width=1.700)


T["180405"] = lambda: arms("Q rw", S, 4, "FERREIROS DE TENDAIS", *pair(smiths_bellows(), 25, 22, 32), masonry(square(-2, 45, 102, 74), [], 7, 13, fill=K, line=S, top=45), (purple_cask(), 50, 95, None, 40))


def black_wayside_cross():
    """A plain black cross on three steps. 46 wide, 66 high."""
    return path("M-6 -33H6V-24H15V-14H6V20H-6V-14H-15V-24H-6zM-10 20H10V24H-10zM-16 24H16V28H-16zM-22 28H22V33H-22z", K, S, .3)


T["180406"] = lambda: arms("r", S, 3, "FORNELOS - CINFÃES", (black_wayside_cross(), 50, 49, 64), (c.bunch(P), 17, 22, 32), (recoloured(cob(G), G, R), 82, 23, 36), (c.star(8, B), 50, 99, 28))


def white_stump():
    """An upright white log with bark lines. 16 wide, 42 high."""
    out = piece(S, [(-6, -18), (-7, 0), (-6, 18)], [(-6, 18), (0, 21), (6, 18)], [(6, 18), (6, 12), (8, 8)], [(8, 8), (6, 5), (5, -4)], [(5, -4), (5, -12), (6, -18)], [(6, -18), (0, -15), (-6, -18)], width=.65) + f'<ellipse cy="-18" rx="6.200" ry="3" fill="{S}" stroke="{K}" stroke-width=".6"/><ellipse cy="-18" rx="3" ry="1.300" fill="none" stroke="{K}" stroke-width=".45"/>'
    return out + path("".join(f"M{x} {y}v{l}" for x, y, l in ((-4, -11, 7), (-2, -5, 8), (1, -12, 6), (3, -4, 7), (-4, 4, 8), (0, 7, 9), (3, 9, 6), (-2, 13, 4))), width=.55)


T["180408"] = lambda: arms("y", V, 3, "MOIMENTA - CINFÃES", (crosier(G), 50, 42, 72), (square_millstone(S, V), 50, 96, 30), *pair(white_stump(), 18, 50, 42))


def gold_olive_on_black():
    """A gold olive tree with bare boughs that spread, thin leaves, white fruit, roots. 92 wide, 78 high."""
    out = tube([(0, 34), (0, 22), (-1, 12)], [8, 6, 5.500], G, .5)[0] + "".join(tube(p, [3.500, 2, .8], G, .4)[0] for p in ([(-1, 32), (-9, 32), (-20, 36)], [(1, 32), (9, 32), (20, 36)], [(-1, 33), (-5, 37), (-10, 40)], [(1, 33), (5, 37), (10, 40)]))
    for pts in ([(-2, 16), (-18, 6), (-40, -2)], [(-1, 14), (-14, -6), (-32, -22)], [(-1, 14), (-6, -14), (-12, -36)], [(1, 14), (6, -14), (12, -36)], [(1, 14), (14, -6), (32, -22)], [(2, 16), (18, 6), (40, -2)]):
        mid = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        out += tube(pts, [4, 2.200, 1], G, .4)[0] + twig([mid, pts[1], pts[2]], G, S, stem=G, step=4.500, long=10, broad=2.300, nut=1.700)
    return out


T["180410"] = lambda: arms("y", K, 3, "OLIVEIRA DO DOURO - CINFÃES", (gold_olive_on_black(), 50, 43, 78), tide(83, [S, B, S, B, S], 2.200, 3))


def blue_saw_red_grips():
    """A blue saw with red upright grips. 44 wide, 16 high."""
    return path("M-19 -3H19V3L17 7L15 3L12.500 7L10 3L7.500 7L5 3L2.500 7L0 3L-2.500 7L-5 3L-7.500 7L-10 3L-12.500 7L-15 3L-17 7L-19 3z", B, width=.6) + "".join(path(f"M{s * 17} 3V-4C{s * 17} -8 {s * 18} -10 {s * 20} -10C{s * 22} -8 {s * 21} -4 {s * 21} 3z", R, width=.55) for s in (-1, 1))


def pilgrim_staff_across():
    """A black crook laid from the upper left to the lower right, a red gourd tied to it. 86 wide, 74 high."""
    pts = [(-32, -20), (-41, -24), (-38, -37), (-26, -35), (-10, -16), (14, 10), (42, 37)]
    out = tube(pts, [4.500, 4.500, 4.500, 4.500, 4, 3, 1], K, .2)[0]
    out += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{R}" stroke="{K}" stroke-width=".6"/>' for x, y, a, b in ((-10, 2, 5, 5.500), (-10, 14, 9, 8.500))) + path("M-13 -5H-7V-2H-13z", R, width=.5)
    return out + path("M-10 -4C-14 -10 -20 -18 -16 -21C-10 -24 -8 -14 -14 -15C-20 -16 -10 -28 -6 -18C-4 -14 -8 -10 -10 -4", line=R, width=1.200)


T["180412"] = lambda: arms("b", G, 3, "SANTIAGO DE PIÃES", (pilgrim_staff_across(), 49, 49, None, 86), (blue_saw_red_grips(), 74, 14, None, 40), tide(89, [B, S, B], 2.600, 3))


def staff_white_leaves():
    """A gold staff with knots and two pairs of white leaves. 24 wide, 78 high."""
    out = path("M-2.300 39L-3 10L-2 -8L-3 -38H2.300L3 -12L5 -15L6 -13L2.800 -8L2.300 12L3 39z", G, width=.6) + strokes([(-.5, -34), (0, -20), (-.5, -4)], [(0, 6), (.5, 18), (0, 34)], width=.45)
    return out + "".join(d.leaf(x, y, a, 10, 5, S, .5) for x, y, a in ((-2, -10, 200), (-2, -6, 160), (3, -10, -25), (3, -4, 20)))


def walnut_bough():
    """A gold walnut twig with white nuts. 26 wide, 78 high."""
    out = tube([(2, 39), (-2, 16), (2, -8), (0, -36)], [2.500, 2.200, 1.800, 1], G, .4)[0] + "".join(d.leaf(x, y, a, 13, 7.500, G, .5) for x, y, a in ((0, 26, 200), (0, 22, -20), (-1, 10, 215), (0, 2, -30), (2, -8, 200), (1, -18, -25), (1, -24, 205), (0, -34, -70)))
    return out + "".join(circle(x, y, 3.900, S) + f'<circle cx="{x}" cy="{y}" r="3.900" fill="none" stroke="{K}" stroke-width=".55"/>' + path(f"M{x} {y - 3.900}V{y + 3.900}M{x - 2} {y - 2.500}C{x - 1} {y} {x - 1} {y} {x - 2} {y + 2.500}M{x + 2} {y - 2.500}C{x + 1} {y} {x + 1} {y} {x + 2} {y + 2.500}", width=.4) for x, y in ((8, 12), (-7, 1), (8, -11), (-6, -15), (7, -29)))


T["180413"] = lambda: arms("w", V, 3, "S. CRISTÓVÃO DE NOGUEIRA", (staff_white_leaves(), 16, 52, 78), (walnut_bough(), 84, 52, 78), *((M(silver_bream()), 50, y, None, 38) for y in (22, 54, 86)))


def silver_bream():
    """A white fish with a high back fin, red eye. 40 wide, 18 high. It looks to the right."""
    out = path("M-6 -6C-3 -10 4 -10 8 -6z", S, width=.5) + piece(S, [(19, 0), (12, -8), (0, -7)], [(0, -7), (-9, -4), (-14, -1.500)], [(-14, -1.500), (-17, -5), (-20, -7)], [(-20, -7), (-18, 0), (-20, 7)], [(-20, 7), (-17, 4), (-14, 1)], [(-14, 1), (-8, 5), (0, 6.500)], [(0, 6.500), (12, 7), (19, 0)], width=.65)
    return out + path("M2 6L-1 9.500L-4 6z", S, width=.5) + circle(14, -1.800, 1.300, R) + strokes([(10, -6), (7.500, 0), (10, 5)], [(6, 0), (-4, -1), (-13, 0)], [(3, 1), (0, 3), (-2, 1)], width=.5)


def heart_two_arrows():
    """A gold heart with red and gold flames, two white arrows crossed through it, points down. 40 wide, 42 high."""
    arrow = path("M-.8 -22H.8V17H-.8z", S, width=.45) + path("M-3 16L0 23L3 16L0 17.500zM-.8 -14L-3.500 -17V-24L0 -21L3.500 -24V-17L.8 -14z", S, width=.5)
    return turned(arrow, 45) + turned(arrow, -45) + group(tall_flames(R, G), 0, -13, .42) + path("M0 13C-8 7 -13 1 -11 -5C-9 -10 -3 -10 0 -5C3 -10 9 -10 11 -5C13 1 8 7 0 13z", G, width=.7)


T["180415"] = lambda: arms("y", V, 3, "TAROUQUELA", (heart_two_arrows(), 50, 24, 44), *((white_leaf_cob(), x, y, 27) for x, y in ((19, 21), (81, 21), (50, 60), (19, 85), (81, 85))), (recoloured(big_lyre(), S, G), 50, 95, 30), folds="looped")


def black_cow_with_bell():
    """A black cow with a gold collar and bell. 72 wide, 46 high. It looks to the left."""
    return c.beast(K, "cow", K) + group(path("M-20 -9L-15.500 -11L-13.500 2L-17.500 3z", G, width=.45) + path("M-17.500 3C-19.500 6 -19 8 -15.500 7.500C-13 7 -13.500 5 -15.500 2.500z", G, width=.45), -2, -16, .7)


def two_rye_bow():
    """Two green ears of rye crossed, tied with a red bow. 34 wide, 34 high."""
    rye = path("M0 18V0", line=V, width=1.300) + group(c.ear(V, stalk=2, beard=5, n=6), 0, -6, 1.250)
    band = piece(R, [(1, 9), (7, 4), (11, 9)], [(11, 9), (14, 12), (17, 7)], [(17, 7), (16, 13), (17, 16)], [(17, 16), (11, 16), (9, 11)], [(9, 11), (6, 8), (1, 12)], width=.45)
    return turned(rye, -28, -4, -2) + turned(rye, 28, 4, -2) + band + M(band)


T["180416"] = lambda: arms("g", S, 3, "TENDAIS", *pair(two_rye_bow(), 24, 18, 31), (cob(G), 50, 18, 30), (black_cow_with_bell(), 50, 65, None, 60), tide(90, [B, S, B], 2.600, 3))


def anchored_mill_iron():
    """A white mill iron: a cross whose ends part in two curls, a square hole. 90 wide."""
    arm = "L-3.500 -9L-3 -30C-3.500 -38 -8 -42 -13 -44C-8 -47 -2 -46 0 -41C2 -46 8 -47 13 -44C8 -42 3.500 -38 3 -30L3.500 -9"
    import re as re_
    nums = [tuple(map(float, q)) for q in re_.findall(r"(-?[\d.]+) (-?[\d.]+)", arm)]
    kinds = "LLCLL"
    out, first = "", True
    for a in (0, 90, 180, 270):
        p = [(x * cos_(a) - y * sin_(a), x * sin_(a) + y * cos_(a)) for x, y in nums]
        f = lambda i, j: " ".join(f"{x:.1f} {y:.1f}" for x, y in p[i:j])
        out += ("M" if first else "L") + f(0, 1) + "L" + f(1, 2) + "C" + f(2, 5) + "C" + f(5, 8) + "C" + f(8, 11) + "C" + f(11, 14) + "L" + f(14, 15)
        first = False
    return path(out + "z", S, width=.75) + rect(-7, -7, 14, 14, S, .7) + rect(-3.800, -3.800, 7.600, 7.600, V, .6)


T["180417"] = lambda: arms("y", V, 3, "TRAVANCA - CINFÃES", (anchored_mill_iron(), 50, 47, 84), *((c.star(7, G), x, y, 25) for x, y in ((19, 18), (81, 18), (19, 76), (81, 76))), tide(94, [S, B, S], 2.200, 4))


# Carregal do Sal
from figures import coronet

def gold_cobs():
    """Three gold cobs with their gold leaves, fanned. 50 wide, 40 high."""
    return "".join(turned(cob(G, G), a, a * .5, abs(a) * .1) for a in (-26, 26, 0))


def balance_on_flaming_sword():
    """A gold balance that hangs from a sword with a waved silver blade and a gold hilt, point down. 60 wide, 60 high."""
    blade = "M-2 -14C1 -8 -5 -3 -2 3C1 9 -5 14 -2 20L0 30L2 20C-1 14 5 9 2 3C-1 -3 5 -8 2 -14z"
    out = path(blade, S, width=.55) + path("M-9 -17.500C-4 -15 4 -15 9 -17.500V-13.500C4 -12 -4 -12 -9 -13.500zM-1.600 -26H1.600V-17H-1.600z", G, width=.45) + circle(0, -28.500, 2.800, G, .45)
    return group(scales(G), 0, -8, 1.300) + out


T["180208"] = lambda: arms("y", R, 3, "PARADA - CARREGAL DO SAL", (balance_on_flaming_sword(), 50, 53, 62), (c.bunch(P), 20, 20, 30), (gold_cobs(), 80, 21, 31), tide(88, [S, B, S, B, S], 2.600, 3))
T["180206"] = lambda: arms("Q yp", P, 4, "OLIVEIRA DO CONDE", (coronet(G), 50, 21, 27), (leafy_tree(S, stem=S, fruit=K, w=72, high=68, leaves=130, seed=4, long=9, thick=6), 50, 71, 74))


# Lamego
def fountain_in_a_bowl():
    """A silver cup on a foot, water that rises and falls in many threads. 40 wide, 40 high."""
    jets = "".join(f"M0 -3V-12C0 -22 {x} -22 {x} -6" for x in (-15, -9, -4, 4, 9, 15))
    return path(jets, line=S, width=.9) + path("M-16 -2H16C15 8 8 12 3 12V15L8 17V20H-8V17L-3 15V12C-8 12 -15 8 -16 -2z", S, width=.65) + path("M-15.500 1.500H15.500", width=.45)


def green_cruet():
    """An oil can: a round belly, a long spout to the left, a handle to the right. 40 wide, 36 high."""
    out = path("M7 -6C19 -8 19 12 7 11", line=V, width=3) + path("M-5 -2L-19 -14L-17 -16L-3 -8z", V, width=.6)
    out += path("M-5 -14H5L4 -6C14 -2 14 16 6 17H-6C-14 16 -14 -2 -4 -6z", V, width=.7) + path("M-6 -17H6V-14H-6z", V, width=.5)
    return out + path("M-10 5C-3 7 3 7 10 5", width=.5)


T["180505"] = lambda: arms("y", K, 3, "VILA DE CAMBRES", (turned(crescent(G), 90), 17, 16, 20), (c.star(5, G), 83, 16, 20), (fountain_in_a_bowl(), 50, 36, 40), d.waves(0, 58, 100, 12, 3, [S, B, S], 3), (c.bunch(G, G), 50, 89, 32))
T["180517"] = lambda: arms("y", K, 3, "PENUDE", (leafy_tree(S, stem=G, w=72, high=70, leaves=130, seed=7, long=9, thick=7), 50, 47, 74), tide(89, [S, B, S], 2.600, 3))
T["180520"] = lambda: arms("Q py", G, 4, "SANDE - LAMEGO", (scallop(P, S), 28, 32, 34), (recoloured(chalice_white(), S, R), 72, 32, 38), (green_cruet(), 50, 68, 38), tide(88, [B, S, B, S, B], 2.400, 3))


# Mangualde and Nelas
def rye_and_maize():
    """Six green ears of rye and two gold cobs with green leaves, in one bunch tied below. 60 wide, 54 high."""
    out = "".join(turned(c.ear(V, stalk=24, beard=5, n=8), a, 0, 16) for a in (-48, -32, -16, 16, 32, 48))
    out += "".join(turned(group(cob(G, V), 0, -13), a, 0, 16) for a in (-7, 7))
    return out + path("M0 16L-8 27M0 16L-3 29M0 16L3 29M0 16L8 27", line=V, width=1.800) + path("M-4 14H4V18H-4z", V, width=.5)


def pillory_in_silver():
    """A silver pillar with a pointed head on three steps. 34 wide, 88 high."""
    out = path("M-17 44V39H17V44zM-13 39V35H13V39zM-9 35V31H9V35z", S, width=.65) + path("M-3 31L-2.400 -24H2.400L3 31z", S, width=.7)
    return out + path("M-5 -24H5V-27H-5zM-3 -27L-4 -31H4L3 -27zM-6 -31H6V-33.500H-6zM-2.500 -33.500L0 -45L2.500 -33.500z", S, width=.55)


def gold_horse_up():
    """The rearing horse in gold with black lines."""
    return black_horse().replace(f'fill="{S}" stroke="{S}"', f'fill="{G}" stroke="{K}"').replace(f'"{K}"', '"#k"').replace(f'"{S}"', f'"{K}"').replace('"#k"', f'"{G}"')


T["180606"] = lambda: arms("b", G, 3, "ESPINHO - MANGUALDE", *((c.star(5, B), x, y, 15) for x in (27, 50, 73) for y in (13, 29)), (rye_and_maize(), 50, 61, 52), (c.bunch(S, V), 50, 99, 24))
T["180901"] = lambda: arms("Q yr", R, 4, "VILA DE CANAS DE SENHORIM", (pillory_in_silver(), 50, 53, 88), (M(gold_horse_up()), 22, 55, 64), (gold_horse_up(), 78, 55, 64))
