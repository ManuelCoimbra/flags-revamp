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


# Vila Verde
def sweetheart_lozenges():
    """Four white lozenges with what girls embroidered on handkerchiefs: heart, clover, bird, key."""
    out = "".join(f'<g transform="translate({x} {y})">{lozenge(S, 50, 57)}</g>' for x, y in ((25, 28.5), (75, 28.5), (25, 85.5), (75, 85.5)))
    heart = "M0 11C-6 5 -12 1 -12 -5C-12 -12 -3 -12 0 -6C3 -12 12 -12 12 -5C12 1 6 5 0 11z"
    out += f'<g transform="translate(25 29)">' + path(heart, R, width=.6) + group(path(heart, G, width=.6), 0, -.5, .74) + path("M-6 -6L6 4M-7 -2L2 6M-2 -7L7 1M6 -6L-6 4M7 -2L-2 6M2 -7L-7 1", line=S, width=.7) + "</g>"
    leaf4 = "".join(turned(path("M0 0C-7 -4 -7 -12 -3 -12C-1 -12 0 -10 0 -9.500C0 -10 1 -12 3 -12C7 -12 7 -4 0 0z", R, G, .9), a) for a in (0, 90, 180, 270))
    out += f'<g transform="translate(75 26) scale(.9)">' + path("M0 2C2 8 1 14 4 18", line=G, width=1.700) + leaf4 + "</g>"
    out += '<g transform="translate(25 86)">' + path("M-3 6V11M2 6V11M-6 12L-3 11L0 12M-1 12L2 11L5 12", line=G, width=1.200) + piece(G, [(-13, -5), (-9, -9), (-5, -5)], [(-5, -5), (0, 0), (7, -1), (15, -5)], [(15, -5), (11, 3), (3, 8)], [(3, 8), (-6, 7), (-9, -2)], [(-9, -2), (-13, -5)], width=.6) + piece(R, [(-3, 1), (4, -8), (9, -9)], [(9, -9), (8, -2), (3, 4)], [(3, 4), (-3, 1)], width=.5) + circle(-9, -6, .7, K) + "</g>"
    return out + '<g transform="translate(75 87)">' + path("M-1.500 -2H1.500V13H7V10H5V8H1.500V5H5V3H1.500z", R, width=.5) + path("M0 -2C-3 -5 -7 -7 -7 -11C-7 -15 -1 -15 0 -12C1 -15 7 -15 7 -11C7 -7 3 -5 0 -2zM0 -5C2 -7 4.500 -8.500 4.500 -11C4 -13 1 -12.500 0 -9.500C-1 -12.500 -4 -13 -4.500 -11C-4.500 -8.500 -2 -7 0 -5z", R, G, .8) + "</g>"


def white_cross_of_malta():
    return "".join(turned(path("M0 0L-4.500 -11L0 -8.500L4.500 -11z", S, width=.45), a) for a in (0, 90, 180, 270))


def rye_sheaf():
    """A narrow gold sheaf, ears above. 24 wide, 36 high."""
    out = "".join(turned(c.ear(G, stalk=18, beard=2, n=6), a, 0, 8) for a in (-26, 26, -16, 16, -6, 6))
    return out + path("M-4.500 7H4.500L3.500 11L6 19H-6L-3.500 11z", G, width=.6) + path("M-4 9H4M-2 11L-3 18M0 11V18M2 11L3 18", width=.6)


T["031359"] = lambda: arms("w", R, 4, "ABOIM DA NÓBREGA E GONDOMAR", sweetheart_lozenges(), (white_cross_of_malta(), 50, 13, 17), (rye_sheaf(), 50, 59, 38), scroll=S)
T["031304"] = lambda: arms("y", B, 3, "ATIÃES", (shell(S), 50, 24, 30), (c.rose(G, R, V), 25, 59, 34), (bunch(P, S), 76, 58, 35), tide(84, [S, B, S], 3.200, 2.500))


def maize_with_leaves():
    """A bare green stalk of maize with narrow bent leaves and a tassel, a few roots. 26 wide, 70 high."""
    out = tube([(0, 33), (0, 0), (0, -24)], [2.200, 1.900, 1.400], V, .45)[0] + "".join(turned(path("M0 0L-.7 -8L0 -11L.7 -8z", V, width=.4), a, 0, -23) for a in (-55, -28, 0, 28, 55)) + path("M0 32L-5 35M0 32L5 35M0 32V36", line=V, width=1.200)
    for y, s in ((22, 1), (15, -1), (7, 1), (-1, -1), (-9, 1), (-16, -1)):
        out += piece(V, [(0, y), (s * 6, y - 8), (s * 12, y - 2)], [(s * 12, y - 2), (s * 13, y + 2)], [(s * 13, y + 2), (s * 6, y - 4), (0, y + 3)], [(0, y + 3), (0, y)], width=.5)
    return out


def red_amphora():
    """A tall red jar with two small handles. 24 wide, 52 high."""
    out = "".join(path(f"M{s * 6} -20C{s * 11} -20 {s * 11} -14 {s * 9} -10", line=K, width=3) + path(f"M{s * 6} -20C{s * 11} -20 {s * 11} -14 {s * 9} -10", line=R, width=1.900) for s in (-1, 1))
    return out + piece(R, [(-5, -23), (-6, -18), (-11, -11), (-10, 6)], [(-10, 6), (-8, 18), (-6, 25)], [(-6, 25), (6, 25)], [(6, 25), (8, 18), (10, 6)], [(10, 6), (11, -11), (6, -18), (5, -23)], [(5, -23), (-5, -23)], width=.65) + path("M-8 -26H8V-23H-8z", R, width=.6)


def red_millstone(hole=S):
    """A red millstone seen a little from the side, its square hole askew. 40 wide."""
    return circle(1.500, 0, 19, R) + f'<circle cx="1.500" r="19" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(-1, 0, 18, R) + f'<circle cx="-1" r="18" fill="none" stroke="{K}" stroke-width=".5"/>' + turned(rect(-3, -3, 6, 6, hole, .6), 14)


T["031308"] = lambda: arms("g", S, 3, "CABANELAS - VILA VERDE", *pair(maize_with_leaves(), 19, 39, 66), (red_amphora(), 50, 39, 50), tide(74, [B, S, B, S, B, S, B], 2, 4), (red_millstone(B), 50, 89, 40))
T["031309"] = lambda: arms("r", G, 3, "CERVÃES", (blue_globe_with_white(), 50, 32, 43), (red_millstone(G), 32, 81, 30), (black_cog_with_spokes(), 68, 81, 31), folds="looped")


def black_cog_with_spokes():
    """A black wheel with eighteen teeth and eight spokes. 40 wide."""
    out = "".join(turned(path("M-1.800 -16V-20H1.800V-16z", K, width=.2), a) for a in range(0, 360, 20)) + f'<circle r="15" fill="none" stroke="{K}" stroke-width="4.500"/>'
    return out + "".join(turned(path("M0 0V-14", line=K, width=2.400), a) for a in range(0, 360, 45)) + circle(0, 0, 5, K) + circle(0, 0, 2, G)


def red_tailors_scissors():
    """Red scissors, points down, half open. 36 wide, 54 high."""
    one = path("M-1 -2L9 24C11 28 15 26 15 22L3 -8L-5 -14L-7 -10z", R, width=.6) + f'<circle cx="-10" cy="-18" r="6" fill="none" stroke="{K}" stroke-width="4.800"/><circle cx="-10" cy="-18" r="6" fill="none" stroke="{R}" stroke-width="3.500"/>'
    return M(one) + one + circle(0, -3, 1.100, K)


def green_toad():
    """A green toad that sits, to the left, a red eye. 58 wide, 38 high."""
    out = tube([(-8, 6), (-14, 11), (-20, 16)], [8, 5, 3.500], V, .6)[0] + path("M-20 14L-29 14L-26 16L-30 19L-24 19L-22 21L-18 17z", V, width=.5)
    out += piece(V, [(-28, -9), (-24, -16), (-16, -19)], [(-16, -19), (-4, -14), (12, -4), (24, 10)], [(24, 10), (24, 15), (14, 16)], [(14, 16), (0, 17), (-12, 8)], [(-12, 8), (-18, -1), (-26, -4)], [(-26, -4), (-28, -9)], width=.7)
    out += piece(V, [(26, 12), (16, 2), (4, 6)], [(4, 6), (2, 12), (10, 17)], [(10, 17), (20, 18), (26, 12)], width=.6) + path("M8 17L-8 17L-4 19L-9 22L0 21L10 21L20 18z", V, width=.5)
    return out + circle(-18, -14.500, 2, R) + circle(-18, -14.500, .9, K) + strokes([(-27, -8), (-20, -7), (-14, -9)], [(-8, -10), (4, -5), (14, 0)], width=.5)


T["031311"] = lambda: arms("r", G, 3, "COUCIEIRO", (red_tailors_scissors(), 50, 32, 50), (green_toad(), 50, 87, None, 58))


def crossed_cobs_below():
    """Two gold cobs in white husks on stalks that cross. 72 wide, 36 high."""
    one = f'<g transform="translate(20 -5) rotate(56) scale(.92)">{cob(G, S)}</g>' + path("M8 4L-10 15L-8.500 18L10 6z", S, width=.55)
    return M(one) + one


T["031313"] = lambda: arms("w", V, 3, "DOSSÃOS", (closed_crown(), 50, 20, 27), (fountain(), 50, 60, 31), (crossed_cobs_below(), 50, 91, None, 70), folds="looped")


def festive_arch():
    """A white scaffold of laths in three storeys with a cross on its top. 82 wide, 92 high."""
    bars = "M0 -46V-22M-5 -40H5"
    for y, w in ((-26, 19), (-22, 19), (-3, 29), (2, 29), (26, 40), (31, 40)):
        bars += f"M{-w} {y}H{w}"
    for x, a, b in ((14, -31, 0), (8, -29, -19), (21, -8, 28), (14, -7, 5), (26, -7, 5), (31, 21, 45), (17, 21, 45), (37, 22, 35), (24, 22, 34), (8, -7, 5)):
        bars += "".join(f"M{s * x} {a}V{b}" for s in (-1, 1))
    return path(bars, line=K, width=2.900) + path(bars, line=S, width=1.800)


T["031316"] = lambda: arms("w", V, 3, "FREIRIZ", *pair(bunch(G, S), 17, 19, 27), (festive_arch(), 50, 59, 94), folds="looped")
T["031317"] = lambda: arms("y", V, 3, "GÊME", (closed_crown(), 50, 18, 26), *pair(c.rose(G, R, S), 28, 56, 36), (cob(G, S), 50, 95, 34))


def fox():
    """A gold fox that stands, to the right, its tail low. 80 wide, 50 high."""
    out = piece(G, [(-19, -9), (-30, -5), (-35, 6)], [(-35, 6), (-41, 13), (-39, 21)], [(-39, 21), (-31, 20), (-26, 10)], [(-26, 10), (-22, 2), (-15, 0)], [(-15, 0), (-19, -9)], width=.65) + strokes([(-37, 9), (-34, 12), (-31, 12)], width=.5)
    for p, w in (([(-7, 0), (-5, 11), (-3, 17), (-5, 25)], [10, 5, 4, 3]), ([(21, 0), (22, 12), (23, 25)], [8, 4.500, 3])):
        out += tube(p, w, G, .6)[0]
    out += piece(G, [(-20, -8), (-10, -12), (0, -10), (13, -15)], [(13, -15), (24, -12), (25, -2)], [(25, -2), (22, 8), (12, 6)], [(12, 6), (0, 2), (-6, 5)], [(-6, 5), (-14, 12), (-22, 6), (-20, -8)], width=.7)
    leg = lambda pts: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in figures.soft(pts, 6))
    for front, back in (([(-19, 5), (-17, 12), (-12, 17), (-14, 25)], [(-10, 25), (-8, 16), (-11, 10), (-8, 5)]), ([(12, 5), (14, 14), (14, 25)], [(18, 25), (18, 14), (21, 6)])):
        out += path(leg(front) + "L" + leg(back)[1:], G, width=.6) + path(f"M{front[-1][0] - .5} 25h5.500l1.500 2h-7z", G, width=.45)
    out += piece(G, [(10, -14), (15, -24), (23, -26)], [(23, -26), (31, -23), (43, -13)], [(43, -13), (41, -10), (31, -13)], [(31, -13), (27, -9), (24, 0)], [(24, 0), (14, -4), (10, -14)], width=.65)
    out += path("M17 -24L15 -35L24 -26zM23 -26L26 -36L30 -23z", G, width=.55) + path("M18.500 -25L17 -31L22 -26z", K, width=.2) + circle(30, -18.500, 1, K) + circle(42, -12.500, 1.400, K)
    return out + strokes([(-8, -9), (0, -7), (8, -10)], [(-15, -5), (-9, 0), (-9, 5)], [(14, -8), (18, -2), (19, 4)], width=.5)


def eagle_legs():
    """Two white legs of an eagle with feathers, claws spread; they come from above. 44 wide, 44 high."""
    out = "".join(path(f"M{s * 13} 6L{s * 17} 18M{s * 17} 18L{s * 21} 21M{s * 17} 18L{s * 10} 21M{s * 17} 18L{s * 16} 22", line=K, width=3) + path(f"M{s * 13} 6L{s * 17} 18M{s * 17} 18L{s * 21} 21M{s * 17} 18L{s * 10} 21M{s * 17} 18L{s * 16} 22", line=S, width=2) for s in (-1, 1))
    half = piece(S, [(0, -24), (17, -24)], [(17, -24), (16, -14), (18, -6)], [(18, -6), (17, 2), (12, 10)], [(12, 10), (11, 3), (7, 1)], [(7, 1), (6, 8), (3, 4)], [(3, 4), (2, 12), (0, 8)], [(0, 8), (0, -24)], width=.6) + strokes([(12, -20), (12, -8), (14, 4)], [(6, -20), (7, -8), (8, 0)], [(3, -14), (3, -4), (2, 4)], width=.5)
    return out + half + M(half)


T["031323"] = lambda: arms("w", R, 3, "LAGE - VILA VERDE", (path("M-1 17V-6H-14V-8H-1V-17H1V-8H14V-6H1V17z", G, width=.4), 19, 20, 34), (fox(), 52, 62, None, 88), (eagle_legs(), 52, 21, 46))


def wooden_bird():
    """A toy bird of wood: red, blue wings with gold dots, a blue wheel with white dots. 84 wide, 62 high."""
    out = path("M10 6L41 -22L40 -27L44 -27L38 -20L42 -19L14 12z", R, width=.6) + piece(R, [(-28, 12), (-10, 6), (6, 6), (13, 2)], [(13, 2), (14, 12), (8, 22)], [(8, 22), (-6, 24), (-22, 20)], [(-22, 20), (-28, 12)], width=.65)
    out += circle(-31, 10, 7, R) + f'<circle cx="-31" cy="10" r="7" fill="none" stroke="{K}" stroke-width=".65"/>' + path("M-37 13L-37 19L-33 16.500z", G, width=.5) + circle(-32, 8, 2.300, S) + circle(-32, 8, 1.300, K)
    for x in (-16, 0):
        out += path(f"M{x - 6} 6L{x + 15} -26L{x + 14} -8L{x + 4} 9z", B, width=.6) + "".join(circle(x + a, b, 1.200, G) for a, b in ((-1, 2), (4, 3), (4, -5), (9, -6), (11, -15)))
    return out + circle(3, 22, 9, B) + f'<circle cx="3" cy="22" r="9" fill="none" stroke="{K}" stroke-width=".6"/>' + "".join(circle(3 + 5.500 * math.sin(a * math.pi / 3), 22 + 5.500 * math.cos(a * math.pi / 3), 1.200, S) for a in range(6)) + circle(3, 22, 1.300, S)


T["031324"] = lambda: arms("b", S, 3, "LANHAS", *pair(bunch(P, V), 23, 26, 36), (wooden_bird(), 50, 79, None, 80), folds="looped")


def gold_laurel_crown():
    """Two bent gold laurel twigs that cross below and leave a gap above. 52 wide, 46 high."""
    out = ""
    for s in (-1, 1):
        for i in range(12):
            a = math.radians(20 + i * 13)
            x, y = 18 * math.sin(a), 18 * math.cos(a)
            for off in (-32, 32):
                out += d.leaf(s * x, y, (90 - math.degrees(a) - 90 + off) if s > 0 else (180 - (90 - math.degrees(a) - 90 + off)), 8, 2, G, .4)
        out += f'<path d="M{s * -7} 22A18 18 0 0 {0 if s > 0 else 1} {s * 6} -17" fill="none" stroke="{G}" stroke-width="1.200"/>'
    return out


def bridge_of_loureira():
    """A white bridge with a railing, round arches on piers of stone. From side to side."""
    out = path("M-2 58H102V96H-2z", S, width=.65) + path("M-2 61.500H102M-2 65H102M-2 69H102" + "".join(f"M{x} 65v4" for x in range(2, 102, 6)), width=.45)
    out += path("M-2 53H102V56H-2z", S, width=.5) + "".join(rect(x, 53, 2, 5, S, .45) for x in range(1, 100, 9))
    for x, w in ((14, 11), (41, 11), (68, 11), (94, 10)):
        out += path(f"M{x - w} 98V80C{x - w} 66 {x + w} 66 {x + w} 80V98z", V, width=.65)
    return out + path("".join(f"M{x} {y}h5" for x in (25, 52, 79.5) for y in (76, 80, 84, 88, 92)), width=.45)


T["031325"] = lambda: arms("y", V, 3, "LOUREIRA", (gold_laurel_crown(), 50, 27, 44), bridge_of_loureira(), tide(93, [S, B, S, B], 1.900, 4), folds="looped")


def eucalyptus_of_moure():
    """A black trunk with roots and boughs, thin green leaves that hang. 40 wide, 60 high."""
    out = tube([(0, 26), (0, 6), (1, -14)], [5, 3.600, 1.500], K, .2)[0] + path("M0 10L-9 -2M0 4L10 -8M0 -2L-7 -12M1 -6L6 -18M-1 26C-6 26 -10 30 -17 29M1 26C6 26 10 30 17 29M0 26L-4 31M0 26L4 31", line=K, width=1.500)
    rows = ((-13, -2), (-9, -4), (-5, 0), (13, -8), (9, -9), (5, -4), (-10, -12), (-6, -13), (-3, -9), (8, -18), (4, -18), (0, -15), (-4, -21), (3, -25), (0, -27), (11, -13), (-12, -7), (15, -3))
    return out + "".join(turned(path("M0 -2C-2.500 2 -2 7 0 11C2 7 2.500 2 0 -2z", V, width=.4), -x * 1.500 + t, x, y) for x, y in rows for t in (-22, 14))


T["031328"] = lambda: arms("p", G, 3, "MOURE - VILA VERDE", (mitre(P, S), 50, 18, 27), *pair(bunch(R, V), 17, 17, 24), (eucalyptus_of_moure(), 50, 62, 62), tide(94, [B, S, B, S], 2.200, 3.500))


def flax_flower_white():
    """A white flower of flax with five petals, purple veins and dots. 26 wide, 32 high."""
    out = path("M0 4C1 9 1 13 -1 17", line=K, width=2) + path("M0 4C1 9 1 13 -1 17", line=S, width=1.200)
    petal = path("M0 0C-7 -4 -8 -13 0 -15C8 -13 7 -4 0 0z", S, width=.6) + path("M0 -2V-10M-1 -3L-3 -9M1 -3L3 -9", line=P, width=.6)
    return out + "".join(turned(petal, a, 0, 0) for a in range(0, 360, 72)) + "".join(turned(circle(0, -5, 1.200, P), a) for a in range(36, 396, 72)) + circle(0, 0, 1.500, P)


def gold_vase():
    """A gold vase with a slender neck and a broad rim. 32 wide, 52 high."""
    out = piece(G, [(-4, -23), (-4, -12), (-12, -4), (-16, 8)], [(-16, 8), (-15, 18), (-8, 26)], [(-8, 26), (8, 26)], [(8, 26), (15, 18), (16, 8)], [(16, 8), (12, -4), (4, -12), (4, -23)], [(4, -23), (-4, -23)], width=.7) + f'<ellipse cy="-24" rx="9" ry="2" fill="{G}" stroke="{K}" stroke-width=".6"/>'
    return out + strokes([(12, 4), (12, 14), (7, 22)], [(9, 4), (9, 13), (5, 21)], width=.5)


T["031330"] = lambda: arms("y", B, 3, "OLEIROS - VILA VERDE", *pair(flax_flower_white(), 21, 22, 33), (gold_vase(), 50, 65, 47), tide(93, [S, B, S], 2.600, 3))


def chestnut_with_burrs():
    """A green chestnut twig, three spiny green burrs that open white. 34 wide, 40 high."""
    out = path("M10 18C6 8 0 0 -4 -14M4 6L-9 4M2 2L13 -2M-1 -4L-10 -6", line=V, width=1.500)
    out += "".join(d.leaf(x, y, a - 90, h, 4, V, .5) for x, y, a, h in ((-4, -13, -10, 14), (0, -2, 40, 15), (6, 9, 100, 13), (6, 10, -80, 14), (-2, -8, -60, 11), (-3, -9, 45, 11), (12, -2, 70, 9)))
    burr = "".join(turned(path("M-1 -4L0 -7L1 -4z", V, width=.3), a) for a in range(0, 360, 30)) + circle(0, 0, 4.600, V) + f'<circle r="4.600" fill="none" stroke="{K}" stroke-width=".5"/>' + circle(0, 0, 2.500, S) + f'<circle r="2.500" fill="none" stroke="{K}" stroke-width=".4"/>'
    return out + "".join(f'<g transform="translate({x} {y})">{burr}</g>' for x, y in ((-10, 3), (13, -5), (-11, -9)))


def black_jug_with_band():
    """A black clay jug with a handle and a white pattern. 28 wide, 40 high."""
    out = path("M6 -16C14 -16 15 -6 11 2", line=K, width=2.600)
    out += piece(K, [(-7, -18), (-5, -12), (-11, -6), (-10, 4)], [(-10, 4), (-8, 14), (-6, 20)], [(-6, 20), (6, 20)], [(6, 20), (8, 14), (10, 4)], [(10, 4), (11, -6), (5, -12), (7, -18)], [(7, -18), (-7, -18)], width=.3)
    return out + path("M-10.500 -3H10.500M-10.500 3H10.500M-10 1L-7 -1L-4 1L-1 -1L2 1L5 -1L8 1L10 0M-6 -14H6", line=S, width=.8)


T["031331"] = lambda: arms("r", G, 3, "PARADA DE GATIM", (red_globe_with_gold(S), 50, 27, 40), (chestnut_with_burrs(), 23, 64, 40), (black_jug_with_band(), 79, 63, 36), tide(90, [B, S, B, S], 2.600, 3))
T["031335"] = lambda: arms("r", G, 3, "PICO - VILA VERDE", path("M-2 104C6 86 20 82 34 80C44 78 48 74 50 70C52 74 56 78 66 80C80 82 94 86 102 104V124H-2z", B, width=.7), (tropics.palm_tree(V, stem=V, high=66, leaves=11, long=30, thick=7, roots=False), 50, 41, 68), *pair(cob(R, V), 18, 57, 42))


T["031337"] = lambda: arms("r", S, 3, "PONTE - VILA VERDE", (stone_pine().replace(f'"{P}"', f'"{V}"'), 50, 38, 66), *pair(figures.raven_leaning(), 21, 52, 15), (stone_bridge([(-34, 7, 9), (0, 14, 15), (34, 7, 9)], 22, 7, R, S, 5), 50, 86, None, 104), tide(97, [B, S, B, S], 2.200, 4))


def gold_wing():
    """One gold wing whose feathers curl, bent to the right. 34 wide, 46 high."""
    out = "".join(piece(G, [(-6, y), (4, y - 5), (x, y - 4)], [(x, y - 4), (x + 4, y + 1), (x + 1, y + 5)], [(x + 1, y + 5), (x - 1, y + 2), (x - 4, y + 2)], [(x - 4, y + 2), (2, y + 3), (-6, y + 5)], [(-6, y + 5), (-6, y)], width=.55) for x, y in ((2, 17), (9, 11), (13, 5), (14, -1), (11, -7), (6, -13)))
    return out + piece(G, [(-12, 22), (-4, 18), (-3, 8)], [(-3, 8), (0, -2), (-6, -10)], [(-6, -10), (-2, -14), (-1, -20)], [(-1, -20), (-7, -24), (-11, -21)], [(-11, -21), (-7, -18), (-10, -15)], [(-10, -15), (-16, -12), (-14, -4)], [(-14, -4), (-8, 2), (-9, 10)], [(-9, 10), (-10, 16), (-14, 18)], [(-14, 18), (-12, 22)], width=.65) + strokes([(-10, -8), (-5, 0), (-6, 10)], [(-9, 14), (-7, 17)], width=.5)


T["031366"] = lambda: arms("Q yg", V, 4, "UNIÃO DAS FREGUESIAS DE PICO\n=DE REGALADOS, GONDIÃES E MÓS", (turned(palm(G, 70, 15, 11), -88), 50, 17, None, 68), (gold_wing(), 50, 56, 50), *pair(gold_disc_of_mill(), 33, 96, 25), scroll=S)


def gold_disc_of_mill():
    return circle(1, 0, 19, G) + f'<circle cx="1" r="19" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(-1, 0, 18, G) + f'<circle cx="-1" r="18" fill="none" stroke="{K}" stroke-width=".5"/>' + rect(-3, -2.500, 5, 5, V, .6)


def purple_cask():
    """A purple cask on its side, four gold hoops with black nails. 54 wide, 38 high."""
    out = piece(P, [(-25, -14), (0, -20), (25, -14)], [(25, -14), (29, 0), (25, 14)], [(25, 14), (0, 20), (-25, 14)], [(-25, 14), (-29, 0), (-25, -14)], width=.7) + path("M-28 -5C-10 -7 10 -7 28 -5M-28 5C-10 7 10 7 28 5M-26 -11C-10 -14 10 -14 26 -11M-26 11C-10 14 10 14 26 11", width=.5)
    for x, h in ((-22, 14.8), (-8, 18.2), (8, 18.2), (22, 14.8)):
        out += path(f"M{x - 2} {-h}H{x + 2}C{x + 2 + x * .1:.1f} {-h * .4:.1f} {x + 2 + x * .1:.1f} {h * .4:.1f} {x + 2} {h}H{x - 2}C{x - 2 + x * .1:.1f} {h * .4:.1f} {x - 2 + x * .1:.1f} {-h * .4:.1f} {x - 2} {-h}z", G, width=.55) + "".join(circle(x + x * .06, y, .7, K) for y in (-9, 0, 9))
    return out


T["031340"] = lambda: arms("p", S, 3, "SABARIZ", *pair(wheel_with_teeth(R, 14, 6), 24, 25, 33), (purple_cask(), 50, 82, None, 54))


def gold_balance_with_sword():
    """A gold balance with chains; before it an upright wavy white sword with a gold hilt. 72 wide, 60 high."""
    b = recoloured(red_balance_white_pans(), R, G).replace(f'stroke="{R}"', f'stroke="{G}"').replace(f'fill="{S}"', f'fill="{G}"')
    blade = path("M-2.500 12" + "".join(f"q{-2 if i % 2 else 2} -4 0 -8" for i in range(5)) + "L0 -35L2.500 -28" + "".join(f"q{2 if i % 2 else -2} 4 0 8" for i in range(5)) + "z", S, width=.55)
    return b + blade + path("M-9 11H9V14H-9zM-1.500 14H1.500V22H-1.500z", G, width=.5) + circle(0, 24, 2.400, G)


T["031350"] = lambda: arms("y", V, 3, "PRADO - SÃO MIGUEL - VILA VERDE", *pair(c.vine_leaf(S), 21, 22, 27), (gold_balance_with_sword(), 50, 66, None, 64))


def small_flax_flower():
    """A blue flower with five petals, white in the middle. 13 wide."""
    return "".join(turned(path("M0 0C-3.500 -2 -3.500 -6 0 -6.500C3.500 -6 3.500 -2 0 0z", B, S, .5), a) for a in range(0, 360, 72)) + circle(0, 0, 1.400, S)


def chestnut_of_soutelo():
    """A green chestnut with large leaves, roots and white fruit. 62 wide, 60 high."""
    return apple_tree(S)


def crossed_distaffs():
    """Two black distaffs with blue wool, crossed. 60 wide, 32 high."""
    one = turned(path("M-1.200 -18H1.200V30H-1.200z", K, width=.2) + piece(B, [(-2, -4), (-7, -11), (-6, -20)], [(-6, -20), (0, -25), (6, -20)], [(6, -20), (7, -11), (2, -4)], [(2, -4), (-2, -4)], width=.6) + path("M-6.500 -16L5 -9M-6 -11L4 -5M-4 -21L6.500 -13M6.500 -16L-5 -9M6 -11L-4 -5M4 -21L-6.500 -13M0 -25V-29", width=.6) + path("M-3 -4H3V-1H-3z", K, width=.2), 60)
    return M(one) + one


T["031352"] = lambda: arms("Q gy", G, 4, "SOUTELO - VILA VERDE", *((small_flax_flower(), 8 + i * 21 + (j % 2) * 10.5, 7 + j * 14.5, 12) for j in range(8) for i in range(5) if not (j in (1, 2, 3) and 1 <= i + (j % 2) * .5 <= 3)), (chestnut_of_soutelo(), 50, 40, 60), (crossed_distaffs(), 50, 89, None, 64))
T["031355"] = lambda: arms("Q gw", S, 3, "VALDREU", (red_globe_with_gold(R), 50, 24, 36), *pair(bunch(P, V), 23, 49, 31), mound(70, 90, V, 70, 46), mound(70, 90, V, 34, 46), tide(90, [S, B, S, B], 3, 2.500))


def fountain_house():
    """A white pillar of stone in rounded courses on a broad foot, two spouts, a finial. 40 wide, 74 high."""
    out = path("M-20 37V30H-17V22H17V30H20V37zM-10.500 22C-12 20 -12 18 -10.500 16C-12 14 -12 13 -10.500 11C-12 9 -12 7 -10.500 5C-12 3 -12 2 -10.500 0C-12 -2 -12 -4 -10.500 -6C-12 -8 -12 -10 -10.500 -12H10.500C12 -10 12 -8 10.500 -6C12 -4 12 -2 10.500 0C12 2 12 3 10.500 5C12 7 12 9 10.500 11C12 13 12 14 10.500 16C12 18 12 20 10.500 22z", S, width=.7)
    out += path("M-15 -12L-13 -16H13L15 -12zM-11 -16L-8 -21H8L11 -16zM-4 -21C-6 -26 -2 -28 0 -36C2 -28 6 -26 4 -21z", S, width=.65)
    out += path("M-20 30H20M-10.500 11H10.500M-10.500 0H10.500M-10.500 16H10.500M-10.500 5H10.500M-10.500 -6H10.500M-13 26H13M-4 -12V-6M5 -6V0M-3 0V5M4 5V11M-5 11V16M3 16V22M-10 30V37M0 30V37M10 30V37M-6 22V26M7 26V30", width=.5)
    return out + "".join(path(f"M{s * 11} 6H{s * 15}V10M{s * 15} 10V21", line=K, width=1.900) + path(f"M{s * 15} 9V22", line=B, width=1.200) for s in (-1, 1))


T["031370"] = lambda: arms("w", V, 4, "VILA VERDE E BARBUDO", *pair(c.star(6, G), 19, 22, 28), (fountain_house(), 50, 54, 66), tide(90, [S, B, S], 3, 2.500), scroll=S, folds="looped")


# Vizela
def blue_basin():
    """A blue fountain of two cups with jets that bend to both sides. 34 wide, 38 high."""
    jets = "M0 -8V-18M0 -10C-2 -18 -7 -18 -8 -10M0 -10C2 -18 7 -18 8 -10M0 -9C-4 -22 -13 -20 -14 -6V2M0 -9C4 -22 13 -20 14 -6V2"
    return f'<path d="{jets}" fill="none" stroke="{B}" stroke-width="1.300" stroke-dasharray="2.200 .8"/>' + path("M-17 3H17C15 8 8 9 3 10V13L7 18H-7L-3 13V10C-8 9 -15 8 -17 3zM-2 3V-3C-5 -3 -8 -5 -9 -7H9C8 -5 5 -3 2 -3V3z", B, width=.55)


def small_red_balance_sword():
    """A red balance on an upright flaming red sword. """
    return green_balance_red_sword().replace(f'"{V}"', f'"{R}"').replace(f'stroke="{S}"', f'stroke="{R}"')


T["031408"] = lambda: arms("b", G, 4, "UNIÃO DAS FREGUESIAS DE CALDAS\n=DE VIZELA (SÃO MIGUEL E SÃO JOÃO)", (small_red_balance_sword(), 50, 20, 36), *pair(blue_basin(), 24, 51, 36), (stone_bridge([(-34, 12, 14), (0, 13, 18), (34, 12, 14)], 25, 6, S, K, 6), 50, 86, None, 104), tide(98, [B, S, B], 2.600, 3), scroll=S)
T["031404"] = lambda: arms("b", G, 3, "INFIAS - VIZELA", (mill_wheel_askew().replace(f'"{R}"', f'"{V}"').replace(f'"{B}"', f'"{G}"'), 25, 24, 35), (wheel_with_teeth(R, 16), 75, 24, 35), *(bar(y, 7, col, 2.400, 3) for y, col in ((53, B), (60, S), (67, B))), (bunch(P, V), 50, 96, 38))


def crossed_burning_torches():
    """Two short white torches, crossed, with gold and red flames. 36 wide, 40 high."""
    one = turned(path("M-2.500 -6H2.500V22H-2.500z", S, width=.6) + piece(R, [(-3, -6), (-7, -12), (-4, -19)], [(-4, -19), (-2, -14), (0, -22)], [(0, -22), (5, -16), (3, -6)], [(3, -6), (-3, -6)], width=.55) + piece(G, [(-1.500, -6), (-3, -11), (0, -15)], [(0, -15), (3, -11), (1.500, -6)], [(1.500, -6), (-1.500, -6)], width=.35), 34)
    return M(one) + one


T["031406"] = lambda: arms("y", B, 3, "VIZELA - SANTO ADRIÃO", (crossed_burning_torches(), 50, 25, 38), *pair(bunch(G, S), 20, 52, 31), (stone_bridge([(-30, 10, 13), (0, 10, 13), (30, 10, 13)], 22, 6, S, K, 5), 50, 83, None, 104), tide(92, [S, B, S, B], 2.200, 3))


def white_flax_plants():
    """Three plants of flax, white with gold flowers, the middle one the largest. 84 wide, 48 high."""
    def plant(k, x, y):
        out = path("M0 20V-12M0 8L-10 -4M0 6L10 -4M0 16L-7 10M0 16L7 10", line=S, width=1.300) + "".join(d.leaf(a, b, t, 7, 1.500, S, .35) for a, b, t in ((0, 12, -150), (0, 12, -30), (0, 2, -140), (0, 2, -40), (-6, 1, -160), (6, 1, -20)))
        bloom = "".join(turned(path("M0 0C-3 -2 -3 -5 0 -5.500C3 -5 3 -2 0 0z", G, width=.4), t) for t in range(0, 360, 72)) + circle(0, 0, 1.200, G)
        return f'<g transform="translate({x} {y}) scale({k})">' + out + "".join(f'<g transform="translate({a} {b})">{bloom}</g>' for a, b in ((0, -14), (-11, -6), (11, -6))) + "</g>"
    return plant(1, 0, 4) + plant(.8, -28, 6) + plant(.8, 28, 6)


def shield_with_five():
    """A small white shield with five blue ones on it, the outer two lie on their side. 24 wide, 28 high."""
    return path("M-12 -14H12V3C12 10 5 13 0 15C-5 13 -12 10 -12 3z", S, width=.7) + "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.95)">{d.quina(few=True)}</g>' for x, y, a in ((0, 0, 0), (0, -8, 0), (0, 8, 0), (-7.5, 0, -90), (7.5, 0, 90)))


T["031401"] = lambda: arms("y", V, 4, "SANTA EULÁLIA - VIZELA", (shield_with_five(), 50, 21, 28), (turned(palm(S, 76, 15, 11), 86), 50, 50, None, 76), (white_flax_plants(), 50, 86, None, 80))


def rings_with_crown():
    """Two gold rings in one another under an open gold crown. 36 wide, 40 high."""
    out = "".join(f'<circle cx="{x}" cy="9" r="9.500" fill="none" stroke="{K}" stroke-width="3.400"/><circle cx="{x}" cy="9" r="9.500" fill="none" stroke="{G}" stroke-width="2.200"/>' for x in (-6, 6))
    return out + path("M-13 -4L-16 -16L-9.500 -9L-7 -18L-2 -10L0 -19L2 -10L7 -18L9.500 -9L16 -16L13 -4z", G, width=.6) + "".join(circle(x, y, 1.300, G) for x, y in ((-16, -17), (-7, -19), (0, -20), (7, -19), (16, -17))) + "".join(circle(x, -6, 1, V) for x in (-8, 0, 8))


T["031410"] = lambda: arms("w", R, 3, "TAGILDE - VIZELA", (rings_with_crown(), 50, 25, 38), *pair(bunch(G, S), 26, 60, 34), (mill_wheel_askew().replace(f'"{B}"', '"#n"').replace(f'"{R}"', f'"{S}"').replace('"#n"', f'"{R}"'), 50, 91, 36), folds="looped")
