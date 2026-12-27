"""Flags of the parishes of the district of Porto, drawn from their descriptions in the Diário da República. See parishes.py."""
from parishes_11 import *
import charges as c
from charges import sheep

T = {}


def mound(top, low, fill=V, mid=50, broad=None):
    """A round hill from side to side."""
    broad = broad or 56
    return path(f"M{mid - broad} 126V{low}C{mid - broad * .6} {low} {mid - broad * .42} {top} {mid} {top}C{mid + broad * .42} {top} {mid + broad * .6} {low} {mid + broad} {low}V126z", fill, width=.7)


def pine_of_ansiaes():
    """A white pine twig with thin leaves and two gold cones. 34 wide, 62 high."""
    out = tube([(2, 0), (1, -16), (0, -30), (-4, -46), (-6, -60)], [3.500, 3, 3, 2.500, 1.500], S, .5)[0] + tube([(0, -26), (8, -34), (14, -40)], [2.500, 2, 1.400], S, .5)[0] + tube([(0, -28), (-8, -32), (-14, -34)], [2.500, 2, 1.400], S, .5)[0]
    for x, y, a in ((-7, -58, -14), (-5, -50, -40), (-3, -44, 30), (14, -40, 40), (9, -36, 5), (-14, -34, -60), (-9, -32, -20), (-5, -52, 20), (13, -39, 75)):
        out += "".join(turned(path("M-.7 0L0 -13L.7 0z", S, width=.35), a + b, x, y) for b in (-30, -15, 0, 15, 30))
    return out + "".join(f'<g transform="translate({x} {y}) scale(2.68)">{cone(G)}</g>' for x, y in ((10, -22), (-9, -20)))


T["130103"] = lambda: arms("w", V, 3, "ANSIÃES", *pair(pine_of_ansiaes(), 19, 34, 58), (palm(G, 62, 19, 9), 50, 36, 60), (stone_bridge([(0, 27, 17)], 32, 6, S, K, 8), 50, 82, None, 104), tide(95, [S, B, S, B], 2.600, 3), folds="looped")


def crowned_oak():
    """A white oak that stands in an old crown of gold. 44 wide, 66 high."""
    out = big_oak(S, 44, 66)
    return out + group(antique_open_crown(G), 0, -14, .85)


T["130143"] = lambda: arms("y", V, 3, "UNIÃO DAS FREGUESIAS DE BUSTELO,\n=CARNEIRO E CARVALHO DE REI", *pair(bunch(S, S), 19, 18, 26), (cob(G, G), 50, 18, 25), (crowned_oak(), 50, 69, 64), (M(sheep(S)), 16, 76, None, 27), (sheep(S), 84, 76, None, 27))


def three_cobs(fruit=S, leaf=V):
    return turned(cob(fruit, leaf, stalk=8), -34) + turned(cob(fruit, leaf, stalk=8), 34) + group(cob(fruit, leaf, stalk=8), 0, -4) + path("M-4 14H4V18H-4z", leaf, width=.4)


def stone_wheel(fill=K, hole=G):
    return circle(0, 0, 14, fill) + f'<circle r="11.500" fill="none" stroke="{S if fill == K else K}" stroke-width=".5"/>' + rect(-2.200, -2.200, 4.400, 4.400, hole, .5)


T["130107"] = lambda: arms("g", G, 3, "CANDEMIL - AMARANTE", (stone_wheel(), 50, 18, 27), *pair(three_cobs(), 22, 45, 38), hills((22, 77, 34), (78, 77, 34)), tide(96, [S, B, S], 2.200, 3, 111), bar(110.500, 14, V, 2.200, 3))
T["130144"] = lambda: arms("w", R, 3, "UNIÃO DAS FREGUESIAS DE\n=FIGUEIRÓ (SANTIAGO E SANTA CRISTINA)", (turned(palm(G, 60, 19, 8), 82), 50, 24, None, 74), (scallop(S), 50, 21, 29), (bunch(G, S), 22, 58, 34), (cog(S, 14, 12), 76, 58, 27), tide(89, [S, B, S, B], 2.800, 3))
T["130112"] = lambda: arms("y", R, 3, "FREGIM", (cross_of_malta(S), 50, 22, 35), (bunch(P, S), 23, 59, 36), (cog(G, 12, 12), 77, 60, 34), tide(88, [S, B, S, B], 2.600, 3), folds="looped")


def plume(fill=R):
    """A feather. 16 wide, 54 high."""
    out = piece(fill, [(0, 18), (-7, 8), (-8, -8), (-4, -22), (1, -28)], [(1, -28), (6, -20), (8, -6), (6, 9), (0, 18)], width=.6) + path("M0 26C-.5 10 0 -8 1 -26", width=.8)
    return out + "".join(strokes([(0, y), (s * 4, y - 4), (s * 6.700, y - 8)], width=.35) for y in range(16, -16, -4) for s in (-1, 1))


T["130115"] = lambda: arms("r", S, 3, "FRIDÃO", *[(turned(plume(), a), 50, 19, None, 44) for a in (-58, 58)], path("M-4 126V80C18 78 26 37 50 37C74 37 82 78 104 80V126z", V, width=.7), (stone_bridge([(-30, 14, 13), (0, 14, 13), (30, 14, 13)], 26, 0, S, K), 50, 88, None, 104), tide(98, [B, S, B, S], 2.200, 3), folds="looped")


def jug(fill=K):
    """A pitcher of clay with one handle. 28 wide, 40 high."""
    line = S if fill == K else K
    out = path("M5 -15C17 -18 18 -4 11 0", line=fill, width=2.600) + piece(fill, [(-4, -14), (-12, -7), (-14, 2), (-9, 13), (-6, 18)], [(-6, 18), (6, 18)], [(6, 18), (9, 13), (14, 2), (12, -7), (4, -14)], [(4, -14), (-4, -14)], width=.5)
    return out + path("M-4 -13L-5 -19H5L4 -13z", fill, line, .4) + path("M-6 -19H6V-21H-6z", fill, line, .4)


def water_wheel(fill=V):
    """A mill wheel with paddles. 36 wide."""
    out = "".join(turned(path("M-2.500 -13L-4 -18H3L2.500 -13z", fill, width=.5), a) for a in range(0, 360, 36))
    ring_ = lambda r, w: f'<circle r="{r}" fill="none" stroke="{K}" stroke-width="{w + 1}"/><circle r="{r}" fill="none" stroke="{fill}" stroke-width="{w}"/>'
    out += ring_(12.500, 2.600) + "".join(turned(path("M-.9 -11V11H.9V-11z", fill, width=.4), a) for a in range(0, 180, 45))
    return out + circle(0, 0, 3, fill) + f'<circle r="3" fill="none" stroke="{K}" stroke-width=".5"/>'


T["130117"] = lambda: arms("b", S, 3, "GONDAR - AMARANTE", f'<g transform="translate(50 50) rotate(45)">{rect(-90, -13, 180, 26, B, .7)}</g>', (turned(scallop(G), -45), 20, 20, 21), (lis(G), 50, 50, 23), (turned(scallop(G), -45), 80, 80, 21), (jug(), 78, 25, 37), (water_wheel(), 25, 74, 40), tide(97, [B, S, B, S, B], 2, 3))


def church_of_jazente():
    """White, with battlements: a tall front between two round chapels. 56 wide, 48 high."""
    out = ""
    for s in (-1, 1):
        out += path(f"M{s * 28} 0V-23H{s * 9}V0z", S, width=.6) + path(f"M{s * 27} -28C{s * 25} -34 {s * 14} -34 {s * 12} -28V-26H{s * 27}z", S, width=.55) + path("M" + "L".join(f"{s * a} {b}" for a, b in ((29, -21), (29, -28), (25.500, -28), (25.500, -25.500), (22, -25.500), (22, -28), (18.500, -28), (18.500, -25.500), (15, -25.500), (15, -28), (9, -28), (9, -21))) + "z", S, width=.55)
        out += path(f"M{s * 19} -15.500L{s * 22} -12L{s * 19} -8.500L{s * 16} -12z", R, width=.5)
    out += path("M-10 0V-39H-6V-36H-3V-39H3V-36H6V-39H10V0z", S, width=.65) + path("M-4.500 0V-9C-4.500 -14 4.500 -14 4.500 -9V0z", R, width=.6) + path("M-3 -25V-30C-3 -33 3 -33 3 -30V-25z", R, width=.5)
    return out + path("M-.9 -39V-43H-3V-44.800H-.9V-47.500H.9V-44.800H3V-43H.9V-39z", S, width=.4)


T["130118"] = lambda: arms("y", R, 3, "JAZENTE - AMARANTE", (lis(G), 50, 18, 27), (church_of_jazente(), 50, 58, 46), (bunch(G, S), 12, 53, 24), (cob(G, S), 88, 54, 24), tide(88, [S, B, S, B], 2.600, 3))


def ink_with_quill(quill=B):
    out = turned(path("M0 6C-4 -4 -3 -18 1 -27C6 -18 5 -4 1 6z", quill, width=.5) + path("M.5 9V-25", width=.6), 6, 1, -8)
    return out + path("M-8 9C-9 3 -5 1 -4 0V-3H4V0C5 1 9 3 8 9z", K, S, .5) + path("M-5.500 -3H5.500V-5H-5.500z", K, S, .4) + path("M-6 5H6", line=S, width=.5)


T["130119"] = lambda: arms("g", S, 3, "LOMBA - AMARANTE", (ink_with_quill(), 50, 22, 40), *pair(bunch(P, V), 23, 54, 32), mound(72, 97), tide(97, [S, B, S, B], 2.200, 3))


def tower_of_louredo():
    """Blue, joints and windows of gold. 54 wide, 62 high."""
    out = path("M-26 0V-57H-20V-54H-15V-57H-8V-54H-3V-57H3V-54H8V-57H15V-54H20V-57H26V0z", B, width=.7)
    r, marks = random.Random(1), ""
    for i, y in enumerate(range(-53, 1, 4)):
        marks += (f"M-26 {y}H26" if y < 0 else "") + ("".join(f"M{x} {y}V{y + 4}" for x in range(-23 + i % 2 * 4, 26, 8)) if y < 0 else "")
    out += path(marks, line=G, width=.8)
    for y in (-15, -39):
        out += path(f"M-15 {y}V{y - 9}C-15 {y - 14} -8.500 {y - 14} -8.500 {y - 9}V{y}zM-7 {y}V{y - 9}C-7 {y - 14} -.5 {y - 14} -.5 {y - 9}V{y}z", G, width=.7)
    return out


def laurel_sprig(high=30):
    return branch([(0, 14), (0, 4), (0, -6), (0, -15)], V, "", V, "laurel", long=9, step=4)


T["130120"] = lambda: arms("b", S, 3, "LOUREDO - AMARANTE", *[(laurel_sprig(), x, y, 34) for x, y in ((10, 21), (10, 61), (10, 101), (90, 21), (90, 61), (90, 101), (30, 4), (50, 10), (70, 4), (30, 104), (50, 106), (70, 104))], (tower_of_louredo(), 50, 55, 62))


def chapel_of_lufrei():
    """White stone with a round gate and a belfry. 42 wide, 58 high."""
    out = path("M-20 0V-27L-7 -35H7L20 -27V0z", S, width=.7) + path("M-21 -25.500L-7 -34.500V-37.500L-21 -28.500zM21 -25.500L7 -34.500V-37.500L21 -28.500z", S, width=.5) + path("M-7 -35V-49L0 -53L7 -49V-35z", S, width=.65) + courses(-19, 19, -26, 0, S)
    out += path("M-6.500 0V-10C-6.500 -18 6.500 -18 6.500 -10V0z", B, width=.7) + path("M-1.600 -21V-26C-1.600 -28 1.600 -28 1.600 -26V-21z", B, width=.5) + path("M-4 -39V-44C-4 -48.500 4 -48.500 4 -44V-39z", B, width=.55)
    return out + group(bell(G), 0, -42.500, .55) + path("M-.9 -52V-55.500H-3V-57.200H-.9V-60H.9V-57.200H3V-55.500H.9V-52z", S, width=.4)


T["130121"] = lambda: arms("y", B, 3, "LUFREI", *pair(three_ears(tie=S).replace(f'fill="{V}"', f'fill="{G}"'), 21, 23, 36), (chapel_of_lufrei(), 50, 60, 56), tide(94, [S, B, S], 2.600, 3))


def tower_of_mancelos():
    """A black bell tower with white joints and two bells. 34 wide, 88 high."""
    out = path("M-15 0V-70H15V0z", K, S, .6) + path("M-17 -48H17V-51H-17zM-18 -68H18V-71.500H-18z", K, S, .5)
    out += path("".join(f"M-15 {y}H15" for y in range(-66, 0, 4)) + "".join(f"M{x} {y}V{y + 4}" for i, y in enumerate(range(-70, 0, 4)) for x in range(-12 + i % 2 * 3, 15, 6)), line=S, width=.45) + path("M-17 -48H17V-51H-17zM-18 -68H18V-71.500H-18z", K, S, .5)
    out += path("M-13 -71.500C-8 -72 -4 -75 0 -80C4 -75 8 -72 13 -71.500z", K, S, .5) + "".join(path(f"M{x - 2} -71.500L{x} -81L{x + 2} -71.500z", K, S, .4) for x in (-15.500, 15.500)) + path("M-.9 -79V-84H-3V-86H-.9V-89H.9V-86H3V-84H.9V-79z", K, S, .3)
    for x in (-6.500, 6.500):
        out += path(f"M{x - 4} -53V-61C{x - 4} -66.500 {x + 4} -66.500 {x + 4} -61V-53z", S, width=.5) + group(bell(K, S), x, -57.500, .6)
    return out + path("M-3 -31V-39H3V-31z", S, width=.5) + path("M-6 0V-15C-6 -21 6 -21 6 -15V0z", S, width=.6)


T["130123"] = lambda: arms("r", S, 3, "MANCELOS - AMARANTE", (tower_of_mancelos(), 50, 53, 88), (bunch(P, V), 16, 58, 33), (cob(R, V), 84, 58, 35))


def she_wolf():
    """It sits back on its paws and looks to the left. 40 wide, 28 high."""
    out = tube([(16, -8), (22, -10), (24, -4), (21, 0)], [2.600, 3.400, 3, 1], S, .5)[0]
    for x, y in ((9, -2), (-10, -1)):
        out += tube([(x, -9), (x - 2, -4), (x - 5, y + .5)], [4.500, 3, 2.200], S, .45)[0]
    out += piece(S, [(-12, -21), (-4, -18), (6, -17), (16, -13)], [(16, -13), (19, -6), (14, 0), (6, 0)], [(6, 0), (2, -5), (-6, -5), (-11, -7)], [(-11, -7), (-15, -14), (-12, -21)], width=.65)
    for x in (12, -7):
        out += tube([(x, -8), (x - 1, -3), (x - 4, .5)], [5.500, 3.400, 2.200], S, .45)[0]
    out += piece(S, [(-15, -12), (-17, -19)], [(-17, -19), (-22, -17), (-24, -19), (-19, -23.500), (-16, -25)], [(-16, -25), (-12, -24), (-8, -17)], [(-8, -17), (-15, -12)], width=.6) + path("M-16 -24.500L-16.500 -29L-12.500 -24.500z", S, width=.45)
    return out + circle(-18.500, -21.500, .7, K)


def little_shield(fill, charge):
    return path("M-8 -10H8V1C8 7 4 9.500 0 12C-4 9.500 -8 7 -8 1z", fill, width=.6) + charge


GYRON = "".join(path(p, c, width=.35) for p, c in (("M0 0L-8 -10H0z", S), ("M0 0V-10H8z", K), ("M0 0L8 -10V0z", S), ("M0 0H8V1C8 4 7 6 5.500 7.500z", K), ("M0 0L5.500 7.500C4 9.500 2 11 0 12z", S), ("M0 0V12C-2 11 -4 9.500 -5.500 7.500z", K), ("M0 0L-5.500 7.500C-7 6 -8 4 -8 1V0z", S), ("M0 0H-8V-10z", K)))


T["130126"] = lambda: arms("w", B, 3, "PADRONELO", (little_shield(G, path("M-8 -10L-5 -10L7.500 4.500L5 8L-8 -7zM8 -10L5 -10L-7.500 4.500L-5 8L8 -7z", R, width=.4)), 15, 18, 26), (little_shield(S, GYRON), 85, 18, 26), (she_wolf(), 50, 19, 26), path("M-4 126V112L40 68H60L104 112V126z", S, width=.7), (path("M-11 0L-9.500 -26H9.500L11 0z", G, width=.7) + courses(-9.500, 9.500, -25, 0, G) + path("M-13 -26V-34H-8.500V-31H-5V-34H-1.800V-31H1.800V-34H5V-31H8.500V-34H13V-26z", G, width=.65) + path("M-5 0V-8C-5 -14 5 -14 5 -8V0z", R, width=.6) + path("M-1.600 -17V-22H1.600V-17z", R, width=.5), 50, 50, 37), bar(100, 7, B, 2.200, 4))


def belfry_of_three():
    """White stone, three arches with gold bells, a cross and two pinnacles. 64 wide, 46 high."""
    out = path("M-29 0V-24H29V0z", S, width=.7) + courses(-28, 28, -21, 0, S) + path("M-31 -24V-27.500H31V-24z", S, width=.6)
    for x in (-15, 0, 15):
        out += path(f"M{x - 5.500} -3V-13C{x - 5.500} -21.500 {x + 5.500} -21.500 {x + 5.500} -13V-3z", V, width=.65) + group(bell(G), x, -9.500, .8)
    out += "".join(path(f"M{x - 2.500} -27.500V-32H{x + 2.500}V-27.500zM{x - 1.700} -32L{x} -43L{x + 1.700} -32z", S, width=.5) + circle(x, -43, 1, S) for x in (-27, 27))
    return out + path("M-3.500 -27.500V-30H3.500V-27.500zM-1.200 -30V-39H-5.500V-41.200H-1.200V-46H1.200V-41.200H5.500V-39H1.200V-30z", S, width=.5)


T["130135"] = lambda: arms("w", V, 3, "TELÕES - AMARANTE", *pair(bunch(G, S), 19, 18, 27), (belfry_of_three(), 50, 52, 46), (cog(G, 12, 12), 50, 98, 28))


def tall_tower():
    """White stone with a broad top, two slits and a low gate. 36 wide, 82 high."""
    out = path("M-15 0L-13 -68H13L15 0z", S, width=.7) + courses(-12.500, 12.500, -66, 0, S) + path("M-17 -72V-81H-12.500V-78H-9V-81H-4.500V-78H-2V-81H2V-78H4.500V-81H9V-78H12.500V-81H17V-72L13 -67H-13z", S, width=.65)
    out += path("M-14 -40H-9V-33H-14.500zM14 -40H9V-33H14.500z", S, width=.45)
    return out + path("M-8 -48V-57H-6V-48zM5 -30V-39H7V-30z", K, width=.3) + path("M-4.500 0V-9C-4.500 -15 4.500 -15 4.500 -9V0z", K, width=.5)


T["130136"] = lambda: arms("y", R, 3, "TRAVANCA - AMARANTE", (tall_tower(), 50, 47, 74), *pair(stone_wheel(S, R), 16, 54, 25), (bunch(G, S), 50, 101, 28), folds="looped")
T["130147"] = lambda: arms("Q wb", B, 4, "VILA MEÃ", (heraldic_lion(G, R), 50, 47, 80), *(bar(y, 6, S, 2.200, 3) for y in (90, 102, 114)), folds="looped")


def rope_basket():
    """A basket of rope with one high handle. 34 wide, 50 high."""
    out = "".join(path(f"M{-10 + i} -18C{-14 + i * 1.2} -40 {14 - i * 1.2} -40 {10 - i} -18", line=c, width=w) for i in (0,) for c, w in ((K, 5), (G, 3.600)))
    out += path("".join(f"M{-11.500 + i * 0} {-19 - i * 2.200}l3 -2" for i in range(5)) + "".join(f"M{8.500} {-19 - i * 2.200}l3 -2" for i in range(5)) + "M-7 -31l3 -2.500M-3 -34l3 -1.500M2 -35l3 .5M6 -33l3 1.500", width=.5)
    out += path("M-15 -18H15C14 -10 12 -4 10 2H-10C-12 -4 -14 -10 -15 -18z", G, width=.7)
    marks = "".join(f"M{x} -16C{x + 5} -10 {x + 1} -5 {x + 5} 1M{x + 5} -16C{x} -10 {x + 4} -5 {x} 1" for x in (-13, -7.500, -2, 3.500, 8))
    return out + path(marks, width=.6) + path("M-16.500 -20H16.500V-16H-16.500zM-11.500 1H11.500V5H-11.500z", G, width=.6) + path("".join(f"M{x} -20l3 4" for x in range(-16, 15, 4)) + "".join(f"M{x} 1l3 4" for x in range(-11, 9, 4)), width=.5)


def olive_orle(stem=S, leaf=G, fruit=G):
    side = branch([(-6, 48), (20, 36), (31, 14), (31, -12), (22, -36), (16, -46)], leaf, fruit, stem, "olive", long=12, step=6)
    return side + M(side)


T["130204"] = lambda: arms("y", K, 3, "FRENDE - BAIÃO", (olive_orle(), 50, 57, 94), (rope_basket(), 50, 59, 50), folds="looped")


def walking_stick():
    """Blue, bound with gold; its crook is below. 16 wide, 74 high."""
    pts = [(0, -37), (0, -10), (0, 16), (-1, 26), (-6, 32), (-13, 31), (-15, 24)]
    out = tube(pts, [4.200] * 6 + [4.500], B, .6)[0]
    return out + path("M-2.300 -30l4.600 -2M-2.300 -20l4.600 -2M-2.300 -10l4.600 -2M-2.300 0l4.600 -2M-2.300 10l4.600 -2M-3 22l4.500 1.500M-8.500 34l-.5 -4.500M-13.500 27.500l-4 1", line=G, width=1)


T["130205"] = lambda: arms("b", G, 3, "GESTAÇÔ", (turned(branch([(0, 16), (0, 2), (0, -12), (0, -24)], V, "", V, "laurel", long=11, step=4.500), 45), 62, 28, None, 40), (turned(branch([(0, 16), (0, 2), (0, -12), (0, -24)], V, "", V, "laurel", long=11, step=4.500), -45), 38, 28, None, 40), (turned(walking_stick(), -68), 50, 62, None, 78), (M(turned(walking_stick(), -68)), 50, 62, None, 78), (bunch(S, V), 50, 96, 34), folds="looped")
T["130206"] = lambda: arms("y", B, 3, "GOVE", *[(cob(G, G), x, y, 19) for y, xs in ((14, (10, 30, 50, 70, 90)), (39, (2, 20, 80, 98)), (64, (10, 30, 50, 70, 90))) for x in xs], (d.crescent(S), 50, 39, 27), tide(80, [S, B, S, B], 3.200, 2), folds="looped")


def cricket():
    """A black cricket from above, its feelers high. 40 wide, 76 high."""
    out = path("M-2 -20C-5 -34 -12 -42 -18 -46M2 -20C5 -34 12 -42 18 -46", line=K, width=1.200)
    for s in (-1, 1):
        for pts in ([(s * 5, -12), (s * 12, -16), (s * 17, -24), (s * 18, -28)], [(s * 5, -4), (s * 13, -4), (s * 17, 3), (s * 20, 5)], [(s * 5, 2), (s * 15, -8), (s * 13, 10), (s * 17, 24)]):
            out += tube(pts, [2.600, 2.600, 1.600, 1], K, .3)[0]
    out += path("M-4 14L-6 27M4 14L6 27", line=K, width=1.300)
    out += piece(K, [(-6, -10), (-7, 2), (-5, 14), (0, 21)], [(0, 21), (5, 14), (7, 2), (6, -10)], [(6, -10), (-6, -10)], width=.4) + piece(K, [(-6, -19), (-7, -14), (-6, -9), (0, -8), (6, -9), (7, -14), (6, -19)], [(6, -19), (0, -21), (-6, -19)], width=.4) + piece(K, [(-5, -20), (-4, -26), (0, -28), (4, -26), (5, -20)], [(5, -20), (-5, -20)], width=.4)
    return out + path("M-6 -19.500C-2 -21 2 -21 6 -19.500M-6.500 -9.500C-2 -8 2 -8 6.500 -9.500M0 -8V20M-3 -7C-4 2 -3 10 -1 17M3 -7C4 2 3 10 1 17M-4 -15H4", line=S, width=.7) + circle(-2.500, -23.500, .8, S) + circle(2.500, -23.500, .8, S)


def flax(n=5):
    """A stem of flax with thin leaves and blue flowers, bent like half an orle; it grows from the foot. 34 wide, 96 high."""
    line = figures.soft([(-6, 48), (12, 42), (26, 26), (30, 6), (26, -16), (22, -34)], 6)
    d_ = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line)
    out = path(d_, line=K, width=2.200) + path(d_, line=V, width=1.500)
    for i in range(5, len(line) - 1, 2):
        (x, y), (x2, y2) = line[i], line[i + 1]
        a = math.degrees(math.atan2(y2 - y, x2 - x))
        out += d.leaf(x, y, a + (38 if i % 4 == 1 else -38), 11, 1.700, V, .4)
    for x, y in ((22, -40), (31, -26), (20, -20), (34, -6), (22, 4), (32, 14)):
        out += path(f"M{x} {y}L{x * .92:.1f} {y + 9}", line=V, width=1.100) + "".join(f'<g transform="translate({x} {y}) rotate({a})">' + path("M0 0C-4 -2 -4 -7 0 -7.500C4 -7 4 -2 0 0z", B, width=.4) + path("M0 -1V-5", line=G, width=.7) + "</g>" for a in range(0, 360, 72)) + circle(x, y, 1.300, G)
    return out


T["130207"] = lambda: arms("b", S, 3, "GRILO", (flax(), 71, 54, 96), (M(flax()), 29, 54, 96), (cricket(), 50, 47, 74), (bow(R), 50, 100, 12), folds="looped")


def head_of_lion(fill=B):
    """Torn off at the neck, it looks to the left. 28 wide, 34 high."""
    out = piece(fill, [(-6, -14), (2, -17), (10, -13), (14, -4), (13, 6), (15, 16)], [(15, 16), (10, 12), (7, 17)], [(7, 17), (3, 11), (-1, 15)], [(-1, 15), (-3, 8), (-7, 10)], [(-7, 10), (-5, 4), (-9, 5)], [(-9, 5), (-14, 3), (-13, 0), (-9, 0)], [(-9, 0), (-14, -2), (-14, -6), (-9, -9), (-6, -14)], width=.7)
    return out + strokes([(-2, -12), (3, -7), (2, 0), (4, 7)], [(4, -13), (9, -6), (8, 3), (10, 9)], [(-4, -2), (-1, 3), (-3, 7)], [(-13, 0), (-8, .5)], line=ink(fill), width=.6) + circle(-7.500, -6, 1, ink(fill)) + path("M-3 -13L-3 -18L2 -15z", fill, width=.5) + path("M-9 5C-11 7 -10 9 -8 9", line=R, width=1.500)


def hoe_blade(fill=K):
    return path("M-10 14L-8 -3H8L10 14z", fill, S if fill == K else K, .5) + f'<circle cx="0" cy="-7" r="4.500" fill="none" stroke="{fill}" stroke-width="3"/>' + path("M0 -3V7", line=S if fill == K else K, width=.8)


def wayside_cross(fill=R, light=S):
    """A cross on three steps. 38 wide, 52 high."""
    out = path("M-2 -10V-36H-12V-41H-2V-52H2V-41H12V-36H2V-10z", fill, width=.7) + path("M-6 -10V-14H6V-10zM-13 -5V-10H13V-5zM-19 0V-5H19V0z", fill, width=.6)
    return out + path("M-12 -9H12M-18 -4H18M-5 -13H5", line=light, width=.6)


T["130208"] = lambda: arms("r", G, 3, "LOIVOS DO MONTE", (head_of_lion(), 19, 22, 33), (hoe_blade(), 82, 22, 30), (wayside_cross(), 50, 49, 50), tide(83, [B, S, B, S, B], 2.600, 3))


def tongs(fill=R):
    """The tongs of a smith, open below. 32 wide, 56 high."""
    out = ""
    for s in (1, -1):
        pts = [(s * 14, 26), (s * 6, 8), (s * -1, -8), (s * -7, -19), (s * -13, -20), (s * -14, -26), (s * -8, -28)]
        out += tube(pts, [3, 3.200, 3.400, 3.200, 3, 2.700, 2], fill, .6)[0] + circle(s * 14, 26, 2.600, fill) + f'<circle cx="{s * 14}" cy="26" r="2.600" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + circle(0, -5, 1.300, fill) + f'<circle cx="0" cy="-5" r="1.300" fill="none" stroke="{K}" stroke-width=".4"/>'


T["130215"] = lambda: arms("Q ry", S, 4, "SANTA MARINHA DO ZÊZERE", (bunch(P, V), 18, 23, 31), (tongs(), 50, 44, 56), (cob(G, V), 82, 23, 31), tide(78, [B, S, B, S, B, S], 2.600, 3))
T["130306"] = lambda: arms("r", G, 3, "IDÃES", (bee(K, S), 21, 20, 29), (bunch(P, V), 78, 20, 31), (cog(R, 12, 12), 50, 53, 36), (bunch(P, V), 25, 87, 29), (bee(K, S), 76, 85, 29), folds="looped")


def laced_boot(fill=P):
    """A short boot with laces. 30 wide, 28 high."""
    out = piece(fill, [(2, -14), (14, -14)], [(14, -14), (13, -4), (14, 8)], [(14, 8), (-14, 8)], [(-14, 8), (-14, 2), (-8, -1), (-2, -3)], [(-2, -3), (1, -7), (2, -14)], width=.65)
    return out + path("M-15 8H14V11H-15zM6 11V13.500H14V11z", fill, width=.55) + path("M3.500 -12L7 -11M3 -8.500L6.500 -7.500M1.500 -5L5 -4M-1.500 -2.500L2 -1M-14 5H14M8 -14C7 -6 9 0 13 2", line=S, width=.8)


def red_gladius():
    return path("M-4 14L-4 -28L0 -37L4 -28V14z", R, width=.6) + path("M0 13V-30", width=.4) + path("M-7 14H7V18H-7z", K, S, .4) + path("M-2 18H2V26H-2z", K, S, .4) + circle(0, 28, 3, K)


T["130313"] = lambda: arms("p", G, 3, "PENACOVA - FELGUEIRAS", (laced_boot(), 50, 19, None, 31), *pair(red_gladius(), 15, 52, 48), mound(71, 104))


def honeycomb():
    """Black lines of cells over the whole field."""
    r, line = 9, ""
    for i in range(-1, 8):
        for j in range(-1, 10):
            x, y = i * r * 1.732 * 1 + (j % 2) * r * .866, j * r * 1.500
            line += f"M{x:.1f} {y:.1f}l{r * .866:.1f} {-r / 2}l{r * .866:.1f} {r / 2}v{r}" if x < 103 and y < 120 else ""
    return path(line, line=K, width=.7)


def pine_of_pinheiro():
    """A green pine with bunches of needles, black cones and roots. 78 wide, 104 high."""
    out = "".join(tube([(0, -3), (s * a, 2), (s * b, c)], [4.500, 3, .8], V, .5)[0] for s in (-1, 1) for a, b, c in ((9, 19, 1), (7, 12, 6))) + tube([(0, 2), (0, -40), (0, -90)], [8, 6, 2], V, .6)[0]
    tuft = lambda x, y, a, k=1: f'<g transform="translate({x} {y}) rotate({a}) scale({k})">' + "".join(turned(path("M-1.200 1C-2.500 -6 -1 -13 1.500 -16C1.500 -11 2 -5 1.200 1z", V, width=.45), b) for b in (-55, 55, -32, 32, -10, 12)) + "</g>"
    for y, reach in ((-32, 34), (-52, 28), (-72, 17)):
        for s in (-1, 1):
            out += tube([(0, y + 6), (s * reach * .5, y + 4), (s * reach, y - 3)], [4, 3.200, 2], V, .5)[0]
            out += "".join(tuft(s * reach * u, y + 3 - 5 * u, s * a, .85) for u, a in ((.45, -8), (.7, 40), (.75, -10), (1, 60), (1, 12)))
    out += "".join(tuft(0, -88, a) for a in (-28, 28, 0))
    return out + "".join(f'<g transform="translate({x} {y}) rotate({x}) scale({11 / 5.6:.2f})">{cone(K)}</g>' for x, y in ((-27, -29), (-12, -24), (13, -24), (28, -29), (-20, -48), (20, -48), (-9, -45), (9, -67), (-10, -68)))


T["130314"] = lambda: arms("g", G, 3, "PINHEIRO - FELGUEIRAS", honeycomb(), (pine_of_pinheiro(), 50, 55, 104))


def church_of_pombeiro():
    """Black with white joints: a gable with a round window between two towers with spires. 36 wide, 72 high."""
    out = path("M-9 0V-36L0 -42L9 -36V0z", K, S, .5)
    for s in (-1, 1):
        out += path(f"M{s * 17} 0V-48H{s * 7}V0z", K, S, .5) + path(f"M{s * 17.500} -48L{s * 12} -71L{s * 6.500} -48z", K, S, .5)
        out += path("".join(f"M{s * 17} {y}H{s * 7}" for y in range(-44, 0, 4)) + "".join(f"M{s * (10 + i % 2 * 4)} {y}V{y + 4}" for i, y in enumerate(range(-48, 0, 4))) + f"M{s * 15.500} -56H{s * 8.500}M{s * 14} -63H{s * 10}", line=S, width=.45)
        out += path(f"M{s * 13.500} -40V-45H{s * 10.500}V-40z", S, width=.3) + circle(s * 12, -72, 1, K)
    out += path("M-7 -32H7M-7 -13H7M-7 -36.500H7", line=S, width=.5) + circle(0, -24, 5.500, S) + circle(0, -24, 4, K) + path("M0 -28V-20M-4 -24H4M-2.800 -26.800L2.800 -21.200M2.800 -26.800L-2.800 -21.200", line=S, width=.6)
    return out + path("M-5 0V-6C-5 -12 5 -12 5 -6V0z", S, width=.4) + path("M-3 0V-5.500C-3 -9 3 -9 3 -5.500V0z", S, width=.5) + path("M-.8 -41V-45H-3V-46.700H-.8V-49.500H.8V-46.700H3V-45H.8V-41z", K, S, .3)


def riding_boot(fill=R, light=S):
    """A high boot with a turned top and a heel, its toe to the left. 34 wide, 46 high."""
    out = piece(fill, [(-3, -20), (4, -22), (13, -20)], [(13, -20), (9, -8), (11, 4), (13, 14)], [(13, 14), (12, 22), (6, 22)], [(6, 22), (4, 18), (-6, 20), (-18, 22)], [(-18, 22), (-19, 17), (-12, 12), (-4, 6)], [(-4, 6), (0, -6), (-3, -20)], width=.7)
    return out + path("M-5 -23C1 -21 8 -22 15 -23L13.500 -16C8 -15 1 -14 -3 -16z", fill, width=.6) + strokes([(-17, 19), (-6, 17), (5, 15), (12, 16)], [(-3, 7), (3, 10), (10, 8)], line=light, width=.8)


T["130315"] = lambda: arms("p", G, 3, "POMBEIRO DE RIBAVIZELA", (church_of_pombeiro(), 50, 45, 76), *pair(bunch(P, V), 17, 50, 34), (riding_boot(), 50, 99, 27))
T["130317"] = lambda: arms("g", S, 3, "REFONTOURA - FELGUEIRAS", *pair(bunch(P, V), 20, 24, 33), (cob(R, V), 50, 24, 37), bar(57, 19, B, 2.800, 4), (turned(lizard(V), 0), 50, 94, None, 58))
T["130318"] = lambda: arms("b", S, 3, "REGILDE", *pair(bunch(P, V), 25, 21, 34), (riding_boot(), 50, 61, 44), tide(92, [B, S, B, S], 3, 2), folds="looped")


def helmet():
    """A tournament helmet with a visor, seen half from the side. 34 wide, 46 high."""
    out = piece(S, [(-14, 12), (-12, 4), (-13, -2), (-15, -10), (-12, -20), (-2, -24), (8, -20), (12, -10), (9, 0), (10, 8), (16, 14)], [(16, 14), (13, 20), (2, 22), (-8, 21), (-16, 19), (-14, 12)], width=.7)
    out += path("M-15 -12C-9 -10 -3 -13 0 -17M-14.500 -9C-8 -7 0 -10 3 -15", line=K, width=1.100) + path("M-14 -14L-9 -16M-11 -5L-10 1M-7.500 -5.500L-6.500 1M-4 -6.500L-3 0", line=K, width=1.400)
    return out + strokes([(3, -21), (6, -10), (3, 2), (4, 10)], [(-13, 5), (-4, 8), (10, 7)], [(-14, 12), (-2, 16), (15, 14)], width=.6) + "".join(circle(x, y, .8, K) for x, y in ((-11, 15.500), (-5, 17.500), (2, 18.500), (9, 17.500)))


def joust_lance():
    """Gold, with a leaf of iron. 10 wide, 104 high."""
    return path("M-1.700 52V-36H1.700V52z", G, width=.6) + path("M0 -52C-5 -46 -5 -40 -1.700 -34H1.700C5 -40 5 -46 0 -52z", G, width=.6) + path("M0 -50V-35M-3 -30H3V-27H-3z", G, K, .5)


T["130324"] = lambda: arms("w", V, 3, "SENDIM - FELGUEIRAS", (turned(joust_lance(), 50), 50, 38, None, 82), (turned(joust_lance(), -50), 50, 38, None, 82), (helmet(), 50, 40, 42), tide(77, [S, B, S, B, S, B], 2.700, 3))


def lunel(fill=R):
    """Four crescents whose horns touch, like a flower with four petals. 46 wide."""
    from shapely.ops import unary_union
    at = ((0, -10), (10, 0), (0, 10), (-10, 0))
    outer, inner = unary_union([Point(p).buffer(13, 24) for p in at]), unary_union([Point(p[0] * .93, p[1] * .93).buffer(9, 24) for p in at] + [Point(0, 0).buffer(6)])
    ring_ = outer.difference(inner)
    cuts = unary_union([Polygon([(0, 0), (30 * math.cos(a - .035), 30 * math.sin(a - .035)), (30 * math.cos(a + .035), 30 * math.sin(a + .035))]) for a in (math.pi / 4 + i * math.pi / 2 for i in range(4))])
    return "".join(path("M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in g.exterior.coords[:-1]) + "z", fill, width=.7) for g in ring_.difference(cuts).geoms)


def leaf_spray():
    return branch([(0, 14), (0, 4), (0, -6)], V, "", V, "laurel", long=13, step=7)


T["130338"] = lambda: arms("Q ry", G, 4, "UNIÃO DAS FREGUESIAS DE UNHÃO E LORDELO", (lunel(), 50, 56, 45), *[(turned(leaf_spray(), a), x, y, None, 26) for x, y, a in ((21, 24, -45), (79, 24, 45), (22, 88, -135), (78, 88, 135))])


def damask():
    """White scrolls and leaves on a blue band across the shield."""
    out = rect(-2, 35, 104, 36, B, .8)
    main = figures.soft([(0, 0), (7, -9), (16, -11), (21, -5), (17, 1), (11, -1), (13, -6)], 5)
    line = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in main)
    for x in (0, 25, 50, 75, 100):
        for m in (-1, 1):
            for s, y in ((1, 71), (-1, 35)):
                out += f'<g transform="translate({x} {y}) scale({m * .62} {s})">' + path(line, line=S, width=1) + "".join(d.leaf(a, b, c, long, 2, S, .2) for a, b, c, long in ((4, -6, -120, 7), (10, -10, -80, 6), (18, -10, -40, 6), (21, -4, 20, 5), (6, -7, 20, 5))) + "</g>"
        out += circle(x, 53, 1.200, S)
    return out + path("M-2 53H102", line=S, width=.5)


T["130339"] = lambda: arms("b", G, 4, "UNIÃO DAS FREGUESIAS DE\n=VILA COVA DA LIXA E BORBA DE GODIM", damask(), (bee(R, K, K), 22, 18, 29), (star(5, R, 14), 79, 19, 29), (bunch(P, V), 50, 95, 31))


def bean_plant():
    """A bean that climbs, with red pods and flowers. 34 wide, 82 high."""
    line = figures.soft([(-4, 40), (4, 26), (-3, 12), (4, -2), (-2, -16), (3, -30), (-3, -40)], 5)
    d_ = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in line)
    out = path("M-4 38L-14 44M-4 38L-7 47M-4 38L4 46M-4 38L10 41", line=V, width=1.400) + path(d_, line=K, width=2.400) + path(d_, line=V, width=1.600)
    for x, y, a in ((-3, -38, -150), (2, -32, -20), (-2, -18, 175), (4, -4, -10), (3, 26, 20)):
        out += f'<g transform="translate({x} {y}) rotate({a})">' + path("M0 0C4 -7 11 -6 14 0C11 6 4 7 0 0z", V, width=.5) + path("M1 0H12", width=.4) + "</g>"
    for x, y, a in ((-9, -6, 12), (-13, 4, 18), (10, 6, -14), (14, 16, -18), (-8, 18, 8)):
        out += path(f"M{x} {y - 9}L{x * .2:.1f} {y - 13}", line=V, width=.9) + f'<g transform="translate({x} {y}) rotate({a})">' + piece(R, [(0, -9), (3.500, -5), (2.500, 0), (3.500, 5), (0, 11)], [(0, 11), (-3, 5), (-2.500, 0), (-3, -5), (0, -9)], width=.55) + circle(0, -4, .8, S) + circle(0, 0, .8, S) + circle(0, 4, .8, S) + "</g>"
    return out + "".join(circle(x, y, 2.300, R) + f'<circle cx="{x}" cy="{y}" r="2.300" fill="none" stroke="{K}" stroke-width=".45"/>' + circle(x, y, .7, S) for x, y in ((9, -26), (-9, -28), (8, -16), (-6, -44)))


T["130504"] = lambda: arms("p", G, 3, "CAÍDE DE REI", (figures.open_crown().replace(f'fill="{G}"', f'fill="{P}"'), 50, 21, None, 46), *pair(bean_plant(), 17, 62, 80), (d.crescent(V), 50, 60, 38), folds="looped")


def vine_with_four():
    """A white vine whose two boughs carry two gold bunches each. 90 wide, 44 high."""
    out = "".join(tube([(0, 0), (s * 6, 3), (s * a, b)], [4, 2.600, .8], S, .5)[0] for s in (-1, 1) for a, b in ((14, 2), (9, 7))) + tube([(0, 3), (-1, -6), (0, -14)], [7, 6, 7], S, .6)[0]
    for s in (-1, 1):
        out += tube([(0, -12), (s * 10, -18), (s * 22, -24), (s * 36, -24)], [5, 4, 3, 2], S, .55)[0]
        out += "".join(f'<g transform="translate({s * x} {y}) rotate({a}) scale(1.05)">{vine_leaf(S)}</g>' for x, y, a in ((12, -23, -10), (25, -28, 5), (37, -27, 30), (43, -20, 60)))
        out += "".join(group(bunch(G, S), s * x, y, k) for x, y, k in ((19, -9, .62), (35, -13, .62)))
    return out


T["130527"] = lambda: arms("w", R, 3, "UNIÃO DAS FREGUESIAS DE CERNADELO\n=E LOUSADA (SÃO MIGUEL E SANTA MARGARIDA)", (sun(G, 16, False), 50, 19, 34), (vine_with_four(), 50, 58, None, 86), (turned(ear(G, stalk=20, n=7), -24) + turned(ear(G, stalk=20, n=7), 24) + group(cob(G, S), 0, -14), 50, 95, 34))


def flaming_almond():
    """A gold almond with flames all around. 70 wide, 92 high."""
    n, pts = 26, []
    for i in range(n * 2):
        a = math.tau * i / (n * 2)
        k, twist = (1, 0) if i % 2 == 0 else ((1.420, .05) if i % 4 == 1 else (1.280, -.05))
        pts.append((25 * k * math.sin(a + twist), -35 * (1 + (k - 1) * .8) * math.cos(a + twist)))
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "z", G, width=.6)


def maize_plant():
    """A green stalk with three red cobs and long leaves. 22 wide, 54 high."""
    out = path("M-4 27C-1 14 0 0 3 -20", line=K, width=2.200) + path("M-4 27C-1 14 0 0 3 -20", line=V, width=1.500)
    for x, y, a in ((-2, 16, -60), (-1, 12, 50), (0, 2, -55), (1, -3, 50), (2, -10, -50), (2, -14, 45)):
        out += turned(path("M0 0C-2.500 -5 -1.500 -11 2 -15C1 -10 3 -5 0 0z", V, width=.45), a, x, y)
    out += "".join(turned(path("M0 0L0 -8", line=G, width=.9), a, 3, -19) for a in (-40, -15, 10, 35))
    return out + "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.42)">{cob(R, V)}</g>' for x, y, a in ((-7, 8, -30), (6, 2, 30), (-4, -9, -25)))


T["130510"] = lambda: arms("y", K, 3, "LODARES - LOUSADA", *(bar(y + 3.250, 6.500, B, 2, 4) for y in range(5, 118, 14)), *(path(ripple(y, 2, 4), line=S, width=1.100) + path(ripple(y + 6.500, 2, 4), line=S, width=1.100) for y in range(5, 118, 14)), (flaming_almond(), 50, 54, 92), (path("M-17 -4C-6 -8 6 -8 17 -4V4C6 8 -6 8 -17 4z", R, width=.6) + path("M-17 -1C-6 -4 6 -4 17 -1", width=.4) + "".join(circle(x, 3.500 - abs(x) * .1, 1.100, S) for x in (-12, -6, 0, 6, 12)), 50, 33, None, 30), *pair(M(maize_plant()), 38, 63, 41))


def distaff(wool=G, wood=R):
    """A distaff with thread wound around its head. 16 wide, 74 high."""
    out = path("M-1.700 37V-34L0 -38L1.700 -34V37z", wood, width=.5) + "".join(path(f"M-2.300 {y}H2.300V{y + 2.200}H-2.300z", wood, width=.4) for y in (-2, 8, 18, 28))
    out += piece(wool, [(-2, -33), (-7, -28), (-8, -20), (-6, -12), (-2, -8)], [(-2, -8), (2, -8)], [(2, -8), (6, -12), (8, -20), (7, -28), (2, -33)], [(2, -33), (-2, -33)], width=.6)
    return out + "".join(strokes([(-w, y), (0, y + 2.500), (w, y - .5)], width=.5) for y, w in ((-30, 5), (-27, 6.500), (-24, 7.300), (-21, 7.700), (-18, 7.400), (-15, 6.500), (-12, 5)))


def round_vine():
    """A vine whose two boughs make a ring, with six bunches. 60 wide, 70 high."""
    out = tube([(0, 35), (0, 28), (-1, 22)], [3.500, 3, 2.500], V, .5)[0]
    one = vine([(0, 24), (-15, 14), (-17, -4), (-11, -18), (2, -25)], P, V, V, bunches=(.18, .5, .82), size=.85, step=9, high=17)
    return out + one + M(one)


T["130513"] = lambda: arms("b", S, 3, "MEINEDO", (lis(B), 50, 16, 24), *pair(distaff(), 15, 43, 66), (round_vine(), 50, 53, 52), (stone_bridge([(0, 25, 14)], 20, 9), 50, 95, None, 104), tide(97, [B, S, B, S], 2, 3))


def cow():
    return beast(S, "cow", K, K)


def bridge_on_pillars():
    """Four pillars of white stone that carry a beam. 104 wide, 46 high."""
    out = ""
    for x in (-41, -14, 14, 41):
        out += path(f"M{x - 3} 0V-34H{x + 3}V0zM{x - 6} -30V-34H{x + 6}V-30L{x + 3} -27H{x - 3}z", S, width=.6) + path("".join(f"M{x - 3} {y}H{x + 3}M{x + (1 if y % 8 else -1)} {y}V{y + 4}" for y in range(-26, 0, 4)), width=.4)
    out += path("M-52 -34V-41H52V-34z", S, width=.7) + path("M-52 -37.500H52" + "".join(f"M{x} -41V-37.500M{x + 4} -37.500V-34" for x in range(-48, 52, 8)), width=.4)
    return out + "".join(path(f"M{x - 3.500} -41V-45L{x} -47L{x + 3.500} -45V-41z", S, width=.5) for x in (-41, -14, 14, 41))


T["130515"] = lambda: arms("y", B, 3, "NEVOGILDE - LOUSADA", *pair(bunch(G, S), 19, 18, 28), (cow(), 50, 46, 34), (bridge_on_pillars(), 50, 95, None, 104))
T["130532"] = lambda: arms("Q gy", G, 4, "UNIÃO DAS FREGUESIAS DE\n=SILVARES, PIAS, NOGUEIRA E ALVARENGA", (bunch(P, V), 23, 21, 34), (cog(R, 12, 12), 77, 20, 33), (path("M-20 -10H20L23 12H-23z", R, width=.7) + open_book(S, S), 50, 58, 27), tide(80, [B, S, B, S, B, S, B], 2.600, 3))
T["130525"] = lambda: arms("y", V, 3, "TORNO", (turned(palm(S, 60, 17, 9), 62), 50, 20, None, 58), (turned(key(G), -62), 50, 20, None, 58), (stone_bridge([(-24, 18, 21), (24, 18, 21)], 34, 0, G, K), 50, 73, None, 104), tide(92, [S, B, S, B], 2.600, 3), folds="looped")


def red_book():
    """Bound in gold, red pages, a white cross of Malta on the one and white lines on the other. 48 wide, 28 high."""
    out = path("M-22 -10H22L24 13H-24z", G, width=.7)
    for s in (-1, 1):
        out += path(f"M0 -9C{s * 5} -13 {s * 14} -13 {s * 20} -11L{s * 21.500} 9C{s * 14} 6 {s * 5} 6 0 10z", R, G, 1)
    return out + group(cross_of_malta(S), -11, -2, .42) + path("".join(f"M4 {y}C8 {y - 2.700} 14 {y - 3} 18 {y - 1.800}" for y in (-6, -3, 0, 3, 6)), line=S, width=.9)


def oat():
    """A gold ear of oats: drops that hang from thin threads. 16 wide, 34 high."""
    out = path("M0 17V-14", line=G, width=1)
    for x, y in ((-5, -8), (5, -6), (-7, 0), (7, 2), (-4, 5), (4, 8), (0, -10)):
        out += path(f"M0 {y - 7}Q{x} {y - 8} {x} {y - 3}", line=G, width=.6) + piece(G, [(x, y - 3), (x - 1.900, y + 1), (x, y + 6)], [(x, y + 6), (x + 1.900, y + 1), (x, y - 3)], width=.4)
    return out


T["130618"] = lambda: arms("Q yb", B, 4, "CASTÊLO DA MAIA", (red_book(), 50, 23, 28), *(bar(y, 4.500, S, 1.900, 4) for y in (45, 54, 63)), *pair(oat(), 23, 84, 29), (cog(G, 12, 12), 50, 99, 26), folds="looped")


def orb():
    """The gold globe with a band and a cross. 26 wide, 38 high."""
    out = circle(0, 6, 12.500, G) + f'<circle cx="0" cy="6" r="12.500" fill="none" stroke="{K}" stroke-width=".7"/>' + path("M-12.400 4.500C-5 8 5 8 12.400 4.500V8C5 11.500 -5 11.500 -12.400 8zM-1.700 -6.500H1.700V6.500H-1.700z", G, width=.55)
    return out + path("M-3 -6.300V-8.500H3V-6.300zM-1.100 -8.500V-13H-5V-15.500H-1.100V-20H1.100V-15.500H5V-13H1.100V-8.500z", G, width=.55)


def fern(fill=V, edge=G):
    """A leaf of fern with a gold edge. 34 wide, 66 high."""
    out = path("M0 34V-30", line=edge, width=2.400) + path("M0 34V-30", line=fill, width=1.200)
    for i in range(11):
        y, w = 18 - i * 4.700, (6 + 10 * math.sin(math.pi * (i + 1.5) / 12.5))
        for s in (-1, 1):
            pts, n = [], max(3, int(w / 2.600))
            for k in range(n):
                u = k / n
                pts += [(s * w * u, y - w * .45 * u - 2.200 * (1 - u * .6)), (s * w * (u + .6 / n), y - w * .45 * u - .6)]
            low = [(s * w * (k / n), y - w * .45 * k / n + 1.900 * (1 - k / n * .6)) for k in range(n - 1, -1, -1)]
            out += path("M0 " + f"{y:.1f}L" + "L".join(f"{a:.1f} {b:.1f}" for a, b in [*pts, (s * w, y - w * .5), *low]) + "z", fill, edge, .8)
    return out


T["130603"] = lambda: arms("w", R, 3, "FOLGOSA - MAIA", (orb(), 50, 21, 36), (cog(S, 12, 12), 23, 53, 31), (hoe_blade(S), 77, 52, 30), (turned(fern(), 50), 63, 90, None, 56), (turned(fern(), -50), 37, 90, None, 56))
T["130608"] = lambda: arms("g", S, 3, "MILHEIRÓS - MAIA", *pair(cob(G, V), 26, 25, 43), (stone_bridge([(0, 27, 28)], 38), 50, 77, None, 104), tide(91, [B, S, B, S, B, S], 2.200, 4))


def holy_wood():
    """The gold cross with stones, on a foot of rock. 46 wide, 68 high."""
    out = path("M-3.500 -10V-38H-19V-46H-3.500V-60H3.500V-46H19V-38H3.500V-10z", G, width=.7) + "".join(circle(x, y, 2.300, G) + f'<circle cx="{x}" cy="{y}" r="2.300" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in ((-20.500, -38), (-20.500, -42), (-20.500, -46), (20.500, -38), (20.500, -42), (20.500, -46), (-3.500, -62), (0, -64), (3.500, -62)))
    out += "".join(path(f"M{x} {y - 2.200}L{x + 1.700} {y}L{x} {y + 2.200}L{x - 1.700} {y}z", c, width=.4) for x, y, c in ((-14, -42, R), (-7, -42, B), (0, -42, R), (7, -42, B), (14, -42, R), (0, -53, B), (0, -30, R), (0, -20, B)))
    out += path("M-13 3H13L10 -4L12 -8L8 -13L11 -20L4 -14H-4L-11 -20L-8 -13L-12 -8L-10 -4z", G, width=.7) + path("M-8 -11L-4 -6L-7 0M7 -11L4 -6L7 0M-10 -4H10", width=.5) + rect(-2.500, -10, 5, 5, R, .5)
    return out


T["130609"] = lambda: arms("Q yb", B, 4, "MOREIRA - MAIA", (holy_wood(), 50, 47, 74), *pair("".join(turned(ear(G, stalk=20, n=7), a) for a in (-24, 0, 24)), 17, 54, 38), *(bar(y, 5.500, S, 2.600, 2.500) for y in (90, 101, 112)))


def nut_tree(kind, seed):
    return leafy_tree(V, V, f'<g transform="scale({1.250 if kind else 1.400})">' + circle(0, 0, 1.200, G) + f'<circle r="1.200" fill="none" stroke="{K}" stroke-width=".35"/></g>', w=44, high=54, leaves=76, long=7.500, thick=4.500, kind="olive" if kind else "laurel", seed=seed)


T["130620"] = lambda: arms("g", S, 3, "NOGUEIRA E SILVA ESCURA", (f'<g transform="scale(1.3 1)">{closed_crown(B)}</g>'.replace(f'fill="{R}"', f'fill="{S}"'), 50, 20, 29), (nut_tree(1, 3), 26, 58, 52), (nut_tree(0, 5), 75, 58, 52), tide(90, [B, S, B, S, B, S], 2.200, 4))


def flower_of_flax():
    """One blue flower with five petals on a stem with two leaves. 30 wide, 44 high."""
    out = path("M0 22C1 14 0 6 0 -4", line=K, width=2.300) + path("M0 22C1 14 0 6 0 -4", line=B, width=1.500) + turned(path("M0 0C-3 -5 -3 -11 0 -17C3 -11 3 -5 0 0z", B, width=.5), -42, 0, 19) + turned(path("M0 0C-3 -5 -3 -11 0 -17C3 -11 3 -5 0 0z", B, width=.5), 42, 0, 19)
    for a in range(0, 360, 72):
        out += turned(path("M0 0C-7 -3 -7 -12 -3 -12.500C-1.500 -13.500 1.500 -13.500 3 -12.500C7 -12 7 -3 0 0z", B, width=.55) + path("M0 -2V-9M-1 -3L-3 -8M1 -3L3 -8", line=G, width=.6), a, 0, -8)
    return out + circle(0, -8, 2.500, G) + f'<circle cx="0" cy="-8" r="2.500" fill="none" stroke="{K}" stroke-width=".5"/>'


def rocks():
    """A steep black rock from the foot of the shield. """
    from shapely.geometry import box
    out = ""
    for pts in ([(4, 126), (8, 100), (14, 90), (18, 84), (26, 82), (30, 92), (28, 108), (30, 126)], [(70, 126), (72, 108), (69, 92), (76, 80), (84, 84), (88, 98), (96, 108), (98, 126)], [(24, 126), (27, 106), (24, 90), (30, 76), (38, 74), (44, 84), (42, 100), (45, 126)], [(56, 126), (58, 104), (55, 84), (62, 72), (70, 76), (74, 92), (72, 126)], [(38, 126), (41, 100), (38, 82), (43, 68), (50, 62), (57, 68), (61, 82), (58, 100), (62, 126)]):
        out += piece(K, *[[a, b] for a, b in zip(pts, pts[1:])], [pts[-1], pts[0]], width=.3) + path("M" + "L".join(f"{x} {y}" for x, y in pts[1:-1]), line=S, width=.8)
        x0 = (pts[3][0] + pts[4][0]) / 2
        out += path(f"M{x0} {pts[3][1] + 6}L{x0 - 2} {pts[3][1] + 16}L{x0 + 1} {pts[3][1] + 24}M{x0 + 5} {pts[3][1] + 12}L{x0 + 3} {pts[3][1] + 20}", line=S, width=.9)
    return out


T["130617"] = lambda: arms("b", S, 3, "PEDROUÇOS - MAIA", (cog(R, 12, 12), 50, 21, 34), *pair(flower_of_flax(), 21, 50, 38, False), rocks())


def link_chain(points, n, fill=S):
    """Links along a curve."""
    pts = figures.soft(points, 14)
    out, step = "", len(pts) / n
    for i in range(n):
        x, y = pts[int(i * step)]
        x2, y2 = pts[min(len(pts) - 1, int(i * step) + 1)]
        a = math.degrees(math.atan2(y2 - y, x2 - x))
        ring_ = f'<ellipse rx="3.200" ry="{1.900 if i % 2 == 0 else .7}" fill="none" stroke="{{}}" stroke-width="{{}}"/>'
        out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})">{ring_.format(K, 1.900)}{ring_.format(fill, 1.100)}</g>'
    return out


def shackled_keys():
    out = (turned(key(S), 45) + turned(key(G), -45))
    out = f'<g transform="translate(0 -14) scale(.95)">{out}</g>'
    side = link_chain([(0, -4), (3, 6), (10, 12), (18, 12), (25, 5), (28, -6), (36, -8), (42, 0)], 14)
    cuff = f'<ellipse cx="42" cy="7" rx="4.500" ry="6" fill="none" stroke="{K}" stroke-width="4.400"/><ellipse cx="42" cy="7" rx="4.500" ry="6" fill="none" stroke="{S}" stroke-width="3.200"/>'
    return out + side + M(side) + cuff + M(cuff)


T["130613"] = lambda: arms("w", B, 3, "S. PEDRO FINS - MAIA", (shackled_keys(), 50, 36, None, 88), mound(68, 98, S), path("M36 80C42 76 48 76 54 80M62 84C66 82 72 84 76 88M28 92C32 90 36 90 40 92M50 94C58 94 62 100 70 102", line=K, width=.9))
T["130616"] = lambda: arms("g", S, 3, "VILA NOVA DA TELHA", *[(roof_tile(), x, 17, 21) for x in (17, 39, 61, 83)], (pine_of_pinheiro().replace(f'fill="{K}"', f'fill="{G}"'), 50, 71, 82))


def boulder():
    """A round black rock. 36 wide, 26 high."""
    return piece(K, [(-18, 6), (-17, -4), (-10, -11), (0, -13), (10, -12), (17, -5), (18, 4)], [(18, 4), (13, 11), (2, 13), (-11, 12), (-18, 6)], width=.4) + strokes([(-13, -3), (-6, -8), (2, -9)], [(-4, 0), (4, -4), (12, -3)], [(-10, 7), (0, 6), (9, 8)], line=S, width=.8)


T["130733"] = lambda: arms("g", G, 3, "FREGUESIA DE AVESSADAS E ROSÉM", (turned(distaff(R, K), 62), 50, 24, None, 66), (turned(distaff(R, K), -62), 50, 24, None, 66), mound(76, 96), (boulder(), 50, 65, None, 36), tide(97, [S, B, S], 2.600, 2.5, 111), bar(110.500, 14, V, 2.600, 2.500), folds="looped")


def dragon_with_saltire():
    return M(figures.wyvern().replace(f'fill="{V}"', f'fill="{R}"'))


T["130704"] = lambda: arms("b", G, 3, "BANHO E CARVALHOSA", (M(dragon(R, R)), 55, 26, 46), (path("M-10 -8L-8 -10L0 -2L8 -10L10 -8L2 0L10 8L8 10L0 2L-8 10L-10 8L-2 0z", P, width=.5), 32, 33, 20), (bunch(P, V), 26, 68, 33), (cob(R, V), 74, 68, 34), tide(91, [B, S, B, S], 2.800, 3))


def goblet(fill=P, light=G):
    """A tall cup. 16 wide, 36 high."""
    out = piece(fill, [(-8, -18), (-8, -8), (-6, 0), (-1.500, 3)], [(-1.500, 3), (1.500, 3)], [(1.500, 3), (6, 0), (8, -8), (8, -18)], [(8, -18), (-8, -18)], width=.6)
    out += path("M-1.500 3V12C-2 14.500 -7 15 -8 18H8C7 15 2 14.500 1.500 12V3z", fill, width=.6) + circle(0, 7, 2.500, fill) + f'<circle cx="0" cy="7" r="2.500" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + path("M-7.500 -15.500H7.500M-7.800 -11H7.800M-6 -7L-4 -1M-2 -7V1M2 -7V1M6 -7L4 -1M-6.500 16.500H6.500M-2 7H2", line=light, width=.7)


def vine_of_two():
    """A foot of a vine with two boughs, leaves and purple bunches. 96 wide, 62 high."""
    out = tube([(0, 31), (0, 18), (0, 8)], [6, 4.500, 4], V, .6)[0]
    for s in (-1, 1):
        out += tube([(0, 14), (s * 12, 4), (s * 26, 2), (s * 38, -4), (s * 40, -16), (s * 34, -26)], [3.600, 3, 2.600, 2.200, 1.700, 1], V, .5)[0]
        out += path(f"M{s * 38} -18C{s * 46} -20 {s * 46} -30 {s * 40} -29C{s * 37} -28 {s * 39} -24 {s * 42} -26", line=V, width=1)
        out += "".join(f'<g transform="translate({s * x} {y}) rotate({s * a})">{vine_leaf(V)}</g>' for x, y, a in ((20, 3, -10), (18, 5, 170), (36, -14, -40), (35, -24, -10)))
        out += group(bunch(P, V), s * 39, 12, .8)
    return out


T["130412"] = lambda: arms("y", S, 3, "BAGUIM DO MONTE", (goblet(), 50, 19, 34), (vine_of_two(), 50, 51, None, 92), path("M-4 126V112C16 106 38 76 50 71C62 76 84 106 104 112V126z", K, width=.7), *[(circle(0, 0, 3, G) + f'<circle r="3" fill="none" stroke="{K}" stroke-width=".4"/>', 50 + (i - n / 2) * 7.600, 83 + n * 6.300, 6) for n in range(5) for i in range(n + 1)])


def cross_with_acorns():
    """A red cross with three acorns at each end. 44 wide."""
    nut = piece(G, [(-2, -3), (-1.900, -6), (0, -8.500)], [(0, -8.500), (1.900, -6), (2, -3)], [(2, -3), (-2, -3)], width=.45) + path("M-2.600 -3.600C-2.800 .5 2.800 .5 2.600 -3.600z", V, width=.45)
    out = "".join(f'<g transform="rotate({a})">{turned(nut, 0, 0, -13)}{turned(nut, -80, -4.500, -10.500)}{turned(nut, 80, 4.500, -10.500)}</g>' for a in (0, 90, 180, 270))
    return out + path("M-5 -14H5V-5H14V5H5V14H-5V5H-14V-5H-5z", R, width=.7)


T["130405"] = lambda: arms("g", S, 3, "LOMBA - GONDOMAR", (cross_with_acorns(), 50, 32, 41), mound(68, 88), tide(97, [S, B, S], 2.400, 3))


def portal(fill=K, light=S, broad=26, high=30):
    """Two black pillars with points and a beam between them."""
    out = path(f"M{-broad} {-high * .42}V{-high * .56}H{broad}V{-high * .42}z", fill, light, .4)
    for s in (-1, 1):
        x = s * broad
        out += path(f"M{x - 3.500} 0V{-high * .72}L{x - 1.500} {-high}H{x + 1.500}L{x + 3.500} {-high * .72}V0zM{x - 5} 0V-3H{x + 5}V0z", fill, light, .5) + path(f"M{x - 3.500} {-high * .3}H{x + 3.500}M{x - 3.500} {-high * .4}H{x + 3.500}M{x - 3.500} {-high * .72}H{x + 3.500}M{x} {-high * .7}V{-high * .42}M{x} {-high * .28}V-3", line=light, width=.5)
    return out


def broad_bean():
    """A plant of beans whose boughs rise at both sides, white pods and red flowers; roots below. 76 wide, 78 high."""
    out = "".join(tube([(0, 33), (s * a, 36), (s * b, c)], [4, 2.600, .8], V, .5)[0] for s in (-1, 1) for a, b, c in ((10, 22, 34), (7, 14, 40))) + tube([(0, 36), (0, 26), (0, 18)], [7, 5.500, 4.500], V, .6)[0]
    for s in (-1, 1):
        pts = [(0, 22), (s * 14, 17), (s * 26, 12), (s * 33, -2), (s * 33, -20), (s * 30, -38)]
        out += tube(pts, [3.600, 3, 2.600, 2.200, 1.700, 1], V, .5)[0]
        line = figures.soft(pts, 6)
        for i in range(6, len(line) - 1, 3):
            (x, y), (x2, y2) = line[i], line[i + 1]
            a = math.degrees(math.atan2(y2 - y, x2 - x))
            out += "".join(d.leaf(x, y, a + b, 9, 4.200, V, .45) for b in (-52, 52))
        for x, y, a in ((14, 24, 12), (26, 21, -8), (25, -2, 15), (26, -16, 10)):
            out += f'<g transform="translate({s * x} {y}) rotate({s * a})">' + path("M0 -7C3 -3 3 4 0 8C-2 4 -2 -3 0 -7z", S, width=.5) + "".join(circle(.3, b, .7, V) for b in (-2.500, .5, 3.500)) + "</g>"
        out += "".join(circle(s * x, y, 1.800, R) + f'<circle cx="{s * x}" cy="{y}" r="1.800" fill="none" stroke="{K}" stroke-width=".4"/>' for x, y in ((37, -14), (28, -28), (20, 8), (38, 2)))
    return out


T["130734"] = lambda: arms("Q by", G, 4, "BEM VIVER", (portal(broad=17, high=31), 50, 24, 33), (broad_bean(), 50, 46, 84), tide(91, [S, B, S, B, S, B], 2.300, 4), folds="looped")


def steam_engine():
    """A black engine with a high chimney, seen half from the front, its edges of gold. 92 wide, 50 high."""
    out = path("M-40 -6L42 -4V-9L-40 -12z", K, G, .6) + path("M-44 -6V-13H-28V-6zM-46 -8H-26V-12H-46z", K, G, .6)
    for x, r in ((-22, 5), (-9, 6), (5, 6), (19, 5.500), (32, 4.500)):
        out += circle(x, -5.500, r, K) + f'<circle cx="{x}" cy="-5.500" r="{r - .8}" fill="none" stroke="{G}" stroke-width=".9"/><circle cx="{x}" cy="-5.500" r="1.200" fill="{G}"/>' + path("".join(f"M{x} -5.500L{x + (r - 1) * math.cos(a):.1f} {-5.5 + (r - 1) * math.sin(a):.1f}" for a in [i * math.tau / 8 for i in range(8)]), line=G, width=.5)
    out += path("M-9 -5.500H19", line=G, width=1)
    out += path("M-34 -31L16 -27V-10L-34 -11z", K, G, .6) + path("M16 -34H42V-9H16z", K, G, .6) + path("M12 -34C22 -38 38 -38 45 -34V-32H12z", K, G, .6)
    out += "".join(path(f"M{x} -22V-29C{x} -31 {x + 6} -31 {x + 6} -29V-22z", G, width=.4) for x in (19, 27, 35)) + path("M-18 -29V-12M-4 -28V-11M10 -27.500V-10.500M18 -19H40V-11H18z", line=G, width=.7)
    out += circle(-34, -21, 10.500, K) + f'<circle cx="-34" cy="-21" r="10.300" fill="none" stroke="{G}" stroke-width=".8"/><circle cx="-34" cy="-21" r="6.500" fill="none" stroke="{G}" stroke-width=".7"/>' + path("M-37 -21H-31M-34 -24V-18", line=G, width=.8)
    out += path("M-31 -30L-30.500 -42H-34L-33 -46C-32 -49 -24 -49 -23 -46L-22 -42H-25.500L-25 -30z", K, G, .6) + path("M-10 -28V-34C-10 -39 -1 -39 -1 -34V-27.500zM3 -27V-34H9V-27z", G, width=.55)
    return out + circle(-42, -15.500, 2, G) + circle(-28, -14, 1.800, G) + circle(-41, -33, 2.200, G)


T["130705"] = lambda: arms("b", S, 3, "CONSTANCE", (stone_wheel(B, S), 17, 21, 30), (bunch(P, V), 50, 21, 30), (cog(R, 12, 12), 83, 21, 30), (steam_engine(), 50, 71, 48), folds="looped")


def lintel():
    """A blue milestone between two black columns that carry a beam. 58 wide, 54 high."""
    out = path("M-27 -54H27V-47H-27z", K, G, .6) + path("M-26 -50.500H26", line=G, width=.6)
    for s in (-1, 1):
        x = s * 22
        out += path(f"M{x - 3} -5V-42H{x + 3}V-5z", K, G, .5) + path(f"M{x - 5} -47H{x + 5}L{x + 3} -42H{x - 3}zM{x - 5} 0V-5H{x + 5}V0z", K, G, .5) + path(f"M{x - 5} -45H{x + 5}M{x - 5} -2.500H{x + 5}", line=G, width=.5)
    return out + path("M-5.500 0V-21H5.500V0z", B, width=.6) + path("M-7 -21V-25H7V-21zM-7 0V-3H7V0z", B, width=.6)


T["130736"] = lambda: arms("Q bw", S, 4, "FREGUESIA DO MARCO - MARCO DE CANAVESES", (antique_open_crown(B), 50, 15, None, 36), (lintel(), 50, 57, 52), tide(86, [B, S, B, S, B], 2.400, 4))


def grill():
    """The green grill of Saint Lawrence, its handle to the right. 62 wide, 28 high."""
    out = "".join(path(f"M-28 {y - 1.300}H26V{y + 1.300}H-28z", V, width=.5) for y in (-11, -5.500, 0, 5.500, 11)) + "".join(path(f"M{x - 1.500} -14V14H{x + 1.500}V-14z", V, width=.5) for x in (-25, -12.500, 0, 12.500, 24))
    return out + path("M25.500 -1.300H31V1.300H25.500z", V, width=.5) + "".join(f'<circle cx="33.500" cy="0" r="3" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((K, 2.600), (V, 1.600)))


T["130739"] = lambda: arms("Q gw", S, 4, "SANDE E SÃO LOURENÇO DO DOURO", (mitre(P, G), 50, 21, 31), (grill(), 50, 56, None, 66), tide(84, [B, S, B, S], 3.200, 3))


def granary():
    """A granary for maize: white stone with black slits, a gold roof, on four feet. 46 wide, 30 high."""
    out = "".join(path(f"M{x - 2} 0V-6H{x + 2}V0z", S, width=.5) for x in (-16, -1, 14)) + path("M-20 -6V-9H20V-6zM-19 -9V-23H19V-9z", S, width=.6)
    out += path("".join(f"M{x} -10.500V-21.500" for x in range(-15, 16, 3)), line=K, width=1.300) + path("M-19 -9V-23H-17V-9zM19 -9V-23H17V-9z", S, width=.5)
    out += path("M-20 -23L-17 -29H17L20 -23C18 -22 17 -22 15 -23C13 -22 12 -22 10 -23C8 -22 7 -22 5 -23C3 -22 2 -22 0 -23C-2 -22 -3 -22 -5 -23C-7 -22 -8 -22 -10 -23C-12 -22 -13 -22 -15 -23C-17 -22 -18 -22 -20 -23z", G, width=.6) + path("".join(f"M{x} -23L{x * .85:.1f} -29" for x in range(-15, 16, 5)), width=.5)
    return out + "".join(path(f"M{x - 2} -22V-31H{x + 2}V-22z", S, width=.5) for x in (-20.500, 20.500))


T["130735"] = lambda: arms("w", R, 3, "SANTO ISIDORO E LIVRAÇÃO", (mitre(G, B), 50, 20, 31), bar(53, 25, S, 2.400, 4), *(bar(y, 4.800, B, 2.400, 4) for y in (48.500, 57.500)), (granary(), 50, 88, 32))


def three_cobs_tied():
    return "".join(turned(group(cob(G, G, stalk=12), 0, -12), a) for a in (-32, 32, 0)) + group(bow(R), 0, 12, .8)


T["130722"] = lambda: arms("Q wg", V, 4, "SOALHÃES", (mitre(S, R), 50, 29, 38), *pair(three_cobs_tied(), 27, 74, 40))


def shuttle():
    """The white shuttle of a weaver with gold thread. 62 wide, 12 high."""
    out = path("M-32 0L-25 -5.500H25L32 0L25 5.500H-25z", S, width=.65) + path("M-15 -3H17V3H-15z", G, width=.5) + path("".join(f"M{x} -3L{x - 2} 3" for x in range(-12, 18, 3)), width=.5)
    return out + path("M-25 -5.500V5.500M25 -5.500V5.500M-22 -3H-16V3H-22z", width=.5) + path("M8 3C14 8 20 -2 12 -7", line=K, width=1.700) + path("M8 3C14 8 20 -2 12 -7", line=G, width=1.100)


def fountain_of_sobretamega():
    """A gold fountain with two bowls; white water falls from the top. 62 wide, 58 high."""
    out = path("M-13 0V-4H13V0zM-9 -4V-7H9V-4zM-4 -7V-14H4V-7z", G, width=.6) + path("M-29 -20H29C24 -15 12 -13 6 -12.500H-6C-12 -13 -24 -15 -29 -20z", G, width=.65) + path("M-3 -20V-31H3V-20zM-5 -23H5V-25H-5z", G, width=.55) + path("M-11 -36H11C9 -32 5 -31 0 -31C-5 -31 -9 -32 -11 -36z", G, width=.6)
    for s in (-1, 1):
        for a, top, low in ((8, 14, -40), (15, 16, -30), (23, 17, -22)):
            line = f"M{s * 1.5} -37C{s * 2} {-42 - top} {s * a} {-42 - top} {s * a} {low}"
            out += path(line, line=K, width=1.900) + f'<path d="{line}" fill="none" stroke="{S}" stroke-width="1.300" stroke-dasharray="3.200 1"/>'
    return out


T["130723"] = lambda: arms("w", B, 3, "SOBRETÂMEGA", (shuttle(), 50, 15, None, 62), (fountain_of_sobretamega(), 50, 57, 60), *(bar(y, 5, S, 2.200, 3) for y in (91, 101, 111)), folds="looped")


def romanesque_door(fill=G, dark=K, gable=False):
    """A round door in rings of stone; gable: a roof over it. 44 wide, 46 high."""
    out = path("M-21 0V-27H21V0z", fill, width=.7) + path("M-19 -27C-19 -52 19 -52 19 -27z", fill, width=.7) if not gable else path("M-21 0V-31L0 -42L21 -31V0z", fill, width=.7) + path("M-23 -30L0 -42.500L23 -30V-33L0 -46L-23 -33z", fill, width=.6)
    out += path("M-21 -4.500H-11M-21 -9H-11M-21 -13.500H-11M-21 -18H-11M-21 -22.500H-11M21 -4.500H11M21 -9H11M21 -13.500H11M21 -18H11M21 -22.500H11M-16 0V-4.500M-15 -9V-13.500M-16 -18V-22.500M16 0V-4.500M15 -9V-13.500M16 -18V-22.500M-15 -4.500V-9M15 -4.500V-9", width=.45)
    for r in (14.500, 11.500, 8.700):
        out += path(f"M{-r} 0V-26C{-r} {-26 - r * 1.330} {r} {-26 - r * 1.330} {r} -26V0z", fill, width=.55)
    out += path("".join(f"M{11.5 * math.cos(a):.1f} {-26 - 11.5 * math.sin(a):.1f}L{14.5 * math.cos(a):.1f} {-26 - 14.5 * math.sin(a):.1f}" for a in [i * math.pi / 9 for i in range(1, 9)]), width=.45)
    return out + path("M-10 -22.500H-6V-25.500H-10zM10 -22.500H6V-25.500H10z", fill, width=.5) + path("M-6 0V-22.500H6V0z", dark, width=.5) + path("M-6.500 -22.500V-25.500H6.500V-22.500z", fill, width=.4)


def vine_bough(n=3, fruit=G, leaf=S):
    """A vine shoot from side to side with bunches below it. 84 wide, 26 high."""
    out = tube([(-38, -6), (-20, -10), (0, -9), (20, -10), (38, -6)], [1.500, 3, 3.600, 3, 1.500], leaf, .5)[0]
    out += path("M-38 -6C-44 -6 -43 -12 -40 -10M38 -6C44 -6 43 -12 40 -10M-9 -10C-13 -16 -8 -17 -8 -14M10 -10C14 -16 9 -17 9 -14", line=leaf, width=.9)
    return out + "".join(group(bunch(fruit, leaf), (i - (n - 1) / 2) * 64 / (n - 1), 6, .85) for i in range(n))


T["130724"] = lambda: arms("y", B, 3, "TABUADO", (vine_bough(), 50, 19, None, 84), (romanesque_door(), 50, 74, 54), folds="looped")


def checks(one, two, across, down, high=117):
    w, h = 104 / across, high / down
    return "".join(rect(-2 + i * w, j * h, w, h, (one, two)[(i + j) % 2], .4) for i in range(across) for j in range(down))


def rodizio(fill=R):
    """A water wheel seen from its side with nine paddles. 40 wide."""
    ring_ = lambda r, w: f'<circle r="{r}" fill="none" stroke="{K}" stroke-width="{w + 1}"/><circle r="{r}" fill="none" stroke="{fill}" stroke-width="{w}"/>'
    out = "".join(turned(path("M-1 -15.500L-3 -21L2.500 -20L1.500 -15.500z", fill, width=.5), a) for a in range(0, 360, 40))
    return out + ring_(15, 2) + "".join(turned(path("M-.8 0V-14.500H.8V0z", fill, width=.4), a) for a in range(20, 360, 40)) + circle(0, 0, 3, fill) + f'<circle r="3" fill="none" stroke="{K}" stroke-width=".5"/>'


T["130741"] = lambda: arms("Q ry", G, 4, "VILA BOA DE QUIRES E MAURELES", checks(G, B, 3, 5), (cross_of_christ(), 50, 31, 40), (rodizio(), 50, 87, 46))
T["130730"] = lambda: arms("Q wb", B, 3, "VILA BOA DO BISPO", (crosier(G), 50, 48, 82), (path("M-6.500 12L-8 0C-8 -8 -3 -12 0 -15C3 -12 8 -8 8 0L6.500 12C2 14 -2 14 -6.500 12z", G, width=.7) + path("M-6.800 9C-2 11 2 11 6.800 9M-8 1C-3 3 3 3 8 1M0 -14V12", width=.6) + "".join(path(f"M{x} {y - 2}V{y + 2}M{x - 1.500} {y - .5}H{x + 1.500}", width=.6) for x, y in ((-4, -4), (4, -4), (-4, 6), (4, 6))), 50, 53, 27), (bunch(P, S), 21, 22, 28), (cob(G, S), 79, 22, 30), (cob(G, S), 21, 70, 30), (bunch(P, S), 79, 72, 28), tide(91, [S, B, S], 2.600, 3), folds="looped")
T["130902"] = lambda: arms("Q yr", B, 4, "CARVALHOSA", (cross_of_templars(R, S), 18, 19, 27), (cog(G, 12, 12), 82, 19, 26), (turned(group(cob(G, V, stalk=8), 0, -9), -26) + turned(group(cob(G, V, stalk=8), 0, -9), 26) + group(bow(S), 0, 14, .9), 50, 45, 36), (stone_bridge([(0, 22, 32)], 39, 10, S, K, 7), 50, 91, None, 104))


def wayside_pillar(fill=B, light=S):
    """A column on a high foot, a small cross on its head. 26 wide, 86 high."""
    out = path("M-13 0V-9H13V0zM-10 -9V-15H10V-9z", fill, light, .5) + path("M-5 -15V-54H5V-15z", fill, light, .5) + path("M-7 -54V-58H7V-54zM-5 -58V-63H5V-58zM-3 -63L-2 -67H2L3 -63z", fill, light, .5)
    out += path("M-1.400 -67V-73H-6V-76H-1.400V-82H1.400V-76H6V-73H1.400V-67zM-7.500 -72V-77H-6V-72zM7.500 -72V-77H6V-72zM-2.500 -82V-83.500H2.500V-82z", fill, light, .35)
    return out + path("M-5 -50C-2 -48 2 -48 5 -50M-5 -46C-2 -44 2 -44 5 -46M-2 -18V-42M2 -18V-42M-13 -3H13", line=light, width=.5)


def mallet_and_gouge():
    """A stone hammer with teeth and a gouge, crossed. 34 wide."""
    one = path("M-1.400 16V-8H1.400V16z", R, width=.5) + path("M-6.500 -8V-16H6.500V-8L4.500 -9L2.500 -8L.5 -9L-1.500 -8L-3.500 -9z", R, width=.5)
    two = path("M-1.300 6V-6H1.300V6z", R, width=.45) + path("M-2.500 -6C-4 -12 -2 -18 0 -18C2 -18 4 -12 2.500 -6z", R, width=.5) + path("M-1.500 6C-4 11 -3.500 16 0 19C3.500 16 4 11 1.500 6z", R, width=.5) + path("M0 8V17", width=.5)
    return turned(one, -45) + turned(two, 45)


T["130904"] = lambda: arms("b", S, 3, "EIRIZ", hills((22, 72, 34), (78, 72, 34)), (wayside_pillar(), 50, 43, 72), (lyre(P), 19, 49, 32), (mallet_and_gouge(), 81, 49, 30), tide(95, [S, B, S], 2.400, 3, 109), bar(108.500, 14, V, 2.400, 3), folds="looped")
T["130905"] = lambda: arms("w", V, 4, "FERREIRA - PAÇOS DE FERREIRA", (cross_of_templars(R, S), 50, 21, 31), (romanesque_door(S, K, True), 50, 64, 46), *pair(cob(G, G), 16, 61, 40), tide(91, [S, B, S, B, S], 2.200, 4))


def dovetails(y0, y1, fill=R, n=8):
    """A band across the shield, both edges cut in dovetails."""
    w = 104 / n
    top = "".join(f"L{-2 + i * w + 1.500:.1f} {y0 + 4}L{-2 + i * w - .5:.1f} {y0}L{-2 + i * w + w * .5 + 2:.1f} {y0}L{-2 + i * w + w * .5:.1f} {y0 + 4}" for i in range(n))
    low = "".join(f"L{-2 + i * w + w * .5:.1f} {y1 - 4}L{-2 + i * w + w * .5 + 2:.1f} {y1}L{-2 + i * w - .5:.1f} {y1}L{-2 + i * w + 1.5:.1f} {y1 - 4}" for i in range(n - 1, -1, -1))
    return path(f"M-4 {y0 + 4}{top}L104 {y0 + 4}V{y1 - 4}{low}L-4 {y1 - 4}z", fill, width=.7)


def oak_sprig():
    """Four lobed leaves on a stalk with two acorns. 34 wide, 38 high."""
    out = path("M0 18V-6", line=K, width=2) + path("M0 18V-6", line=V, width=1.300)
    lobed = lambda: piece(V, [(0, 0), (-3, -3), (-2, -5), (-5, -7), (-3, -9.500), (-5.500, -12), (-3, -14), (-3, -17), (0, -19)], [(0, -19), (3, -17), (3, -14), (5.500, -12), (3, -9.500), (5, -7), (2, -5), (3, -3), (0, 0)], width=.5) + path("M0 -1V-16", width=.4)
    out += turned(lobed(), 0, 0, -4) + turned(lobed(), -62, 0, 4) + turned(lobed(), 62, 0, 4)
    return out + "".join(path(f"M0 9L{x} 11", line=V, width=.9) + turned(acorn(V, V, .8), 0, x, 14) for x in (-7, 7))


T["130906"] = lambda: arms("r", G, 3, "FIGUEIRÓ - PAÇOS DE FERREIRA", *pair(scallop(R), 18, 24, 27), (bunch(P, V), 50, 23, 34), dovetails(44, 72), (oak_sprig(), 50, 93, 36))


def capon():
    """A brown cock without comb, that stands and looks to the right. 38 wide, 44 high."""
    c_, dark = "#c8642f", "#7a2d12"
    out = "".join(path(f"M{x} -8L{x + 1} -2M{x + 1} -2L{x + 5} 0M{x + 1} -2L{x - 3} 0M{x + 1} -2L{x + 1} .5", line=K, width=1.900) + path(f"M{x} -8L{x + 1} -2M{x + 1} -2L{x + 5} 0M{x + 1} -2L{x - 3} 0", line=c_, width=1.100) for x in (-1, 6))
    for pts in ([(-8, -20), (-15, -14), (-20, -9)], [(-8, -18), (-14, -10), (-18, -4)], [(-7, -16), (-12, -8), (-14, -1)]):
        out += tube(pts, [6, 5, 1.500], c_, .5)[0]
    out += piece(c_, [(10, -40), (6, -35), (3, -28), (-4, -24), (-10, -18)], [(-10, -18), (-7, -10), (0, -6), (7, -8)], [(7, -8), (14, -14), (15, -22), (14, -30), (14, -37)], [(14, -37), (18, -37.500), (14, -39.500), (12, -41.500), (10, -40)], width=.65)
    out += piece(c_, [(3, -24), (-4, -21), (-12, -14)], [(-12, -14), (-4, -10), (4, -12), (8, -18), (3, -24)], width=.5)
    out += strokes([(-9, -14.500), (-2, -13), (5, -17)], [(-6, -17), (0, -16), (6, -19)], [(7, -33), (6, -28), (8, -24)], [(10, -34), (9.500, -28), (11, -23)], [(13, -31), (12.500, -26), (13, -20)], [(3, -9), (8, -11), (12, -16)], line=dark, width=.7)
    return out + circle(12, -38.500, .8, K) + path("M13.500 -37C15 -36 15 -34 13.500 -33.500C12.500 -35 12.500 -36 13.500 -37z", R, width=.4)


T["130908"] = lambda: arms("G bw", S, 5, "FREAMUNDE", (path("M-20 -10H20L23 12H-23z", B, width=.7) + open_book(S, B), 50, 18, 30), (branch([(0, 24), (1, 8), (-1, -8), (0, -22)], V, K, V, "olive", long=10, step=5.500), 50, 58, 46), *pair(capon(), 21, 60, 40), (cog(R, 14, 12), 50, 99, 30), folds="looped")


def balance():
    """Purple, on a foot; each pan hangs from three threads. 68 wide, 42 high."""
    out = path("M-18 0V-4H18V0zM-13 -4V-6.500H13V-4z", P, width=.6) + path("M-2.300 -6.500L-1.500 -34H1.500L2.300 -6.500z", P, width=.6) + circle(0, -37, 2.800, P)
    out += path("M-28 -29C-18 -30 -12 -35 0 -34C12 -35 18 -30 28 -29L27 -27C18 -27.500 12 -31 0 -31C-12 -31 -18 -27.500 -27 -27z", P, width=.55)
    for s in (-1, 1):
        x = s * 27.500
        out += path(f"M{x} -28L{x - 7} -11M{x} -28L{x + 7} -11M{x} -28V-11", line=P, width=1) + path(f"M{x - 8.500} -11H{x + 8.500}C{x + 6} -6.500 {x - 6} -6.500 {x - 8.500} -11z", P, width=.55)
    return out


def log():
    """A piece of a bough with its bark. 62 wide, 12 high."""
    bark, light = "#9a6233", "#e0b477"
    out = piece(bark, [(-28, -5), (-14, -4), (-4, -6), (12, -4.500), (28, -5)], [(28, -5), (30, 0), (28, 5)], [(28, 5), (10, 4.500), (-6, 6), (-28, 5)], [(-28, 5), (-28, -5)], width=.6)
    out += strokes([(-20, -1), (-6, -2), (8, -1)], [(-12, 2), (4, 2.500), (20, 1.500)], [(10, -2.500), (22, -2)], width=.6) + f'<ellipse cx="-28" cy="0" rx="3.200" ry="5" fill="{light}" stroke="{K}" stroke-width=".6"/><ellipse cx="-28" cy="0" rx="1.500" ry="2.500" fill="none" stroke="{bark}" stroke-width=".6"/>'
    return out + path("M6 -5L10 -11L14 -11L13 -4.800z", bark, width=.55)


T["130910"] = lambda: arms("Q py", G, 4, "MEIXOMIL - PAÇOS DE FERREIRA", (cross_of_templars(R, "none"), 50, 18, 29), *pair(cob(V, V), 20, 20, 31), (balance(), 50, 56, None, 70), (turned(log(), 22), 50, 94, None, 60), (turned(M(log()), -22), 50, 94, None, 60))


def trefoil_cross():
    """Its three upper ends like clover, on a small foot. 24 wide, 34 high."""
    from shapely.ops import unary_union
    from shapely.geometry import box
    parts = [box(-1.800, -28, 1.800, 0), box(-9, -20.500, 9, -17), box(-6, -3, 6, 0), box(-4, -5.500, 4, -2)] + [Point(x, y).buffer(2.400, 10) for x, y in ((-10, -21), (-10, -16.500), (-12.500, -18.700), (10, -21), (10, -16.500), (12.500, -18.700), (-2.300, -29), (2.300, -29), (0, -31.500))]
    return path("M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in unary_union(parts).exterior.coords[:-1]) + "z", R, width=.7)


T["130925"] = lambda: arms("Q gw", G, 4, "FREGUESIA DE PAÇOS DE FERREIRA", (cross_of_templars(R, "none"), 19, 20, 29), (trefoil_cross(), 81, 20, 31), (big_oak(V, 62, 66), 50, 58, 62), *[(circle(0, 0, 1.900, R) + f'<circle r="1.900" fill="none" stroke="{K}" stroke-width=".4"/>', x, y, 4) for x, y in ((35, 44), (46, 38), (56, 37), (66, 45), (40, 55), (60, 55), (50, 48))], tide(93, [B, S, B], 2.600, 4), scroll=G)


def wavy_disc(r=13):
    """White with blue waves."""
    from shapely.ops import unary_union
    disc = Point(0, 0).buffer(r, 24)
    out = circle(0, 0, r, S)
    for y in (-7.500, -.5, 6.500):
        pts = [(x, y - 1.800 + 1.200 * math.sin(x * .55)) for x in range(-r - 1, r + 2)] + [(x, y + 1.800 + 1.200 * math.sin(x * .55)) for x in range(r + 1, -r - 2, -1)]
        part = Polygon(pts).intersection(disc)
        out += path("M" + "L".join(f"{a:.2f} {b:.2f}" for a, b in part.exterior.coords[:-1]) + "z", B, width=.4)
    return out + f'<circle r="{r}" fill="none" stroke="{K}" stroke-width=".7"/>'


T["130913"] = lambda: arms("y", S, 3, "PENAMAIOR", (cross_of_templars(R, "none"), 50, 23, 29), (cob(G, V), 18, 43, 38), (cog(K, 11, 9), 80, 46, 29), mound(60, 88), (wavy_disc(), 50, 88, 32))
T["130914"] = lambda: arms("y", R, 3, "RAIMONDA - PAÇOS DE FERREIRA", (cog(S, 8, 8), 50, 18, 25), (turned(cob(G, G), 14), 16, 26, 37), (turned(cob(G, G), -14), 84, 26, 37), (turned(key(G), 48), 50, 65, None, 56), (turned(M(key(G)), -48), 50, 65, None, 56), (path("M-12 18C-16 21 -22 19 -26 21L-25 24C-20 23 -15 25 -11 21zM12 18C16 21 22 19 26 21L25 24C20 23 15 25 11 21z", G, width=.5) + path("M-10 20C-17 0 -9 -16 0 -23C9 -16 17 0 10 20z", S, width=.7) + path("M-11.500 17C-4 20 4 20 11.500 17L11 22C4 24 -4 24 -11 22z", G, width=.55) + "".join(group(star(5, V, 3.600), x, y) for x, y in ((0, -11), (-5.500, -1), (5.500, -1), (-5.500, 10), (5.500, 10))), 50, 65, 54))


def side_chair(fill=G):
    """A plain chair seen from its side, its back to the right. 20 wide, 36 high."""
    out = path("M8 -36C6 -30 9 -24 8 -16L7 -14H-8C-11 -14 -12 -9 -11 -4L-12 0H-9L-8.500 -5C-9 -9 -8 -11.500 -6 -11.500H7L8 0H11L10.500 -14C12 -24 9 -30 11 -36C11 -38 8 -38 8 -36z", fill, width=.6)
    return out


def lion_that_walks():
    """White, to the left, its right paw raised, the tail over its back; red tongue and claws. 74 wide, 44 high."""
    paw = lambda x, y, a=0: f'<g transform="translate({x} {y}) rotate({a})">' + "".join(path(f"M{-4 + i * 2.2} 1.500l-1.800 2.600l2.600 -1.300z", R, width=.3) for i in range(3)) + piece(S, [(3, -2.500), (-3, -2.500), (-6, 0), (-5, 2.500)], [(-5, 2.500), (3, 2.500), (3, -2.500)], width=.6) + "</g>"
    out = tube([(30, -28), (37, -30), (38, -38), (30, -42), (20, -40), (12, -43)], [3.400, 2.800, 2.500, 2.300, 2.200, 1.800], S, .6)[0] + piece(S, [(14, -44.500), (8, -48), (3, -45), (0, -43), (6, -41), (13, -41.500)], [(13, -41.500), (14, -44.500)], width=.55)
    out += tube([(26, -16), (33, -10), (31, -3)], [8, 5, 3.600], S, .6)[0] + paw(29, -1) + tube([(-8, -16), (-10, -8), (-9, -3)], [7, 5, 3.800], S, .6)[0] + paw(-11, -1)
    out += piece(S, [(-14, -34), (0, -32), (14, -31), (26, -31)], [(26, -31), (32, -27), (32, -18), (26, -12)], [(26, -12), (18, -15), (6, -16), (-6, -11), (-14, -14), (-14, -34)], width=.7)
    out += tube([(23, -20), (18, -11), (21, -3)], [10, 6, 3.800], S, .6)[0] + paw(18, -1) + tube([(-12, -21), (-22, -17), (-28, -25)], [8.500, 5.500, 4], S, .6)[0] + paw(-29.500, -27, 60)
    head = head_of_lion(S)
    return out + f'<g transform="translate(-13 -31) scale(.95)">{head}</g>' + strokes([(6, -29), (4, -24), (5, -20)], [(27, -28), (28, -22), (25, -16)], [(-4, -14), (4, -18), (12, -18)], width=.6)


T["130916"] = lambda: arms("Q yg", V, 4, "SEROA", *pair(M(side_chair()), 20, 18, 30), (lion_that_walks(), 54, 59, None, 74), (turned(palm(G, 60, 17, 9), -14), 13, 47, 30), (cob(R, G), 50, 96, 32))


def flying_eagle():
    """Black: it flies to the left, both wings high. 60 wide, 46 high."""
    out = "".join(turned(path(f"M0 0C-2.500 {-long * .4:.1f} -2 {-long * .8:.1f} .5 {-long}C2.500 {-long * .7:.1f} 2.500 {-long * .3:.1f} 1.500 0z", K, S, .5), a, x, y) for a, x, y, long in ((72, 14, 2, 17), (84, 14, 4, 18), (96, 13, 5, 16)))
    for a, x, y, long in ((14, 3, -4, 34), (22, 5, -4, 32), (30, 7, -3, 29), (39, 9, -2, 25), (49, 11, -1, 21)):
        out += turned(path(f"M-1 0C-3 {-long * .4:.1f} -2 {-long * .8:.1f} .5 {-long}C3 {-long * .7:.1f} 3 {-long * .3:.1f} 2 0z", K, S, .5), a, x, y)
    for a, x, y, long in ((-84, -6, 3, 26), (-94, -4, 5, 25), (-104, -2, 6, 22), (-114, 0, 7, 17)):
        out += turned(path(f"M-1 0C-3 {-long * .4:.1f} -2 {-long * .8:.1f} .5 {-long}C3 {-long * .7:.1f} 3 {-long * .3:.1f} 2 0z", K, S, .5), a, x, y)
    out += piece(K, [(-15, -4), (-8, -6), (2, -7), (12, -3), (17, 3)], [(17, 3), (8, 8), (-2, 7), (-9, 2), (-14, -.5)], [(-14, -.5), (-19, .5), (-20, -1.500), (-15, -4)], width=.4)
    return out + circle(-14, -2.700, .7, S) + path("M-6 -3C0 -4 6 -2 11 1M-3 0C2 -1 6 1 10 3", line=S, width=.6) + path("M3 7L1 12M7 7L7 12", line=G, width=1.300)


T["131001"] = lambda: arms("Q by", G, 4, "AGUIAR DE SOUSA", (flying_eagle(), 50, 27, None, 56), (bunch(P, V), 25, 68, 32), (turned(group(cob(R, V, stalk=8), 0, -8), -36) + turned(group(cob(R, V, stalk=8), 0, -8), 36), 75, 67, 32), tide(91, [B, S, B], 2.800, 3))


T["131002"] = lambda: arms("y", B, 3, "ASTROMIL", *[(turned(ear(G, stalk=18, n=8), -40, 5, 0) + turned(ear(G, stalk=18, n=8), 40, -5, 0), x, y, None, 44) for x, y in ((50, 22), (25, 55), (75, 55))], (cog(S, 14, 13), 50, 88, 37))


def cross_of_baltar():
    """A blue pillar of stones with a small shield and a cross. 28 wide, 72 high."""
    out = path("M-14 0V-8H14V0z", B, S, .6) + path("M-9 -8V-48H9V-8z", B, S, .6) + path("M-10.500 -48V-56H10.500V-48zM-7.500 -56V-60H7.500V-56z", B, S, .6)
    out += path("".join(f"M-9 {y}H9" for y in range(-44, -8, 4)) + "".join(f"M{x} {y}V{y + 4}" for i, y in enumerate(range(-48, -8, 4)) for x in ((-4, 4) if i % 2 else (0,))), line=S, width=.7)
    out += path("M-3.500 -57H3.500V-51C3.500 -48.500 0 -47 0 -47C0 -47 -3.500 -48.500 -3.500 -51z", S, K, .5) + "".join(circle(x, y, .7, B) for x, y in ((-1.700, -53), (0, -53), (1.700, -53), (0, -55), (0, -51)))
    return out + path("M-1.200 -60V-68H-5.500V-70.500H-1.200V-75H1.200V-70.500H5.500V-68H1.200V-60z", B, S, .5)


T["131003"] = lambda: arms("g", G, 4, "VILA DE BALTAR", (cross_of_baltar(), 50, 42, 72), (bunch(P, V), 19, 45, 32), (cob(R, V), 82, 45, 34), (cog(R, 12, 12), 50, 98, 28))


def sword_with_scales():
    """A flaming black sword carries the beam of a red balance. 66 wide, 78 high."""
    edge = [(-2.600 + 1.100 * math.sin(y * .5), y) for y in range(20, -33, -2)]
    out = path("M" + "L".join(f"{x:.1f} {y}" for x, y in edge) + "L0 -36" + "".join(f"L{x + 5.2:.1f} {y}" for x, y in edge[::-1]) + "z", K, S, .5) + path("M" + "L".join(f"{x + 2.6:.1f} {y}" for x, y in edge), line=S, width=.5)
    out += path("M-9 20H9V23H-9z", K, S, .4) + path("M-1.700 23H1.700V35H-1.700z", K, S, .4) + circle(0, 37, 2.800, K)
    out += path("M-31 -31C-26 -37 -14 -33 0 -36.500C14 -33 26 -37 31 -31L29 -29C24 -33 14 -30 0 -32.500C-14 -30 -24 -33 -29 -29z", R, width=.55) + "".join(f'<circle cx="0" cy="-39.500" r="2.400" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((K, 2.600), (R, 1.600)))
    for s in (-1, 1):
        x = s * 29
        out += path(f"M{x} -30L{x - 8} -5M{x} -30L{x + 8} -5M{x} -30V-5", line=R, width=1.100) + path(f"M{x - 10} -5H{x + 10}C{x + 7} 0 {x - 7} 0 {x - 10} -5z", R, width=.6)
    return out


T["131004"] = lambda: arms("g", S, 3, "BEIRE", (sword_with_scales(), 50, 43, 78), *pair(bunch(P, V), 23, 64, 33), tide(91, [B, S, B, S], 2.600, 3))


def high_cross():
    """A purple pillar with eight sides on three steps, a round cross on top. 40 wide, 122 high."""
    out = path("M-20 0V-4H20V0zM-14 -4V-8.500H14V-4zM-9 -8.500V-13H9V-8.500z", P, width=.7) + path("M-6 -13L-5 -90H5L6 -13zM-6.500 -90V-94H6.500V-90z", P, width=.7) + path("M-2 -13L-1.700 -90M2 -13L1.700 -90", width=.6)
    arm = "M-1.800 -2C-2.500 -5 -4 -7.500 -6 -9C-3 -11.800 3 -11.800 6 -9C4 -7.500 2.500 -5 1.800 -2z"
    return out + path("M-1.800 -94V-100H1.800V-94z", P, width=.5) + "".join(f'<g transform="translate(0 -105) rotate({a})">' + path(arm, P, width=.6) + "</g>" for a in (0, 90, 180, 270)) + circle(0, -105, 2.700, P)


T["131008"] = lambda: arms("Q yg", G, 4, "CETE", path("M-4 126V44C6 34 20 36 24 50C28 70 32 92 50 94C68 92 72 70 76 50C80 36 94 34 104 44V126z", V, width=.7), *(bar(y, 5, c, 2.400, 3) for y, c in ((100, S), (105.500, B), (111, S))), (high_cross(), 50, 59, 116), folds="looped")


def claw_hammer():
    """Black head with a claw, red shaft. 22 wide, 50 high."""
    return path("M-2.500 27V-14H2.500V27z", R, width=.6) + path("M-2.500 -18H2.500V-21H-2.500z", R, width=.5) + path("M12 -19H3L-4 -18C-9 -17 -13 -12 -13 -5C-10 -9 -7 -11 -3 -11.500H3L4 -10H12z", K, S, .5)


T["131009"] = lambda: arms("g", S, 3, "CRISTELO - PAREDES", (scallop(B), 50, 17, 28), (turned(M(claw_hammer()), 50), 57, 56, None, 50), (turned(claw_hammer(), -50), 43, 56, None, 50), path("M50 79L77 106L70 112L50 92L30 112L23 106z", V, width=.7))


def small_church():
    """Gold with a tower on each side, doors and windows blue. 42 wide, 42 high."""
    out = path("M-12 0V-24L0 -33L12 -24V0z", G, width=.65)
    for s in (-1, 1):
        out += path(f"M{s * 21} 0V-31H{s * 11}V0zM{s * 22} -31L{s * 16} -39L{s * 10} -31z", G, width=.65) + path(f"M{s * 16 - 2} -22V-27C{s * 16 - 2} -30 {s * 16 + 2} -30 {s * 16 + 2} -27V-22z", B, width=.5)
    out += path("M-5 0V-9C-5 -15.500 5 -15.500 5 -9V0z", B, width=.6) + circle(0, -21, 3, B) + f'<circle cx="0" cy="-21" r="3" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + path("M-.8 -32.500V-37H-3V-38.700H-.8V-41H.8V-38.700H3V-37H.8V-32.500z", G, width=.4)


T["131010"] = lambda: arms("y", V, 3, "DUAS IGREJAS - PAREDES", *pair(small_church(), 25.500, 55, 42))


def high_maize():
    """A stalk of maize with gold cobs, long leaves, its tassel and roots. 34 wide, 88 high."""
    out = "".join(tube([(0, 40), (s * a, 42), (s * b, 45)], [2.500, 1.600, .6], V, .4)[0] for s in (-1, 1) for a, b in ((6, 12), (3, 6))) + tube([(0, 42), (0, 0), (0, -32)], [4, 3, 1.500], V, .5)[0]
    for i, y in enumerate((26, 15, 4, -7, -17, -25)):
        for s in (-1, 1):
            k = 1 - i * .08
            out += piece(V, [(0, y), (s * 6 * k, y - 9 * k), (s * 14 * k, y - 8 * k), (s * 17 * k, y + 2 * k)], [(s * 17 * k, y + 2 * k), (s * 11 * k, y - 4 * k), (s * 5 * k, y - 4 * k), (0, y + 3)], width=.45)
    out += "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.5)">{cob(G, V)}</g>' for x, y, a in ((-6, 19, -25), (6, 9, 25), (-6, -3, -25), (5, -14, 25)))
    return out + "".join(strokes([(0, -31), (4 * math.sin(math.radians(a)), -37), (11 * math.sin(math.radians(a)), -42 + abs(a) * .03)], line=V, width=1.100) for a in (-70, -40, -12, 12, 40, 70))


T["131011"] = lambda: arms("G rw", S, 5, "GANDRA - PAREDES", (cog(R, 14, 13), 50, 47, 36), *pair(high_maize(), 18, 44, 82), tide(91, [B, S, B, S], 2.600, 3))


def woven(fill=R, light=S):
    """A deep basket with two small handles. 34 wide, 26 high."""
    out = "".join(f'<path d="M{s * 13} -13C{s * 14} -20 {s * 20} -18 {s * 16} -11" fill="none" stroke="{c}" stroke-width="{w}"/>' for s in (-1, 1) for c, w in ((K, 3), (fill, 2))) + path("M-17 -13H17L12 13H-12z", fill, width=.65)
    marks = ""
    for j in range(6):
        y, half = -11 + j * 4, 16.500 - j * .8
        marks += f"M{-half:.1f} {y + 2}H{half:.1f}" + "".join(f"M{-half + 2 + i * 6 + (j % 2) * 3:.1f} {y - 1.700}V{y + 1.700}" for i in range(int(half / 3)))
    return out + path(marks, line=light, width=.7)


T["131017"] = lambda: arms("r", G, 3, "PARADA DE TODEIA", (turned(sword(K, K), 52), 50, 23, None, 48), (turned(sword(K, K), -52), 50, 23, None, 48), (mitre(R, G), 50, 24, 36), (rodizio(), 26, 64, 34), (woven(), 74, 64, 28), tide(86, [B, S, B, S, B, S], 2.600, 3))


def basket_of_grapes():
    """Black wickerwork, heaped with purple bunches. 42 wide, 38 high."""
    out = "".join(group(bunch(P, V), x, y, .62) for x, y in ((-7, -14), (7, -14), (-15, -8), (15, -8), (0, -8)))
    return out + path("M-15 0H15L12 18H-12z", K, S, .5) + path("".join(f"M{-14.5 + j * .7:.1f} {3 + j * 4}H{14.5 - j * .7:.1f}" for j in range(4)) + "".join(f"M{x} {1 + j * 4}V{4.5 + j * 4 - 2}" for j in range(4) for x in range(-12 + (j % 2) * 2, 13, 4)), line=S, width=.8)


T["131025"] = lambda: arms("b", G, 4, "FREGUESIA DE PAREDES", (basket_of_grapes(), 27, 35, 40), ("".join(turned(group(ear(V, stalk=16, n=7), 0, -10), a) for a in (-66, -44, -22, 0, 22, 44, 66)) + group(bow(S), 0, 6, 1), 72, 34, 38), (stone_bridge([(0, 28, 26)], 34, 0, K, S), 50, 88, None, 104), tide(99, [B, S, B, S], 2, 4))


def long_saw():
    """A white saw for two hands. 92 long, 16 high."""
    out = path("M-41 -5H41V3L" + "L".join(f"{41 - i * 82 / 32:.1f} {3 if i % 2 == 0 else 8}" for i in range(33)) + "z", S, width=.65) + path("M-41 -2.500H41", width=.45)
    return out + "".join(path(f"M{s * 40} 4V-5C{s * 40} -10 {s * 41} -13 {s * 44} -14L{s * 46} -12C{s * 44} -8 {s * 45} -2 {s * 45} 4z", S, width=.6) for s in (-1, 1))


def chestnut_twig():
    """A white twig with leaves and three gold burrs. 34 wide, 44 high."""
    out = path("M0 22L0 0M0 6L-9 -8M0 6L9 -8M0 0V-10", line=K, width=2) + path("M0 22L0 0M0 6L-9 -8M0 6L9 -8M0 0V-10", line=S, width=1.300)
    out += "".join(f'<g transform="translate({x} {y}) rotate({a})">' + path("M0 0C-6 -4 -6 -12 0 -19C6 -12 6 -4 0 0z", S, width=.5) + path("M0 0V-16M0 -4L-3.500 -7M0 -4L3.500 -7M0 -8L-3.500 -11M0 -8L3.500 -11", width=.4) + "</g>" for x, y, a in ((0, 16, -72), (0, 16, 72), (0, 9, -58), (0, 9, 58)))
    spiky = lambda: "".join(turned(path("M-.7 -5L0 -8.500L.7 -5z", G, width=.35), a) for a in range(0, 360, 20)) + circle(0, 0, 6, G) + f'<circle r="6" fill="none" stroke="{K}" stroke-width=".5"/>' + path("".join(f"M{x} {y}l1.200 -1.200" for x in (-4, -1.500, 1, 3) for y in (-2.500, 0, 2.500)), width=.4)
    return out + "".join(group(spiky(), x, y, 1) for x, y in ((-11, -11), (11, -11), (0, -17)))


T["131018"] = lambda: arms("G yb", B, 5, "REBORDOSA", (turned(long_saw(), 49), 50, 50, 84), (chestnut_twig(), 78, 28, 40), (cog(G, 12, 12), 28, 82, 33))


def flax_knife():
    """A blade of wood to beat flax, blue. 12 wide, 40 high."""
    return path("M-7 -19C-3 -21 3 -21 7 -20L3 8C3 11 1 11 0 13L-1 19C-3 21 -6 20 -6 18z", B, width=.65)


T["131019"] = lambda: arms("Q rw", S, 4, "RECAREI", *[(flax_knife(), x, 31, 42) for x in (21, 50, 79)], (stone_bridge([(0, 34, 27)], 40, 0, R, S, 7), 50, 81, None, 104), tide(95, [B, S, B, S], 2.600, 3))


def melon():
    """Green with ribs and a stalk. 20 wide, 32 high."""
    return path("M0 -14V-19", line=V, width=1.800) + piece(V, [(0, -14), (-9, -9), (-10, 3), (-5, 13), (0, 14)], [(0, 14), (5, 13), (10, 3), (9, -9), (0, -14)], width=.7) + strokes([(0, -14), (-5, -4), (-4, 6), (0, 14)], [(0, -14), (4, -4), (4, 6), (0, 14)], width=.6)


def crucible():
    """A black melting pot, tilted; gold drips from its lip. 30 wide, 32 high."""
    pot = path("M-12 -14H12L8 13C4 15 -4 15 -8 13z", K, S, .5) + f'<ellipse cx="0" cy="-14" rx="12" ry="3.600" fill="{G}" stroke="{K}" stroke-width=".7"/>'
    return turned(pot, -26) + path("M-18 -5C-20 0 -22 2 -22 5C-22 9 -16 9 -16 5C-16 2 -17 0 -16.500 -5z", G, width=.5)


T["131020"] = lambda: arms("Q bw", S, 4, "SOBREIRA - PAREDES", *pair(melon(), 19, 29, 36), (crucible(), 50, 28, 34), (stone_bridge([(-32, 11, 20), (0, 11, 27), (32, 11, 20)], 42, 0, R, G, 5), 50, 76, None, 104), tide(93, [B, S, B, S], 2.600, 3))


def cork_tree_bare():
    """A cork oak: its crown one mass of green with gold acorns, the trunk red where the bark is gone. 58 wide, 86 high."""
    dark = "#5b2a1c"
    out = "".join(tube([(0, -8), (x * .5, -4), (x, y)], [6, 4, 1], dark, .5)[0] for x, y in ((-20, 1), (-11, 4), (11, 4), (20, 1), (2, 5))) + piece(dark, [(-4, -40), (-4, -24), (-6, -5)], [(-6, -5), (6, -5)], [(6, -5), (4, -24), (4, -40)], [(4, -40), (-4, -40)], width=.6)
    out += path("M-4.300 -38H4.300V-26H-4.300z", R, width=.6) + "".join(tube([(0, -38), (x * .5, -50), (x, y)], [6, 4, 1.500], dark, .5)[0] for x, y in ((-18, -58), (-8, -66), (8, -66), (18, -58)))
    blob = piece(V, [(-27, -52), (-31, -60), (-24, -67), (-20, -76), (-8, -77), (0, -82), (10, -78), (20, -76), (24, -67), (31, -60), (27, -51), (17, -49), (8, -52), (0, -49), (-9, -52), (-18, -48), (-27, -52)], width=.7)
    nuts = "".join(path(f"M{x} {y - 1.8}C{x + 1.8} {y - 1} {x + 1.4} {y + 1.6} {x} {y + 2.2}C{x - 1.4} {y + 1.6} {x - 1.8} {y - 1} {x} {y - 1.8}z", G, width=.35) for x, y in ((-24, -60), (-18, -68), (-16, -55), (-9, -73), (-7, -60), (0, -77), (3, -68), (0, -56), (10, -73), (9, -60), (17, -68), (17, -55), (24, -60)))
    twigs = path("M0 -48C-3 -56 -10 -58 -18 -63M0 -48C3 -56 10 -58 18 -63M0 -50V-70M-6 -56L-10 -67M6 -56L10 -67", line=dark, width=1.300)
    return out + blob + twigs + nuts


T["131021"] = lambda: arms("g", S, 4, "VILA DE SOBROSA", (cork_tree_bare(), 50, 56, 84), (path("M-10 -8L-8 -10L0 -2L8 -10L10 -8L2 0L10 8L8 10L0 2L-8 10L-10 8L-2 0z", P, width=.5), 21, 67, 25), (cog(R, 14, 12), 79, 67, 30))


def three_blocks():
    """Three blocks of granite, white with black shade. 60 wide, 48 high."""
    out = piece(S, [(-30, 0), (-28, -14), (-24, -28), (-16, -36), (-9, -34), (-6, -20), (-8, 0)], [(-8, 0), (-30, 0)], width=.7) + piece(S, [(8, 0), (6, -20), (10, -33), (18, -34), (25, -24), (30, -10), (30, 0)], [(30, 0), (8, 0)], width=.7)
    out += piece(S, [(-12, 0), (-10, -24), (-6, -42), (1, -48), (8, -43), (12, -24), (13, 0)], [(13, 0), (-12, 0)], width=.7)
    return out + piece(K, [(-15, -34), (-17, -22), (-12, -14), (-15, 0)], [(-15, 0), (-11, 0)], [(-11, 0), (-8, -14), (-13, -24), (-11, -34.500)], [(-11, -34.500), (-15, -34)], width=.3) + piece(K, [(3, -47), (4, -32), (1, -22), (3, 0)], [(3, 0), (7, 0)], [(7, 0), (5, -20), (8, -32), (6, -45)], [(6, -45), (3, -47)], width=.3) + path("M-26 -14L-18 -16M16 -20L24 -18M19 -32L18 -22M-5 -34L-3 -30", width=1)


T["131102"] = lambda: arms("w", B, 3, "BOELHE", (romanesque_door(S), 50, 31, 48), (three_blocks(), 50, 88, 40), folds="looped")


def cone_of_thread():
    """Thread wound on a cone, gold with black lines. 18 wide, 32 high."""
    out = path("M-9 14L-3.500 -15H3.500L9 14z", G, width=.65)
    return out + path("".join(f"M{-3.5 - (y + 15) * .19:.1f} {y}L{3.5 + (y + 17) * .19:.1f} {y - 3 if y % 4 else y + 3}" for y in range(-12, 14, 2)), width=.6)


def lying_tun(fill=G, hoops=K, nails=S):
    """A cask on its side. 42 wide, 26 high."""
    out = path("M-17 -11C-8 -14.500 8 -14.500 17 -11C19 -6 19 6 17 11C8 14.500 -8 14.500 -17 11z", fill, width=.7) + path("M-16 -7C-6 -9.500 6 -9.500 17.500 -7M-16 -2.500C-6 -3.500 6 -3.500 18 -2.500M-16 2.500C-6 3.500 6 3.500 18 2.500M-16 7C-6 9.500 6 9.500 17.500 7", width=.5)
    for x in (-10, -4, 6, 12):
        h = 13.900 - abs(x) * .12
        out += path(f"M{x - 1} {-h}C{x + 1} {-h * .4} {x + 1} {h * .4} {x - 1} {h}H{x + 1}C{x + 3} {h * .4} {x + 3} {-h * .4} {x + 1} {-h}z", hoops, width=.3) + "".join(circle(x + 1.400, y, .5, nails) for y in (-7, 0, 7))
    return out + f'<ellipse cx="-17" cy="0" rx="3.500" ry="11" fill="{fill}" stroke="{hoops}" stroke-width="1.500"/>' + path("M-17 -10V10M-19 -8V8M-15 -8V8", width=.4)


T["131107"] = lambda: arms("y", V, 3, "CASTELÕES - PENAFIEL", *pair(cone_of_thread(), 18, 17, 28), (castle(S, R), 50, 50, 42), (lying_tun(), 50, 97, 26))


def rabelo_of_eja():
    """A black boat of the Douro with one blue square sail. 50 wide, 46 high."""
    out = path("M2 -4V-46", line=K, width=1.800) + path("M-12 -36L18 -45", line=K, width=1.200) + piece(B, [(-10, -36), (4, -40.500), (16, -44)], [(16, -44), (13, -30), (17, -14)], [(17, -14), (4, -13), (-8, -16)], [(-8, -16), (-13, -26), (-10, -36)], width=.6)
    out += piece(K, [(-25, -10), (-14, -5), (4, -4), (18, -7), (26, -14)], [(26, -14), (22, 0), (8, 3)], [(8, 3), (-10, 3), (-20, -1), (-25, -10)], width=.4)
    return out + path("M-20 -5C-8 0 10 0 22 -7", line=S, width=.5) + "".join(circle(x, -6, 1.800, S) + f'<circle cx="{x}" cy="-6" r="1.800" fill="none" stroke="{K}" stroke-width=".4"/>' for x in (-9, -5, -1)) + path("M22 -12L30 2M6 -9H14V-4H6z", K, width=.7)


def green_scales():
    """A flaming red sword that carries a green balance. 62 wide, 44 high."""
    edge = [(-1.700 + .8 * math.sin(y * .6), y) for y in range(12, -22, -2)]
    out = path("M-26 -19C-20 -23 -10 -20 0 -22C10 -20 20 -23 26 -19L24.500 -17C20 -19.500 10 -17 0 -18.500C-10 -17 -20 -19.500 -24.500 -17z", V, width=.55)
    for s in (-1, 1):
        x = s * 24
        out += path(f"M{x} -18L{x - 8} 6M{x} -18L{x + 8} 6M{x} -18V6", line=V, width=1.100) + path(f"M{x - 10} 6H{x + 10}C{x + 7} 11 {x - 7} 11 {x - 10} 6z", V, width=.6)
    out += path("M" + "L".join(f"{x:.1f} {y}" for x, y in edge) + "L0 -26" + "".join(f"L{x + 3.4:.1f} {y}" for x, y in edge[::-1]) + "z", R, width=.6)
    return out + path("M-7 12H7V15H-7zM-1.300 15H1.300V20H-1.300z", R, width=.5) + circle(0, 21.500, 2.200, R)


T["131110"] = lambda: arms("Q bw", S, 4, "EJA - PENAFIEL", (green_scales(), 50, 24, 40), path("M-4 53H104V126H84C86 92 74 62 50 62C26 62 14 92 16 126H-4z", R, width=.7), path("M-4 56H104M-4 98H15M-4 104H15M85 98H104M85 104H104M7 98V104M93 98V104M2 104V110M98 104V110M-4 110H15M85 110H104", line=S, width=.6), "".join(path(f"M{x - w} {y}V{t + w}C{x - w} {t - w * .3} {x + w} {t - w * .3} {x + w} {t + w}V{y}z", S, width=.6) for x, w, t, y in ((5, 2.500, 63, 92), (14, 2.500, 63, 80), (95, 2.500, 63, 92), (86, 2.500, 63, 80))), (rabelo_of_eja(), 50, 83, 46), tide(103, [B, S, B, S], 1.800, 4))


def aqueduct_of_arcada():
    """Three round arches of white stone. 88 wide, 34 high."""
    out = path("M-44 0V-20C-44 -37 -18 -37 -15.500 -27C-12 -37 12 -37 15.500 -27C18 -37 44 -37 44 -20V0H37V-18C37 -30 18.500 -30 18.500 -18V0H11.500V-18C11.500 -30 -11.500 -30 -11.500 -18V0H-18.500V-18C-18.500 -30 -37 -30 -37 -18V0z", S, width=.7)
    out += path("".join(f"M{a} {y}H{a + 7}M{a + 3.5 + (1.2 if y % 8 else -1.2)} {y}V{y + 4}" for a in (-44, -18.5, 11.5, 37) for y in range(-16, 0, 4)), width=.45)
    return out + path("".join(f"M{c + 9.6 * w * math.cos(a):.1f} {-18 - 9 * math.sin(a):.1f}L{c + 15 * w * math.cos(a):.1f} {-19 - 13.5 * math.sin(a):.1f}" for c, w in ((-27.7, .96), (0, 1.16), (27.7, .96)) for a in [i * math.pi / 8 for i in range(2, 7)]), width=.45)


T["131112"] = lambda: arms("w", V, 3, "FONTE ARCADA - PENAFIEL", (fountain_of_sobretamega(), 50, 24, 40), (aqueduct_of_arcada(), 50, 65, None, 88), tide(86, [S, B, S, B], 2.800, 2.5))


def grey_dolmen(fill="#8d9096"):
    """Two stones that carry a third. 42 wide, 30 high."""
    out = piece(fill, [(-15, 0), (-16, -10), (-13, -19), (-5, -19), (-4, -8), (-6, 0)], [(-6, 0), (-15, 0)], width=.6) + piece(fill, [(8, -20), (14, -20), (17, -9), (20, 0)], [(20, 0), (12, 0), (9, -9), (8, -20)], width=.6)
    out += piece(fill, [(-20, -20), (-18, -27), (-6, -29), (8, -28), (20, -25), (21, -20)], [(21, -20), (6, -20), (-8, -18), (-20, -20)], width=.6)
    return out + strokes([(-15, -23), (-4, -25), (8, -24)], [(0, -22), (10, -22.500), (17, -22)], [(-12, -15), (-13, -8), (-11, -3)], [(-8, -15), (-9, -9)], [(12, -16), (14, -9), (16, -3)], width=.6)


def wheat_side():
    """One green stem of wheat that bends up at the right, with leaves; its ear upright. 34 wide, 84 high."""
    pts = [(-4, 42), (12, 36), (25, 24), (30, 8), (31, -4)]
    out = tube(pts, [2, 1.900, 1.800, 1.700, 1.500], V, .5)[0] + f'<g transform="translate(31 -2) scale(1.150)">{ear(V, stalk=4, n=8)}</g>'
    return out + "".join(piece(V, [(x, y), (x + u, y + v), (x + 2 * u + w, y + 1.500 * v)], [(x + 2 * u + w, y + 1.500 * v), (x + u + 2.500, y + v + 3), (x + 1, y + 2.500)], width=.5) for x, y, u, v, w in ((12, 35, 2, -8, -6), (22, 27, 0, -9, -5), (29, 12, 5, -7, 0), (18, 31, 8, -1, 0)))


T["131113"] = lambda: arms("r", S, 3, "GALEGOS - PENAFIEL", (recoloured(orb()), 50, 23, 34), (grey_dolmen(), 50, 67, 30), (wheat_side(), 68, 66, 82), (M(wheat_side()), 32, 66, 82), (bow(R), 50, 107, 11))


def recoloured(charge, old=G, new=R):
    return charge.replace(f'fill="{old}"', f'fill="{new}"')


def sledge(fill=K, light=S):
    """A mallet that lies, its head to the left. 44 wide, 16 high."""
    return path("M-8 -1.700H22V1.700H-8z", fill, light, .5) + path("M-20 -6L-17 -8H-9L-8 -7V7L-9 8H-17L-20 6z", fill, light, .5)


T["131101"] = lambda: arms("Q wb", B, 4, "ABRAGÃO", (turned(slim_key(G), -62), 50, 25, None, 74), (turned(M(slim_key(S)), 62), 50, 25, None, 74), mound(68, 96, S), (sledge(), 50, 84, None, 46), tide(96, [B, S, B, S], 2.200, 4))


def reliquary():
    """A small white crown of metal with the relic seen behind its hoops. 36 wide, 32 high."""
    out = path("M-15 6C-16 -14 16 -14 15 6z", K, width=.5) + "".join(piece(S, [(x * 1, 6), (x * 1.050, -4), (x * .3, -13)], [(x * .3, -13), (x * .3 + 2, -13)], [(x * .3 + 2, -13), (x * 1.050 + 4 * (1 if x < 0 else -1), -4), (x + 4 * (1 if x < 0 else -1), 6)], [(x + 4 * (1 if x < 0 else -1), 6), (x, 6)], width=.55) for x in (-15.500, 15.500)) + path("M-2.300 6V-13H2.300V6z", S, width=.55)
    out += path("M-5 -13.500C-4 -16 4 -16 5 -13.500V-12H-5zM-1.500 -15.500V-19H1.500V-15.500z", S, width=.5) + path("M-18 6H18V14H-18zM-19 4H19V6.500H-19zM-18 13.500H18V16H-18z", S, width=.6)
    return out + "".join(f'<circle cx="{x}" cy="10" r="2.500" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(x, 10, .8, K) for x in range(-14, 15, 7)) + "".join(path(f"M{x - 1} 16V19H{x + 1}V16z", S, width=.4) for x in (-16, 16))


def flying_swallow():
    """White, to the right, its wings back. 38 wide, 30 high."""
    out = piece(S, [(2, -2), (-3, -10), (-9, -15), (-15, -16)], [(-15, -16), (-10, -10), (-9, -6), (-5, 1)], width=.6) + piece(S, [(-4, 1), (-12, 8), (-22, 13)], [(-22, 13), (-14, 10)], [(-14, 10), (-19, 17)], [(-19, 17), (-7, 9), (2, 5)], width=.6)
    out += piece(S, [(-6, 4), (0, -3), (8, -7), (13, -6)], [(13, -6), (18, -4), (13, -2)], [(13, -2), (9, 4), (0, 7), (-6, 4)], width=.6) + piece(S, [(6, -4), (7, -12), (4, -20), (-1, -24)], [(-1, -24), (0, -14), (1, -5)], width=.6)
    return out + piece(K, [(-1, -23), (4, -17), (6, -10), (5, -5)], [(5, -5), (3, -9), (2, -16), (-1, -23)], width=.2) + piece(K, [(-15, -16), (-8, -13), (-3, -7), (0, -2)], [(0, -2), (-5, -5), (-9, -10), (-15, -16)], width=.2) + circle(13, -4.500, .8, K) + path("M-3 3C2 4 7 1 10 -2", width=.6)


def crag():
    """A white rock from the foot of the shield. """
    pts = [(-4, 104), (12, 104), (10, 97), (18, 94), (24, 86), (31, 84), (33, 76), (40, 75), (44, 67), (50, 62), (57, 68), (60, 74), (66, 76), (69, 84), (76, 88), (80, 95), (90, 98), (88, 104), (104, 106)]
    lines = "".join(f"M{x} {y}H{x + w}" for x, y, w in ((40, 78, 14), (42, 81, 14), (44, 84, 12), (30, 89, 12), (28, 92, 16), (32, 95, 14), (56, 78, 8), (58, 82, 10), (60, 86, 12), (18, 99, 14), (16, 102, 18), (66, 92, 10), (68, 95, 12), (70, 98, 14), (44, 98, 14), (46, 101, 14), (48, 104, 12), (72, 104, 14)))
    return path("M" + "L".join(f"{x} {y}" for x, y in pts) + "V126H-4z", S, width=.7) + path(lines, width=.8)


T["131104"] = lambda: arms("w", R, 3, "CABEÇA SANTA", (reliquary(), 50, 22, 32), *pair(flying_swallow(), 21, 53, 31), crag())


def trident(fill=R):
    """12 wide, 50 high."""
    return path("M-.9 28V-12H.9V28z", fill, width=.45) + path("M-6 -22L-4.500 -18V-13C-4.500 -11 4.500 -11 4.500 -13V-18L6 -22L7 -17L6 -12C5 -8 -5 -8 -6 -12L-7 -17zM-1.300 -11V-19L0 -24L1.300 -19V-11z", fill, width=.45)


def cane_side():
    """A green cane with knots, bent up at the right, a brown tuft at its end. 30 wide, 50 high."""
    pts = figures.soft([(0, 24), (14, 19), (23, 8), (27, -8)], 6)
    d_ = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    out = path(d_, line=K, width=2.800) + path(d_, line=V, width=1.900) + "".join(circle(*pts[i], 1.500, V) + d.leaf(*pts[i], a, 9, 1.800, V, .4) for i, a in ((4, -95), (7, 0), (10, -120), (13, -20), (16, -130)) if i < len(pts))
    x, y = pts[-1]
    tuft = "#c79a7a"
    return out + "".join(path(f"M{x} {y}L{x + 9 * math.sin(a):.1f} {y - 12 * math.cos(a):.1f}", line=K, width=.9) + circle(x + 9 * math.sin(a), y - 12 * math.cos(a), 1.500, tuft) + circle(x + 6 * math.sin(a), y - 8 * math.cos(a), 1.300, tuft) for a in (-.9, -.45, 0, .45, .9))


T["131105"] = lambda: arms("p", S, 3, "CANELAS - PENAFIEL", (heraldic_lion(P, R), 53, 21, 37), (trident(), 38, 20, 34), bar(43, 6.500, B, 2.200, 4), bar(56, 6.500, B, 2.200, 4), *pair(cane_side(), 68, 85, 52, True), (path("M-9 -3L9 -3M-7 0L-11 4M-3 0L-5 6M0 0V7M3 0L5 6M7 0L11 4", line=K, width=2) + circle(0, -1, 4, K), 50, 111, 9))


def white_chapel():
    """A chapel seen from its corner: the belfry at the left, blue doors and windows; a round white hill of walls. 88 wide, 72 high."""
    out = path("M-42 -36L-24 -40V-42L-4 -30V-38L36 -44L42 -34V-26C42 6 22 26 0 26C-22 26 -42 6 -42 -20z", S, width=.7)
    out += path("M-25 -40V-46L-14 -62L-4 -46V-33L-14 -25L-25 -36z", S, width=.65) + path("M-27 -45L-14 -65L-2 -45L-14 -48z", S, width=.6) + path("M-22 -30V-39C-22 -43 -17 -43 -17 -39V-29z", B, width=.55) + path("M-14 -48V-25M-14 -25L-4 -33V20M-4 -31L36 -37", width=.6)
    out += path("M4 -14L13 -17V-26L4 -23.500zM3 25V4L15 0V22C11 24 7 25 3 25z", B, width=.6) + circle(-17, -10, 3.300, B) + f'<circle cx="-17" cy="-10" r="3.300" fill="none" stroke="{K}" stroke-width=".5"/>'
    return out + path("M-14 -65V-74M-17 -71H-11", line=K, width=1.200) + path("M31 -44V-48L33 -51L35 -48V-44z", S, width=.5)


T["131106"] = lambda: arms("w", V, 3, "CAPELA - PENAFIEL", *pair(cob(G, G), 17, 19, 31), (white_chapel(), 50, 69, None, 82))


def shears():
    """White scissors, half open, points down. 24 wide, 36 high."""
    one = path("M-2 0L1.500 -2L9 18L3 13z", S, width=.55) + path("M1.500 -1L-2 1L-7 -7L-4 -9z", S, width=.5) + "".join(f'<ellipse cx="-7" cy="-13" rx="4" ry="5.500" transform="rotate(-24 -7 -13)" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((K, 3.300), (S, 2.200)))
    return M(one) + one + circle(0, 0, 1.100, S) + f'<circle r="1.100" fill="none" stroke="{K}" stroke-width=".45"/>'


T["131108"] = lambda: arms("w", V, 3, "CROCA", (turned(slim_key(S), -58), 50, 22, None, 60), (turned(M(slim_key(G)), 58), 50, 22, None, 60), *pair(bunch(S, S), 20, 65, 34), (shears(), 50, 65, 36), tide(95, [S, B, S, B], 2.400, 3), folds="looped")
T["131141"] = lambda: arms("w", R, 3, "GUILHUFE E URRÔ", (cog(S, 14, 12), 20, 21, 31), (bunch(G, S), 78, 21, 32), (mitre(G, B), 50, 58, 38), tide(83, [S, B, S, B, S, B], 2.600, 3))


def arch_of_irivo():
    """A black memorial: an arch over a tomb, on steps, its joints gold. 46 wide, 50 high."""
    out = path("M-22 0V-7H22V0zM-20 -7V-14H20V-7z", K, G, .5) + path("M-19 -14V-46H19V-14H11V-26C11 -41 -11 -41 -11 -26V-14z", K, G, .5) + path("M-21 -46V-49H21V-46z", K, G, .5)
    out += path("M-19 -40H-9M-19 -34H-11M-19 -28H-11M-19 -21H-11M19 -40H9M19 -34H11M19 -28H11M19 -21H11M-15 -34V-28M15 -34V-28M-15 -46V-40M15 -46V-40M-15 -21V-14M15 -21V-14M-13 -46L-7 -35M13 -46L7 -35M0 -46V-37M-12 -7V0M0 -7V0M12 -7V0M-7 -14V-7M7 -14V-7", line=G, width=.7)
    return out + path("M-9 -14V-21H9V-14zM-10 -21V-24H10V-21z", K, G, .5) + "".join(circle(x, -50.500, 1.500, K) for x in (-19, 19))


T["131115"] = lambda: arms("g", S, 3, "IRIVO - PENAFIEL", (M(figures.raven()), 24, 23, 33), (cog(V, 16, 12), 78, 22, 32), (arch_of_irivo(), 50, 68, 54), tide(98, [B, S, B], 2.600, 2.5))


def fig_tree():
    """Green, with purple figs, its leaves in lobes, and roots. 56 wide, 56 high."""
    out = "".join(tube([(0, 0), (s * a, 2), (s * b, c)], [4, 2.500, .8], V, .5)[0] for s in (-1, 1) for a, b, c in ((8, 15, 1), (5, 9, 5))) + tube([(0, 2), (0, -12), (0, -30)], [7, 5.500, 4], V, .6)[0]
    out += "".join(tube([(0, -16), (s * a * .5, -b * .7 - 6), (s * a, -b)], [4, 3, 1.500], V, .5)[0] for s in (-1, 1) for a, b in ((22, 26), (16, 40), (6, 48)))
    lobe = vine_leaf(V)
    spots = [(s * x, y, s * a) for s in (-1, 1) for x, y, a in ((25, -22, 95), (26, -31, 60), (16, -24, 110), (17, -36, 30), (22, -42, 40), (12, -46, 20), (6, -34, -10), (5, -52, 10))] + [(0, -44, 0), (0, -28, 180)]
    out += "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.8)">{lobe}</g>' for x, y, a in spots)
    return out + "".join(path(f"M{x} {y - 2.8}C{x + 3} {y - .5} {x + 2} {y + 3} {x} {y + 3}C{x - 2} {y + 3} {x - 3} {y - .5} {x} {y - 2.8}z", P, width=.4) for x, y in ((-24, -26), (24, -26), (-11, -31), (11, -31), (-19, -43), (19, -43), (0, -39), (-7, -52), (7, -52)))


T["131142"] = lambda: arms("b", S, 3, "LAGARES E FIGUEIRA", (cross_of_christ(), 50, 19, 26), (fig_tree(), 50, 60, 52), (plough(B), 50, 101, None, 52))
T["131140"] = lambda: arms("b", G, 3, "LUZIM E VILA COVA", (bunch(P, V), 50, 20, 33), *pair(bunch(P, V), 20, 48, 33), mound(60, 96), tide(96, [S, B, S], 2.600, 3))


def slim_key(fill=G):
    """A key with a long thin shaft; its bow below, its bit at the top left. 18 wide, 74 high."""
    ring_ = lambda x, y, r: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((K, 2.800), (fill, 1.800)))
    out = path("M-1.200 22V-37H1.200V22z", fill, width=.5) + path("M-1.200 -36H-9V-31H-6.500V-28.500H-9V-23H-1.200V-26H-4V-33H-1.200z", fill, width=.5) + ring_(-4, 27, 3.300) + ring_(4, 27, 3.300) + ring_(0, 33, 3.300)
    return out + path("M-2.600 19H2.600V22H-2.600z", fill, width=.45)


def balance_on_sword(blade=S, beam=G):
    """An upright flaming sword carries a balance. 62 wide, 54 high."""
    edge = [(-1.700 + .8 * math.sin(y * .6), y) for y in range(18, -20, -2)]
    out = path("M-26 -19C-20 -25 -10 -20 0 -23C10 -20 20 -25 26 -19L24.500 -17C20 -21 10 -17 0 -19.500C-10 -17 -20 -21 -24.500 -17z", beam, width=.55) + "".join(f'<circle cx="0" cy="-25.500" r="2.400" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((K, 2.600), (beam, 1.600)))
    for s in (-1, 1):
        x = s * 24
        out += path(f"M{x} -18L{x - 7} 8M{x} -18L{x + 7} 8M{x} -18V8", line=beam, width=1.100) + path(f"M{x - 9.500} 8H{x + 9.500}C{x + 7} 13 {x - 7} 13 {x - 9.500} 8z", beam, width=.6)
    out += path("M" + "L".join(f"{x:.1f} {y}" for x, y in edge) + "L0 -22" + "".join(f"L{x + 3.4:.1f} {y}" for x, y in edge[::-1]) + "z", blade, width=.6)
    return out + path("M-6 18H6V20.500H-6zM-1.300 20.500H1.300V25H-1.300z", blade, width=.5) + circle(0, 26.500, 2, blade)


def ox_wheel(hole=V):
    """The wheel of an ox cart: a white disc with two openings. 28 wide."""
    out = circle(0, 0, 14, S) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".7"/><circle r="11.500" fill="none" stroke="{K}" stroke-width=".45"/>'
    return out + "".join(path(f"M-6.500 {s * 3.500}H6.500C5 {s * 9.500} -5 {s * 9.500} -6.500 {s * 3.500}z", hole, width=.5) for s in (-1, 1)) + circle(0, 0, 1.600, hole)


def wall_with_arches(top=49):
    """White masonry from side to side and down to the foot, three high arches in it."""
    out = rect(-2, top, 104, 80, S, .7)
    out += path("".join(f"M-2 {y}H102" for y in range(top + 4, 124, 4)) + "".join(f"M{x} {y}V{y + 4}" for i, y in enumerate(range(top, 122, 4)) for x in range(-1 + i % 2 * 4, 102, 8)), width=.45)
    return out + "".join(path(f"M{x - 9.500} 126V70C{x - 9.500} 56 {x + 9.500} 56 {x + 9.500} 70V126z", V, width=.7) for x in (20, 50, 80))


T["131103"] = lambda: arms("y", V, 3, "BUSTELO - PENAFIEL", (balance_on_sword(), 50, 26, 40), *pair(ox_wheel(), 17, 24, 25), wall_with_arches())


def dotted_billet():
    out = rect(-13, -20, 26, 40, K, .6)
    return out + "".join(circle(x, y, .9, S) for x in (-9, -3, 3, 9) for y in range(-16, 17, 4))


def grimpa():
    """A green weathercock below a cross, on a rod with a ball. 24 wide, 50 high."""
    out = path("M-.9 20V-22H.9V20z", V, width=.45) + circle(0, 21.500, 3, V) + f'<circle cx="0" cy="21.500" r="3" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M-1.100 -10V-19H-6V-21.500H-1.100V-27H1.100V-21.500H6V-19H1.100V-10z", V, width=.5)
    out += piece(V, [(-9, -8), (-6, -11.500), (-3, -8), (-1, -1), (4, 1), (7, -3)], [(7, -3), (6, -9), (9, -12), (12, -7), (11, 1), (7, 7), (2, 10), (-4, 9)], [(-4, 9), (-9, 4), (-9, -2), (-7, -6)], [(-7, -6), (-11, -6.500), (-9, -8)], width=.6)
    return out + path("M-8 -10.500L-8.500 -14L-6.500 -12.500L-5 -14.500L-4.500 -11M-7 -6C-9 -4 -7 -2.500 -6 -4.500M-4 9.500L-5 14L-7.500 15M-5 14L-3 15.500M2 10L3 14L1 15.500M3 14L5 15", line=V, width=1.100) + circle(-6.500, -8.500, .7, S) + strokes([(-3, 2), (1, 5), (6, 3)], [(8, -8), (9, -2), (6, 3)], line=S, width=.6)


T["131109"] = lambda: arms("b", S, 3, "DUAS IGREJAS - PENAFIEL", (dotted_billet(), 50, 24, 38), *pair(grimpa(), 17, 62, 48), tide(92, [B, S, B], 2.800, 2.5))


def two_palms_tied():
    return "".join(turned(palm(V, 58, 17, 9), a, x, 0) for a, x in ((-58, 6), (58, -6))) + path("M-3 7C-14 3 -20 12 -30 7L-31 12C-21 15 -15 9 -4 11zM3 7C14 3 20 12 30 7L31 12C21 15 15 9 4 11z", R, width=.5) + path("M-4 5L4 13M4 5L-4 13", line=R, width=2.400)


def old_wall(y0=42, y1=69):
    """Black stones with white joints from side to side."""
    step = (y1 - y0) / 4
    return rect(-2, y0, 104, y1 - y0, K, .6) + path("".join(f"M-2 {y0 + i * step:.1f}H102" for i in range(5)) + "".join(f"M{x} {y0 + i * step:.1f}V{y0 + (i + 1) * step:.1f}" for i in range(4) for x in range(4 + i % 2 * 7, 102, 14)), line=S, width=1.300)


T["131121"] = lambda: arms("r", S, 3, "OLDRÕES - PENAFIEL", (two_palms_tied(), 50, 21, None, 78), old_wall(), (bunch(P, V), 50, 92, 38))


def round_cross(fill=G):
    """A cross pattée in a ring. 30 wide."""
    arm = "M-2 -2C-3 -6 -5.500 -9 -8.500 -11C-5 -13.500 5 -13.500 8.500 -11C5.500 -9 3 -6 2 -2z"
    return "".join(f'<circle r="14" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((K, 3), (fill, 2))) + "".join(f'<g transform="rotate({a})">' + path(arm, fill, width=.5) + "</g>" for a in (0, 90, 180, 270)) + rect(-2.200, -2.200, 4.400, 4.400, fill)


def egas_moniz():
    """The knight with a rope around his neck, all of gold, on a horse that walks to the left. 66 wide, 78 high."""
    import horses
    under, place = horses.horse(G, G)
    line = "#7a5a00"
    robe = piece(G, [(-2, -58), (-3, -46), (-4, -36), (-3, -26), (1, -21)], [(1, -21), (8, -26), (12, -36), (10, -48), (7, -58)], [(7, -58), (-2, -58)], width=.6) + tube([(-1, -55), (-7, -47), (-13, -47)], [4.500, 3.600, 2.600], G, .55)[0] + tube([(2, -26), (0, -18), (-3, -13)], [5, 3.600, 3], G, .55)[0]
    robe += strokes([(1, -52), (0, -42), (1, -28)], [(5, -54), (6, -42), (4, -28)], [(8, -50), (9, -40), (7, -30)], line=line, width=.7) + strokes([(-1.500, -56.500), (3, -54.500), (6.500, -57)], [(2, -55), (0, -49), (1, -44)], line=K, width=1)
    return under + place(robe + circle(2, -63, 4.300, G) + f'<circle cx="2" cy="-63" r="4.300" fill="none" stroke="{K}" stroke-width=".6"/>' + piece(K, [(-1.500, -66), (2, -68.500), (6.500, -66), (7, -61), (5, -58.500), (4, -63), (-1.500, -66)], width=.3) + circle(-.3, -63, .5, K))


T["131122"] = lambda: arms("Q wg", B, 4, "PAÇO DE SOUSA", (round_cross(), 50, 19, 31), (egas_moniz(), 50, 70, 62), (cob(G, G), 16, 33, 35), (bunch(P, V), 84, 33, 33), tide(97, [S, B, S], 2.200, 4))


def rail():
    """The end of a rail, gold. 16 wide, 24 high."""
    return path("M-5 -12H5V-7L1.800 -5.500V6L8 9V12H-8V9L-1.800 6V-5.500L-5 -7z", G, width=.7)


def crossed_staffs():
    """A crosier and a cross with one arm, crossed behind a white mitre. 60 wide, 52 high."""
    cross = path("M-1 42V-34H1V42z", G, width=.5) + path("M-2 -34V-40H-8V-44H-2V-50H2V-44H8V-40H2V-34z", G, width=.6)
    return turned(group(crosier(G), 0, 42), -48) + turned(cross, 48) + group(mitre(S, B), 0, 4, 1)


T["131139"] = lambda: arms("Q wr", R, 4, "FREGUESIA DE PENAFIEL", (rail(), 18, 20, 22), (bunch(G, S), 81, 20, 29), (crossed_staffs(), 50, 56, None, 64), tide(86, [S, B, S, B, S], 2.400, 4))
T["131125"] = lambda: arms("w", V, 3, "PEROSELO - PENAFIEL", *(rect(x - 5, y - 10, 10, 20, S, .6) for i, y in enumerate((-6, 18, 42, 66, 90, 114)) for x in ([-6, 22, 50, 78, 106] if i % 2 == 0 else [8, 36, 64, 92])))


def wedge():
    """A black wedge that gets narrow below. 24 wide, 18 high."""
    return path("M-12 -9H12L8 9H-7z", K, S, .5) + path("M8 -7L5 7", line=S, width=.9)


T["131128"] = lambda: arms("r", G, 3, "RANS - PENAFIEL", (dragon(R, R), 50, 44, 48), *pair(wedge(), 18, 17, 18), *pair(wedge(), 18, 53, 18), (wedge(), 50, 83, 18), tide(100, [B, S, B, S], 2, 4))


def big_fish(fill=V):
    """It swims to the left. 48 wide, 20 high."""
    out = piece(fill, [(18, -1), (26, -8), (23, 0), (27, 8), (18, 2)], width=.6) + piece(fill, [(-4, -8), (4, -13), (10, -7)], width=.5) + piece(fill, [(-4, 7), (2, 12), (5, 7)], width=.5)
    out += piece(fill, [(-24, 0), (-14, -7), (0, -9), (12, -5), (20, -1)], [(20, -1), (20, 2), (12, 5), (0, 9), (-14, 7), (-24, 0)], width=.7)
    return out + circle(-17, -2, 1.100, K) + strokes([(-11, -6.500), (-9, 0), (-11, 6.500)], [(-23, 1), (-19, 2)], width=.6) + path("".join(f"M{x} {y}q2 1.500 0 3" for x in (-5, 0, 5, 10) for y in (-5, -1.500, 2)), width=.45)


def net(y0=74, step=17):
    lines = "".join(f"M{x} {y0}l60 60M{x} {y0}l-60 60" for x in range(-60, 170, step))
    return path(lines, line=K, width=1.500)


T["131138"] = lambda: arms("g", S, 3, "RIO MAU - PENAFIEL", *pair(bee(K, G), 24, 25, 34), net(), bar(52, 7, B, 2.200, 4), bar(59, 7, S, 2.200, 4), bar(66, 7, B, 2.200, 4), (big_fish(), 50, 94, None, 48))


def mason_hammer():
    """White head, black shaft; it lies with its head at the left. 52 wide, 16 high."""
    return path("M-16 -1.800H26V1.800H-16z", K, S, .5) + path("M-24 -5L-20 -8H-16L-15 -3V3L-16 8H-20L-24 5z", S, width=.6)


def upright_wave(x0, x1, fill=S, amp=3, n=4):
    """A wavy band from top to foot."""
    side = lambda x: [(x + amp * math.sin(math.tau * n * y / 118), y) for y in range(-2, 125, 2)]
    return path("M" + "L".join(f"{x:.1f} {y}" for x, y in side(x0) + side(x1)[::-1]) + "z", fill, width=.7)


T["131129"] = lambda: arms("Q by", B, 4, "RIO DE MOINHOS - PENAFIEL", upright_wave(41, 59), *pair(rodizio(G), 19, 58, 34), (mason_hammer(), 50, 19, None, 54))


def ferry():
    """A gold boat of the Douro, its high bow at the left, an oar behind. 84 wide, 34 high."""
    out = path("M12 -12L42 0L41 2L10 -8z", G, width=.55)
    out += piece(G, [(-42, -28), (-36, -16), (-22, -7), (-4, -4), (16, -6), (34, -10)], [(34, -10), (26, 0), (12, 5)], [(12, 5), (-10, 5), (-28, -2), (-39, -14), (-42, -28)], width=.7)
    return out + strokes([(-38, -17), (-24, -4), (-4, .5), (16, 0), (29, -5)], [(-34, -9), (-20, 0), (0, 3.500), (14, 3)], width=.6) + "".join(path(f"M{x} -4V-11", line=K, width=1.900) + path(f"M{x} -4V-11", line=G, width=1.100) for x in (-20, -8, 4)) + path("M12 -6V-11H20V-7z", K, G, .4)


T["131134"] = lambda: arms("w", R, 3, "SEBOLIDO - PENAFIEL", (f'<g transform="rotate(180)">{sword(S, G)}</g>', 50, 34, 58), *pair(bunch(G, S), 20, 38, 32), (ferry(), 50, 82, None, 84), tide(93, [S, B, S, B], 2.400, 3), folds="looped")


def vine_like_an_orle():
    """One foot of a vine with roots, its two boughs up both sides; purple bunches. 92 wide, 108 high."""
    out = "".join(tube([(0, 50), (s * a, 53), (s * b, c)], [4, 2.500, .8], V, .5)[0] for s in (-1, 1) for a, b, c in ((10, 23, 52), (8, 16, 57))) + tube([(0, 53), (0, 42)], [8, 6], V, .6)[0]
    for s in (-1, 1):
        out += tube([(0, 43), (s * 16, 32), (s * 34, 20), (s * 43, 4), (s * 34, -10), (s * 30, -24), (s * 38, -38)], [5.500, 5, 4.500, 4, 3.300, 2.500, 1.300], V, .6)[0]
        out += "".join(f'<g transform="translate({s * x} {y}) rotate({s * a}) scale(1)">{vine_leaf(V)}</g>' for x, y, a in ((38, -38, -10), (31, -26, -70), (34, -12, -60), (24, 27, 160), (24, 25, -10), (36, -16, 70)))
        out += group(bunch(P, V), s * 42, -14, .7) + group(bunch(P, V), s * 29, 9, .7)
    return out


T["131132"] = lambda: arms("b", S, 3, "RECEZINHOS - S. MAMEDE", (vine_like_an_orle(), 50, 60, 104), (ink_with_quill(), 50, 40, 72))


def wreath_of_roses():
    """Eight red roses in a ring. 40 wide."""
    return "".join(turned(d.leaf(0, -14, 0, 6, 2, V, .3) + d.leaf(0, -14, 180, 6, 2, V, .3), a + 22) for a in range(0, 360, 45)) + "".join(f'<g transform="translate({14.5 * math.sin(math.radians(a)):.1f} {-14.5 * math.cos(math.radians(a)):.1f}) scale({11 / (d.bounds(rose(R, G))[2] - d.bounds(rose(R, G))[0]):.3f})">{rose(R, G)}</g>' for a in range(0, 360, 45))


def recorder(fill=B):
    """A flute, blue. 8 wide, 52 high."""
    out = path("M-2.600 26L-2 -14H2L2.600 26z", fill, S, .4) + path("M-2.800 -14V-20H2.800V-14zM-2 -20L-1.200 -26H1.200L2 -20zM-3.200 14V18H3.200V14zM-3.400 23V26H3.400V23z", fill, S, .4)
    return out + "".join(circle(0, y, .7, S) for y in (-8, -4, 0, 4, 8, 11))


def oat_plant():
    """Green oats: long husks that hang at both sides of a stalk. 24 wide, 74 high."""
    out = path("M0 37V-30", line=K, width=2.200) + path("M0 37V-30", line=V, width=1.500)
    for i, (y, x) in enumerate(((-30, 0), (-20, 5), (-15, -6), (-6, 9), (0, -9), (8, 10), (12, -10), (-10, -3), (4, 4))):
        out += path(f"M0 {y - 8}Q{x} {y - 9} {x} {y - 3}", line=V, width=1) + piece(V, [(x, y - 5), (x - 3, y + 2), (x, y + 13)], [(x, y + 13), (x + 3, y + 2), (x, y - 5)], width=.5) + path(f"M{x} {y - 3}V{y + 10}", width=.4)
    return out


T["131133"] = lambda: arms("g", S, 3, "RECEZINHOS - S. MARTINHO", (torn_cape(B), 50, 23, 34), (wreath_of_roses(), 50, 90, 42), (turned(recorder(), 45), 50, 90, 32), (turned(recorder(), -45), 50, 90, 32), *pair(oat_plant(), 17, 56, 68))


def green_fountain():
    return fountain_of_sobretamega().replace(f'fill="{G}"', f'fill="{V}"').replace(f'stroke="{S}"', f'stroke="{B}"').replace(f'stroke="{K}" stroke-width="1.9"', f'stroke="{B}" stroke-width=".3"')


T["131143"] = lambda: arms("b", G, 3, "TERMAS DE SÃO VICENTE", *pair(figures.raven(), 20, 21, 29), (green_fountain(), 50, 73, 74))
T["131136"] = lambda: arms("w", B, 3, "VALPEDRE", (cob(R, G), 22, 20, 35), (bunch(P, S), 78, 20, 34), (turned(sword(S, S), 55), 50, 68, None, 74), (turned(sword(S, S), -55), 50, 68, None, 74), folds="looped")


def factory_chimney():
    """White bricks with the mouth of a furnace and flames below. 30 wide, 66 high."""
    out = path("M-8 0L-5.500 -60H5.500L8 0z", S, width=.65) + path("M-7 -60H7V-65H-7zM-10 0V-16H10V0z", S, width=.6) + path("".join(f"M{-7.9 + (-y) * .042:.1f} {y}H{7.9 - (-y) * .042:.1f}" for y in range(-56, -16, 4)) + "".join(f"M{x} {y}V{y + 4}" for i, y in enumerate(range(-60, -16, 4)) for x in ((-2.5, 2.5) if i % 2 else (0,))) + "M-10 -8H10", width=.45)
    out += path("M-5.500 0V-7C-5.500 -13 5.500 -13 5.500 -7V0z", K, width=.5)
    flame = piece(R, [(-8, 2), (-14, -4), (-16, -13)], [(-16, -13), (-10, -8)], [(-10, -8), (-10, -14), (-6, -19)], [(-6, -19), (-5, -12), (-2, -8)], [(-2, -8), (1, -14), (0, -20)], [(0, -20), (5, -15), (5, -8)], [(5, -8), (9, -12), (9, -17)], [(9, -17), (12, -10), (11, -6)], [(11, -6), (16, -9), (17, -13)], [(17, -13), (15, -3), (8, 2)], [(8, 2), (4, -4), (0, -6), (-4, -4), (-8, 2)], width=.55)
    return out + flame + strokes([(-12, -7), (-8, -3), (-6, -1)], [(-6, -13), (-5, -7)], [(2, -14), (2, -8)], [(9, -11), (8, -5)], line=G, width=1)


T["131202"] = lambda: arms("Q gw", B, 3, "FREGUESIA DO BONFIM", *[(star(8, G, 5), x, 8, 9) for x in (8, 22, 36, 50, 64, 78, 92)], *pair(factory_chimney(), 20, 51, 70), (factory_chimney(), 50, 74, 70))


def blue_wedge():
    """A blue wedge of a paver, narrow below. 22 wide, 24 high."""
    return path("M-11 -12H11L6 12H-6z", B, width=.6) + path("M-8 -9.500H8L5.500 9M-8 -9.500L-4.500 9", line=S, width=.8)


T["110108"] = lambda: arms("Q by", B, 3, "OLHALVO", (bunch(P, G), 50, 50, 92), border=(G, [(blue_wedge(), x, 13, 16) for x in (12, 37, 63, 88)] + [(blue_wedge(), x, 51, 16) for x in (10, 90)] + [(turned(blue_wedge(), a), x, 91, None, 15) for x, a in ((17, -42), (83, 42))] + [(blue_wedge(), 50, 111, 16)], 20, 24, 60), folds="looped")


def oak_with_acorns():
    """Three white oak leaves with two gold acorns. 40 wide, 30 high."""
    out = "".join(oak_leaf(0, 2, a, 1.25, S) for a in (-78, 0, 78))
    return out + "".join(path(f"M0 1L{s * 5} 6", line=S, width=1) + turned(path("M-2.300 0C-2.300 5 -1 6.500 0 7.500C1 6.500 2.300 5 2.300 0z", G, width=.45) + path("M-2.900 .5C-2.500 -2.500 2.500 -2.500 2.900 .5z", S, width=.45), -40 * s, s * 5, 6) for s in (-1, 1))


def hanging_bridge():
    """Two ropes, their ties and a floor of planks from side to side."""
    rope = lambda y, dip: "M-2 " + f"{y}Q50 {y + dip * 2} 102 {y}"
    at = lambda x, y, dip: y + dip * 4 * (x / 100) * (1 - x / 100)
    floor = lambda x: 74 - 13 * 4 * (x / 100) * (1 - x / 100)
    pts = list(range(-2, 104, 4))
    out = path("M" + "L".join(f"{x} {floor(x):.1f}" for x in pts) + "L" + "L".join(f"{x} {floor(x) + 11:.1f}" for x in pts[::-1]) + "z", S, width=.7) + path("".join(f"M{x} {floor(x):.1f}V{floor(x) + 11:.1f}" for x in range(2, 100, 5)), width=.6)
    for x in range(5, 100, 10):
        out += path(f"M{x} {at(x, 36, 9):.1f}L{x} {floor(x) + 13:.1f}", line=K, width=2.200) + path(f"M{x} {at(x, 36, 9):.1f}L{x} {floor(x) + 13:.1f}", line=S, width=1.300)
    for y, dip in ((36, 9), (52, 3)):
        out += path(rope(y, dip), line=K, width=2.400) + path(rope(y, dip), line=S, width=1.400)
    return out


T["130128"] = lambda: arms("w", R, 3, "REBORDELO - AMARANTE", *pair(oak_with_acorns(), 19, 16, 23), (bunch(G, S), 50, 17, 25), hanging_bridge(), tide(95, [S, B, S, B], 2.400, 3))


def composite_capital():
    """The red head of a column: a broad top, two scrolls, leaves around a shell. 40 wide, 46 high."""
    out = path("M-20 -23H20V-19H18V-15H-18V-19H-20z", R, width=.7) + path("M-15 -15H15V-11H-15z", R, width=.6) + path("M-15 -4C-15 8 -13 12 -14 19H14C13 12 15 8 15 -4z", R, width=.7) + path("M-17 19H17V23H-17z", R, width=.6)
    for s in (-1, 1):
        out += circle(s * 14, -6.500, 5, R) + path(f"M{s * 6} -11.500H{s * 14}A5 5 0 1 1 {s * 9} -6.500A3 3 0 1 1 {s * 14} -4.500", width=.8)
        out += "".join(piece(R, [(s * x, 19), (s * (x - 3), 12), (s * x, 5), (s * (x + 1), 3)], [(s * (x + 1), 3), (s * (x + 4), 11), (s * x, 19)], width=.55) for x in (10, 5))
    return out + path("M-4 6C-5 -1 5 -1 4 6C3 10 -3 10 -4 6zM0 1V8M-2 2L-1 8M2 2L1 8M0 11C-3 13 -3 17 0 19C3 17 3 13 0 11z", R, width=.6) + path("M-6 -8H6", width=.6)


def calvary(fill=K, steps=3):
    """A plain cross on steps. 34 wide, 46 high."""
    out = "".join(rect(-6 - 5 * i, 11 + 4 * i, 12 + 10 * i, 4, fill, .5) for i in range(steps))
    if fill == K:
        out += path("".join(f"M{-6 - 5 * i} {11 + 4 * i}H{6 + 5 * i}" for i in range(1, steps)), line=S, width=.6)
    return out + path("M-1.900 11V-12H-15V-16H-1.900V-26H1.900V-16H15V-12H1.900V11z", fill, width=.6)


T["130129"] = lambda: arms("g", S, 3, "SALVADOR DO MONTE", *pair(cob(G, V), 18, 18, 34), (calvary(), 50, 22, 40), (composite_capital(), 50, 64, 40), tide(91, [B, S, B, S], 2.200, 4))
T["130134"] = lambda: arms("r", G, 3, "GOUVEIA - S. SIMÃO - AMARANTE", (bunch(P, V), 24, 18, 27), (cob(G, V), 82, 19, 30), (c.lion(R, S), 52, 58, 56), tide(93, [B, S, B], 2.400, 3))


def gold_cross_on_steps():
    out = rect(-17, 28, 34, 6, G, .7) + rect(-11, 22, 22, 6, G, .7)
    return out + path("M-3.500 22V-15H-17V-22H-3.500V-34H3.500V-22H17V-15H3.500V22z", G, width=.7)


T["130138"] = lambda: arms("Q yb", B, 4, "VILA CAIZ", (gold_cross_on_steps(), 50, 46, 64), *pair(c.crescent(S), 17, 43, 20), tide(86, [S, B, S, B, S], 2.200, 4), folds="looped")


def three_green_hills():
    side = "".join(path(f"M{x - 24} 126C{x - 22} 70 {x - 9} 52 {x} 52C{x + 9} 52 {x + 22} 70 {x + 24} 126z", V, S, 1.200) for x in (13, 87))
    return side + path("M22 126C27 72 40 50 50 50C60 50 73 72 78 126z", V, S, 1.200)


T["130139"] = lambda: arms("g", G, 3, "VILA CHÃ DO MARÃO", *pair(bunch(P, V), 21, 27, 30), (c.ear(V, stalk=12, n=7), 50, 25, 37), three_green_hills(), tide(91, [S, B, S], 2.600, 3))


def gridiron():
    """A white grill with an upright handle. 36 wide, 80 high."""
    rods = "M-16 0V38M-8 0V38M0 0V38M8 0V38M16 0V38M-16 0H16M-16 38H16M0 0V-26"
    return path(rods, line=K, width=3.200) + path(rods, line=S, width=2) + path("M-2.400 -24V-39C-2.400 -42 2.400 -42 2.400 -39V-24z", S, width=.6)


def plume_of_gold():
    """A broad gold feather that points to the upper right. 44 wide, 36 high."""
    out = piece(G, [(-22, 18), (-16, 6), (-4, -4), (10, -12), (22, -18)], [(22, -18), (21, -6), (13, 5), (0, 11), (-12, 13), (-22, 18)], width=.7)
    return out + strokes([(-20, 16), (-6, 5), (8, -5), (21, -17)], width=.9) + path("M-13 10L-13 4M-8 6L-7 -1M-2 2L0 -6M4 -2L7 -10M10 -7L14 -13M-11 9L-5 12M-5 4.500L3 10M2 0L11 6M8 -5L16 1", width=.5)


T["110201"] = lambda: arms("Q rw", R, 4, "ARRANHÓ", *pair(bunch(P, G), 25, 17, 28), (gridiron(), 49, 56, 80), (plume_of_gold(), 53, 82, 38))


def rue():
    """A green stalk of rue that bends to the upper left with many small leaves. 44 wide, 60 high."""
    out = "".join(path(p, line=V, width=1.700) for p in ("M14 30C6 18 -4 4 -12 -22M4 14C-4 10 -12 10 -19 8M-3 0C-10 -4 -14 -8 -20 -8M0 6C6 2 8 -4 11 -12M8 21C2 22 -4 24 -8 28",))
    r = random.Random(3)
    for x, y in ((-12, -24), (-20, -9), (-19, 8), (11, -13), (-8, -10), (-8, 27), (-11, 9), (-3, -1), (6, -2)):
        for i in range(6):
            a = i * 60 + r.uniform(-12, 12)
            out += d.leaf(x, y, a, 6.500, 3.600, V, .35)
    return out


T["110202"] = lambda: arms("p", S, 3, "FREGUESIA DE ARRUDA DOS VINHOS", (bunch(P, V), 50, 32, 54), *pair(rue(), 30, 83, 62))
T["110203"] = lambda: arms("w", V, 3, "CARDOSAS", (balance_on_sword(G, G), 50, 21, 34), *pair(sails(S, G), 24, 57, 36), tide(84, [S, B, S], 3, 3))
T["110204"] = lambda: arms("Q rw", S, 3, "SÃO TIAGO DOS VELHOS", (santiago(R), 50, 56, 100), (shell(G), 50, 42, 22), (recoloured(three_ears(R), V, G).replace(f'stroke="{V}"', f'stroke="{G}"'), 21, 77, 40), (bunch(P, V), 79, 77, 37))
T["130219"] = lambda: arms("r", S, 3, "VALADARES - BAIÃO", (santiago(R), 50, 51, 66), *pair(shell(R), 17, 16, 24), (shell(R), 50, 101, 24), *pair(cob(G, V), 17, 66, 40), folds="looped")


def low_hills():
    out = "".join(path(f"M{x - 34} 126V96C{x - 22} 80 {x - 12} 75 {x} 75C{x + 12} 75 {x + 22} 80 {x + 34} 96V126z", V, width=.7) for x in (14, 86))
    return out + path("M17 95C28 74 38 65 50 65C62 65 72 74 83 95L90 126H10z", V, width=0) + path("M17 95C28 74 38 65 50 65C62 65 72 74 83 95", width=.7)


T["130220"] = lambda: arms("r", S, 3, "VIARIZ", (sword(R, R), 50, 33, 58), *pair(cob(G, V), 19, 32, 34), low_hills(), folds="looped")
T["130301"] = lambda: arms("g", G, 3, "AIÃO - FELGUEIRAS", *pair(bunch(P, V), 23, 20, 31), (hoe_blade(B), 50, 48, 34), *pair(cob(R, V), 21, 80, 39))


def morion():
    """The black helmet of a pikeman with a comb and a red plume at the right. 48 wide, 40 high."""
    out = piece(R, [(8, -4), (10, -14), (18, -20), (26, -17), (28, -9)], [(28, -9), (23, -12), (20, -6), (22, 0), (15, 2), (8, -4)], width=.55) + strokes([(11, -4), (15, -12), (23, -15)], [(15, -1), (18, -8)], width=.5)
    out += path("M-15 6C-15 -8 -6 -14 -2 -15C6 -13 13 -4 13 7z", K, S, .5) + path("M-22 4C-14 9 10 10 20 4C18 12 8 17 0 17C-10 17 -20 12 -22 4z", K, S, .6) + path("M-2 -15C-3 -6 -3 2 -2 7M-2 -15C3 -8 5 0 5 7", line=S, width=.8)
    return out + "".join(circle(x, 6.200 + abs(x) * -.05, .8, S) for x in (-11, -6, 0, 6, 10))


T["130302"] = lambda: arms("b", G, 3, "AIRÃES - FELGUEIRAS", (cross_of_christ(), 50, 18, 29), damask(), (morion(), 51, 92, 36), folds="looped")


def wheel_with_teeth(fill=K, n=16, spokes=4):
    """A cogwheel with an open middle and spokes. 28 wide."""
    ring_ = lambda r_, w, s: f'<circle r="{r_}" fill="none" stroke="{s}" stroke-width="{w}"/>'
    teeth = "".join(f'<g transform="rotate({360 / n * i:.1f})">' + path("M-1.500 -10.500L-1.100 -14H1.100L1.500 -10.500z", fill, width=.5) + "</g>" for i in range(n))
    arms_ = "".join(f'<g transform="rotate({360 / spokes * i:.1f})">' + rect(-1.100, -9, 2.200, 9, fill, .45) + "</g>" for i in range(spokes))
    edge = "" if fill == K else ring_(10.200, 3.600, K)
    return teeth + arms_ + edge + ring_(10.200, 2.800, fill) + circle(0, 0, 3, fill) + (ring_(1.300, .7, S) if fill == K else ring_(3, .5, K) + ring_(1.300, .5, K))


def relha():
    """The iron of a plough, green: flat above, it curves to a point at the lower left. 34 wide, 16 high."""
    return path("M-17 8C-8 6 -2 0 0 -8H17C15 2 11 8 6 8z", V, width=.65)


T["130305"] = lambda: arms("g", S, 3, "FRIANDE - FELGUEIRAS", (relha(), 29, 15, None, 34), (relha(), 72, 15, None, 34), bar(45, 16, B, 2.800, 3), (wheel_with_teeth(K, 12), 50, 86, 42))


def black_cock():
    """A cock that looks to the left. 46 wide, 52 high."""
    out = ""
    for p in ([(8, 0), (10, -14), (18, -22), (25, -18), (22, -13), (17, -14), (13, -4)], [(9, 2), (14, -10), (23, -15), (28, -8), (25, -4), (20, -7), (15, 3)], [(9, 4), (16, -4), (25, -4), (27, 4), (23, 6), (20, 1), (14, 7)], [(8, 6), (16, 3), (22, 8), (21, 14), (17, 14), (16, 9), (10, 9)]):
        out += piece(K, p[:4], p[3:] + [p[0]], width=.45) + strokes([p[1], p[2], p[3]], line=S, width=.45)
    out += path("M-1 10L-2 21L-9 24M-2 21L4 25M-2 21L-4 26M6 11L6 20L0 23M6 20L12 24M6 20L5 25", line=K, width=1.900)
    out += piece(K, [(-12, -21), (-7, -20), (-4, -12), (0, -4), (8, -2), (13, 2)], [(13, 2), (11, 9), (4, 13), (-5, 12)], [(-5, 12), (-12, 6), (-14, -2), (-12, -9), (-14, -16), (-12, -21)], width=.5)
    out += strokes([(-1, 0), (3, 5), (11, 5)], [(-3, 3), (1, 8), (9, 8)], [(-10, -12), (-8, -6), (-10, 0)], [(-7, -13), (-4, -6), (-6, 0)], line=S, width=.6)
    out += piece(R, [(-15, -19), (-17, -25), (-13, -23)], [(-13, -23), (-12, -28), (-10, -23)], [(-10, -23), (-6, -26), (-6, -20)], [(-6, -20), (-10, -21), (-15, -19)], width=.45) + piece(R, [(-14, -15), (-12, -12), (-13, -8)], [(-13, -8), (-17, -10), (-16, -15), (-14, -15)], width=.45)
    return out + path("M-14 -19L-20 -16.500L-14.500 -15.500z", R, width=.4) + circle(-11.500, -17.500, 1.100, S) + circle(-11.500, -17.500, .5, K)


T["130307"] = lambda: arms("g", S, 3, "JUGUEIROS", (black_cock(), 53, 26, 44), bar(56, 10.500, B, 2.800, 3), bar(72, 10.500, B, 2.800, 3), *((oak_leaf(0, 0, a, 1, V), x, 97, 30) for a, x in ((-8, 34), (8, 66))), folds="looped")


def gold_shoe():
    """A low shoe that points to the left. 48 wide, 24 high."""
    out = piece(G, [(2, -10), (10, -12), (20, -13)], [(20, -13), (23, -3), (23, 7)], [(23, 7), (4, 7), (-22, 9)], [(-22, 9), (-24, 3), (-14, -1), (-4, -4), (2, -10)], width=.7)
    return out + path("M-23 8.500C-10 10 4 8 23 7V12H12V9.500C2 10 -8 12 -21 11.500z", G, width=.6) + path("M2 -10C7 -6 14 -7 20 -13", width=.6) + strokes([(-10, -2), (-4, 2), (-3, 7)], [(9, -8), (8, 0), (10, 6)], width=.6) + path("M-2 -6L2 -3M1 -9L5 -6", line=K, width=1)


T["130336"] = lambda: arms("w", V, 3, "UNIÃO DAS FREGUESIAS DE\n=PEDREIRA, RANDE E SERNANDE", (bunch(G, S), 27, 21, 31), (wheel_with_teeth(S), 77, 21, 31), bar(50, 8, S, 2.600, 4), bar(58, 8, B, 2.600, 4), bar(66, 8, S, 2.600, 4), (gold_shoe(), 48, 93, None, 46))


def flax_bloom():
    """A blue flower of flax seen from the front. 28 wide."""
    out = "".join(turned(path("M0 0C-6 -5 -7 -12 0 -15C7 -12 6 -5 0 0z", B, width=.6) + path("M0 -3V-11M-1 -4L-4 -10M1 -4L4 -10", line=S, width=.5), a) for a in range(0, 360, 72))
    return out + "".join(path(f"M0 0L{5 * math.sin(math.radians(a)):.1f} {-5 * math.cos(math.radians(a)):.1f}", line=S, width=.7) + circle(5 * math.sin(math.radians(a)), -5 * math.cos(math.radians(a)), 1.200, S) for a in range(36, 396, 72)) + circle(0, 0, 1.600, S)


T["130341"] = lambda: arms("g", G, 3, "UNIÃO DAS FREGUESIAS DE\n=VILA VERDE E SANTÃO", *pair(bunch(P, V), 19, 18, 28), (path("M0 0L-7 -14L0 -10.500L7 -14z M0 0L14 -7L10.500 0L14 7z M0 0L7 14L0 10.500L-7 14z M0 0L-14 7L-10.500 0L-14 -7z", S, R, 1.800), 50, 17, 29), recoloured(damask(), B, K), (flax_bloom(), 50, 92, 32))
T["110808"] = lambda: arms("y", S, 3, "VIMEIRO - LOURINHÃ", *((c.bomb(K, R), x, y, 46) for x, y in ((22, 22), (78, 22), (50, 54), (22, 82), (78, 82))), border=(B, [(rose(R, G, G), x, 15, 20) for x in (13, 87)] + [(lis(G), 50, 14, 19), (lis(G), 12, 72, 19), (lis(G), 88, 72, 19), (rose(R, G, G), 50, 107, 20)], 23, 26, 54))


def red_banded_orb():
    out = orb()
    i = out.index("M-12.400")
    return out[:i] + out[i:].replace(f'fill="{G}"', f'fill="{R}"', 1)


T["130502"] = lambda: arms("w", V, 3, "AVELEDA - LOUSADA", (red_banded_orb(), 50, 30, 44), (stone_bridge([(-32, 16, 9), (0, 20, 12), (32, 16, 9)], 26, 5, S, K, 9), 50, 86, None, 104), tide(97, [S, B, S], 2.400, 3))
T["130512"] = lambda: arms("r", S, 3, "MACIEIRA - LOUSADA", (apple_tree(R), 50, 49, 86), tide(94, [B, S, B], 2.400, 3))


def tall_maize():
    """A maize plant with its tassel, roots and three white cobs. 48 wide, 92 high."""
    out = "".join(tube([(0, 34), (s * a, 36), (s * b, e)], [2, 1.500, .7], V, .4)[0] for s in (-1, 1) for a, b, e in ((9, 17, 33), (8, 14, 43), (3, 6, 47)))
    out += tube([(0, 38), (1, 10), (0, -14), (1, -32)], [4, 3.400, 2.800, 1.600], V, .55)[0]
    out += "".join(turned(path("M0 0L-.8 -7L0 -14L.8 -7z", V, width=.5), a, 1, -31) for a in (-62, -34, -8, 18, 46, 70))
    for s, y, x, up in ((-1, 26, 20, 8), (1, 24, 21, 10), (-1, 10, 21, -8), (1, 4, 20, -10), (-1, -8, 16, -22), (1, -14, 15, -28)):
        out += piece(V, [(0, y), (s * x * .4, up + (y - up) * .2), (s * x * .8, up), (s * (x + 2), up + 13)], [(s * (x + 2), up + 13), (s * x * .7, up + 6), (s * x * .4, y - 2), (0, y + 4)], width=.55)
    for x, y, a in ((7, -8, 24), (8, -23, 22), (6, 8, 26)):
        out += f'<g transform="translate({x} {y}) rotate({a}) scale(.62)">{cob(S, V)}</g>'
    return out


T["130524"] = lambda: arms("g", G, 3, "SOUSELA - LOUSADA", (tall_maize(), 50, 51, 86), (bunch(P, V), 19, 45, 28), (wheel_with_teeth(K), 82, 44, 27), tide(97, [B, S, B], 2.200, 3))


def red_square_tower():
    out = rect(-15, -22, 30, 52, R, .7) + path("M-15 -22V-31L-12.500 -33L-10 -31V-26H-7V-31L-4.500 -33L-2 -31V-26H2V-31L4.500 -33L7 -31V-26H10V-31L12.500 -33L15 -31V-22z", R, width=.65)
    out += path("".join(f"M-15 {y}H15" for y in range(-22, 30, 4)) + "".join(f"M{x} {y}V{y + 4}" for i, y in enumerate(range(-22, 30, 4)) for x in range(-11 + i % 2 * 4, 15, 8)), width=.5)
    return out + "".join(rect(x, -16, 3, 9, B, .5) for x in (-7, 4)) + path("M-3.500 30V20C-3.500 15.500 3.500 15.500 3.500 20V30z", B, width=.5)


T["130526"] = lambda: arms("b", G, 3, "VILAR DE TORNO E ALENTÉM", *pair(bunch(P, V), 19, 19, 28), (cob(R, V), 50, 21, 33), (red_square_tower(), 50, 68, 56), tide(95, [B, S, B, S], 2.200, 4))


def white_basins():
    """A fountain with two basins and thin jets. 26 wide, 40 high."""
    out = path("".join(f"M0 -17C{x} -20 {x * 1.7:.1f} -12 {x * 1.8:.1f} -2" for x in (-3, -6, 3, 6)), line=S, width=.9)
    return out + path("M-1.600 -4V-16H1.600V-4z", S, width=.45) + path("M-8 -7H8C7 -3 3 -2 0 -2C-3 -2 -7 -3 -8 -7z", S, width=.55) + rect(-2, -2, 4, 9, S, .5) + path("M-13 5H13C11 11 5 12 0 12C-5 12 -11 11 -13 5z", S, width=.6) + path("M-3 12H3L5 20H-5zM-7 20H7V22.500H-7z", S, width=.5)


def two_cobs_and_an_ear():
    return turned(path("M0 14C-9 8 -13 -2 -12 -12C-5 -6 0 2 0 14z", V, width=.5), -12) + turned(path("M0 14C9 8 13 -2 12 -12C5 -6 0 2 0 14z", V, width=.5), 12) + group(c.ear(G, stalk=8, n=7), 0, -6, .7) + "".join(turned(group(cob(G, G), 0, 0, .55), s * 16, s * 6, 3) for s in (-1, 1))


T["130601"] = lambda: arms("Q bw", R, 4, "VILA DE ÁGUAS SANTAS", path("M-4 -4H104L50 54z", K, width=.5) + path("M50 54L112 122V126H-12V122z", K, width=.5), path("M-6 -6L106 114M106 -6L-6 114", line=K, width=7) + path("M-6 -6L106 114M106 -6L-6 114", line=G, width=5.800), (two_cobs_and_an_ear(), 50, 22, 36), (cross_of_malta(S), 19, 54, 30), (c.eagle(G, K, K), 81, 54, 34), (white_basins(), 50, 82, 32), tide(98, [S, B, S], 1.800, 4), rect(-2, 113, 104, 12, K, 0))


def dark_stone():
    return piece(K, [(-13, -9), (-7, -14), (3, -12), (12, -13), (15, -5)], [(15, -5), (13, 5), (8, 13), (-1, 14)], [(-1, 14), (-9, 10), (-12, 1), (-13, -9)], width=.5) + strokes([(-9, -7), (0, -9), (10, -7)], [(-8, 0), (2, -3), (10, 0)], [(-4, 7), (3, 4), (7, 6)], line=G, width=.9)


def cut_trunk():
    """A lying green trunk, its cut end gold. 62 wide, 18 high."""
    out = piece(V, [(-25, -8), (-8, -8), (6, -9), (18, -7), (30, -9)], [(30, -9), (33, 0), (29, 8)], [(29, 8), (8, 7), (-8, 8), (-25, 8)], [(-25, 8), (-25, -8)], width=.65) + path("M4 -8L9 -13L15 -12L14 -7z", V, width=.5)
    return out + strokes([(-14, -4), (0, -4), (12, -3)], [(-16, 3), (-2, 4), (10, 3)], [(16, 1), (24, 0), (30, 1)], width=.7) + f'<ellipse cx="-25" cy="0" rx="5" ry="8" fill="{G}" stroke="{K}" stroke-width=".6"/><ellipse cx="-25" cy="0" rx="2.500" ry="4.500" fill="none" stroke="{K}" stroke-width=".5"/>'


def green_flax():
    """One blue flower of flax with gold in it on a green stalk with four leaves. 26 wide, 44 high."""
    out = path("M0 26V4", line=K, width=2.300) + path("M0 26V4", line=V, width=1.500) + "".join(turned(path("M0 0C-2.500 -5 -2 -12 0 -16C2 -12 2.500 -5 0 0z", V, width=.5), a, 0, y) for a, y in ((-48, 25), (48, 25), (-42, 15), (42, 15)))
    return out + group(flax_bloom().replace(f'fill="{S}"', f'fill="{G}"'), 0, -6, .75)


T["131024"] = lambda: arms("Q gy", S, 4, "VILELA - PAREDES", *pair(dark_stone(), 26, 19, 23), *pair(green_flax(), 19, 56, 42), (cob(G, V), 50, 56, 42), (cut_trunk(), 50, 96, None, 58))


def air_screw():
    """Three white blades around a hub. 40 wide."""
    out = "".join(turned(path("M-1.500 0C-5 -8 -4.500 -18 0 -22C4 -17 4 -8 1.500 0z", S, width=.6) + path("M0 -4C1.500 -9 1.500 -14 .5 -18", width=.5), a) for a in (-28, 92, 212))
    return out + circle(0, 0, 4, S) + f'<circle r="4" fill="none" stroke="{K}" stroke-width=".6"/><circle r="1.800" fill="none" stroke="{K}" stroke-width=".5"/>'


def pomegranate_tree():
    """A white tree cut flat with eleven open pomegranates. 92 wide, 46 high."""
    out = tube([(0, 24), (0, 10), (0, -10)], [5, 4, 2.500], S, .6)[0] + path("M-42 24C-30 20 -12 26 -4 22H4C12 26 30 20 42 24C30 26 14 27 0 26C-14 27 -30 26 -42 24z", S, width=.5)
    ends = [(-38, -2), (-26, -7), (-13, -6), (-36, 16), (-18, 16)]
    for s in (-1, 1):
        out += "".join(tube([(0, 14 if y < 5 else 21), (s * abs(x) * .5, (y + 14) / 2 + 3), (s * abs(x), y + 6)], [3, 2.200, 1.200], S, .5)[0] for x, y in ends)
        out += "".join(d.leaf(s * a, b, t if s > 0 else 180 - t, 8, 3.600, S, .4) for a, b, t in ((8, 6, -60), (18, 6, -70), (28, 6, 40), (12, 14, 30), (25, 13, 10)))
    out += "".join(d.leaf(0, y, t, 9, 3.600, S, .4) for y, t in ((-6, -30), (-6, 210), (0, -20), (0, 200)))
    fruit = c.pomegranate(S, R)
    return out + "".join(f'<g transform="translate({s * x} {y}) rotate({s * -x * .5:.0f}) scale(.8)">{fruit}</g>' for x, y in ends for s in (-1, 1)) + f'<g transform="translate(0 -18) scale(.85)">{fruit}</g>'


def pen_and_brush():
    pen = path("M-1 24L0 32L1 24z", G, width=.4) + piece(G, [(0, 26), (-5, 10), (-6, -8), (0, -28)], [(0, -28), (6, -8), (5, 10), (0, 26)], width=.6) + path("M0 26V-24M0 12L-4 7M0 4L-5 -2M0 -4L-5 -10M0 12L4 7M0 4L5 -2M0 -4L5 -10", width=.5)
    brush = path("M-1.300 -10L-.9 30H.9L1.300 -10z", G, width=.45) + path("M-2.600 -10V-17H2.600V-10z", G, width=.45) + piece(G, [(-2.600, -17), (-4, -23), (0, -31)], [(0, -31), (4, -23), (2.600, -17)], [(2.600, -17), (-2.600, -17)], width=.5)
    return turned(brush, -42) + turned(pen, 42)


T["111517"] = lambda: arms("w", V, 3, "VENTEIRA - AMADORA", *((g, x, 20, None, 37) for g, x in ((air_screw(), 24), (M(air_screw()), 76))), (pomegranate_tree(), 50, 52, None, 86), (pen_and_brush(), 50, 92, 36))


def sown(charge, points, high):
    """The same charge at many places; what lies over the edge is cut."""
    return [(charge, x, y, high) for x, y in points]


def cob_of_ramalde():
    """A red cob between two green leaves that bend outwards. 24 wide, 34 high."""
    out = "".join(piece(V, [(0, 6), (s * 5, 1), (s * 6, -6), (s * 10, -8)], [(s * 10, -8), (s * 13, -4), (s * 10, 1), (s * 7, 1)], [(s * 7, 1), (s * 6, 8), (0, 12)], width=.5) + piece(V, [(0, 9), (s * 5, 10), (s * 6, 16), (s * 2, 14)], [(s * 2, 14), (0, 9)], width=.45) for s in (-1, 1))
    return out + path("M-3.800 6V-12C-3.800 -18 3.800 -18 3.800 -12V6z", R, width=.55) + path("M-3.800 -9H3.800M-3.800 -5H3.800M-3.800 -1H3.800M-3.800 3H3.800M0 -16V6", width=.4) + path("M-1.800 6H1.800V17H-1.800z", V, width=.45) + path("M-6 6.500H6V9.500H-6z", V, width=.45)


T["131211"] = lambda: arms("g", G, 3, "RAMALDE", *sown(cob_of_ramalde(), [(x, y) for i, y in enumerate((-4, 23, 50, 77, 104)) for x in ((0, 33.500, 67, 100) if i % 2 else (17, 50, 83))], 25), (wheel_with_teeth(K, 16), 50, 52, 84), folds="looped")


def umbrella_pine():
    """A white stone pine: a flat crown on bare boughs, with roots. 40 wide, 48 high."""
    out = "".join(path(p, line=w, width=k) for w, k0 in ((K, 1.100), (S, 0)) for p, k in (("M0 20C-1 10 1 2 0 -4", 3.200 + k0), ("M0 -2L-14 -12M0 -4L-7 -13M0 -6L0 -14M0 -4L7 -13M0 -2L14 -12", 1.300 + k0), ("M0 19L-11 23M0 19L-5 25M0 19L5 25M0 19L11 23", 1.500 + k0)))
    out += path("M-20 -12C-21 -15 -18 -18 -15 -17C-15 -21 -9 -22 -7 -20C-6 -24 1 -25 3 -22C6 -24 11 -22 11 -19C15 -20 20 -17 20 -12C14 -10 8 -12 0 -11C-8 -12 -14 -10 -20 -12z", S, width=.6)
    return out + path("M-15 -15q3 -2 5 0M-6 -17q3 -2 5 0M3 -18q3 -2 5 0M11 -15q3 -1.500 5 0M-10 -13q3 -1.500 5 0M2 -13.500q3 -1.500 5 0", width=.45)


def seaweed():
    """A green tuft of sargasso. 24 wide, 22 high."""
    out = ""
    for a, k in ((-78, .8), (-50, 1), (-24, 1.050), (2, 1.100), (28, 1.050), (54, 1), (80, .8)):
        out += turned(path("M-.8 0L-1.800 -8L-4.500 -11L-3 -13L-.8 -11L-1.500 -18L1 -20L2 -17L1.500 -11L4.500 -14L5 -11.500L2 -8L.8 0z", V, width=.4), a * .9, 0, 8)
    return out


T["131307"] = lambda: arms("w", B, 3, "ESTELA", (closed_crown(S), 50, 20, 28), *pair(umbrella_pine(), 21, 52, 42), path("M-2 76H102V124H-2z", G, width=.7), *sown(seaweed(), [(6, 82), (37, 82), (68, 82), (97, 82), (21, 98), (52, 98), (83, 98), (37, 114), (67, 114)], 15), folds="looped")


def earring():
    """A gold hoop with a hook. 24 wide, 38 high."""
    out = "".join(f'<circle cx="0" cy="7" r="9.500" fill="none" stroke="{s}" stroke-width="{w}"/>' for s, w in ((K, 5), (G, 3.900)))
    hook = "M7 -1C10 -8 2 -7 2 -13C2 -18 9 -18 9 -13C9 -11 7 -10 5.500 -11"
    return out + path(hook, line=K, width=3) + path(hook, line=G, width=2)


def flaming_red_sword_with_balance():
    return recoloured(balance_on_sword(G, S), G, R)


T["131308"] = lambda: arms("y", B, 3, "LAÚNDOS", (flaming_red_sword_with_balance(), 50, 32, 42), *pair(sails(S, G), 17, 28, 28), (earring(), 27, 82, 44), (earring(), 73, 82, 44))


def crossed_keys(one, two, tie=None, spread=58):
    """Two slender keys, bits above. 60 wide."""
    out = turned(slim_key(one), -spread) + turned(M(slim_key(two)), spread)
    return out + (path("M-3 3L3 9M3 3L-3 9M-3 6C-9 2 -10 11 -3 7M3 6C9 2 10 11 3 7", line=tie, width=1.500) if tie else "")


def arbour():
    """A vine bent like an arbour between two stems, with two white bunches. 84 wide, 56 high."""
    out = ""
    for s in (-1, 1):
        out += tube([(s * 38, 27), (s * 33, 16), (s * 36, 4), (s * 32, -8), (s * 22, -17), (s * 9, -20), (0, -21)], [4.500, 3.800, 3.300, 3, 2.700, 2.400, 2], V, .6)[0] + path(f"M{s * 38} 25L{s * 43} 28M{s * 37} 25L{s * 32} 28", line=V, width=1.800)
        out += "".join(f'<g transform="translate({s * x} {y}) rotate({s * a})">{vine_leaf(V)}</g>' for x, y, a in ((40, 2, 70), (38, -14, 40), (25, -23, 0), (10, -26, -10), (29, 4, -80), (5, -6, 180)))
        out += group(bunch(S, V), s * 15, 3, 1.050)
    return out


T["131401"] = lambda: arms("g", G, 3, "AGRELA - SANTO TIRSO", (crossed_keys(P, P, R), 50, 16, None, 40), (arbour(), 50, 58, None, 84), tide(93, [B, S, B], 2.800, 2.5))
T["131402"] = lambda: arms("y", B, 3, "ÁGUA LONGA - SANTO TIRSO", (sword(S, G), 50, 34, 57), *pair(cob(G, S), 22, 27, 40), (stone_bridge([(0, 27, 20)], 32, 4, S, K, 8), 50, 84, None, 104), tide(97, [S, B, S, B], 2.200, 3), folds="looped")


def even_shuttle():
    """An open gold shuttle with its spool, drawn as an upper and a lower half. 80 wide, 20 high."""
    out = path("M-40 0L-33 -7Q-29 -9.500 -24 -9.500H24Q29 -9.500 33 -7L40 0H28V-3L24 -5.500H-24L-28 -3V0z", G, width=.7) + path("M-40 0L-33 7Q-29 9.500 -24 9.500H24Q29 9.500 33 7L40 0H28V3L24 5.500H-24L-28 3V0z", G, width=.7)
    return out + rect(-28, -1.200, 56, 2.400, G, .45) + rect(-19, -4, 38, 8, G, .55)


T["131405"] = lambda: arms("Q yb", V, 4, "AVES", (balance_on_sword(G, G), 50, 28, 46), bar(54, 6, S, 2.400, 4), bar(60, 5, B, 2.400, 4), bar(65, 5, S, 2.400, 4), bar(70, 5, B, 2.400, 4), bar(75, 6, S, 2.400, 4), (even_shuttle(), 50, 95, None, 72), folds="looped")


def staff_with_gourd():
    """A black staff, a red gourd tied to it. 18 wide, 66 high."""
    out = path("M-1.700 33V-32C-1.700 -34 1.700 -34 1.700 -32V33z", K, width=.4) + path("M-9 -14C-13 -11 -12 -5 -8 -5C-4 -5 -3 -11 -6.500 -14C-4 -17 -8 -20 -10 -17C-11 -15.500 -10 -14.500 -9 -14z", R, width=.55)
    return out + path("M-8 -17C-4 -23 -2 -21 2 -20M-2 -22L3 -19L7 -14M2 -21C7 -20 8 -17 8 -13", line=R, width=1.300)


def paddle_wheel(fill=P):
    """A lying wheel with paddles like a flower, its axle upright. 38 wide, 38 high."""
    out = path("M-2.500 -2V-18H2.500V-2z", fill, S, .4)
    for i in range(16):
        a = 360 / 16 * i
        t = math.radians(a)
        x, y = 18 * math.cos(t), 8 + 11 * math.sin(t)
        out += piece(fill, [(3 * math.cos(t - .2), 6 + 2 * math.sin(t - .2)), (12 * math.cos(t - .25), 6 + 7 * math.sin(t - .25)), (x, y)], [(x, y), (13 * math.cos(t + .15), 8 + 9 * math.sin(t + .15)), (3 * math.cos(t + .2), 6 + 2 * math.sin(t + .2))], width=.45)
    return out + f'<ellipse cx="0" cy="4" rx="4.500" ry="2.500" fill="{fill}" stroke="{S}" stroke-width=".5"/>'


T["131435"] = lambda: arms("Q pw", S, 4, "UNIÃO DAS FREGUESIAS DE\n=CARREIRA E REFOJOS DE RIBA DE AVE", (staff_with_gourd(), 49, 35, 62), *pair(paddle_wheel(), 23, 49, 32), tide(79, [B, S, B, S, B, S], 2.200, 4))


def torch_of_wax():
    """A white candle with drops of wax and a gold and red flame. 10 wide, 58 high."""
    out = path("M-3 29V-14C-1 -15 1 -15 3 -14V29z", S, width=.6) + path("M3 -13C7 -12 5 -8 4 -9C5 -5 3 -4 2.500 -7z", S, width=.45)
    return out + path("M0 -15C-6 -19 -2 -24 0 -30C3 -25 6 -20 0 -15z", R, width=.5) + path("M0 -16C-2.500 -19 -1 -21 0 -24C2 -21 2.500 -18 0 -16z", G, width=.3)


T["131436"] = lambda: arms("y", B, 3, "UNIÃO DAS FREGUESIAS DE\n=LAMELAS E GUIMAREI", *pair(torch_of_wax(), 14, 38, 56), (bunch(P, G), 50, 37, 46), tide(84, [S, B, S], 3.400, 2.5))


def wall_piece(fill=R, w=44, h=15, n=8, light=K, door=None, bend=0):
    """A stretch of wall with battlements and one door; bend: how much the middle lies lower. """
    lift = lambda x: bend * (1 - (2 * x / w) ** 2)
    step = w / (2 * n - 1)
    top = "".join(f"L{-w / 2 + i * step:.2f} {-h + lift(-w / 2 + i * step) - (0 if i % 2 else 4):.2f}L{-w / 2 + (i + 1) * step:.2f} {-h + lift(-w / 2 + (i + 1) * step) - (0 if i % 2 else 4):.2f}" for i in range(2 * n - 1))
    out = path(f"M{-w / 2} 0" + top + f"L{w / 2} 0Q0 {2 * bend} {-w / 2} 0z", fill, width=.6)
    rows = 4
    for r_ in range(1, rows):
        y = -h * r_ / rows
        out += path(f"M{-w / 2} {y}Q0 {y + 2 * bend} {w / 2} {y}", line=light, width=.5)
    out += path("".join(f"M{x:.1f} {-h * r_ / rows + lift(x):.1f}v{-h / rows:.1f}" for r_ in range(rows) for x in [-w / 2 + 3 + (r_ % 2) * 3 + 6 * i for i in range(int((w - 6) / 6) + 1)] if abs(x) < w / 2 - 1), line=light, width=.5)
    return out + (path(f"M-2.200 {bend}V{-7 + bend}H2.200V{bend}z", door, width=.5) if door else "")


def blue_orb():
    out = recoloured(orb(), G, B)
    i = out.index("M-12.400")
    return out[:i] + out[i:].replace(f'fill="{B}"', f'fill="{S}"', 1)


T["131413"] = lambda: arms("b", G, 3, "MONTE CÓRDOVA", (blue_orb(), 50, 20, 32), mound(66, 90), (wall_piece(R, light=S, door=S), 50, 55, None, 44), tide(95, [S, B, S], 2.600, 3))


def bough_with_burrs():
    """A white twig of chestnut, three open burrs with red in them. 32 wide, 38 high."""
    out = "".join(d.leaf(x, y, a, 13, 5.500, S, .5) for x, y, a in ((1, -6, -38), (-2, -8, -112), (-2, -2, -160))) + path("M0 19C3 10 0 0 -4 -18", line=K, width=1.900) + path("M0 19C3 10 0 0 -4 -18", line=S, width=1.200)
    for x, y, a in ((-10, 3, 15), (9, 6, -20), (-3, 13, 10)):
        spikes = "".join(turned(path("M-1 0L0 -8L1 0z", S, width=.3), 30 * i) for i in range(12))
        out += f'<g transform="translate({x} {y}) rotate({a})">' + spikes + circle(0, 0, 5, S) + piece(R, [(-4, -1), (0, -3), (4, -1)], [(4, -1), (1, 2.500), (-4, -1)], width=.4) + "</g>"
    return out


T["131416"] = lambda: arms("Q yb", B, 4, "REBORDÕES - SANTO TIRSO", (shell(G), 50, 21, 29), (bough_with_burrs(), 20, 49, 36), (wheel_with_teeth(S), 79, 48, 33), (stone_bridge([(0, 27, 18)], 28, 0, G, K, 8), 50, 85, None, 104), tide(97, [S, B, S], 2.400, 3))


def crown_of_points():
    """A low gold crown with nine points. 62 wide, 26 high."""
    out = path("M-22 6C-10 0 10 0 22 6L20 0H-20z", G, width=.45)
    for x, a in ((-24, -38), (-18, -24), (-12, -14), (-6, -6), (0, 0), (6, 6), (12, 14), (18, 24), (24, 38)):
        out += turned(path("M-4 2C-5 -5 -2 -10 0 -16C2 -10 5 -5 4 2z", G, width=.55), a, x * .92, 2 + abs(x) * .06)
    return out + path("M-24 2C-12 7 12 7 24 2L22 10C10 14 -10 14 -22 10z", G, width=.65)


T["131418"] = lambda: arms("y", B, 3, "REGUENGA - SANTO TIRSO", (crown_of_points(), 50, 22, None, 62), *pair(cob(G, G), 26, 60, 44), tide(88, [S, B, S, B, S], 2.200, 4))
def gold_ears():
    return recoloured(three_ears(R), V, G).replace(f'stroke="{V}"', f'stroke="{G}"')


T["131419"] = lambda: arms("y", B, 4, "RORIZ - SANTO TIRSO", (crossed_keys(G, S, R, 45), 50, 20, 35), *pair(gold_ears(), 18, 20, 28), (romanesque_door(), 50, 61, 46), tide(91, [S, B, S], 3, 3))


def slender_elm():
    """A narrow elm with roots, all green. 26 wide, 62 high."""
    r, out = random.Random(6), "".join(path(p, line=V, width=w) for p, w in (("M0 28C-1 14 1 0 0 -20", 3.200), ("M0 26L-9 30M0 26L-4 32M0 26L4 32M0 26L10 30", 1.700), ("M0 12L-8 0M0 6L8 -6M0 0L-6 -14M0 -6L5 -18", 1.600)))
    for i in range(80):
        y = -28 + 38 * i / 80
        w = 11 * math.sin(math.pi * min(1, (y + 32) / 44)) ** .7
        x = r.uniform(-w, w)
        out += d.leaf(x, y, -90 + x * 5 + r.uniform(-20, 20), 6, 3, V, .35)
    return out


def lying_lance():
    """A black lance with a red point, at the left. 84 wide."""
    return path("M-32 -1.400H42V1.400H-32z", K, width=.3) + path("M-42 0L-35 -4L-30 0L-35 4z", R, width=.5)


def blue_cone():
    """A cone of blue yarn with white threads. 20 wide, 34 high."""
    out = path("M-5 -17H5L6 -13L10 12L8 17H-8L-10 12L-6 -13z", B, width=.55)
    return out + path("M-6 -12L9 5M-7 -5L10 12M-8 2L6 16M6 -12L-9 5M7 -5L-10 12M8 2L-6 16", line=S, width=.7)


T["131430"] = lambda: arms("Q by", G, 4, "NEGRELOS - S. TOMÉ", (lying_lance(), 50, 14, None, 82), (slender_elm(), 50, 54, 64), *pair(blue_cone(), 20, 51, 33), tide(88, [B, S, B, S, B], 2.200, 4))


def bridge_of_campo():
    """White, three high arches between pillars, down to the foot."""
    out = rect(-2, 77, 104, 50, S, .7) + path("M-2 80.500H102", width=.6)
    out += path("".join(f"M{x} {y}h7" for x in (28.5, 64.5, -5, 98) for y in range(84, 124, 4)) + "".join(f"M{x + (3.5 if i % 2 else 2)} {y}v4" for x in (28.5, 64.5) for i, y in enumerate(range(80, 122, 4))), width=.5)
    for x in (14.500, 50, 85.500):
        out += path(f"M{x - 13.500} 126V96C{x - 13.500} 78 {x + 13.500} 78 {x + 13.500} 96V126z", S, width=.55) + path(f"M{x - 10.500} 126V97C{x - 10.500} 83 {x + 10.500} 83 {x + 10.500} 97V126z", V, width=.6)
        out += path("".join(f"M{x + 10.5 * math.cos(math.radians(a)):.1f} {97 - 10.5 * math.sin(math.radians(a)):.1f}L{x + 13.5 * math.cos(math.radians(a)):.1f} {96 - 13.3 * math.sin(math.radians(a)):.1f}" for a in range(20, 170, 20)), width=.45)
    return out


T["131434"] = lambda: arms("Q yg", V, 4, "VILA NOVA DO CAMPO", (red_banded_orb(), 50, 46, 44), *pair(bunch(G, S), 22, 19, 29), bridge_of_campo())


def chapel_with_belfry():
    """A gold chapel of stone, its bell gable open. 40 wide, 60 high."""
    out = path("M-17 30V0L0 -9L17 0V30z", G, width=.7) + path("".join(f"M-17 {y}H17" for y in range(3, 30, 5)) + "".join(f"M{x} {y}V{y + 5}" for i, y in enumerate(range(3, 28, 5)) for x in range(-13 + i % 2 * 4, 17, 8)), width=.45)
    out += path("M-20 2L0 -10L20 2V-2L0 -14L-20 -2z", G, width=.6) + path("M-5 -11V-22L0 -26L5 -22V-11H2.500V-18C2.500 -21 -2.500 -21 -2.500 -18V-11z", G, width=.55) + path("M-.7 -25V-28H-2.700V-29.500H-.7V-32H.7V-29.500H2.700V-28H.7V-25z", G, width=.4)
    return out + circle(0, 4, 4, G) + f'<circle cx="0" cy="4" r="4" fill="none" stroke="{K}" stroke-width=".55"/>' + path("M0 1V7M-3 4H3", line=K, width=1.500) + path("M-5 30V18C-5 12 5 12 5 18V30z", G, width=.55) + path("M-3.200 30V19C-3.200 14.500 3.200 14.500 3.200 19V30z", K, width=.3)


def shuttle_with_red():
    """A gold shuttle with red thread. 60 wide, 9 high."""
    return path("M-30 0L-26 -4.500H26L30 0L26 4.500H-26z", G, width=.6) + path("M-30 0L-26 -2.500V2.500zM30 0L26 -2.500V2.500z", K, width=.2) + rect(-15, -2.600, 30, 5.200, K, .3) + path("M-6 -1.800L4 -1.800L9 0L4 1.800H-6L-10 0z", R, width=.3) + path("M-14 -2L-12 2M-12 -2L-10 2", line=G, width=.8)


T["131432"] = lambda: arms("y", B, 4, "VILARINHO - SANTO TIRSO", (shuttle_with_red(), 50, 14, None, 54), (chapel_with_belfry(), 50, 54, 60), *pair(cob(G, S), 16, 57, 38), tide(93, [S, B, S], 3, 3))


def crook():
    """The white staff of a shepherd. 12 wide, 80 high."""
    return path("M0 40V-26C0 -38 -12 -38 -12 -29C-12 -26 -10 -24 -8 -25", line=K, width=3.200) + path("M0 40V-26C0 -38 -12 -38 -12 -29C-12 -26 -10 -24 -8 -25", line=S, width=2.100)


T["131505"] = lambda: arms("Q gw", V, 3, "FREGUESIA DE VALONGO", (turned(crook(), -62), 47, 21, None, 82), (turned(palm(G, 74, 17, 10), 62), 56, 21, None, 68), bar(47, 7, S, 2.400, 4), bar(54, 7, B, 2.400, 4), bar(61, 7, S, 2.400, 4), (wide_ears(), 50, 89, 46))


def wide_ears():
    """Three gold ears with blades of grass, tied red. 78 wide, 44 high."""
    out = "".join(piece(G, [(0, 18), (s * x * .5, y * .3 + 10), (s * x, y)], [(s * x, y), (s * x * .6, y * .3 + 15), (0, 21)], width=.5) for s in (-1, 1) for x, y in ((38, 2), (26, -10), (10, -12), (33, 12)))
    out += "".join(turned(c.ear(G, stalk=14, n=7), a, 0, 14) for a in (-52, 52, 0))
    return out + path("M-3 14H3V18H-3z", R, width=.4) + path("M-2 16C-12 10 -14 22 -3 17M2 16C12 10 14 22 3 17", line=R, width=1.500)


def gold_tree_with_white_leaves():
    """A bare gold tree with roots, white leaves along its boughs. 74 wide, 84 high."""
    out = "".join(tube([(0, 34), (s * a, 38), (s * b, e)], [4, 3, .8], G, .5)[0] for s in (-1, 1) for a, b, e in ((10, 26, 40), (6, 15, 43)))
    leaves, boughs = "", ""
    for pts in ([(0, 14), (0, -10), (0, -38)], [(0, 8), (-8, -8), (-14, -32)], [(0, 8), (8, -8), (14, -32)], [(-3, 2), (-14, -10), (-26, -24)], [(3, 2), (14, -10), (26, -24)], [(-2, 12), (-14, 2), (-32, -6)], [(2, 12), (14, 2), (32, -6)]):
        way = figures.soft(pts, 6)
        boughs += tube(pts, [4, 2.600, .9], G, .5)[0]
        for i in range(5, len(way), 2):
            (x0, y0), (x, y) = way[i - 1], way[i]
            a = math.degrees(math.atan2(y - y0, x - x0))
            leaves += d.leaf(x, y, a - 48, 8, 3.300, S, .4) + d.leaf(x, y, a + 48, 8, 3.300, S, .4)
        leaves += d.leaf(*way[-1], a, 8, 3.300, S, .4)
    return out + leaves + boughs + tube([(0, 40), (0, 24), (0, 8)], [8, 6, 4.500], G, .65)[0]


T["131602"] = lambda: arms("y", K, 3, "ÁRVORE", (gold_tree_with_white_leaves(), 50, 46, 82), (orb(), 13, 60, 29), (cob(G, S), 86, 62, 36), tide(88, [S, V, S, V, S], 2.200, 4), folds="looped")


def swallow_down():
    """Black with a white breast, it flies to the upper left. 34 wide, 34 high."""
    out = piece(K, [(-14, -12), (-10, -15), (-6, -13), (2, -4), (6, 3)], [(6, 3), (13, 15), (6, 8)], [(6, 8), (2, 15), (1, 5)], [(1, 5), (-8, -4), (-14, -12)], width=.4)
    out += piece(K, [(-5, -12), (4, -16), (14, -13), (20, -7)], [(20, -7), (10, -8), (2, -4)], [(2, -4), (-5, -12)], width=.4) + piece(K, [(-8, -7), (-13, 0), (-13, 9), (-8, 16)], [(-8, 16), (-7, 7), (-1, 2)], [(-1, 2), (-8, -7)], width=.4)
    return out + piece(S, [(-10, -9), (-5, -6), (-1, 0), (0, 4)], [(0, 4), (-6, -1), (-10, -9)], width=.3) + circle(-10.500, -12.500, .6, S)


T["131603"] = lambda: arms("b", G, 3, "AVELEDA - VILA DO CONDE", saltire(B, 10), (swallow_down(), 50, 16, 24), (swallow_down(), 15, 50, 24), (swallow_down(), 85, 50, 24), (circle(0, 0, 14, R) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".6"/>' + rect(-1.500, -3, 3, 6, K, 0), 50, 94, 29))


def axe_and_adze():
    """A hammer upright, an axe and an adze crossed; white heads, gold shafts. 74 wide, 38 high."""
    axe = path("M-1.500 26V-30H1.500V26z", G, width=.55)
    head = path("M-3 -28C-9 -34 -12 -32 -13 -29C-11 -24 -8 -20 -3 -21z", S, width=.55)
    adze = path("M3 -29C10 -33 13 -27 12 -17C9 -19 6 -21 3 -21z", S, width=.55)
    out = turned(axe + head + rect(-3, -29, 6, 9, S, .5), -64) + turned(axe + adze + rect(-3, -29, 6, 9, S, .5), 64)
    return out + path("M-1.700 26V-10H1.700V26z", G, width=.55) + path("M-13 -15H-9V-13.500H-4V-16H4V-13.500H9L13 -14V-8L9 -9.500H4V-7H-4V-9.500H-9V-8H-13z", S, width=.55)


T["131604"] = lambda: arms("Q wb", B, 4, "AZURARA", (lis(S), 50, 17, 27), (axe_and_adze(), 50, 57, 40), tide(80, [S, B, S, V, S, V], 2.200, 4))


def tied_ears_and_cobs():
    """Two gold cobs between two ears, tied with a white ribbon. 72 wide, 46 high."""
    out = "".join(turned(c.ear(G, stalk=16, n=8), s * 38, 0, 12) for s in (-1, 1)) + "".join(turned(group(cob(G, G), 0, -14, .85), s * 15, 0, 14) for s in (-1, 1))
    return out + "".join(piece(S, [(0, 14), (s * 14, 20), (s * 22, 14), (s * 32, 8)], [(s * 32, 8), (s * 33, 12), (s * 24, 18)], [(s * 24, 18), (s * 14, 24), (0, 18)], width=.5) for s in (-1, 1)) + path("M-4 12L4 19M4 12L-4 19", line=K, width=3) + path("M-4 12L4 19M4 12L-4 19", line=S, width=2)


T["131631"] = lambda: arms("w", B, 3, "UNIÃO DAS FREGUESIAS DE BAGUNTE,\n=FERREIRÓ, OUTEIRO MAIOR E PARADA", (wall_piece(S, 60, 17, 8, K, K, -3), 50, 21, None, 60), (tied_ears_and_cobs(), 50, 57, None, 66), tide(83, [S, B, S, B, S, B], 2.200, 5))


def red_plough_with_wheel():
    """A wheel plough, red. 70 wide, 34 high."""
    out = path("M-34 4L30 -6L31 -3L-33 7.500z", R, width=.55) + path("M-34 4L-36 1L-37 5L-33 7.500z", R, width=.45) + "".join(path(f"M{x} -7L{x - 3} 6L{x} 6L{x + 3} -7z", R, width=.45) for x in (2, 8, 14)) + path("M21 -4L32 -17L34 -15L25 -3C30 4 32 10 32 14L14 15C20 10 22 4 21 -4z", R, width=.6)
    wheel = f'<circle cx="-8" cy="5" r="11" fill="none" stroke="{K}" stroke-width="3.400"/><circle cx="-8" cy="5" r="11" fill="none" stroke="{R}" stroke-width="2.400"/>' + "".join(turned(rect(-.7, -10, 1.400, 20, R, .4), a, -8, 5) for a in (0, 45, 90, 135))
    return out + path("M-20 -8L-6 -5L-6 -3L-20 -6zM-7 -17L-5 -17L-4 -3L-6 -3z", R, width=.45) + wheel + circle(-8, 5, 2.500, R) + f'<circle cx="-8" cy="5" r="2.500" fill="none" stroke="{K}" stroke-width=".5"/>'


T["131607"] = lambda: arms("g", S, 3, "FAJOZES", (leafy_tree(V, V, None, w=48, high=76, leaves=110, long=7.500, thick=4.500), 50, 41, 66), *pair(wheel_with_teeth(K, 12), 17, 57, 28), (red_plough_with_wheel(), 48, 92, None, 62), folds="looped")


def rising_bar(offset, broad, fill, amp=3, n=5):
    """A wavy band from the lower left to the upper right."""
    pts = [(-75 + 150 * i / 90, amp * math.sin(math.tau * n * i / 90)) for i in range(91)]
    line = "M" + "L".join(f"{x:.1f} {y + offset - broad / 2:.1f}" for x, y in pts) + "L" + "L".join(f"{x:.1f} {y + offset + broad / 2:.1f}" for x, y in pts[::-1]) + "z"
    return f'<g transform="translate(50 48) rotate(-44)">{path(line, fill, width=.7)}</g>'


T["131610"] = lambda: arms("y", V, 3, "GIÃO - VILA DO CONDE", rising_bar(-8.500, 8.500, S), rising_bar(0, 8.500, B), rising_bar(8.500, 8.500, S), (little_shield(S, path("M-2 -9.800H2V-2H7.800V2H2V10.500L0 11.600L-2 10.500V2H-7.800V-2H-2z", B, width=.4)), 22, 26, 34), (rodizio(G), 72, 80, 38))
T["131611"] = lambda: arms("y", V, 3, "GUILHABREU", (sword(S, G), 50, 34, 58), *pair(cob(G, S), 20, 24, 38), recoloured(bridge_of_campo(), S, G), folds="looped")


def church_with_two_towers():
    """A white front between two towers with spires, black windows and door. 36 wide, 68 high."""
    out = path("M-17 32V-14H17V32z", S, width=.7)
    for s in (-1, 1):
        out += path(f"M{s * 17} -14V-22H{s * 7}V-14z", S, width=.6) + path(f"M{s * 17} -22L{s * 12} -36L{s * 7} -22z", S, width=.55) + path(f"M{s * 12 - 1.8} -15V-18.500C{s * 12 - 1.8} -21 {s * 12 + 1.8} -21 {s * 12 + 1.8} -18.500V-15z", K, width=.3) + path(f"M{s * 7} -12V32M{s * 7} -8H{s * 17}M{s * 7} 6H{s * 17}M{s * 7} 20H{s * 17}", width=.6)
        out += "".join(rect(s * 12 - 1.400, y, 2.800, 4, K, .3) for y in (-4, 10, 24)) + path(f"M{s * 12} -36V-40", line=K, width=.8)
    out += path("M-7 -14V-17H7V-14z", S, width=.5) + path("M-5 -10H-2V2H-5zM-1.500 -10H1.500V2H-1.500zM2 -10H5V2H2z", K, width=.3) + rect(-5, 6, 2.500, 4, K, .3) + rect(2.500, 6, 2.500, 4, K, .3)
    return out + path("M-5 18L0 13L5 18z", S, width=.5) + path("M-3 32V19H3V32z", K, width=.4) + path("M-19 32H19V34.500H-19z", S, width=.5)


def half_mill_wheel():
    """The upper half of a gold water wheel with hooked paddles. 44 wide, 24 high."""
    out = "".join(turned(path("M-2 -14C-1.500 -18 -3 -21 -6 -22C-1 -23 3 -20 2.500 -14z", G, width=.45), a) for a in (-80, -53, -27, 0, 27, 53, 80))
    ring_ = "M-12.500 2A12.500 12.500 0 0 1 12.500 2"
    out += path(ring_, line=K, width=4.400) + path(ring_, line=G, width=3.300)
    return out + "".join(turned(rect(-.8, -11, 1.600, 12, G, .4), a) for a in (-90, -45, 0, 45, 90)) + path("M-3.500 2C-3.500 -3 3.500 -3 3.500 2z", G, width=.45)


def stalk_with_one_cob():
    """White leaves and tassel, a gold cob. 24 wide, 62 high."""
    out = "".join(turned(path("M0 0C-1 -6 -1 -10 0 -13C1 -10 1 -6 0 0z", S, width=.4), a, 0, -20) for a in (-55, -25, 5, 35, 62)) + path("M-1 31V-20H1V31z", S, width=.45)
    for s, y in ((-1, 6), (1, 12), (-1, 16)):
        out += piece(S, [(0, y), (s * 5, y - 9), (s * 10, y - 8), (s * 12, y + 8)], [(s * 12, y + 8), (s * 8, y), (s * 4, y + 1), (0, y + 6)], width=.5)
    return out + f'<g transform="translate(4 -4) rotate(16) scale(.72)">{cob(G, S)}</g>'


T["131612"] = lambda: arms("w", V, 3, "JUNQUEIRA - VILA DO CONDE", (church_with_two_towers(), 50, 38, 66), *pair(stalk_with_one_cob(), 17, 38, 58), (half_mill_wheel(), 50, 88, None, 42), tide(97, [S, B, S], 2.600, 3))
T["131613"] = lambda: arms("y", V, 3, "LABRUGE", path("M50 0L98 126H2z", S, width=.7), *pair(shell(G), 20, 23, 28), (c.ear(V, stalk=20, n=8), 50, 62, 58), tide(95, [B, S, V], 2.200, 3))


def gold_apple_tree():
    """Bare gold boughs with red apples and a few leaves. 72 wide, 54 high."""
    out = tube([(0, 26), (0, 8), (0, -6)], [6, 4.500, 4], G, .6)[0] + "".join(path(f"M0 24L{s * a} {b}", line=G, width=1.500) for s in (-1, 1) for a, b in ((12, 27), (6, 29)))
    fruit, leaves = "", ""
    for s in (-1, 1):
        for pts in ([(0, 2), (s * 12, -8), (s * 24, -8), (s * 35, 2)], [(0, -4), (s * 8, -16), (s * 18, -22)], [(s * 14, -8), (s * 24, -14), (s * 32, -14)]):
            out += tube(pts, [3, 2.200, 1.600, .8][:len(pts)], G, .5)[0]
        leaves += "".join(d.leaf(s * x, y, a if s > 0 else 180 - a, 7, 3, G, .4) for x, y, a in ((35, 2, 40), (18, -22, -50), (32, -14, -20), (28, -5, 60), (12, -20, -100)))
        fruit += "".join(circle(s * x, y, 2.800, R) + f'<circle cx="{s * x}" cy="{y}" r="2.800" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((8, -22), (15, -14), (24, -20), (33, -9), (20, -2), (30, 5), (12, 1), (24, 5), (4, -13)))
    return out + leaves + fruit


T["131614"] = lambda: arms("y", V, 3, "MACIEIRA DA MAIA", (gold_apple_tree(), 50, 28, 52), (stone_bridge([(-21, 13, 22), (21, 13, 22)], 34, 7, S, K, 6), 50, 78, None, 104), tide(97, [S, B, S], 2.200, 4))


def falling_bar(offset, broad, fill, amp=2.600, n=5):
    """A wavy band from the upper left to the lower right."""
    pts = [(-80 + 160 * i / 90, amp * math.sin(math.tau * n * i / 90)) for i in range(91)]
    line = "M" + "L".join(f"{x:.1f} {y + offset - broad / 2:.1f}" for x, y in pts) + "L" + "L".join(f"{x:.1f} {y + offset + broad / 2:.1f}" for x, y in pts[::-1]) + "z"
    return f'<g transform="translate(50 54) rotate(47)">{path(line, fill, width=.7)}</g>'


def seaweed_rake():
    """A gold rake with white teeth on both sides. 42 wide, 54 high."""
    out = "".join(path(f"M{x - 1} -21V-28L{x} -31L{x + 1} -28V-21zM{x - 1} -17L{x - .6} -9L{x} -7L{x + .6} -9L{x + 1} -17z", S, width=.4) for x in range(-18, 19, 6))
    return out + path("M-21 -21.500H21V-16.500H-21z", G, width=.6) + path("M-2.300 -23H2.300V26C2.300 28 -2.300 28 -2.300 26z", G, width=.6)


def gold_flax():
    """A lying twig of flax: gold stem and leaves, two white flowers. 58 wide, 52 high."""
    out = tube([(29, 24), (12, 19), (-6, 14), (-18, 4), (-24, -10)], [4, 3, 2.400, 2, 1.400], G, .5)[0] + tube([(4, 16), (2, 6), (4, -2)], [2, 1.600, 1.200], G, .5)[0] + tube([(-14, 8), (-10, -2), (-11, -8)], [1.600, 1.300, 1], G, .4)[0]
    out += "".join(d.leaf(x, y, a, 15, 3.400, G, .4) for x, y, a in ((14, 20, -150), (20, 22, -60), (-4, 14, 150), (-18, 4, 170), (6, 17, -30), (-22, -2, 60)))
    flower = "".join(turned(path("M0 0C-6 -3 -6 -9 -2.500 -10C-1 -11 1 -11 2.500 -10C6 -9 6 -3 0 0z", S, width=.5), a) for a in range(0, 360, 72)) + circle(0, 0, 1.800, G) + f'<circle r="1.800" fill="none" stroke="{K}" stroke-width=".4"/>'
    return out + d.leaf(-11, -8, -80, 6, 4, G, .4) + group(flower, -24, -15) + group(flower, 5, -4)


T["131616"] = lambda: arms("y", B, 3, "MINDELO", *(falling_bar(6.4 * i - 13, 6.4, S if i % 2 == 0 else V) for i in range(5)), (seaweed_rake(), 75, 36, 52), (gold_flax(), 34, 80, None, 54), folds="looped")


def olive_bunch():
    """Three gold olive twigs with black fruit, tied with a white ribbon. 72 wide, 50 high."""
    out = "".join(c.branch(pts, G, K, G, step=6, long=9.500) for pts in ([(0, 22), (-8, 8), (-26, -4)], [(0, 22), (8, 8), (26, -4)], [(0, 24), (0, 2), (0, -22)]))
    return out + "".join(piece(S, [(0, 14), (s * 12, 19), (s * 24, 15), (s * 34, 9)], [(s * 34, 9), (s * 35, 14), (s * 24, 19)], [(s * 24, 19), (s * 12, 23), (0, 18)], width=.5) for s in (-1, 1))


def thick_millstone():
    """A white millstone half from the side. 24 wide, 30 high."""
    return path("M-3 -15H5C14 -13 14 13 5 15H-3z", S, width=.65) + f'<ellipse cx="-3" cy="0" rx="8.500" ry="15" fill="{S}" stroke="{K}" stroke-width=".7"/>' + rect(-4.500, -3, 3, 6, K, 0)


T["131617"] = lambda: arms("y", R, 3, "MODIVAS", (olive_bunch(), 50, 28, None, 74), (thick_millstone(), 30, 77, 29), (M(thick_millstone()), 70, 77, 29), tide(96, [S, B, S], 2.600, 3))


def gold_boat_with_sail():
    """A gold boat with one large white pointed sail. 70 wide, 82 high."""
    out = path("M-9 28L-7 -20", line=K, width=3) + path("M-9 28L-7 -20", line=G, width=2.200)
    out += piece(S, [(-28, 20), (-16, 2), (0, -20), (18, -46)], [(18, -46), (12, -22), (12, 0), (20, 22)], [(20, 22), (4, 21), (-12, 22), (-28, 20)], width=.7) + path("M-31 23L20 -49", line=K, width=1.300) + strokes([(-8, 18), (-4, 0), (6, -20)], [(6, 19), (4, 0), (10, -20)], width=.5)
    out += piece(G, [(-34, 29), (-18, 33), (4, 33), (24, 31), (36, 27)], [(36, 27), (28, 36), (18, 41)], [(18, 41), (0, 42), (-22, 41)], [(-22, 41), (-30, 36), (-34, 29)], width=.7)
    return out + strokes([(-30, 34), (-8, 37.500), (14, 37), (30, 32)], width=.6) + path("M-14 32.500L-10 27L4 28L2 33M12 32L15 28L22 28L22 31", G, width=.5)


T["131627"] = lambda: arms("w", B, 3, "VILA CHÃ - VILA DO CONDE", *pair(cob(G, S), 13, 21, 38), (gold_boat_with_sail(), 51, 48, 84), tide(88, [S, V, S], 3, 3))


def white_aqueduct(top, foot, spans, broad, brick=4):
    """Arches from side to side that stand from `top` to `foot`; spans: the middles; broad: half of an opening."""
    way = f"M-2 {top}H102V{foot}"
    for x in sorted(spans, reverse=True):
        way += f"H{x + broad}V{top + 6 + broad}A{broad} {broad} 0 0 0 {x - broad} {top + 6 + broad}V{foot}"
    way += "H-2z"
    solid = path(way, S, width=.7)
    lines = path(f"M-2 {top + 3}H102", width=.6)
    piers = [(a + broad, b - broad) for a, b in zip(sorted(spans), sorted(spans)[1:])] + [(-2, min(spans) - broad), (max(spans) + broad, 102)]
    for a, b in piers:
        for i, y in enumerate(range(int(top + 6 + broad), int(foot), brick)):
            lines += path(f"M{a} {y}H{b}" + (f"M{(a + b) / 2 + (1.5 if i % 2 else -1.5):.1f} {y}V{min(foot, y + brick)}" if b - a > 5 else ""), width=.45)
    return solid + lines


T["131628"] = lambda: arms("y", R, 3, "FREGUESIA DE VILA DO CONDE", white_aqueduct(25, 62, [10, 30, 50, 70, 90], 7.500), tide(74, [S, B, S, V, S], 2.600, 3), (tropics_anchor(), 50, 90, 42))


def tropics_anchor():
    """Gold, with a rope around it. 62 wide, 78 high."""
    from tropics import sea_anchor
    return sea_anchor(G, G)


T["131704"] = lambda: arms("r", S, 3, "CANIDELO - VILA NOVA DE GAIA", saltire(R, 12), (cob(G, V), 50, 19, 34), *pair(strawberry(), 15, 53, 27), tide(97, [B, S, V], 2.200, 4))


def gold_torch():
    """A gold torch with a red and gold flame. 16 wide, 40 high."""
    out = piece(R, [(-6, -6), (-8, -12), (-3, -20)], [(-3, -20), (-2, -15), (1, -14)], [(1, -14), (3, -18), (5, -20)], [(5, -20), (8, -12), (6, -6)], [(6, -6), (-6, -6)], width=.5) + path("M-3 -6C-4 -10 -1 -13 0 -12C2 -14 4 -10 3 -6z", G, width=.3)
    return out + path("M-7 -6H7V-3H-7zM-5.500 -3H5.500L4.500 2H-4.500zM-4 2H4L1.300 20H-1.300z", G, width=.55) + path("M0 2V18M-2 2L-.8 18M2 2L.8 18", width=.45)


T["131709"] = lambda: arms("y", V, 4, "MADALENA - VILA NOVA DE GAIA", (gold_torch(), 17, 23, 32), (lyre(G), 80, 21, 28), (c.sun(G, 16), 50, 58, 52), tide(92, [S, V, S], 3, 3))


def silver_olive_twig():
    """A bent white olive twig with gold fruit. 50 wide, 30 high."""
    return c.branch([(25, 14), (10, 10), (-10, 11), (-24, 13)], S, G, S, step=6, long=9) + c.branch([(-2, 11), (-10, 0), (-6, -14)], S, G, S, step=6, long=9)


T["131712"] = lambda: arms("w", B, 3, "OLIVEIRA DO DOURO", (silver_olive_twig(), 50, 21, None, 52), white_aqueduct(40, 90, [4, 34, 64, 94], 10), tide(97, [S, B, S, B], 2.200, 3))


def gold_eagle_with_two_heads():
    from tropics import two_headed_eagle
    return two_headed_eagle(G, G, G)


T["131717"] = lambda: arms("y", B, 4, "S. FÉLIX DA MARINHA", (gold_eagle_with_two_heads(), 50, 28, 44), (c.sun(G, 16, visage=False), 25, 64, 38), (sails(S, G), 75, 64, 38), tide(92, [S, V, S], 3, 3))


def black_rail():
    """The end of a rail. 20 wide, 20 high."""
    return path("M-5.500 -10H5.500C7 -10 7 -5 5.500 -5L2 -3.500V4C3 6 8 6.500 10 7V10H-10V7C-8 6.500 -3 6 -2 4V-3.500L-5.500 -5C-7 -5 -7 -10 -5.500 -10z", K, S, .4)


def red_mallet_and_gouge():
    """Crossed. 34 wide, 34 high."""
    mallet_ = path("M-1.500 22V-12H1.500V22z", R, width=.5) + path("M-8 -13L-7 -23H7L8 -13z", R, width=.55)
    gouge = path("M-2 22V4H2V22z", R, width=.5) + path("M-1.200 4V-16C-1.200 -19 -2.500 -21 -3 -23C0 -21.500 0 -21.500 3 -23C2.500 -21 1.200 -19 1.200 -16V4z", R, width=.5)
    return turned(gouge, 42) + turned(mallet_, -42)


def vair(rows, high, size=20):
    """Bells of silver and blue in rows from the upper edge."""
    out = rect(-2, -2, 104, rows * high + 2, B, .7)
    for r_ in range(rows):
        y = r_ * high
        for x in range(-size, 121, size):
            m = x + (0 if r_ % 2 else size / 2)
            q = size / 4
            out += path(f"M{m - q} {y}H{m + q}V{y + high * .55}L{m + 2 * q} {y + high}H{m - 2 * q}L{m - q} {y + high * .55}z", S, width=.55)
    return out + path("".join(f"M-2 {high * r_}H102" for r_ in range(1, rows + 1)), width=.6)


T["131811"] = lambda: arms("Q ry", G, 4, "UNIÃO DAS FREGUESIAS DE\n=CORONADO (SÃO ROMÃO E SÃO MAMEDE)", vair(2, 17), (red_mallet_and_gouge(), 50, 57, 29), *pair(black_rail(), 17, 57, 19), tide(80, [B, S, B, S, B, S], 3, 3))
T["131806"] = lambda: arms("b", S, 3, "COVELAS - TROFA", (torn_cape(B), 50, 23, 38), (circle(0, 0, 14, R) + f'<circle r="14" fill="none" stroke="{K}" stroke-width=".6"/>' + rect(-2.500, -2.500, 5, 5, S, .5), 50, 67, 40), *pair(cob(G, V), 15, 68, 40), tide(95, [B, S, B], 2.400, 3))


def green_onion():
    """A green onion with its leaves and roots. 18 wide, 28 high."""
    out = "".join(piece(V, [(-1.500, 0), (x * .5, -8), (x, y)], [(x, y), (x * .5 + 1.500, -7), (1.500, 0)], width=.5) for x, y in ((-7, -12), (-2.500, -15), (3, -15), (7, -11)))
    return out + path("M0 -2C3 0 9 2 9 7C9 11 4 12 0 12C-4 12 -9 11 -9 7C-9 2 -3 0 0 -2z", V, width=.6) + path("M0 -1V12M-1 0C-5 3 -6 8 -3 12M1 0C5 3 6 8 3 12", width=.45) + path("M-3 12L-4 15M0 12V16M3 12L4 15", line=V, width=1)


def red_mural_crown():
    """A low red crown of battlements. 42 wide, 16 high."""
    out = path("M-20 8L-21 -4H-17L-16 0H-13L-14 -6H-9L-8 -1H-4V-7H4V-1H8L9 -6H14L13 0H16L17 -4H21L20 8C12 11 -12 11 -20 8z", R, width=.65)
    return out + path("M-20 2C-12 5 12 5 20 2M-19.800 5C-12 8 12 8 19.800 5M-12 3.500V6.500M-4 4.300V7.300M4 4.300V7.300M12 3.500V6.500", line=S, width=.6)


def perched_swallow():
    """A black swallow with a white breast that sits, its wings half open, to the left. 48 wide, 28 high."""
    out = piece(K, [(4, 4), (16, 8), (25, 13)], [(25, 13), (15, 11), (4, 9)], [(4, 9), (4, 4)], width=.6)
    out += piece(K, [(-6, 0), (4, -10), (18, -12), (25, -13)], [(25, -13), (18, -5), (6, 1)], [(6, 1), (-2, 5), (-6, 0)], width=.6) + piece(K, [(-4, 2), (8, 0), (22, -2)], [(22, -2), (12, 6), (0, 7)], [(0, 7), (-4, 2)], width=.6)
    out += piece(S, [(-16, -3), (-12, 4), (-4, 8), (6, 7)], [(6, 7), (0, 0), (-10, -5)], [(-10, -5), (-16, -3)], width=.55)
    out += piece(K, [(-24, -5), (-20, -6), (-17, -9), (-12, -9), (-6, -4), (4, 2)], [(4, 2), (-6, 2), (-14, -1), (-18, -3)], [(-18, -3), (-24, -5)], width=.6)
    return out + circle(-16.500, -6, .7, S) + path("M-6 7V11M-2 8V11.500M-9 11H0", line=K, width=1)


T["131723"] = lambda: arms("w", S, 3, "VILAR DE ANDORINHO", (red_mural_crown(), 50, 17, 16), *pair(green_onion(), 16, 21, 27), path("M34 92L36 82L42 74L43 66L48 60L56 61L62 72L65 82L69 92z", K, S, .5), path("M46 64L44 78L47 90M55 63L53 76L57 90M61 74L60 88", line=S, width=.7), (perched_swallow(), 50, 49, None, 50), tide(87, [B, S, B, S, B, S], 2.200, 4))
