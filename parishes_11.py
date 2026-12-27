"""Flags of the parishes of the district of Lisbon, drawn from their descriptions in the Diário da República. See parishes.py."""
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
