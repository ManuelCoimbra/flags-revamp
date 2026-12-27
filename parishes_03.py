"""Flags of the parishes of the district of Braga, drawn from their descriptions in the Diário da República. See parishes.py."""
from parishes_13 import *
import tropics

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


def blue_globe_with_gold(cross=False):
    """A blue globe, its band and the bar above in gold, a blue cross. 26 wide, 38 high."""
    band = path("M-12.400 4.500C-5 8 5 8 12.400 4.500V8C5 11.500 -5 11.500 -12.400 8zM-1.700 -6.500H1.700V6.500H-1.700z", G, width=.55)
    if cross:
        band += path("M-3 -6.300V-8.500H3V-6.300zM-1.100 -8.500V-13H-5V-15.500H-1.100V-20H1.100V-15.500H5V-13H1.100V-8.500z", G, width=.55)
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


# Braga
T["030301"] = lambda: arms("w", B, 3, "ADAÚFE - BRAGA", *((lis(S), x, y, 27) for x, y in ((50, 21), (50, 57), (50, 93), (18, 57), (82, 57))))


def ring_of_thorns(r=20, fill=R):
    """Two thorny twigs twisted into a ring. 48 wide."""
    out = ""
    for phase in (0, math.pi):
        pts = [((r + 1.900 * math.sin(7 * a + phase)) * math.cos(a), (r + 1.900 * math.sin(7 * a + phase)) * math.sin(a)) for a in (math.tau * i / 98 for i in range(98))]
        way = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "z"
        out += path(way, line=K, width=2.900) + path(way, line=fill, width=1.900)
    for i in range(14):
        a, side = 360 * (i + .5) / 14, i % 2 * 2 - 1
        rr = r + side * 2
        out += turned(path("M-1.300 0L.5 -5L1.300 0z", fill, width=.4), a + 90 + (0 if side > 0 else 180) + 18, rr * math.cos(math.radians(a)), rr * math.sin(math.radians(a)))
    return out


def red_staff_with_gourd():
    """A red pilgrim's staff that leans, its gourd hangs from it. 60 wide, 52 high."""
    staff = path("M-1.300 -34H1.300V38L0 40L-1.300 38z", R, width=.5) + path("M-2.500 -34H2.500V-37C2.500 -41 -2.500 -41 -2.500 -37z", R, width=.55) + path("M-2 -27H2V-24H-2z", R, width=.45)
    return turned(staff, 50) + path("M19 -17L20 -10", line=R, width=1.400) + circle(20, -6, 4, R) + f'<circle cx="20" cy="-6" r="4" fill="none" stroke="{K}" stroke-width=".6"/>' + circle(20, 2.500, 6, R) + f'<circle cx="20" cy="2.500" r="6" fill="none" stroke="{K}" stroke-width=".6"/>'


T["030312"] = lambda: arms("r", S, 3, "ESPINHO - BRAGA", (ring_of_thorns(), 50, 28, 44), *pair(bunch(P, V), 15, 24, 25), (red_staff_with_gourd(), 50, 74, None, 58), (M(red_staff_with_gourd()), 50, 74, None, 58))


def green_ring_wheel():
    """A green mill wheel seen a little from the side, blades around it. 30 wide, 40 high."""
    out = "".join(turned(path("M-1.900 0L-2.600 -5L2 -4.200L1.900 0z", V, width=.45), a + 90, 12.500 * math.cos(math.radians(a)), 17 * math.sin(math.radians(a))) for a in range(0, 360, 20))
    out += f'<ellipse rx="11.500" ry="16" fill="none" stroke="{K}" stroke-width="5.200"/><ellipse rx="11.500" ry="16" fill="none" stroke="{V}" stroke-width="4"/>'
    return out + path("M-1.500 -14.500H1.500V14.500H-1.500zM-10 -1.500H10V1.500H-10z", V, width=.5) + f'<ellipse rx="3.500" ry="14" fill="none" stroke="{K}" stroke-width="2.200"/><ellipse rx="3.500" ry="14" fill="none" stroke="{V}" stroke-width="1.300"/>'


def red_plough_with_chain():
    """A red plough with an iron share, its chain in front. 78 wide, 34 high."""
    out = link_chain([(-34, -6), (-26, 6), (-14, 7), (-8, -1)], 9, K) + rect(-38, -10, 6, 6, K, .3)
    out += piece(R, [(-32, -9), (-18, -8), (0, -4), (10, 2)], [(10, 2), (6, 6)], [(6, 6), (-8, -1), (-20, -4), (-32, -5)], [(-32, -5), (-32, -9)], width=.6)
    out += piece(R, [(6, 4), (16, -6), (26, -14), (39, -16)], [(39, -16), (39, -12)], [(39, -12), (28, -10), (18, 0), (12, 9)], [(12, 9), (6, 4)], width=.6) + piece(R, [(12, 6), (20, -2), (28, -7), (38, -8)], [(38, -8), (38, -5)], [(38, -5), (28, -3), (22, 3), (16, 10)], [(16, 10), (12, 6)], width=.55)
    return out + path("M-10 -9L-7 6", line=K, width=2.800) + path("M-10 -9L-7 6", line=R, width=1.800) + path("M-20 17L-8 7L17 3L12 14z", K, R, .5) + path("M-16 15L11 12", line=R, width=.6)


T["030313"] = lambda: arms("g", G, 3, "ESPORÕES - BRAGA", (shell(R), 50, 18, 31), *pair(green_ring_wheel(), 22, 51, 40), (red_plough_with_chain(), 50, 93, None, 74))


def black_course(y0, rows, high=5):
    """Black ashlar with gold joints from side to side."""
    out = rect(-2, y0, 104, rows * high, K, .7)
    return out + path("".join(f"M-2 {y0 + i * high}H102" for i in range(1, rows)) + "".join(f"M{x} {y0 + i * high}v{high}" for i in range(rows) for x in range(4 + i % 2 * 5, 102, 11)), line=G, width=.9)


def fig_leaf_with_gold():
    """A green fig leaf with gold veins. 22 wide, 32 high."""
    lobes = path("M0 9C-3 13 -7 11 -7 8C-12 8 -12 2 -9 0C-11 -4 -7 -7 -5 -5C-5 -10 -2 -13 0 -16C2 -13 5 -10 5 -5C7 -7 11 -4 9 0C12 2 12 8 7 8C7 11 3 13 0 9z", V, width=.65)
    return path("M0 9C.5 13 0 15 -1.500 17", line=V, width=1.600) + lobes + path("M0 9V-12M0 7L-7 5M0 7L7 5M0 3L-7 -2M0 3L7 -2M0 -3L-3 -7M0 -3L3 -7", line=G, width=.7)


T["030315"] = lambda: arms("b", S, 3, "FIGUEIREDO - BRAGA", (blue_globe_with_gold(), 50, 21, 34), black_course(41, 5), *pair(fig_leaf_with_gold(), 18, 83, 28), (fig_leaf_with_gold(), 50, 98, 28))
T["030319"] = lambda: arms("w", B, 3, "GUALTAR", (balance_on_sword(), 50, 26, None, 52), *pair(open_book(S, R), 23, 58, 23), (c.sun(G, 16), 50, 93, 38), folds="looped")


def dolmen_mound():
    """A black mound of stones with a slab on top. 30 wide, 24 high."""
    return path("M-14 12L-15 7L-10 -3L-8 -5L4 -5.500L9 -6L15 5L14 11L8 12z", K, S, .5) + path("M-13 -5L-9 -8L-4 -9L-5 -11L8 -12L13 -10L9 -6L-8 -4z", K, S, .5) + path("M-9 8L-4 -1M3 9L6 -2", line=S, width=.5)


def nine_points_with_maize():
    field = rect(-2, -2, 104, 126, V, 0) + "".join(rect(x, y, 35, h, S, .6) for x, y, h in ((32.5, -2, 40), (-2.5, 38, 40), (67.5, 38, 40), (32.5, 78, 46)))
    return field + "".join(f'<g transform="translate({x} {y}) scale({k})">{cob(G, G)}</g>' for x, y, k in ((16, 19, 1), (84, 19, 1), (50, 58, 1), (19, 93, .9), (81, 93, .9)))


T["030322"] = lambda: arms("y", V, 3, "LAMAS - BRAGA", nine_points_with_maize(), (dolmen_mound(), 50, 19, 26), folds="looped")


def lion_with_gold_staff():
    return group(c.lion(G, K), 6, 0) + group(crosier(G), -17, 26, .72)


T["030325"] = lambda: arms("w", B, 3, "MIRE DE TIBÃES", (mitre(S, R), 50, 24, 38), (M(lion_with_gold_staff()), 28, 68, 44), (lion_with_gold_staff(), 72, 68, 44), tide(92, [S, B, S, B], 2.600, 3))


def bell_with_red_yoke():
    """A blue bell under a red yoke with blue irons. 26 wide, 50 high."""
    out = path("M-4 -25H4L6 -18L12 -8V-3H-12V-8L-6 -18z", R, width=.65) + path("M-4 -23V-2M0 -24V-2M4 -23V-2M-6 -14H6", line=B, width=1.200)
    return out + circle(0, 24, 2, B) + piece(B, [(-5, -1), (-6, 8), (-8, 16), (-12, 21)], [(-12, 21), (12, 21)], [(12, 21), (8, 16), (6, 8), (5, -1)], [(5, -1), (0, -2.500), (-5, -1)], width=.65) + path("M-9 17H9M-5.500 3H5.500", line=S, width=.6)


def pine_with_gold_cones():
    """A slender green pine, boughs turned up, cones of the field. 34 wide, 56 high."""
    out = tube([(0, 28), (0, -20)], [3, 1.500], V, .5)[0]
    for s in (-1, 1):
        for y, w in ((10, 15), (3, 15), (-4, 13), (-11, 10), (-17, 6)):
            out += tube([(0, y), (s * w * .6, y - 1), (s * w, y - 7)], [1.800, 1.400, .8], V, .45)[0]
            out += "".join(d.leaf(s * w * t, y - 1 - 5 * t * t, -90 + s * a, 7, 1.600, V, .4) for t in (.35, .65, 1) for a in (-35, 0, 40))
    out += "".join(d.leaf(0, -20, a, 9, 3, V, .4) for a in (-125, -90, -55))
    return out + "".join(f'<ellipse cx="{s * x}" cy="{y}" rx="1.700" ry="2.400" fill="{G}" stroke="{K}" stroke-width=".45"/>' for s in (-1, 1) for x, y in ((6, 6), (11, 0), (5, -2), (9, -8), (4, -12)))


T["030376"] = lambda: arms("b", G, 3, "UNIÃO DAS FREGUESIAS DE MORREIRA E TRANDEIRAS", mound(68, 84, V, 24, 38), mound(68, 84, V, 76, 38), (bell_with_red_yoke(), 50, 31, 50), *pair(pine_with_gold_cones(), 19, 43, 50), bar(84, 9, S, 2.800, 3), bar(93, 9, B, 2.800, 3), bar(102, 9, S, 2.800, 3), path("M-4 107C16 102 32 112 50 107C68 102 84 112 104 107V126H-4z", V, width=.6), (circle(0, 0, 10, R) + f'<circle r="10" fill="none" stroke="{K}" stroke-width=".7"/>' + rect(-1.500, -1.500, 3, 3, B, .5), 50, 94, 20))


def reel_of_padim():
    """A gold spinning wheel with a hub, on its foot. 22 wide, 28 high."""
    out = f'<circle cy="-3" r="9" fill="none" stroke="{K}" stroke-width="3.400"/><circle cy="-3" r="9" fill="none" stroke="{G}" stroke-width="2.200"/>' + path("M-9 -3H9M0 -12V6", line=G, width=1.300) + circle(0, -3, 3, G) + f'<circle cy="-3" r="3" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + path("M-2 7H2V11H9V14H-9V11H-2z", G, width=.55)


def book_with_cleaver():
    """A closed gold book that lies askew, over it a curved white blade with a gold grip. 34 wide, 38 high."""
    book = path("M-4 -19L15 -4L2 15L-1 17L-16 5L-15 1z", G, width=.7) + path("M-15 1L1 13L15 -4M1 13L-1 17", width=.5)
    blade = piece(S, [(-2, 10), (3, 2), (6, -8), (11, -20)], [(11, -20), (12, -8), (8, 4), (2, 12)], [(2, 12), (-2, 10)], width=.6)
    return book + blade + path("M-6 7L6 13L5 15L-7 9z", G, width=.5) + path("M-2 12L-6 21L-3 22L1 13z", G, width=.5)


T["030330"] = lambda: arms("y", V, 3, "PADIM DA GRAÇA", (recoloured(wheel_with_teeth(S, 18), "#x", K), 20, 23, 25), (reel_of_padim(), 81, 25, 28), (book_with_cleaver(), 50, 63, 38), tide(89, [S, B, S, B], 2.600, 3))


def bridge_of_palmeira():
    """A black bridge with three round arches and gold joints. From side to side."""
    out = path("M-4 -14H104V20H-4z", K, width=.3) + "".join(path(f"M{x - 13} 20V6C{x - 13} -12 {x + 13} -12 {x + 13} 6V20z", G, width=.5) for x in (16, 50, 84))
    return out + path("M-4 -10H104M-4 -14H104", line=G, width=.9) + "".join(path(f"M{x - 4} 2H{x + 4}M{x - 4} 10H{x + 4}", line=G, width=.8) for x in (33, 67))


T["030331"] = lambda: arms("g", G, 4, "PALMEIRA - BRAGA", (tropics.palm_tree(high=46, leaves=9, long=38, thick=7), 50, 36, 60), group(bridge_of_palmeira(), 0, 86), tide(98, [B, S, B, S], 2.600, 3))


def ox_cart():
    """A white cart with one solid wheel, its pole to the left. 84 wide, 34 high."""
    out = path("M-42 2H40V5.500H-42z", S, width=.6) + path("M-40 -2V8M-37 -1V8", width=.8) + path("M4 2L2 -12H38L39 2z", S, width=.65) + path("M3 -8H38.500M3.500 -4H39" + "".join(f"M{x} -14V2" for x in (2.500, 14, 26, 38)), width=.6)
    out += circle(24, 9, 12, S) + f'<circle cx="24" cy="9" r="12" fill="none" stroke="{K}" stroke-width=".8"/>' + circle(24, 9, 1.500, K)
    return out + path("M18.500 3H29.500V5H18.500zM18.500 13H29.500V15H18.500z", K, width=0)


def crossed_wheat():
    """Two gold ears that lie low and cross. 60 wide, 30 high."""
    one = turned(c.ear(G, stalk=9, beard=9, n=6), 58, -21, 11)
    return one + M(one)


T["030334"] = lambda: arms("y", B, 3, "PEDRALVA - BRAGA", (crossed_wheat(), 50, 25, None, 62), (ox_cart(), 50, 73, None, 82))


def small_cliff():
    """A black rock of three blocks. 30 wide, 36 high."""
    out = path("M-15 18L-14 9L-10 2L-8 -4L-4 -8L-3 -14L0 -18L3 -14L5 -7L8 -4L10 3L14 8L15 18z", K, S, .5)
    return out + path("M-10 2L-7 8L-8 18M-4 -8L-1 0L-2 10L0 18M5 -7L3 2L6 10L6 18M10 3L9 9", line=S, width=.6)


def pudding():
    """A gold pudding with red caramel on a red dish. 38 wide, 28 high."""
    out = path("M-19 8C-19 5 19 5 19 8C19 11 8 11 4 11.500L6 14H-6L-4 11.500C-8 11 -19 11 -19 8z", R, width=.65)
    out += path("M-14 7L-12 -9C-9 -15 9 -15 12 -9L14 7C8 9.500 -8 9.500 -14 7z", G, width=.65)
    return out + path("M-12.500 -7C-10 -16 10 -16 12.500 -7L13.400 1C12 4 10.500 2 10.500 -2C9 -5 7.500 -3 7.500 1C7 5 5 5 4.500 1C4 -3 2 -3 1.500 0C1 6 -1.500 6 -2 0C-2.500 -4 -4.500 -3 -5 1C-5.500 4 -7.500 4 -8 0C-8.500 -4 -10 -3 -10.500 0C-11.500 3 -13 2 -13.200 -1z", R, width=.5) + path("M-6 -11C-2 -13 2 -13 6 -11", line=G, width=1)


T["030336"] = lambda: arms("b", S, 3, "PRISCOS", (shell(B), 50, 20, 28), *((small_cliff(), x, 58, 35) for x in (18, 50, 82)), (pudding(), 50, 95, 28), folds="looped")


def green_iris():
    """A green flower with drooping petals between two bent leaves. 24 wide, 32 high."""
    out = tube([(0, 16), (0, -3)], [1.600, 1.600], V, .45)[0] + "".join(piece(V, [(0, 14), (s * 7, 9), (s * 12, -4)], [(s * 12, -4), (s * 10, -3)], [(s * 10, -3), (s * 6, 5), (0, 10)], width=.5) for s in (-1, 1))
    return out + piece(V, [(0, -2), (-6, -5), (-10, -3)], [(-10, -3), (-9, -11), (-4, -13)], [(-4, -13), (0, -17), (4, -13)], [(4, -13), (9, -11), (10, -3)], [(10, -3), (6, -5), (0, -2)], width=.6) + path("M0 -3C-3 -7 -3 -11 -4 -13M0 -3C3 -7 3 -11 4 -13", width=.5)


def wayside_cross():
    """A blue cross with gold edges on a stepped foot. 26 wide, 44 high."""
    return path("M-1.200 12V-10H-4.500V-12.500H-1.200V-20H1.200V-12.500H4.500V-10H1.200V12z", B, G, .7) + path("M-3 8H3L4 12L13 16V19L0 22L-13 19V16L-4 12z", B, G, .7) + path("M-13 16L0 19L13 16M0 19V22M-4 12L0 13L4 12", line=G, width=.6)


def three_cobs_with_red():
    """Three gold cobs in green husks, tied below with red. 32 wide, 44 high."""
    out = "".join(f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{cob(G, V)}</g>' for x, y, a, k in ((-8, 0, -34, .72), (8, 0, 34, .72), (0, -4, 0, .95)))
    return out + path("M-2 12L-5 22M2 12L5 22M0 12V21", line=V, width=1.600) + path("M0 14C-8 7 -13 18 -4 17M0 14C8 7 13 18 4 17", line=R, width=2.600) + circle(0, 15, 2.200, R)


T["030338"] = lambda: arms("r", S, 3, "RUILHE", (green_iris(), 50, 18, 31), *pair(wayside_cross(), 19, 61, 44), (three_cobs_with_red(), 50, 61, 44), tide(90, [B, S, B, S], 3, 2.500))
T["030354"] = lambda: arms("w", B, 3, "SEQUEIRA - BRAGA", *((tall_shell(G), x, y, 29) for x, y in ((19, 20), (81, 20), (50, 40), (19, 62), (81, 62))), (wheel_with_teeth(S, 20), 50, 92, 38), folds="looped")


T["030355"] = lambda: arms("w", V, 3, "SOBREPOSTA - BRAGA", mound(56, 88, G), (lis(S), 50, 29, 50), *(path(f"M{25} {y}C32 {y - 1.5} 40 {y + 1} 50 {y}C60 {y - 1} 68 {y + 1} 75 {y}V{y + 7}C66 {y + 6} 58 {y + 8} 50 {y + 7}C40 {y + 6} 34 {y + 8} 25 {y + 7}z", K, width=.4) for y in (72, 84, 96)))
T["030349"] = lambda: arms("r", S, 3, "BRAGA - S. VICENTE", (figures.raven(), 29, 55, 40), (M(figures.raven()), 71, 55, 40), folds="looped")


def saint_victor():
    """A young man with a halo in a green tunic with gold hems and a red mantle, one hand raised, a gold palm in the other; a curved sword leans at his side. 54 wide, 100 high."""
    skin = "#f3cda8"
    out = f'<circle cx="4" cy="-36" r="11" fill="none" stroke="{K}" stroke-width="2.700"/><circle cx="4" cy="-36" r="11" fill="none" stroke="{G}" stroke-width="1.700"/>'
    out += path("M-15 42H26V48H-15z", "#8a5a2b", width=.6) + path("M14 20L22 16L26 22V42H14z", "#a06a35", width=.6)
    out += piece(R, [(-6, -20), (-14, -8), (-13, 16), (-16, 34)], [(-16, 34), (-8, 38), (0, 34)], [(0, 34), (8, 0), (10, -18)], [(10, -18), (-6, -20)], width=.65)
    out += piece(V, [(-3, -21), (9, -20), (16, -14), (18, 0)], [(18, 0), (13, 2), (11, -4)], [(11, -4), (13, 20), (15, 38)], [(15, 38), (4, 42), (-8, 38)], [(-8, 38), (-5, 10), (-6, -14)], [(-6, -14), (-3, -21)], width=.65)
    out += path("M-8 34.500C0 39 8 38 14.700 34L15.200 38C8 42 0 42 -8.300 38.500z", G, width=.5) + strokes([(-2, 6), (-3, 34)], [(3, 4), (3, 36)], [(8, 4), (9, 35)], width=.55)
    out += piece(R, [(-6, -20), (4, -16), (12, -10)], [(12, -10), (6, 2), (-6, 8), (-16, 8)], [(-16, 8), (-17, -4), (-12, -14), (-6, -20)], width=.65) + strokes([(-10, -10), (-4, -2), (4, -4)], [(-13, -2), (-6, 3), (2, 0)], [(-6, -16), (0, -9), (8, -8)], width=.5)
    out += piece(V, [(-6, -20), (-13, -20), (-16, -30)], [(-16, -30), (-20, -29)], [(-20, -29), (-18, -14), (-8, -11)], [(-8, -11), (-6, -20)], width=.6) + piece(skin, [(-20, -29), (-21, -35), (-23, -40)], [(-23, -40), (-20, -40), (-16, -34), (-16, -30)], [(-16, -30), (-20, -29)], width=.5) + path("M-22 -39V-46L-20.500 -46V-38z", skin, width=.45)
    out += tube([(12, -6), (4, -8)], [5, 3], V, .55)[0] + circle(3, -8.500, 2.200, skin) + f'<circle cx="3" cy="-8.500" r="2.200" fill="none" stroke="{K}" stroke-width=".45"/>'
    out += f'<g transform="translate(-7 -13) rotate(-62)">{palm(G, 26, 6, 8)}</g>'
    out += piece(K, [(-1, -42), (4, -45), (9, -42), (11, -32), (12, -24)], [(12, -24), (4, -23), (-3, -25)], [(-3, -25), (-3, -34), (-1, -42)], width=.3) + piece(skin, [(1, -38), (4, -40), (8, -38)], [(8, -38), (7.500, -31), (4, -28)], [(4, -28), (1, -31), (1, -38)], width=.5) + rect(2.500, -29, 3.500, 6, skin, .4) + circle(3, -35.500, .5, K) + circle(6, -35.500, .5, K) + path("M3 -31.500H5.500", line=R, width=.7)
    out += piece(S, [(20, 18), (23, 28), (20, 38), (12, 46)], [(12, 46), (15, 36), (17, 26), (17, 18)], [(17, 18), (20, 18)], width=.55) + path("M14 16H23V18.500H14zM17.500 16V9H20V16z", G, width=.5)
    return out + "".join(path(f"M{x} 40C{x - 3} 41 {x - 5} 44 {x - 6} 46H{x + 2}V40z", skin, width=.5) + path(f"M{x - 5} 44L{x + 2} 43", line=G, width=1) for x in (-2, 10))


T["030351"] = lambda: arms("y", S, 3, "S. VICTOR", (saint_victor(), 50, 58, 104), folds="looped")


def swapped(charge, one, two):
    """The same drawing with two colours exchanged."""
    return charge.replace(f'"{one}"', '"#x"').replace(f'"{two}"', f'"{one}"').replace('"#x"', f'"{two}"')


def rail_end():
    """The end of a black rail. 22 wide, 24 high."""
    return path("M-3.500 -12H3.500L4.500 -10.500V-7L1.500 -5V6L3.500 8.500H10V12H-10V8.500H-3.500L-1.500 6V-5L-4.500 -7V-10.500z", K, width=.4)


def palm_with_knife():
    """An upright green palm, on it a white knife with a gold grip. 34 wide, 64 high."""
    out = palm(V, 66, 26, 11) + path("M-1.400 14H1.400V38H-1.400z", V, width=.5)
    return out + piece(S, [(-2, 8), (-3, -8), (-1, -22), (1, -25)], [(1, -25), (5, -14), (5, -2), (3, 8)], [(3, 8), (-2, 8)], width=.6) + path("M-5 8H6V11H-5zM-2 11H3L2 20H-1z", G, width=.55)


def red_plane():
    """A joiner's plane, red, with a black iron and gold shavings. 48 wide, 18 high."""
    out = path("M-24 9L-18 0H-8L-4 3L2 -1H12L14 -3V0H23V9z", R, width=.65) + path("M3 1L10 -8L13 -6L7 2z", K, width=.4)
    curl = "M1 2C-4 -6 -14 -8 -15 -2C-15 2 -9 2 -9 -1M2 1C-2 -10 -12 -13 -17 -7M-1 1C-3 6 -9 6 -10 3"
    return out + path(curl, line=K, width=2.600) + path(curl, line=G, width=1.700)


T["030356"] = lambda: arms("r", S, 3, "TADIM - BRAGA", (palm_with_knife(), 50, 38, 66), *pair(rail_end(), 18, 47, 25), (red_plane(), 50, 94, None, 48))


def red_footbridge():
    """A red footbridge that hangs between four posts on black ropes. From side to side."""
    out = path("M-4 1C30 8 70 8 104 1M-4 6C30 13 70 13 104 6", line=K, width=.9)
    out += path("M-4 17C30 23 70 23 104 17V24C70 30 30 30 -4 24z", R, width=.65) + path("".join(f"M{x} {25 + 4.4 * math.sin(math.pi * x / 100):.1f}l5 -4.500" for x in range(1, 98, 7)), width=.5)
    return out + "".join(path(f"M{x - 1.200} {y}H{x + 1.200}V50H{x - 1.200}z", R, width=.5) for x, y in ((17, 0), (24, 4), (76, 4), (84, -2))) + path("M17 22H24M76 22H84", line=R, width=1.500)


T["030357"] = lambda: arms("b", S, 3, "TEBOSA", (blue_globe_with_gold(True), 50, 34, 52), group(red_footbridge(), 0, 66))


def gold_dolmen():
    """Three standing stones under a broad flat one, all gold with dark folds. 34 wide, 30 high."""
    out = "".join(path(p, G, width=.6) for p in ("M-11 -6L-5 -6L-6 14L-12 13z", "M-1 -6L5 -6L6 13L0 14z", "M8 -6L13 -6L16 12L10 13z"))
    return out + path("M-9 -4L-9 11M2 -4L3 11M11 -4L13 10", width=.5) + piece(G, [(-17, -7), (-10, -13), (2, -15), (14, -12), (17, -8)], [(17, -8), (10, -5), (-6, -5), (-17, -7)], width=.65) + strokes([(-12, -9), (0, -11), (13, -9)], [(-4, -7), (6, -8)], width=.5)


T["030601"] = lambda: arms("w", B, 3, "ANTAS - ESPOSENDE", (mitre(S, R), 50, 24, 42), *pair(gold_dolmen(), 25, 70, 34))


def saint_marina():
    """A woman in a long robe and mantle in gold lines, a palm in one hand, a sword before her. 34 wide, 88 high."""
    out = piece(G, [(-7, -29), (-15, -18), (-16, 0), (-13, 22), (-15, 40)], [(-15, 40), (0, 44), (15, 40)], [(15, 40), (12, 20), (16, -4), (14, -20), (7, -29)], [(7, -29), (0, -31), (-7, -29)], width=.7)
    out += piece(G, [(-4, -42), (0, -44), (5, -42), (6, -35), (3, -30)], [(3, -30), (-3, -30), (-5, -36), (-4, -42)], width=.6) + path("M-3 -38C-1 -41 3 -41 4 -37M-1 -36H-.5M2 -36H2.500M0 -33H2M-6 -37C-7 -31 -6 -28 -8 -27M6 -37C8 -31 6 -28 8 -27", width=.6)
    out += strokes([(-7, -28), (0, -22), (7, -28)], [(-15, -12), (-8, -4), (-6, 14), (-9, 40)], [(14, -14), (4, -2), (1, 18), (3, 42)], [(-2, 6), (-4, 24), (-3, 42)], [(8, 4), (8, 22), (9, 41)], [(-12, 4), (-11, 24), (-12, 40)], [(12, 4), (11, 22), (12, 39)], width=.6)
    out += path("M-9 -14L-6.500 -14V26L-7.700 30L-9 26zM-13 -14H-2V-11.500H-13zM-8.700 -20H-6.700V-14H-8.700z", G, width=.55) + circle(-7.700, -14, 2.300, G) + f'<circle cx="-7.700" cy="-14" r="2.300" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + f'<g transform="translate(8 -18) rotate(12)">{palm(G, 30, 5, 9)}</g>' + circle(6, -7, 2.300, G) + f'<circle cx="6" cy="-7" r="2.300" fill="none" stroke="{K}" stroke-width=".5"/>'


T["030608"] = lambda: arms("Q by", B, 4, "FORJÃES", (saint_marina(), 50, 45, 80), *pair(c.ear(G, stalk=16, beard=16, n=8), 17, 42, 62), bar(94, 7, S, 2.600, 3), bar(108, 7, S, 2.600, 3), folds="looped")


def ferry_of_lago():
    """A long gold boat with a flat roof on thin posts. 84 wide, 28 high."""
    out = piece(G, [(-42, 4), (-20, 5), (20, 4), (42, 1)], [(42, 1), (40, 9), (30, 13)], [(30, 13), (-10, 14), (-34, 11)], [(-34, 11), (-42, 4)], width=.7) + strokes([(-38, 7.500), (-10, 10), (20, 9), (41, 5)], width=.6)
    out += "".join(path(f"M{x} -8V5", line=K, width=1.900) + path(f"M{x} -8V5", line=G, width=1) for x in range(-30, 38, 8))
    return out + path("M-34 -12L39 -4V-1L-34 -9z", G, width=.6)


T["030610"] = lambda: arms("w", V, 3, "GEMESES", bar(49, 9, S, 2.400, 3), bar(58, 9, B, 2.400, 3), bar(67, 9, S, 2.400, 3), (ferry_of_lago(), 50, 53, None, 82))


# Celorico de Basto
def walking_lion_with_palm(fill=G, claws=R, leaf=S):
    """A lion that walks to the left, a palm in its raised paw. 74 wide, 50 high."""
    lion = lion_that_walks().replace(f'"{R}"', '"#x"').replace(f'"{S}"', f'"{fill}"').replace('"#x"', f'"{claws}"')
    return f'<g transform="translate(-28 -31) rotate(-8)">{palm(leaf, 32, 7, 9)}</g>' + lion


def gold_maize_red_cob():
    """A gold maize plant with one red cob, seven leaves and a tassel. 32 wide, 58 high."""
    out = tube([(0, 28), (0, 6), (0, -14)], [3, 2.600, 1.800], G, .5)[0] + "".join(turned(path("M0 0L-.8 -7L0 -14L.8 -7z", G, width=.45), a, 0, -13) for a in (-50, -26, 0, 26, 50))
    for s, y, x, up in ((-1, 20, 13, 6), (1, 18, 14, 4), (-1, 6, 14, -6), (1, 2, 14, -10)):
        out += piece(G, [(0, y), (s * x * .4, up), (s * x * .8, up - 1), (s * (x + 1), up + 12)], [(s * (x + 1), up + 12), (s * x * .7, up + 5), (s * x * .4, y - 2), (0, y + 4)], width=.5)
    return out + f'<g transform="translate(-6 2) rotate(-24) scale(.66)">{cob(R, G)}</g>'


T["030501"] = lambda: arms("y", B, 3, "AGILDE", (walking_lion_with_palm(), 50, 21, None, 58), *pair(recoloured(thick_millstone(), "#x", K).replace(f'height="6" fill="{K}"', f'height="6" fill="{B}"'), 21, 57, 30), (gold_maize_red_cob(), 50, 85, 52))


def castle_of_arnoia():
    """A gold keep behind a wall with two low towers; black joints, red gate and lights. 70 wide, 64 high."""
    out = path("M-14 0V-27H-11V-32H-7V-27H-3.500V-32H3.500V-27H7V-32H11V-27H14V0z", G, width=.7)
    out += path("M-35 32L-34 4L-36 2V-4L-34 -7L-32 -4L-30 -7L-28 -4L-26 -7L-24 -4L-22 -7L-20 -4V0L-18 -3L-15 0L-12 -3L-9 0L-6 -3L-3 0L0 -3L3 0L6 -3L9 0L12 -3L15 0L18 -3L20 0V-4L22 -7L24 -4L26 -7L28 -4L30 -7L32 -4L34 -7L36 -4V2L34 4L35 32z", G, width=.7)
    lines = "".join(f"M-14 {y}H14" for y in range(-22, 0, 5)) + "".join(f"M{x} {y}v5" for i, y in enumerate(range(-27, 0, 5)) for x in range(-10 + i % 2 * 4, 14, 8)) + "".join(f"M-34.500 {y}H34.500" for y in range(4, 32, 5)) + "".join(f"M{x} {y}v5" for i, y in enumerate(range(4, 29, 5)) for x in range(-30 + i % 2 * 4, 34, 8))
    return out + path(lines + "M-20 0V32M20 0V32", width=.5) + path("M-8 32V20C-8 10 8 10 8 20V32z", R, width=.6) + "".join(rect(s * 27 - 1.500, 9, 3, 9, R, .45) for s in (-1, 1)) + rect(-4, -10, 8, 9, R, .5)


T["030502"] = lambda: arms("y", V, 3, "ARNÓIA", (lamb_with_banner_and_halo(), 50, 25, 40), (castle_of_arnoia(), 50, 80, None, 66), folds="looped")


def lamb_with_banner_and_halo():
    """A white lamb, a gold halo behind its head, a gold staff with a white flag and a red cross. 40 wide, 42 high."""
    staff = path("M-12 20L8 -22", line=K, width=2.400) + path("M-12 20L8 -22", line=G, width=1.500) + path("M3 -20.500L11 -17", line=G, width=1.500)
    flag = piece(S, [(6, -17), (13, -15), (18, -8), (17, 0)], [(17, 0), (13, -4), (9, -2)], [(9, -2), (8, -9), (3, -11)], [(3, -11), (6, -17)], width=.5) + path("M5 -14C11 -12 14 -8 14.500 -3M12 -14L8 -7", line=R, width=1.100)
    return staff + flag + group(lamb_with_banner_halo(), 0, 4)


T["030523"] = lambda: arms("y", K, 3, "UNIÃO DAS FREGUESIAS DE BRITELO, GÉMEOS E OURILHE", bar(44, 8, S, 2.200, 3), bar(52, 8, B, 2.200, 3), bar(60, 8, S, 2.200, 3), *pair(bunch(P, G), 24, 20, 32), (bunch(P, G), 50, 92, 34))


def crossed_black_hoes():
    """Two black hoes on blue handles, crossed. 74 wide, 32 high."""
    one = turned(M(path("M-1.700 -36H1.700V34H-1.700z", B, width=.5) + path("M-2.700 -39H2.700V-30H-2.700z", B, width=.5) + path("M2 -37L6 -36L17 -40L19 -28L6 -30L2 -31z", K, S, .45)), -64)
    return one + M(one)


T["030524"] = lambda: arms("r", S, 3, "UNIÃO DAS FREGUESIAS DE CAÇARILHE E INFESTA", mound(78, 112, V), (sails(R, R), 50, 26, 44), (crossed_black_hoes(), 50, 62, None, 72))


def vine_with_roots():
    """A green vine: a short trunk, two boughs full of leaves, four purple bunches, roots. 72 wide, 42 high."""
    out = tube([(0, 20), (1, 8), (0, 0)], [5, 4, 4], V, .55)[0] + "".join(tube([(0, 18), (s * 6, 20), (s * 13, e)], [2.600, 1.700, .6], V, .45)[0] for s in (-1, 1) for e in (19, 23))
    out += "".join(tube([(0, 3), (s * 10, -8), (s * 22, -9), (s * 32, -4)], [3.500, 2.800, 2, 1.200], V, .5)[0] for s in (-1, 1))
    out += "".join(f'<g transform="translate({s * x} {y}) scale(.5)">{bunch(P, V)}</g>' for s in (-1, 1) for x, y in ((14, 6), (30, 6)))
    return out + "".join(f'<g transform="translate({s * x} {y}) rotate({s * a}) scale(.68)">{c.vine_leaf(V)}</g>' for s in (-1, 1) for x, y, a in ((6, -6, -10), (12, -9, 20), (19, -9, -5), (26, -9, 25), (32, -5, 55), (22, -4, 100)))


T["030525"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS DE CANEDO DE BASTO E CORGO", (book_open_red(), 50, 21, None, 46), *(bar(43 + i * 6, 6, col, 1.800, 5) for i, col in enumerate((B, S, B, S, B))), (vine_with_roots(), 50, 91, None, 68))


def book_open_red():
    """An open white book with lines, its red cover showing below. 46 wide, 28 high."""
    out = path("M-22 -9L-24 13H-3C-1 15 1 15 3 13H24L22 -9z", R, width=.65)
    out += "".join(piece(S, [(0, -8), (s * 8, -13), (s * 20, -11)], [(s * 20, -11), (s * 22, 9)], [(s * 22, 9), (s * 8, 7), (0, 12)], [(0, 12), (0, -8)], width=.65) for s in (-1, 1))
    return out + "".join(strokes([(s * 3, y + 1), (s * 9, y - 2), (s * 18.500, y - 1)], width=.45) for s in (-1, 1) for y in (-6, -2, 2, 6))


def disc_of_mill(hole=V):
    """A white millstone from the front. 40 wide."""
    return circle(1.500, 0, 19.500, S) + f'<circle cx="1.500" r="19.500" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(-.5, 0, 18.500, S) + f'<circle cx="-.5" r="18.500" fill="none" stroke="{K}" stroke-width=".6"/>' + rect(-3, -3, 6, 6, hole, .6)


T["030510"] = lambda: arms("y", V, 3, "FERVENÇA", (disc_of_mill(), 50, 57, 36), *((c.vine_leaf(G), x, y, 32) for x, y in ((21, 25), (79, 25), (50, 97))), folds="looped")
T["030515"] = lambda: arms("g", G, 3, "MOREIRA DO CASTELO - CELORICO DE BASTO", (c.castle(B, S), 50, 28, 46), (mulberry_tree(), 50, 84, 56))


def mulberry_tree():
    """A green tree: a broad round crown of single leaves on many boughs, roots. 62 wide, 54 high."""
    out = tube([(0, 24), (0, 10), (0, -4)], [5, 4, 3], V, .5)[0] + "".join(tube([(0, 23), (s * 6, 24), (s * 13, e)], [2.600, 1.700, .6], V, .4)[0] for s in (-1, 1) for e in (24, 28))
    boughs = [[(0, 10), (s * 12, 4), (s * 27, 5)] for s in (-1, 1)] + [[(0, 6), (s * 10, -4), (s * 24, -8)] for s in (-1, 1)] + [[(0, 0), (s * 6, -12), (s * 14, -21)] for s in (-1, 1)] + [[(0, 0), (0, -12), (0, -24)]]
    leaves = ""
    for b in boughs:
        out += tube(b, [2.400, 1.600, .8], V, .4)[0]
        way = figures.soft(b, 7)
        for i in range(4, len(way), 2):
            (x0, y0), (x, y) = way[i - 1], way[i]
            a = math.degrees(math.atan2(y - y0, x - x0))
            leaves += "".join(d.leaf(x, y, a + t, 7, 3.800, V, .4) for t in (-60, 55))
        leaves += d.leaf(*way[-1], a, 7.500, 4, V, .4)
    return out + leaves


def shotgun():
    """A black hunting gun with white lines, its muzzle to the left. 76 wide, 14 high."""
    out = path("M-38 -5H6L10 -6L16 -5L20 -2H28L38 -1V8L22 3.500L16 1H6L-10 -.5H-38z", K, S, .5) + path("M8 1C8 5 14 5 14 1", line=K, width=1.100)
    return out + path("M-37 -2.700H6M9 -4.500V.5M12 -8L14 -5", line=S, width=.6) + path("M11 -5L13 -9", line=K, width=1.300)


def red_hunting_horn():
    """A red horn with black bands and a black tie. 38 wide, 32 high."""
    out = piece(R, [(-19, -10), (-13, -2), (-6, 5), (4, 7), (12, 3), (16, -9)], [(16, -9), (19, -9)], [(19, -9), (17, 6), (8, 13), (-4, 13)], [(-4, 13), (-12, 8), (-4, -2), (-5, -12)], [(-5, -12), (-12, -8), (-19, -10)], width=.65)
    out += f'<ellipse cx="-12" cy="-11.500" rx="7.500" ry="2.700" fill="{R}" stroke="{K}" stroke-width=".7" transform="rotate(-6 -12 -11)"/>' + path("M14 -10H21V-7.500H14z", K, width=.3)
    return out + path("M-2 5L-3 13.500L7 13.500L5 6z", K, S, .4) + path("M-1 13C-5 17 -6 20 -9 21M4 13C6 17 9 18 11 21", line=K, width=2) + path("M0 13C0 17 -1 19 -2 21M3 13C3 17 4 19 5 21", line=K, width=1.300)


T["030520"] = lambda: arms("g", G, 3, "BASTO - S. CLEMENTE", *pair(bunch(P, V), 20, 23, 32), (shotgun(), 50, 57, None, 76), (red_hunting_horn(), 50, 92, 32))


def perfume_flask():
    """A red turned flask with a lid on a broad foot. 34 wide, 56 high."""
    out = path("M-5 -26C-5 -29 5 -29 5 -26L4 -22H-4z", R, width=.6) + path("M-12 -19C-12 -23 12 -23 12 -19L13 -14C12 -11 -12 -11 -13 -14z", R, width=.65)
    out += path("M-11 -12H11L7 3H-7z", R, width=.65) + path("M-12 3C-12 1 12 1 12 3V6C12 8.500 -12 8.500 -12 6z", R, width=.6) + path("M-8 8H8L7 17H-7z", R, width=.6) + path("M-17 21C-17 15 17 15 17 21V24C17 29 -17 29 -17 24z", R, width=.65)
    return out + path("M-17 21C-15 25 15 25 17 21M-12.500 -16C-8 -14 8 -14 12.500 -16M-5 -11L-3.500 2M5 -11L3.500 2M0 -11V2M-12 4C-8 6 8 6 12 4", width=.5)


T["030521"] = lambda: arms("r", G, 3, "VALE DE BOURO", path("M-4 -4L50 118L-4 130z", K, width=.6) + path("M104 -4L50 118L104 130z", K, width=.6), (perfume_flask(), 50, 38, 58))


def camellia():
    """A red heraldic flower, gold in its middle, green leaves at its corners. 26 wide."""
    out = "".join(turned(d.leaf(0, -7, -90, 8, 4, V, .45), a) for a in range(0, 360, 60))
    out += "".join(turned(path("M0 0C-6 -4 -5 -11 0 -10.500C5 -11 6 -4 0 0z", R, width=.5), a) for a in range(30, 390, 60)) + "".join(turned(path("M0 0C-4 -3 -3 -7 0 -6.500C3 -7 4 -3 0 0z", R, width=.45), a) for a in range(0, 360, 72))
    return out + circle(0, 0, 2.300, G) + f'<circle r="2.300" fill="none" stroke="{K}" stroke-width=".45"/>'


T["030527"] = lambda: arms("Q yg", G, 4, "UNIÃO DAS FREGUESIAS DE VEADE, GAGOS E MOLARES", path("M-10 -4L8 -14L50 40L92 -14L110 -4L63 56L110 116L92 126L50 72L8 126L-10 116L37 56z", V, width=.7), *((camellia(), x, y, 23) for x, y in ((50, 17), (16, 56), (84, 56), (50, 96))), *((c.vine_leaf(S), x, y, 19) for x, y in ((17, 15), (83, 15), (50, 56), (18, 93), (82, 93))))


def red_cord_frame():
    """A twisted red cord that follows the edge of the shield, a knot above and one below."""
    line = [(50, 8)] + [(x, 8) for x in range(56, 90, 5)] + [(91, 9)] + [(91, y) for y in range(14, 74, 5)] + [(90, 80), (87, 87), (82, 93), (76, 97), (69, 100), (62, 102.500), (56, 104), (50, 105)]
    line = line + [(100 - x, y) for x, y in line[::-1]]
    way = "M" + "L".join(f"{x} {y}" for x, y in line)
    out = path(way, line=K, width=4.600) + path(way, line=R, width=3.400)
    for (x0, y0), (x1, y1) in zip(line, line[1:]):
        long = math.hypot(x1 - x0, y1 - y0)
        for t in (0, .5):
            if long:
                u, v = (x1 - x0) / long, (y1 - y0) / long
                x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                out += path(f"M{x - 1.7 * v - u:.1f} {y + 1.7 * u - v:.1f}L{x + 1.7 * v + u:.1f} {y - 1.7 * u + v:.1f}", width=.5)
    knot = path("M-7 -3C-4 -6 4 -6 7 -3V3C4 6 -4 6 -7 3z", R, width=.6) + path("M-3 4L-7 9L-4 10L0 5L4 10L7 8L3 4z", R, width=.55) + path("M-4 -4.500L-1 5M1 -5L4 4", width=.5)
    return out + group(knot, 50, 8) + group(knot, 50, 105)


def black_dolmen():
    """A black slab on three stones. 36 wide, 22 high."""
    return path("M-15 -2H-8L-7 9L-10 11H-17L-18 4zM10 -2H16L18 8L16 10H8L7 3zM-5 -2H-1L-1 6L-5 7z", K, S, .4) + path("M-18 -9L-14 -11L16 -11L19 -7L18 -3L-16 -2L-18 -5z", K, S, .4)


T["030615"] = lambda: arms("g", S, 3, "VILA CHÃ - ESPOSENDE", red_cord_frame(), *pair(pine_of_roriz_green(), 24, 33, 33), (pine_of_roriz_green(), 50, 84, 33), (black_dolmen(), 50, 57, 22))


def pine_of_roriz_green():
    return recoloured(pine_of_roriz(), G, V)


# Esposende
T["030622"] = lambda: arms("y", B, 3, "BELINHO", (c.star(6, G), 50, 57, 58), *((c.bee(G, K), x, y, 17) for x, y in ((11, 13), (50, 13), (89, 13), (11, 48), (89, 48), (15, 84), (85, 84), (50, 107))), folds="looped")


def stone_tower_with_red():
    """A white tower on a broader foot, black joints, red door and two slits. 46 wide, 54 high."""
    out = path("M-14 6V-14H-17V-26H-13V-22.500H-9.500V-26H-5V-22.500H-2V-26H2.500V-22.500H6V-26H10V-22.500H13V-26H17V-14H14V6H18L18.500 15H23V27H-23V15H-18.500L-18 6z", S, width=.7)
    lines = "M-17 -18H17M-17 -14H17" + "".join(f"M-14 {y}H14" for y in (-9, -4, 1)) + "M-18 6H18M-18.500 10.500H18.500M-23 15H23M-23 19H23M-23 23H23"
    lines += "".join(f"M{x} {y}v{h}" for y, h, xs in ((-18, 4, (-11, -4, 3, 10)), (-14, 5, (-8, 0, 8)), (-9, 5, (-11, -4, 4, 11)), (-4, 5, (-8, 0, 8)), (1, 5, (-11, -4, 4, 11)), (6, 4.5, (-13, -6, 6, 13)), (10.5, 4.5, (-15, -8, 8, 15)), (15, 4, (-18, -11, 11, 18)), (19, 4, (-15, -8, 8, 15)), (23, 4, (-18, -11, 11, 18))) for x in xs)
    return out + path(lines, width=.5) + path("M-5 27V18C-5 11 5 11 5 18V27z", R, width=.6) + "".join(rect(s * 7 - 1.500, -10, 3, 10, R, .45) for s in (-1, 1))


def ears_tied_gold():
    """Three gold ears, spread and tied. 28 wide, 34 high."""
    return "".join(turned(c.ear(G, stalk=14, beard=4, n=6), a, 0, 10) for a in (-24, 24, 0)) + path("M-3 10H3V12.500H-3z", G, width=.45)


T["030623"] = lambda: arms("w", V, 3, "CURVOS - ESPOSENDE", (ears_tied_gold(), 20, 25, 34), (bunch(P, G), 80, 24, 34), (stone_tower_with_red(), 50, 65, 60))


def tall_flames(fill=G, inner=R):
    """Tall gold flames with red tongues. """
    out = piece(fill, [(-10, 12), (-14, 4), (-10, -4)], [(-10, -4), (-9, 1), (-6, 2)], [(-6, 2), (-8, -8), (-2, -17)], [(-2, -17), (-2, -8), (2, -5)], [(2, -5), (4, -9), (8, -13)], [(8, -13), (7, -5), (12, 0)], [(12, 0), (13, 7), (9, 12)], [(9, 12), (-10, 12)], width=.6)
    return out + "".join(piece(inner, [(x, 12), (x - 2.500, 5), (x + 1, y)], [(x + 1, y), (x + 1, 4), (x + 3, 12)], [(x + 3, 12), (x, 12)], width=.4) for x, y in ((-7, 0), (-2, -7), (4, -2)))


def tower_with_fire():
    """A white tower that ends in an iron basket full of flames. 26 wide, 76 high."""
    out = group(tall_flames(), 0, -24, 1.050)
    out += path("M-8.500 -14V-4M-4 -14V-4M0 -14V-4M4 -14V-4M8.500 -14V-4M-9.500 -13C-5 -11 5 -11 9.500 -13", line=R, width=1.500)
    out += path("M-9 0H9L11 38H-11z", S, width=.7) + path("M-10.500 -4H10.500V0H-10.500z", S, width=.6)
    return out + path("".join(f"M{-9 - i * .3:.1f} {5 + i * 5}H{9 + i * .3:.1f}" for i in range(7)) + "".join(f"M{x} {i * 5}v5" for i in range(8) for x in ((-3, 4) if i % 2 else (-6, 0, 6))), width=.45) + path("M-4 38V28C-4 23 4 23 4 28V38z", K, width=.4) + path("M-3 8H3V13C3 15.500 0 16.500 0 16.500C0 16.500 -3 15.500 -3 13z", S, width=.55)


def white_sea_horse():
    """The fore part of a white horse on a curled tail of a fish with black scales; it looks to the right. 32 wide, 56 high."""
    tail = [(-4, 4), (-7, 14), (-2, 24), (7, 25), (11, 17), (8, 11)]
    out = tube(tail, [12, 11, 8, 6, 4, 2.500], S, .65)[0] + piece(S, [(8, 12), (3, 7), (4, 1)], [(4, 1), (8, 5), (9, 6)], [(9, 6), (13, 3), (17, 4)], [(17, 4), (14, 10), (8, 12)], width=.55)
    out += "".join(path(f"M{x} {y}q2 2 4 0", line=K, width=1) for x, y in ((-8, 6), (-4, 9), (-9, 11), (-6, 14), (-8, 18), (-4, 20), (-3, 24), (2, 23), (5, 25), (7, 20)))
    out += piece(S, [(-11, 8), (-12, -4), (-8, -16)], [(-8, -16), (-6, -24), (-1, -28)], [(-1, -28), (5, -25), (11, -19)], [(11, -19), (10, -16), (4, -18)], [(4, -18), (3, -12), (7, -4)], [(7, -4), (4, 6), (-2, 10), (-11, 8)], width=.7)
    out += piece(S, [(4, -8), (10, -9), (13, -4)], [(13, -4), (11, -1)], [(11, -1), (9, -5), (4, -2)], [(4, -2), (4, -8)], width=.55) + piece(S, [(4, 0), (11, 0), (13, 6)], [(13, 6), (10, 7)], [(10, 7), (8, 4), (3, 6)], [(3, 6), (4, 0)], width=.55)
    return out + path("M-1 -28L-2 -32L2 -28M-6 -22L-11 -21L-8 -17L-13 -15L-9 -11L-14 -8L-10 -5", S, width=.5) + circle(4, -22.500, .8, K)


T["030625"] = lambda: arms("w", B, 4, "FÃO", (tower_with_fire(), 50, 41, 76), (white_sea_horse(), 20, 49, 56), (M(white_sea_horse()), 80, 49, 56), tide(78, [S, V, S, V, S], 3, 3))


def mitre_of_gandra():
    """A white mitre with green stones, lined with gold, over two crossed gold crosiers. 86 wide, 62 high."""
    staff = turned(group(crosier(G), 0, 54, 1.250), 48)
    front = piece(S, [(-10, 6), (-12, -6), (-7, -16), (0, -20)], [(0, -20), (7, -16), (12, -6), (10, 6)], [(10, 6), (0, 8), (-10, 6)], width=.7) + path("M-10 6C-4 9 4 9 10 6V9C4 12 -4 12 -10 9z", G, width=.55) + path("M-2 -17V7M2 -17V7M-10.500 1C-4 4 4 4 10.500 1", width=.5)
    front += "".join(rect(-1.300, y, 2.600, 3, V, .35) for y in (-14, -8, -2)) + "".join(rect(x, 2.500, 2.200, 2.200, V, .35) for x in (-7.500, 5.300))
    lap = piece(G, [(-9, 9), (-15, 10), (-20, 7), (-26, 13)], [(-26, 13), (-27, 20)], [(-27, 20), (-22, 20)], [(-22, 20), (-20, 13), (-14, 15), (-7, 11)], [(-7, 11), (-9, 9)], width=.55)
    return staff + M(staff) + group(lap + M(lap) + front, 0, -10, 1.150)


T["030626"] = lambda: arms("y", R, 3, "GANDRA - ESPOSENDE", (mitre_of_gandra(), 50, 42, None, 88), tide(85, [S, B, S, B, S], 2.800, 3))


def strutting_cock():
    """A black cock that struts to the left; comb, wattles, beak and legs red. 32 wide, 40 high."""
    out = path("M-3 8L-6 18M4 8L3 18", line=R, width=2) + path("M-6 18L-11 17M-6 18L-8 21M-6 18L-2 19M3 18L-2 19M3 18L1 22M3 18L7 19", line=R, width=1.400)
    out += piece(K, [(-9, -14), (-4, -13), (-1, -5), (6, -3)], [(6, -3), (8, -12), (13, -14)], [(13, -14), (17, -9), (16, 2)], [(16, 2), (13, -4), (11, 2), (8, 9)], [(8, 9), (0, 12), (-8, 7), (-10, -2)], [(-10, -2), (-9, -8), (-9, -14)], width=.4)
    out += path("M-9 -14C-13 -17 -11 -19 -9 -17C-10 -21 -7 -21 -6 -18C-6 -21 -3 -20 -4 -17L-4 -13z", R, width=.4) + path("M-9.500 -13L-14 -11L-9.500 -10.500z", R, width=.4) + path("M-9.500 -10C-12 -8 -11 -4 -9 -5C-8 -7 -8 -9 -9.500 -10z", R, width=.4)
    return out + circle(-7, -12.500, .7, S) + strokes([(-2, 0), (4, 5), (9, 0)], [(10, -9), (12, -3)], [(13, -11), (15, -4)], line=S, width=.5)


def book_with_red_knife():
    """An open white book, bound in red; a red knife with a black grip lies on it. 46 wide, 26 high."""
    blade = piece(R, [(-8, 7), (0, -4), (17, -13)], [(17, -13), (12, -2), (-2, 9)], [(-2, 9), (-8, 7)], width=.55) + path("M-7 6L-3 9L-10 17L-14 14z", K, S, .4)
    return book_open_red() + blade


T["030627"] = lambda: arms("g", S, 3, "MAR - ESPOSENDE", *(bar(y, 9, V, 2.800, 2.500) for y in (15, 33, 51, 69, 87, 105)), path("M50 0L76 122H24z", G, width=.7), (strutting_cock(), 51, 60, 34), (book_with_red_knife(), 50, 97, None, 40))


def green_balance_red_sword():
    """A green balance on an upright flaming red sword with a black grip. 74 wide, 92 high."""
    blade = "M-3.500 26" + "".join(f"C{-6 if i % 2 else -1.5} {26 - i * 10 - 4} {-6 if i % 2 else -1.5} {26 - i * 10 - 6} -3.500 {26 - i * 10 - 10}" for i in range(6)) + "L0 -40L3.500 -34" + "".join(f"C{1.5 if i % 2 else 6} {-34 + i * 10 + 4} {1.5 if i % 2 else 6} {-34 + i * 10 + 6} 3.500 {-34 + i * 10 + 10}" for i in range(6)) + "z"
    out = path(blade, R, width=.6) + path("M-14 22C-10 30 10 30 14 22L15 27C10 34 -10 34 -15 27zM-2.500 31H2.500L3 44H-3zM-4 44H4V48H-4z", K, S, .4)
    out += piece(V, [(-32, -30), (-20, -35), (-8, -33), (0, -36)], [(0, -36), (8, -33), (20, -35), (32, -30)], [(32, -30), (20, -31), (8, -29), (0, -32)], [(0, -32), (-8, -29), (-20, -31), (-32, -30)], width=.55) + f'<circle cy="-41" r="4" fill="none" stroke="{K}" stroke-width="2.700"/><circle cy="-41" r="4" fill="none" stroke="{V}" stroke-width="1.700"/>'
    for s in (-1, 1):
        out += path(f"M{s * 31} -30L{s * 23} -8M{s * 31} -30L{s * 39} -8M{s * 31} -30V-7", line=K, width=.9) + path(f"M{s * 31 - 10} -8H{s * 31 + 10}C{s * 31 + 7} -2 {s * 31 - 7} -2 {s * 31 - 10} -8z", V, width=.6)
    return out


T["030628"] = lambda: arms("b", G, 3, "MARINHAS - ESPOSENDE", (green_balance_red_sword(), 50, 49, None, 72), (swap_green_blue(green_ring_wheel()), 19, 74, 30), (turned(path("M0 -14L-14 10L4 14z", S, width=.65) + path("M0 -14L14 8L4 14z", S, width=.65), 4), 81, 73, 27), tide(101, [B, S, B, S], 2, 4))


def swap_green_blue(charge):
    return charge.replace(f'"{V}"', f'"{B}"')


def black_tower_gold_joints():
    """A black tower that widens to its foot, joints, door and slits of gold, a red flame above. 36 wide, 92 high."""
    out = group(piece(R, [(-7, 12), (-14, 6), (-11, -4)], [(-11, -4), (-8, 1), (-6, 1)], [(-6, 1), (-8, -8), (-4, -16)], [(-4, -16), (-1, -8), (3, -5)], [(3, -5), (5, -9), (8, -11)], [(8, -11), (8, -4), (12, 1)], [(12, 1), (13, 8), (6, 12)], [(6, 12), (-7, 12)], width=.6) + strokes([(-6, 8), (-7, 3), (-2, 0)], [(1, 9), (4, 4), (2, -2)], line=S, width=1), 0, -31)
    out += path("M-15 -4V-16H-11V-12.500H-7.500V-16H-3.500V-12.500H3.500V-16H7.500V-12.500H11V-16H15V-4L12 0L16 44H-16L-12 0z", K, width=.4)
    lines = "M-15 -8H15M-15 -4H15M-12 0H12" + "".join(f"M{-12 - i * .45:.1f} {5 + i * 5}H{12 + i * .45:.1f}" for i in range(8)) + "".join(f"M{x} {i * 5}v5" for i in range(9) for x in ((-7, 0, 7) if i % 2 else (-10, -3.5, 3.5, 10)))
    return out + path(lines, line=G, width=.7) + path("M-4.500 44V32C-4.500 26 4.500 26 4.500 32V44z", G, width=.4) + "".join(rect(s * 6 - 1.200, 4, 2.400, 9, G, .3) for s in (-1, 1))


T["030629"] = lambda: arms("g", S, 3, "PALMEIRA DE FARO", mound(88, 108, V), (black_tower_gold_joints(), 50, 48, 90), (turned(palm(V, 78, 27, 11), 6), 18, 46, 76), (turned(M(palm(V, 78, 27, 11)), -6), 82, 46, 76))


# Guimarães
T["030801"] = lambda: arms("b", S, 3, "ALDÃO", mound(44, 80, V), (walking_lion_with_palm(R, R, V), 50, 23, None, 50), tide(78, [S, B, S, B, S], 3, 2.500))
T["030804"] = lambda: arms("w", V, 3, "AZURÉM - GUIMARÃES", path("M36 8H64V24C64 32 57 36 50 39C43 36 36 32 36 24z", S, width=.7) + path("M47 8H53V20H64V26H53V38L50 39L47 38V26H36V20H47z", B, width=.4), (book_open_red(), 50, 57, None, 58), (wheel_with_teeth(G, 14), 50, 94, 36))


def white_boat_with_oar():
    """A white rowing boat with black lines and one oar. 80 wide, 24 high."""
    out = piece(S, [(-40, -10), (0, -11), (40, -9)], [(40, -9), (32, 4), (24, 9)], [(24, 9), (0, 11), (-24, 9)], [(-24, 9), (-34, 2), (-40, -10)], width=.7) + piece(K, [(-34, -8.500), (0, -9.500), (35, -8)], [(35, -8), (0, -3.500), (-34, -8.500)], width=.4)
    out += strokes([(-38, -7), (-20, -1), (0, 1), (20, -1), (39, -6)], [(-33, 1), (-14, 5), (12, 5), (32, 2)], width=.5) + path("M-6 -9V-4M8 -9V-4", line=S, width=1.400)
    return out + turned(path("M-12 -1H22V1H-12z", S, width=.55) + path("M22 -1C26 -3 34 -3 36 0C34 3 26 3 22 1z", S, width=.55), 25, 0, -7)


T["030806"] = lambda: arms("w", V, 3, "BARCO - GUIMARÃES", *pair(water_wheel(S), 19, 22, 28), (disc_of_mill(V), 50, 22, 24), (white_boat_with_oar(), 50, 62, None, 82), tide(89, [S, B, S, B], 2.800, 3))


def red_disc_of_mill():
    return circle(0, 0, 18, R) + f'<circle r="18" fill="none" stroke="{K}" stroke-width=".7"/>' + rect(-2.200, -2.200, 4.400, 4.400, S, .6)


T["030807"] = lambda: arms("Q bw", S, 4, "BRITO - GUIMARÃES", (wheel_with_teeth(R, 14), 50, 24, 36), *pair(red_disc_of_mill(), 23, 57, 36), tide(85, [B, S, B, S], 3.200, 2.500))


def fountain_of_taipas():
    """A gold cup on a foot; four high bent jets of water. 34 wide, 40 high."""
    jets = "M-2 4V-8C-2 -18 -14 -18 -14 -8V16M-1 4V-6C-1 -12 -8 -12 -8 -4V14M1 4V-6C1 -12 8 -12 8 -4V14M2 4V-8C2 -18 14 -18 14 -8V16"
    return path(jets, line=K, width=2) + path(jets, line=S, width=1.200) + path("M-8 2H8C8 9 5 11 2 12V15H7V19H-7V15H-2V12C-5 11 -8 9 -8 2z", G, width=.65) + path("M-8 4.500H8", width=.5)


T["030808"] = lambda: arms("Q yg", V, 4, "CALDAS DAS TAIPAS", *pair(cog_with_white_edge(), 15, 18, 25), (fountain_of_taipas(), 50, 36, 38), white_aqueduct(64, 112, (24, 50, 76), 8.500), tide(93, [S, B, S, B, S, B], 2.200, 3.500))


def cog_with_white_edge():
    """A black ring with eight teeth and a white edge. 26 wide."""
    edge = "".join(turned(path("M-2.400 -9V-13H2.400V-9", K, S, .6), a) for a in range(0, 360, 45))
    return edge + f'<circle r="7.500" fill="none" stroke="{S}" stroke-width="5.400"/><circle r="7.500" fill="none" stroke="{K}" stroke-width="4.200"/>'


def lily_plant(leaf=G, bloom=S):
    """A lily on its stalk between two bent leaves. 24 wide, 32 high."""
    return recoloured(green_iris(), V, leaf).replace(f'stroke="{V}"', f'stroke="{leaf}"') + piece(bloom, [(0, -2), (-6, -5), (-10, -3)], [(-10, -3), (-9, -11), (-4, -13)], [(-4, -13), (0, -17), (4, -13)], [(4, -13), (9, -11), (10, -3)], [(10, -3), (6, -5), (0, -2)], width=.6) + path("M0 -3C-3 -7 -3 -11 -4 -13M0 -3C3 -7 3 -11 4 -13", width=.5)


T["030812"] = lambda: arms("y", B, 3, "COSTA - GUIMARÃES", (open_royal_crown(G), 50, 18, None, 36), *pair(lily_plant(), 18, 40, 31), (recoloured(gold_tree_with_white_leaves(), G, S), 50, 73, 58))


def cross_in_its_house():
    """A gold cross on steps between the pillars of a gold porch. 58 wide, 64 high."""
    out = path("M-29 32H-13V27H-15V-17H-13V-21H-29V-17H-27V27H-29zM29 32H13V27H15V-17H13V-21H29V-17H27V27H29z", G, width=.65) + path("M-27 5H-15M27 5H15M-21 -17V27M21 -17V27", width=.45)
    out += path("M-29 -21L-26 -26H26L29 -21zM-26 -26V-29H-20V-32H-17V-29H-6L0 -33L6 -29H17V-32H20V-29H26V-26z", G, width=.6)
    return out + path("M-15 32V29H-11V26H-7V23H7V26H11V29H15V32zM-2.200 23L-1.500 -9H1.500L2.200 23zM-3 -9H3V-11H-3zM-1 -11V-15H-4V-17H-1V-20H1V-17H4V-15H1V-11z", G, width=.55)


T["030813"] = lambda: arms("y", V, 3, "CREIXOMIL", (cross_in_its_house(), 50, 38, 60), (stone_bridge([(-16, 14, 15), (22, 13, 17)], 28, 7, S, K, 6), 50, 83, None, 104), tide(95, [S, B, S, B], 2.200, 3))
T["030815"] = lambda: arms("y", V, 3, "FERMENTÕES - GUIMARÃES", *pair(bunch(G, S), 20, 18, 26), (water_wheel(S), 50, 47, 34), (stone_bridge([(-26, 14, 15), (26, 14, 15)], 29, 7, S, K, 7), 50, 84, None, 104), tide(97, [S, B, S, B], 2.200, 4))


def lying_gold_melon():
    """A gold melon that lies, its stalk with a leaf to the left. 42 wide, 26 high."""
    out = f'<ellipse cx="7" cy="3" rx="14" ry="8.500" fill="{G}" stroke="{K}" stroke-width=".7"/>' + path("M-6 1C0 -5 14 -5 20 1M-7 3H21M-6 6C0 11 14 11 20 6", width=.5) + path("M-7 3C-12 3 -12 -3 -15 -4M-12 0C-10 8 -14 10 -17 8", line=G, width=1.300)
    return out + group(c.vine_leaf(G), -14, -4, .85)


T["030820"] = lambda: arms("y", V, 3, "GONÇA", *pair(bunch(G, S), 26, 24, 32), rect(42, 41, 16, 26, S, .7), (M(lying_gold_melon()), 20, 63, None, 34), (lying_gold_melon(), 80, 63, None, 34), tide(91, [S, B, S], 3, 2.500))
T["030821"] = lambda: arms("y", V, 3, "GONDAR - GUIMARÃES", *pair(bobbin_with_black(), 20, 27, 36), (stone_bridge([(0, 22, 18)], 28, 9, S, K, 7), 50, 78, None, 104), tide(91, [S, B, S], 2.800, 2.500))


def maize_with_gold_cob():
    """A green stalk of maize with its tassel, two hanging leaves and one gold cob. 24 wide, 50 high."""
    out = tube([(0, 24), (0, 4), (0, -12)], [2.600, 2.200, 1.600], V, .5)[0] + "".join(turned(path("M0 0L-.8 -7L0 -13L.8 -7z", V, width=.45), a, 0, -11) for a in (-50, -25, 0, 25, 50))
    out += piece(V, [(0, -6), (8, -9), (12, 0), (13, 14)], [(13, 14), (8, 3), (0, 0)], width=.5) + piece(V, [(0, 8), (-7, 4), (-10, 18)], [(-10, 18), (-5, 11), (0, 14)], width=.5)
    return out + f'<g transform="translate(-5 -1) rotate(-14) scale(.66)">{cob(G, V)}</g>'


T["030823"] = lambda: arms("g", S, 3, "GUARDIZELA", (M(maize_with_gold_cob()), 20, 28, 50), (maize_with_gold_cob(), 80, 28, 50), bar(61, 6.500, B, 2.400, 3), bar(67.500, 6.500, S, 2.400, 3), bar(74, 6.500, B, 2.400, 3), (bunch(P, V), 50, 97, 30))


def vine_ring_of_infantas():
    """A green vine along the edge of the shield with eleven purple bunches. 88 wide, 108 high."""
    out = ""
    for s in (-1, 1):
        pts = [(50 + s * x, y) for x, y in ((2, 103), (22, 95), (36, 78), (38, 58), (34, 38), (24, 22), (8, 20))]
        way = figures.soft(pts, 6)
        out += tube(pts, [3, 2.800, 2.600, 2.300, 2, 1.700, 1], V, .5)[0]
        for i, (x, y) in enumerate(way[3::7]):
            out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({(-55 if i % 2 else 60)}) scale(.75)">{c.vine_leaf(V)}</g>'
        out += "".join(f'<g transform="translate({50 + s * x} {y}) scale(.52)">{bunch(P, V)}</g>' for x, y in ((25, 98), (41, 80), (33, 60), (41, 42), (32, 20), (13, 27)))
    return out + f'<g transform="translate(50 109) scale(.5)">{bunch(P, V)}</g>'


T["030824"] = lambda: arms("r", G, 3, "INFANTAS", vine_ring_of_infantas(), (red_wicker(), 50, 60, 46), folds="looped")


T["030827"] = lambda: arms("y", R, 3, "LONGOS", (c.star(6, G), 50, 23, 34), roman_road(), (disc_of_mill(R), 50, 94, 31))


def roman_road():
    """White paving stones from side to side."""
    out = rect(-2, 45, 104, 22, S, .7)
    return out + path("".join(f"M{x} 45V67" for x in range(1, 102, 8)) + "".join(f"M{x} {y}h8" for i, x in enumerate(range(-7, 102, 8)) for y in ((50, 56, 62) if i % 2 else (52.5, 58, 64))), width=.8)


T["030830"] = lambda: arms("g", G, 3, "MESÃO FRIO - GUIMARÃES", (bunch(P, V), 50, 21, 33), *pair(flat_pine(), 24, 56, 44), (wheel_with_teeth(R, 16), 50, 97, 28))


def moorish_tower():
    """A green tower in two storeys, its gate a keyhole of the field. 44 wide, 84 high."""
    out = path("M-14 -10V-38H-10V-34H-6V-38H-2V-34H2V-38H6V-34H10V-38H14V-10z", V, width=.7).replace("M-14 -10V", "M-14 -10L-13 -34H-15V") + path("M-19 46L-15 -5H-17V-13H-12V-9H-7V-13H-2.500V-9H2.500V-13H7V-9H12V-13H17V-5H15L19 46z", V, width=.7)
    lines = "".join(f"M{-13} {y}H13" for y in (-29, -24, -19, -14)) + "".join(f"M{-15 - (y + 5) * .08:.1f} {y}H{15 + (y + 5) * .08:.1f}" for y in range(-5, 46, 5)) + "".join(f"M{x} {y}v5" for i, y in enumerate((-29, -24, -19)) for x in ((-8, 0, 8) if i % 2 else (-4, 4))) + "".join(f"M{x} {y}v5" for i, y in enumerate(range(-5, 41, 5)) for x in ((-12, -6, 6, 12) if i % 2 else (-9, -3, 3, 9)))
    out += path(lines, width=.45) + path("M-4 46V25C-9 21 -6 12 0 12C6 12 9 21 4 25V46z", G, width=.6)
    return out + "".join(rect(s * 6.500 - 1.300, -26, 2.600, 7, G, .45) + rect(s * 11.500 - 1.300, 17, 2.600, 7, G, .45) for s in (-1, 1))


def priest_hat():
    """A flat black hat with a white lining, a cord with tassels at each side. 34 wide, 26 high."""
    out = "".join(path(f"M{s * 10} -3C{s * 14} 0 {s * 13} 3 {s * 11} 5M{s * 11} 5C{s * 7} 8 {s * 9} 11 {s * 11} 8C{s * 14} 11 {s * 16} 8 {s * 11} 5M{s * 10} 8L{s * 8} 15M{s * 12} 8L{s * 14} 15", line=K, width=1.300) + circle(s * 8, 16, 1.500, K) + circle(s * 14, 16, 1.500, K) for s in (-1, 1))
    out += f'<ellipse cx="0" cy="-5" rx="17" ry="5.500" fill="{K}"/>' + path("M-8 -8C-8 -14 8 -14 8 -8z", K, width=.3)
    return out + f'<ellipse cx="0" cy="-4.500" rx="7" ry="2.400" fill="{S}" stroke="{K}" stroke-width=".4"/>'


T["030831"] = lambda: arms("Q gy", G, 3, "MOREIRA DE CÓNEGOS", (moorish_tower(), 50, 58, 90), *pair(priest_hat(), 17, 23, 23))


def medlar_tree():
    """A gold medlar tree with roots and leaves, bunches of green fruit. 74 wide, 84 high."""
    out = gold_tree_with_white_leaves().replace(f'fill="{S}"', f'fill="{G}"')
    return out + "".join("".join(circle(x + u, y + v, 2, V) + f'<circle cx="{x + u}" cy="{y + v}" r="2" fill="none" stroke="{K}" stroke-width=".4"/>' for u, v in ((-2, 0), (2, 0), (0, 3))) for x, y in ((0, -26), (-15, -22), (15, -22), (-24, -4), (24, -4), (-7, -10), (8, -8)))


def white_inkwell():
    """A round white inkwell, a gold quill in it. 24 wide, 30 high."""
    out = turned(path("M0 6C-4 -4 -3 -18 1 -25C6 -18 5 -4 1 6z", G, width=.5) + path("M.5 9V-23", width=.6), 38, 1, 0)
    return out + path("M-4 2H4V6C9 7 11 10 11 13C10 17 -10 17 -11 13C-11 10 -9 7 -4 6z", S, width=.6) + path("M-5 1H5V3.500H-5z", S, width=.5)


T["030832"] = lambda: arms("y", R, 3, "NESPEREIRA - GUIMARÃES", (medlar_tree(), 50, 57, 80), (wheel_with_teeth(S, 16), 15, 68, 22), (white_inkwell(), 84, 66, 24))
T["030835"] = lambda: arms("r", G, 3, "PENCELO", (wheel_with_teeth(R, 18), 25, 24, 33), (water_wheel(R), 75, 24, 33), bar(52, 8, B, 2.600, 2.500), bar(60, 8, S, 2.600, 2.500), bar(68, 8, B, 2.600, 2.500), ("".join(turned(c.ear(V, stalk=9, beard=2, n=6), a, 0, 8) for a in (-38, 38, 0)), 50, 95, 32))


def pine_with_red_and_gold():
    """A green pine with needles in tufts, red cones with gold scales. 76 wide, 100 high."""
    tree = pine_of_pinheiro()
    return recoloured(tree, K, R) + "".join(circle(x, y, 1, G) for x, y in ((-27, -29), (-12, -24), (13, -24), (28, -29), (-20, -48), (20, -48), (-9, -45), (9, -67)))


T["030836"] = lambda: arms("g", S, 3, "PINHEIRO - GUIMARÃES", (pine_with_red_and_gold(), 50, 54, None, 66), *pair(c.rose(R, V, V), 16, 86, 22))


def flax_side(stem, bloom, seed):
    """Half a garland: a bent stalk with thin leaves, two flowers with four petals and buds. 34 wide, 100 high."""
    line = figures.soft([(-14, 50), (4, 46), (20, 34), (27, 14), (26, -10), (22, -36)], 6)
    way = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line)
    out = path(way, line=K, width=2.700) + path(way, line=stem, width=1.900)
    for i in range(6, len(line) - 1, 3):
        (x, y), (x2, y2) = line[i], line[i + 1]
        a = math.degrees(math.atan2(y2 - y, x2 - x))
        out += d.leaf(x, y, a + (36 if i % 2 else -36), 13, 1.900, stem, .4)
    for x, y in ((18, -22), (33, -20), (19, 8), (34, 14)):
        out += path(f"M{x} {y}L{26 if y < 0 else 27} {y + 11}", line=stem, width=1) + turned(path("M0 -4C3 -3 3 2 0 3C-3 2 -3 -3 0 -4z", stem if seed == G else bloom, width=.45), 10, x, y)
    for x, y in ((24, -42), (33, -4)):
        out += "".join(turned(path("M0 0C-5 -2 -5 -8 0 -9C5 -8 5 -2 0 0z", bloom, width=.5) + path("M0 -2V-6", width=.4), a, x, y) for a in (0, 72, 144, 216, 288)) + circle(x, y, 1.700, seed)
    return out


T["030837"] = lambda: arms("w", R, 3, "POLVOREIRA", (flax_side(S, S, K), 74, 59, 100), (M(flax_side(S, S, K)), 26, 59, 100), (water_wheel(G), 50, 70, 40), (M(cock(S)), 50, 26, 40))
T["030838"] = lambda: arms("Q wg", G, 4, "PONTE - GUIMARÃES", (hoe_blade(V), 50, 20, 27), (fountain(), 19, 44, 25), (cog_ring(R), 81, 44, 25), black_bridge_of_ponte(), tide(90, [B, S, B, S], 3, 2.500))


def cog_ring(fill):
    """A ring with ten teeth. 28 wide."""
    out = "".join(turned(path("M-2.400 -9L-2 -14H2L2.400 -9z", fill, width=.55), a) for a in range(0, 360, 36))
    return out + f'<circle r="8.500" fill="none" stroke="{K}" stroke-width="6"/><circle r="8.500" fill="none" stroke="{fill}" stroke-width="4.800"/>'


def black_bridge_of_ponte():
    """A black bridge with a flat top and three low round arches of the field, white joints. From side to side."""
    out = path("M-4 64H104V100H-4z", K, width=.3) + path("M-4 69H104" + "".join(f"M-4 {y}H104" for y in (73, 77, 81, 85, 89)) + "".join(f"M{x} {y}v4" for i, y in enumerate((69, 73, 77, 81, 85)) for x in range(i % 2 * 4, 104, 8)), line=S, width=.6)
    return out + "".join(path(f"M{x - 11} 100V88C{x - 11} 74 {x + 11} 74 {x + 11} 88V100z", G, width=.6) for x in (17, 50, 83))


def red_spindle_wheel():
    """A red wheel with turned spokes and a crank on a low foot. 34 wide, 44 high."""
    out = "".join(turned(path("M-1 0V-14H1V0z", R, width=.4) + circle(0, -7, 1.800, R), a, 0, -5) for a in range(45, 405, 90)) + f'<circle cy="-5" r="14" fill="none" stroke="{K}" stroke-width="4.200"/><circle cy="-5" r="14" fill="none" stroke="{R}" stroke-width="3"/>'
    out += circle(0, -5, 3, R) + f'<circle cy="-5" r="3" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + path("M-1.800 -4H1.800V13H-1.800zM-5 13H5V16H16V22H-16V16H-5z", R, width=.55)


T["030840"] = lambda: arms("Q by", G, 4, "RONFE", (flax_side(V, V, G), 74, 62, 96), (M(flax_side(V, V, G)), 26, 62, 96), (shell(B), 50, 19, 30), (red_spindle_wheel(), 50, 66, 42), folds="looped")
T["030850"] = lambda: arms("b", G, 3, "SELHO - S. CRISTÓVÃO", mound(47, 88, V), (wheel_with_teeth(R, 14), 50, 24, 31), tide(86, [S, B, S, B], 3.200, 2.500))


def thin_cross():
    """A thin gold cross. 11 wide, 16 high."""
    return path("M-.9 8V-2.500H-5.500V-4.500H-.9V-8H.9V-4.500H5.500V-2.500H.9V8z", G, width=.35)


def lying_millstone():
    """A thick white millstone that lies, two rings and its hole seen from above. 30 wide, 26 high."""
    out = path("M-15 -5V6C-13 15 13 15 15 6V-5z", S, width=.65) + f'<ellipse cy="-5" rx="15" ry="7" fill="{S}" stroke="{K}" stroke-width=".7"/><ellipse cy="-5" rx="6" ry="2.800" fill="{S}" stroke="{K}" stroke-width=".6"/><ellipse cy="-4.500" rx="3" ry="1.300" fill="{K}"/>'
    return out + path("M-15 1C-12 10 12 10 15 1", width=.5)


T["030866"] = lambda: arms("Q wg", V, 4, "SERZEDELO - GUIMARÃES", *((thin_cross(), x, 14, 15) for x in range(9, 95, 14)), *((thin_cross(), x, 37, 15) for x in range(16, 88, 14)), *((thin_cross(), x, y, 15) for x, y in ((43, 62), (57, 62), (50, 79))), (cog_ring(R), 19, 65, 27), (lying_millstone(), 81, 65, 26), tide(86, [S, B, S, B, S], 2.400, 3))


def red_lions_with_palm():
    """Two red lions face each other and hold a blue palm. 72 wide, 56 high."""
    one = group(c.lion(R, B), 21, 5, .82)
    return one + M(one) + turned(palm(B, 44, 13, 10), 10, 0, -4)


T["030842"] = lambda: arms("b", S, 3, "PRAZINS - SANTA EUFÉMIA", (red_lions_with_palm(), 50, 35, 54), (wheel_with_teeth(R, 16), 50, 75, 28), tide(92, [B, S, B], 3, 2.500))
T["030868"] = lambda: arms("w", V, 3, "SILVARES - GUIMARÃES", *(bar(y, 6.500, col, 2.400, 3) for y, col in ((13, S), (19.5, B), (26, S), (86, S), (92.5, B), (99, S))), (wheel_with_teeth(G, 18), 50, 56, 32))


def blue_dragon_with_lance():
    """A blue dragon rampant to the left, red tongue and claws, a red lance through its breast."""
    lance = path("M-34 12L34 -14", line=K, width=2.600) + path("M-34 12L34 -14", line=R, width=1.800) + path("M-41 14.700L-32 8L-30.500 13.500z", R, width=.4)
    return c.dragon(B, R) + group(lance, 0, -40, 1.150)


T["030854"] = lambda: arms("Q bw", S, 4, "SELHO - S. JORGE", mound(62, 100, R, 50, 44), *((c.ear(G, stalk=5, beard=2, n=5), x, y, 14) for x, y in ((50, 73), (36, 80), (64, 80), (50, 90), (24, 92), (76, 92), (37, 95), (63, 95))), (blue_dragon_with_lance(), 50, 31, 54), tide(97, [S, B, S], 2.800, 3))


def ears_of_airao():
    """A gold ear of rye between two gold cobs in white husks, a red cord. 48 wide, 42 high."""
    out = turned(c.ear(G, stalk=14, beard=6, n=8), 0, 0, 10) + "".join(f'<g transform="translate({s * 11} 0) rotate({s * 34}) scale(.9)">{cob(G, S)}</g>' for s in (-1, 1))
    return out + path("M-2 12L-4 21M0 12V21M2 12L4 21", line=G, width=1) + path("M-22 9C-14 16 -8 9 0 13C8 9 14 16 22 9M0 13C-6 18 -8 14 -3 12M0 13C6 18 8 14 3 12", line=R, width=1.800)


def white_pickhammer():
    """A white pick with a point and a flat end on a gold shaft, upright. 26 wide, 40 high."""
    return path("M-1.500 -16H1.500V22H-1.500z", G, width=.5) + path("M-2.500 22H2.500V25H-2.500zM-2.500 -20H2.500V-17H-2.500z", G, width=.45) + path("M-17 -8L-3 -17H4L10 -16V-10L3 -11H-3z", S, width=.6)


T["030892"] = lambda: arms("y", B, 3, "AIRÃO - SANTA MARIA", (ears_of_airao(), 50, 24, 42), bar(54, 6.500, S, 2.600, 3), bar(60.500, 6.500, B, 2.600, 3), bar(67, 6.500, S, 2.600, 3), (turned(white_pickhammer(), 48), 50, 93, None, 50), (M(turned(white_pickhammer(), 48)), 50, 93, None, 50))
T["030857"] = lambda: arms("b", G, 3, "CANDOSO - S. MARTINHO - GUIMARÃES", *((bunch(P, V), x, y, 21) for x, y in ((17, 16), (83, 16), (50, 43), (17, 71), (83, 71))), *((wheel_with_teeth(R, 14), x, y, 23) for x, y in ((50, 16), (17, 43), (83, 43), (50, 71))), tide(87, [B, S, B, S], 2.600, 3))


def billet_with_sword():
    """A white billet with a black sword in it, its point up. 21 wide, 34 high."""
    return rect(-10.500, -17, 21, 34, S, .7) + path("M0 -15L1.600 -11V8H-1.600V-11z", K, width=.2) + path("M-6 7C-5 11 5 11 6 7L7 8C5 12 -5 12 -7 8zM-1 10H1V13H-1z", K, width=.3) + circle(0, 14, 1.600, K)


T["030858"] = lambda: arms("w", V, 3, "SANDE - SÃO MARTINHO", *((billet_with_sword(), x, y, 35) for x in (27, 73) for y in (25, 75)))


def mitre_with_staffs():
    """A purple mitre on a cross with two arms and a crosier, crossed. 74 wide, 52 high."""
    cross = path("M-1 42V-36H1V42z", P, width=.5) + path("M-6 -30H6V-27.500H-6zM-8.500 -24H8.500V-21.500H-8.500z", P, width=.5)
    return turned(cross, -52) + turned(group(crosier(P), 0, 42), 52) + group(mitre(P, P), 0, 4, 1.150)


T["030865"] = lambda: arms("Q rw", S, 4, "S. TORCATO - GUIMARÃES", (mitre_with_staffs(), 50, 22, None, 60), (red_spindle_wheel(), 19, 58, 32), (thin_ring_wheel(), 81, 58, 28), (d.quina(), 50, 84, 32), bar(108, 6, B, 2.800, 2.500), bar(119, 6, B, 2.800, 2.500))


def thin_ring_wheel():
    """A red ring with fourteen teeth, open inside. 28 wide."""
    out = "".join(turned(path("M-1.700 -10L-1.400 -14H1.400L1.700 -10z", R, width=.5), a) for a in [i * 360 / 14 for i in range(14)])
    return out + f'<circle r="10" fill="none" stroke="{K}" stroke-width="3.800"/><circle r="10" fill="none" stroke="{R}" stroke-width="2.700"/>'


def white_stone():
    """A rough white stone. 28 wide, 20 high."""
    return piece(S, [(-14, 4), (-13, -5), (-6, -10), (2, -8)], [(2, -8), (9, -10), (14, -4), (13, 5)], [(13, 5), (6, 9), (-4, 8)], [(-4, 8), (-10, 10), (-14, 4)], width=.65) + strokes([(-9, -2), (-4, -6), (2, -5)], [(-8, 4), (0, 1), (6, 3)], [(6, -5), (9, 0), (8, 4)], width=.5)


def gold_spout():
    """A gold spout to the left that pours white water. 34 wide, 20 high."""
    out = piece(S, [(-10, -1), (-15, 2), (-16, 9)], [(-16, 9), (-13, 7), (-12, 10)], [(-12, 10), (-10, 7), (-8, 9)], [(-8, 9), (-9, 4), (-5, 2)], [(-5, 2), (-10, -1)], width=.5)
    return out + piece(G, [(-11, -3), (-2, -8), (8, -8), (14, -7)], [(14, -7), (14, 2)], [(14, 2), (6, 1), (-1, 2), (-6, 4)], [(-6, 4), (-11, -3)], width=.6) + path("M14 -8.500H17V3.500H14zM8 -8V1.500", G, width=.5) + path("M-10 -2C-7 -1 -6 1 -6 3", width=.5)


T["030871"] = lambda: arms("w", V, 3, "URGEZES", *((white_stone(), x, y, 17) for x, y in ((50, 15), (25, 34), (75, 34))), *((gold_spout(), x, 58, 17) for x in (19, 50, 81)), (wheel_with_teeth(G, 20, 6), 50, 91, 42), folds="looped")


# Fafe
def wavy_piece(x, broad, fill, amp=3.400, n=3):
    """A pale with wavy edges, x is its middle."""
    h = 124 / (n * 2)
    left = f"M{x - broad / 2} -1" + "".join(f"q{(amp * 2) * (1 if i % 2 else -1)} {h / 2:.2f} 0 {h:.2f}" for i in range(n * 2))
    pts = f"L{x + broad / 2} 123" + "".join(f"q{(amp * 2) * (1 if (n * 2 - 1 - i) % 2 else -1)} {-h / 2:.2f} 0 {-h:.2f}" for i in range(n * 2))
    return path(left + pts + "z", fill, width=.55)


T["030705"] = lambda: arms("y", V, 3, "ARMIL - FAFE", *(wavy_piece(x, 7, col) for x, col in ((36, S), (43, B), (50, S), (57, B), (64, S))), (wheel_with_teeth(G, 18), 16, 58, 27), (wheel_with_teeth(S, 18), 84, 58, 27))
T["030741"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS\n=DE CEPÃES E FAREJA", (pine_of_pinheiro(), 50, 40, 70), *pair(wheel_with_teeth(R, 16), 17, 58, 27), tide(82, [B, S, B, S, B], 2.800, 2.500), scroll=S)


T["030708"] = lambda: arms("g", S, 3, "ESTORÃOS - FAFE", (bunch(P, V), 22, 21, 30), (cob(R, V), 78, 22, 34), (cock(R), 53, 70, 58))


def caduceus():
    """A gold staff, two snakes that wind around it, two blue wings. 48 wide, 90 high."""
    wing_ = piece(B, [(2, -28), (6, -38), (24, -46)], [(24, -46), (23, -41), (20, -39)], [(20, -39), (21, -36), (17, -34)], [(17, -34), (16, -31), (12, -30)], [(12, -30), (8, -26), (2, -28)], width=.6) + strokes([(6, -33), (13, -39), (21, -43)], [(8, -31), (14, -35), (19, -38)], line=S, width=.6)
    snake = [(-10, -12), (-15, -8), (-15, 2), (-6, 10), (6, 17), (9, 24), (2, 30), (-5, 34), (-5, 39), (1, 43)]
    a = tube(snake, [4, 4.400, 5, 5, 4.500, 4, 3.400, 2.800, 2, 1], G, .6)[0]
    b = tube([(-x, y) for x, y in snake], [4, 4.400, 5, 5, 4.500, 4, 3.400, 2.800, 2, 1], G, .6)[0]
    head = piece(G, [(-13, -10), (-13, -16), (-8, -17)], [(-8, -17), (-4, -16), (-2, -12)], [(-2, -12), (-7, -10), (-9, -9)], [(-9, -9), (-13, -10)], width=.55) + circle(-8, -14, .7, K)
    rod = path("M-1.500 -28H1.500L1 46H-1z", G, width=.55) + circle(0, -30, 3, G)
    return wing_ + M(wing_) + a + rod + b + head + M(head)


T["030709"] = lambda: arms("r", S, 3, "FREGUESIA DE FAFE", (caduceus(), 50, 58, 98), (wheel_with_teeth(R, 16), 17, 62, 29), (turned(path("M-1 -26H1V18H-1z", V, width=.5) + path("M-4 18H4L7 23V33H-7V23z", V, width=.6), 24), 83, 47, 58))


def red_grid_sluice():
    """A red gate of a mill: two beams joined by four posts. 48 wide, 48 high."""
    out = "".join(rect(x, -19, 4, 38, R, .6) for x in (-20, -8.500, 4.500, 16))
    out += path("M-24 -24H-5L-3 -22L0 -24H24V-17H-24zM-24 17H24V24H-24z", R, width=.65)
    return out + "".join(circle(x, y, .8, K) for x in (-18, -6.500, 6.500, 18) for y in (-20, 20, -8, 6))


T["030712"] = lambda: arms("r", S, 3, "FORNELOS - FAFE", (bunch(P, V), 50, 19, 27), *pair(cob(G, V), 14, 18, 28), (red_grid_sluice(), 50, 58, 47), tide(86, [B, S, B, S, B], 2.200, 3))


def gold_plait(high=46):
    """A plait of straw, loose at the top. 12 wide."""
    out = "".join(path(f"M{s * 1} {-high / 2 + 10}L{s * a} {-high / 2}", line=K, width=2) + path(f"M{s * 1} {-high / 2 + 10}L{s * a} {-high / 2}", line=G, width=1.200) for s in (-1, 1) for a in (3, 6, 8))
    y, i = -high / 2 + 10, 0
    while y < high / 2 - 3:
        s = 1 if i % 2 else -1
        out += path(f"M{-s * 4.500} {y:.1f}C{-s * 3} {y + 2:.1f} {s * 2} {y + 3:.1f} {s * 4} {y + 6:.1f}C{s * 2} {y + 7.500:.1f} {-s * 3} {y + 5:.1f} {-s * 4.500} {y:.1f}z", G, width=.55)
        y, i = y + 3.200, i + 1
    return out + "".join(path(f"M{x} {high / 2 - 2}l{x * .3:.1f} 5", line=G, width=1.300) for x in (-2, 0, 2))


def gold_dividers():
    """A gold pair of compasses with its arc, open. 40 wide, 36 high."""
    leg = path("M-1 -12L-4 -11L-17 15L-19 20L-15 16L0 -8z", G, width=.6)
    return path("M-9 3C-4 7 6 7 13 1", line=K, width=2.200) + path("M-9 3C-4 7 6 7 13 1", line=G, width=1.300) + leg + M(leg) + circle(0, -13, 4.500, G) + f'<circle cy="-13" r="1.500" fill="none" stroke="{K}" stroke-width=".6"/>'


T["030714"] = lambda: arms("w", V, 3, "GOLÃES - FAFE", (gold_dividers(), 50, 21, 28), (lyre(S), 50, 65, 44), *pair(gold_plait(), 15, 60, 46), tide(91, [S, B, S], 2.800, 3), folds="looped")


def black_broom():
    """A broom, its head down, with white lines. 20 wide, 80 high."""
    out = path("M-1.500 -44H1.500V16H-1.500z", K, width=.2) + path("M-3 14H3L4 20L9 38H-9L-4 20z", K, width=.3)
    return out + path("M-3.600 20H3.600M-5 24H5M-2 25L-5 37M0 25V37M2 25L5 37M-3.500 25L-7.500 37M3.500 25L7.500 37", line=S, width=.8)


T["030716"] = lambda: arms("r", G, 3, "MEDELO - FAFE", (turned(black_broom(), 52), 50, 57, None, 78), (turned(black_broom(), -52), 50, 57, None, 78), *((wheel_with_teeth(R, 14), x, y, 25) for x, y in ((50, 18), (17, 54), (83, 54), (50, 97))))


def black_ewe():
    return M(recoloured(c.sheep(K), G, K).replace(f'stroke="{K}"', f'stroke="{S}"'))


def red_acorn_twig():
    """A green oak twig with three leaves and one red acorn upright. 30 wide, 28 high."""
    out = "".join(oak_leaf(0, 8, a, 1.150) for a in (-78, 78, -35, 35)) + path("M0 0V15", line=V, width=1.500)
    return out + piece(R, [(-4.500, -4), (-5, -11), (0, -16)], [(0, -16), (5, -11), (4.500, -4)], [(4.500, -4), (-4.500, -4)], width=.55) + path("M-5.500 -5C-5 1 5 1 5.500 -5C2 -6 -2 -6 -5.500 -5z", V, width=.5)


T["030743"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS\n=DE MONTE E QUEIMADELA", mound(42, 80, V), (red_acorn_twig(), 24, 23, 28), (black_ewe(), 76, 23, None, 31), tide(78, [S, B, S, B], 3, 2.500), (mill_wheel_askew(), 50, 92, 34), scroll=S)


def mill_wheel_askew():
    """A broad red wheel of a water mill, seen from the side. 32 wide, 36 high."""
    out = f'<ellipse cx="4" rx="12" ry="18" fill="{R}" stroke="{K}" stroke-width=".7"/><ellipse cx="4" rx="9.500" ry="14.500" fill="{B}" stroke="{K}" stroke-width=".5"/>'
    out += path("".join(f"M{-4 + 12 * math.cos(math.radians(a)):.1f} {18 * math.sin(math.radians(a)):.1f}h8" for a in range(0, 360, 20)), line=K, width=1.900) + path("".join(f"M{-4 + 12 * math.cos(math.radians(a)):.1f} {18 * math.sin(math.radians(a)):.1f}h8" for a in range(0, 360, 20)), line=R, width=1.100)
    out += f'<ellipse cx="-4" rx="10.700" ry="16.200" fill="none" stroke="{K}" stroke-width="4"/><ellipse cx="-4" rx="10.700" ry="16.200" fill="none" stroke="{R}" stroke-width="2.800"/>'
    spokes = "".join(f"M-4 0L{-4 + 10 * math.cos(math.radians(a)):.1f} {15 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 45))
    return out + path(spokes, line=K, width=2.400) + path(spokes, line=R, width=1.500) + circle(-4, 0, 2.500, R)


T["030719"] = lambda: arms("b", S, 3, "PASSOS - FAFE", (raven_with_white(), 28, 19, 27), (M(raven_with_white()), 72, 19, 27), rect(-2, 38, 104, 30, K, .4), *((c.star(8, G if (i + j) % 2 else S), 9 + i * 16.500 + j * 8, 46 + j * 14, 9.500) for j in (0, 1) for i in range(6)), (bunch(P, V), 50, 93, 34))


def raven_with_white():
    return M(figures.raven())


T["030722"] = lambda: arms("r", S, 3, "QUINCHÃES - FAFE", (castle_with_gold(), 50, 38, None, 66), (wheel_with_teeth(R, 16), 50, 93, 37))


def castle_with_gold():
    """A red castle of three towers, joints, windows and gate gold. 74 wide, 62 high."""
    wall = path("M-37 31L-34 -2H-36V-14H-32V-9.500H-28.500V-14H-24.500V-9.500H-21V-14H-17V-2H-19L-18 4H-11L-10 -18H-13V-31H-8.500V-26H-4V-31H4V-26H8.500V-31H13V-18H10L11 4H18L19 -2H17V-14H21V-9.500H24.500V-14H28.500V-9.500H32V-14H36V-2H34L37 31z", R, width=.7)
    lines = "M-10 -18H10M-34 -2H-19M19 -2H34" + "".join(f"M{-35.500} {y}H35.500" for y in range(9, 30, 5)) + "M-34 4H-18M18 4H34M-10 -13H10M-10.500 -7.500H10.500M-10.500 -2H10.500M-11 4H11" + "".join(f"M{x} {y}v5" for i, y in enumerate((4, 9, 14, 19, 24)) for x in range(-30 + i % 2 * 4, 34, 8)) + "".join(f"M{x} {y}v5.500" for i, y in enumerate((-18, -13, -7.5, -2)) for x in ((-3, 4) if i % 2 else (-6, 0, 6))) + "".join(f"M{s * x} -2v6" for s in (-1, 1) for x in (24, 30))
    out = wall + path(lines, line=G, width=.7) + path("M-4.500 31V20C-4.500 14 4.500 14 4.500 20V31zM-3 0V-7C-3 -11 3 -11 3 -7V0z", G, width=.55)
    return out + "".join(rect(s * 26.500 - 1.500, y, 3, 8, G, .5) for s in (-1, 1) for y in (0, 15))


def sewing_machine():
    """A red sewing machine with its wheel on the right. 46 wide, 36 high."""
    out = rect(13, -11, 3.500, 22, R, .55) + rect(17, -13, 2.800, 26, R, .5)
    out += path("M-19 -9V-11C-19 -13 -17 -14 -15 -14H8C13 -14 15 -11 15 -7V13H1V0H-12V-3H-14V6H-15.500V9H-17V6H-18V-1H-19zM-17 -14V-19H-15.500V-14M-13 -14V-17H-12V-14M9 -14V-18H10.500V-14", R, width=.65)
    return out + path("M-23 13H22V17H-23z", R, width=.6) + path("M-12 -10H8M4 3V10M8 3V10M-14 12H-19", line=S, width=.8)


def upright_boulder():
    return turned(boulder(), 78)


T["030723"] = lambda: arms("r", G, 3, "REGADAS", *((upright_boulder(), x, 19, 24) for x in (16, 50, 84)), (sewing_machine(), 50, 53, None, 42), tide(78, [B, S, B], 3, 3.500), folds="looped")


def straw_pale(x):
    """A pale of plaited gold straw from top to foot. 14 wide."""
    out = rect(x - 7, -2, 14, 126, G, .7)
    lines = "".join(f"M{x - 7} {y}L{x} {y + 5}L{x + 7} {y}M{x - 7} {y + 2.500}L{x} {y + 7.500}M{x} {y + 2.500}L{x + 7} {y - 2.500}" for y in range(-6, 122, 5))
    return out + path(lines, width=.45) + path(f"M{x} -2V122M{x - 4.700} -2V122M{x + 4.700} -2V122", width=.35)


def white_tack():
    """A white tack with a broad low head. 24 wide, 24 high."""
    return path("M-2.500 -2H2.500L.6 14H-.6z", S, width=.6) + path("M-12 -2L-5 -7L0 -10L5 -7L12 -2C6 0 -6 0 -12 -2z", S, width=.65) + path("M0 -10L-3 -2M0 -10L3 -2M-5 -7L5 -7", width=.45)


T["030724"] = lambda: arms("w", B, 3, "REVELHE", straw_pale(29), straw_pale(71), (c.star(12, G, k=.55), 50, 56, 22), *pair(white_tack(), 11, 56, 24), folds="looped")


def hydra():
    """A white hydra with seven heads, red tongues like arrows, its tail in a coil. 84 wide, 86 high."""
    head = path("M8 -4L3 -5L-2 -4L-12 -1L-3 1L-11 4L-2 5L6 4C9 2 9 -2 8 -4z", S, width=.6) + path("M-7 1.500C-10 1.500 -12 2.500 -15 2", line=K, width=2) + path("M-7 1.500C-10 1.500 -12 2.500 -15 2", line=R, width=1.200) + path("M-20 2L-14 -.8L-14.500 4.800z", R, width=.4) + circle(2, -1.500, .8, K) + path("M6 -4L10 -8L8 -2z", S, width=.5)
    out = tube([(-4, 22), (2, 36), (18, 40), (30, 32), (30, 20), (22, 16), (17, 22), (22, 27), (28, 22), (30, 10), (24, 2), (28, -4), (35, 0), (41, -4)], [12, 12, 11, 9, 7, 6, 5.400, 5, 4.600, 4, 3.200, 2.600, 1.800, .8], S, .7)[0]
    necks = [([(-2, 20), (6, 6), (12, -8), (22, -12)], (28, -14), 180), ([(-2, 18), (4, 0), (10, -16), (6, -32), (0, -36)], (-6, -37), 12), ([(-3, 18), (0, 0), (-2, -14), (-8, -18)], (-14, -19), 8), ([(-3, 18), (-4, 4), (-12, -6), (-18, -6)], (-24, -5), 0), ([(-4, 20), (-9, 9), (-20, 5), (-28, 6)], (-34, 7), -6), ([(-4, 24), (-12, 16), (-20, 15), (-23, 22)], (-24, 28), -75), ([(-3, 26), (-6, 20), (-12, 20)], (-15, 22), -14)]
    for pts, (x, y), a in necks:
        out += tube(pts, [8, 6.500, 5.500, 5, 4.500][:len(pts)], S, .65)[0]
        out += f'<g transform="translate({x} {y}) {"scale(-.8 .8)" if a == 180 else f"rotate({a}) scale(.8)"}">{head}</g>'
    return out


T["030725"] = lambda: arms("w", V, 3, "RIBEIROS", (hydra(), 52, 46, 80), tide(88, [S, B, S], 3, 2.500), folds="looped")


def sitting_hare():
    """A brown hare that sits, to the left. 36 wide, 32 high."""
    fur, dark = "#a5682a", "#5e3712"
    out = turned(piece(fur, [(-2, 0), (-3, -8), (1, -15)], [(1, -15), (4, -8), (2, 0)], [(2, 0), (-2, 0)], width=.55), 28, -5, -6) + turned(piece(fur, [(-2, 0), (-3, -8), (1, -15)], [(1, -15), (4, -8), (2, 0)], [(2, 0), (-2, 0)], width=.55), 58, -4, -5)
    out += piece(fur, [(-9, 0), (0, -6), (10, -4)], [(10, -4), (17, 2), (15, 12)], [(15, 12), (12, 16), (4, 15)], [(4, 15), (-6, 14), (-9, 6), (-9, 0)], width=.65) + circle(16, 11, 2.600, S)
    out += tube([(-5, 5), (-8, 11), (-10, 15)], [6, 4, 3], fur, .55)[0] + tube([(-1, 6), (-3, 12), (-6, 15)], [6, 4, 3], fur, .55)[0]
    out += piece(fur, [(-16, -2), (-15, -8), (-8, -10)], [(-8, -10), (-2, -7), (-3, -1)], [(-3, -1), (-7, 3), (-12, 2)], [(-12, 2), (-16, -2)], width=.6) + circle(-9, -5, 1, K)
    return out + path("M4 14C2 6 8 2 13 5M-16 -1.500L-13 -1M-4 16H8", line=dark, width=.7)


def upright_fir_twig():
    """A straight green twig like a small fir, two cones at its foot. 24 wide, 40 high."""
    out = path("M0 12V-20", line=V, width=1.300) + "".join(path(f"M0 {y}L{s * w} {y - 4}", line=V, width=1.300) for y, w in ((-15, 3), (-10, 5), (-5, 7), (0, 8.500), (5, 10)) for s in (-1, 1))
    return out + "".join(turned(f'<ellipse rx="3.300" ry="5" fill="{V}" stroke="{K}" stroke-width=".5"/>' + path("M-3 -1L2 3.500M-2.500 -3.500L3 1M3 -1L-2 3.500M2.500 -3.500L-3 1", width=.35), s * 65, s * 6, 13) for s in (-1, 1)) + path("M0 5V17", line=K, width=1.200)


T["030726"] = lambda: arms("g", S, 3, "ARÕES - SANTA CRISTINA", *pair(upright_fir_twig(), 24, 20, 32), bar(56, 33, B, 2.400, 3), (sitting_hare(), 50, 93, 29))
T["030728"] = lambda: arms("y", V, 3, "S. GENS - FAFE", *(bar(y, 6, col, 2, 3.500) for y, col in ((14, S), (20, B), (26, S), (88, S), (94, B), (100, S))), (gold_round_tower(), 50, 57, 47))


def gold_round_tower():
    """A slender gold tower with black joints, one black window and gate. 26 wide, 52 high."""
    out = path("M-8 -12H8V18H-8z", G, width=.65) + path("M-11 -12V-22H-7V-19H-4V-22H4V-19H7V-22H11V-12L8 -9H-8zM-8 16L-11 20L-12 26H12L11 20L8 16z", G, width=.65)
    lines = "M-11 -16H11M-10 -12H10" + "".join(f"M-8 {y}H8" for y in (-5, -1, 3, 7, 11, 15)) + "M-11 20H11M-11.500 23H11.500" + "".join(f"M{x} {y}v4" for i, y in enumerate((-9, -5, -1, 3, 7, 11, 15)) for x in ((-2, 4) if i % 2 else (-4, 2)))
    return out + path(lines, width=.5) + path("M-2.500 -1V-5C-2.500 -8 2.500 -8 2.500 -5V-1zM-3 26V18C-3 14 3 14 3 18V26z", K, width=.3)


def cones_with_needles():
    """Three green cones on one stalk, needles to both sides. 44 wide, 34 high."""
    out = "".join(turned(path("M-.7 0L-1 -14L0 -20L1 -14L.7 0z", V, width=.3), s * a, s * 2, 4) for s in (-1, 1) for a in (50, 62, 74, 86, 98, 110, 122))
    knob = lambda: f'<ellipse rx="5" ry="7" fill="{V}" stroke="{K}" stroke-width=".55"/>' + path("M-4.500 -3L3 5M-5 0L0 6.500M-3 -5.500L5 2M4.500 -3L-3 5M5 0L0 6.500M3 -5.500L-5 2", width=.45)
    return path("M0 2L-1 18", line=K, width=2.800) + path("M0 2L-1 18", line=V, width=1.800) + out + turned(knob(), -40, -8, 0) + turned(knob(), 40, 8, 0) + turned(knob(), 0, 0, -8)


T["030729"] = lambda: arms("g", G, 3, "SILVARES - S. MARTINHO", (bunch(P, V), 50, 21, 34), (cones_with_needles(), 28, 65, None, 42), (wheel_with_teeth(R, 18), 74, 66, 38))
T["030730"] = lambda: arms("y", V, 4, "ARÕES - S. ROMÃO", (wheel_with_teeth(G, 20), 50, 34, 48), *pair(tun(K, S), 31, 80, 36))


def black_hat():
    """A black hat with a white band. 38 wide, 22 high."""
    out = piece(K, [(-19, 7), (-10, 11), (8, 9), (18, 3)], [(18, 3), (20, 0), (14, 0)], [(14, 0), (0, 5), (-14, 5)], [(-14, 5), (-20, 4), (-19, 7)], width=.4)
    out += piece(K, [(-12, 6), (-13, -5), (-9, -10)], [(-9, -10), (0, -9), (7, -11)], [(7, -11), (12, -7), (13, 2)], [(13, 2), (0, 7), (-12, 6)], width=.4)
    return out + piece(S, [(-12.500, 2), (0, 3), (12.700, -2)], [(12.700, -2), (13, 2)], [(13, 2), (0, 7), (-12.200, 6)], [(-12.200, 6), (-12.500, 2)], width=.5) + path("M-9 -6C-2 -4 4 -6 9 -8", line=S, width=.6)


def green_hoe_up():
    """A green hoe upright, its blade to the left. 28 wide, 74 high."""
    return path("M-1.500 -34L1.500 -34L-1 38H-4z", V, width=.6) + path("M2 -37V-32L-6 -30L-9 -14L-23 -22L-4 -36z", V, width=.65)


T["030733"] = lambda: arms("g", G, 3, "TRAVASSÓS - FAFE", (green_hoe_up(), 46, 45, 78), (black_hat(), 21, 51, None, 36), (black_hat(), 79, 51, None, 36), tide(88, [B, S, B, S], 2.400, 3.500))


def gold_straw_hat():
    """A woven gold hat with a wavy brim and a bow. 56 wide, 34 high."""
    out = f'<ellipse cx="0" cy="7" rx="28" ry="10" fill="{G}" stroke="{K}" stroke-width=".75"/>' + piece(G, [(-16, 5), (-15, -8), (-12, -15)], [(-12, -15), (0, -18), (12, -15)], [(12, -15), (15, -8), (16, 5)], [(16, 5), (0, 11), (-16, 5)], width=.7)
    out += path("M-16 1C-6 7 6 7 16 1M-24 9C-12 17 12 17 24 9M-20 7C-10 13 10 13 20 7M-13 -11C-5 -8 5 -8 13 -11", width=.5)
    out += path("".join(f"M{x} {-13 + abs(x) * .1:.1f}L{x + 3} -5M{x + 3} -5L{x} 2" for x in range(-12, 12, 4)) + "".join(f"M{x} {12 + (22 - abs(x)) * .13:.1f}l2.500 2.500" for x in range(-20, 20, 5)), width=.4)
    return out + path("M4 5C0 1 -2 5 0 7C2 8 4 6 4 5C6 1 10 3 9 5C8 8 5 7 4 5L1 11M4 5L8 11", G, width=.5)


T["030736"] = lambda: arms("w", B, 3, "VINHÓS - FAFE", *((white_stone(), x, y, w) for x, y, w in ((50, 14, 12), (31, 33, 13), (69, 33, 13))), (gold_straw_hat(), 50, 65, None, 54), bar(94, 7, S, 2.200, 4), bar(106, 7, S, 2.200, 4), folds="looped")


# Guimarães, the parishes restored in 2025
def white_grill():
    """A white gridiron that lies, its handle to the right. 78 wide, 24 high."""
    out = "".join(path(f"M-39 {y}H28", line=K, width=2.600) + path(f"M-39 {y}H28", line=S, width=1.600) for y in (-7.5, -2.5, 2.5, 7.5)) + path("M28 0H34", line=K, width=2.600) + path("M28 0H34", line=S, width=1.600)
    out += f'<circle cx="36.500" r="2.500" fill="none" stroke="{K}" stroke-width="2.600"/><circle cx="36.500" r="2.500" fill="none" stroke="{S}" stroke-width="1.500"/>'
    return out + "".join(rect(x - 1.300, -11, 2.600, 22, S, .5) for x in (-37, -21, -5, 11, 26)) + "".join(circle(x, y, .5, K) for x in (-37, -21, -5, 11, 26) for y in (-7.5, -2.5, 2.5, 7.5))


T["030894"] = lambda: arms("y", R, 3, "CALVOS - GUIMARÃES", (white_grill(), 54, 19, None, 76), *pair(cob(G, S), 24, 56, 28), (wheel_with_teeth(S, 16), 50, 96, 33))


def white_lions_with_coronet():
    """Two white lions face each other and hold a count's coronet. 96 wide, 62 high."""
    one = group(c.lion(S, S), 40, 12, .95)
    return one + M(one) + group(figures.coronet(S), 0, -20, 1)


T["030895"] = lambda: arms("y", R, 3, "CONDE", (white_lions_with_coronet(), 50, 36, None, 88), (stone_bridge([(0, 15, 17)], 19, 7, G, K, 6), 50, 88, None, 104), tide(91, [S, B, S], 3, 2.500))


def white_tabard():
    """A white robe with short sleeves and lace. 40 wide, 50 high."""
    out = piece(S, [(-7, -25), (0, -22), (7, -25)], [(7, -25), (14, -23), (21, -10)], [(21, -10), (14, -6)], [(14, -6), (10, -13)], [(10, -13), (11, 4), (15, 22)], [(15, 22), (0, 27), (-15, 22)], [(-15, 22), (-11, 4), (-10, -13)], [(-10, -13), (-14, -6)], [(-14, -6), (-21, -10)], [(-21, -10), (-14, -23), (-7, -25)], width=.7)
    zig = lambda x, y, n, h: f"M{x} {y}" + "".join(f"q{1.5 if i % 2 else -1.5} {h / 2} 0 {h}" for i in range(n))
    return out + path(zig(-6, -20, 11, 4) + zig(6, -20, 11, 4) + "M-15 20q2 3 4 1q2 4 4.500 1.500q2 4 4.500 1q2 4 4.500 1q2 3 4.500 0q2 3 4.500 0q2 3 3.500 -1M-20 -13L-13 -9M20 -13L13 -9", width=.55) + path("".join(f"M-3 {y}q3 -4 6 0q-3 3 -6 0M-2 {y + 4}q2 2 4 0" for y in (-15, -5, 5, 15)), width=.55)


def gold_apple():
    """A gold apple with stalk and leaf. 14 wide, 17 high."""
    out = piece(G, [(0, -4), (-4, -7), (-7, -2)], [(-7, -2), (-7, 5), (-2, 8)], [(-2, 8), (0, 7), (2, 8)], [(2, 8), (7, 5), (7, -2)], [(7, -2), (4, -7), (0, -4)], width=.6)
    return out + path("M0 -4C0 -7 1 -8 2 -9", line=K, width=1.700) + path("M0 -4C0 -7 1 -8 2 -9", line=G, width=.9) + d.leaf(1, -6, -70, 7, 2, G, .4) + path("M-5 1C-5 4 -3 6 -2 6", width=.45)


T["030896"] = lambda: arms("y", V, 3, "CORVITE - GUIMARÃES", (c.rose(G, R, G), 50, 18, 27), (white_tabard(), 50, 60, 50), *((gold_apple(), 50 + s * x, y, 16) for s in (-1, 1) for x, y in ((40, 36), (40, 56), (36, 77), (21, 95))), (gold_apple(), 50, 102, 16))
T["030897"] = lambda: arms("Q gy", S, 3, "GANDARELA - GUIMARÃES", mound(66, 124, V, 50, 52), (red_globe_with_gold(), 50, 33, 50), (wheel_with_teeth(G, 16, 8), 50, 94, 30))


def red_globe_with_gold(band=G):
    """A red globe with a band and a bar of gold and a red cross. 26 wide, 38 high."""
    out = circle(0, 6, 12.500, R) + f'<circle cx="0" cy="6" r="12.500" fill="none" stroke="{K}" stroke-width=".7"/>' + path("M-1.500 -6.300H1.500V6H-1.500zM-12.400 4.500C-5 8 5 8 12.400 4.500V7.500C5 11 -5 11 -12.400 7.500z", band, width=.55)
    return out + path("M-3 -6.300V-8.500H3V-6.300z", band, width=.5) + path("M-1.100 -8.500V-13H-5V-15.500H-1.100V-20H1.100V-15.500H5V-13H1.100V-8.500z", R, width=.55)


def big_green_cone():
    """A green pine cone, its scales edged with gold. 26 wide, 36 high."""
    out = path("M-1.300 13H1.300V19H-1.300z", V, width=.45) + piece(V, [(0, -18), (-9, -13), (-13, -2)], [(-13, -2), (-13, 9), (-5, 14)], [(-5, 14), (0, 15), (5, 14)], [(5, 14), (13, 9), (13, -2)], [(13, -2), (9, -13), (0, -18)], width=.65)
    scales_ = "".join(f"M{x - 3.2:.1f} {y}q0 4 3.200 5q3.200 -1 3.200 -5" for i, (y, w) in enumerate(((-13, 3), (-9, 6), (-5, 8), (-1, 9), (3, 9.5), (7, 8))) for x in [(j - (n - 1) / 2) * 6.4 for n in [(1, 2, 3, 2, 3, 2)[i] + (1 if i == 5 else 0)] for j in range(n)])
    return out + path(scales_, line=G, width=.8)


def black_bridge_of_serzedo():
    """A black bridge with stepped ends and a post on it, gold joints. From side to side."""
    out = path("M-2 73V68H7V60H13V54H56V46H63V54H92V60H98V68H104V78H-2z", K, width=.3)
    lines = "M13 58H92M8 62H97M8 66H97M0 70H103M0 74H103" + "".join(f"M{x} {y}v4" for i, y in enumerate((54, 58, 62, 66, 70, 74)) for x in range(14 - i % 2 * 4 - (8 if y > 65 else 0), 93 + (8 if y > 65 else 0), 8))
    return out + path(lines, line=G, width=.6) + "".join(path(f"M{x - 9} 79V74C{x - 9} 62 {x + 9} 62 {x + 9} 74V79z", S, width=.6) for x in (36, 64)) + path("M57.500 50H61.500", line=G, width=.6)


T["0308FC"] = lambda: arms("g", S, 3, "SERZEDO - GUIMARÃES", *pair(big_green_cone(), 24, 26, 36), black_bridge_of_serzedo(), tide(77, [B, S, B], 3.200, 2.500))
T["0308FB"] = lambda: arms("y", V, 3, "SÃO FAUSTINO", (c.sword(S, G), 50, 57, 62), *((c.rose(G, S, S), x, y, 16) for x, y in ((14, 13), (50, 13), (86, 13), (14, 49), (86, 49), (19, 85), (81, 85), (50, 105))))


def gold_flail():
    """A gold flail, its striker on a chain to the right. 24 wide, 74 high."""
    out = path("M-2 -34H2L2.500 38H-2.500z", G, width=.6) + path("M0 -33V36", width=.4) + path("M1 -35C6 -37 9 -34 10 -30", line=K, width=2) + path("M1 -35C6 -37 9 -34 10 -30", line=G, width=1.100)
    return out


def book_with_red_letters():
    return book_open_red() + "".join(path(f"M{s * 4} {y}l{s * 2} -2l{s * 2} 3l{s * 2} -3l{s * 2} 3l{s * 2} -3", line=R, width=1.300) for s in (-1, 1) for y in (-4, 1, 6))


T["0308FD"] = lambda: arms("y", V, 3, "TABUADELO", (book_with_red_letters(), 50, 15, None, 32), (turned(gold_flail(), 45), 53, 53, 56), (path("M29 27V48L31 50L33 48V27z", G, width=.55), 83, 45, 22), (turned(hoe_with_white_shaft(), -48), 47, 53, 56), (wheel_with_teeth(G, 16), 50, 93, 28))


def hoe_with_white_shaft():
    """A white hoe, its blade to the left at the top. 22 wide, 76 high."""
    return path("M-1.800 -34H1.800V38H-1.800z", S, width=.6) + path("M-3 -37H3V-32H-3zM-3 -36L-12 -30L-16 -14L-24 -34L-10 -39z", S, width=.65)


def partridge():
    """A brown partridge that stands, to the left. 24 wide, 28 high."""
    fur = "#8a4b1f"
    out = path("M-1 9V15M3 9V15M-5 16H-1V15M-1 16H3V15", line=R, width=1.200) + piece(fur, [(-5, -10), (4, -8), (9, 2)], [(9, 2), (12, 10), (14, 14)], [(14, 14), (6, 12), (0, 11)], [(0, 11), (-7, 8), (-7, 0)], [(-7, 0), (-7, -5), (-5, -10)], width=.6)
    out += piece(S, [(-6, -4), (-4, 0), (-6, 4)], [(-6, 4), (-8, 0), (-6, -4)], width=.4) + circle(-5, -9.500, 3.600, fur) + f'<circle cx="-5" cy="-9.500" r="3.600" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M-8 -10L-11.500 -8.500L-8 -7.800z", R, width=.35) + circle(-6, -10, .8, K)
    return out + path("M0 -3L6 5M-1 2L4 8M3 -4L9 5M-3 6L1 10", line=K, width=.9) + path("M-2 -4C2 0 3 4 2 9", line=G, width=.8)


T["0308FE"] = lambda: arms("y", B, 3, "VERMIL", mound(78, 124, G, 50, 80), *pair(M(c.lion(G, G)), 24, 57, 49), (circle(0, 0, 14, S) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".7"/>' + group(partridge(), 0, 0, .72), 50, 19, 28))


# Terras de Bouro
def small_vine_tree():
    """A green vine with its roots, boughs to both sides, five purple bunches. 82 wide, 46 high."""
    out = "".join(tube([(0, 14), (s * 5, 2), (s * 18, -6), (s * 36, -4)], [6, 5, 3.600, 1.500], V, .55)[0] for s in (-1, 1)) + tube([(0, 20), (-1, 10), (0, -10)], [8, 6, 2.500], V, .6)[0]
    out += "".join(path(f"M{s * 2} 18C{s * 6} 22 {s * 12} 20 {s * 15} 23C{s * 9} 25 {s * 3} 24 {s} 22z", V, width=.5) for s in (-1, 1))
    for x, y, a in ((0, -17, 0), (12, -14, 20), (24, -14, -10), (36, -10, 30), (40, 1, 80), (28, 3, 150), (13, 2, 160)):
        out += "".join(f'<g transform="translate({s * x} {y}) rotate({s * a})">{c.vine_leaf(V)}</g>' for s in ((-1, 1) if x else (1,)))
    return out + "".join(f'<g transform="translate({x} {y}) scale(.42)">{bunch(P, V)}</g>' for x, y in ((0, -6), (18, 8), (-18, 8), (34, 6), (-34, 6)))


def red_balance_white_pans():
    """A red balance with chains and white pans under a ring. 82 wide, 62 high."""
    out = f'<circle cy="-27" r="4.500" fill="none" stroke="{K}" stroke-width="3"/><circle cy="-27" r="4.500" fill="none" stroke="{R}" stroke-width="1.900"/>'
    for s in (-1, 1):
        for x in (-11, 11):
            out += path(f"M{s * 27} -12L{s * 27 + x} 20", line=K, width=2.200) + f'<path d="M{s * 27} -12L{s * 27 + x} 20" stroke="{R}" stroke-width="1.400" stroke-dasharray="2.600 1" fill="none"/>'
        out += f'<ellipse cx="{s * 27}" cy="22" rx="14" ry="4.500" fill="{R}" stroke="{K}" stroke-width=".6"/><ellipse cx="{s * 27}" cy="21.300" rx="10.500" ry="2.700" fill="{S}" stroke="{K}" stroke-width=".4"/>'
    beam = piece(R, [(0, -22), (8, -19), (18, -22), (27, -16)], [(27, -16), (28, -12)], [(28, -12), (18, -17), (8, -15), (0, -14)], [(0, -14), (0, -22)], width=.6)
    return out + beam + M(beam) + path("M-3 -20H3L.8 14H-.8z", R, width=.55)


T["031001"] = lambda: arms("g", G, 3, "BALANÇA", (red_balance_white_pans(), 50, 36, None, 80), (small_vine_tree(), 50, 89, None, 74), folds="looped")


def leaping_roebuck():
    """A white roebuck that leaps to the left, red horns, tongue and hooves. 56 wide, 46 high."""
    out = "".join(tube(p, w, S, .6)[0] for p, w in (([(-8, 4), (-18, 8), (-24, 17)], [6, 3.600, 2.200]), ([(-4, 6), (-12, 13), (-15, 21)], [6, 3.600, 2.200]), ([(18, 4), (22, 11), (29, 19)], [9, 4, 2.200]), ([(16, 5), (17, 13), (24, 21)], [8, 4, 2.200])))
    out += "".join(path(f"M{x - 1.500} {y}l3 .8l-2 3.500l-3 -1.500z", R, width=.35) for x, y in ((-24, 16), (-15, 20), (29, 18), (24, 20)))
    out += piece(S, [(-12, -4), (0, -3), (14, -4), (22, 0)], [(22, 0), (24, 5), (18, 9)], [(18, 9), (6, 6), (-4, 10), (-11, 7)], [(-11, 7), (-14, 2), (-12, -4)], width=.65) + path("M21 -1L26 -3L24 3z", S, width=.5)
    out += piece(S, [(-13, 5), (-17, -4), (-15, -13)], [(-15, -13), (-10, -13), (-8, -10)], [(-8, -10), (-8, -4), (-4, -1)], [(-4, -1), (-6, 6), (-13, 5)], width=.6)
    out += path("M-13 -15L-13 -22L-16 -25M-13 -21L-10.500 -24M-10 -15L-9 -22L-11 -26M-9 -21L-6 -24", line=K, width=2.300) + path("M-13 -15L-13 -22L-16 -25M-13 -21L-10.500 -24M-10 -15L-9 -22L-11 -26M-9 -21L-6 -24", line=R, width=1.400)
    return out + piece(S, [(-9, -9), (-13, -8), (-22, -7)], [(-22, -7), (-23, -9), (-20, -11)], [(-20, -11), (-15, -16), (-9, -14)], [(-9, -14), (-9, -9)], width=.6) + path("M-9 -14L-4 -16L-8 -11z", S, width=.5) + circle(-14, -11.500, .9, R)


T["031003"] = lambda: arms("w", V, 3, "CAMPO DO GERÊS", path("M-2 124V88C2 76 14 58 28 54C40 52 48 62 54 76C58 62 66 54 78 54C92 60 98 74 102 88V124z", G, width=.75) + path("M54 76L60 88L66 100M54 76L51 84M10 74L15 78M16 66L20 71M20 122L24 112L22 104M36 58L40 64M70 122L74 112M84 60L87 66M93 78L89 84M60 88L56 94M44 122L47 116", width=1.300), (leaping_roebuck(), 50, 30, None, 48))


def helicon():
    """A white helicon: a wide ring of pipe, its bell at the upper left. 40 wide, 48 high."""
    out = f'<ellipse cx="3" cy="8" rx="14" ry="15" fill="none" stroke="{K}" stroke-width="6.400"/><ellipse cx="3" cy="8" rx="14" ry="15" fill="none" stroke="{S}" stroke-width="5"/>'
    out += path("M10 0H14M9 4H15M9 8H15M10 12H14M12 -3V16", line=K, width=1.100) + "".join(rect(x, -4, 2.400, 14, S, .4) for x in (8, 12)) + path("M13 12C18 14 18 19 12 21", line=K, width=2) + path("M13 12C18 14 18 19 12 21", line=S, width=1.100)
    return out + piece(S, [(-20, -19), (-13, -12), (-11, 0), (-14, 8)], [(-14, 8), (-8, 10)], [(-8, 10), (-3, -4), (5, -12), (12, -16)], [(12, -16), (-4, -21), (-20, -19)], width=.7) + f'<ellipse cx="-4" cy="-19" rx="16.500" ry="4.500" transform="rotate(8 -4 -19)" fill="{S}" stroke="{K}" stroke-width=".7"/><ellipse cx="-3" cy="-18.500" rx="8" ry="1.800" transform="rotate(8 -4 -19)" fill="{K}"/>'


def white_oak_red_acorn(leaf=S, nut=R, cup=S):
    """Two lobed leaves and one big upright acorn. 32 wide, 32 high."""
    out = "".join(oak_leaf(0, 10, s * a, 1.500, leaf) for s in (-1, 1) for a in (48,)) + path("M0 2V17", line=K, width=2.300) + path("M0 2V17", line=leaf, width=1.500)
    return out + piece(nut, [(-5.500, -5), (-6, -13), (0, -18)], [(0, -18), (6, -13), (5.500, -5)], [(5.500, -5), (-5.500, -5)], width=.6) + path("M-7 -6C-6 3 6 3 7 -6C3 -8 -3 -8 -7 -6z", cup, width=.6) + path("M-5 -3L0 1M-2 -5L4 0M5 -3L0 1M2 -5L-4 0", width=.4)


T["031004"] = lambda: arms("w", V, 3, "CARVALHEIRA - TERRAS DE BOURO", (M(M(helicon())), 50, 23, 36), *pair(white_oak_red_acorn(), 21, 56, 31), (stone_bridge([(-22, 17, 14), (22, 17, 14)], 25, 8, G, K, 7), 50, 86, None, 104), tide(96, [S, B, S, B], 2.200, 3.500))


def cross_in_lantern():
    """A white wayside cross in a glazed lantern on a round column. 26 wide, 88 high."""
    out = path("M-3.500 -12H3.500V44H-3.500z", S, width=.7) + f'<path d="M-3.500 43C-3.500 46 3.500 46 3.500 43" fill="{S}" stroke="{K}" stroke-width=".7"/>' + path("M-5 -16H5V-12H-5zM-7 -19H7V-16H-7z", S, width=.6)
    out += path("M-6 -20L-9 -32L0 -44L9 -32L6 -20zM-9 -32H9M0 -44V-20M-6 -20L-9 -32", line=K, width=2.300) + path("M-6 -20L-9 -32L0 -44L9 -32L6 -20zM-9 -32H9", line=S, width=1.300)
    return out + path("M-1 -20V-28H-4.500V-30H-1V-35H1V-30H4.500V-28H1V-20z", S, width=.5)


T["031008"] = lambda: arms("y", V, 3, "COVIDE - TERRAS DE BOURO", path("M-2 86H102V124H-2z", S, width=.7), (cross_in_lantern(), 50, 46, 80), (hoe_blade(G), 20, 56, 30), (white_oak_red_acorn(G, G, G), 79, 56, 28))


def triangle_with_beater():
    """A black iron triangle with its ring and beater. 34 wide, 36 high."""
    out = path("M-13 15H16L2 -7C-1 -12 -7 -17 -12 -14C-16 -11 -14 -5 -9 -6", line=K, width=3.200) + path("M-13 15L0 -6", line=K, width=2.800)
    return out + path("M-4 13L10 -10C11 -14 15 -15 17 -12", line=K, width=2)


def checky_bend():
    """A bend of three rows of blue and white squares, from the upper left."""
    out = ""
    for i in range(-2, 24):
        for j in range(3):
            out += rect(i * 7, (j - 1.5) * 7, 7, 7, B if (i + j) % 2 else S, .4)
    return f'<g transform="translate(2 2) rotate(46)">{out}{path("M-14 -10.500H168M-14 10.500H168", width=.7)}</g>'


def green_cabbage():
    """A round green cabbage with white veins on a short stalk with roots. 44 wide, 40 high."""
    out = path("M-3 8C-2 13 -2 16 -8 18C-3 18 -1 17 0 21C1 17 4 17 9 19C4 16 3 13 4 8z", V, width=.6)
    out += piece(V, [(-21, 0), (-22, -8), (-16, -11)], [(-16, -11), (-13, -19), (-3, -18)], [(-3, -18), (6, -21), (12, -15)], [(12, -15), (20, -14), (21, -5)], [(21, -5), (23, 3), (16, 6)], [(16, 6), (10, 12), (2, 10)], [(2, 10), (-6, 13), (-13, 8)], [(-13, 8), (-21, 7), (-21, 0)], width=.7)
    return out + path("M-16 3C-12 -2 -8 -1 -5 3M-10 -14C-12 -8 -8 -4 -3 -3M-3 -3C-6 -10 2 -15 8 -10C14 -8 12 -1 6 0M-3 -3C0 -6 5 -5 6 0M6 0C4 5 -1 6 -5 3M6 0C12 2 14 0 18 -4M1 10C2 6 4 4 6 0M-12 7C-9 5 -8 4 -5 3M0 -12C2 -9 2 -7 1 -5", line=S, width=.9)


T["031009"] = lambda: arms("g", G, 3, "GONDORIZ - TERRAS DE BOURO", checky_bend(), (triangle_with_beater(), 79, 22, 32), (green_cabbage(), 33, 85, 38))


def wavy_band(cols, broad, amp=2.200, n=5, slope=-48, at=(50, 57)):
    """Wavy stripes from the lower left to the upper right."""
    out, step = "", 150 / (n * 2)
    top = -broad * len(cols) / 2
    wave = lambda y, back: "".join(f"q{(-1 if back else 1) * step / 2:.2f} {amp * 2 * (1 if (i + (1 if back else 0)) % 2 else -1)} {(-1 if back else 1) * step:.2f} 0" for i in range(n * 2))
    for i, col in enumerate(cols):
        y = top + i * broad
        out += path(f"M-75 {y}{wave(y, False)}V{y + broad}{wave(y, True)}z", col, width=.55)
    return f'<g transform="translate({at[0]} {at[1]}) rotate({slope})">{out}</g>'


def green_wheel_of_blades():
    """A green water wheel of curved blades with gold edges. 36 wide."""
    out = "".join(turned(path("M-2 -8C-4 -12 -2 -16 1 -18H4C1 -15 1 -11 2 -8z", V, width=.5) + path("M2.500 -8C1.800 -11 2 -14 4.300 -17", line=G, width=.8), a) for a in range(0, 360, 24))
    return out + f'<circle r="8" fill="none" stroke="{K}" stroke-width="4"/><circle r="8" fill="none" stroke="{V}" stroke-width="2.800"/>' + path("M-7 0H7M0 -7V7", line=K, width=2.800) + path("M-7 0H7M0 -7V7", line=V, width=1.900) + circle(0, 0, 2, G)


T["031010"] = lambda: arms("g", S, 3, "MOIMENTA - TERRAS DE BOURO", wavy_band([B, S, B, S, B], 5.500), (path("M-10 -17L-4 -17L0 -5L4 -17L10 -17L3.500 0L10 17L4 17L0 5L-4 17L-10 17L-3.500 0z", P, width=.5), 22, 27, 34), (green_wheel_of_blades(), 72, 81, 36))


def holly():
    """A green holly plant with three boughs and red berries. 54 wide, 42 high."""
    spiky = lambda x, y, a: turned(path("M0 0C1 -2 2 -2 4 -3C3 -5 3 -6 4 -8C2 -8 1 -10 0 -13C-1 -10 -2 -8 -4 -8C-3 -6 -3 -5 -4 -3C-2 -2 -1 -2 0 0z", V, width=.45), a, x, y)
    out = path("M0 21V-6M0 14C6 10 14 10 20 5M0 14C-6 10 -14 10 -20 5", line=K, width=2.200) + path("M0 21V-6M0 14C6 10 14 10 20 5M0 14C-6 10 -14 10 -20 5", line=V, width=1.500)
    out += spiky(0, -6, 0) + "".join(spiky(s * x, y, s * a) for s in (-1, 1) for x, y, a in ((0, -4, 62), (0, 2, 95), (20, 5, 70), (18, 4, 15), (18, 6, 140), (9, 10, 20)))
    return out + "".join(circle(x, y, 1.900, R) + f'<circle cx="{x}" cy="{y}" r="1.900" fill="none" stroke="{K}" stroke-width=".35"/>' for x, y in ((-2, -4), (2, -5), (0, -1), (18, 3), (21, 6), (-18, 3), (-21, 6)))


T["031012"] = lambda: arms("g", S, 3, "RIBEIRA - TERRAS DE BOURO", *pair(bunch(P, V), 27, 27, 36), *(bar(y, 4.500, col, 1.700, 4) for y, col in ((49, B), (53.5, S), (58, B))), (holly(), 50, 88, 42))


T["031013"] = lambda: arms("b", G, 3, "RIO CALDO", wavy_band([B, S, B], 8, 3, 3), (lamb_of_rio_caldo(), 24, 32, 46), (black_ball_on_fire(), 72, 88, 34))


def lamb_of_rio_caldo():
    """A blue lamb that walks to the left; behind it a black cross staff with a white flag and a red cross. 40 wide, 52 high."""
    flag_ = path("M1 -24C6 -26 10 -21 15 -23C17 -18 16 -14 14 -10C9 -12 6 -8 1 -10z", S, width=.55) + path("M8 -23.500V-10M1 -17C6 -19 10 -14 15.500 -16", line=R, width=1.800)
    staff = path("M0 26V-28M-4 -24H4", line=K, width=1.800)
    return turned(staff + flag_, 14, 2, 2) + group(M(M(recoloured(c.sheep(B), G, B).replace(f'stroke="{K}"', f'stroke="{S}"'))), 0, 22, .92)


def black_ball_on_fire():
    """A black ball, red flames above it. 30 wide, 36 high."""
    fire = piece(R, [(-9, 2), (-15, -4), (-13, -12)], [(-13, -12), (-10, -6), (-7, -6)], [(-7, -6), (-8, -14), (-4, -20)], [(-4, -20), (-3, -12), (0, -8)], [(0, -8), (2, -14), (7, -18)], [(7, -18), (6, -11), (8, -7)], [(8, -7), (11, -9), (13, -12)], [(13, -12), (14, -4), (9, 3)], [(9, 3), (-9, 2)], width=.6)
    return circle(0, 6, 11, K) + fire + path("M-5 0L-6 -6M0 0L-2 -10M4 0L5 -8", line=S, width=.7)


def green_chestnut_tree():
    """A bushy green chestnut with bare roots and gold burrs. 30 wide, 40 high."""
    out = path("M-2 -4H2L3 14C6 17 9 16 11 18C6 19 3 18 1 20L0 17L-2 20C-3 18 -7 19 -11 18C-8 16 -5 17 -3 14z", V, width=.6)
    out += piece(V, [(-15, -8), (-16, -14), (-10, -16)], [(-10, -16), (-7, -21), (0, -20)], [(0, -20), (7, -21), (10, -16)], [(10, -16), (16, -14), (15, -8)], [(15, -8), (13, -2), (6, -3)], [(6, -3), (0, 0), (-6, -3)], [(-6, -3), (-13, -2), (-15, -8)], width=.65)
    out += "".join(d.leaf(x, y, a, 7, 2, V, .4) for x, y, a in ((-11, -8, -50), (-7, -12, -30), (-2, -13, -8), (3, -13, 14), (8, -12, 34), (12, -8, 55), (-6, -5, -70), (6, -5, 70), (0, -5, 0)))
    return out + "".join(circle(x, y, 1.700, G) + f'<circle cx="{x}" cy="{y}" r="1.700" fill="none" stroke="{K}" stroke-width=".4"/>' for x, y in ((-9, -6), (-4, -10), (3, -5), (9, -10), (0, -16), (-10, -13)))


T["031014"] = lambda: arms("g", G, 3, "SOUTO - TERRAS DE BOURO", (red_globe_with_gold(S), 50, 21, 32), *((green_chestnut_tree(), x, 60, None, 30) for x in (19, 50, 81)), tide(90, [B, S, B, S, B], 2.200, 3.500))
T["031015"] = lambda: arms("r", G, 3, "VALDOSENDE", path("M-2 16L40 104V124H-2zM102 16L60 104V124H102z", V, width=.7), (c.dragon(V, R), 52, 42, 66), (path("M-5 0H5M-1.500 -4V4", line=K, width=1.600), 38, 20, 9), tide(91, [B, S, B, S], 2.400, 3.500))


def leaping_black_goat():
    return tropics.goat(K, G)


def red_cross_with_acorns():
    """A red cross, three small gold acorns with green cups at each end. 34 wide."""
    nut = piece(G, [(-1.300, 0), (-1.500, -2.500), (0, -4)], [(0, -4), (1.500, -2.500), (1.300, 0)], [(1.300, 0), (-1.300, 0)], width=.35) + path("M-1.700 -.3H1.700V1H-1.700z", V, width=.35)
    arm = "".join(f'<g transform="translate({x} -14.500) rotate({a})">{nut}</g>' for x, a in ((0, 0), (-4, -70), (4, 70)))
    return "".join(turned(arm, a) for a in (0, 90, 180, 270)) + path("M-4 -14H4V-4H14V4H4V14H-4V4H-14V-4H-4z", R, width=.7)


T["031017"] = lambda: arms("g", S, 3, "VILAR DA VEIGA", mound(68, 104, V, 24, 52) + mound(68, 104, V, 76, 52), (M(leaping_black_goat()), 23, 52, 33), (leaping_black_goat(), 77, 52, 33), (red_cross_with_acorns(), 50, 21, 32), tide(89, [S, B, S, B], 2.800, 2.500))
