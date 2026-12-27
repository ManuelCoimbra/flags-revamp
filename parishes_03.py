"""Flags of the parishes of the district of Braga, drawn from their descriptions in the Diário da República. See parishes.py."""
from parishes_13 import *

T = {}


def cock(fill=R):
    """A cock of one colour, beak and legs too, that looks to the left. 46 wide, 54 high."""
    out = recoloured(black_cock(), K, fill)
    return out.replace(f'stroke="{K}" stroke-width="1.9"', f'stroke="{fill}" stroke-width="1.9"').replace(f'stroke="{S}"', f'stroke="{K}"')


T["030102"] = lambda: arms("r", G, 3, "BARREIROS - AMARES", (cock(R), 50, 26, 42), *pair(bunch(P, V), 26, 68, 33), tide(93, [B, S, B], 2.400, 3))


def red_rowing_boat():
    """A red boat with benches, gold lines, its high bow at the left. 84 wide, 30 high."""
    out = piece(R, [(-40, -16), (-20, -8), (4, -5), (24, -8), (40, -14)], [(40, -14), (36, -1), (30, 9)], [(30, 9), (4, 13), (-22, 11)], [(-22, 11), (-34, 0), (-40, -16)], width=.7)
    out += piece(R, [(-40, -16), (-16, -15), (12, -13), (40, -14)], [(40, -14), (24, -6), (2, -3), (-20, -6), (-40, -16)], width=.6)
    return out + "".join(path(p, G, width=.4) for p in ("M-24 -14L-18 -6.500L-14 -5.800L-20 -14.500z", "M-4 -13.500L0 -4.200L5 -4.200L1 -13.200z", "M18 -13L20 -5.500L24 -6.500L22 -13z")) + strokes([(-35, -5), (-14, 3), (8, 4), (36, -4)], [(-29, 3), (-8, 8), (12, 8), (32, 4)], line=G, width=.9)


T["030104"] = lambda: arms("r", S, 3, "BICO - AMARES", (M(figures.raven()), 48, 21, 36), (red_rowing_boat(), 50, 65, None, 80), tide(75, [B, S, B, S, B], 2.600, 4))


def slabs(y0=48, y1=71):
    """Uneven red stones from side to side."""
    out, r = rect(-2, y0, 104, y1 - y0, R, .7), random.Random(5)
    rows = [y0, y0 + 8, y0 + 15, y1]
    way = ""
    for a, b in zip(rows, rows[1:]):
        x = -2 + r.uniform(0, 8)
        while x < 102:
            way += f"M{x:.1f} {a + r.uniform(-1, 1):.1f}L{x + r.uniform(-2, 2):.1f} {b + r.uniform(-1, 1):.1f}"
            x += r.uniform(9, 19)
        if b != y1:
            way += f"M-2 {b}" + "".join(f"L{i} {b + r.uniform(-1.6, 1.6):.1f}" for i in range(6, 104, 8))
    return out + path(way, width=1.200)


def small_maize():
    """A maize plant with tassel and one white cob. 26 wide, 50 high."""
    out = tube([(0, 25), (0, 5), (0, -14)], [2.400, 2.200, 1.400], V, .5)[0] + "".join(turned(path("M0 0L-.7 -6L0 -11L.7 -6z", V, width=.45), a, 0, -13) for a in (-60, -30, 0, 30, 60))
    for s, y in ((-1, 14), (1, 11), (-1, 3), (1, 0), (-1, -7), (1, -10)):
        out += piece(V, [(0, y), (s * 6, y - 8), (s * 11, y - 7), (s * 13, y + 5)], [(s * 13, y + 5), (s * 8, y - 2), (s * 4, y), (0, y + 4)], width=.5)
    return out + f'<g transform="translate(5 4) rotate(28) scale(.5)">{cob(S, V)}</g>'


def three_low_mounds(top=77):
    out = "".join(path(f"M{x - 26} 126C{x - 20} {top + 16} {x - 12} {top + 9} {x} {top + 9}C{x + 12} {top + 9} {x + 20} {top + 16} {x + 26} 126z", V, width=.7) for x in (20, 80))
    return out + path(f"M24 126C28 {top + 18} 38 {top} 50 {top}C62 {top} 72 {top + 18} 76 126z", V, width=0) + path(f"M31.500 {top + 13}C37 {top + 4} 43 {top} 50 {top}C57 {top} 63 {top + 4} 68.500 {top + 13}", width=.7)


T["030105"] = lambda: arms("r", G, 3, "CAIRES", *((small_maize(), x, 25, 40) for x in (17, 50, 83)), slabs(), three_low_mounds(), folds="looped")


def square_tower(fill=S, hole=R, light=K, w=30, h=58):
    """A square tower with thin battlements, a slit and a round door. 30 wide."""
    a = w / 2
    top = "".join(f"L{-a + w * i / 9:.2f} {-h - (4 if i % 2 == 0 else 0)}L{-a + w * (i + 1) / 9:.2f} {-h - (4 if i % 2 == 0 else 0)}" for i in range(9))
    out = path(f"M{-a} 0{top}L{a} 0z", fill, width=.7) + path("".join(f"M{-a} {-y}H{a}" for y in range(4, h, 4)) + "".join(f"M{x:.1f} {-y}v-4" for i, y in enumerate(range(0, h - 3, 4)) for x in [-a + 4 + (i % 2) * 4 + 8 * j for j in range(int(w / 8) + 1)] if x < a - 1), line=light, width=.45)
    return out + rect(-1.200, -h + 8, 2.400, 11, hole, .45) + path("M-4 -5V-15C-4 -21 4 -21 4 -15V-5z", hole, width=.55)


T["030107"] = lambda: arms("y", V, 3, "CARRAZEDO - AMARES", (mitre(G, R), 50, 25, 40), *pair(bunch(S, G), 19, 22, 30), (square_tower(), 50, 80, 58))


def orange_twig():
    """Three red oranges on a green twig. 42 wide, 40 high."""
    out = path("M2 -20C4 -8 0 -2 -2 6M2 -10C-6 -6 -12 -4 -14 0M1 -6C8 -4 12 2 13 6", line=V, width=1.800)
    out += "".join(d.leaf(x, y, a, 12, 6, V, .5) for x, y, a in ((2, -18, -20), (2, -18, 200), (-6, -6, 170), (4, -6, -10), (0, 0, 40), (-2, 2, 130), (8, -2, 0), (-10, -3, -130)))
    return out + "".join(circle(x, y, 7, R) + f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{K}" stroke-width=".5"/>' + circle(x + 1, y + 4, .8, K) + "".join(circle(x + a, y + b, .5, G) for a, b in ((-3, -2), (0, -4), (3, -2), (-3, 2), (3.500, 2), (0, 0))) for x, y in ((-14, 4), (-2, 13), (13, 9)))


T["030108"] = lambda: arms("b", S, 3, "DORNELAS - AMARES", *(falling_bar(9 * i - 9, 9, S if i % 2 else B) for i in range(3)), (square_tower(R, G, G, 28, 48), 77, 30, 45), (orange_twig(), 27, 80, 40))


def boat_with_cross():
    """A gold boat; a gold cross with buds stands in it, three bows of flowers on its side. 90 wide, 92 high."""
    bud = lambda: path("M-2.200 0V-22H2.200V0z", G, width=.5) + path("M-2.200 -20C-6 -20 -6 -25 -2.500 -25C-4 -29 0 -32 0 -32C0 -32 4 -29 2.500 -25C6 -25 6 -20 2.200 -20z", G, width=.55)
    cross = path("M-2.400 34V-20H2.400V34z", G, width=.55) + "".join(turned(group(bud(), 0, 0, .72), a, 0, -22) for a in (-90, 0, 90)) + path("M0 -27L5 -22L0 -17L-5 -22z", G, width=.5)
    hull = piece(G, [(-45, 12), (-24, 20), (0, 23), (24, 21), (45, 16)], [(45, 16), (40, 26), (30, 36)], [(30, 36), (4, 39), (-22, 35)], [(-22, 35), (-36, 26), (-45, 12)], width=.7) + strokes([(-38, 22), (-10, 31), (14, 32), (40, 25)], width=.6)
    bows = ""
    for x, y in ((-24, 19), (0, 22), (24, 20)):
        for i in range(9):
            a = math.pi * i / 8
            bows += circle(x + 10 * math.cos(a), y + 5 - 7 * math.sin(a), 2.300, S if i % 2 == 0 else G) + f'<circle cx="{x + 10 * math.cos(a):.1f}" cy="{y + 5 - 7 * math.sin(a):.1f}" r="2.300" fill="none" stroke="{K}" stroke-width=".45"/>' + circle(x + 10 * math.cos(a), y + 5 - 7 * math.sin(a), .7, G if i % 2 == 0 else S)
    return cross + hull + bows


T["030111"] = lambda: arms("w", V, 3, "FISCAL", (boat_with_cross(), 50, 47, None, 88), tide(83, [S, B, S, B, S], 2.600, 3), folds="looped")


def orange_spray():
    """A long orange twig that bends to the upper left, with side shoots and red fruit. 40 wide, 84 high."""
    out, leaves = "", ""
    for pts, w in (([(18, 42), (6, 24), (-6, 2), (-14, -20), (-17, -40)], [3, 2.600, 2.200, 1.700, 1]), ([(2, 17), (6, 0), (8, -18), (6, -34)], [2, 1.700, 1.400, .9]), ([(10, 30), (18, 18), (21, 2)], [1.800, 1.500, .9]), ([(-2, 10), (-14, 8), (-22, 0)], [1.800, 1.400, .9])):
        out += tube(pts, w, V, .45)[0]
        way = figures.soft(pts, 6)
        for i in range(3, len(way), 3):
            (x0, y0), (x, y) = way[i - 1], way[i]
            a = math.degrees(math.atan2(y - y0, x - x0))
            leaves += d.leaf(x, y, a - 52, 8.500, 4, V, .45) + d.leaf(x, y, a + 52, 8.500, 4, V, .45)
        leaves += d.leaf(*way[-1], a, 8, 4, V, .45)
    return out + leaves + "".join(circle(x, y, 4, R) + f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((-20, 12), (-8, -14), (-3, -30), (15, -8), (-22, -26), (14, 8), (-2, 24), (0, -4)))


T["030112"] = lambda: arms("g", S, 3, "GOÃES - AMARES", (rose(R, G, V), 50, 17, 28), *pair(orange_spray(), 27, 60, 86), path("M44 97L56 103M56 97L44 103M44 99C32 92 28 104 16 98M56 99C68 92 72 104 84 98", line=R, width=2.600))


def black_bridge_of_lago():
    """A black bridge with a railing, three low arches between pillars. From side to side."""
    out = rect(-2, 63, 104, 8, K, .4) + path("".join(f"M{x} 65V69" for x in range(1, 100, 4)), line=S, width=1)
    out += path("M-2 71H102V75H-2z", K, S, .4)
    for x in (3, 34.500, 65.500, 97):
        out += path(f"M{x - 5} 75H{x + 5}L{x + 4} 79V104H{x - 4}V79z", K, S, .4)
    for x in (18.750, 50, 81.250):
        out += path(f"M{x - 15.7} 75H{x + 15.7}V92H{x + 12}C{x + 12} 77 {x - 12} 77 {x - 12} 92H{x - 15.7}z", K, width=.3)
    return out


T["030113"] = lambda: arms("r", S, 3, "LAGO - AMARES", (bunch(P, V), 50, 22, 35), *pair(lis(R), 17, 23, 35), group(black_bridge_of_lago(), 0, -11), tide(86, [B, S, B, S, B], 2.200, 4), folds="looped")


def lion_with_staff():
    """The red lion holds the staff of an abbot before him. 60 wide."""
    return group(c.lion(R, R), 6, 0) + group(crosier(R), -19, 26, .72)


def black_distaff():
    """Black with white threads, a spindle at its side. 18 wide, 60 high."""
    out = path("M-1.300 30V-26H1.300V30z", K, S, .35) + path("M-2 -26C-7 -20 -8 -12 -5 -4H5C8 -12 7 -20 2 -26z", K, S, .5) + path("M-6 -20L6 -17M-7 -16L7 -12M-7 -11L6.500 -7M-5 -23L5 -21.500", line=S, width=.8) + "".join(rect(-2.200, y, 4.400, 2, K, 0) for y in (2, 10, 18, 26))
    return out + path("M9 -16V6M7.500 -8H10.500", line=K, width=1.500)


def blue_hoe():
    """An upright hoe, its blade at the left. 18 wide, 60 high."""
    return path("M3 -30H6L7 30H3.500z", B, S, .4) + path("M5 -26C-2 -28 -8 -22 -12 -16L-8 -10C-4 -14 0 -16 5 -17z", B, S, .5)


T["030118"] = lambda: arms("r", G, 3, "RENDUFE - AMARES", (lion_with_staff(), 48, 34, 54), (black_distaff(), 17, 61, 52), (blue_hoe(), 83, 62, 48), tide(93, [B, S, B], 2.400, 3))


def lis_in_glory():
    """A white lily on a gold disc with many flames. 58 wide."""
    rays = "".join(turned(path("M-2.800 -22L-3.500 -24C-1 -25 0 -27 1.800 -29.500C1.800 -27 2 -25 2.800 -22z", G, width=.45), a) for a in range(0, 360, 12))
    return rays + circle(0, 0, 23.500, G) + group(lis(S), 0, 0, 1.250)


T["030119"] = lambda: arms("y", B, 3, "BOURO - SANTA MARIA", (lis_in_glory(), 50, 42, 68), tide(82, [S, B, S, B, S], 2.600, 4))


def red_cauldron():
    """A red kettle with a foot; a white sprinkler stands in front of it. 34 wide, 42 high."""
    out = path("M-14 -14H14V-10H-14zM-12 -10C-17 -2 -15 8 -5 12L-8 18H8L5 12C15 8 17 -2 12 -10z", R, width=.65) + path("M-13 -7C-19 -4 -17 4 -12 3M13 -7C19 -4 17 4 12 3", line=K, width=2.800) + path("M-13 -7C-19 -4 -17 4 -12 3M13 -7C19 -4 17 4 12 3", line=R, width=1.800)
    return out + path("M-1.300 -23H1.300V2H-1.300z", S, width=.5) + circle(0, 7, 4.500, S) + f'<circle cx="0" cy="7" r="4.500" fill="none" stroke="{K}" stroke-width=".55"/>' + "".join(circle(x, y, .7, K) for x, y in ((-2, 6), (0, 9), (2, 6), (0, 4.500))) + rect(-2.500, 0, 5, 2, S, .45)


def pine_with_red_cones():
    """A green pine twig, two red cones. 40 wide, 46 high."""
    out = path("M0 23V-12M0 4L-9 -6M0 4L9 -6", line=V, width=2)
    for x, y, a in ((0, -12, 0), (-9, -6, -50), (9, -6, 50), (0, 10, 180), (-1, 8, -100), (1, 8, 100)):
        out += "".join(turned(path("M-.8 0L0 -11L.8 0z", V, width=.35), a + b, x, y) for b in (-40, -20, 0, 20, 40))
    return out + "".join(piece(R, [(x - 1, y - 5), (x - 4.500, y), (x, y + 5)], [(x, y + 5), (x + 4.500, y), (x - 1, y - 5)], width=.5) + path(f"M{x - 3} {y - 2}L{x + 2} {y + 3}M{x - 1} {y - 4}L{x + 3} {y}M{x + 3} {y - 2}L{x - 2} {y + 3}M{x + 1} {y - 4}L{x - 3} {y}", width=.4) for x, y in ((-6, 1), (6, 1)))


def rocky_hill():
    """A black peak with white edges that rises from the foot."""
    out = piece(K, [(8, 126), (14, 102), (30, 92)], [(30, 92), (38, 80), (50, 72)], [(50, 72), (60, 78), (66, 90)], [(66, 90), (82, 98), (92, 126)], [(92, 126), (8, 126)], width=.5)
    return out + "".join(path(p, S, width=.3) for p in ("M50 72L44 90L50 100L52 88zM36 84L26 102L30 108L38 92zM62 82L60 98L70 112L68 96zM22 98L14 112L20 114L26 104zM76 96L74 108L84 114L82 102zM42 96L36 110L42 120L48 108zM58 102L54 114L60 122L64 112z",))


T["030120"] = lambda: arms("Q ry", G, 4, "BOURO - SANTA MARTA", (red_cauldron(), 50, 25, 40), *pair(pine_with_red_cones(), 21, 58, 44), rocky_hill())


def three_flat_ears():
    """Three short gold ears that cross. 36 wide, 34 high."""
    return "".join(turned(c.ear(G, stalk=12, beard=5, n=7), a, 0, 12) for a in (-42, 42, 0))


T["030201"] = lambda: arms("y", R, 3, "ABADE DE NEIVA", (mitre(G, G), 50, 57, 66), (three_flat_ears(), 21, 23, 28), (f'<g transform="rotate(200)">{shears()}</g>', 81, 22, 31), folds="looped")


def white_flax_bloom():
    return recoloured(flax_bloom(), B, "#x").replace(f'fill="{S}"', f'fill="{B}"').replace(f'stroke="{S}"', f'stroke="{B}"').replace("#x", S)


T["030203"] = lambda: arms("y", V, 3, "ADÃES", (crossed_keys(G, S, None, 48), 50, 27, 42), path("M44 27L56 35M56 27L44 35M45 30C30 22 28 40 14 34L18 42M55 30C70 22 72 40 86 34L82 42", line=K, width=2.900) + path("M44 27L56 35M56 27L44 35M45 30C30 22 28 40 14 34L18 42M55 30C70 22 72 40 86 34L82 42", line=G, width=1.900), (white_flax_bloom(), 50, 80, 40), folds="looped")


def staff_with_shell():
    """The white staff of a pilgrim, its crook to the right, a gold shell on it. 14 wide, 78 high."""
    out = path("M0 39V-26C0 -40 13 -39 12 -30", line=K, width=3.400) + path("M0 39V-26C0 -40 13 -39 12 -30", line=S, width=2.300)
    return out + group(shell(G), 0, -18, .5)


def small_fortress(fill=G):
    """A wall with a tower in its middle and a round gate. 64 wide, 32 high."""
    out = path("M-32 14V-3H-28V0H-24V-3H-20V0H-16V-3H-12V0H12V-3H16V0H20V-3H24V0H28V-3H32V14z", fill, width=.6) + path("M-10 14V-14H-7V-11H-3V-15H3V-11H7V-14H10V14z", fill, width=.6)
    out += path("M-32 5H32M-32 9.500H32M-10 -6H10M-10 -1H10" + "".join(f"M{x} {y}v4.500" for i, y in enumerate((.5, 5, 9.5)) for x in range(-28 + i % 2 * 4, 32, 8)), width=.45)
    return out + path("M-4 14V7C-4 1 4 1 4 7V14z", fill, width=.6) + path("M-2.200 14V8C-2.200 4 2.200 4 2.200 8V14z", K, width=.3)


def three_corded_cobs():
    """Three gold cobs, white leaves, tied with a gold cord. 56 wide, 42 high."""
    out = "".join(turned(group(cob(G, S), 0, -16, .8), a, 0, 12) for a in (-38, 38, 0))
    cord = "M0 12C-10 6 -12 18 -22 12C-26 9 -29 12 -26 15M0 12C10 6 12 18 22 12C26 9 29 12 26 15M-5 9L5 15M5 9L-5 15"
    return out + path(cord, line=K, width=2.600) + path(cord, line=G, width=1.700)


T["030205"] = lambda: arms("w", V, 3, "AIRÓ - BARCELOS", *pair(M(staff_with_shell()), 12, 44, 76), (three_corded_cobs(), 50, 28, None, 54), path("M-4 126V92C14 82 30 80 50 80C70 80 86 82 104 92V126z", S, width=.7) + strokes([(28, 88), (40, 90), (54, 88)], [(60, 93), (72, 96), (80, 95)], [(34, 98), (46, 100), (56, 99)], [(56, 106), (66, 109), (74, 108)], width=.8), (small_fortress(), 50, 67, None, 62), folds="looped")


def bailer():
    """A gold scoop to empty a boat. 38 wide, 20 high."""
    return path("M-19 -9L-15 9C-8 10 -2 10 4 8L8 -8C0 -6 -10 -7 -19 -9z", G, width=.65) + path("M8 -8L4 8C8 7 9 4 10 1L19 -2V-5L11 -5z", G, width=.6) + path("M-13 -4C-8 -3 -3 -3 2 -4M-12 1L0 1", width=.5) + path("M-19 -9C-10 -11 0 -10 8 -8C0 -6 -10 -7 -19 -9z", G, width=.55)


def long_oar():
    """A white oar with a flat blade. 14 wide, 96 high."""
    return path("M-1.900 48L-1.400 -14C-5 -22 -6.500 -30 -6 -44C-2 -47 2 -47 6 -44C6.500 -30 5 -22 1.400 -14L1.900 48z", S, width=.65) + path("M0 -42V-18M-3 -40V-24M3 -40V-24", width=.5) + path("M-5.500 22C-7.500 27 -7.500 33 -5 36L-1.700 34V24z", S, width=.55) + circle(-3.800, 30, .9, R)


T["030206"] = lambda: arms("y", R, 3, "ALDREU", (shell(G), 50, 20, 28), (turned(M(long_oar()), 42) + turned(long_oar(), -42), 50, 48, None, 90), (bailer(), 53, 101, None, 40), folds="looped")


def lying_grill():
    """A gold grid with its handle to the right. 82 wide, 34 high."""
    rods = "".join(f"M-41 {y}H{5}" for y in (-13, -4.5, 4.5, 13)) + "".join(f"M{x} -17V17" for x in (-37, -29, -21, -13, -5, 3)) + "M3 0H33"
    out = path(rods, line=K, width=3.200) + path(rods, line=G, width=2)
    return out + "".join(f'<circle cx="37" cy="0" r="3.500" fill="none" stroke="{s}" stroke-width="{w}"/>' for s, w in ((K, 3.200), (G, 2.100)))


T["030208"] = lambda: arms("y", B, 3, "ALVELOS - BARCELOS", (lying_grill(), 50, 23, None, 80), (recoloured(half_mill_wheel(), G, S).replace(f'stroke="{G}"', f'stroke="{S}"'), 50, 76, None, 56), tide(89, [S, B, S], 2.600, 4), folds="looped")
T["030291"] = lambda: arms("r", S, 3, "UNIÃO DAS FREGUESIAS DE ALVITO\n=(SÃO PEDRO E SÃO MARTINHO) E COUTO", (cross_of_christ(), 50, 21, 29), *pair(bunch(P, V), 19, 53, 31), mound(66, 96), tide(88, [B, S, B, S], 2.200, 4))


def round_arch():
    """A free-standing arch of gold stone. 50 wide, 60 high."""
    out = "".join(path(f"M{s * 13} 30V-6H{s * 23}V30z", G, width=.65) + path("".join(f"M{s * 13} {y}H{s * 23}" for y in range(0, 30, 6)) + "".join(f"M{s * (16 if i % 2 else 20)} {y}V{y + 6}" for i, y in enumerate(range(-6, 28, 6))), width=.5) + path(f"M{s * 12} 26H{s * 25}V30H{s * 12}zM{s * 12} -9H{s * 24}V-5H{s * 12}z", G, width=.55) for s in (-1, 1))
    out += path("M-23 -9A23 23 0 0 1 23 -9H13A13 13 0 0 0 -13 -9z", G, width=.65)
    return out + path("".join(f"M{13 * math.cos(math.radians(a)):.1f} {-9 - 13 * math.sin(math.radians(a)):.1f}L{23 * math.cos(math.radians(a)):.1f} {-9 - 23 * math.sin(math.radians(a)):.1f}" for a in range(15, 180, 15)), width=.5)


T["030209"] = lambda: arms("y", B, 3, "ARCOZELO - BARCELOS", (cross_of_malta(S), 24, 23, 34), (trident(S), 80, 26, 38), (round_arch(), 50, 74, 64))
T["030210"] = lambda: arms("b", G, 3, "AREIAS - BARCELOS", (M(jug(R)), 23, 22, 33), (jug(R), 77, 22, 33), (M(figures.raven()), 50, 69, 52), tide(97, [B], 3, 3))
T["030212"] = lambda: arms("g", G, 3, "BALUGÃES", (mitre(R, S) + path("M-1.200 -19H1.200V-9H7V-6.600H1.200V6H-1.200V-6.600H-7V-9H-1.200z", S, width=.4), 50, 27, 42), (stone_bridge([(-20, 12, 15), (20, 12, 15)], 26, 7, V, S, 5), 50, 83, None, 104), tide(96, [B, S, B], 2.200, 4))


def oak_with_gold_nut():
    """Two green leaves and an upright gold acorn. 24 wide, 28 high."""
    return "".join(oak_leaf(0, 4, a, 1, V) for a in (-62, 62, -125, 125)) + path("M0 14V-2", line=V, width=1.500) + turned(path("M-3.500 0C-3.500 6 -1 8 0 9.500C1 8 3.500 6 3.500 0z", G, width=.45) + path("M-4 .5C-3.500 -3 3.500 -3 4 .5z", V, width=.45), 180, 0, -2)


T["030213"] = lambda: arms("g", S, 3, "BARCELINHOS", *pair(oak_with_gold_nut(), 18, 34, 27), (path("M-20 -18H-14L20 18H14z", B, width=.5) + path("M20 -18H14L-20 18H-14z", B, width=.5) + path("M-16.500 -17.700H-14.300L19.500 17.700H17z", B, width=0), 50, 31, 37), (stone_bridge([(-29, 8.500, 21), (0, 8.500, 21), (29, 8.500, 21)], 30, 0, R, G, 4), 50, 81, None, 104), tide(95, [B, S, B], 2.200, 4))


def lamb_with_banner_halo():
    """A white lamb with a gold halo, one foot raised. 36 wide, 32 high."""
    out = path("M-7 4L-10 14M-3 5L-3 16M8 5L8 16M12 4L14 16", line=K, width=3.200) + path("M-7 4L-14 9L-13 13M-3 5L-3 16M8 5L8 16M12 4L14 16", line=S, width=2.200)
    out += piece(S, [(-9, -4), (-2, -6), (8, -6), (15, -2)], [(15, -2), (16, 3), (11, 7)], [(11, 7), (0, 7), (-8, 6)], [(-8, 6), (-11, 1), (-9, -4)], width=.6) + piece(S, [(-8, 2), (-11, -6), (-12, -12)], [(-12, -12), (-17, -9), (-19, -11)], [(-19, -11), (-16, -16), (-10, -17), (-5, -10), (-4, 0)], [(-4, 0), (-8, 2)], width=.6)
    out += piece(S, [(-10, -15), (-5, -15), (-4, -11)], [(-4, -11), (-8, -12), (-10, -15)], width=.45) + f'<ellipse cx="-12" cy="-20" rx="6" ry="2" fill="none" stroke="{K}" stroke-width="2"/><ellipse cx="-12" cy="-20" rx="6" ry="2" fill="none" stroke="{G}" stroke-width="1.200"/>' + path("M15 -1C19 0 19 6 17 9", line=S, width=2.400)
    return out + circle(-14.500, -13, .7, K) + path("".join(f"M{x} {y}q1.500 1.500 3 0" for x, y in ((-6, -2), (0, -2), (6, -2), (-3, 2), (3, 2), (9, 2), (-9, -7))), width=.45)


def boat_from_the_bow():
    """A green river boat seen from the front. 40 wide, 28 high."""
    return path("M0 -11C-6 -5 -13 -4 -20 -5C-18 5 -10 12 0 14C10 12 18 5 20 -5C13 -4 6 -5 0 -11z", V, width=.65) + path("M-19 -1C-12 1 -5 0 -1 -3M19 -1C12 1 5 0 1 -3", line=G, width=.9) + path("M-1.200 -13H1.200V15H-1.200z", V, width=.5) + path("M0 -12V14", line=G, width=.7)


T["030215"] = lambda: arms("g", S, 3, "BARQUEIROS - BARCELOS", (circle(0, 0, 20, R) + f'<circle r="20" fill="none" stroke="{K}" stroke-width=".7"/>' + group(lamb_with_banner_halo(), 1.500, 2.500, .72), 50, 24, 38), *((roof_tile(), x, 58, 25) for x in (14, 32, 50, 68, 86)), (boat_from_the_bow(), 50, 88, 31))


def straw_hat():
    """A tall woven hat with a broad brim, white. 82 wide, 46 high."""
    out = path("M-14 14C-12 -8 -8 -26 0 -26C8 -26 12 -8 14 14z", S, width=.65) + path("M-41 20C-26 14 -14 10 0 10C14 10 26 14 41 20C28 22 -28 22 -41 20z", S, width=.65)
    out += path("".join(f"M{-a} {y}C{-a * .4} {y + 1.5} {a * .4} {y + 1.5} {a} {y}" for a, y in ((5, -21), (7, -16), (9, -10), (10.500, -4), (12, 2), (13, 8))) + "M-3 -25C-5 -10 -6 0 -6 10M3 -25C5 -10 6 0 6 10M0 -26V10", width=.5)
    return out + path("M-34 18.500C-20 14 -10 13 0 13C10 13 20 14 34 18.500M-24 20C-14 16.500 14 16.500 24 20M-28 16L-26 21M-16 12.500L-16 21M0 10V21M16 12.500L16 21M28 16L26 21", width=.5)


def camba():
    """A part of the rim of a cart wheel, gold with three black holes at each end. 44 wide, 18 high."""
    return path("M-22 6C-16 -14 16 -14 22 6L15 9C10 -3 -10 -3 -15 9z", G, width=.65) + "".join(circle(s * x, y, .9, K) for s in (-1, 1) for x, y in ((18.500, 1), (16, 3.500), (19, 4.500)))


T["030216"] = lambda: arms("y", B, 3, "CAMBESES - BARCELOS", *pair(camba(), 27, 17, 17), (straw_hat(), 50, 54, None, 82), (camba(), 50, 90, 17))


def green_ears_crossed():
    """Two thick green ears that cross below, tied with a red ribbon. 74 wide, 56 high."""
    out = "".join(turned(group(c.ear(V, stalk=16, beard=6, n=8), 0, -4, 1.250), s * 38, -s * 3, 20) for s in (-1, 1))
    return out + path("M-5 13L5 20M5 13L-5 20M-4 16C-14 10 -18 24 -28 16C-32 13 -34 16 -32 19M4 16C14 10 18 24 28 16C32 13 34 16 32 19", line=K, width=2.700) + path("M-5 13L5 20M5 13L-5 20M-4 16C-14 10 -18 24 -28 16C-32 13 -34 16 -32 19M4 16C14 10 18 24 28 16C32 13 34 16 32 19", line=R, width=1.900)


def black_wall(y=77, gate=True):
    """A black wall with white joints and battlements from side to side and down to the foot."""
    merlons = "".join(f"M{x} {y}V{y - 6}H{x + 6}V{y}z" for x in range(-1, 100, 12))
    out = rect(-2, y, 104, 50, K, 0) + path(merlons, K, width=.3)
    rows = range(int(y), 124, 6)
    out += path("".join(f"M-2 {r_}H102" for r_ in rows) + "".join(f"M{x} {r_}V{r_ + 6}" for i, r_ in enumerate(rows) for x in range(3 + i % 2 * 6, 102, 12)), line=S, width=.7)
    return out + (path("M37 126V108C37 90 63 90 63 108V126z", K, S, .7) + path("M41 126V108C41 95 59 95 59 108V126z", S, width=.4) + path("M42 97L38 94M50 93V89M58 97L62 94", line=S, width=.7) if gate else "")


T["030218"] = lambda: arms("g", G, 3, "CARAPEÇOS", (green_ears_crossed(), 50, 34, None, 76), (shell(R), 50, 26, 32), black_wall())


def great_acorn():
    """A gold acorn upright on its stem between four leaves. 74 wide, 70 high."""
    out = "".join(oak_leaf(0, 8, a, 2.250, G) for a in (-64, 64, -108, 108)) + path("M-1.300 34V2H1.300V34z", G, width=.55)
    return out + path("M-10 -10C-10 -26 -3 -30 0 -34C3 -30 10 -26 10 -10z", G, width=.7) + path("M-12 -11C-12 4 -4 6 0 7C4 6 12 4 12 -11C5 -9 -5 -9 -12 -11z", G, width=.7) + path("M-10 -4L-2 -9.500M-8 1L6 -10M-3 5L11 -7M10 -4L2 -9.500M8 1L-6 -10M3 5L-11 -7", width=.5)


T["030220"] = lambda: arms("b", R, 3, "CARVALHAL - BARCELOS", (great_acorn(), 50, 46, 72), tide(91, [S, B, S], 3, 3))


def gold_oak():
    """A gold oak with roots, green acorns. 60 wide, 66 high."""
    nuts = "".join(turned(path("M-2.200 0C-2.200 5 0 7 0 7C0 7 2.200 5 2.200 0z", V, width=.4) + path("M-2.700 .5C-2.500 -2 2.500 -2 2.700 .5z", V, width=.4), a, x, y) for x, y, a in ((-20, -44, 20), (-8, -56, 10), (7, -58, -10), (20, -48, -20), (-14, -34, 15), (0, -42, 0), (14, -36, -15), (24, -34, -25), (-25, -32, 25)))
    return big_oak(G, 66, 70) + nuts


T["030221"] = lambda: arms("y", R, 3, "CARVALHAS", mound(77, 118, S), (gold_oak(), 50, 42, 70))


def spindle_whorl():
    """A gold disc with a flower of eight round petals cut in it and a hole. 44 wide."""
    out = circle(0, 0, 22, G) + f'<circle r="22" fill="none" stroke="{K}" stroke-width=".7"/><circle r="17" fill="none" stroke="{K}" stroke-width=".5"/>'
    out += "".join(turned(path("M-1.300 -5C-1.500 -8 -4 -10 -4 -12C-4 -16.500 4 -16.500 4 -12C4 -10 1.500 -8 1.300 -5z", width=.6), a) for a in range(0, 360, 45))
    return out + circle(0, 0, 3.400, V) + f'<circle r="3.400" fill="none" stroke="{K}" stroke-width=".55"/>'


T["030224"] = lambda: arms("y", V, 3, "COSSOURADO - BARCELOS", *pair(white_flax_bloom(), 26, 23, 31), (spindle_whorl(), 50, 63, 47), tide(94, [S, B, S], 2.600, 3))


def flat_pine():
    """A green pine with a flat crown of needles on a bare trunk. 44 wide, 48 high."""
    r = random.Random(4)
    out = path("M-2 22L-1.500 -10H1.500L2 22z", V, width=.5) + path("M0 20L-9 24M0 20L-5 25M0 20L5 25M0 20L9 24M0 -4L-12 -11M0 -4L12 -11M0 -6L-6 -14M0 -6L6 -14", line=V, width=1.500)
    for x, y in ((-17, -11), (-10, -15), (-3, -18), (4, -18), (11, -15), (17, -11), (-13, -9), (-5, -12), (4, -12), (13, -9)):
        out += "".join(turned(path("M-1 0L-.6 -5L0 -7L.6 -5L1 0z", V, width=.3), a + r.uniform(-8, 8), x, y) for a in range(-150, 181, 30)) + circle(x, y, 2.500, V)
    return out


T["030228"] = lambda: arms("g", S, 3, "CRISTELO - BARCELOS", *pair(flat_pine(), 27, 42, 50), black_wall(76, False))


def clay_oven():
    """A red round oven with a gold mouth on a plate. 38 wide, 26 high."""
    out = path("M-16 9C-17 -7 -8 -14 0 -14C8 -14 17 -7 16 9z", R, width=.65) + path("M-19 9H19V13H-19z", R, width=.6)
    out += path("M-14 -2L-10 0M-12 -8L-8 -4M-6 -12L-4 -7M0 -14V-8M6 -12L4 -7M12 -8L8 -4M14 -2L10 0", width=.55) + path("M-10 9C-10 -10 10 -10 10 9z", G, width=.65)
    return out + piece(K, [(-10, 9), (-9, 0), (-4, -4.500), (0, -5)], [(0, -5), (-3, -1), (-2, 5), (-3, 9)], [(-3, 9), (-10, 9)], width=.3)


T["030234"] = lambda: arms("b", S, 3, "FORNELOS - BARCELOS", (clay_oven(), 50, 20, 25), *pair(clay_oven(), 24, 55, 25), tide(80, [B, S, B, S, B], 2.600, 4))


def crags():
    """White cliffs at both sides that meet at the foot."""
    out = piece(S, [(-3, 54), (4, 52), (9, 56), (13, 66)], [(13, 66), (18, 64), (23, 74), (24, 84)], [(24, 84), (30, 86), (34, 96), (38, 106)], [(38, 106), (44, 98), (50, 94), (57, 98), (63, 104)], [(63, 104), (68, 96), (72, 86), (78, 80)], [(78, 80), (80, 72), (86, 66), (90, 56)], [(90, 56), (95, 50), (103, 49)], [(103, 49), (103, 126), (-3, 126), (-3, 54)], width=1.100)
    return out + strokes([(6, 62), (10, 72), (8, 84)], [(18, 76), (20, 90), (27, 100)], [(36, 104), (38, 110), (36, 114)], [(56, 106), (60, 112), (58, 116)], [(74, 92), (72, 102), (76, 108)], [(88, 66), (86, 78), (90, 86)], [(94, 60), (97, 70), (94, 78)], width=1.400)


def key_down():
    """One strong gold key, its bow above, its bit at the lower right. 28 wide, 66 high."""
    out = path("M-2.300 34V-12H2.300V34z", G, width=.6) + path("M2.300 14H16V19H12V21.500H16V26H12V28.500H16V33H2.300V29H7V26H4.500V21H7V18H2.300z", G, width=.6) + path("M-4 -14H4V-10H-4z", G, width=.55)
    for x, y in ((-8, -21), (8, -21), (0, -30)):
        out += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{6 if x else 4.500}" ry="{4.500 if x else 5}" fill="none" stroke="{s}" stroke-width="{w}"/>' for s, w in ((K, 4), (G, 2.900)))
    return out + path("M-3 -14C-4 -19 4 -19 3 -14z", G, width=.5)


T["030235"] = lambda: arms("y", R, 3, "FRAGOSO", (key_down(), 53, 50, 70), crags(), folds="looped")


def gate_wall_with_lilies():
    """A white wall between two square towers, each with a red lily and a window. 78 wide, 50 high."""
    out = path("M-38 25V-21H-34.500V-25H-30.500V-21H-28V-25H-24V-21H-20V25z", S, width=.7) + path("M38 25V-21H34.500V-25H30.500V-21H28V-25H24V-21H20V25z", S, width=.7) + path("M-20 25V-1H-17V-4H-13V-1H-10V-4H-6V-1H-2V-4H2V-1H6V-4H10V-1H13V-4H17V-1H20V25z", S, width=.7)
    rows = range(-16, 25, 5)
    for a, b, rs in ((-38, -20, rows), (20, 38, rows), (-20, 20, range(4, 25, 5))):
        out += path("".join(f"M{a} {y}H{b}" for y in rs) + "".join(f"M{x} {y}v-5" for i, y in enumerate(rs) for x in range(a + 3 + i % 2 * 3, b, 7)), width=.45)
    return out + path("M-4 25V16C-4 10 4 10 4 16V25z", K, width=.5) + "".join(rect(s * 29 - 2, 9, 4, 7, K, .4) + group(lis(R), s * 29, -8, .42) for s in (-1, 1))


T["030237"] = lambda: arms("y", B, 3, "GILMONDE", (closed_crown(G), 50, 18, 27), *pair(cob(G, G), 19, 19, 25), (gate_wall_with_lilies(), 50, 63, None, 78), tide(97, [S, B, S], 2.400, 3))


def purple_cup():
    """A chalice with a broad foot. 26 wide, 30 high."""
    return path("M-9 -15H9C10 -4 6 1 1.800 3V9C6 9.500 11 11 13 13C12 15 -12 15 -13 13C-11 11 -6 9.500 -1.800 9V3C-6 1 -10 -4 -9 -15z", P, width=.7) + path("M-9 -11H9M-1.800 5H1.800M-11 12.500H11", width=.5)


T["030242"] = lambda: arms("p", G, 3, "LAMA - BARCELOS", (purple_cup(), 21, 21, 26), (M(figures.raven()), 79, 21, 29), (c.eagle(K, K, K), 50, 71, 68))


def wicker_basket():
    """A gold basket with a high handle, black lines. 44 wide, 40 high."""
    out = "".join(f'<path d="M-14 -4C-14 -24 14 -24 14 -4" fill="none" stroke="{s}" stroke-width="{w}"/>' for s, w in ((K, 3.200), (G, 2.100)))
    out += path("M-22 -5H22L15 13H-15z", G, width=.7) + path("M-15 13H15V17H-15z", G, width=.6) + path("M-24 -7H24V-3H-24z", G, width=.6)
    way = "".join(f"M{-20.5 + i * 1.6 + j * 6 + (i % 2) * 3:.1f} {-2 + i * 3.6}h3.400v2h-3.400z" for i in range(4) for j in range(7 - i // 2) if -20.5 + i * 1.6 + j * 6 + (i % 2) * 3 + 3.4 < 21 - i * 1.5)
    return out + path(way, K, width=.2) + path("M-20 1.200H20M-19 5H19M-17.500 8.800H17.500", width=.45)


def wooden_maul():
    """A white mallet that stands, its handle down. 14 wide, 34 high."""
    return path("M-2 -4H2L3 17H-3z", S, width=.55) + path("M-7 -17H7L5 -5H-5z", S, width=.65) + path("M-6 -14H6", width=.45)


T["030243"] = lambda: arms("y", V, 3, "LIJÓ - BARCELOS", (circle(0, 0, 14, S) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".7"/>' + path("M-3 -10H3V-3H10V3H3V10H-3V3H-10V-3H-3z", K, width=0), 50, 18, 28), *pair(wooden_maul(), 17, 54, 32), (wicker_basket(), 50, 54, 37), (fountain(), 50, 95, 33))
T["030244"] = lambda: arms("r", S, 3, "MACIEIRA DE RATES", (water_wheel(R), 50, 32, 40), *pair(lying_tun(K, G), 26, 72, 28))


def lidded_pot():
    """A red clay pot with its lid. 34 wide, 34 high."""
    return path("M-9 -9C-18 -8 -17 2 -13 8L-9 17H9L13 8C17 2 18 -8 9 -9z", R, width=.7) + path("M-10 -9C-9 -12 -4 -13 -2 -14C-3 -17 3 -17 2 -14C4 -13 9 -12 10 -9z", R, width=.6) + path("M-10 -9H10", width=.6)


T["030245"] = lambda: arms("Q rw", S, 3, "MANHENTE", *pair(lidded_pot(), 26, 36, 38), rect(31, 82, 38, 19, R, .7))
T["030247"] = lambda: arms("y", B, 3, "MARTIM - BARCELOS", mound(81, 112, S), *pair(lis(G), 33, 60, 40), (hoe_blade(S), 50, 22, 35))
T["030252"] = lambda: arms("g", G, 3, "MOURE - BARCELOS", *pair(bunch(P, V), 20, 18, 27), (closed_crown(B), 50, 49, 36), (water_wheel(R), 50, 94, 38))


def olive_with_blue():
    """A green olive tree with roots, thin leaves with a blue edge, blue fruit. 80 wide, 90 high."""
    r = random.Random(3)
    out = tube([(0, 40), (-1, 24), (0, 8)], [7, 6, 6], V, .6)[0] + "".join(tube([(0, 38), (s * a, 42), (s * b, e)], [3.500, 2.500, .8], V, .5)[0] for s in (-1, 1) for a, b, e in ((10, 24, 43), (6, 14, 48)))
    leaves = ""
    for s in (-1, 1):
        for pts in ([(0, 10), (s * 10, -2), (s * 14, -22), (s * 10, -42)], [(s * 9, -1), (s * 22, -8), (s * 34, -22)], [(s * 9, 2), (s * 24, 2), (s * 38, -4)], [(s * 13, -14), (s * 22, -26), (s * 26, -40)], [(s * 8, 4), (s * 18, 10), (s * 28, 14)], [(s * 13, -20), (s * 4, -30), (s * 2, -40)]):
            out += tube(pts, [4, 2.500, 1.500, .8][:len(pts)], V, .45)[0]
            way = figures.soft(pts, 5)
            for i in range(3, len(way), 2):
                (x0, y0), (x, y) = way[i - 1], way[i]
                a = math.degrees(math.atan2(y - y0, x - x0))
                leaves += path_leaf(x, y, a + 42) + path_leaf(x, y, a - 42)
            leaves += path_leaf(*way[-1], a)
    fruit = "".join(circle(s * x, y, 1.700, B) for s in (-1, 1) for x, y in ((8, -36), (16, -30), (22, -18), (30, -10), (36, -14), (24, 6), (32, 2), (18, -8), (28, -32), (5, -26), (22, 14), (12, -16)))
    return out + leaves + fruit


def path_leaf(x, y, a):
    return d.leaf(x, y, a, 10.500, 2.600, V, .5).replace(f'stroke="{K}"', f'stroke="{B}"')


T["030254"] = lambda: arms("b", S, 3, "OLIVEIRA - BARCELOS", (olive_with_blue(), 50, 58, 92))
T["030255"] = lambda: arms("y", B, 3, "PALME", (path("M-27 -21L-21 -27L27 21L21 27z", G, width=.7) + path("M27 -21L21 -27L-27 21L-21 27z", G, width=.7) + path("M-4 -10L10 4L4 10L-10 -4z", G, width=0), 50, 57, 50), *pair(palm(G, 72, 17, 9), 14, 50, 74))


def bridge_of_panque():
    """A black bridge with one broad arch and white joints. From side to side."""
    rows = range(58, 86, 4)
    out = path("M-2 46H102V96H78C74 60 26 60 22 96H-2z", K, width=.3) + path("M-2 51H102", line=S, width=1)
    from shapely.geometry import LineString, Polygon
    hole = Polygon([(18, 98)] + [(50 + 30 * math.cos(math.radians(a)), 96 - 30 * math.sin(math.radians(a))) for a in range(180, -1, -10)] + [(82, 98)])
    lines = []
    for i, y in enumerate(rows):
        lines.append(LineString([(-2, y), (102, y)]).difference(hole))
        lines += [LineString([(x, y), (x, y + 4)]).difference(hole) for x in range(2 + i % 2 * 5, 102, 10)]
    way = "".join("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in g.coords) for l in lines for g in getattr(l, "geoms", [l]) if not g.is_empty)
    return out + path(way, line=S, width=.6)


T["030256"] = lambda: arms("r", S, 3, "PANQUE - BARCELOS", *pair(hoe_blade(B), 17, 18, 29), (water_wheel(R), 50, 21, 32), bridge_of_panque(), tide(87, [B, S, B, S], 3, 3))


def pine_spray():
    """A green pine twig that bends to the upper left with three white cones. 36 wide, 66 high."""
    pts = [(20, 30), (4, 20), (-8, 2), (-8, -24)]
    way, out = figures.soft(pts, 6), tube(pts, [2.600, 2.200, 1.700, 1], V, .45)[0]
    for i in range(4, len(way), 3):
        x, y = way[i]
        (x0, y0) = way[i - 1]
        a = math.degrees(math.atan2(y - y0, x - x0)) + 90
        out += "".join(turned(path("M-.8 0L0 -11L.8 0z", V, width=.35), a + b, x, y) for b in (-75, -50, -28, 28, 50, 75))
    out += "".join(turned(path("M-.8 0L0 -11L.8 0z", V, width=.35), a + b, *way[-1]) for b in (-40, -20, 0, 20, 40))
    return out + "".join(f'<g transform="translate({x} {y}) rotate({t}) scale(1.9)">{cone(S)}</g>' for x, y, t in ((2, -16, 30), (4, 8, 40), (-16, 6, -30)))


T["030257"] = lambda: arms("g", G, 3, "PARADELA - BARCELOS", (turned(palm(V, 78, 15, 10), 90), 50, 16, None, 74), (cross_of_christ(), 50, 52, 30), *pair(pine_spray(), 29, 70, 72), path("M44 97L56 104M56 97L44 104M46 98C38 90 38 106 46 102M54 98C62 90 62 106 54 102M47 102L42 112M53 102L58 112", line=R, width=2.300))


def cord_of_saint_francis():
    """A white knotted cord in two loops with tassels. 86 wide, 24 high."""
    line = figures.soft([(-38, 9), (-34, -4), (-20, -8), (0, 0), (18, 9), (30, 6), (28, -6), (14, -9), (0, 0), (-16, 9), (-28, 3)], 6)
    way = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line) + "M28 -6L38 -4L42 2"
    out = path(way, line=K, width=3.400) + path(way, line=S, width=2.300) + path("".join(f"M{x - .8:.1f} {y - .8:.1f}L{x + .8:.1f} {y + .8:.1f}" for x, y in line[::2]), width=.4)
    knots = "".join(circle(x, y, 2.600, S) + f'<circle cx="{x}" cy="{y}" r="2.600" fill="none" stroke="{K}" stroke-width=".5"/>' + path(f"M{x - 1.8} {y}h3.600", width=.4) for x, y in ((0, 0), (-20, -8), (28, -6), (-16, 9), (18, 9)))
    return out + knots + "".join(turned(path("M-1.500 0H1.500L3.500 9H-3.500z", S, width=.5) + path("M-1 2L-1.800 8M1 2L1.800 8", width=.4), a, x, y) for x, y, a in ((-38, 8, 10), (41, 1, -10)))


def pear_tree():
    """A white tree with roots and gold pears. 60 wide, 66 high."""
    out = gold_tree_with_white_leaves().replace(f'fill="{G}"', f'fill="{S}"')
    fruit = f'<g transform="scale(.42)">{recoloured(pear(G), V, S)}</g>'
    return out + "".join(f'<g transform="translate({x} {y})">{fruit}</g>' for x, y in ((-29, -20), (29, -20), (-33, 2), (33, 2), (0, -8)))


T["030259"] = lambda: arms("y", B, 3, "PEREIRA - BARCELOS", (cord_of_saint_francis(), 50, 18, None, 84), (pear_tree(), 50, 71, 76))
T["030260"] = lambda: arms("g", S, 3, "PERELHAL", *((pear(R), x, 34, 40) for x in (19, 50, 81)), (pear(R), 50, 82, 40), folds="looped")


def clay_cock(body=K, spots=R):
    """The painted clay cock of Barcelos on its foot, it looks to the right. 42 wide, 54 high."""
    out = path("M-4 14L-7 26H7L4 14z", R, width=.6) + path("M-3 26L0 16L3 26M0 16V26", width=.45)
    out += piece(body, [(-2, 14), (-10, 8), (-14, -2), (-19, -2)], [(-19, -2), (-22, -10), (-17, -18), (-9, -19)], [(-9, -19), (-5, -13), (-3, -6)], [(-3, -6), (2, -8), (5, -16)], [(5, -16), (9, -18), (12, -14)], [(12, -14), (11, -6), (12, 2), (8, 10), (4, 15)], [(4, 15), (-2, 14)], width=.7)
    out += path("M4 -15C-4 -18 -3 -28 6 -28C14 -29 17 -22 13 -18C11 -20 8 -18 9 -15z", R, width=.6) + path("M11.500 -14.500L18 -12.500L11.500 -11.500z", G, width=.45) + path("M10 -11C14 -10 13 -4 10 -4C8 -5 8 -9 10 -11z", R, width=.45) + circle(8.500, -13.500, 1.200, S) + circle(8.500, -13.500, .6, K)
    light = S if body == K else K
    out += "".join(circle(x, y, 1, spots) for x, y in ((-17, -13), (-13, -15), (-17, -7), (-12, -9), (-9, -14), (-9, -4), (-6, 1), (4, 2), (7, -2), (4, 8), (-2, 9))) + "".join(circle(x, y, .5, light) for x, y in ((-15, -10), (-11, -12), (-14, -4), (-7, -9), (0, 12), (8, 4)))
    return out + path("M0 3C-1 1 -4 1 -4 3.500C-4 6 -1 7 0 9C1 7 4 6 4 3.500C4 1 1 1 0 3z", spots, width=.35) + path("M-19 -2C-14 -8 -9 -10 -3 -6", line=light, width=.6)


T["030268"] = lambda: arms("y", B, 3, "GALEGOS - SANTA MARIA", *pair(clay_cock(G, R), 24, 33, 46), (fountain_with_basins(), 50, 86, 54))


def fountain_with_basins():
    """White: a high column with a small bowl over a broad one, water that falls. 42 wide, 60 high."""
    out = path("".join(f"M0 -22C{x} -34 {x * 2} -26 {x * 2.2:.1f} -2" for x in (-3, -6, 3, 6)), line=S, width=1)
    return out + path("M-9 -18H9C8 -14 4 -13 3 -12V8H-3V-12C-4 -13 -8 -14 -9 -18z", S, width=.6) + path("M-21 8H21C19 17 8 19 0 19C-8 19 -19 17 -21 8z", S, width=.65) + path("M-3.500 19H3.500L4.500 26H10V29H-10V26H-4.500z", S, width=.55) + path("M-1 -22H1V-18H-1z", S, width=.4)


T["030272"] = lambda: arms("r", S, 3, "GALEGOS - S. MARTINHO", (clay_cock(), 50, 29, 44), *pair(clay_cock(), 25, 71, 44))


def crossed_arrows():
    """Two black spears with white edges, crossed, points up. 50 wide, 54 high."""
    one = path("M-1.500 34V-24H1.500V34z", K, S, .8) + path("M0 -36L4.500 -27L1.800 -23H-1.800L-4.500 -27z", K, S, .8)
    return turned(one, -42) + turned(one, 42)


def heather_bloom():
    """A gold spray of long bells that hangs to the outside. 34 wide, 26 high."""
    out = path("M16 -10C6 -12 -4 -8 -12 4", line=G, width=1.300)
    bud = piece(G, [(0, 0), (3, 4), (3, 11), (0, 16)], [(0, 16), (-3, 11), (-3, 4), (0, 0)], width=.55) + path("M0 3V13", width=.45)
    return out + "".join(turned(bud, a, x, y) for x, y, a in ((12, -10, 60), (6, -11, 95), (0, -9, 72), (-5, -6, 40), (9, -9, 25), (-9, -1, 20), (3, -9, 48), (-12, 3, 52)))


T["030261"] = lambda: arms("y", R, 3, "POUSA - BARCELOS", (crossed_arrows(), 50, 31, 52), *pair(heather_bloom(), 20, 26, 26), (circle(0, 0, 17, G) + f'<circle r="17" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(0, 0, 3, R) + f'<circle r="3" fill="none" stroke="{K}" stroke-width=".6"/>', 50, 60, 35), tide(90, [S, B, S, B], 2.400, 4))


def tall_shell(fill=S):
    """A scallop with a high smooth back that hides its hinge. 40 wide, 48 high."""
    out = path("M-17 -17L-6 -15L-10 0H-13C-12 -6 -14 -12 -17 -17zM17 -17L6 -15L10 0H13C12 -6 14 -12 17 -17z", fill, width=.6)
    out += piece(fill, [(0, -24), (7, -21), (10, -12), (12, 2), (20, 14)], [(20, 14), (18, 20), (13, 19)], [(13, 19), (10, 23), (5, 21)], [(5, 21), (0, 25), (-5, 21)], [(-5, 21), (-10, 23), (-13, 19)], [(-13, 19), (-18, 20), (-20, 14)], [(-20, 14), (-13, 4), (-10, -12), (-7, -21), (0, -24)], width=.7)
    return out + strokes([(-6, -2), (-9, 10), (-13, 18)], [(-2.500, 0), (-3.500, 12), (-5, 20)], [(2.500, 0), (3.500, 12), (5, 20)], [(6, -2), (9, 10), (13, 18)], width=.6)


def curled_dragon():
    """A gold dragon that stands to the left, wings up, its tail in a ring with a barb. 60 wide, 66 high."""
    out = path("M10 14C20 24 32 20 30 8C28 -2 16 -2 16 6C16 12 23 13 24 8", line=K, width=6.200) + path("M10 14C20 24 32 20 30 8C28 -2 16 -2 16 6C16 12 23 13 24 8", line=G, width=4.800)
    out += path("M30 4L27 -8L34 -13L33 -4L38 -1L32 2z", G, width=.55)
    out += "".join(piece(G, [(s * 5, -4), (s * 12, -16), (s * 16, -30)], [(s * 16, -30), (s * 24, -20), (s * 26, -8)], [(s * 26, -8), (s * 21, -10), (s * 19, -5)], [(s * 19, -5), (s * 14, -7), (s * 12, 0)], [(s * 12, 0), (s * 5, 2)], width=.65) + strokes([(s * 7, -4), (s * 14, -16), (s * 16, -28)], [(s * 8, -2), (s * 16, -10), (s * 19, -6)], [(s * 9, -5), (s * 18, -16), (s * 25, -9)], width=.5) for s in (-1, 1))
    legs = "".join(piece(G, [(x, 10), (x + a, 18), (x + b, 26)], [(x + b, 26), (x + b - 5, 29), (x + b - 9, 28)], [(x + b - 9, 28), (x + b - 5, 25), (x + a - 5, 19), (x - 6, 12)], [(x - 6, 12), (x, 10)], width=.6) for x, a, b in ((8, 3, 2), (0, -2, -6)))
    out += legs + piece(G, [(-5, -20), (0, -10), (8, -2), (12, 10)], [(12, 10), (8, 20), (-2, 16)], [(-2, 16), (-10, 6), (-10, -8), (-11, -16)], [(-11, -16), (-5, -20)], width=.7)
    out += piece(G, [(-4, 2), (-13, 2), (-18, -3)], [(-18, -3), (-23, -2)], [(-23, -2), (-20, 3), (-13, 7), (-3, 8)], [(-3, 8), (-4, 2)], width=.55)
    out += piece(G, [(-4, -17), (-5, -27), (-12, -30)], [(-12, -30), (-18, -28), (-26, -27)], [(-26, -27), (-26, -24), (-20, -23)], [(-20, -23), (-25, -20)], [(-25, -20), (-18, -19), (-12, -20)], [(-12, -20), (-11, -14)], [(-11, -14), (-4, -17)], width=.65) + path("M-8 -28L-3 -35L-4 -25z", G, width=.5) + circle(-14, -26.500, .8, K)
    return out + "".join(path(f"M{x - 1.500} {y}q1.500 2 3 0", width=.45) for x, y in ((-7, -10), (-4, -6), (-6, -1), (0, -1), (-2, 4), (4, 4), (-4, 10), (2, 10), (7, 9), (5, 15), (-8, -15)))


T["030263"] = lambda: arms("y", R, 3, "REMELHE - BARCELOS", *pair(tall_shell(), 25, 24, 36), (curled_dragon(), 52, 77, 66))


def pine_of_roriz():
    """A round flat crown with gold cones on a straight trunk, roots. 36 wide, 48 high."""
    out = tube([(0, 21), (0, -8)], [3.500, 3], V, .5)[0] + "".join(tube([(0, 19), (s * 4, 21), (s * 8, e)], [2.500, 1.600, .6], V, .45)[0] for s in (-1, 1) for e in (20, 24)) + "".join(tube([(0, -4), (s * 5, -9), (s * 9, -12)], [2, 1.500, 1], V, .45)[0] for s in (-1, 1))
    ring = [(18 * math.cos(math.tau * i / 14), -15 + 9.500 * math.sin(math.tau * i / 14)) for i in range(14)]
    out += path("M" + f"{ring[0][0]:.1f} {ring[0][1]:.1f}" + "".join(f"A3.600 3.200 0 0 1 {x:.1f} {y:.1f}" for x, y in ring[1:] + ring[:1]) + "z", V, width=.6)
    return out + "".join(path(f"M{x - 2} {y + 2}l2 -3l2 3", width=.45) for x, y in ((-11, -11), (-5, -9), (3, -10), (10, -11), (0, -17), (-8, -17), (7, -18))) + "".join(turned(path("M0 -2.600C2 -1 2 1.500 0 2.600C-2 1.500 -2 -1 0 -2.600z", G, width=.45), a, x, y) for x, y, a in ((-12, -16, 20), (-6, -21, -15), (0, -12, 0), (6, -21, 15), (12, -16, -20), (-6, -13, 30), (6, -14, -30)))


T["030264"] = lambda: arms("b", S, 3, "RORIZ - BARCELOS", *pair(pine_of_roriz(), 27, 51, 50), (wheel_with_teeth(R, 16, 8), 50, 17, 27), tide(83, [B, S, B], 3.200, 2.500))


def red_wicker(joint=S, handle=True):
    """A red basket with white joints and a high handle. 34 wide, 38 high."""
    out = "".join(f'<path d="M-12 0C-14 -24 14 -24 12 0" fill="none" stroke="{s}" stroke-width="{w}"/>' for s, w in ((K, 3.200), (R, 2.100))) if handle else path("M-7 -2C-7 -7 7 -7 7 -2", line=R, width=1.800)
    out += path("M-17 0H17L14 18H-14z", R, width=.7)
    return out + path("".join(f"M{-16.6 + i * .8:.1f} {4.500 * i + 4.500:.1f}H{16.6 - i * .8:.1f}" for i in range(3)) + "".join(f"M{x} {4.5 * i:.1f}v4.500" for i in range(4) for x in range(-13 + i % 2 * 3, 14, 6)), line=joint, width=.6)


def lamb_with_gold_halo():
    """A white lamb on a gold book, a halo and a small flag. 32 wide, 34 high."""
    out = path("M-14 13H12L15 10V14L12 17H-14z", G, width=.55) + path("M4 -2V-19", line=K, width=1.900) + path("M4 -2V-19", line=G, width=1.200) + path("M4.500 -18L12 -15L4.500 -10z", S, width=.5)
    out += circle(-9, -9, 6, G) + f'<circle cx="-9" cy="-9" r="6" fill="none" stroke="{K}" stroke-width=".5"/>'
    out += path("M-6 4V12M-2 5V12M6 5V12M9 4V12", line=K, width=2.800) + path("M-6 4V12M-2 5V12M6 5V12M9 4V12", line=S, width=1.800)
    out += piece(S, [(-7, -4), (0, -4), (8, -3)], [(8, -3), (12, 2), (9, 7)], [(9, 7), (0, 6), (-7, 6)], [(-7, 6), (-10, 1), (-7, -4)], width=.55)
    return out + piece(S, [(-7, 3), (-9, -4)], [(-9, -4), (-14, -4), (-15, -6)], [(-15, -6), (-12, -10), (-7, -11), (-3, -5), (-2, 1)], [(-2, 1), (-7, 3)], width=.55) + circle(-10.500, -7.500, .6, K)


T["0302FD"] = lambda: arms("w", V, 3, "UNIÃO DAS FREGUESIAS DE SEQUEADE E\n=BASTUÇO (SÃO JOÃO E SANTO ESTÊVÃO)", (lamb_with_gold_halo(), 50, 25, 36), (sails(S, G), 28, 64, 32), (red_wicker(), 73, 63, 34), tide(87, [S, B, S, B], 3, 3))
T["030265"] = lambda: arms("g", S, 3, "RIO COVO - SANTA EUGÉNIA", path("M106 -4C78 6 80 18 68 34C58 50 38 50 30 66C22 82 10 88 -6 94V122C16 116 30 106 40 90C48 76 64 76 76 60C86 46 88 34 108 24z", B, width=.7), (bunch(P, V), 25, 27, 40), (red_wicker(K, False), 75, 79, 25))


def bramble_boughs():
    """Two green brambles with thorns, leaves and purple berries, their feet crossed below. 92 wide, 106 high."""
    pts = [(68, 108), (52, 98), (30, 88), (17, 68), (22, 44), (14, 22), (18, 8)]
    way, out = figures.soft(pts, 8), tube(pts, [4.500, 4, 3.200, 2.600, 2.200, 1.600, .9], V, .5)[0]
    for i in range(5, len(way), 3):
        (x0, y0), (x, y) = way[i - 1], way[i]
        a = math.degrees(math.atan2(y - y0, x - x0))
        out += "".join(turned(path("M-1.300 0L0 -4L1.300 0z", V, width=.35), a + (0 if s < 0 else 180), x + s * 1.300 * math.sin(math.radians(a)), y - s * 1.300 * math.cos(math.radians(a))) for s in (-1, 1))
    for x, y, a in ((22, 77, 200), (12, 64, 150), (27, 56, -20), (14, 44, 170), (26, 38, -30), (11, 24, 200), (22, 20, -25), (20, 6, -40), (13, 8, 220)):
        out += "".join(d.leaf(x, y, a + b, 8.500, 6, V, .5) for b in (-42, 42, 0))
    berry = "".join(circle(u, v, 1.500, P) + f'<circle cx="{u}" cy="{v}" r="1.500" fill="none" stroke="{K}" stroke-width=".35"/>' for u, v in ((-1.600, -1.600), (1.600, -1.600), (-2.200, .8), (0, .5), (2.200, .8), (-1.200, 2.900), (1.200, 2.900)))
    one = out + "".join(f'<g transform="translate({x} {y})">{berry}</g>' for x, y in ((17, 53), (24, 47), (27, 64)))
    return one + f'<g transform="translate(100 0) scale(-1 1)">{one}</g>'


T["030279"] = lambda: arms("b", S, 3, "SILVA - BARCELOS", bramble_boughs(), (water_wheel(B), 50, 31, 48))


def bobbin_with_black():
    """A gold cone of thread with black lines. 20 wide, 36 high."""
    return path("M-3 -18H3L10 18H-10z", G, width=.7) + path("".join(f"M{-3 - i * 1.0:.1f} {-13 + i * 5}L{3.6 + i * 1.0:.1f} {-15 + i * 5.2:.1f}M{-3.4 - i * 1.0:.1f} {-15.5 + i * 5}L{4 + i * .95:.1f} {-11.5 + i * 4.9:.1f}" for i in range(6)), width=.5)


T["030277"] = lambda: arms("y", V, 3, "TAMEL - S. VERÍSSIMO", *pair(recoloured(roof_tile(), R, S), 17, 25, 36), (bobbin_with_black(), 50, 25, 36), (stone_bridge([(0, 22, 17)], 27, 7, S, K, 7), 50, 78, None, 104), tide(90, [S, B, S, B, S], 2.600, 3))


def red_tower_with_gold():
    """A red tower with gold joints, door and slits. 38 wide, 44 high."""
    out = path("M-13 -10V-20H-9V-16H-6V-20H-2V-16H2V-20H6V-16H9V-20H13V-10L15 5H19V20H-19V5H-15z", R, width=.7)
    out += path("".join(f"M{-w} {y}H{w}" for y, w in ((-12, 13), (-8, 13.300), (-4, 13.800), (0, 14.300), (4, 15), (8, 19), (12, 19), (16, 19))) + "".join(f"M{x} {y}v4" for i, y in enumerate(range(-12, 5, 4)) for x in range(-10 + i % 2 * 3, 12, 6)) + "".join(f"M{x} {y}v4" for i, y in enumerate((8, 12, 16)) for x in range(-16 + i % 2 * 3, 18, 6)), line=G, width=.5)
    return out + path("M-4 20V13C-4 8 4 8 4 13V20z", G, width=.55) + "".join(rect(s * 7 - 1.200, -8, 2.400, 9, G, .45) for s in (-1, 1))


T["0302FF"] = lambda: arms("r", S, 3, "UNIÃO DAS FREGUESIAS DE TAMEL\n=(SANTA LEOCÁDIA) E VILAR DO MONTE", (red_tower_with_gold(), 27, 40, 44), link_chain([(10, 15), (27, 15), (45, 15)], 9, K), (blue_globe_with_gold(), 74, 36, 50), low_hills_of_vilar())


def blue_globe_with_gold():
    """A blue globe, its band and the bar above in gold, a blue cross. 26 wide, 38 high."""
    band = path("M-12.400 4.500C-5 8 5 8 12.400 4.500V8C5 11.500 -5 11.500 -12.400 8zM-1.700 -6.500H1.700V6.500H-1.700z", G, width=.55)
    return recoloured(orb(), G, B) + band


def low_hills_of_vilar():
    return mound(86, 104, V, 12, 32) + mound(86, 104, V, 88, 32) + path("M4 126C24 96 38 73 50 73C62 73 76 96 96 126z", V, width=.7)


def jar_with_handle():
    """A red clay jar with one handle and a spout, its inside white. 38 wide, 56 high."""
    out = path("M10 -22C22 -26 20 -4 12 6", line=K, width=4.600) + path("M10 -22C22 -26 20 -4 12 6", line=R, width=3.200)
    out += piece(R, [(-9, -22), (-8, -14), (-16, -4), (-15, 10), (-7, 27)], [(-7, 27), (0, 28), (7, 27)], [(7, 27), (15, 10), (16, -4), (8, -14), (9, -22)], [(9, -22), (-9, -22)], width=.7)
    return out + f'<ellipse cx="0" cy="-23" rx="12" ry="3.500" fill="{R}" stroke="{K}" stroke-width=".7"/><ellipse cx="0" cy="-23.300" rx="9" ry="1.900" fill="{S}" stroke="{K}" stroke-width=".5"/>' + path("M-15 -1L-21 1V5L-15 6z", R, width=.6) + path("M-15 0C-5 3 5 3 15 0", width=.5)


T["030282"] = lambda: arms("r", G, 3, "UCHA", (turned(palm(V, 102, 22, 13), -27), 24, 58, 104), (M(turned(palm(V, 102, 22, 13), -27)), 76, 58, 104), (jar_with_handle(), 50, 52, 54), folds="looped")


def wavy_pale(x0, x1, fill, amp=2, line=.6):
    left = [(x0 + amp * math.sin(math.tau * y / 26), y) for y in range(-6, 128, 3)]
    return path("M" + "L".join(f"{x:.1f} {y}" for x, y in left) + "L" + "L".join(f"{x + x1 - x0:.1f} {y}" for x, y in left[::-1]) + "z", fill, width=line)


def gold_lion_with_staff():
    """A gold lion, blue claws and tongue, holds a white crosier. 60 wide."""
    return group(c.lion(G, B), 6, 0) + group(crosier(S), -19, 26, .72)


def ears_with_cobs_white():
    """Three gold ears between two gold cobs in white husks, tied with white. 40 wide, 60 high."""
    out = "".join(turned(c.ear(G, stalk=26, beard=9, n=8), a, 0, 14) for a in (-9, 9, 0))
    out += "".join(f'<g transform="translate({s * 11} 0) rotate({s * 26})">{cob(G, S)}</g>' for s in (-1, 1))
    return out + path("M-2 14L-7 27H-3L0 16L3 27H7L2 14z", G, width=.5) + path("M-3 14C-10 9 -12 20 -3 16M3 14C10 9 12 20 3 16M-1 16L-6 24M1 16L6 24", line=S, width=1.700) + rect(-3, 13, 6, 4, S, .45)


T["030283"] = lambda: arms("y", K, 3, "VÁRZEA - BARCELOS", wavy_pale(40, 60, S), wavy_pale(43.700, 48.200, B), wavy_pale(51.800, 56.300, B), (gold_lion_with_staff(), 22, 56, None, 37), (ears_with_cobs_white(), 80, 56, 60))
T["030287"] = lambda: arms("y", R, 3, "VILA SECA - BARCELOS", (tall_shell(G), 50, 71, 74), *pair(water_wheel(S), 18, 20, 27))
