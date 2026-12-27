"""Parishes of Braga, second part: Vila Nova de Famalicão, Póvoa de Lanhoso and on. See parishes.py."""
from parishes_2025 import *
import tropics

T = {}


# Vila Nova de Famalicão
def field_of_avidos():
    """Purple bunches and gold cobs in turn over the whole shield."""
    out = ""
    for j, y in enumerate((1, 27, 53, 79, 105)):
        for i in range(6):
            x = i * 20
            out += f'<g transform="translate({x} {y}) scale({.42 if (i + j) % 2 else .5})">{bunch(P, V) if (i + j) % 2 else cob(G, V)}</g>'
    return out


def red_cog_open():
    """A red wheel with fourteen square teeth, a broad rim, four spokes and a purple hole. 44 wide."""
    out = "".join(turned(path("M-2.500 -17.500V-22H2.500V-17.500z", R, width=.6), a) for a in [i * 360 / 14 for i in range(14)])
    out += path("M-13 0H13M0 -13V13", line=K, width=6.600) + path("M-13 0H13M0 -13V13", line=R, width=5.200)
    out += f'<circle r="16" fill="none" stroke="{K}" stroke-width="7"/><circle r="16" fill="none" stroke="{R}" stroke-width="5.800"/>'
    return out + circle(0, 0, 5, R) + circle(0, 0, 2, K)


T["031261"] = lambda: arms("g", S, 3, "AVIDOS", field_of_avidos(), (red_cog_open(), 50, 54, 44))


def potters_wheel():
    """A black potter's wheel on its bench, a red pot on it. 46 wide, 50 high."""
    out = path("M-23 13H23V25H18V18H1.500V25H-1.500V18H-18V25H-23zM-15 9H15V12H-15zM-1.500 -8H1.500V13H-1.500zM-13 -10H13V-6.500H-13z", K, width=.3)
    return out + piece(R, [(-4, -10.500), (-8, -14), (-6, -19)], [(-6, -19), (-3, -21), (0, -21)], [(0, -21), (3, -21), (6, -19)], [(6, -19), (8, -14), (4, -10.500)], [(4, -10.500), (-4, -10.500)], width=.6) + path("M-5 -21C-3 -24.500 3 -24.500 5 -21zM-7 -16C-3 -14 3 -14 7 -16", R, width=.5)


T["031204"] = lambda: arms("r", G, 3, "BAIRRO - VILA NOVA DE FAMALICÃO", (turned(crossed_keys(P, P, spread=36), 180), 50, 18, 31), (potters_wheel(), 50, 57, 48), tide(83, [B, S, B], 3.400, 2.500))


def red_split_cape():
    """A red cape on its collar, torn in two halves. 56 wide, 34 high."""
    half = piece(R, [(3, -17), (13, -16), (20, -4), (28, 12)], [(28, 12), (20, 17), (12, 16)], [(12, 16), (6, 16), (1, 13)], [(1, 13), (4, 4), (1, -4), (3, -17)], width=.7) + strokes([(8, -14), (12, 0), (13, 14)], [(12, -14), (19, 2), (22, 14)], [(5, -8), (7, 4), (6, 13)], width=.6)
    return half + M(half)


def two_cherry_twigs():
    """Two leaves on a twig, three red cherries below. 32 wide, 32 high."""
    out = path("M0 -2L-10 9M0 -2L-1 12M0 -2L9 9", line=V, width=1.300) + d.leaf(0, -2, -152, 17, 6.500, V, .5) + d.leaf(0, -2, -28, 17, 6.500, V, .5) + path("M0 -2L-14 -9M0 -2L14 -9", width=.4)
    return out + "".join(circle(x, y, 4.500, R) + f'<circle cx="{x}" cy="{y}" r="4.500" fill="none" stroke="{K}" stroke-width=".55"/>' for x, y in ((-11, 10), (11, 10), (-1, 14)))


def harvest_of_brufe():
    """Three green ears between two gold cobs in green, a red ribbon. 56 wide, 34 high."""
    out = "".join(turned(c.ear(V, stalk=12, beard=5, n=7), a, 0, 12) for a in (-20, 20, 0)) + "".join(f'<g transform="translate({s * 15} 6) rotate({s * 58}) scale(.8)">{cob(G, V)}</g>' for s in (-1, 1))
    return out + path("M-27 8C-22 8 -22 16 -14 14C-8 12 -4 14 0 13C4 14 8 12 14 14C22 16 22 8 27 8M-3 13L-2 19M3 13L2 19", line=K, width=2.600) + path("M-27 8C-22 8 -22 16 -14 14C-8 12 -4 14 0 13C4 14 8 12 14 14C22 16 22 8 27 8", line=R, width=1.700)


T["031206"] = lambda: arms("g", S, 3, "BRUFE - VILA NOVA DE FAMALICÃO", (red_split_cape(), 50, 21, 32), *pair(two_cherry_twigs(), 21, 55, 34), (harvest_of_brufe(), 50, 91, 38))
T["031262"] = lambda: arms("g", G, 3, "CABEÇUDOS", mound(89, 98, V, 50, 58), (bunch(P, V), 50, 27, 34), (turned(palm(V, 58, 17, 11), -26), 31, 57, 58), (turned(M(palm(V, 58, 17, 11)), 26), 69, 57, 58))


def black_aqueduct_of_casteloes():
    out = path("M-2 47H102V84H-2z", K, width=.3) + path("M-2 50H102" + "".join(f"M-2 {y}H102" for y in (55, 60, 65, 70, 75, 80)) + "".join(f"M{x} {y}v5" for i, y in enumerate((50, 55, 60, 65, 70, 75, 80)) for x in range(3 + i % 2 * 5, 102, 10)), line=S, width=.65)
    return out + "".join(path(f"M{x - 18} 85V72C{x - 14} 46 {x + 14} 46 {x + 18} 72V85z", G, width=.65) for x in (28, 74)) + path("M-2 84H102V124H-2z", V, width=.6)


T["031210"] = lambda: arms("r", G, 3, "CASTELÕES - VILA NOVA DE FAMALICÃO", (tall_shell(R), 50, 24, 38), black_aqueduct_of_casteloes())


def black_horse():
    """A black horse that rears, to the left. 40 wide, 60 high."""
    out = tube([(12, 14), (18, 18), (17, 26), (20, 32)], [4, 5, 4, 1], K, .3)[0]
    out += tube([(4, 12), (10, 19), (4, 24), (7, 30)], [11, 6, 3.600, 2.600], K, .3)[0] + tube([(2, 12), (3, 20), (-4, 24), (-3, 30)], [11, 6, 3.600, 2.600], K, .3)[0] + path("M5 29H10V31.500H3zM-5 29H0V31.500H-7z", K, width=.2)
    out += tube([(-6, -8), (-15, -10), (-19, -3)], [7, 4, 2.600], K, .3)[0] + tube([(-6, -3), (-14, 0), (-15, 7)], [7, 4, 2.600], K, .3)[0] + path("M-20.500 -4L-17.500 -3L-19 .5L-22 -1zM-16.500 6L-13.500 6.500L-14 10L-17.500 9z", K, width=.2)
    out += piece(K, [(-9, -14), (-3, -15), (4, -4), (12, 8)], [(12, 8), (13, 16), (6, 18), (-1, 14)], [(-1, 14), (-3, 4), (-9, -2), (-9, -14)], width=.4)
    out += piece(K, [(-9, -8), (-10, -18), (-8, -26)], [(-8, -26), (-2, -30), (3, -20)], [(3, -20), (4, -10), (2, -4)], [(2, -4), (-9, -8)], width=.4) + piece(K, [(-5, -29), (-9, -29), (-19, -20)], [(-19, -20), (-20, -17), (-17, -16)], [(-17, -16), (-12, -19), (-7, -20)], [(-7, -20), (-5, -29)], width=.4)
    out += path("M-7 -28L-6 -33L-4 -28zM-3 -29L3 -27L1 -24L6 -20L3 -17L7 -12L3 -10z", K, width=.3)
    return out + circle(-10.500, -24, .8, S) + strokes([(-2, -26), (2, -18), (3, -9)], [(-6, -10), (0, -2), (0, 6)], [(4, 4), (9, 10)], line=S, width=.5)


def red_bridge_of_cavaloes():
    return path("M-2 73L50 64L102 73V120H-2z", R, width=.6) + path("M-2 76.500L50 67.500L102 76.500M-2 81L20 77M80 77L102 81M-2 86L10 84M90 84L102 86M-2 91H8M92 91H102M44 72H56M44 77H56M43 82H57M42 87H58M12 75V80M28 72V75M72 72V75M88 75V80M47 72V77M53 77V82M47 82V87M50 68V72M5 80V85M95 80V85", line=S, width=.7) + "".join(path(f"M{x - 15} 100V92C{x - 15} 71 {x + 15} 71 {x + 15} 92V100z", G, width=.6) + path(f"M{x - 18} 92C{x - 18} 68 {x + 18} 68 {x + 18} 92", line=S, width=.7) for x in (27, 73))


T["031263"] = lambda: arms("b", G, 3, "CAVALÕES", *pair(M(black_horse()), 27, 33, 50), red_bridge_of_cavaloes(), tide(91, [B, S, B], 2.800, 2.500))
T["031212"] = lambda: arms("b", G, 3, "CRUZ - VILA NOVA DE FAMALICÃO", path("M46 10H54V23H78V31H54V68H46V31H22V23H46zM30 68H70V75H30zM22 75H78V82H22zM15 82H85V89H15z", B, width=.65), *pair(shell(R), 21, 48, 34))


def red_reel():
    """A red cone on a broad round foot. 24 wide, 36 high."""
    out = f'<ellipse cy="13" rx="12" ry="6" fill="{R}" stroke="{K}" stroke-width=".7"/>' + path("M-12 11V13M12 11V13", width=.6) + f'<ellipse cy="10" rx="12" ry="6" fill="{R}" stroke="{K}" stroke-width=".7"/>'
    return out + path("M-3.500 -17C-3 -19 3 -19 3.500 -17L7 9C4 12.500 -4 12.500 -7 9z", R, width=.7) + path("M-3.500 -17C-2 -15.500 2 -15.500 3.500 -17", width=.5)


def crossed_mattocks():
    """Two black mattocks with green shafts, crossed. 40 wide, 34 high."""
    one = turned(path("M-1 -16H1V22H-1z", V, width=.45) + path("M-10 -19H10L12 -10H6L5 -14H-2L-3 -8H-9z", K, width=.3), 46)
    return M(one) + one


T["031213"] = lambda: arms("g", G, 3, "DELÃES", (blue_globe_with_white(), 50, 20, 32), *pair(red_reel(), 17, 53, 38), (crossed_mattocks(), 50, 60, None, 40), *(bar(y, 5, col, 2.200, 3) for y, col in ((93, B), (98, S), (103, B))))


def blue_globe_with_white():
    """A blue globe, its band, bar and cross white. 26 wide, 38 high."""
    return recoloured(red_globe_with_gold(S), R, B)


T["031264"] = lambda: arms("r", S, 3, "ESMERIZ - VILA NOVA DE FAMALICÃO", wavy_band([B, S, B], 8, 4, 3, -52, (55, 55)), (water_wheel(R), 25, 26, 40), (black_dolmen(), 73, 83, None, 40))


T["031215"] = lambda: arms("g", G, 3, "FRADELOS - VILA NOVA DE FAMALICÃO", *(turned(c.ear(V, stalk=30, beard=9, n=8), s * a, 50 + s * 6, 66) for s in (-1, 1) for a in (62, 50)), (cob(P, V), 50, 37, 52), tide(81, [B, S, B], 3.400, 2.500))


def black_sparrowhawk():
    """A black hawk that stands, its wing a little open, red bill and feet; it looks to the left. 40 wide, 48 high."""
    out = "".join(path(f"M{x} 8L{x - 2} 17M{x - 2} 17L{x - 7} 18M{x - 2} 17L{x - 5} 21M{x - 2} 17L{x + 2} 20", line=K, width=2.800) + path(f"M{x} 8L{x - 2} 17M{x - 2} 17L{x - 7} 18M{x - 2} 17L{x - 5} 21M{x - 2} 17L{x + 2} 20", line=R, width=1.900) for x in (0, 7))
    out += piece(K, [(-9, -17), (-3, -14), (4, -6)], [(4, -6), (14, 2), (20, 14)], [(20, 14), (13, 12), (8, 9)], [(8, 9), (0, 12), (-8, 4)], [(-8, 4), (-11, -6), (-13, -14)], [(-13, -14), (-9, -17)], width=.4)
    out += piece(K, [(1, -7), (6, -17), (15, -17)], [(15, -17), (20, -10), (19, 4)], [(19, 4), (12, 2), (5, 3)], [(5, 3), (1, -7)], width=.5) + strokes([(8, -14), (10, -6), (12, 0)], [(12, -15), (15, -7), (16, 1)], [(5, -9), (7, -3)], line=S, width=.6)
    out += circle(-11.500, -17, 4.300, K) + path("M-15 -19C-19 -20 -21 -17 -20 -14L-18 -15.500L-14.500 -15z", R, width=.4) + circle(-12.500, -18, .9, S)
    return out


T["031216"] = lambda: arms("g", S, 3, "GAVIÃO - VILA NOVA DE FAMALICÃO", (bunch(P, V), 20, 21, 29), (tall_shell(R), 50, 20, 28), (wheel_with_teeth(P, 18), 80, 21, 29), (black_sparrowhawk(), 51, 62, 46), tide(90, [B, S, B], 2.800, 2.500))


def red_onion_plant():
    """A red onion with gold lines, roots and long green leaves. 24 wide, 58 high."""
    out = "".join(d.leaf(x * .5, 8, a - 90, h, 2.600, V, .5) for x, a, h in ((-2, -16, 28), (2, 18, 26), (0, 1, 37), (-3, -32, 20), (3, 34, 18)))
    out += piece(R, [(-1.500, 6), (-10, 11), (-9, 18)], [(-9, 18), (-6, 24), (0, 24)], [(0, 24), (6, 24), (9, 18)], [(9, 18), (10, 11), (1.500, 6)], [(1.500, 6), (-1.500, 6)], width=.65)
    return out + strokes([(0, 8), (-5, 14), (-1, 23)], [(0, 8), (5, 14), (1, 23)], [(-1, 8), (-9, 15), (-5, 22)], line=G, width=.8) + path("M0 24L-4 28M0 24V29M0 24L4 28M-1 24L-2 28M1 24L2 28", line=R, width=.8)


def red_boater():
    """A flat red straw hat with a black ribbon and a gold cord. 48 wide, 20 high."""
    out = f'<ellipse cy="3" rx="24" ry="7" fill="{R}" stroke="{K}" stroke-width=".7"/>' + path("M-13 2V-7C-12 -11 12 -11 13 -7V2C8 6 -8 6 -13 2z", R, width=.65) + path("M-13 2V-4C-8 0 8 0 13 -4V2C8 6 -8 6 -13 2z", K, width=.4)
    return out + path("M-13 -1C-8 3 8 3 13 -1L19 3", line=G, width=1) + path("M-13 -7C-8 -3.500 8 -3.500 13 -7", width=.5)


T["031265"] = lambda: arms("g", S, 3, "GONDIFELOS", (red_boater(), 50, 13, 18), *pair(red_onion_plant(), 17, 42, 60), (red_onion_plant(), 50, 65, 60), *(bar(y, 7, col, 2.400, 3) for y, col in ((96, B), (103, S), (110, B), (117, S))))


def black_cog_with_ring():
    """A black wheel with fourteen teeth, four spokes and white lines. 40 wide."""
    out = "".join(turned(path("M-2.300 -16V-20H2.300V-16z", K, width=.2), a) for a in [i * 360 / 14 for i in range(14)])
    out += f'<circle r="14" fill="none" stroke="{K}" stroke-width="5.500"/>' + path("M-12 0H12M0 -12V12", line=K, width=4.200) + circle(0, 0, 5, K)
    return out + f'<circle r="14" fill="none" stroke="{S}" stroke-width=".7"/><circle r="4.500" fill="none" stroke="{S}" stroke-width=".7"/>' + circle(0, 0, 1.700, S)


T["031219"] = lambda: arms("Q rw", S, 4, "JOANE", *pair(cob(R, V), 18, 23, 34), (black_cog_with_ring(), 50, 53, 42), (bunch(P, V), 50, 96, 34), folds="looped")


def vintage_basket():
    """A white basket heaped with purple bunches and gold leaves. 40 wide, 48 high."""
    out = "".join(f'<g transform="translate({x} {y}) scale(.45)">{bunch(P, G)}</g>' for x, y in ((-11, -4), (11, -4), (0, -7), (-6, 0), (6, 0))) + "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.7)">{c.vine_leaf(G)}</g>' for x, y, a in ((-14, 0, -50), (14, 0, 50), (-5, -10, -20), (6, -10, 24), (0, -14, 0), (0, 3, 0), (-9, 3, -30), (9, 3, 30)))
    return out + path("M-17 2C-6 6 6 6 17 2L12 22C5 25 -5 25 -12 22z", S, width=.7) + path("M-16 7C-6 11 6 11 16 7M-14.500 12C-5 16 5 16 14.500 12M-13.500 17C-5 21 5 21 13.500 17" + "".join(f"M{x} {4 + 1.5 - abs(x) * .1:.1f}L{x * .75:.1f} {23.5 - abs(x) * .06:.1f}" for x in range(-13, 14, 4)), width=.5)


def bent_ears_of_lagoa():
    """Two gold ears whose long stalks bend and cross at the foot; the left pair. """
    out = ""
    for x0, top in ((9, 34), (20, 34)):
        way = f"M{x0} {top - 2}C{x0 + 1} 66 {x0 + 8} 84 {52 + x0 * .3:.1f} {104 - x0 * .15:.1f}"
        out += path(way, line=K, width=2.200) + path(way, line=G, width=1.400) + f'<g transform="translate({x0} {top}) scale(1.150)">{c.ear(G, stalk=2, beard=7, n=6)}</g>'
    return out


T["031266"] = lambda: arms("y", B, 3, "LAGOA - VILA NOVA DE FAMALICÃO", bent_ears_of_lagoa(), f'<g transform="translate(100 0) scale(-1 1)">{bent_ears_of_lagoa()}</g>', (vintage_basket(), 50, 52, 50))


def convent_of_landim():
    """A white cloister with seven arches, a bell tower in the middle and an urn at each end. 60 wide, 46 high."""
    out = path("M-30 23V6H-31V3H31V6H30V23z", S, width=.65) + "".join(path(f"M{x - 3} 23V12C{x - 3} 7.500 {x + 3} 7.500 {x + 3} 12V23z", K if x == 0 else R, width=.45) for x in (-25, -17, -9, 0, 9, 17, 25))
    out += path("M-6 3V-9H-7V-11H7V-9H6V3z", S, width=.6) + circle(0, -3, 3, S) + f'<circle cy="-3" r="3" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M-4 -11V-17H4V-11zM-5 -17L0 -24L5 -17zM-.4 -24V-27H.4V-24zM-6 -11V-14L-5.300 -15L-4.600 -14V-11zM6 -11V-14L5.300 -15L4.600 -14V-11z", S, width=.5) + path("M-1.800 -11V-14C-1.800 -16 1.800 -16 1.800 -14V-11z", R, width=.4)
    return out + "".join(path(f"M{s * 29 - 1.500} 3V0L{s * 29} -5L{s * 29 + 1.500} 0V3z", S, width=.45) for s in (-1, 1)) + path("M-31 21H31", width=.4)


T["031221"] = lambda: arms("y", R, 3, "LANDIM", *pair(bunch(G, G), 18, 20, 29), (convent_of_landim(), 50, 47, None, 62), (water_wheel(G), 50, 85, 24), tide(98, [S, B, S], 2.200, 3.500), folds="looped")


def red_button():
    """A round red button with four holes. 10 wide."""
    return circle(0, 0, 5, R) + f'<circle r="5" fill="none" stroke="{K}" stroke-width=".55"/><circle r="3.200" fill="none" stroke="{K}" stroke-width=".4"/>' + "".join(circle(x, y, .7, G) for x in (-1.1, 1.1) for y in (-1.1, 1.1))


def laurel_bough():
    """A long green bough of laurel, bent; its leaves have white veins. For the right side. 40 wide, 90 high."""
    line = figures.soft([(-12, 45), (6, 36), (17, 14), (18, -10), (13, -40)], 5)
    out = path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line), line=K, width=2.400) + path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line), line=V, width=1.700)
    for i in range(3, len(line), 3):
        (x, y), (x0, y0) = line[i], line[i - 1]
        a = math.degrees(math.atan2(y - y0, x - x0)) + 90
        for s in (-1, 1):
            t = a + s * 34
            out += d.leaf(x, y, t - 90, 16, 4.400, V, .55) + turned(path("M0 -2V-13", line=S, width=.6), t, x, y)
    return out + d.leaf(13, -38, -98, 14, 4, V, .5)


T["031223"] = lambda: arms("g", G, 3, "LOURO", *((red_button(), x, y, 9) for j, y in enumerate((5, 20, 35, 50, 65, 80, 95, 110)) for x in ((4, 24, 44, 64, 84) if j % 2 == 0 else (14, 34, 54, 74, 94))), (laurel_bough(), 71, 59, 94), (M(laurel_bough()), 29, 59, 94), (bunch(P, V), 50, 50, 58), folds="looped")


def red_bridge_of_lousado():
    """A red bridge that rises to the middle, three round arches with gold edges. From side to side."""
    out = path("M-2 56L50 43L102 56V96H-2z", R, width=.7)
    lines = "M-2 60.500L50 47.500L102 60.500M-2 66L50 53L102 66M-2 71L12 67.500M88 67.500L102 71M-2 77H12M88 77H102M-2 83H12M88 83H102M36 62H42M58 62H64M31 70H36M64 70H69M31 77H36M64 77H69M31 83H36M64 83H69M10 53V58M26 49V54M42 45.500V50M58 45.500V50M74 49V54M90 53V58M18 56V61M34 52V57M50 48V53M66 52V57M82 56V61M6 71V77M94 71V77M8 77V83M92 77V83"
    return out + path(lines, line=G, width=.7) + "".join(path(f"M{x - w} 100V{y + w}C{x - w} {y - w * .35:.1f} {x + w} {y - w * .35:.1f} {x + w} {y + w}V100z", S, G, 1.200) for x, w, y in ((23, 9.500, 64), (50, 14, 60), (77, 9.500, 64)))


T["031224"] = lambda: arms("g", S, 3, "LOUSADO", *pair(rail_end(), 20, 22, 32), (bunch(P, V), 50, 23, 33), red_bridge_of_lousado(), tide(87, [B, S, B], 3.200, 2.500))
T["031225"] = lambda: arms("g", G, 3, "MOGEGE", (cob(S, V), 17, 27, 34), (tongs(R), 50, 22, 36), (c.ear(S, stalk=9, beard=2, n=7), 85, 27, 34), (black_cog_with_ring(), 50, 73, 26), *(bar(y, 5, col, 2, 4) for y, col in ((97, B), (102, S), (107, B))))
T["031227"] = lambda: arms("g", S, 3, "NINE - VILA NOVA DE FAMALICÃO", *pair(c.vine_leaf(V), 18, 20, 22), (c.lis(B), 50, 20, 27), (engine_of_nine(), 50, 58, None, 76), tide(91, [B, S, B], 3, 2.500))


def engine_of_nine():
    """A black steam engine with gold lines and wheels, to the left. 74 wide, 32 high."""
    out = path("M-28 5L-37 15H-26V5zM-31 -8H8V5H-31zM-30 -8V-15H-32V-18H-24V-15H-26V-8zM-18 -8V-14L-19 -17H-12L-13 -14V-8zM-6 -8V-14L-7 -17H0L-1 -14V-8zM8 5V-18H6V-20H35V-18H34V9H8zM-28 5H34V9H-28z", K, width=.3)
    out += path("M-31 -5H8M-31 1H8M-31 5H34M-22 -8V5M-10 -8V5M2 -8V5M-34 13L-28 6M-30 14L-28 8", line=G, width=.8) + path("M11 -15H20V-5H11zM23 -15H31V-5H23z", S, G, .7)
    return out + "".join(f'<circle cx="{x}" cy="9" r="6" fill="{K}"/><circle cx="{x}" cy="9" r="5.300" fill="none" stroke="{G}" stroke-width="1.300"/>' + path(f"M{x - 5} 9H{x + 5}M{x} 4V14M{x - 3.500} 5.500L{x + 3.500} 12.500M{x + 3.500} 5.500L{x - 3.500} 12.500", line=G, width=.8) for x in (-17, -2, 13)) + path("M-17 10.500H13", line=G, width=1.300) + circle(28, 11.500, 3.500, K) + f'<circle cx="28" cy="11.500" r="3" fill="none" stroke="{G}" stroke-width="1"/>'


def gold_frame_saw():
    """A gold saw with teeth below, a gold grip upright at each end with black joints. 76 wide, 34 high."""
    out = path("M-32 1H32V14" + "".join(f"L{32 - i * 2 - 1} 17L{32 - i * 2 - 2} 14" for i in range(32)) + "V1z", G, width=.6)
    return out + "".join(path(f"M{s * 34 - 2} -12H{s * 34 + 2}V9H{s * 34 - 2}z", G, width=.6) + circle(s * 34, -14, 3, G) + f'<circle cx="{s * 34}" cy="-14" r="3" fill="none" stroke="{K}" stroke-width=".6"/>' + path(f"M{s * 30 - 4} 5H{s * 30 + 4}V9H{s * 30 - 4}z", K, width=.2) for s in (-1, 1))


def cob_out_of_lily():
    """A gold cob whose white husk is bent like a lily. 26 wide, 44 high."""
    husk = piece(S, [(0, 18), (-3, 8), (-6, 2), (-11, 1)], [(-11, 1), (-14, 5), (-11, 10)], [(-11, 10), (-10, 7), (-8, 7)], [(-8, 7), (-7, 12), (-3, 15)], [(-3, 15), (0, 18)], width=.6)
    out = path("M-3.500 8V-16C-3.500 -21 3.500 -21 3.500 -16V8z", G, width=.6) + path("M-1.200 8V-19M1.200 8V-19" + "".join(f"M-3.500 {y}H3.500" for y in range(-15, 8, 3)), width=.4)
    return out + husk + M(husk) + path("M0 -2C-4 4 -3 12 0 19C3 12 4 4 0 -2z", S, width=.6) + path("M-5 14H5V16.500H-5z", S, width=.5) + path("M0 17L-4 23L0 21.500L4 23z", S, width=.5)


T["031267"] = lambda: arms("y", B, 3, "NOVAIS - VILA NOVA DE FAMALICÃO", (gold_frame_saw(), 50, 28, None, 88), *pair(cob_out_of_lily(), 30, 74, 48))


def ears_tied_with_red():
    """Two pairs of bent green ears that cross at the foot, tied with red. 84 wide, 56 high."""
    out = ""
    for s in (-1, 1):
        for x, y in ((38, -14), (29, -14)):
            way = f"M{s * -4} 24C{s * 12} 20 {s * (x - 4)} 8 {s * x} {y + 6}"
            out += path(way, line=K, width=2.200) + path(way, line=V, width=1.400) + f'<g transform="translate({s * (x - 1)} {y + 4}) rotate({s * 12}) scale(1.150)">{c.ear(V, stalk=2, beard=8, n=7)}</g>'
    return out + path("M0 19C-8 12 -10 20 0 20C8 12 10 20 0 20M-1 20L-9 30M1 20L9 30", line=K, width=2.400) + path("M0 19C-8 12 -10 20 0 20C8 12 10 20 0 20M-1 20L-9 30M1 20L9 30", line=R, width=1.600)


T["031268"] = lambda: arms("g", G, 3, "OUTIZ - VILA NOVA DE FAMALICÃO", (ears_tied_with_red(), 50, 74, None, 90), (shell(P), 50, 49, 42))


def white_spool():
    """A gold cone wound with white thread whose end hangs loose. 26 wide, 40 high."""
    out = path("M-4 -15H4L8 17H-8z", G, width=.65) + f'<ellipse cy="-15" rx="4" ry="1.700" fill="{G}" stroke="{K}" stroke-width=".6"/>' + path("M-5 -10C-2 -9 2 -9 5 -10L9 11C4 14 -4 14 -9 11z", S, width=.65)
    out += path("".join(f"M{-5.200 - i * .5:.1f} {-7.5 + i * 2.7:.1f}C-2 {-5.5 + i * 2.7:.1f} 2 {-6.5 + i * 2.7:.1f} {5.200 + i * .5:.1f} {-8.5 + i * 2.7:.1f}" for i in range(8)), width=.45)
    way = "M4 -9C10 -14 2 -18 8 -20C12 -21 14 -19 13 -17M-8 11C-12 13 -6 16 -9 19"
    return out + path(way, line=K, width=1.900) + path(way, line=S, width=1.200)


T["031230"] = lambda: arms("y", V, 3, "PEDOME", *pair(white_spool(), 22, 31, 42), (white_spool(), 50, 64, 42), tide(91, [S, B, S], 2.800, 2.500), folds="looped")


def radish_bough():
    """A green bough with leaves in lobes and a round tip, for the right side. 36 wide, 88 high."""
    line = figures.soft([(-14, 44), (4, 38), (17, 20), (19, -4), (14, -34)], 5)
    way = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line)
    out = path(way, line=K, width=3) + path(way, line=V, width=2.200)
    for i in range(4, len(line), 3):
        (x, y), (x0, y0) = line[i], line[i - 1]
        a = math.degrees(math.atan2(y - y0, x - x0)) + 90
        out += "".join(oak_leaf(x, y, a + s * 48, .85) for s in (-1, 1))
    return out + oak_leaf(14, -31, -6, .9)


def red_shuttle_with_white():
    """A red shuttle that lies, a white bobbin in it. 60 wide, 9 high."""
    return path("M-30 0L-25 -4.500H25L30 0L25 4.500H-25z", R, width=.6) + path("M-19 -2.500H19V2.500H-19z", K, width=.2) + path("M-13 0H-6M7 0H16", line=S, width=.8) + path("M-10 -1.800L-3 -1.500V1.500L-10 1.800zM-2 -1.600H8L12 0L8 1.600H-2z", S, width=.3) + path("M-30 0L-26.500 -2.800V2.800zM30 0L26.500 -2.800V2.800z", S, width=.4)


T["031232"] = lambda: arms("g", G, 3, "POUSADA DE SARAMAGOS", (red_shuttle_with_white(), 50, 12, None, 60), (radish_bough(), 77, 56, 90), (M(radish_bough()), 23, 56, 90), (wheel_with_teeth(R, 20), 50, 60, 42), tide(97, [B, S, B], 2.600, 2.500))


def triple_cross():
    """A thin red cross with three arms, the lowest the longest. 26 wide, 32 high."""
    return path("M-1 -16H1V-10H5V-8H1V-3H8.500V-1H1V5H13V7H1V16H-1V7H-13V5H-1V-1H-8.500V-3H-1V-8H-5V-10H-1z", R, width=.5)


T["031233"] = lambda: arms("g", S, 3, "REQUIÃO - VILA NOVA DE FAMALICÃO", (triple_cross(), 20, 24, 31), (cross_of_christ(), 80, 24, 29), (bunch(P, V), 50, 74, 58))


def blue_scissors():
    """Open blue scissors, points up. 30 wide, 38 high."""
    one = path("M-1 1L-11 -16L-8 -21C-5 -13 0 -6 2 2L4 7L1.500 9z", B, width=.55) + f'<ellipse cx="5" cy="12" rx="4" ry="5.500" transform="rotate(-28 5 12)" fill="none" stroke="{K}" stroke-width="3.600"/><ellipse cx="5" cy="12" rx="4" ry="5.500" transform="rotate(-28 5 12)" fill="none" stroke="{B}" stroke-width="2.500"/>'
    return one + M(one) + circle(0, 1, .9, K)


def upright_mallet():
    """A small red mallet on a black shaft. 12 wide, 38 high."""
    return path("M-2.200 -8H2.200V19H-2.200z", K, width=.2) + path("M-5 -15H5L6 -12L3 -5H-3L-6 -12zM-2 -18H2V-15H-2z", R, width=.6)


T["031269"] = lambda: arms("g", G, 3, "RUIVÃES", (upright_mallet(), 17, 27, 36), (blue_scissors(), 50, 53, 38), (bunch(P, V), 78, 26, 32), tide(82, [B, S, B], 3.200, 2.500))


def red_belfry():
    """A red bell tower on a broad foot with white joints, a white cross on it, a blue bell in its window. 30 wide, 58 high."""
    out = path("M-15 29V13H-11V5L-9 5V-14C-9 -20 9 -20 9 -14V5H11V13H15V29z", R, width=.65) + path("M-9 -14H9M-10 5H10M-15 13H15" + "".join(f"M{-15} {y}H15" for y in (17, 21, 25)) + "M-11 9H11M-9 -10H9M-9 -5H9M-9 0H9" + "".join(f"M{x} {y}v4" for i, y in enumerate((5, 9, 13, 17, 21, 25)) for x in ((-6, 0, 6) if i % 2 else (-9, -3, 3, 9))) + "M-7 -14V-10M-7 -5V0M7 -14V-10M7 -5V0", line=S, width=.6)
    out += path("M-4.500 2V-8C-4.500 -13 4.500 -13 4.500 -8V2z", G, width=.5) + path("M-3 0C-2.500 -2 -2.500 -8 0 -8C2.500 -8 2.500 -2 3 0zM-1 0V2H1V0z", B, width=.45) + path("M-4 29V24C-4 19.500 4 19.500 4 24V29z", G, width=.5)
    return out + path("M-.8 -18.500V-22H-3.500V-23.600H-.8V-27H.8V-23.600H3.500V-22H.8V-18.500z", S, width=.45)


T["031239"] = lambda: arms("g", G, 3, "OLIVEIRA - SANTA MARIA", (c.lis(P), 50, 16, 23), *pair(olive_with_black(), 17, 62, 46), (red_belfry(), 50, 59, 58), tide(90, [B, S, B], 3.200, 2.500))
T["031241"] = lambda: arms("Q gy", G, 3, "VALE - S. MARTINHO", *pair(bunch(P, V), 20, 19, 29), path("M-2 60C16 60 20 66 30 82C38 96 62 96 70 82C80 66 84 60 102 60V124H-2z", V, width=.7), (red_split_cape(), 50, 47, None, 56))


def white_olive_tree():
    """A white olive tree with roots, long thin leaves and black fruit. 64 wide, 90 high."""
    return olive_with_black().replace(f'"{V}"', f'"{S}"')


T["031242"] = lambda: arms("y", V, 3, "OLIVEIRA - S. MATEUS", (white_olive_tree(), 50, 49, 88), (wheel_with_teeth(G, 14, 6), 18, 74, 29), (cob(G, S), 83, 74, 36), *(bar(y, 5.500, col, 2, 3.500) for y, col in ((99, S), (104.5, B), (110, S))))


T["031247"] = lambda: arms("w", B, 3, "VERMOIM - VILA NOVA DE FAMALICÃO", (closed_crown(), 50, 18, 30), *((cob(G, S), x, 54, 33) for x in (17, 51, 85)), wall_of_vermoim())


def wall_of_vermoim():
    out = path("M-2 124V75H9V82H17V75H28V82H36V75H47V82H55V75H66V82H74V75H85V82H93V75H104V124z", S, width=.75)
    return out + path("M-2 89H102M-2 97H102M-2 105H102M-2 113H102M6 82V89M22 82V89M42 82V89M60 82V89M80 82V89M97 82V89" + "".join(f"M{x} {y}v8" for i, y in enumerate((89, 97, 105, 113)) for x in range(4 + i % 2 * 9, 102, 18)), width=.7)


T["031249"] = lambda: arms("g", S, 3, "VILARINHO DAS CAMBAS", *(bar(y, 6, B, 2.400, 3.500) for y in (15, 25, 85, 95)), (bunch(P, V), 19, 55, 32), (red_globe_with_gold(R), 50, 54, 42), (oak_bough(), 82, 55, 36))


def oak_bough():
    """A green oak twig with seven small leaves. 30 wide, 38 high."""
    out = path("M0 19C1 8 -1 0 1 -10M0 8L-9 0M0 6L9 -1M0 0L-7 -8M0 -2L8 -10", line=V, width=1.500)
    return out + "".join(oak_leaf(x, y, a, .75) for x, y, a in ((1, -8, 4), (-6, -7, -50), (7, -9, 50), (-8, 1, -80), (8, 0, 80), (-6, 3, -140), (6, 2, 140), (-1, 0, -30), (1, -3, 30)))


# Póvoa de Lanhoso
T["030906"] = lambda: arms("g", S, 3, "COVELAS - PÓVOA DE LANHOSO", path("M-2 124V80C8 66 18 64 26 67C34 70 42 84 50 90C58 84 66 70 74 67C82 64 92 66 102 80V124z", V, width=.7) + path("M26 67C36 74 46 90 56 96M50 90C46 94 42 97 38 99", width=.5), (oak_with_gold(), 50, 50, None, 54))


def oak_with_gold():
    """A broad green oak on its roots with small gold acorns."""
    return big_oak(V) + "".join(f'<ellipse cx="{x}" cy="{y - 42}" rx="1.300" ry="2" fill="{G}" stroke="{K}" stroke-width=".35"/>' for x, y in ((-20, -8), (-10, -20), (2, -26), (12, -18), (22, -8), (-24, 2), (6, -8), (-6, -4), (26, 0), (-14, -28), (16, -28)))


def blackthorn(fruit=R):
    """A green twig with small toothed leaves and three red sloes. 28 wide, 44 high."""
    out = path("M-4 20C0 10 2 0 -2 -14M0 8L8 2M0 0L-7 -5M-1 -8L6 -13", line=V, width=1.500)
    out += "".join(d.leaf(x, y, a - 90, h, 3.200, V, .5) for x, y, a, h in ((-2, -12, -14, 11), (6, -12, 40, 9), (-6, -4, -70, 9), (8, 3, 62, 10), (0, 4, -55, 10), (0, -6, 70, 8), (-3, 14, 80, 9), (-2, -10, -60, 9)))
    return out + "".join(circle(x, y, 3.300, fruit) + f'<circle cx="{x}" cy="{y}" r="3.300" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((-9, 1), (4, 13), (10, -4)))


T["030933"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS\n=DE ESPERANÇA E BRUNHAIS", *pair(blackthorn(), 23, 27, 40), (stone_bridge([(0, 24, 29)], 42, 5, K, S, 8), 50, 80, None, 104), tide(97, [B, S, B], 2.800, 2.500), scroll=S)


def anvil():
    """A white anvil, its horn to the left. 34 wide, 18 high."""
    return path("M-17 -9H14V-5C9 -5 6 -3 5 1V5H9V9H-7V5H-3V1C-4 -3 -10 -4 -17 -9z", S, width=.65) + path("M-17 -9L-6 -6H14M-3 1H5M-7 5H9", width=.45)


T["030908"] = lambda: arms("y", V, 3, "FERREIROS - PÓVOA DE LANHOSO", *pair(anvil(), 24, 18, 17), (c.castle(G, K), 50, 67, None, 60))


def slanting_pine_twig():
    """A green pine twig that bends to the upper left, two cones in its needles. 36 wide, 36 high."""
    out = "".join(turned(path("M-.6 0L-.9 -11L0 -15L.9 -11L.6 0z", V, width=.3), a, x, y) for x, y, g in ((-9, -9, -45), (0, -1, -40), (-4, -11, 0), (6, 2, 20)) for a in range(g - 60, g + 61, 20))
    knob = f'<ellipse rx="4" ry="5.500" fill="{V}" stroke="{K}" stroke-width=".55"/>' + path("M-3.500 -2L2 4M-4 1L0 5M-2 -4.500L4 2M3.500 -2L-2 4M4 1L0 5M2 -4.500L-4 2", width=.4)
    return path("M-10 -10L14 15", line=K, width=2.700) + path("M-10 -10L14 15", line=V, width=1.900) + out + turned(knob, -40, -6, -7) + turned(knob, 30, 4, -2)


T["030912"] = lambda: arms("g", S, 3, "GALEGOS - PÓVOA DE LANHOSO", *pair(slanting_pine_twig(), 24, 21, 31), *(bar(y, 7, col, 2.600, 3) for y, col in ((46, B), (53, S), (60, B))), (sitting_hare(), 50, 89, 32))
T["030913"] = lambda: arms("w", V, 3, "GARFE", *pair(bunch(G, S), 22, 22, 31), wavy_chevron(0, 7, S), wavy_chevron(7, 7, B), (wheel_with_teeth(S, 16), 50, 90, 38), folds="looped")


def black_cask():
    """A black cask that lies, its head to the left, gold hoops. 48 wide, 34 high."""
    out = piece(K, [(-16, -14), (0, -19), (16, -14)], [(16, -14), (24, -6), (24, 6), (16, 14)], [(16, 14), (0, 19), (-16, 14)], [(-16, 14), (-16, -14)], width=.4)
    out += "".join(path(f"M{x} {-h}C{x + 7} {-h * .5:.1f} {x + 7} {h * .5:.1f} {x} {h}", line=G, width=1.900) for x, h in ((-8, 16.5), (4, 17.5), (13, 15.5)))
    out += f'<ellipse cx="-16" rx="7.500" ry="14" fill="{K}" stroke="{G}" stroke-width="1.700"/>' + path("M-19 -11V11M-16 -13V13M-13 -11V11M-10 -5C-2 -5 10 -5 20 -5M-10 5C-2 5 10 5 20 5", line=G, width=.45)
    return out + path("M-17 8H-22M-20 8V11", line=G, width=1.300)


T["030914"] = lambda: arms("g", S, 3, "GERAZ DO MINHO", *pair(bunch(P, V), 26, 30, 38), (black_cask(), 50, 80, None, 50))


def gold_cask():
    return swapped(black_cask(), K, G).replace(f'stroke="{G}" stroke-width=".4"', f'stroke="{K}" stroke-width=".6"')


T["030915"] = lambda: arms("w", R, 3, "LANHOSO", *(bar(y + i * 6, 6, col, 2.400, 3) for y in (31, 72) for i, col in enumerate((S, B, S))), *((gold_cask(), x, y, None, 24) for x, y in ((24, 14), (76, 14), (24, 57), (76, 57), (50, 101))))


def gold_mill_wheel_askew():
    """A narrow gold wheel of a mill, seen from the side. 20 wide, 30 high."""
    return mill_wheel_askew().replace(f'"{B}"', f'"{V}"').replace(f'"{R}"', f'"{G}"')


T["030917"] = lambda: arms("w", V, 3, "MONSUL - PÓVOA DE LANHOSO", *(wavy_piece(x, 4.300, col, 2.600, 4) for x, col in zip((37.100, 41.400, 45.700, 50, 54.300, 58.600, 62.900), (S, B, S, B, S, B, S))), *((gold_mill_wheel_askew(), x, y, 27) for x in (17, 83) for y in (30, 74)))


def white_rabbit():
    """A white rabbit with black patches and a red eye; it sits upright, to the left. 26 wide, 36 high."""
    ear_ = piece(S, [(-2, 0), (-4, -8), (0, -14)], [(0, -14), (3, -8), (2, 0)], [(2, 0), (-2, 0)], width=.55)
    out = turned(ear_, -24, -5, -8) + turned(ear_, 12, -2, -8) + piece(S, [(-7, -2), (0, -6), (9, 0)], [(9, 0), (14, 8), (11, 17)], [(11, 17), (2, 18), (-8, 17)], [(-8, 17), (-10, 8), (-7, -2)], width=.65) + circle(13, 14, 3, S) + f'<circle cx="13" cy="14" r="3" fill="none" stroke="{K}" stroke-width=".5"/>'
    out += path("M3 -4C8 -2 11 3 10 6C6 7 6 2 3 1zM-3 5C0 4 2 8 0 11C-3 11 -5 8 -3 5zM4 9C8 9 10 13 7 15C4 14 2 12 4 9z", K, width=.3)
    out += piece(S, [(-13, -4), (-12, -9), (-5, -11)], [(-5, -11), (1, -9), (0, -4)], [(0, -4), (-4, 0), (-10, -1)], [(-10, -1), (-13, -4)], width=.6) + circle(-7, -6.500, 1.100, R)
    return out + path("M-5 17V8M-1 18C-1 13 5 10 8 14M-12.500 -4H-10.500", width=.6)


T["030921"] = lambda: arms("w", B, 3, "RENDUFINHO", mound(57, 88, G, 50, 74), *((white_rabbit(), x, 27, 36) for x in (18, 50, 82)), (water_wheel(R), 50, 86, 44), folds="looped")


def black_vine():
    """A black vine with roots, green leaves and four red bunches. 88 wide, 70 high."""
    out = tube([(0, 26), (1, 8), (-6, -8), (-14, -18), (-30, -20), (-42, -14)], [7, 6, 5, 4, 2.600, 1], K, .3)[0] + tube([(1, 10), (6, -8), (14, -18), (30, -20), (42, -14)], [6, 5, 4, 2.600, 1], K, .3)[0]
    out += path("M-3 25C-9 27 -16 26 -28 31M3 25C9 27 16 26 28 31M-1 27L-8 34M1 27L6 34", line=K, width=2)
    for s in (-1, 1):
        for x, y, a in ((12, -20, 10), (22, -23, -20), (32, -22, 20), (41, -16, 60), (36, -10, 150), (26, -14, 170), (10, -8, 120)):
            out += f'<g transform="translate({s * x} {y}) rotate({s * a}) scale(.85)">{c.vine_leaf(V)}</g>'
        out += f'<g transform="translate({s * 17} -2) scale(.62)">{bunch(R, V)}</g>'
    return out


T["030922"] = lambda: arms("w", G, 3, "SANTO EMILIÃO", (black_vine(), 50, 36, None, 88), *(bar(y, 7, col, 2.400, 3.500) for y, col in ((76, B), (83, S), (90, B), (97, S), (104, B), (111, S), (118, B))))


def white_dove_standing():
    """A white dove with a black eye and feet; it stands and looks to the right. 38 wide, 28 high."""
    return M(group(c.pigeon(S, S), 0, 0, 1.500))


T["030924"] = lambda: arms("r", G, 3, "SERZEDELO - PÓVOA DE LANHOSO", *pair(white_dove_standing(), 24, 27, 28), (mill_wheel_askew().replace(f'"{B}"', f'"{G}"'), 50, 77, 48))


def john_the_baptist():
    """Saint John the Baptist: gold halo, a fleece, a red mantle, a black cross in his right hand and a gold shell in the left. 34 wide, 88 high."""
    skin, fur = "#f0c8a0", "#8a5a2b"
    out = circle(2, -31, 7.500, G) + f'<circle cx="2" cy="-31" r="7.500" fill="none" stroke="{K}" stroke-width=".6"/>'
    out += piece(R, [(-5, -20), (-11, -4), (-9, 14), (-11, 34)], [(-11, 34), (-2, 32), (6, 28)], [(6, 28), (12, 22), (12, 8)], [(12, 8), (9, -10), (8, -20)], [(8, -20), (-5, -20)], width=.65)
    out += tube([(-2, 14), (-3, 28), (-2, 42)], [6, 4.500, 3], skin, .5)[0] + tube([(5, 14), (6, 26), (5, 40)], [6, 4.500, 3], skin, .5)[0] + path("M-4 41H0L-1 45H-7zM3 39H7L8 43H2z", skin, width=.45)
    out += piece(fur, [(-5, -14), (1, -10), (8, -14)], [(8, -14), (9, 4), (9, 16)], [(9, 16), (2, 19), (-5, 16)], [(-5, 16), (-5, 0), (-5, -14)], width=.55) + piece(skin, [(-6, -21), (2, -23), (10, -21)], [(10, -21), (8, -12), (1, -9)], [(1, -9), (-5, -12), (-6, -21)], width=.5)
    out += piece(R, [(-7, -21), (-2, -20), (4, -6), (10, 6)], [(10, 6), (10, 16), (4, 24)], [(4, 24), (-2, 12), (-9, 4)], [(-9, 4), (-9, -10), (-7, -21)], width=.6) + strokes([(-6, -14), (0, 2), (6, 14)], [(-8, -6), (-2, 8), (3, 20)], [(-9, 10), (-8, 22), (-9, 32)], [(-5, 12), (-5, 24)], width=.5)
    out += tube([(10, -19), (15, -9), (16, 0)], [5, 4, 3], skin, .5)[0] + f'<g transform="translate(17 5) scale(.2)">{shell(G)}</g>' + tube([(-6, -18), (-11, -9), (-13, -4)], [5, 4, 3], skin, .5)[0]
    out += path("M-15 -42L-11 42", line=K, width=1.800) + path("M-20 -36L-9.500 -37.500", line=K, width=1.800)
    out += f'<ellipse cx="2" cy="-30" rx="4" ry="5.300" fill="{skin}" stroke="{K}" stroke-width=".5"/>' + path("M-2.500 -31C-3 -38 7 -38 6.500 -31C6 -34 -2 -34 -2.500 -31zM-2 -29C-2 -20 6 -20 6 -29C4 -26.500 0 -26.500 -2 -29z", K, width=.2) + circle(.5, -30.500, .5, K) + circle(3.500, -30.500, .5, K)
    return out


T["030923"] = lambda: arms("b", S, 4, "SÃO JOÃO DE REI", (john_the_baptist(), 50, 46, 86), tide(88, [B, S, B, S, B], 2, 3.500))


def beads_round_the_shield():
    """Gold beads on a cord that follow the edge of the shield."""
    pts = [(11 + i * 13, 11) for i in range(7)] + [(89, 11 + i * 12.5) for i in range(1, 6)] + [(86, 85), (77, 95), (64, 102), (50, 105), (36, 102), (23, 95), (14, 85)] + [(11, 73.5 - i * 12.5) for i in range(5)]
    way = "M" + "L".join(f"{x} {y}" for x, y in pts) + "z"
    return path(way, line=K, width=1.700) + path(way, line=G, width=.9) + "".join(circle(x, y, 5.200, G) + f'<circle cx="{x}" cy="{y}" r="5.200" fill="none" stroke="{K}" stroke-width=".65"/>' for x, y in pts)


T["030925"] = lambda: arms("y", R, 3, "SOBRADELO DA GOMA", wavy_band([S, B], 9, 4, 3, -52), beads_round_the_shield())


def lime_twig():
    """A bent green twig of lime with veined leaves and buds, for the right side; it leans outwards. 62 wide, 66 high."""
    line = figures.soft([(-36, 28), (-14, 20), (8, 6), (22, -14), (26, -34)], 5)
    way = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line)
    out = path(way, line=K, width=2.400) + path(way, line=V, width=1.700)
    for x, y, a in ((-8, 17, 150), (0, 11, -10), (6, 7, 100), (13, 0, -20), (17, -6, 95), (21, -13, -30), (24, -21, 80), (25, -26, -40), (26, -32, 40)):
        out += turned(d.leaf(0, 0, -90, 13, 5, V, .5) + path("M0 -1V-11M0 -4L-2.500 -7M0 -4L2.500 -7", width=.35), a, x, y)
    return out + path("M26 -33L30 -39M26 -33L25 -40M15 -3L10 -12", line=V, width=1) + "".join(circle(x, y, 1.200, V) for x, y in ((30, -39), (25, -40), (10, -12)))


T["030926"] = lambda: arms("g", G, 3, "TAÍDE", (lime_twig(), 66, 43, 66), (M(lime_twig()), 34, 43, 66), (cog_ring(B), 50, 30, 31), tide(83, [B, S, B, S, B], 2.400, 3.500), folds="looped")


def grey_dove():
    """A grey dove with dark bars on its wing, red feet; it looks to the right. 32 wide, 26 high."""
    return M(group(c.pigeon("#a9abb0", "#a9abb0"), 0, 0, 1.400)) + path("M-9 -11L-4 -6M-12 -9L-7 -5", line=K, width=1.200)


T["030929"] = lambda: arms("b", S, 3, "VILELA - PÓVOA DE LANHOSO", (c.rose(R, G, V), 50, 21, 32), bar(51, 10, B, 3, 2.500), path("M-2 63q13 -7 26 0t26 0t26 0t26 0", width=.5), *pair(grey_dove(), 26, 82, 27), bar(103, 10, B, 3, 2.500))
