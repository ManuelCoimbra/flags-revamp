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
