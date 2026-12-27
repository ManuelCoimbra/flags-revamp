"""Flags of the parishes of the district of Porto, drawn from their descriptions in the Diário da República. See parishes.py."""
from parishes_11 import *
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
