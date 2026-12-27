"""Flags of the parishes of the district of Lisbon, drawn from their descriptions in the Diário da República. See parishes.py."""
from shapely.geometry import Point, Polygon

from parishes import *
from charges import lion as heraldic_lion
from draw_towns import crescent
from figures import piece, strokes

T = {}


def sails(cloth=S, frame=S):
    """The sails of a Portuguese windmill: eight spars, a rope around their ends, four cloths. 60 wide."""
    out, at = "", lambda a, r: (r * math.sin(math.radians(a)), -r * math.cos(math.radians(a)))
    edge = K if frame != K else S
    for a in range(0, 360, 90):
        (x1, y1) = at(a, 26)
        out += path(f"M{at(a, 3)[0]:.2f} {at(a, 3)[1]:.2f}L{x1:.2f} {y1:.2f}Q{at(a + 22, 21)[0]:.2f} {at(a + 22, 21)[1]:.2f} {at(a + 45, 19)[0]:.2f} {at(a + 45, 19)[1]:.2f}z", cloth, width=.6)
    ring_ = "M" + "L".join(f"{at(a, 28)[0]:.2f} {at(a, 28)[1]:.2f}" for a in range(0, 360, 45)) + "z"
    spars = "".join(f"M0 0L{at(a, 30)[0]:.2f} {at(a, 30)[1]:.2f}" for a in range(0, 360, 45))
    out += path(ring_, line=edge, width=2.200) + path(ring_, line=frame, width=1.200) + path(spars, line=edge, width=2.700) + path(spars, line=frame, width=1.700)
    return out + circle(0, 0, 3.600, frame) + f'<circle r="3.600" fill="none" stroke="{edge}" stroke-width=".5"/>'


def saltire(fill, broad=17):
    """From corner to corner of the square that the top of the shield makes."""
    return path("M-10 -10L110 110M110 -10L-10 110", line=K, width=broad + 1.400) + path("M-10 -10L110 110M110 -10L-10 110", line=fill, width=broad)


def bezants(*places, r=5, fill=G):
    return "".join(circle(x, y, r, fill) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width=".5"/>' for x, y in places)


def open_book(fill=S, lines=R):
    """Seen from the front, with lines of writing. 40 wide, 24 high."""
    out = path("M-20 -9V11H20V-9z", "#8a9099", width=.6)
    for s in (-1, 1):
        out += path(f"M0 -9C{s * 4} -13 {s * 13} -13 {s * 18} -11V8C{s * 13} 6 {s * 4} 6 0 10z", fill, width=.6)
        out += path("".join(f"M{s * 2.500} {y}C{s * 6} {y - 2.700} {s * 12} {y - 3} {s * 16} {y - 1.800}" for y in (-6.500, -4, -1.500, 1, 3.500, 6)), line=lines, width=.55)
    return out


def hound(fill=G):
    """It lies and looks to the left, its head up and its paws before it. 62 wide, 38 high."""
    out = tube([(24, -5), (31, -3), (32, 1), (25, 1.500)], [3.600, 3, 2.400, 1], fill, .5)[0]
    out += piece(fill, [(-14, -24), (-6, -20), (4, -17), (16, -17), (25, -13), (28, -5), (26, 0)], [(26, 0), (12, 0), (-2, -1), (-16, 0)], [(-16, 0), (-19, -8), (-18, -16), (-14, -24)], width=.6)
    out += piece(fill, [(10, -12), (17, -14), (24, -9), (24, -2), (18, 1), (6, 1), (4, -1), (10, -3), (10, -12)], width=.5)
    for y, x in ((-1.500, -33), (1, -30)):
        out += tube([(-13, -5 + y), (-20, -1 + y), (x, y)], [5.500, 3.800, 3.200], fill, .5)[0]
    out += piece(fill, [(-20, -14), (-20, -22), (-21, -28)], [(-21, -28), (-28, -26.500), (-32, -27), (-32.500, -30), (-28, -32), (-24, -36), (-18, -37), (-13, -34), (-11, -24), (-9, -14)], [(-9, -14), (-14, -10), (-20, -14)], width=.6)
    out += piece(fill, [(-17, -35), (-12, -35), (-9, -29), (-10, -23), (-14, -24), (-16, -29), (-17, -35)], width=.5) + circle(-23.500, -32.500, .9, ink(fill))
    return out + strokes([(-32, -28), (-28, -28.500), (-25, -28)], [(8, -15), (6, -9), (8, -4)], [(-6, -18), (-5, -10), (-7, -4)], line=ink(fill), width=.45)


def closed_crown(fill=G):
    """A king's crown: a band with stones, leaves, and arches that meet under a ball with a cross. 34 wide, 30 high."""
    out = path("M-12 0C-20 -9 -15 -19 0 -19C15 -19 20 -9 12 0C14 -9 10 -14 0 -14C-10 -14 -14 -9 -12 0z", fill, width=.55) + path("M-3 0C-5 -8 -3 -15 0 -19C3 -15 5 -8 3 0z", fill, width=.5)
    for x, k in ((-12, .8), (-6, .85), (0, 1), (6, .85), (12, .8)):
        out += path(f"M{x - 1} 1C{x - 1} -1 {x - 3.500 * k} -1 {x - 3 * k} -3.500C{x - 2 * k} -4 {x - 1.500} -5 {x} -7C{x + 1.500} -5 {x + 2 * k} -4 {x + 3 * k} -3.500C{x + 3.500 * k} -1 {x + 1} -1 {x + 1} 1z", fill, width=.4)
    out += path("M-14 1C-6 4 6 4 14 1L13 7C6 10 -6 10 -13 7z", fill, width=.6) + "".join(circle(x, y, 1, R) for x, y in ((-10, 5), (-5, 6), (0, 6.300), (5, 6), (10, 5)))
    return out + circle(0, -20.500, 2, fill) + path("M-.700 -22.500V-24.500H-2.300V-26H-.700V-28H.700V-26H2.300V-24.500H.700V-22.500z", fill, width=.4)


T["110117"] = lambda: arms("b", S, 3, "UNIÃO DAS FREGUESIAS DE\n=ABRIGADA E CABANAS DE TORRES", saltire(B), bezants((24, 24), (76, 24), (50, 50), (24, 76), (76, 76)), (sails(B, B), 50, 16, 29), *pair(bunch(P, V), 16, 50, 24), (hound(K), 50, 95, 23, 38))
T["110119"] = lambda: arms("w", B, 4, "UNIÃO DAS FREGUESIAS DE ALENQUER\n=(SANTO ESTÊVÃO E TRIANA)", (closed_crown(), 20, 17, 23), (open_book(), 80, 18, 26, 32), (hound(), 50, 53, 37, 62), (turned(key(R), -90), 24, 72, 6, 13), tide(87, [S, B, S, B], 2.600, 4))
T["110106"] = lambda: arms("Q by", B, 3, "CARNOTA", *pair(bunch(G, G), 18, 20, 29), (sails(), 50, 56, 58), *pair(turned(ear(G, stalk=20, n=8), -62) + turned(ear(G, stalk=20, n=8), -44), 27, 87, 31), (bow(G), 50, 101, 15))


def frankish_wall(fill=V, light=S):
    """A low wall between two square towers, with a pointed gate. 90 wide, 46 high."""
    out = d.wall(-24, 24, -23, fill, n=5)
    for x in (-32, 32):
        out += group(path(f"M-13 0L-11.500 -30H11.500L13 0z", fill, width=.6) + courses(-12, 12, -29, 0, fill), x, 0) + group(path("M-13 -30V-44H-9V-40.500H-5V-44H-2V-40.500H2V-44H5V-40.500H9V-44H13V-30z", fill, width=.6) + courses(-12.500, 12.500, -40, -30, fill), x, 0)
        out += "".join(rect(x + u - 1.400, -37.500, 2.800, 5, light, .4) for u in (-6, 6))
    return out + group(d.door(8, 13, light, .5), 0, 0)


T["110114"] = lambda: arms("Q wg", S, 4, "VILA VERDE DOS FRANCOS", (lis(R), 50, 18, 31), (frankish_wall(), 50, 54, 46, 88), (bunch(P, V), 50, 94, 31))


def double_key(fill=V):
    """Its two bits up, and a bow of three lobes below. 28 wide, 62 high."""
    out = path("M-1.900 14V-30H1.900V14z", fill, width=.6)
    for s in (-1, 1):
        out += path(f"M{s * 1.900} -29H{s * 13}V-24H{s * 9.500}V-21H{s * 13}V-12H{s * 9.500}V-15H{s * 5.500}V-10H{s * 1.900}z", fill, width=.6) + rect(s * 6.500 - 1.500, -24.500, 3, 4.500, S, .4)
    out += path("M-3 12H3V15H-3z", fill, width=.5)
    return out + "".join(circle(x, y, 5.600, fill) + f'<circle cx="{x}" cy="{y}" r="5.600" fill="none" stroke="{K}" stroke-width=".6"/>' + circle(x, y, 2.600, S) for x, y in ((-6, 20), (6, 20), (0, 28)))


def bridge_of_alcoentre():
    """One tall pointed arch under a road that rises to its middle. 100 wide, 36 high."""
    shape = "M-51 -10C-26 -42 26 -42 51 -10V2H14C13 -8 8 -20 0 -24C-8 -20 -13 -8 -14 2H-51z"
    lines = "".join(f"M-51 {y}H51" for y in range(-34, 2, 4)) + "".join(f"M{x} {y}V{y + 4}" for j, y in enumerate(range(-38, 0, 4)) for x in range(-49 + 4 * (j % 2), 51, 8))
    return path(shape, R, width=.7) + f'<clipPath id="ba"><path d="{shape}"/></clipPath><g clip-path="url(#ba)">' + path(lines, line=K, width=.45) + "</g>" + path("M-51 -6C-26 -38 26 -38 51 -6", width=.6)


T["110301"] = lambda: arms("Q gw", S, 4, "ALCOENTRE", (M(heraldic_lion(P, R)), 24, 38, 66, 40), (heraldic_lion(P, R), 76, 38, 66, 40), (double_key(), 50, 31, 52), (bridge_of_alcoentre(), 50, 82, 34, 101), tide(95, [B, S, B, S], 1.800, 5), folds="looped")


def bramble():
    """Two boughs of bramble that follow the edge of the shield, their feet crossed below."""
    left = [(54, 113), (38, 110), (20, 100), (9, 84), (7, 60), (7, 34), (8, 12), (24, 7), (44, 9)]
    one = branch(left, V, V, V, "laurel", long=6.500, step=4.500)
    return one + f'<g transform="translate(100 0) scale(-1 1)">{one}</g>'


T["110302"] = lambda: arms("Q pw", S, 3, "AVEIRAS DE BAIXO", bramble(), (heraldic_lion(P, B), 58, 58, 80, 50), (santiago(R, blade=46), 29, 40, 60))


def manueline_portal():
    """Two carved pillars, a lintel of twisted rope that rises in the middle to a shield with a cross. 82 wide, 88 high."""
    out = ""
    for x in (-32, 32):
        out += path(f"M{x - 6} 0V-9H{x - 5}V-46H{x - 9}V-51H{x + 9}V-46H{x + 5}V-9H{x + 6}V0z", S, width=.7) + path(f"M{x - 6} -3H{x + 6}M{x - 6} -6H{x + 6}M{x - 5} -9H{x + 5}M{x - 6} -48.500H{x + 6}", width=.5)
        out += path(f"M{x - 4} -51V-72H{x + 4}V-51z", S, width=.6) + "".join(circle(x, y, 1.700, S) + f'<circle cx="{x}" cy="{y}" r="1.700" fill="none" stroke="{K}" stroke-width=".4"/>' for y in (-55, -59.500, -64, -68.500)) + circle(x, -76, 5, S) + f'<circle cx="{x}" cy="-76" r="5" fill="none" stroke="{K}" stroke-width=".6"/>' + path(f"M{x - 4.500} -78C{x - 1} -76 {x + 1} -76 {x + 4.500} -78M{x} -81V-71", width=.45)
        out += "".join(path(f"M{x - 5} {y}C{x - 1} {y - 4} {x + 1} {y + 1} {x + 5} {y - 3}", width=.4) for y in range(-12, -44, -5))
    line = [(-28, -56), (-24, -62), (-16, -63), (-8, -63), (-3, -68), (0, -74), (3, -68), (8, -63), (16, -63), (24, -62), (28, -56)]
    out += tube(line, [4.500] * 11, S, .6)[0] + "".join(path(f"M{x} {y - 2.200}l2 4.400", width=.5) for x, y in ((-22, -62), (-18, -63), (-14, -63), (-10, -63), (8, -63), (12, -63), (16, -63), (20, -62.500)))
    return out + path("M-6 -88H6V-78C6 -74 3 -72 0 -71C-3 -72 -6 -74 -6 -78z", S, width=.6) + path("M0 -86V-75M-3.500 -82H3.500", line=K, width=2) + path("M0 -85.500V-75.500M-3 -82H3", line=S, width=1)


T["110303"] = lambda: arms("Q wr", R, 4, "AVEIRAS DE CIMA", (manueline_portal(), 50, 53, 95), (bunch(G, S, 2, S), 50, 54, 34))


T["110304"] = lambda: arms("Q gw", G, 3, "AZAMBUJA", (leafy_tree(V, V, None, w=62, high=76, leaves=120, long=8, thick=5), 50, 42, 82), *pair(lis(R), 17, 55, 36), "".join(bar(92 + 5 * i, 5, c, 2.200, 3) for i, c in enumerate((B, S, B))), border=(V, [], 14, 14, 72), folds="looped")


def six_moons():
    """Six crescents in a ring, their horns inwards and touching. 46 wide."""
    return "".join(group(turned(group(crescent(S), 0, 0, 1.050), 180 + a), 13 * math.sin(math.radians(a)), -13 * math.cos(math.radians(a))) for a in range(0, 360, 60))


T["110310"] = lambda: arms("Q bw", B, 4, "UNIÃO DAS FREGUESIAS DE MANIQUE DO\n=INTENDENTE, VILA NOVA DE SÃO PEDRO E MAÇUSSA", saltire(S, 9) + rect(-2, 45.500, 104, 9, S, 1) + path("M-10 -10L110 110M110 -10L-10 110", line=S, width=9), (sails(K, S), 50, 19, 31), *pair(bunch(S, G), 12, 37, 17), *pair(bunch(S, G), 12, 66, 17), (six_moons(), 50, 95, 33))


def tree_of_paradise():
    """A round crown full of gold fruit and leaves, roots like snakes, and an old crown around its stem. 74 wide, 108 high."""
    out = "".join(tube([(0, -24), (s * 3, -12), (s * 14, -6), (s * 26, -8), (s * 34, 0 + e)], [8, 6, 4, 3, .8], V, .5)[0] + tube([(0, -22), (s * 5, -8), (s * 12, 2), (s * 22, 6 + e)], [6, 5, 3, .8], V, .5)[0] for s, e in ((-1, 2), (1, 0)))
    out += tube([(0, -20), (1, -4), (-2, 8)], [7, 4, .8], V, .5)[0]
    out += path("M-6 -20C-5 -34 -6 -44 -14 -58H14C6 -44 5 -34 6 -20z", V, width=.6) + strokes([(-2, -22), (-1, -40), (-6, -56)], [(2, -22), (1, -40), (6, -56)], [(0, -22), (0, -56), (0, -57)], line="#c9a227", width=.8)
    out += f'<ellipse cx="0" cy="-78" rx="35" ry="27" fill="{V}" stroke="{K}" stroke-width=".7"/>'
    r = random.Random(8)
    for x, y in spots(106, 80, 96, seed=8):
        if r.random() < .42:
            out += circle(x, y - 78, 2.600, G) + f'<circle cx="{x:.1f}" cy="{y - 78:.1f}" r="2.600" fill="none" stroke="{K}" stroke-width=".4"/>'
        else:
            out += f'<g transform="translate({x:.1f} {y - 78:.1f}) rotate({r.randrange(360)})">' + path("M-4 0C-1.500 -2 1.500 -2 4 0C1.500 2 -1.500 2 -4 0z", G if r.random() < .5 else V, width=.4) + "</g>"
    return out + path("M-9 -36L-10 -46L-5.500 -40.500L0 -48L5.500 -40.500L10 -46L9 -36C4 -33.500 -4 -33.500 -9 -36z", G, width=.6)


T["110306"] = lambda: arms("Q wp", S, 3, "VALE DO PARAÍSO", (tree_of_paradise(), 50, 57, 106), *pair(bunch(P, V), 18, 62, 28))
def cross_with_lilies(fill=S, inner=B):
    """Its arms end in broad lilies, and a line of the field runs through it. 100 wide."""
    arm = path("M-7 0V-26H7V0z", fill, width=.7)
    arm += path("M-7 -26C-7 -31 -10 -32 -12 -30C-10 -27 -12 -23.500 -16 -23.500C-22 -24 -23 -33 -18 -37C-13 -40 -7.500 -38 -5 -36C-6 -42 -3 -46 0 -50C3 -46 6 -42 5 -36C7.500 -38 13 -40 18 -37C23 -33 22 -24 16 -23.500C12 -23.500 10 -27 12 -30C10 -32 7 -31 7 -26z", fill, width=.7)
    arms_ = "".join(turned(arm, a) for a in (0, 90, 180, 270))
    return arms_ + path("M-6.500 -6.500H6.500V6.500H-6.500z", fill, width=0) + path("M-2.600 -31H2.600V-2.600H31V2.600H2.600V31H-2.600V2.600H-31V-2.600H-2.600z", inner, width=.6)


T["110307"] = lambda: arms("Q bw", B, 4, "VILA NOVA DA RAINHA - AZAMBUJA", *pair(lis(G), 24, 19, 20), *pair(lis(G), 26, 62, 18), (cross_with_lilies(), 50, 42, 76), (f'<g transform="scale(1.350 1)">{wings_joined()}</g>', 50, 92, 36, 88))


def pear(fill=R):
    """One, with a stalk and a leaf. 22 wide, 34 high."""
    out = path("M0 -9C3.500 -9 4.500 -5 6 -1C8 3 10.500 6 10.500 11C10.500 17 5 19 0 18C-5 19 -10.500 17 -10.500 11C-10.500 6 -8 3 -6 -1C-4.500 -5 -3.500 -9 0 -9z", fill, width=.6)
    return out + path("M0 -8.500C0 -12 .5 -14 2 -16", line=V, width=1.400) + path("M1 -12C4 -17 9 -17 13 -14C10 -10.500 5 -10 1 -12z", V, width=.5) + path("M1 -12C5 -14 9 -14.500 13 -14", width=.35)


def felling_axe():
    """Black, on a red shaft, its edge to the left. 18 wide, 40 high."""
    return path("M-1.500 -18H1.500V20H-1.500z", R, width=.6) + path("M3 -15V-8H-3C-7 -8 -10 -6 -13 -3C-14.500 -8 -14.500 -14 -13 -19C-10 -16.500 -7 -15 -3 -15z", K, K, .4)


T["110411"] = lambda: arms("Q gw", S, 4, "UNIÃO DAS FREGUESIAS DO CADAVAL E PÊRO MONIZ", *pair(bunch(G, V), 17, 17, 28), (stone_pine(), 50, 50, 58, 52), (M(felling_axe()), 27, 67, 28), (felling_axe(), 73, 67, 28), (pear(), 50, 98, 27))


def hill_of_fruit():
    """A steep green hill sown with silver grapes and gold pears."""
    shape = "M6 122C22 104 32 80 37 66C41 53 59 53 63 66C68 80 78 104 94 122z"
    seeds = [(50, 63, 1), (43, 73, 0), (57, 73, 0), (50, 83, 0), (38, 84, 1), (62, 84, 1), (31, 95, 0), (44, 95, 1), (56, 95, 1), (69, 95, 0), (24, 107, 1), (37, 107, 0), (50, 107, 0), (63, 107, 0), (76, 107, 1), (44, 117, 1), (57, 117, 1)]
    out = path(shape, V, width=.7)
    return out + "".join(group(pear(G), x, y, .27) if pear_ else group(bunch(S, S, 1), x, y - 2, .3) for x, y, pear_ in seeds)


T["110413"] = lambda: arms("Q yr", G, 3, "UNIÃO DAS FREGUESIAS DE PAINHO E FIGUEIROS", hill_of_fruit(), (wings_flat(), 50, 39, 28, 62), *[(turned(branch([(0, 14), (1, 0), (0, -14)], V, K, V, "olive", long=9), a), x, y, h) for x, y, a, h in ((50, 10, 90, 12), (12, 17, 12, 27), (88, 17, -12, 27), (11, 62, 4, 32), (89, 62, -4, 32))])


def wings_flat():
    """Two blue wings, spread low and joined. 70 wide, 28 high."""
    out = ""
    for s in (-1, 1):
        for i in range(11):
            a = i / 10
            x, y = s * (5 + 22 * a), 2 - 13 * math.sin(a * 1.900)
            out += f'<g transform="translate({x:.2f} {y:.2f}) rotate({s * (172 - 88 * a):.1f})">' + path(f"M-1.800 1C-2 {-6 - 6 * a:.1f} -1 {-9 - 8 * a:.1f} 0 {-10 - 9 * a:.1f}C1.500 {-8 - 7 * a:.1f} 2 {-5 - 5 * a:.1f} 1.800 1z", B, width=.4) + "</g>"
        out += piece(B, [(0, 10), (s * 4, 4), (s * 8, -4), (s * 14, -12), (s * 22, -15), (s * 32, -13)], [(s * 32, -13), (s * 24, -9), (s * 16, -4), (s * 9, 5), (0, 12)], width=.6)
    return out


# ---------------------------------------------------------------- Loures, Lourinhã, Lisbon

T["110803"] = lambda: arms("Q wg", V, 4, "MOITA DOS FERREIROS", (rose(G, B, G), 50, 19, 28), *pair(sails(S, K), 26, 54, 43, False), (bunch(P, G), 50, 94, 31))
T["110731"] = lambda: arms("r", S, 4, "UNIÃO DAS FREGUESIAS DE CAMARATE, UNHOS E APELAÇÃO", "".join(bar(46 + 5 * i, 5, c, 2.200, 4) for i, c in enumerate((B, S, B, S, B))), (cross_fleury(R, long=13, slim=2.200, inner=S), 50, 22, 36), (sails(R, K), 50, 94, 38))


def aqueduct():
    """From side to side: round arches on pillars, a small door above each pillar. 104 wide, 38 high."""
    line = "M-54 -38H54V-19C53 -26 47 -26 46 -19V0H33V-19C32 -27 20 -27 19 -19V0H6.500V-19C5.500 -27 -5.500 -27 -6.500 -19V0H-19V-19C-20 -27 -32 -27 -33 -19V0H-46V-19C-47 -26 -53 -26 -54 -19z"
    out = path(line, G, width=.7) + path("M-54 -35H54", width=.45)
    for x in (-39.500, -12.750, 12.750, 39.500):
        out += path(f"M{x - 7.300} -20.500H{x + 7.300}V-18H{x - 7.300}z", G, width=.5) + group(d.door(4.500, 8, K, .3), x, -24)
    return out


T["110729"] = lambda: arms("y", V, 3, "UNIÃO DAS FREGUESIAS DE SANTO ANTÃO E SÃO JULIÃO DO TOJAL", (aqueduct(), 50, 45, None, 104), tide(74, [S, B, S, B, S, B], 1.900, 5))


def compass_rose(fill=R):
    out = ""
    for a in (45, 135, 225, 315, 0, 90, 180, 270):
        long = 20 if a % 90 == 0 else 13
        out += turned(path(f"M0 {-long}L3 -3.500L0 0z", fill, width=.5) + path(f"M0 {-long}L-3 -3.500L0 0z", S, width=.5), a)
    return out


def canoe_of_tejo():
    """A long low black boat under one tall leaning red sail. 66 wide, 72 high."""
    out = piece(R, [(12, -72), (-2, -48), (-14, -26), (-26, -6)], [(-26, -6), (-6, -5), (10, -6), (29, -8)], [(29, -8), (22, -26), (19, -48), (12, -72)], width=.7)
    out += path("M-1 -4L8 -52L9.500 -52L1.500 -4z", K, width=.3) + path("M13 -73L-27 -5", line=K, width=1.500)
    out += path("M-32 -7C-20 -4 14 -4 34 -9C33 -3 30 1 26 3H-24C-29 1 -31 -3 -32 -7z", K, width=.5) + path("M-30 -4C-18 -1 14 -1 32 -5.500", line=G, width=.8)
    return out + path("M30 -8L36 -13", line=K, width=1.800)


def globe_of_rings(fill=R):
    return f'<circle r="13" fill="none" stroke="{fill}" stroke-width="2.600"/>' + path("M-13 -5H13M-13 5H13M0 -13V13M-7 -11C-10 -4 -10 4 -7 11M7 -11C10 -4 10 4 7 11M-12 -6L12 7", line=fill, width=1.500)


T["110662"] = lambda: arms("Q wr", S, 4, "PARQUE DAS NAÇÕES", (globe_of_rings(), 21, 20, 31), (compass_rose(), 78, 20, 33), (canoe_of_tejo(), 50, 61, 68), tide(92, [B, S, B], 2.400, 3), folds="looped")


def cord_of_francis():
    """The knotted cord of Saint Francis along the edge of the shield: gold above, green below, tied in a knot at the foot."""
    out = ""
    for line, fill in (([(50, 5), (28, 5), (6, 5), (6, 28), (6, 50)], G), ([(6, 50), (6, 66), (10, 84), (24, 96), (40, 103), (58, 109), (72, 105)], V)):
        for s in (1, -1):
            pts = [(50 + s * (x - 50), y) for x, y in line]
            dd = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in figures.soft(pts))
            out += path(dd, line=K, width=3.600) + path(dd, line=fill, width=2.700) + path(dd, line=K, width=2.700, more=' stroke-dasharray=".5 1.900"')
    return out + "".join(group(path("M-4 -2.500H4V2.500H-4z", c, width=.6) + path("M-1.500 -2.500V2.500M1.500 -2.500V2.500", width=.4), x, y) for x, y, c in ((50, 5, G), (28, 5, G), (72, 5, G), (30, 99, V), (70, 99, V)))


T["110664"] = lambda: arms("Q wg", V, 4, "SANTA CLARA - LISBOA", d.wall(-2, 102, 52, G, n=7, foot=124), (branch([(24, 38), (40, 34), (58, 31), (78, 35)], S, P, S, "laurel", long=9, step=8), 50, 32, 22, 54), (branch([(78, 66), (62, 80), (44, 84), (26, 83)], V, P, V, "laurel", long=10, step=8), 50, 75, 24, 56), cord_of_francis())


def cross_of_acorns(fill=S):
    """A Greek cross whose arms each carry three acorns. 80 wide."""
    out = ""
    for a in (0, 90, 180, 270):
        out += turned("".join(group(turned(acorn(fill, fill, 1.900), t), x, y) for x, y, t in ((-7.500, -29, -90), (7.500, -29, 90), (0, -35, 0))) + path("M-5.500 0V-32H5.500V0z", fill, width=.7), a)
    return out + path("M-5.200 -5.200H5.200V5.200H-5.200z", fill, width=0)


def lilies_of_antonio():
    out = []
    for sx in (-1, 1):
        for x, y in ((25, -17), (18, -30), (32, -30)):
            out.append((lis(S), 50 + sx * x, 51 + y, 12))
        for x, y in ((18, 17), (32, 17), (25, 30)):
            out.append((lis(S), 50 + sx * x, 51 + y, 12))
    return out


T["110666"] = lambda: arms("Q wk", K, 4, "SANTO ANTÓNIO - LISBOA", (cross_of_acorns(), 50, 51, 84), *lilies_of_antonio())


# ---------------------------------------------------------------- Mafra, Oeiras

def chain(points, fill=K, step=6.500, n=0):
    """Links along a straight line from the first point to the second."""
    (x0, y0), (x1, y1) = points
    long, a = math.hypot(x1 - x0, y1 - y0), math.degrees(math.atan2(y1 - y0, x1 - x0))
    out = ""
    for i in range(round(long / step)):
        c = (i + .5) * step
        shape = f"M{c - 3.900} 0C{c - 3.900} -2.600 {c + 3.900} -2.600 {c + 3.900} 0C{c + 3.900} 2.600 {c - 3.900} 2.600 {c - 3.900} 0z" if i % 2 == 0 else f"M{c - 3.700} 0H{c + 3.700}"
        out += path(shape, line=fill, width=1.500 if i % 2 == 0 else 2)
    return f'<g transform="translate({x0} {y0}) rotate({a:.1f})">{out}</g>'


def broken_chains():
    out = ""
    for a in (-52, 52, 128, -128):
        x, y = 42 * math.cos(math.radians(a)), 42 * math.sin(math.radians(a))
        out += chain([(3 * math.cos(math.radians(a)), 3 * math.sin(math.radians(a))), (x, y)])
        out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})">' + path("M-1 -1.500C2 -7 9 -8 13 -4L10 -2C8 -4 5 -4 4 -1zM-1 1.500C2 7 8 8 12 6L10 3C8 4 5 4 4 1z", K, width=.4) + circle(0, 0, 2.600, K) + "</g>"
    return out + f'<circle r="4" fill="none" stroke="{K}" stroke-width="2"/>'


def strawberry():
    out = path("M0 -4C7 -8 11 -3 10 3C8 11 3 16 0 17C-3 16 -8 11 -10 3C-11 -3 -7 -8 0 -4z", R, width=.6)
    out += "".join(path(f"M{x} {y}l.700 1.500l-.700 .600l-.700 -.600z", S, width=.2) for x, y in ((-5, 0), (0, 0), (5, 0), (-3, 4), (3, 4), (-5.500, 5), (5.500, 5), (0, 8), (-3, 9.500), (3, 9.500), (0, 12.500)))
    for a in (-75, -38, 0, 38, 75):
        out += f'<g transform="translate(0 -4.500) rotate({a})">' + path("M0 0C-3 -2 -2.500 -6 0 -9C2.500 -6 3 -2 0 0z", V, width=.4) + "</g>"
    for s in (-1, 1):
        out += f'<g transform="translate({s * 8} -9) rotate({s * 68})">' + path("M0 5C-5 2 -5 -5 0 -9C5 -5 5 2 0 5zM0 5V-7", V, width=.45) + "</g>"
    return out


T["110918"] = lambda: arms("Q ry", G, 4, "UNIÃO DAS FREGUESIAS DE\n=AZUEIRA E SOBRAL DA ABELHEIRA", (broken_chains(), 50, 53, 82), (turned(branch([(0, 12), (0, 0), (0, -12)], V, K, V, "olive", long=9, step=4), 0), 50, 18, 32), *pair(bunch(P, V), 17, 57, 25), (strawberry(), 50, 94, 26))


def mitre(fill=G, lining=R):
    """With a cross of stones, and its two ribbons spread. 34 wide, 38 high."""
    out = ""
    for s in (-1, 1):
        out += path(f"M{s * 3} 4C{s * 9} 3 {s * 8} 9 {s * 17} 8V14C{s * 8} 15 {s * 8} 8 {s * 2} 9z", fill, width=.5) + path(f"M{s * 17} 8V14L{s * 19.500} 13.500M{s * 17} 10H{s * 19.500}M{s * 17} 12H{s * 19.500}M{s * 17} 8H{s * 19.500}", line=fill, width=.7)
    out += path("M-9 0C-13 -10 -8 -20 0 -25C8 -20 13 -10 9 0z", lining, width=.6) + path("M-9 0C-12 -9 -8 -17 0 -21C8 -17 12 -9 9 0C4 2.500 -4 2.500 -9 0z", fill, width=.6)
    out += path("M-1.500 1.500V-19.500M1.500 1.500V-19.500M-10.300 -5C-4 -3 4 -3 10.300 -5M-9.500 -1.500C-4 .500 4 .500 9.500 -1.500", width=.45)
    return out + "".join(circle(x, y, 1, R) for x, y in ((0, -16), (0, -11), (0, -6.500), (-5.500, -9), (5.500, -9), (-6, -2.300), (0, -1.500), (6, -2.300)))


def open_royal_crown(fill=G):
    """A band with stones and five leaves, seen a little from above. 34 wide, 18 high."""
    out = path("M-15 0C-14 -5 14 -5 15 0V3C8 7 -8 7 -15 3z", fill, width=.6)
    for x, k in ((-15, .8), (-8, .95), (0, 1.100), (8, .95), (15, .8)):
        out += path(f"M{x - 1} 1C{x - 1} -3 {x - 5 * k} -2 {x - 4 * k} -6C{x - 3 * k} -7 {x - 2} -7 {x} -11C{x + 2} -7 {x + 3 * k} -7 {x + 4 * k} -6C{x + 5 * k} -2 {x + 1} -3 {x + 1} 1z", fill, width=.45)
    return out + "".join(circle(x, 3.800 - abs(x) * .1, 1.100, R) for x in (-10, -5, 0, 5, 10))


def rosary():
    """Gold beads along the edge of the shield, from both sides to a stone and down to a cross."""
    bead = lambda x, y, r: circle(x, y, r, G) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="{K}" stroke-width=".4"/>'
    out = ""
    left = [(50, 6), (10, 6), (10, 68), (14, 84), (24, 97), (36, 105), (41, 96), (46, 84), (50, 76)]
    seg, total = [], 0
    for (x0, y0), (x1, y1) in zip(left, left[1:]):
        seg.append((total, x0, y0, x1, y1, math.hypot(x1 - x0, y1 - y0)))
        total += seg[-1][-1]
    n = 58
    for i in range(n):
        at = total * i / (n - 1)
        s = [q for q in seg if q[0] <= at][-1]
        k = (at - s[0]) / s[5]
        x, y = s[1] + (s[3] - s[1]) * k, s[2] + (s[4] - s[2]) * k
        for u in ((x, 100 - x) if abs(x - 50) > .5 else (x,)):
            out += bead(u, y, 2.300 if i % 11 == 5 else 1.350)
    out += path("M46 74H54L50 81z", G, width=.6) + "".join(bead(50, y, 1.350) for y in (84, 88, 92, 96))
    return out + path("M48.800 98H51.200V102H55V104.400H51.200V112H48.800V104.400H45V102H48.800z", G, width=.5)


T["110919"] = lambda: arms("Q wg", V, 4, "UNIÃO DAS FREGUESIAS DE ENXARA DO BISPO,\n=GRADIL E VILA FRANCA DO ROSÁRIO", rosary(), (mitre(), 34, 41, 31), (open_royal_crown(), 71, 31, 12), (d.crescent(S), 71, 49, 18))


def bell(fill=G, clapper=K):
    return path("M-6 0C-4 -3 -4 -7 -3.500 -10C-2.500 -13 2.500 -13 3.500 -10C4 -7 4 -3 6 0z", fill, width=.5) + path("M-4.700 -2H4.700M-1.200 -12.500V-15H1.200V-12.500", line=K, width=.6) + circle(0, 1.300, 1.500, clapper)


def bell_tower():
    """A white tower with a bell in its window, four small spires and an onion top with a cock. 30 wide, 58 high."""
    out = path("M-12 0V-28H12V0z", S, width=.6) + path("M-14 -28H14V-31H-14zM-13 0H13V-2.500H-13zM-12 -16H12", S, width=.5)
    out += group(d.door(10, 17, B, .5), 0, -6) + group(bell(), 0, -8, .62)
    for x in (-12, 12):
        out += path(f"M{x - 2} -31V-34H{x + 2}V-31zM{x - 1.500} -34L{x} -40L{x + 1.500} -34z", S, width=.45) + circle(x, -40.500, 1.100, S)
    out += path("M-7 -31V-38H7V-31zM-8 -38H8V-40H-8zM-6 -40C-7 -45 -3 -46 -2 -50H2C3 -46 7 -45 6 -40z", S, width=.5) + group(d.door(4, 5, B, .4), 0, -31.500)
    return out + path("M0 -50V-58M-2.500 -55.500H2.500", line=S, width=1.200) + "".join(path(f"M{s * 12} -10H{s * 7}M{s * 12} -21H{s * 7}", width=.35) for s in (-1, 1))


def round_bridge(water=S):
    """One round arch of stone from side to side, its road rising to the middle. 104 wide, 34 high."""
    out = path("M-52 -14C-24 -36 24 -36 52 -14V6H25C24 -12 12 -21 0 -21C-12 -21 -24 -12 -25 6H-52z", S, width=.7)
    out += "".join(path(f"M{22.500 * math.cos(math.radians(a)):.1f} {4 - 24 * math.sin(math.radians(a)):.1f}L{28 * math.cos(math.radians(a)):.1f} {4 - 30 * math.sin(math.radians(a)):.1f}", width=.6) for a in range(10, 176, 10))
    out += path("M-52 -10C-24 -32 24 -32 52 -10M29 6C27 -16 12 -26 0 -26C-12 -26 -27 -16 -29 6", width=.6)
    return out + "".join(path(f"M{s * 52} {y}H{s * 30}M{s * (38 + 7 * (j % 2))} {y}V{y + 5}M{s * 51} {y}V{y + 5}", width=.45) for s in (-1, 1) for j, y in enumerate((-9, -4, 1)))


T["110920"] = lambda: arms("Q wb", B, 4, "UNIÃO DAS FREGUESIAS DE\n=IGREJA NOVA E CHELEIROS", (bell_tower(), 50, 40, 68), *pair(sails(S, G), 16, 18, 27), (round_bridge(), 50, 87, None, 104), tide(97, [S, B, S], 2.200, 3))


def chapel_bell():
    """The belfry of Santo Estêvão das Galés, blue with white joints, a black bell in its opening. 28 wide, 52 high."""
    out = path("M-11 0V-3H-10V-27H-12V-30H12V-27H10V-3H11V0z", B, width=.6) + d.stones(-9.500, 9.500, -27, -3, step=4, brick=6, line=S, width=.45)
    out += group(d.door(9, 16, G, .5), 0, -7) + group(tint(bell(K, R)), 0, -9.500, .62)
    out += path("M-10 -30C-9 -34 -5 -34 -4 -38H4C5 -34 9 -34 10 -30zM-3 -38V-41H3V-38z", B, width=.6) + path("M-9 -31.500H9", line=S, width=.5)
    return out + "".join(path(f"M{x - 1.300} -30L{x} -37L{x + 1.300} -30z", B, width=.4) + circle(x, -37.500, 1.200, B) for x in (-10.500, 10.500)) + path("M-.900 -41V-45H-3.500V-47H-.900V-51H.900V-47H3.500V-45H.900V-41z", B, width=.35)


T["110922"] = lambda: arms("b", G, 3, "UNIÃO DAS FREGUESIAS DE VENDA DO PINHEIRO E SANTO ESTÊVÃO DAS GALÉS", *pair(leafy_tree(V, V, G, w=34, high=66, leaves=70, long=9, thick=4), 19, 36, 60), (chapel_bell(), 50, 51, 64), tide(91, [B, S, B, S], 2.300, 4))


def mother_of_water():
    """A white tower with six sides under a round roof with a lantern. 30 wide, 46 high."""
    out = path("M-13 -4V-20L-6 -23H6L13 -20V-4L6 0H-6z", S, width=.6) + path("M-6 0V-23M6 0V-23", width=.5) + path("M-15 -20L-7 -23.500H7L15 -20L14 -23L7 -26.500H-7L-14 -23z", S, width=.55)
    out += path("M-12 -24C-9 -31 -4 -32 -3 -33H3C4 -32 9 -31 12 -24L6.500 -26.500H-6.500z", S, width=.55) + path("M-3 -33V-38H3V-33zM-4 -38H4L2 -41H-2zM-1 -41V-45H1V-41z", S, width=.45) + rect(-1.200, -37, 2.400, 3.500, K)
    return out + rect(-2.200, -15.500, 4.400, 6, S, .5) + rect(-1.100, -14.500, 2.200, 4, K) + "".join(path(f"M{s * 8.500} -14.500L{s * 11} -13.500V-9.500L{s * 8.500} -10.500z", K, S, .6) for s in (-1, 1))


def heart(fill=R):
    return path("M0 16C-7 10 -14 4 -14 -4C-14 -12 -4 -14 0 -7C4 -14 14 -12 14 -4C14 4 7 10 0 16z", fill, width=.7)


T["111013"] = lambda: arms("Q yb", B, 4, "UNIÃO DAS FREGUESIAS DE\n=CARNAXIDE E QUEIJAS", *pair(sails(G, S), 18, 20, 31), (mother_of_water(), 50, 47, 51), hills((50, 80, 52)).replace(V, G), (heart(), 50, 101, 24), (tint(closed_crown(B)), 50, 85, 14))


# ---------------------------------------------------------------- Sobral de Monte Agraço, Sintra, Torres Vedras, Vila Franca de Xira

def boot(fill=G):
    """Low, its pointed toe to the right and up. 28 wide, 26 high."""
    return path("M-14 -14C-10 -15 -7 -16 -5 -16C-5 -10 -4 -5 2 -3C8 -3 10 -9 12 -16C15 -10 17 -2 13 3C5 5 -8 5 -13 4C-14 -2 -13 -8 -14 -14z", fill, width=.6) + path("M-13 1.500C-6 3 6 3 14 .500", width=.45)


T["111202"] = lambda: arms("w", V, 3, "SAPATARIA - SOBRAL DE MONTE AGRAÇO", *pair(M(boot()), 18, 16, 22), (sails(S, G), 50, 55, 62), tide(90, [S, B, S, B], 2.300, 4))


def greyhound(fill=G, collar_=R):
    """It stands up and looks to the right, a red collar around its neck. 34 wide, 50 high."""
    out = tube([(-9, -14), (-16, -12), (-19, -18), (-17, -25)], [2.200, 1.700, 1.400, .7], fill, .5)[0]
    for a, b, c in (((-5, -15), (-10, -8), (-11, 0)), ((-2, -15), (4, -8), (2, 0))):
        out += tube([a, b, c], [7, 3.200, 2], fill, .55)[0] + path(f"M{c[0] - 1.200} -1L{c[0] + 5} 0V1.200H{c[0] - 1.500}z", fill, width=.4)
    for a, b, c in (((4, -32), (11, -31), (14, -36)), ((4, -29), (11, -26), (16, -29))):
        out += tube([a, b, c], [4.500, 2.700, 1.900], fill, .5)[0] + path(f"M{c[0] - 1.200} {c[1] + .5}L{c[0]} {c[1] - 3}L{c[0] + 2.500} {c[1] - 1.500}L{c[0] + 1.200} {c[1] + 1.200}z", fill, width=.4)
    out += piece(fill, [(-9, -13), (-9, -19), (-4, -28), (-1, -36)], [(-1, -36), (3, -36), (7, -32), (6, -26), (2, -21), (3, -15)], [(3, -15), (-3, -11), (-9, -13)], width=.6)
    out += piece(fill, [(-2, -34), (-1, -40), (1, -45)], [(1, -45), (5, -48), (10, -46.500), (17, -45)], [(17, -45), (17, -42.500), (10, -41.500), (6, -39), (5, -34)], [(5, -34), (-2, -34)], width=.6)
    out += piece(fill, [(2, -46), (-3, -48), (-7, -45), (-2, -43), (3, -43)], width=.45) + circle(8, -45, .8, K)
    return out + path("M-2 -38.500L6 -37.500L5.700 -34.700L-2.300 -35.700z", collar_, width=.5)


T["111203"] = lambda: arms("w", B, 3, "FREGUESIA DE SOBRAL DE MONTE AGRAÇO", (lis(S), 50, 24, 31), *pair(turned(greyhound(), 14), 29, 68, 47))


def nail(fill=S):
    """Its head up. 9 wide, 66 high."""
    return path("M-1.800 -30H1.800L.5 34H-.5z", fill, width=.6) + path("M-4.500 -28L-3.500 -33L0 -35L3.500 -33L4.500 -28L0 -26.500z", fill, width=.6)


T["111201"] = lambda: arms("y", B, 3, "SANTO QUINTINO", (turned(nail(), 48), 50, 67, None, 62), (turned(nail(), -48), 50, 67, None, 62), (figures.open_crown(), 50, 25, 32, 62))


def wavy_saltire():
    """Four silver lines that wave from the corners and turn away from each other in the middle."""
    out = ""
    line = [(9, -4), (13, 8), (24, 13), (28, 25), (38, 30), (43, 42), (50, 46), (57, 42), (62, 30), (72, 25), (76, 13), (87, 8), (91, -4)]
    side = [(-4, 9), (8, 12), (13, 23), (25, 27), (30, 38), (40, 43), (44, 50), (40, 57), (30, 62), (25, 73), (13, 77), (8, 88), (-4, 91)]
    for pts in (line, [(x, 100 - y) for x, y in line], side, [(100 - x, y) for x, y in side]):
        dd = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in figures.soft(pts))
        out += path(dd, line=K, width=4.600) + path(dd, line=PALE, width=3.500)
    return out


T["111102"] = lambda: arms("Q by", B, 4, "ALGUEIRÃO - MEM MARTINS", wavy_saltire(), (d.crescent(S), 50, 27, 17), (star(5, G, 8), 50, 11, 15), (sails(S, G), 16, 50, 26), (turned(sword(S, G), 45), 84, 50, None, 22), (turned(sword(S, G), -45), 84, 50, None, 22))


T["111108"] = lambda: arms("Q by", S, 4, "RIO DE MOURO", tide(0, [S, B] * 5, 4, 3), path("M-6 -12H30L106 90V130H88L-6 18z", R, width=.8), *[(turned(d.crescent(G), -40), x, y, 31) for x, y in ((21, 21), (47, 54), (73, 87))], folds="looped")


def brick_ground():
    out = path("M-2 76H102V124H-2z", R, width=.8)
    return out + path("M-2 88H102M-2 100H102M-2 112H102" + "".join(f"M{x} {y}V{y + 12}" for j, y in enumerate((76, 88, 100, 112)) for x in range(8 + 13 * (j % 2), 102, 26)), line=S, width=1.700)


def great_oak():
    """A green tree with a thick stem and few boughs. 60 wide, 74 high."""
    out = path("M-9 0C-5 -10 -5 -20 -9 -30L-2 -29L0 -20L3 -31L9 -30C5 -20 5 -10 9 0z", V, width=.7)
    return out + group(crown_of_leaves(60, 46, V, seed=4, lobes=11, tufts=0), 0, -50) + strokes([(-5, -30), (-12, -38), (-20, -42)], [(-1, -30), (-2, -44), (-8, -56)], [(3, -30), (8, -42), (18, -46)], [(1, -32), (6, -50), (4, -60)], [(-14, -40), (-16, -46), (-14, -51)], width=.7)


T["111322"] = lambda: arms("Q rw", S, 4, "UNIÃO DAS FREGUESIAS DE\n=CAMPELOS E OUTEIRO DA CABEÇA", (great_oak(), 50, 42, 72), brick_ground(), rect(47.200, 20, 5.600, 92, PALE, .7) + f'<ellipse cx="50" cy="19" rx="6.500" ry="3.200" fill="{PALE}" stroke="{K}" stroke-width=".7"/><ellipse cx="50" cy="112" rx="4" ry="2" fill="{PALE}" stroke="{K}" stroke-width=".7"/>')
T["111323"] = lambda: arms("w", B, 3, "UNIÃO DAS FREGUESIAS DE CARVOEIRA E CARMÕES", (sails(S, G), 50, 41, 37), *pair(vine([(20, 78), (24, 62), (14, 50), (20, 34), (13, 18)], G, S, S, bunches=(.15, .5, .85), size=.8), 17, 38, 62), ("".join(turned(ear(G, stalk=10, n=8), a) for a in (-62, 62, 0)), 50, 91, 38))


def chair():
    """The chair of Peter: red with gold edges, a triple cross on its back. 42 wide, 66 high."""
    out = path("M-12 -22V-52C-12 -58 -5 -60 0 -66C5 -60 12 -58 12 -52V-22z", R, G, 1.800) + path("M-9 -22V-50C-9 -55 -4 -56 0 -61C4 -56 9 -55 9 -50V-22z", "none", G, .5)
    out += path("M-.800 -55V-29M-4 -49.500H4M-5.500 -44.500H5.500M-4 -39.500H4", line=S, width=1.800)
    out += path("M-15 -24H15V-16H-15z", R, G, 1) + "".join(path(f"M{x} -24V-16", line=G, width=.7) for x in range(-12, 13, 4))
    for s in (-1, 1):
        out += path(f"M{s * 12} -34H{s * 19}V-30H{s * 18}V-4H{s * 13}V-30H{s * 12}z", R, G, .9) + circle(s * 19, -32, 2.700, R) + f'<circle cx="{s * 19}" cy="-32" r="2.700" fill="none" stroke="{G}" stroke-width=".7"/>'
        out += path(f"M{s * 11} -4H{s * 21}V0H{s * 11}z", R, G, .8) + path(f"M{s * 13} -10H{s * 18}M{s * 13} -20H{s * 18}", line=G, width=.7)
    return out + path("M-13 -12H13V-7H-13z", R, G, .8) + path("M-13 -9.500H13", line=G, width=.5)


T["111314"] = lambda: arms("b", S, 3, "S. PEDRO DA CADEIRA", *pair(bunch(P, V), 17, 19, 29), (chair(), 50, 49, 72), tide(89, [V, S, B, S, V], 2.200, 4))


def long_wall(fill=G):
    """A low wall with a gate, slits and merlons, its sides leaning. 64 wide, 26 high."""
    out = path("M-32 0L-29 -24H-23V-20H-17V-24H-11V-20H-5V-24H5V-20H11V-24H17V-20H23V-24H29L32 0z", fill, width=.7)
    return out + courses(-31, 31, -19, 0, fill) + group(d.door(8, 12, K, .4), 0, 0) + "".join(rect(x - 1, -14, 2, 6, K) for x in (-20, 20))


def waistcoat():
    """Of the herdsmen of the Lezíria: red, with collar and white buttons. 38 wide, 44 high."""
    out = path("M-9 -22L-15 -20C-13 -12 -15 -7 -19 -3V20L-3 23L0 19L3 23L19 20V-3C15 -7 13 -12 15 -20L9 -22L0 -4z", R, width=.8)
    out += path("M-9 -22L-14 -13L-8 -11L0 -3L-3 -14zM9 -22L14 -13L8 -11L0 -3L3 -14z", R, S, .8) + path("M0 -3V19", line=S, width=.9) + "".join(circle(2.600, y, 1.100, S) for y in (0, 4, 8, 12, 16))
    return out + path("M-14 8L-6 10M14 8L6 10", line=S, width=.9)


def wreath_of_ears():
    """Two bent rows of green ears that nearly close above. 84 wide, 84 high."""
    out = ""
    for s in (-1, 1):
        for i in range(17):
            a = 172 - i * 9.800
            x, y = s * 38 * math.sin(math.radians(a)), -40 * math.cos(math.radians(a))
            for k in (-28, 20):
                out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({s * (a - 90 + k):.1f})">' + path("M0 0C-2.300 -2 -2.300 -6.500 0 -9.500C2.300 -6.500 2.300 -2 0 0zM0 -9.500V-13", V, width=.4) + "</g>"
        out += path(f"M{s * -6} 45C{s * 4} 41 {s * 14} 38 {s * 22} 31", line=V, width=1.800)
    return out


T["111409"] = lambda: arms("Q rw", S, 4, "FREGUESIA DE VILA FRANCA DE XIRA", (wreath_of_ears(), 50, 47, 88), (waistcoat(), 50, 46, 40), "".join(bar(98 + 10 * i, 5, B, 2.200, 4) for i in range(2)))


BARS_OF_LION = [turned(path("M-6.500 -2C-2 -3 2 -3 6.500 -2V2C2 1 -2 1 -6.500 2z", B, width=.4) + "".join(circle(u, -.500, 1, G) for u in (-4, 0, 4)), a, x, y) for x, y, a in ((48, 25, 12), (51, 36, 8), (55, 47, 14))]
T["111415"] = lambda: arms("Q ry", R, 4, "UNIÃO DAS FREGUESIAS PÓVOA DE SANTA IRIA FORTE DA CASA", (heraldic_lion(G, B), 50, 36, 62), *BARS_OF_LION, (long_wall(), 50, 83, None, 58), tide(94, [S, B, S, B, S], 2, 4))


def pavilion(one=R, two=G):
    """The half-open umbrella of a basilica, in stripes, on its black pole. 80 wide, 104 high."""
    out = path("M-1.500 0V-100H1.500V0z", K, width=.4)
    xs = [-40, -29, -18, -6, 6, 18, 29, 40]
    ys = [-37, -33, -30.500, -29.500, -29.500, -30.500, -33, -37]
    for i in range(7):
        a, b, c = xs[i], xs[i + 1], one if i % 2 == 0 else two
        out += path(f"M0 -92Q{a * .3} -58 {a} {ys[i]}L{a * 1.01} {ys[i] + 6}Q{(a + b) / 2} {(ys[i] + ys[i + 1]) / 2 + 13} {b * 1.01} {ys[i + 1] + 6}L{b} {ys[i + 1]}Q{b * .3} -58 0 -92z", c, width=.6)
        out += path(f"M{a} {ys[i]}L{b} {ys[i + 1]}L{b * 1.01} {ys[i + 1] + 5}Q{(a + b) / 2} {(ys[i] + ys[i + 1]) / 2 + 12} {a * 1.01} {ys[i] + 5}z", two, one, 1)
    return out + path("M-3.500 -89C-3.500 -94 -1.500 -95 -1.200 -97H1.200C1.500 -95 3.500 -94 3.500 -89z", K, width=.4) + path("M-1 -96V-99.500H-3.500V-102H-1V-105H1V-102H3.500V-99.500H1V-96z", K, width=.3)


T["110107"] = lambda: arms("g", S, 3, "MECA - ALENQUER", (pavilion(), 50, 56, 106), (turned(palm(V, 46, 17), -84), 52, 92, None, 78))


def fountain(r=16, colours=(S, B), n=6, amp=1.500):
    """The spring of heraldry: a disc with waves."""
    disc = Point(0, 0).buffer(r, 32)
    out = circle(0, 0, r, colours[0])
    for i in range(1, n, 2):
        top, high, xs = -r + 2 * r * i / n, 2 * r / n, [-r - 2 + k * (2 * r + 4) / 40 for k in range(41)]
        up = [(x, top + amp * math.sin(x / r * math.pi * 1.700)) for x in xs]
        part = Polygon([*up, *((x, y + high) for x, y in reversed(up))]).intersection(disc)
        for g in getattr(part, "geoms", [part]):
            out += path("M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in g.exterior.coords[:-1]) + "z", colours[1], width=.35)
    return out + f'<circle r="{r}" fill="none" stroke="{K}" stroke-width=".7"/>'


def chequered_bend(one=R, two=S, edge=G, broad=30, rows=2, step=11.5):
    """From the upper left to the lower right."""
    out, long = rect(-90, -broad / 2, 180, broad, edge, .7), broad - 7
    for i in range(-8, 9):
        for j in range(rows):
            out += rect(i * step - step / 2, -long / 2 + j * long / rows, step, long / rows, one if (i + j) % 2 else two, .4)
    return f'<g transform="translate(50 50) rotate(45)">{out}</g>'


def dove_of_the_ghost():
    """The dove that flies down with open wings, gold rays around it. 44 wide, 40 high."""
    out = "".join(turned(path("M-.6 -17L0 -22L.6 -17z", G, width=.25), a) for a in (-60, -36, -12, 12, 36, 60, 120, 148, 180, 212, 240))
    for s in (-1, 1):
        out += piece(S, [(s * 2, -5), (s * 9, -12), (s * 19, -16)], [(s * 19, -16), (s * 18, -8), (s * 12, 0), (s * 3, 4)], [(s * 3, 4), (s * 2, -5)], width=.55)
        out += strokes(*[[(s * 5, -5 + i * 1.500), (s * (18 - i * 2), -12 + i * 3)] for i in range(4)], width=.35)
    return out + path("M-4 -7C-4 -12 4 -12 4 -7C6 0 4 6 2 8L6 17L0 14L-6 17L-2 8C-4 6 -6 0 -4 -7z", S, width=.55) + path("M-1 -11L0 -14L1 -11z", G, width=.35) + circle(-1.700, -8.500, .5, K) + circle(1.700, -8.500, .5, K)


T["110109"] = lambda: arms("y", R, 3, "OTA", chequered_bend(), (dove_of_the_ghost(), 74, 23, 36), (fountain(), 19, 65, 30), (fountain(), 45, 93, 30), folds="looped")


def cross_of_templars(fill=R, edge=S):
    """A cross pattée with round ends, white edge. 30 wide."""
    arm = "M-2 -2C-3 -7 -6 -10 -9.500 -11.500C-6 -14.500 6 -14.500 9.500 -11.500C6 -10 3 -7 2 -2z"
    out = "".join(turned(path(arm, line=edge, width=2.200), a) for a in range(0, 360, 90)) + "".join(turned(path(arm, fill, edge, 1), a) for a in range(0, 360, 90))
    return out + rect(-2.500, -2.500, 5, 5, fill, 0)


def ring_of_moons():
    """Four crescents, horns outwards, around a gold star. 30 wide."""
    return "".join(turned(group(d.crescent(S), 0, -9, .85), a) for a in range(0, 360, 90)) + star(8, G, 4.500)


T["110113"] = lambda: arms("w", V, 3, "VENTOSA - ALENQUER", *pair(cross_of_templars(), 18, 19, 30, False), (sails(S, K), 50, 48, 54), *pair(vine([(50 - 12, 24), (24, 18), (8, 4), (4, -14), (14, -22)], G, G, G, bunches=(.42,), size=.95, step=9, high=24), 24, 79, 48, 34), (ring_of_moons(), 50, 92, 24))


def long_bridge_of_alguber():
    """Black stone with joints of the field, one low wide arch. 104 wide, 44 high."""
    out = path("M-52 0V-28C-34 -34 -14 -36 0 -43C14 -36 34 -34 52 -28V0H30C26 -15 13 -22 0 -22C-13 -22 -26 -15 -30 0z", K, width=.8)
    out += path("M-52 -23.500C-34 -29 -14 -31 0 -37.500C14 -31 34 -29 52 -23.500", line=G, width=1)
    for y in (-18, -12.500, -7, -2):
        inner = {-18: 15, -12.500: 23, -7: 28, -2: 30}[y]
        out += path(f"M-52 {y}H{-inner - 1}M{inner + 1} {y}H52", line=G, width=.9)
    r = random.Random(4)
    for i, (y0, y1) in enumerate(((-26, -18), (-18, -12.500), (-12.500, -7), (-7, -2))):
        inner = (0, 19, 26, 29)[i]
        for x in range(-50 + (i % 2) * 5, 52, 10):
            if abs(x) > inner:
                lift = (52 - abs(x)) * .17 - 2 if i == 0 else 0
                out += path(f"M{x} {y0 - lift + .5}V{y1}", line=G, width=.9)
    return out


T["110401"] = lambda: arms("b", G, 3, "ALGUBER", *pair(pear(V), 23, 20, 31), (bunch(P, V), 50, 45, 33), (long_bridge_of_alguber(), 50, 78, None, 104), tide(95, [B, S, B, S], 1.700, 4), folds="looped")


def church_door():
    """A black portal with small spires, its leaves blue with gold iron. 34 wide, 50 high."""
    out = path("M-17 0V-4H17V0zM-15 -4V-31H15V-4z", K, S, .5) + path("M-17 -31V-35H17V-31z", K, S, .5) + path("M-13 -35C-9 -36 -7 -40 -7 -44H7C7 -40 9 -36 13 -35z", K, S, .5)
    out += "".join(path(f"M{x - 1.700} -35V-41L{x} -48L{x + 1.700} -41V-35z", K, S, .4) for x in (-14, 14)) + path("M-4 -44L0 -50L4 -44z", K, S, .4)
    out += path("M-9 0V-20C-9 -29 9 -29 9 -20V0z", B, S, .9) + path("M-4.500 -1V-24M0 -1V-26M4.500 -1V-24M-8.500 -7H8.500M-8.500 -14H8.500M-8 -20H8", line=G, width=.7)
    return out + path("".join(f"M-14.500 {y}H-10M10 {y}H14.500" for y in (-8, -12, -16, -20, -24, -28)), line=S, width=.5)


T["110412"] = lambda: arms("b", S, 3, "UNIÃO DAS FREGUESIAS DE LAMAS E CERCAL", *pair(sails(B, R), 19, 17, 29), (church_door(), 50, 42, 52), hills(), path("M-2 124V66C6 58 20 56 30 67L50 104L70 67C80 56 94 58 102 66V124z", V, width=.7), (pear(G).replace(V, G), 15, 81, 23), (bunch(S, S), 85, 81, 23))
T["110407"] = lambda: arms("Q yg", S, 3, "PERAL - CADAVAL", rect(18, 18, 64, 2, V, 0), path("M18 18H82V64C82 84 68 97 50 97C32 97 18 84 18 64z", V, width=.8), *pair(pear(G).replace(V, S), 34, 37, 32, False), (pear(G).replace(V, S), 50, 74, 32), *[(vine_leaf(V), x, y, 17) for x, y in ((9, 11), (91, 11), (9, 62), (91, 62), (50, 107))])
T["110409"] = lambda: arms("y", R, 3, "VERMELHA", (pear(G).replace(V, S), 50, 22, 32), *pair(bunch(P, G), 21, 55, 31), (horn(G, K, True), 50, 93, 26), folds="looped")
T["110410"] = lambda: arms("p", G, 3, "VILAR - CADAVAL", (turned(vine([(-26, 0), (-12, 8), (0, 2), (10, 14), (8, 30)], P, V, V, bunches=(.3, .85), size=.8, step=9, high=15), 0), 81, 25, 44), (branch([(26, 0), (10, 4), (-4, 14), (-8, 32)], V, "", V, "laurel", long=11, step=8) + group(pear(R), 14, 14, .42) + group(pear(R), 2, 22, .42) + group(pear(R), -8, 38, .42), 20, 26, 44), (sails(P, K), 50, 41, 46), path("M-2 124V68C8 60 22 60 32 70L52 88C64 74 74 60 84 60C92 60 98 64 102 68V124z", V, width=.7) + path("M52 88C48 92 44 96 38 98", line=K, width=.8))


def weathercock(fill=V):
    """A cock on a spike above a ball. It looks to the left. 40 wide, 82 high."""
    out = path("M-1 0V-82H1V0z", fill, width=.4) + path("M-7 2V-1H7V2zM-5 -1C-2 -4 2 -4 5 -1z", fill, width=.5) + circle(0, -12, 8.500, fill) + f'<circle cx="0" cy="-12" r="8.500" fill="none" stroke="{K}" stroke-width=".7"/>' + path("M-8.500 -12H8.500M0 -20.500C-5 -15 -5 -9 0 -3.500", width=.45)
    for i, (x, y) in enumerate(((21, -46), (20, -53), (17, -59), (12, -61))):
        out += tube([(4, -44), (10 + i * -1, -54 - i * 2), (x - 3, y - 4), (x, y + 4)], [4, 4.500, 4, .8], fill, .5)[0]
    out += piece(fill, [(-10, -60), (-11, -50), (-8, -42), (0, -37), (8, -40), (11, -48)], [(11, -48), (4, -49), (-1, -54), (-3, -62), (-4, -68)], [(-4, -68), (-8, -70), (-11, -67), (-10, -60)], width=.65)
    out += path("M-11 -67L-16 -65L-11 -63.500z", fill, width=.4) + path("M-11 -69C-13 -72 -10 -74 -9 -72C-9 -76 -6 -76 -6 -72C-4 -75 -2 -72 -4 -68z", fill, width=.4) + path("M-11 -63C-14 -60 -12 -57 -10 -58z", fill, width=.4) + circle(-8, -67, .8, K)
    out += piece(fill, [(-6, -52), (2, -52), (9, -46)], [(9, -46), (2, -43), (-5, -46), (-6, -52)], width=.5) + strokes([(-3, -50), (4, -46)], [(-4, -48), (2, -44.500)], width=.4)
    return out + path("M-2 -38L-3 -30L-7 -28M-3 -30L0 -27M3 -38L4 -30L1 -28M4 -30L8 -28", line=fill, width=1.500)


def tree_of_ajuda():
    return leafy_tree(V, V, None, w=30, high=52, leaves=34, long=9, thick=4.500, kind="olive", seed=5)


T["110601"] = lambda: arms("Q bw", S, 3, "AJUDA - LISBOA", (path("M-12 1C-19 -8 -14 -17 0 -18C14 -17 19 -8 12 1z", R, width=.4) + closed_crown(), 50, 18, 28), *pair(sails(B, K), 18, 20, 31), (weathercock(), 51, 70, 70), *pair(tree_of_ajuda(), 18, 74, 46))


def oil_lamp(fill=G, flame=P):
    """A lamp of the ancients, its spout to the left. 46 wide, 26 high."""
    out = path("M14 -8C22 -14 24 -4 17 -1", line=K, width=3) + path("M14 -8C22 -14 24 -4 17 -1", line=fill, width=1.800)
    out += piece(fill, [(-22, -9), (-14, -7), (-6, -10), (6, -10), (15, -7)], [(15, -7), (14, 0), (6, 4), (-4, 4), (-12, 0), (-19, -5)], [(-19, -5), (-22, -9)], width=.65)
    out += path("M-7 9C-5 6 -3 6 -2.500 4H3.500C4 6 6 6 8 9z", fill, width=.6) + path("M-5 -10C-4 -14 5 -14 6 -10z", fill, width=.55) + circle(.5, -14, 1.500, fill)
    return out + path("M-20 -9C-24 -13 -19 -15 -20 -20C-16 -16 -16 -12 -18.500 -8.800z", flame, width=.4) + path("M-10 -4H12", width=.4)


T["110654"] = lambda: arms("Q kw", V, 4, "ALVALADE - LISBOA", (turned(sword(S, G), 180 + 42), 50, 57, 68), (turned(sword(S, G), 180 - 42), 50, 57, 68), (oil_lamp(), 50, 20, 25), (lozenge(S, 24, 40), 50, 96, 40), (palm(P, 30, 13), 50, 96, 28))


def sheathed_sword():
    """Hilt up; the sheath is blue with silver lines. 26 wide, 92 high."""
    out = path("M-4 -18H4L3.500 40L0 46L-3.500 40z", B, S, .5) + "".join(path(f"M-3.700 {y}L3.700 {y + 5}M3.700 {y}L-3.700 {y + 5}", line=S, width=.7) for y in (-14, 8, 28)) + path("M-4 36H4M-4 -5H4M-4 20H4", line=S, width=.8)
    return out + path("M-13 -22H13V-18H-13z", K, width=.4) + path("M-1.800 -22V-38H1.800V-22z", K, width=.4) + circle(0, -41, 4, K)


T["110655"] = lambda: arms("Q bw", G, 4, "AREEIRO - LISBOA", path("M-19 -11H19L21 13H-21z", R, width=.7).join(['<g transform="translate(50 20)">', "</g>"]), (open_book(S, S), 50, 19, 23, 35), (turned(sheathed_sword(), 60), 50, 61, 58), (turned(sheathed_sword(), -60), 50, 61, 58), path("M-2 124V104C20 70 80 70 102 104V124z", V, width=.7), path("M10 124C24 106 38 92 50 82C62 92 76 106 90 124z", G, width=.7))


def rod_with_snake():
    """The gold rod of the healer and one silver snake around it. 20 wide, 60 high."""
    pts = [(0 + 6 * math.sin(t * .95), 28 - t * 4.100) for t in range(13)]
    behind = tube(pts, [1.500 + min(i, 4) * .5 for i in range(13)], S, .5)[0]
    rod = path("M-1.700 30L-1.400 -28H1.400L1.700 30z", G, width=.5) + circle(0, -29.500, 2.500, G) + f'<circle cx="0" cy="-29.500" r="2.500" fill="none" stroke="{K}" stroke-width=".5"/>'
    out = behind + rod
    for i in range(1, 12, 1):  # where the snake passes before the rod: every other crossing
        a, b = pts[i - 1], pts[i]
        if a[0] <= 0 < b[0] or (a[0] < 0 <= b[0]):
            out += tube(pts[max(0, i - 2):i + 2], [3.400] * len(pts[max(0, i - 2):i + 2]), S, .5)[0]
    x, y = pts[-1]
    return out + piece(S, [(x - 1.500, y + 2), (x - 4, y - 3), (x - 9, y - 3), (x - 12, y - .5)], [(x - 12, y - .5), (x - 8, y + 1.500), (x - 3, y + 3), (x - 1.500, y + 2)], width=.5) + circle(x - 7, y - 1.500, .7, R) + path(f"M{x - 12} {y - .5}L{x - 16} {y - 1.500}M{x - 12} {y - .3}L{x - 16} {y + 1}", line=G, width=.7)


T["110656"] = lambda: arms("w", R, 4, "ARROIOS - LISBOA", (rose(S, R, G), 18, 19, 27), (open_book(S, K), 50, 19, 19, 31), (path("M-2.200 -14V-2.200H-14V2.200H-2.200V14H2.200V2.200H14V-2.200H2.200V-14z", R, width=.5).join([circle(0, 0, 14, S), f'<circle r="14" fill="none" stroke="{K}" stroke-width=".7"/>']), 82, 19, 26), (rod_with_snake(), 50, 58, 49), tide(83, [S, B, S, B, S, B, S, B], 1.700, 4))


def column(fill=S):
    """Fluted, with its foot and head. 16 wide, 74 high."""
    out = path("M-7 0V-3H7V0zM-6 -3V-6H6V-3z", fill, width=.5) + path("M-4.700 -6L-4 -64H4L4.700 -6z", fill, width=.6) + path("M-2.700 -7L-2.300 -63M-.9 -7L-.8 -63M.9 -7L.8 -63M2.700 -7L2.300 -63", width=.5)
    return out + path("M-7 -70H7V-73.500H-7z", fill, width=.5) + path("M-5 -64H5L6.500 -67C8.500 -67 8.500 -70 6 -70H-6C-8.500 -70 -8.500 -67 -6.500 -67z", fill, width=.5)


def horseshoe_arch():
    """A thin arch of gold that comes to a point. 40 wide, 64 high."""
    out = path("M-20 0V-38H-16.500C-19 -52 -7 -59 0 -64C7 -59 19 -52 16.500 -38H20V0H15.500V-35H12.500C15 -48 6 -54 0 -58C-6 -54 -15 -48 -12.500 -35H-15.500V0z", G, width=.6)
    return out + path("".join(f"M{s * 20} {y}H{s * 15.500}" for y in range(-34, 0, 5) for s in (-1, 1)), width=.45)


def big_lyre(fill=S):
    out = path("M-9 15H9V18H-9zM-6 12H6V15H-6z", fill, width=.5)
    for s in (-1, 1):
        out += tube([(s * 1, 11), (s * 9, 8), (s * 11, 0), (s * 8, -9), (s * 9, -15), (s * 13, -14)], [4.500, 4, 3.200, 2.600, 2.200, 1.700], fill, .5)[0]
    return out + path("M-10 -11.500H10V-9.500H-10z", fill, width=.4) + path("M-4.500 9V-10M-1.500 10V-10M1.500 10V-10M4.500 9V-10", line=fill, width=.9)


T["110657"] = lambda: arms("Q yb", B, 4, "AVENIDAS NOVAS - LISBOA", (horseshoe_arch(), 50, 54, 62), (big_lyre(), 50, 65, 31), *pair(column(), 20, 53, 64), bezants((20, 12), r=8), (open_book(G, K), 80, 13, 16, 27), *(bar(y, 6, S, 1.900, 3) for y in (91, 103)))


def inkwell():
    """A small black pot that hangs by its straps from the bill. 12 wide."""
    return path("M0 -11L-4 -3M0 -11L4 -3", line=K, width=.9) + path("M-5 -3H5V-1C7 1 7 6 4 8H-4C-7 6 -7 1 -5 -1z", K, S, .4) + path("M5 0L9 -3", line=K, width=1.700)


def tobacco_leaf(fill=V):
    side = "C{0}6 -6 {0}8 -16 {0}6 -23C{0}4 -29 {0}1 -33 0 -36"
    return path("M0 4V-2" + side.format("") + "C-1 -33 -4 -29 -6 -23C-8 -16 -6 -6 0 -2z", fill, width=.6) + path("M0 3V-34" + "".join(f"M0 {y}L{s * 5.500} {y - 6}" for y in (-6, -12, -18, -24) for s in (-1, 1)), width=.5)


T["110607"] = lambda: arms("b", S, 4, "BEATO - LISBOA", (eagle(R, R, R, pose="down"), 50, 62, 58), (inkwell(), 37, 47, 14), (cog(B, 12, 12), 50, 19, 34), *pair(tobacco_leaf(), 16, 19, 31), tide(94, [B, S, B], 2.400, 4))


def crab(fill=G):
    """Seen from above, both claws up, a white cross between them. 38 wide, 40 high."""
    out = ""
    for s in (-1, 1):
        for y, x2, y2, x3, y3 in ((4, 14, 0, 19, 4), (7, 14, 5, 18, 11), (10, 12, 10, 15, 17), (12, 8, 15, 9, 22)):
            out += tube([(s * 6, y), (s * x2, y2), (s * x3, y3)], [2.600, 2, .8], fill, .45)[0]
        out += tube([(s * 6, 1), (s * 11, -4), (s * 9, -10)], [3, 3, 3], fill, .5)[0]
        out += piece(fill, [(s * 7, -8), (s * 12, -10), (s * 12, -17), (s * 5, -22)], [(s * 5, -22), (s * 7, -17), (s * 6, -14)], [(s * 6, -14), (s * 4, -17), (s * 3, -21)], [(s * 3, -21), (s * 2, -14), (s * 7, -8)], width=.5)
    out += path("M-9 7C-9 1 -5 -2 0 -2C5 -2 9 1 9 7C9 13 4 17 0 17C-4 17 -9 13 -9 7z", fill, width=.6) + strokes([(-5, 3), (0, 5), (5, 3)], [(-5, 12), (0, 9), (5, 12)], width=.45) + circle(-2.500, -2.500, 1, K) + circle(2.500, -2.500, 1, K)
    return out + path("M-1.200 -9V-19H-5V-21.500H-1.200V-26H1.200V-21.500H5V-19H1.200V-9z", S, width=.45)


def bastion():
    """The tower of the river on its low wall of stone. 60 wide, 62 high."""
    out = path("M-30 0V-14H-26V-11H-21V-14H-16V-11H16V-14H21V-11H26V-14H30V0z", S, width=.7) + path("M-18 -11V-17H-13V-14H13V-17H18V-11z", S, width=.6)
    out += path("M-12 -14V-42H12V-14z", S, width=.7) + path("M-14 -42V-48H-10V-45.500H-6V-48H-2V-45.500H2V-48H6V-45.500H10V-48H14V-42z", S, width=.6) + path("M-9 -46V-58H9V-46z", S, width=.6) + path("M-10.500 -57V-62H-6.500V-60H-2V-62H2V-60H6.500V-62H10.500V-57z", S, width=.6)
    out += courses(-29, 29, -10, 0, S) + courses(-11.500, 11.500, -41, -17, S) + courses(-8.500, 8.500, -56, -48, S)
    return out + "".join(path(f"M{x - 2.300} -24V-31C{x - 2.300} -35 {x + 2.300} -35 {x + 2.300} -31V-24z", R, width=.5) for x in (-5, 5))


T["110658"] = lambda: arms("y", B, 4, "BELÉM", (crab(), 23, 21, 36), (sails(S, S), 79, 20, 34), (bastion(), 50, 64, 62), path("M-2 124V97C14 100 26 86 50 88C74 86 86 100 102 97V124z", S, width=.7), path("M-2 124V104C14 107 26 93 50 95C74 93 86 107 102 104V124z", B, width=.4), path("M-2 124V110C14 113 26 100 50 102C74 100 86 113 102 110V124z", S, width=.4), path("M10 124C24 116 36 108 50 109C64 108 76 116 90 124z", B, width=.4))
T["110608"] = lambda: arms("Q by", G, 4, "BENFICA - LISBOA", (f'<g transform="scale(1.3 1)">{closed_crown(B)}</g>'.replace(f'fill="{R}"', f'fill="{S}"'), 50, 21, 28), *pair(leafy_tree(V, V, None, w=46, high=54, leaves=90, long=7, thick=5, kind="olive", seed=3), 26, 69, 58))


def rail_end(fill=S):
    """A rail cut across. 14 wide, 24 high."""
    return path("M-7 12V9.500L-1.800 7.500V-3.500L-5 -5.500V-10C-5 -12 5 -12 5 -10V-5.500L1.800 -3.500V7.500L7 9.500V12z", fill, width=.6)


def aqueduct_of_campolide():
    """Three pointed arches from side to side. 104 wide, 40 high."""
    line = "M-52 -36H52V0H45"
    for x in (34, 0, -34):
        line += f"H{x + 11}V-14C{x + 11} -23 {x + 4} -27 {x} -30C{x - 4} -27 {x - 11} -23 {x - 11} -14V0"
    out = path(line + "H-52z", S, width=.7) + path("M-52 -31.500H52", width=.6) + "".join(path(f"M{x - 2.500} -36V-38C{x - 2.500} -41 {x + 2.500} -41 {x + 2.500} -38V-36z", S, width=.5) for x in (-17, 17))
    return out + path("".join(f"M{x} -31V0" for x in (-17, 17)) + "".join(f"M{x - 13} 0V-14C{x - 13} -24 {x - 5} -29 {x} -31.500C{x + 5} -29 {x + 13} -24 {x + 13} -14V0" for x in (-34, 0, 34)), width=.45)


T["110610"] = lambda: arms("Q gw", V, 3, "CAMPOLIDE - LISBOA", *[(rail_end(), x, 16, 19) for x in (17, 50, 83)], (aqueduct_of_campolide(), 50, 52, None, 104), (turned(branch([(0, 26), (1, 4), (-1, -22)], G, K, G, "olive", long=9, step=6), 50), 59, 93, 33, 52), (turned(branch([(0, 26), (-1, 4), (1, -22)], G, K, G, "olive", long=9, step=6), -50), 41, 93, 33, 52))


def pepper_tree(fill=V):
    """Its leaves hang down like a willow's. 34 wide, 60 high."""
    r = random.Random(8)
    out = path("M-2 0C-1 -12 -1.500 -22 -6 -32L-3 -33L0 -26L4 -34L7 -32C2 -22 1.500 -12 2 0z", fill, width=.5) + "".join(path(f"M0 -1C{s * 4} 0 {s * 7} 1 {s * a} {b}", line=fill, width=1.700) for s in (-1, 1) for a, b in ((10, 3), (5, 6)))
    out += path("M-9 -33C-17 -34 -17 -50 -8 -54C-4 -60 5 -60 8 -54C17 -50 17 -34 9 -33C4 -30 -4 -30 -9 -33z", fill, width=.4)
    for i in range(46):
        a = r.uniform(-1.500, 1.500)
        x, y = 14.500 * math.sin(a) * r.uniform(.3, 1), -44 - 11 * math.cos(a) * r.uniform(.2, 1)
        long = r.uniform(8, 16)
        out += path(f"M{x:.1f} {y:.1f}c{x * .12 - 1.500:.1f} {long * .4:.1f} {x * .14 - 1:.1f} {long * .8:.1f} {x * .14:.1f} {long:.1f}c1.600 {-long * .3:.1f} 1.700 {-long * .7:.1f} {-x * .14:.1f} {-long:.1f}z", fill, width=.35)
    return out


def shako():
    """The cap of the pupils of the Colégio Militar: brown, black peak, a green tuft and its strap. 24 wide, 42 high."""
    brown = "#7a4a1a"
    out = path("M-9 -1C-10 12 -3 20 0 20C6 20 9 8 8 -5", line=K, width=1.500) + path("M3 -21C2 -27 4 -31 7 -32C9 -28 8 -23 6 -20z", V, width=.5)
    out += piece(brown, [(-11, -4), (-7, -16), (-4, -19)], [(-4, -19), (3, -22), (10, -21)], [(10, -21), (11, -14), (10, -9)], [(10, -9), (0, -7), (-11, -4)], width=.65)
    return out + path("M-7.500 -15C-3 -18 5 -20 10.500 -19L10.800 -16C5 -17 -4 -15 -8.500 -12z", K, width=.3) + piece(K, [(-13, -1), (-11, -5), (0, -8), (10, -10), (13, -6)], [(13, -6), (4, -5), (-5, -2), (-13, -1)], width=.4)


def pitcher(fill=R):
    """26 wide, 38 high."""
    out = path("M8 -12C17 -14 18 -2 9 4", line=K, width=4) + path("M8 -12C17 -14 18 -2 9 4", line=fill, width=2.700)
    return out + piece(fill, [(-10, -18), (-5, -15), (3, -16), (8, -19)], [(8, -19), (7, -12), (11, -4), (12, 4), (7, 14), (5, 18)], [(5, 18), (-5, 18)], [(-5, 18), (-7, 14), (-12, 4), (-11, -4), (-6, -12), (-10, -18)], width=.7)


T["110611"] = lambda: arms("b", S, 3, "CARNIDE - LISBOA", (lis(B), 50, 20, 31), *pair(pepper_tree(), 21, 55, 50), (shako(), 50, 55, 39), (pitcher(), 50, 95, 25), folds="looped")


def nettle_leaves():
    """Four pointed gold leaves in a cross, small round fruit between them. 34 wide."""
    one = path("M0 -2C-6 -6 -6 -13 0 -21C6 -13 6 -6 0 -2z", G, width=.5) + path("M0 -3V-19M0 -7L-3 -10M0 -7L3 -10M0 -11L-2.700 -14M0 -11L2.700 -14", width=.4)
    fruit = path("M0 0V-12M0 -8L-2.500 -13M0 -8L2.500 -13", line=G, width=.8) + "".join(circle(x, y, 1.300, G) for x, y in ((0, -13), (-3, -14), (3, -14)))
    return "".join(turned(fruit, a) for a in range(0, 360, 90)) + "".join(turned(one, a) for a in range(45, 405, 90))


def estrela():
    w, y = 100 / 3, (0, 36, 72)
    out = "".join(rect(-2 if i == 0 else i * w, -2 if j == 0 else y[j], w + (2 if i != 1 else 0), 36 + (2 if j == 0 else 16 if j == 2 else 0), B if (i + j) % 2 == 0 else S, .6) for i in range(3) for j in range(3))
    wavy = "".join(path(ripple_part(w, 2 * w, t, 7), B, width=.4) for t in (80, 94))
    crown = path("M-12 1C-19 -8 -14 -17 0 -18C14 -17 19 -8 12 1z", R, width=.4) + closed_crown()
    return [out, wavy, *[(nettle_leaves(), x, h, 30) for x, h in ((16.500, 18), (83.500, 18), (50, 54), (16.500, 88), (83.500, 88))], (path("M" + "L".join(f"{(14 if i % 2 == 0 else 5.4) * math.sin(math.pi * i / 6):.2f} {-(14 if i % 2 == 0 else 5.4) * math.cos(math.pi * i / 6):.2f}" for i in range(12)) + "z", B, width=.5), 50, 18, 29), *pair(crown, 16.500, 54, 25)]


def ripple_part(x0, x1, y, high, amp=2):
    pts = [(x0 + (x1 - x0) * i / 24, amp * math.sin(i / 24 * math.tau * 1.500)) for i in range(25)]
    return "M" + "L".join(f"{x:.2f} {y + v:.2f}" for x, v in pts) + "L" + "L".join(f"{x:.2f} {y + high + v:.2f}" for x, v in reversed(pts)) + "z"


T["110660"] = lambda: arms("Q wb", B, 4, "ESTRELA - LISBOA", *estrela())


def torch():
    """A white candle with a twist and a red flame with gold. 8 wide, 40 high."""
    out = path("M-2.300 18L-2.300 -10H2.300V18z", S, width=.45) + path("".join(f"M-2.300 {y}L2.300 {y - 3}" for y in range(-6, 19, 4)), width=.45) + path("M-5 20L-2 16L0 19L2 16L5 20", line=S, width=1)
    return out + path("M0 -22C-5 -16 -4 -11 0 -10C4 -11 5 -16 0 -22z", R, G, .9) + path("M0 -16C-1.500 -13.500 -1.500 -12 0 -11.500C1.500 -12 1.500 -13.500 0 -16z", G, width=.2)


def staff_of_lumiar():
    """A gold staff with a cross from the upper left; its long white flag with a red cross flies in two bends."""
    staff = turned(path("M-1.200 62V-44H-9V-47H-1.200V-56H1.200V-47H9V-44H1.200V62z", G, width=.6), -45)
    mid = [(-22, -21), (-10, -30), (6, -26), (15, -12), (6, 2), (-10, 8), (-20, 18), (-14, 33), (4, 38), (22, 30), (40, 12)]
    wide = [19, 19, 18, 16, 13, 11, 10, 9, 8, 5, 1]
    cloth_ = tube(mid, wide, S, .7)[0]
    return staff + cloth_ + tube(mid, [w * .2 for w in wide], R, .3)[0] + path("M-7 -40L2 -20L-1 -18L-11 -38.500z", R, width=.35)


T["110618"] = lambda: arms("Q bw", B, 3, "FREGUESIA DO LUMIAR", *[(torch(), x, y, 28) for x, y in ((12, 14), (37, 14), (62, 14), (87, 14), (1, 47), (25, 47), (50, 47), (75, 47), (99, 47), (12, 80), (37, 80), (62, 80), (87, 80), (26, 112), (50, 112), (74, 112))], (staff_of_lumiar(), 50, 50, 90, 88))
T["110621"] = lambda: arms("r", S, 3, "MARVILA - LISBOA", *[(rail_end(K).replace(f'stroke="{K}"', f'stroke="{S}"'), x, 24, 29) for x in (25, 75)], (cog(R, 12, 12), 50, 60, 38), tide(92, [B, S, B, S], 2.600, 3))


def cape_with_cords():
    """A blue cape that opens to both sides, a cord with a tassel at each corner. 84 wide, 52 high."""
    out = ""
    for s in (-1, 1):
        line = [(s * 14, -24), (s * 21, -27), (s * 26, -23), (s * 23, -19), (s * 21, -23), (s * 28, -28), (s * 35, -24), (s * 37, -18)]
        out += tube(line, [1.600] * 8, B, .5)[0] + path(f"M{s * 35} -18L{s * 39} -19L{s * 42} -11L{s * 34} -9z", B, width=.5) + circle(s * 37, -18.500, 2, B)
    out += piece(B, [(-15, -26), (-6, -23), (6, -23), (15, -26)], [(15, -26), (20, -8), (34, 14)], [(34, 14), (26, 18), (20, 15), (12, 24), (0, 26), (-12, 24), (-20, 15), (-26, 18), (-34, 14)], [(-34, 14), (-20, -8), (-15, -26)], width=.7)
    return out + strokes(*[[(s * a, -24), (s * b, -6), (s * c, e)] for s in (-1, 1) for a, b, c, e in ((13, 16, 21, 14), (10, 11, 13, 22), (5, 5, 6, 25))], width=.6)


def antique_open_crown(fill=G):
    """A band with stones, leaves on it and red velvet behind. 38 wide, 22 high."""
    out = path("M-14 0C-6 -3 6 -3 14 0L17 -10C6 -14 -6 -14 -17 -10z", R, width=.4)
    for x, y, k in ((-16, -8, .9), (-8, -10.500, 1), (0, -11, 1.150), (8, -10.500, 1), (16, -8, .9)):
        out += f'<g transform="translate({x} {y}) rotate({x * 1.1}) scale({k})">' + path("M-1 3V0C-4 0 -4.500 -3 -2.500 -3.500C-2 -5 -1 -6 0 -7C1 -6 2 -5 2.500 -3.500C4.500 -3 4 0 1 0V3z", fill, width=.45) + "</g>"
    out += path("M-17 -8L-14 0C-6 -3 6 -3 14 0L17 -8C6 -11 -6 -11 -17 -8z", fill, width=.6) + path("M-14.500 -1C-6 -4 6 -4 14.500 -1L14 5C6 2 -6 2 -14 5z", fill, width=.6)
    return out + "".join(circle(x, y, 1.100, c) for x, y, c in ((-11, .5, R), (-5.500, -.8, B), (0, -1, R), (5.500, -.8, B), (11, .5, R)))


def book_of_mercy():
    out = path("M-19 -10H19L20 12H-20z", R, width=.6) + open_book(S, S)
    out += turned(path("M-.8 8V-3L0 -8L.8 -3V8z", V, width=.4), 38).join(['<g transform="translate(-9.5 -1)">', "</g>"]) + turned(path("M0 8C-2.500 0 -2 -5 0 -8C2 -5 2.500 0 0 8z", R, width=.4), -38).join(['<g transform="translate(-9.5 -1)">', "</g>"])
    return out + f'<g transform="translate(9.5 -2)">' + f'<ellipse rx="5.200" ry="7" fill="{G}" stroke="{K}" stroke-width=".5"/>' + path("M-4.900 -1C-4.500 -5 -2 -7 0 -7C2 -7 4.500 -5 4.900 -1z", R, width=.3) + path("M-.7 -6H.7V-4.300H2.500V-3H.7V-1.300H-.7V-3H-2.500V-4.300H-.7z", S, width=.2) + "".join(path(f"M{x} -.8V{y}H{x + 1.200}V-.8z", R, width=0) for x, y in ((-3.400, 5), (-.6, 6.500), (2.200, 5))) + "</g>"


T["110661"] = lambda: arms("b", G, 4, "MISERICÓRDIA - LISBOA", (book_of_mercy(), 50, 17, 22), (cape_with_cords(), 50, 60, 54, 90), (antique_open_crown(), 50, 59, None, 32), tide(92, [B, S, B, S, B], 2.200, 3))


def bare_olive():
    """An olive tree with three bare boughs and few leaves. 42 wide, 58 high."""
    out = path("M-4 0C-3 -8 -4 -16 -5 -20L-2 -23L0 -20L3 -24L6 -20C4 -14 3 -8 4 0z", V, width=.6) + "".join(path(f"M0 -1C{s * 5} 0 {s * 8} 2 {s * a} {b}", line=V, width=2) for s in (-1, 1) for a, b in ((13, 3), (7, 7)))
    for pts, n in (([(-3, -20), (-9, -26), (-15, -36), (-18, -48)], 0), ([(1, -20), (1, -32), (4, -44), (2, -56)], 1), ([(4, -20), (10, -26), (15, -34), (20, -45)], 2)):
        out += path("M" + "L".join(f"{x} {y}" for x, y in pts), line=V, width=2.600) + branch(pts, V, K, V, "olive", long=8, step=5, seed=n + 2, first=.2)
    return out


def spiked_crown(fill=R):
    """The old crown: a band with seven spikes, a pearl under each. 40 wide, 20 high."""
    out = path("M-15 5C-6 1 6 1 15 5L17 -2C6 -6 -6 -6 -17 -2z", fill, width=.5)
    tops = [(-20, -8), (-14, -11), (-7, -13), (0, -14), (7, -13), (14, -11), (20, -8)]
    line = "M-15 5"
    for i, (x, y) in enumerate(tops):
        line += f"L{x} {y}" + (f"L{(x + tops[i + 1][0]) / 2 * .93:.1f} {-3 + abs(x + tops[i + 1][0]) * .05:.1f}" if i < 6 else "")
    out += path(line + "L15 5C6 8 -6 8 -15 5z", fill, width=.65) + path("M-15.500 2C-6 5 6 5 15.500 2", width=.5)
    return out + "".join(circle(x, 5.300 - abs(x) * .06, 1.100, S) for x in (-10, -5, 0, 5, 10))


T["110633"] = lambda: arms("Q rw", S, 4, "SANTA MARIA DOS OLIVAIS - LISBOA", (spiked_crown(), 50, 19, None, 40), *pair(bare_olive(), 26, 63, 58), tide(94, [B, S, B], 2, 4))


def wall_of_vauban(fill=S):
    """A wall that leans, with battlements, and a small round turret at each end. 72 wide, 36 high."""
    out = path("M-36 0L-33 -20H33L36 0z", fill, width=.7) + courses(-32, 32, -17, 0, fill) + path("M-30 -20V-26" + "".join(f"H{x}V-23H{x + 3}V-26" for x in range(-26, 24, 7)) + "H30V-20z", fill, width=.6)
    for x in (-33, 33):
        out += group(path("M-4.500 -20V-28H4.500V-20L0 -15z", fill, width=.6) + path("M-5.500 -28H5.500V-29.500H-5.500z", fill, width=.5) + path("M-5 -29.500C-5 -33 -2 -35 0 -35C2 -35 5 -33 5 -29.500z", fill, width=.6) + circle(0, -36, 1.300, fill) + rect(-1.200, -26, 2.400, 4, K, 0), x, 0)
    return out + path("M-33 -20H33", width=.9)


def two_ears(tie=S):
    return turned(ear(G, stalk=16, n=6), -16) + turned(ear(G, stalk=16, n=6), 16) + path("M-3 -8H3V-5H-3z", tie, width=.4) + path("M-2 -6C-8 -10 -11 -5 -13 -6M2 -6C8 -10 11 -5 13 -6M-1.500 -5L-5 3M1.500 -5L5 3", line=K, width=2.200) + path("M-2 -6C-8 -10 -11 -5 -13 -6M2 -6C8 -10 11 -5 13 -6M-1.500 -5L-5 3M1.500 -5L5 3", line=tie, width=1.400)


T["110663"] = lambda: arms("Q wb", B, 4, "PENHA DE FRANÇA", *pair(two_ears(), 29, 20, 34), (wall_of_vauban(), 50, 57, None, 76), (bunch(P, G), 50, 93, 28))


def apple_tree(fruit=S):
    """A round crown full of leaves with large fruit. 60 wide, 58 high."""
    r, out = random.Random(4), path("M-3.500 0C-2.500 -8 -3 -14 -9 -22L9 -22C3 -14 2.500 -8 3.500 0z", V, width=.6) + "".join(path(f"M0 -2C{s * 4} -1 {s * 7} 1 {s * a} {b}", line=V, width=2) for s in (-1, 1) for a, b in ((13, 1), (7, 5)))
    out += f'<ellipse cx="0" cy="-37" rx="25" ry="16" fill="{V}" stroke="{K}" stroke-width=".5"/>'
    for ring_, n in ((1, 30), (.72, 22), (.42, 12), (.1, 4)):
        for i in range(n):
            a = math.tau * i / n + r.uniform(-.1, .1)
            out += d.leaf(25 * ring_ * math.sin(a), -37 - 16 * ring_ * math.cos(a), math.degrees(a) - 90 + r.uniform(-25, 25), 7.500, 4, V, .4)
    return out + "".join(circle(x, y, 2.700, fruit) + f'<circle cx="{x}" cy="{y}" r="2.700" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((-20, -34), (-11, -45), (-10, -31), (0, -50), (1, -38), (-2, -25), (11, -46), (12, -32), (21, -39), (22, -29), (-22, -44)))


def wavy_bend(fills=(B, S, B), broad=16):
    """From the upper right to the lower left, in waves."""
    n, out = len(fills), ""
    for i, c in enumerate(fills):
        y = -broad / 2 + i * broad / n
        pts = [(-90 + k * 3, y + 2.300 * math.sin(k * 3 / 180 * math.tau * 4.500)) for k in range(61)]
        out += path("M" + "L".join(f"{x:.1f} {v:.2f}" for x, v in pts) + "L" + "L".join(f"{x:.1f} {v + broad / n:.2f}" for x, v in reversed(pts)) + "z", c, width=.5)
    return f'<g transform="translate(51 53) rotate(-45)">{out}</g>'


T["110805"] = lambda: arms("g", G, 3, "REGUENGO GRANDE", wavy_bend(), (apple_tree(), 29, 28, 50), (plough(R), 71, 88, 26, 48))


def laurel_with_anchor():
    """A broad gold crown whose trunk ends in a black anchor with a gold rope. 84 wide, 96 high."""
    r = random.Random(11)
    out = piece(G, [(-42, -58), (-36, -66), (-22, -72), (-14, -84), (2, -88), (18, -84), (24, -74), (36, -68), (42, -56)], [(42, -56), (36, -46), (22, -44), (8, -47), (0, -43), (-10, -45), (-24, -42), (-37, -46), (-42, -58)], width=.7)
    for _ in range(330):
        x, y = r.uniform(-38, 38), r.uniform(-84, -47)
        if abs(x) < 40 - (-52 - y) * .75 if y < -56 else abs(x) < 37:
            dx, dy = x * .13 + r.uniform(-1.500, 1.500), -3 + r.uniform(-1, 1)
            out += path(f"M{x:.1f} {y:.1f}l{dx:.1f} {dy:.1f}M{x + dx * .4:.1f} {y + dy * .4:.1f}l{1.600 if x < 0 else -1.600} -2", width=.5)
    out += path("M0 -44L-6 -58L-20 -66M-6 -58L-8 -72M0 -44L8 -60L24 -66M8 -60L6 -76", line=G, width=1.300)
    out += path("M-2.500 -44L-4 -48H4L2.500 -44L2 0H-2z", K, S, .5)
    out += path("M0 6C-14 4 -24 -4 -28 -14L-32 -8L-30 -22L-21 -14L-25 -14C-20 -7 -10 -3 0 -2C10 -3 20 -7 25 -14L21 -14L30 -22L32 -8L28 -14C24 -4 14 4 0 6z", K, S, .6) + path("M0 6L-3 1H3z", K, S, .4)
    cord_ = [(2, -42), (-7, -40), (-9, -34), (-2, -31), (9, -28), (14, -21), (9, -14), (-2, -11), (-11, -7), (-9, 0), (-2, -1)]
    return out + tube(cord_, [2.600] * 11, G, .5)[0] + tube([(-3, -44), (3, -41)], [2.600] * 2, G, .5)[0]


T["110810"] = lambda: arms("Q wb", B, 4, "RIBAMAR", (laurel_with_anchor(), 50, 61, 92), (turned(d.crescent(S), 40), 16, 17, 19), (sun(G, 16, False), 84, 17, 21))


def tower_on_tower():
    """Blue with joints of silver, its gate and windows gold with black bars. 54 wide, 78 high."""
    def bars_(x, y, w, h):
        return path(f"M{x - w / 2} {y}V{y - h * .6}C{x - w / 2} {y - h} {x + w / 2} {y - h} {x + w / 2} {y - h * .6}V{y}z", G, K, .6) + path(f"M{x - w / 6} {y}V{y - h * .8}M{x + w / 6} {y}V{y - h * .8}M{x - w / 2} {y - h * .33}H{x + w / 2}M{x - w / 2} {y - h * .62}H{x + w / 2}", line=K, width=.7)
    out = path("M-26 0L-21 -34H21L26 0z", B, S, .7) + path("M-14 -40L-12 -66H12L14 -40z", B, S, .7)
    out += courses(-20, 20, -33, 0, B) + courses(-12, 12, -65, -42, B)
    out += path("M-23 -34V-43H-17V-40H-12V-43H-6V-40H-2.500V-43H2.500V-40H6V-43H12V-40H17V-43H23V-34z", B, S, .7) + path("M-15 -66V-74H-10V-71.500H-6V-74H-2V-71.500H2V-74H6V-71.500H10V-74H15V-66z", B, S, .7)
    return out + bars_(0, 0, 13, 17) + bars_(-9, -21, 6, 8) + bars_(9, -21, 6, 8) + bars_(0, -48, 10, 13)


def roof_tile(fill=R):
    return path("M-6 11V-3C-6 -13 6 -13 6 -3V11C4 7 -4 7 -6 11z", fill, width=.7)


T["110806"] = lambda: arms("b", S, 3, "SANTA BÁRBARA - LOURINHÃ", (tower_on_tower(), 50, 47, 76), *[(roof_tile(), x, y, 23) for x in (14, 86) for y in (25, 48, 71)], tide(90, [V, S, V, S, V], 2, 4))


def falcata():
    """The curved sword of the Celts, its hilt below. 14 wide, 70 high."""
    return piece(S, [(-2, 22), (-3, 8), (-6, -6), (-7, -18), (-3, -32), (1, -40)], [(1, -40), (4, -30), (3, -18), (2, -6), (3, 8), (3, 22)], [(3, 22), (6, 26), (5, 31), (0, 33), (-6, 30)], [(-6, 30), (-6, 27), (-2, 28), (-2, 22)], width=.65) + strokes([(0, 20), (-1, 4), (-3, -12), (-1, -30)], width=.4)


def gladius():
    return path("M-3.500 12L-3.500 -34L0 -42L3.500 -34V12z", S, width=.6) + path("M0 11V-36", width=.4) + path("M-8 12H8V17H-8z", S, width=.6) + path("M-2.300 17H2.300V28H-2.300z", S, width=.5) + path("M-2.300 20H2.300M-2.300 23H2.300M-2.300 26H2.300", width=.4) + path("M-4.500 28H4.500V31C4 34 -4 34 -4.500 31z", S, width=.6)


T["110702"] = lambda: arms("Q by", B, 4, "BUCELAS", (eagle(G, G, G), 50, 21, 34), (turned(gladius(), -54), 50, 58, None, 62), (turned(falcata(), 56), 50, 58, None, 62), (vine_leaf(V, G), 50, 97, 30))


def paver_hammer(fill=K):
    return path("M-1.700 17V-6H1.700V17z", fill, S, .4) + path("M-11 -9L-7 -13H7V-15H11V-5H7V-7H-6z", fill, S, .4)


def washing_bundle(fill=B):
    """Clothes tied in a cloth. 30 wide, 34 high."""
    out = piece(fill, [(-4, -8), (-11, -4), (-15, 5), (-12, 14), (-4, 17), (6, 17), (13, 13), (15, 4), (10, -5), (3, -8)], [(3, -8), (-4, -8)], width=.7)
    out += piece(fill, [(-2, -8), (-8, -13), (-14, -14)], [(-14, -14), (-9, -18), (0, -10)], [(0, -10), (2, -8), (-2, -8)], width=.6) + piece(fill, [(0, -8), (6, -14), (14, -17), (15, -12)], [(15, -12), (9, -10), (3, -7), (0, -8)], width=.6)
    return out + path("M-4 -9H4V-6H-4z", fill, width=.5) + strokes([(-2, -6), (-7, 2), (-7, 11)], [(0, -6), (0, 4), (-2, 13)], [(2, -6), (7, 1), (8, 10)], [(-3, -6), (-10, 0), (-12, 7)], line=ink(fill), width=.6)


def beech():
    """A straight brown trunk through a tall crown of whorls of leaves. 54 wide, 104 high."""
    brown, r, out = "#8a5a34", random.Random(9), ""
    out += path("M-2.600 0L-1.200 -92H1.200L2.600 0z", brown, width=.6) + "".join(path(f"M0 -2C{s * 4} -1 {s * 7} 0 {s * a} {b}", line=K, width=2.800) + path(f"M0 -2C{s * 4} -1 {s * 7} 0 {s * a} {b}", line=brown, width=1.800) for s in (-1, 1) for a, b in ((14, 2), (8, 6), (3, 7)))
    for y, reach in ((-42, 21), (-49, 26), (-57, 25), (-65, 22), (-73, 18), (-81, 13), (-88, 8)):
        for s in (-1, 1):
            out += path(f"M0 {y + 6}Q{s * reach * .5} {y + 4} {s * reach} {y}", line=brown, width=1)
            for i in range(int(reach / 3.400) + 1):
                u = 1 - i * 3.400 / reach
                for up in (-1, 1):
                    x, h = s * reach * u, y + 5 * (1 - u) + up * 1.200
                    out += d.leaf(x, h, (0 if s > 0 else 180) + s * up * (50 if i else 12) + r.uniform(-9, 9), 7.500, 3.600, V, .35)
    return out + "".join(d.leaf(0, -91, a - 90, 8, 3.600, V, .35) for a in (-50, 50, -20, 20, 0))


T["110705"] = lambda: arms("g", G, 3, "FANHÕES", (beech(), 50, 53, 98), (paver_hammer(), 19, 65, 27), (washing_bundle(), 80, 64, 28))


def lettuce(fill=G):
    """Leaves with curled edges, one over the other. 32 wide, 30 high."""
    def frill(cx, cy, rx, ry, a0, a1, n):
        pts = []
        for i in range(n * 2 + 1):
            a, k = math.radians(a0 + (a1 - a0) * i / (n * 2)), 1.090 if i % 2 else .93
            pts.append((cx + rx * k * math.sin(a), cy - ry * k * math.cos(a)))
        return [*pts, (cx * .2, 13)]
    out = ""
    for cx, cy, rx, ry, a0, a1, n in ((-6, 0, 10, 13, -170, 30, 7), (6, 0, 10, 13, 170, -30, 7), (-4, 2, 8, 10, -160, 50, 6), (4, 3, 8, 9, 160, -50, 6), (0, 5, 5.500, 8, -140, 140, 6)):
        pts = frill(cx, cy, rx, ry, a0, a1, n)
        out += piece(fill, pts, [pts[-1], pts[0]], width=.55)
        out += "".join(strokes([(cx * .3, 12), (cx * .8 + rx * .3 * math.sin(math.radians(a0 + (a1 - a0) * u)), cy + 2), (cx + rx * .75 * math.sin(math.radians(a0 + (a1 - a0) * u)), cy - ry * .75 * math.cos(math.radians(a0 + (a1 - a0) * u)))], width=.35) for u in (.3, .5, .7))
    return out


def belfry(fill=G, air=R):
    """A bell tower with a round gable and three balls. 28 wide, 46 high."""
    out = path("M-14 0V-3H14V0zM-12 -3V-24H12V-3z", fill, width=.6) + path("M-14 -24V-27H14V-24z", fill, width=.55) + path("M-10 -27C-10 -36 -5 -39 0 -39C5 -39 10 -36 10 -27z", fill, width=.6) + path("M-2 -39V-41H2V-39zM-1.500 -41L0 -46L1.500 -41z", fill, width=.4)
    out += "".join(path(f"M{x - 1.500} -27V-30H{x + 1.500}V-27z", fill, width=.4) + circle(x, -31.500, 1.700, fill) for x in (-12, 12)) + path("M-7 -3V-13C-7 -23 7 -23 7 -13V-3z", air, width=.6)
    return out + group(bell(fill), 0, -9, .36) + path("M-4 -29C-4 -34 4 -34 4 -29", width=.5)


T["110707"] = lambda: arms("G wr", R, 5, "FREGUESIA DE LOURES", *pair(lettuce(), 19, 20, 27), (sails(G, G), 50, 20, 32), (belfry(), 50, 61, 43), path("M-2 124V74C8 74 16 68 24 67L52 84L76 67C84 68 92 74 102 74V124z", V, width=.7).replace(V, V), path("M-2 72C8 72 16 66 24 64L50 84L76 64C84 66 92 72 102 72V75.500C92 75.500 84 70 77 68L50 88.500L23 68C16 70 8 75.500 -2 75.500z", G, width=.5), "".join(bar(87 + 3.700 * i, 3.700, c, 1.500, 4) for i, c in enumerate((S, B) * 3 + (S,))), bar(112.900, 14, R, 1.500, 4))


def bridge_of_lousa():
    """Black stone with white joints, one round arch. 104 wide, 44 high."""
    out = path("M-52 0V-44H52V0H36C34 -20 16 -30 0 -30C-16 -30 -34 -20 -36 0z", K, S, .7) + path("M-52 -39H52", line=S, width=.8)
    r = random.Random(5)
    for i, y in enumerate(range(-39, 0, 6)):
        inner = 36.500 * math.sqrt(max(0, 1 - ((-y - 6) / 30.500) ** 2)) if -y - 6 < 30 else 0
        low = 36.500 * math.sqrt(max(0, 1 - (max(0, -y - 6) / 30.500) ** 2)) if -y - 6 < 30 else 0
        out += (path(f"M-52 {y + 6}H{-low - 3}M{low + 3} {y + 6}H52", line=S, width=.6) if low else path(f"M-52 {y + 6}H52", line=S, width=.6))
        for x in range(-50 + i % 2 * 5, 53, 10):
            if abs(x) > low + 3:
                out += path(f"M{x} {y}V{min(0, y + 6)}", line=S, width=.6)
    return out + path("M-39 0C-37 -22 -17 -33 0 -33C17 -33 37 -22 39 0", line=S, width=.7)


T["110708"] = lambda: arms("b", G, 3, "LOUSA - LOURES", (M(branch([(-6, 4), (8, 0), (22, -4), (36, -12)], V, K, V, "olive", long=11, step=6)), 34, 25, None, 44), (branch([(-6, 4), (8, 0), (22, -4), (36, -12)], V, K, V, "olive", long=11, step=6), 66, 25, None, 44), path("M50 33C42 28 32 40 20 34L23 38L19 41C32 45 42 34 50 36C58 34 68 45 81 41L77 38L80 34C68 40 58 28 50 33z", B, width=.5), (bridge_of_lousa(), 50, 77, None, 104), tide(94, [B, S, B], 2.600, 3))


def stone_bridge(arches, top, rise=0, fill=K, light=S, thick=6):
    """From side to side, 104 wide. arches: (middle, half of the width, height) of each; rise: how much higher the middle is."""
    deck = lambda x: -top - rise * (1 - (x / 52) ** 2)
    line = "M-52 0V" + f"{deck(-52):.1f}" + "".join(f"L{x} {deck(x):.1f}" for x in range(-48, 53, 4)) + "V0"
    for x, w, h in sorted(arches, reverse=True):
        line += f"H{x + w}C{x + w * .95} {-h * 1.33} {x - w * .95} {-h * 1.33} {x - w} 0"
    out = path(line + "z", fill, light if fill == K else K, .7)
    inside = lambda x, y, m=0: any(abs(x - c) < w + m and -y < (h + m) * math.sqrt(max(0, 1 - ((x - c) / (w + m)) ** 2)) for c, w, h in arches)
    marks = ""
    for i in range(int((top + rise) / thick) + 1):
        low = lambda x: deck(x) + (i + 1) * thick
        run = []
        for x in [v / 2 for v in range(-104, 105)]:
            ok = low(x) < 0 and not inside(x, low(x), 2.500)
            if ok:
                run.append(f"{x} {low(x):.1f}")
            if (not ok or x == 52) and len(run) > 1:
                marks += "M" + "L".join(run[::4] + run[-1:])
            if not ok:
                run = []
        for x in range(-50 + i % 2 * 4, 53, 8):
            a, b = deck(x) + i * thick, min(0, deck(x) + (i + 1) * thick)
            if a < 0 and not inside(x, b, 2.500):
                marks += f"M{x} {a:.1f}V{b:.1f}"
    out += path(marks, line=light, width=.6)
    return out + "".join(path(f"M{x - w - 2.500} 0C{x - (w + 2.5) * .95} {-(h + 2.5) * 1.33} {x + (w + 2.5) * .95} {-(h + 2.5) * 1.33} {x + w + 2.500} 0", line=light, width=.7) for x, w, h in arches)


def burning_coal():
    """Black coal that burns with red flames. 32 wide, 34 high."""
    out = piece(R, [(-11, 4), (-16, -4), (-13, -13)], [(-13, -13), (-9, -8)], [(-9, -8), (-10, -16), (-5, -22)], [(-5, -22), (-3, -14)], [(-3, -14), (1, -17), (-1, -25)], [(-1, -25), (7, -18), (7, -12)], [(7, -12), (11, -14), (11, -20)], [(11, -20), (15, -12), (12, -6)], [(12, -6), (15, -7)], [(15, -7), (15, 0), (11, 5), (-11, 4)], width=.6)
    r = random.Random(3)
    for x, y, k in ((-7, 3, 1), (1, 2, 1.200), (8, 4, .9), (-3, 7, 1), (5, 8, .9)):
        out += path("M" + "L".join(f"{x + k * 5 * math.cos(a) * r.uniform(.8, 1.1):.1f} {y + k * 3.600 * math.sin(a) * r.uniform(.8, 1.1):.1f}" for a in [i * math.tau / 7 for i in range(7)]) + "z", K, S, .5) + path(f"M{x - 2} {y - 1}l3 -1l1 2", line=S, width=.4)
    return out


T["110902"] = lambda: arms("b", G, 3, "CARVOEIRA - MAFRA", (bunch(P, V), 18, 38, 28), (star(8, B, 14, .5), 50, 18, 29), (burning_coal(), 82, 37, 30), (stone_bridge([(-24, 17, 20), (24, 17, 20)], 30, 10), 50, 80, None, 104), tide(96, [B, S, B, S], 2.600, 3))


def sea_urchin(fill=S):
    """Spines on all sides. 72 wide."""
    r, out = random.Random(2), circle(0, 0, 22, fill)
    for ring_, n, long in ((22, 70, 14), (19, 60, 14), (15, 48, 14), (11, 36, 13), (7, 24, 12), (3, 12, 11)):
        for i in range(n):
            a, l_ = math.tau * i / n + r.uniform(-.05, .05), long * r.uniform(.75, 1.050)
            x, y = ring_ * math.sin(a), -ring_ * math.cos(a)
            lean = math.degrees(a) + r.uniform(-12, 12)
            out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({lean:.0f})">' + path(f"M-1.500 2L0 {-l_:.1f}L1.500 2z", fill, width=.35) + "</g>"
    return out


T["110906"] = lambda: arms("Q wb", B, 4, "ERICEIRA", (sea_urchin(), 50, 58, 74))


def bell_with_yoke():
    """A gold bell under its red beam. 36 wide, 40 high."""
    out = path("M-18 -6L-14 -9L-10 -8L-6 -13H-3V-17L0 -19L3 -17V-13H6L10 -8L14 -9L18 -6L14 -3H-14z", R, width=.6)
    return out + path("M-1.500 -4H1.500V0H-1.500z", G, width=.4) + piece(G, [(-5, 0), (-7, 8), (-11, 16)], [(-11, 16), (11, 16)], [(11, 16), (7, 8), (5, 0)], [(5, 0), (0, -2), (-5, 0)], width=.65) + path("M-8.200 11H8.200M-6 2.500H6", width=.5) + path("M-12 16H12V18.500H-12z", G, width=.55) + path("M-1.500 18.500V20C-3 21 -2.500 23 0 23C2.500 23 3 21 1.500 20V18.500z", R, width=.45)


def running_stag():
    """It leaps to the left: gold, its horns and hoofs red. 74 wide, 58 high."""
    out = ""
    for pts in ([(20, -14), (30, -10), (30, 0), (36, 6)], [(-12, -16), (-24, -18), (-30, -12), (-34, -10)]):
        out += tube(pts, [7, 4.500, 3, 2.500], G, .5)[0] + turned(path("M-1.600 -2H1.600L2 2.500H-2z", R, width=.4), 20 if pts[-1][0] > 0 else 60).join([f'<g transform="translate({pts[-1][0]} {pts[-1][1]})">', "</g>"])
    out += piece(G, [(-15, -30), (-6, -23), (6, -22), (18, -25), (26, -20)], [(26, -20), (31, -26), (34, -25), (31, -19), (28, -14)], [(28, -14), (24, -7), (16, -8), (8, -11), (-2, -8), (-10, -8)], [(-10, -8), (-16, -14), (-18, -22), (-15, -30)], width=.65)
    for pts in ([(23, -13), (26, -4), (22, 2), (26, 8)], [(-11, -13), (-22, -10), (-24, -3), (-29, 2)]):
        out += tube(pts, [8, 5, 3, 2.500], G, .5)[0] + path("M-1.600 -2H1.600L2 2.500H-2z", R, width=.4).join([f'<g transform="translate({pts[-1][0]} {pts[-1][1]})">', "</g>"])
    out += piece(G, [(-18, -18), (-21, -28), (-21, -36)], [(-21, -36), (-27, -33), (-32, -32), (-33, -35), (-27, -40), (-21, -42), (-16, -40)], [(-16, -40), (-12, -32), (-10, -22)], [(-10, -22), (-18, -18)], width=.65) + circle(-24.500, -38, .8, K)
    out += tube([(-16, -40), (-10, -43)], [2.600, .8], G, .45)[0]
    for lines in ([(-18, -42), (-12, -48), (0, -50), (12, -46), (18, -40)], [(-19, -42), (-16, -52), (-6, -58), (4, -58)]):
        out += tube(lines, [2.400] * (len(lines) - 1) + [.8], R, .5)[0]
    for a, b in (((-9, -49), (-8, -56)), ((0, -50), (3, -56)), ((7, -48), (12, -53)), ((-14, -54), (-19, -58)), ((-8, -57), (-10, -63)), ((-6, -49), (-2, -44)), ((4, -49), (8, -43))):
        out += tube([a, ((a[0] + b[0]) / 2 + .5, (a[1] + b[1]) / 2), b], [2, 1.700, .6], R, .4)[0]
    return out


T["110909"] = lambda: arms("Q yg", V, 3, "FREGUESIA DE MAFRA", *pair(bell_with_yoke(), 24, 22, 37, False), (running_stag(), 51, 68, 58, 72))


def share_plough(fill=S):
    """A plough with an iron share, drawn from the left. 66 wide, 28 high."""
    out = tube([(-31, -8), (-20, -7), (-6, -3), (6, 6), (12, 9)], [3.500, 4, 5, 5, 4], fill, .6)[0] + tube([(8, 9), (17, 0), (24, -9), (33, -11)], [5, 4, 3, 2], fill, .6)[0]
    out += path("M-8 15L6 4L22 4L15 13C8 16 0 17 -8 15z", fill, width=.6) + path("M-12 16L10 10L22 12L16 17z", fill, width=.6) + path("M-3 -2L-1 8", line=K, width=2.400) + path("M-3 -2L-1 8", line=fill, width=1.300)
    return out + circle(-27, 2, 4, fill) + f'<circle cx="-27" cy="2" r="4" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M-31 2H-23M-27 -2V6M-29 -14L-27 2M-33 -13L-28 -15", width=.8)


T["110911"] = lambda: arms("w", B, 3, "MILHARADO", (sails(S, G), 50, 26, 42), (turned(cob(G, S, stalk=16), -52), 31, 66, 42), (turned(cob(G, S, stalk=16), 52), 69, 66, 42), (share_plough(), 50, 94, 25, 62), folds="looped")
T["110913"] = lambda: arms("g", G, 3, "SANTO ISIDORO - MAFRA", (crosier(R), 50, 57, 104), (mitre(R, S), 50, 57, None, 44), *pair(f'<g transform="scale(1.700 1)">{ear(V, stalk=18, n=8)}</g>', 15, 51, 66))


def iron_plough(fill=K):
    """An iron plough with one wheel before it. 62 wide, 34 high."""
    out = path("M-31 -14H-27L-20 -9H-2L10 -4V0H-4L-22 -5L-29 -12H-31z", fill, S, .4) + path("M-26 2H-8L-4 14H-20z", fill, S, .4) + path("M-14 -5L-12 4", line=fill, width=2.500)
    out += path("M-30 15H-2V17H-28z", fill, S, .3) + path("M16 -6V-17M11 -17H21M13 -12H19", line=fill, width=2)
    return out + f'<circle cx="16" cy="5" r="10.500" fill="none" stroke="{fill}" stroke-width="2.700"/>' + circle(16, 5, 2.200, fill) + path("M6 5H26M16 -5V15M9 -2L23 12M23 -2L9 12", line=fill, width=1)


T["111002"] = lambda: arms("b", S, 3, "BARCARENA - OEIRAS", (sails(B, K), 50, 42, 50), *pair(f'<g transform="scale(1.700 1)">{ear(V, stalk=18, n=7)}</g>', 14, 48, 62), (iron_plough(), 51, 91, 32))


def cross_with_anchor():
    """A black cross whose foot is an anchor, white edge. 100 wide, 104 high."""
    shape = "M-5 -52H5V-37H49V-27H5V34C20 32 30 26 34 19L28 20C36 14 44 13 50 11C50 20 47 28 42 34L40 27C30 42 16 48 0 53C-16 48 -30 42 -40 27L-42 34C-47 28 -50 20 -50 11C-44 13 -36 14 -28 20L-34 19C-30 26 -20 32 -5 34V-27H-49V-37H-5z"
    return path(shape, K, K, 4.600) + path(shape, K, S, 3.600) + path(shape, K, K, .3)


T["111009"] = lambda: arms("y", B, 4, "PORTO SALVO", (cross_with_anchor(), 50, 57, 98, 88), *pair(sails(S, K), 24, 53, 36, False), (rose(G, R, V), 50, 25, 29), folds="looped")


def dragon_on_four():
    """A gold dragon that walks to the left on four feet, its tail in a ring. 80 wide, 40 high."""
    out = tube([(20, -10), (28, -14), (30, -22), (38, -27), (44, -20), (40, -12), (34, -14), (37, -18)], [8, 6.500, 5, 4.500, 4, 3, 2, 1], G, .55)[0]
    out += path("M40 -27L38 -36L42 -32L45 -36L44 -27z", G, width=.5)
    for x, dx in ((14, 5), (-14, -5)):
        out += tube([(x, -10), (x + dx, -5), (x + dx - 1, 0)], [7, 5, 4], G, .5)[0]
    out += piece(G, [(-22, -20), (-10, -20), (4, -18), (20, -20)], [(20, -20), (26, -14), (22, -5)], [(22, -5), (8, -6), (-8, -5), (-18, -6)], [(-18, -6), (-22, -13), (-22, -20)], width=.6)
    for x, dx in ((20, 5), (-18, -8)):
        out += tube([(x, -9), (x + dx * .3, -3), (x + dx, 1)], [8, 5.500, 4], G, .5)[0] + path(f"M{x + dx - 5} 3L{x + dx - 2} 0H{x + dx + 2}L{x + dx + 4} 3z", R, width=.4)
    out += piece(G, [(-10, -18), (-6, -28), (4, -34), (14, -34)], [(14, -34), (10, -28), (15, -26)], [(15, -26), (8, -22), (11, -18)], [(11, -18), (0, -15), (-10, -18)], width=.55) + strokes([(12, -33), (0, -26), (-7, -19)], [(13, -26), (2, -21)], width=.4)
    out += piece(G, [(-22, -8), (-26, -18), (-25, -26)], [(-25, -26), (-32, -24), (-38, -24), (-39, -28), (-33, -31), (-27, -35), (-20, -34)], [(-20, -34), (-16, -26), (-12, -16)], [(-12, -16), (-22, -8)], width=.6)
    out += path("M-38 -26C-42 -27 -44 -25 -46 -28C-45 -23 -42 -23 -38 -24.500z", R, width=.4) + path("M-22 -34L-20 -40L-17 -33M-26 -34.500L-26 -40L-22 -35", G, width=.45) + circle(-29, -30, .8, K)
    return out + strokes(*[[(x, -17), (x + 3, -13), (x + 1, -9)] for x in (-8, 0, 8, 15)], width=.4)


def aqueduct_of_five():
    out = path("M-52 -26H52V0H47" + "".join(f"H{x + 6}V-11C{x + 6} -20 {x - 6} -20 {x - 6} -11V0" for x in (38, 19, 0, -19, -38)) + "H-52z", S, width=.7)
    marks = "M-52 -22H52M-52 -18H52" + "".join(f"M{x} {y}V{y + 4}" for y, o in ((-26, 0), (-22, 3), (-18, 0)) for x in range(-50 + o, 52, 6))
    return out + path(marks, width=.4)


T["111115"] = lambda: arms("y", V, 3, "CASAL DE CAMBRA", (turned(d.crescent(S), 0), 50, 21, 30), (star(5, S, 9), 50, 17, 18), (dragon_on_four(), 50, 50, 33), (aqueduct_of_five(), 50, 72, None, 104), (circle(0, 0, 12, G) + f'<circle r="12" fill="none" stroke="{K}" stroke-width=".7"/><circle r="9.500" fill="none" stroke="{K}" stroke-width=".4"/>' + circle(0, 0, 3.200, V) + f'<circle r="3.200" fill="none" stroke="{K}" stroke-width=".5"/>', 50, 99, 23))


def tower_of_colares():
    """White, wider below, a pointed gate and two slits. 38 wide, 60 high."""
    out = path("M-20 0C-14 -10 -13 -24 -12.500 -48H12.500C13 -24 14 -10 20 0z", S, width=.7) + path("M-15 -48V-60H-10V-56H-6V-60H-2V-56H2V-60H6V-56H10V-60H15V-48L12.500 -44H-12.500z", S, width=.7)
    out += courses(-12, 12, -43, -20, S) + courses(-14, 14, -20, -8, S) + courses(-18, 18, -8, 0, S)
    return out + path("M-5.500 0V-10C-5.500 -15 -2 -18 0 -20C2 -18 5.500 -15 5.500 -10V0z", K, width=.5) + "".join(path(f"M{x - 1.700} -36V-41C{x - 1.700} -44 {x + 1.700} -44 {x + 1.700} -41V-36z", K, width=.3) for x in (-6, 6))


def low_tree(seed=1):
    """A pine whose crown lies in three clouds. 26 wide, 34 high."""
    r = random.Random(seed)
    out = tube([(0, 0), (1, -10), (-3, -20)], [3.500, 3, 2], V, .5)[0] + tube([(0, -8), (6, -14), (8, -20)], [2.600, 2, 1.500], V, .5)[0]
    for x, y, w in ((8, -19, 8), (-5, -20, 8), (0, -28, 10)):
        pts = [(x + w * math.cos(a) * r.uniform(.9, 1.1), y + w * .52 * math.sin(a) * r.uniform(.85, 1.2)) for a in [i * math.tau / 11 for i in range(11)]]
        out += piece(V, [*pts, pts[0]], width=.55) + strokes([(x - w * .5, y), (x - w * .2, y - 1.500), (x, y + .5)], [(x + w * .1, y + 1), (x + w * .4, y - .5), (x + w * .6, y + 1)], width=.4)
    return out


def necklace(fill=G):
    return "".join(circle(8.500 * math.sin(a), -11 * math.cos(a), 1.500, fill) + f'<circle cx="{8.500 * math.sin(a):.2f}" cy="{-11 * math.cos(a):.2f}" r="1.500" fill="none" stroke="{K}" stroke-width=".4"/>' for a in [math.tau * i / 20 for i in range(20)])


T["111105"] = lambda: arms("Q wg", R, 4, "COLARES", *[(necklace(), x, 17, 25) for x in (18, 50, 82)], path("M-2 124V88C10 85 20 87 30 87H70C80 87 90 85 102 88V124z", V, width=.7), *pair(low_tree(1), 13, 71, 33), *pair(low_tree(3), 28, 77, 26), (tower_of_colares(), 50, 65, 60), path("M16 100l6 -2l5 2M40 98l7 -2l4 2M66 101l6 -2l6 2M34 108l6 -2l5 2M58 110l7 -2l5 1.500", line=K, width=.6))


def parchment(fill=R):
    """A sheet that curls at both ends. 28 wide, 30 high."""
    out = piece(fill, [(-9, -12), (-6, -4), (-9, 4), (-10, 10)], [(-10, 10), (6, 13)], [(6, 13), (9, 4), (6, -4), (8, -11)], [(8, -11), (-9, -12)], width=.65)
    out += path("M-13 -14H8C13 -14 13 -7 8 -8C11 -8 10 -11 8 -11H-9C-14 -8 -16 -12 -13 -14z", fill, width=.6)
    return out + path("M-10 8C-15 8 -15 15 -10 15H8C13 15 14 11 11 9C12 12 9 13 6 12H-9C-7 12 -7 8 -10 8z", fill, width=.6)


T["111310"] = lambda: arms("b", G, 3, "PONTE DO ROL", (cog(K, 12, 12), 17, 23, 27), (parchment(), 50, 21, 30), (three_ears(tie=R), 82, 23, 30), (stone_bridge([(0, 28, 25)], 42), 50, 77, None, 104), tide(94, [B, S, B, S], 2.600, 3))


def arch_of_myrtle():
    """The green arch of a feast: poles, beams, pinnacles, a round window and a cross. 58 wide, 100 high."""
    pole = lambda x, a, b, w=3: path(f"M{x - w / 2} {a}V{b}H{x + w / 2}V{a}z", V, width=.5)
    beam = lambda x0, x1, y, h=3: path(f"M{x0} {y}V{y - h}H{x1}V{y}z", V, width=.5)
    out = "".join(pole(x, 0, -52) for x in (-25, -15, 15, 25)) + beam(-28, 28, -14) + beam(-28, 28, -36) + beam(-29, 29, -50, 3.500)
    out += path("".join(f"M{s * 24} -36L{s * 16} -50M{s * 16} -36L{s * 24} -50M{s * 24} -17L{s * 16} -33M{s * 16} -17L{s * 24} -33" for s in (-1, 1)), line=V, width=1.400)
    out += path("M-13.500 -36C-12 -47 12 -47 13.500 -36M-13.500 -17C-10 -11 10 -11 13.500 -17", line=V, width=1.800) + path("M-7 -24H7V-32H-7zM0 -24V-32M-5 -17V-24M5 -17V-24", V, S, .6)
    out += "".join(pole(x, -50, -72, 2.600) for x in (-14, 14)) + beam(-17, 17, -70, 3) + f'<circle cx="0" cy="-60.500" r="7.500" fill="none" stroke="{V}" stroke-width="2"/>' + path("M0 -68V-53M-7.500 -60.500H7.500M-5.300 -66L5.300 -55M5.300 -66L-5.300 -55", line=V, width=1.100)
    out += path("M-14 -73L0 -92L14 -73M-7 -73L0 -83L7 -73", line=V, width=2.200) + beam(-15, 15, -72, 1.500)
    for x, y in ((-25, -53.500), (25, -53.500), (-15.500, -73), (15.500, -73)):
        out += path(f"M{x - 1.500} {y}V{y - 3}L{x - 3.500} {y - 5}L{x} {y - 12}L{x + 3.500} {y - 5}L{x + 1.500} {y - 3}V{y}z", V, width=.5)
    return out + path("M-1.200 -91V-97H-4V-99.400H-1.200V-103H1.200V-99.400H4V-97H1.200V-91z", V, width=.4)


T["111311"] = lambda: arms("p", S, 3, "RAMALHAL - TORRES VEDRAS", *pair(bunch(P, V), 17, 18, 29), (arch_of_myrtle(), 50, 57, 98))


def bramble_orle():
    """A white bramble that follows the edge of the shield, joined below. 94 wide, 110 high."""
    r, out = random.Random(7), ""
    for s in (-1, 1):
        line = figures.soft([(0, 106), (s * 14, 100), (s * 28, 88), (s * 38, 76), (s * 33, 62), (s * 41, 46), (s * 35, 30), (s * 41, 14), (s * 28, 6), (s * 14, 9), (s * 2, 5)], 6)
        line2 = figures.soft([(s * 24, 94), (s * 40, 88), (s * 34, 70), (s * 42, 58), (s * 34, 44), (s * 42, 30), (s * 36, 16)], 6)
        for ln in (line2, line):
            d_ = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in ln)
            out += path(d_, line=K, width=1.900) + path(d_, line=S, width=1.200)
            for i in range(4, len(ln) - 1, 4):
                (x, y), (x2, y2) = ln[i], ln[i + 1]
                a = math.degrees(math.atan2(y2 - y, x2 - x)) + (55 if i % 8 else -55)
                out += path(f"M0 0L6 0", line=S, width=.7).join([f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})">', d.leaf(1, 0, 0, 5, 2.200, S, .4) + "</g>"])
    return out + path("M-1.800 104L-1 114H1L1.800 104z", S, width=.5)


T["111316"] = lambda: arms("Q yb", B, 3, "SILVEIRA", (bramble_orle(), 50, 57, 104, 90), (sun(G, 14, False), 50, 53, 47), (fountain(12, (V, S), 5, 1.500), 50, 53, 27))


def low_pomegranate(leaf=S, fruit=R, arms_=((-1, 1, 6), (-1, .72, 14))):
    """A low plant, its long boughs hang to both sides and rise; round fruit. 84 wide, 42 high."""
    out = path("M-2 0C-1 -8 -1 -16 0 -24C1 -16 1 -8 2 0z", leaf, width=.5) + path("M-10 2C-5 -2 5 -2 10 2M-5 4L0 -1L5 4", line=leaf, width=1.200)
    lines = [[(0, -5), (-10, -8), (-20, -6), (-28, -10), (-33, -20), (-40, -30)], [(0, -4), (10, -8), (20, -6), (28, -10), (33, -20), (40, -30)], [(0, -9), (-6, -14), (-8, -22)], [(0, -9), (6, -14), (8, -22)], [(0, -20), (0, -32)]]
    for i, ln in enumerate(lines):
        out += branch(ln, leaf, "", leaf, "laurel", long=8, step=6, seed=i + 1)
    for x, y in ((-34, -26), (-26, -15), (-7, -20), (7, -20), (26, -15), (34, -26), (-17, -11), (17, -11)):
        out += circle(x, y, 2.800, fruit) + f'<circle cx="{x}" cy="{y}" r="2.800" fill="none" stroke="{leaf if leaf != fruit else K}" stroke-width=".6"/>'
    return out


def aqueduct_of_aguas():
    line = "M-52 -52H52V0H46"
    for x in (36, 0, -36):
        line += f"H{x + 14}V-22C{x + 14} -31 {x + 5} -35 {x} -36C{x - 5} -35 {x - 14} -31 {x - 14} -22V0"
    out = path(line + "H-52z", G, width=.7)
    marks = "".join(f"M-52 {y}H52" for y in (-48, -44, -40)) + "".join(f"M{x} {y}V{y + 4}" for i, y in enumerate((-52, -48, -44)) for x in range(-50 + i % 2 * 4, 53, 8)) + "".join(f"M{x} {y}H{x + 8}" for x in (-22, 14) for y in range(-36, 0, 4)) + "".join(f"M{x + (2.5 if i % 2 else 5.5)} {y}V{y + 4}" for x in (-22, 14) for i, y in enumerate(range(-36, 0, 4)))
    return out + path(marks, width=.45) + "".join(rect(x - 3.500, -47, 7, 3.500, V, .5) for x in (-18, 18))


T["111513"] = lambda: arms("y", V, 4, "ÁGUAS LIVRES", (sails(S, S), 50, 16, 27), (aqueduct_of_aguas(), 50, 62, None, 104), (low_pomegranate(), 50, 92, None, 76))


def tree_of_alfragide():
    """A bare white tree with a thick stem and three hands of leaves; eleven gold fruits, split. 100 wide, 104 high."""
    out = piece(S, [(-20, 6), (-22, -1), (-12, -1), (-7, -10), (-6, -26), (-7, -44), (-10, -54)], [(-10, -54), (-3, -56), (0, -60), (3, -56), (10, -54)], [(10, -54), (7, -44), (6, -26), (7, -10), (12, -1), (22, -1), (20, 6)], [(20, 6), (12, 3), (6, 5), (2, 9), (-4, 5), (-12, 4), (-20, 6)], width=.7)
    boughs = [[(-8, -52), (-18, -58), (-30, -56), (-42, -58)], [(-24, -57), (-30, -66), (-38, -76)], [(8, -52), (18, -58), (30, -56), (42, -58)], [(24, -57), (30, -66), (38, -76)], [(-3, -56), (-2, -70), (0, -90)], [(3, -56), (10, -66), (14, -76)], [(-3, -58), (-10, -66), (-14, -76)]]
    for i, ln in enumerate(boughs):
        out += branch(ln, S, "", S, "laurel", long=11, step=8, seed=i + 1)
    for x, y, a in ((0, -94, 0), (-40, -88, -8), (40, -88, 8), (-24, -80, -15), (24, -80, 15), (-10, -73, -10), (10, -73, 10), (-46, -56, -20), (46, -56, 20), (-24, -46, 200), (24, -46, 160)):
        out += f'<g transform="translate({x} {y}) rotate({a}) scale(.78)">{pomegranate(G, R)}</g>'
    return out


T["111512"] = lambda: arms("w", B, 3, "ALFRAGIDE - AMADORA", (tree_of_alfragide(), 50, 55, 102, 96), *[(path("M-10 5L0 -5L10 5L8 8L0 0L-8 8z", S, width=.4), x, y, None, 20) for x, y in ((21, 70), (13, 84), (29, 84))], (sails(S, S), 80, 78, 32), folds="looped")


def small_pomegranate_bush():
    """Green, spread to both sides, with red split fruits. 72 wide, 34 high."""
    out = path("M-3 0C-2 -8 -4 -12 -10 -14H10C4 -12 2 -8 3 0z", V, width=.5)
    for i, ln in enumerate(([(0, -8), (-12, -14), (-24, -14), (-33, -20)], [(-10, -13), (-20, -8), (-28, -4)], [(0, -8), (12, -14), (24, -14), (33, -20)], [(10, -13), (20, -8), (28, -4)], [(0, -10), (-6, -20), (-12, -28)], [(0, -10), (6, -20), (12, -28)], [(0, -10), (0, -20), (0, -30)])):
        out += branch(ln, V, "", V, "laurel", long=10, step=5.500, seed=i + 1)
    for x, y, a in ((-31, -22, -50), (31, -22, 50), (-27, -4, -120), (27, -4, 120), (-13, -24, -20), (13, -24, 20)):
        out += f'<g transform="translate({x} {y}) rotate({a})">' + circle(0, 0, 4.300, V) + f'<circle r="4.300" fill="none" stroke="{K}" stroke-width=".5"/>' + path("M0 -4C3 -1.500 3 2 0 4C-3 2 -3 -1.500 0 -4z", R, width=.4) + path("M-1.500 -4L-2.500 -6.500L0 -5.500L2.500 -6.500L1.500 -4z", V, width=.35) + "</g>"
    return out


def half_sun():
    """A red sun that hangs from the upper edge. 66 wide, 34 high."""
    pts = []
    for i in range(27):
        a = math.radians(-104 + 208 * i / 26)
        k = 17 if i % 2 == 0 else (31 if i % 4 == 1 else 25)
        pts.append((k * math.sin(a), k * math.cos(a) * .95))
    return path("M-20 -3L" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "L20 -3z", R, width=.6)


def lark():
    """A white bird that stands and looks to the left. 26 wide, 26 high."""
    out = path("M-1 -6L0 -1L-4 0M0 -1L3 .500M3 -6L4 -1L0 0M4 -1L7 .500", line=R, width=1.100)
    out += piece(S, [(-7, -20), (-9, -13), (-6, -7), (1, -5), (7, -8)], [(7, -8), (15, -6), (14, -9), (6, -14), (0, -19)], [(0, -19), (-1, -23), (-4, -25), (-7, -23), (-7, -20)], width=.6) + path("M-7 -22.500L-11 -21L-7 -20.500z", R, width=.35)
    return out + strokes([(-3, -15), (4, -13), (11, -8)], [(-3, -15), (0, -9), (8, -8)], [(1, -11), (7, -10)], width=.4) + circle(-4.500, -22.500, .7, K) + path("M-3 -25L-.5 -26.500L-1.500 -23.500z", S, width=.35)


def lime_kiln():
    out = path("M-8 0V-9C-8 -19 8 -19 8 -9V0z", S, width=.6) + path("M-4.500 0V-8C-4.500 -14 4.500 -14 4.500 -8V0z", R, width=.55)
    return out + path("M-8 -4H-4.500M-8 -8.500H-4.500M8 -4H4.500M8 -8.500H4.500M-6.500 -13L-3.700 -10.700M6.500 -13L3.700 -10.700M-2.200 -16.300L-1.200 -12.700M2.200 -16.300L1.200 -12.700", width=.45)


T["111514"] = lambda: arms("r", S, 3, "ENCOSTA DO SOL", (half_sun(), 50, 14, None, 66), path("M-2 124V88L50 67L102 88V124z", V, width=.7), (small_pomegranate_bush(), 50, 54, 33), (lime_kiln(), 50, 93, 21), *pair(M(lark()), 26, 90, 22), folds="looped")


def tower_of_falagueira():
    """White, two storeys, red gate. 32 wide, 62 high."""
    out = path("M-14.500 0L-12.500 -34H12.500L14.500 0z", S, width=.7) + path("M-14 -34V-40H-10V-37.500H-6V-40H-2V-37.500H2V-40H6V-37.500H10V-40H14V-34z", S, width=.6) + path("M-10.500 -38V-54H10.500V-38z", S, width=.7) + path("M-13 -54V-61H-9V-58H-5V-61H-2V-58H2V-61H5V-58H9V-61H13V-54z", S, width=.6)
    out += courses(-12.500, 12.500, -33, 0, S) + courses(-10, 10, -53, -41, S)
    return out + path("M-4.500 0V-17C-4.500 -23 4.500 -23 4.500 -17V0z", R, width=.7)


def branch_of_pomegranate(fruit=S, leaf=S):
    """One split fruit at the end of a twig with two leaves. 34 wide, 24 high."""
    out = path("M-6 -3L8 3L16 4", line=K, width=2) + path("M-6 -3L8 3L16 4", line=leaf, width=1.200) + d.leaf(7, 3, -55, 15, 4.500, leaf, .5) + d.leaf(9, 3, 55, 14, 4.500, leaf, .5) + path("M8 1L14 -8M10 5L16 13", width=.4)
    return out + f'<g transform="translate(-9 -4) rotate(-55)">' + circle(0, 0, 8.200, fruit) + f'<circle r="8.200" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M-3 -7.500L-5 -12L-2 -10.500L0 -13.500L2 -10.500L5 -12L3 -7.500z", fruit, width=.5) + path("M1 -7C6 -3 6 3 0 8C-3 3 -2 -3 1 -7z", R, width=.5) + "</g>"


T["111515"] = lambda: arms("w", V, 4, "FALAGUEIRA-VENDA NOVA", *pair(branch_of_pomegranate(), 28, 23, 27), *pair(tower_of_falagueira(), 32, 71, 58, False), folds="looped")


def mine_of_agua():
    """The mouth of a mine: black rough stones with white joints, a gate and two windows of stone. 72 wide, 34 high."""
    from shapely.ops import voronoi_diagram
    from shapely.geometry import MultiPoint
    r = random.Random(12)
    shape = Polygon([(-36, 2), (-28, -9), (-24, -15), (22, -16), (28, -9), (36, 1), (26, 10), (12, 16), (-10, 17), (-26, 11)])
    seeds = [(x + r.uniform(-1.800, 1.800), y + r.uniform(-1.500, 1.500)) for x in range(-38, 40, 6) for y in range(-18, 20, 6)]
    out = ""
    for cell in voronoi_diagram(MultiPoint(seeds)).geoms:
        part = cell.buffer(-.500).intersection(shape)
        for g in getattr(part, "geoms", [part]):
            if not g.is_empty and g.area > 1.500:
                out += path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in g.exterior.coords[:-1]) + "z", K, width=.2)
    for x, y, w, h in ((-17, -7, 6, 12), (17, -7, 6, 12), (0, -5, 9, 20)):
        out += rect(x - w / 2, y, w, h, S, .4) + path("".join(f"M{x - w / 2} {y + h * k / 4}h{w}" for k in (1, 2, 3)) + f"M{x - w / 6:.1f} {y}v{h}M{x + w / 6:.1f} {y}v{h}", line=K, width=.7)
    return out


T["111516"] = lambda: arms("w", B, 3, "MINA DE ÁGUA", (mitre(R, G), 50, 24, 40), *pair(turned(pomegranate(G, R), -28), 15, 19, 30), *pair(sails(S, S) + path("M" + "L".join(f"{28 * math.sin(a):.2f} {-28 * math.cos(a):.2f}" for a in [math.tau * i / 8 for i in range(8)]) + "z", line=R, width=1.300), 22, 59, 31, False), path("M-2 124V102C14 82 32 74 50 74C68 74 86 82 102 102V124z", S, width=.7), (mine_of_agua(), 50, 98, None, 70), folds="looped")


def bell_arch():
    """A small arch with a cross on its top and a gold bell. 34 wide, 54 high."""
    out = path("M-16 0V-4H16V0zM-14.500 -4V-7H-6V-4zM14.500 -4V-7H6V-4z", S, width=.6) + path("M-13 -7V-26H-7V-7zM13 -7V-26H7V-7z", S, width=.6) + path("M-14 -26V-29H-6V-26zM14 -26V-29H6V-26z", S, width=.55)
    out += path("M-13 -29C-13 -38 -7 -43 0 -43C7 -43 13 -38 13 -29H7C7 -33 4 -37 0 -37C-4 -37 -7 -33 -7 -29z", S, width=.6) + path("M-1.200 -43V-48H-4V-50.400H-1.200V-54H1.200V-50.400H4V-48H1.200V-43z", S, width=.5)
    return out + path("M-7 -21C-3 -24 3 -24 7 -21C3 -18 -3 -18 -7 -21z", G, width=.5) + path("M-2 -23V-27C-2 -29 2 -29 2 -27V-23z", G, width=.45) + piece(G, [(-2.500, -19), (-3.500, -13), (-6, -7.500)], [(-6, -7.500), (6, -7.500)], [(6, -7.500), (3.500, -13), (2.500, -19)], [(2.500, -19), (-2.500, -19)], width=.6) + path("M-4.500 -10.500H4.500", width=.4)


T["111317"] = lambda: arms("Q pw", V, 4, "TURCIFAL", *pair(bunch(P, G), 20, 21, 31), (bell_arch(), 50, 58, 56), (turned(ear(G, stalk=24, n=9), 52), 62, 90, 34), (turned(ear(G, stalk=24, n=9), -52), 38, 90, 34), (bow(R), 50, 108, 11))
T["111318"] = lambda: arms("w", V, 3, "VENTOSA - TORRES VEDRAS", *pair(bunch(G, G), 14, 15, 22), (sails(S, K), 50, 35, 56), path("M-4 124V116L50 70L104 116V124z", G, width=.7), (bunch(P, V), 50, 95, 32))


def tree_of_vialonga():
    """A round green crown on a black stem with black roots. 66 wide, 76 high."""
    out = "".join(tube([(0, -4), (s * a, 1), (s * b, c)], [5, 3, .6], K, .4)[0] for s in (-1, 1) for a, b, c in ((8, 20, 2), (6, 13, 6), (2, 5, 7))) + tube([(0, 0), (-1, -16), (0, -30)], [6, 5, 6], K, .4)[0]
    r = random.Random(6)
    for a in (-72, -48, -24, 0, 24, 48, 72):
        x, y = 27 * math.sin(math.radians(a)), -40 - 24 * math.cos(math.radians(a))
        mid = (x * .45, (-28 + y) / 2 - 1)
        out += tube([(0, -26), mid, (x, y)], [4, 2.600, .8], K, .3)[0]
    for ring_, n in ((1, 26), (.74, 20), (.48, 13), (.2, 6)):
        for i in range(n):
            a = math.tau * i / n + r.uniform(-.12, .12)
            x, y = 27 * ring_ * math.sin(a), -45 - 22 * ring_ * math.cos(a)
            if y < -27 or abs(x) > 9:
                out += d.leaf(x, y, math.degrees(a) - 90 + r.uniform(-50, 50), 7.500, 2.900, V, .4)
    return out


T["111408"] = lambda: arms("Q bw", S, 4, "VIALONGA", (cob(R, V), 17, 21, 28), (cog(B, 12, 12), 80, 20, 28), (tree_of_vialonga(), 50, 73, 76))


def memorial():
    """The memorial of Odivelas: a gable with an arch on small columns, on two steps of stone. 66 wide, 84 high."""
    out = path("M-33 0V-9H33V0zM-30 -9V-19L-27 -21H27L30 -19V-9z", G, width=.7) + path("M-24 -21V-53H24V-21z", G, width=.7)
    out += path("M-28 -53V-61L0 -78L28 -61V-53z", G, width=.7) + path("M-30 -59L0 -78L30 -59V-63L0 -82L-30 -63z", G, width=.65) + path("M-12 -53C-12 -62 -6 -68 0 -71C6 -68 12 -62 12 -53z", B, width=.6)
    out += path("M-26 -53H26V-56.500H-26zM-26 -48H26V-51H-26z", G, width=.55)
    for x in (-11.500, 0, 11.500):
        out += path(f"M{x - 4} -21V-38C{x - 6} -41 {x - 3} -45 {x} -45C{x + 3} -45 {x + 6} -41 {x + 4} -38V-21z", B, width=.6)
    out += path("M-33 -4.500H33M-30 -14H30" + "".join(f"M{x} -4.500V0M{x + 6} -9V-4.500" for x in range(-26, 30, 13)) + "".join(f"M{x} -14V-9M{x + 5} -19V-14" for x in range(-22, 28, 11)) + "".join(f"M{s * 24} {y}H{s * 16.500}" for s in (-1, 1) for y in (-27, -33, -39)), width=.45)
    return out + path("M-1.300 -81V-83C-4 -82 -4 -86 -1.500 -85.500C-3 -88.500 3 -88.500 1.500 -85.500C4 -86 4 -82 1.300 -83V-81z", G, width=.5)


T["111603"] = lambda: arms("G yb", B, 5, "CIDADE DE ODIVELAS", (memorial(), 50, 52, 84))


def bandstand():
    """A round pavilion for music: a pointed roof on thin posts above a railing. 44 wide, 48 high."""
    out = path("M-21 0V-3H21V0zM-19 -3V-11H19V-3z", S, width=.6) + path("M-13 -3V-11M-6 -3V-11M0 -3V-11M6 -3V-11M13 -3V-11", width=.45)
    out += path("M-20 -11V-18H20V-11M-20 -15H20" + "".join(f"M{x} -11V-18" for x in range(-18, 19, 3)), line=S, width=.9) + "".join(path(f"M{x - .8} -11V-30H{x + .8}V-11z", S, width=.4) for x in (-19, -11, -4, 4, 11, 19))
    return out + path("M-22 -30H22V-33H-22z", S, width=.55) + path("M-22 -33C-12 -36 -5 -40 -2 -45H2C5 -40 12 -36 22 -33z", S, width=.6) + path("M-12 -33C-7 -37 -3 -41 -1 -45M12 -33C7 -37 3 -41 1 -45M0 -33V-45", width=.4) + path("M-1 -45V-52H1V-45z", S, width=.4) + path("".join(f"M{x} -30V-28" for x in range(-20, 21, 4)), line=S, width=1.300)


T["111012"] = lambda: arms("Q yb", B, 4, "UNIÃO DAS FREGUESIAS DE ALGÉS,\n=LINDA-A-VELHA E CRUZ QUEBRADA-DAFUNDO", (bandstand(), 27, 33, 46), (path("M-2.500 -4V-32H-14V-37H-2.500V-46H2.500V-37H14V-32H2.500V-4z", G, width=.65) + path("M-4.500 -4V-9H4.500V-4zM-19 0V-4H19V0z", G, width=.6), 73, 33, 44), (stone_bridge([(-32, 13, 17), (0, 13, 17), (32, 13, 17)], 24, 0, S, K), 50, 80, None, 104), tide(92, [S, B, S, B, S, B], 2.200, 3))
