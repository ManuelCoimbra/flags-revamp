"""The parishes of the district of Santarém."""
from parishes_10 import *
from parishes_10 import cos_, sin_


UNION = "UNIÃO DAS FREGUESIAS DE "


def twig(points, leaf=V, fruit=K, stem=None, step=6, long=11, broad=3.200, every=2, nut=2, bare=0, spread=42):
    """A twig along a curve, narrow leaves in pairs, fruit between them. points: its spine from foot to tip."""
    from shapely.geometry import LineString
    fine = c.smooth(points) if hasattr(c, "smooth") else points
    line, stem = LineString(fine), stem or leaf
    out, n, fruits = tube(points, [1.800] * (len(points) - 1) + [1], stem, .4)[0], int(line.length // step), ""
    from math import atan2, degrees
    for i in range(1 + int(bare * n), n + 1):
        at = i * step
        a, b = line.interpolate(at - .5), line.interpolate(at + .5)
        turn = degrees(atan2(b.y - a.y, b.x - a.x))
        size = long * (1 - .25 * i / (n + 1))
        out += "".join(d.leaf(a.x, a.y, turn + s * spread, size, broad, leaf, .45) for s in (-1, 1))
        if fruit and i % every == 0:
            s = 1 if i % (2 * every) else -1
            fruits += circle(a.x + s * 4.200 * cos_(turn + 95), a.y + s * 4.200 * sin_(turn + 95), nut, fruit) + f'<circle cx="{a.x + s * 4.2 * cos_(turn + 95):.1f}" cy="{a.y + s * 4.2 * sin_(turn + 95):.1f}" r="{nut}" fill="none" stroke="{K}" stroke-width=".4"/>'
    end, before = line.interpolate(line.length), line.interpolate(line.length - 1)
    return out + d.leaf(end.x, end.y, degrees(atan2(end.y - before.y, end.x - before.x)), long * .8, broad, leaf, .45) + fruits


def upright_twig(leaf=V, fruit=K):
    """An upright olive twig. 18 wide, 48 high."""
    return twig([(0, 23), (-1, 5), (1, -18)], leaf, fruit)


def crossed_twigs(leaf=V, fruit=K, wide=36, high=62, foot=12, bare=.25, **more):
    """Two olive twigs, crossed, their feet bare. 2 * wide + 12 broad."""
    one = twig([(-foot, high / 2), (wide * .35, high * .06), (wide, -high / 2)], leaf, fruit, bare=bare, **more)
    return M(one) + one


# Abrantes
def pine_with_roots(nut=G, crown=V, stem=None):
    """A pine: three pairs of rising boughs with tufts of needles, cones, roots. 56 wide, 70 high."""
    stem = stem or crown
    tuft = lambda *a: needles(*a).replace(f'"{V}"', f'"{crown}"')
    out = tube([(0, 35), (0, 15), (0, -22)], [6.500, 5, 2.500], stem, .55)[0] + "".join(path(f"M{s} 31C{s * 6} 35 {s * 10} 32 {s * 17} 36C{s * 10} 37.500 {s * 5} 38 {s} 36z", stem, width=.45) for s in (-1, 1))
    for y, w in ((8, 22), (-5, 21), (-15, 13)):
        for s in (-1, 1):
            out += tube([(0, y), (s * w * .55, y - 3), (s * w, y - 9)], [3.200, 2.400, 1.300], stem, .4)[0] + "".join(tuft(s * w * t, y - 2 - 7 * t * t, s * (15 + 40 * t), 10, 6, 130) for t in (.45, .75, 1))
    cone = path("M0 -3.600C3 -2 3 2 0 3.600C-3 2 -3 -2 0 -3.600z", nut, width=.45) + path("M-2 -1L1.800 2M2 -1L-1.800 2", width=.35)
    return out + tuft(0, -20, 0, 12, 8, 150) + "".join(group(cone, x, y) for x, y in ((-15, 2), (-7, 7), (7, 7), (15, 2), (-13, -11), (13, -11), (0, -6)))


def chestnut_split_burrs():
    """A green chestnut with roots, red burrs split in gold. 60 wide, 66 high."""
    burr = "".join(path(f"M0 0V-4.600", line=R, width=.9, more=f' transform="rotate({a})"') for a in range(0, 360, 30)) + circle(0, 0, 3.300, R) + path("M-1.300 -2.300C.600 -.8 .600 .8 -1.300 2.300C2 2 2 -2 -1.300 -2.300z", G, width=.3)
    return group(leafy_tree(V, w=58, high=66, leaves=80, seed=5, long=8, thick=4.500), 0, 33) + "".join(group(burr, x, y) for x, y in ((-19, -4), (-9, -13), (2, -4), (0, -23), (12, -14), (19, -3), (-10, 3), (11, 4)))


T["140121"] = lambda: arms("r", G, 3, UNION + "ALDEIA DO MATO E SOUTO", (c.bunch(P), 50, 17, 30), (chestnut_split_burrs(), 27, 55, 48), (pine_with_roots(), 75, 55, 48), tide(82, [B, S, B], 2.600, 3), scroll=S)


def river_boat(hull=K, cloth=B, trim=S, mast=None):
    """A river boat to the left: a tall mast with one large sail from a long yard, ropes. 62 wide, 88 high."""
    mast = mast or hull
    out = path("M8 -40L4 30M3 -34L16 -37M5 -36L20 28M5 -36L25 29", line=K, width=1.900 if mast != K else 1) + (path("M8 -40L4 30M3 -34L16 -37", line=mast, width=1.900))
    out += path("M5 -37L20 28M5 -37L25 29M7 -30L-26 21", line=K if mast == K else mast, width=.7)
    out += piece(cloth, [(4, -32), (-2, -10), (-16, 12), (-24, 16)], [(-24, 16), (-12, 17), (-2, 21), (5, 24)], [(5, 24), (0, 6), (2, -14), (4, -32)], width=.65)
    out += piece(hull, [(-31, 14), (-27, 24), (-12, 28), (12, 29), (31, 28)], [(31, 28), (30, 35), (26, 38)], [(26, 38), (0, 39), (-16, 38)], [(-16, 38), (-28, 32), (-31, 14)], width=.7)
    return out + strokes([(-29, 21), (-24, 29), (-10, 32.500), (12, 33.500), (30, 32)], line=trim, width=1.300) + path("M27 28V22M24 24H30", line=hull if hull != K else K, width=1.300)


T["140122"] = lambda: arms("b", G, 3, UNION + "ALVEGA E CONCAVADA", *pair(upright_twig(), 18, 41, 48), (river_boat(), 50, 47, 76), tide(83, [B, S, B, S], 2.600, 3), scroll=S)


def stripped_cork_oak(crown=V, bare=R, stem=None):
    """A cork oak with roots, its trunk stripped. 74 wide, 80 high."""
    out = big_oak(crown, 74, 82, 7).replace(f'"{V}"', f'"{crown}"')
    return group(out, 0, 41) + path("M-3.900 13C-3 19 -3 26 -4 31H4C3 26 3 19 3.900 13z", bare, width=.55)


T["140104"] = lambda: arms("b", G, 3, "BEMPOSTA - ABRANTES", *pair(recoloured(rice(), B, R).replace(f'stroke="{B}"', f'stroke="{R}"'), 17, 66, 34), (stripped_cork_oak(), 50, 47, 86), tide(91, [B, S, B, S], 2.400, 3))


def acorn_on_leaves():
    """A gold acorn upright between four green oak leaves. 30 wide, 30 high."""
    out = path("M0 15V-4", line=V, width=1.800) + "".join(oak_leaf(0, y, a, .75, V) for y, a in ((4, -65), (4, 65), (8, -110), (8, 110)))
    return out + group(acorn(G, V), 0, -3, 1.700)


def tied_axes():
    """Two black axes on red shafts, crossed, tied with a long blue ribbon. 66 wide, 56 high."""
    one = path("M-1.700 -25H1.700V28H-1.700z", R, width=.6) + path("M2.500 -20V-10H-3C-8 -10 -11 -7 -15 -3C-17 -9 -17 -18 -14.500 -26C-11 -22 -7 -20 -3 -20z", K, S, .5)
    ribbon = "".join(path(f"M{s * 3} 2C{s * 10} -14 {s * 14} -24 {s * 4} -24C{s * -4} -24 {s * -4} -12 0 0C{s * 12} 16 {s * 30} 0 {s * 26} 18C{s * 25} 24 {s * 22} 24 {s * 25} 31", line=q, width=w) for q, w in ((K, 3.800), (B, 2.800)) for s in (-1, 1))
    one = M(one)
    return ribbon + M(turned(one, 45)) + turned(one, 45) + circle(0, 1.500, 5, B) + f'<circle cy="1.500" r="5" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M-4 -1L4 4M-4 4L4 -1", line=S, width=.5)


T["140119"] = lambda: arms("b", S, 3, "CARVALHAL - ABRANTES", (c.lis(B), 50, 18, 31), *pair(acorn_on_leaves(), 17, 18, 27), (tied_axes(), 50, 61, None, 72), (circle(0, 0, 12, B) + "".join(path(f"M{-w} {y}C{-w * .7:.1f} {y - 3} {-w * .4:.1f} {y - 3} {-w * .1:.1f} {y}S{w * .5:.1f} {y + 3} {w} {y}", line=S, width=2) for y, w in ((-6, 9.300), (0, 11.300), (6, 9.300))) + f'<circle r="12" fill="none" stroke="{K}" stroke-width=".7"/>', 50, 100, 24))


def lightning(fill=R):
    """An electric bolt, its point down. 12 wide, 46 high."""
    return path("M3 -23L-6 1L0 -1L-3 23L6 -5L0 -3L7 -23z", fill, width=.6)


def red_fish():
    """A red fish to the left with a white eye. 24 wide, 10 high."""
    return path("M-12 0C-7 -5 1 -5 7 -1L12 -5L11 0L12 5L7 1C1 5 -7 5 -12 0zM-3 -3.800L1 -7L4 -2.800z", R, width=.5) + circle(-8, -.8, .9, S) + path("M-5 -3C-3.500 -1 -3.500 1 -5 3", line=S, width=.5)


T["140118"] = lambda: arms("r", G, 3, "FONTES - ABRANTES", *pair(lightning(), 15, 34, 48), (pine_with_roots(R), 50, 38, 68), tide(80, [B, S, B], 2.600, 3), *((red_fish(), x, 98, None, 24) for x in (36, 64)))


def water_mill_wheel():
    """A red mill wheel seen askew, eight boards. 26 wide, 42 high."""
    out = "".join(f'<ellipse cx="{x}" rx="10" ry="20" fill="none" stroke="{K}" stroke-width="4.200"/><ellipse cx="{x}" rx="10" ry="20" fill="none" stroke="{R}" stroke-width="3"/>' for x in (3,))
    out += "".join(path(f"M{-3 + 10 * cos_(a):.1f} {20 * sin_(a):.1f}L{3 + 10 * cos_(a):.1f} {20 * sin_(a):.1f}", line=q, width=w) for a in range(0, 360, 30) for q, w in ((K, 3), (R, 1.900)))
    out += "".join(path(f"M{-3 - 9 * cos_(a):.1f} {-18 * sin_(a):.1f}L{-3 + 9 * cos_(a):.1f} {18 * sin_(a):.1f}", line=q, width=w) for q, w in ((K, 3), (R, 1.900)) for a in (0, 45, 90, 135))
    return out + f'<ellipse cx="-3" rx="10" ry="20" fill="none" stroke="{K}" stroke-width="4.200"/><ellipse cx="-3" rx="10" ry="20" fill="none" stroke="{R}" stroke-width="3"/>' + circle(-3, 0, 2.800, R) + f'<circle cx="-3" r="2.800" fill="none" stroke="{K}" stroke-width=".5"/>'


def flat_river_boat():
    """A long flat red boat with one thwart, no sail. 86 wide, 18 high."""
    out = piece(R, [(-43, -9), (-30, -4), (0, -1), (30, -2), (43, -5)], [(43, -5), (41, 4), (35, 9)], [(35, 9), (0, 11), (-25, 9)], [(-25, 9), (-37, 3), (-43, -9)], width=.75)
    return out + strokes([(-41, -5), (-25, 2), (0, 4), (30, 3), (42, 0)], [(-20, -2), (-16, 3)], [(10, -1), (12, 4)], [(22, -1.500), (24, 3.500)], width=.6)


T["140105"] = lambda: arms("b", G, 3, "MARTINCHEL", (crossed_twigs(wide=36, high=60, foot=9, step=7.500, long=14, nut=2.200, bare=.2), 50, 41, 68), (water_mill_wheel(), 50, 25, 36), (flat_river_boat(), 50, 85, None, 82), tide(93, [B, S, B], 2.400, 3), folds="looped")


def red_round_mat():
    """A round red mat of plaited rings with white lines. 34 wide."""
    out = circle(0, 0, 17, R) + f'<circle r="17" fill="none" stroke="{K}" stroke-width=".7"/>'
    for r, n in ((14.500, 26), (10.800, 20), (7.200, 14), (3.800, 8)):
        out += "".join(path(f"M{r * cos_(a):.1f} {r * sin_(a):.1f}L{(r + 2.2) * cos_(a + 180 / n):.1f} {(r + 2.2) * sin_(a + 180 / n):.1f}", line=S, width=.7) for a in (i * 360 / n for i in range(n)))
        out += f'<circle r="{r - .6}" fill="none" stroke="{S}" stroke-width=".55"/>'
    return out + circle(0, 0, 1.300, G)


def arched_tile():
    """A red roof tile seen from its end. 22 wide, 20 high."""
    return path("M-11 9C-12 -6 -7 -11 0 -11C7 -11 12 -6 11 9H6.500C6.500 -3 4 -6 0 -6C-4 -6 -6.500 -3 -6.500 9z", R, width=.65) + path("M-10.500 5C-9 -5 -6 -8.500 0 -8.500C6 -8.500 9 -5 10.500 5", width=.45)


T["140106"] = lambda: arms("r", G, 3, "MOURISCAS", (crossed_twigs(wide=35, high=78, foot=30, step=6.500, long=12, bare=.5), 50, 50, 76), (red_round_mat(), 50, 25, 35), *pair(arched_tile(), 16, 60, 20), tide(91, [B, S, B], 2.400, 3), folds="looped")


def low_white_house():
    """A low white house, green door and window, red tiled roof, chimney. 72 wide, 42 high."""
    out = path("M12 -21H25V-13H12z", S, width=.6) + path("M-34 -5H34V21H-34z", S, width=.7) + path("M-22 0H-10V21H-22zM10 0H22V21H10z", V, width=.6)
    out += path("M-32 -16H32L37 -4H-37z", R, width=.7) + path("".join(f"M{x * .87:.1f} -16L{x} -4" for x in range(-32, 35, 5)), line=S, width=.55)
    return out + path("M-37 -4" + "q2.310 3.400 4.625 0" * 16, line=K, width=.7)


T["140107"] = lambda: arms("y", B, 3, "PEGO - ABRANTES", (M(twig([(0, 10), (12, 2), (24, -2), (38, -8)], G, G, G, long=9, nut=1.500)) + twig([(0, 10), (12, 2), (24, -2), (38, -8)], G, G, G, long=9, nut=1.500), 50, 17, None, 82), (low_white_house(), 50, 57, None, 76), *(bar(y, 5, S, 2, 3) for y in (87, 97, 107)))


def square_millstone(fill=S, hole=B):
    """A round millstone with a square hole. 27 wide."""
    return circle(0, 0, 13, fill) + f'<circle r="13" fill="none" stroke="{K}" stroke-width=".8"/><circle r="11.200" fill="none" stroke="{K}" stroke-width=".4"/>' + path("M-2.200 -2.200H2.200V2.200H-2.200z", hole, width=.6)


T["140108"] = lambda: arms("y", B, 3, "RIO DE MOINHOS - ABRANTES", *pair(square_millstone(), 20, 17, 23), (river_boat(G, S, R), 50, 59, 76), tide(94, [S, B, S], 2.200, 4))


def knife_and_palm():
    """A white broad knife with a red haft and a gold palm, crossed. 44 wide, 40 high."""
    knife = piece(S, [(-2.500, 8), (-4, -8), (3, -24)], [(3, -24), (4.500, -8), (2.500, 8)], [(2.500, 8), (-2.500, 8)], width=.6) + path("M-1.700 8H1.700V24H-1.700z", R, width=.55)
    return turned(knife, 40) + turned(palm(G, 46), -44, 14, 16)


T["140123"] = lambda: arms("y", B, 3, "UNIÃO DAS FREGUESIAS DE\n=SÃO FACUNDO E VALE DAS MÓS", (knife_and_palm(), 50, 24, 40), *((square_millstone(G), x, y, 28) for x, y in ((20, 58), (80, 58), (50, 92))), scroll=S)


def balance_of_the_sword():
    """A gold balance whose beam hangs from an upright flaming gold sword. 82 wide, 40 high."""
    out = path("M-32 -14C-20 -20 -10 -12 0 -16C10 -12 20 -20 32 -14", line=K, width=3) + path("M-32 -14C-20 -20 -10 -12 0 -16C10 -12 20 -20 32 -14", line=G, width=2) + circle(0, -17, 2.200, G)
    for s in (-1, 1):
        out += path(f"M{s * 32} -14L{s * 32 - 8} 12M{s * 32} -14L{s * 32 + 8} 12M{s * 32} -14V13", line=G, width=.8) + path(f"M{s * 32 - 10} 12H{s * 32 + 10}C{s * 32 + 7} 18 {s * 32 - 7} 18 {s * 32 - 10} 12z", G, width=.55)
    return out + path("M0 -15C-3 -10 2 -7 -1.500 -2C-3.500 2 -.5 4 -1.500 8H1.500C.5 4 3.500 2 1.500 -2C-1 -7 3 -10 0 -15z", G, width=.45) + path("M-6 8H6V10H-6zM-1 10H1V16H-1z", G, width=.45) + circle(0, 17, 1.600, G)


T["140124"] = lambda: arms("w", B, 3, "UNIÃO DAS FREGUESIAS DE\n=SÃO MIGUEL DO RIO TORTO E ROSSIO AO SUL DO TEJO", (balance_of_the_sword(), 50, 24, None, 84), (river_boat(G, S, R), 50, 69, 62), tide(97, [S, B, S], 2.200, 4), scroll=S)


def tramagueira():
    """A green twig of tamarisk: thin needles, a head of small white flowers. 24 wide, 74 high."""
    r, out = random.Random(4), path("M22 38C8 24 -3 4 -6 -22", line=V, width=2.200)
    out += "".join(needles(x, y, a, 11, 4, 60) for x, y, a in ((9, 23, -60), (9, 23, 60), (4, 15, -60), (3, 14, 50), (0, 6, -55), (-1, 4, 45), (-3, -5, -50), (-4, -8, 40), (-5, -14, -40), (-5, -16, 35)))
    out += path("M-6 -14C-13 -22 -12 -32 -4 -38C2 -32 1 -22 -6 -14z", V, width=.5)
    return out + "".join(circle(x, y, 1.250, S) + f'<circle cx="{x}" cy="{y}" r="1.250" fill="none" stroke="{K}" stroke-width=".3"/>' for x, y in ((-6 + 1.200 * (i % 2) + (j - 1) * 3.400 * (1 - abs(i - 2.500) / 5), -18 - i * 3.200) for i in range(6) for j in range(3)))


T["140115"] = lambda: arms("Q by", G, 4, "TRAMAGAL", (tramagueira(), 31, 42, 74), (twig([(-22, 38), (-7, 24), (6, 2), (8, -34)], V, K, long=13, step=7, bare=.22), 69, 42, 74), (black_cog_with_ring(), 50, 38, 30), (path("M-6 -2C-14 -9 -20 2 -10 3C-18 4 -26 0 -32 3L-29 6L-32 9C-22 8 -12 9 -2 3zM6 -2C14 -9 20 2 10 3C18 4 26 0 32 3L29 6L32 9C22 8 12 9 2 3zM-5 -3.500H5V4H-5z", R, width=.5), 50, 72, None, 58), tide(86, [B, S, B, S, B], 2.200, 3), folds="looped", scroll=S)


# Alcanena
def oak_of_bugalhos():
    """A green oak twig with five leaves and two white galls. 58 wide, 70 high."""
    leafs = "".join(oak_leaf(x, y, a, k, V) for x, y, a, k in ((0, 2, 0, 2.100), (-2, 8, -66, 1.800), (2, 8, 66, 1.800), (-1, 20, -112, 1.800), (1, 20, 112, 1.800)))
    ball = lambda x: circle(x, 3, 7, S) + f'<circle cx="{x}" cy="3" r="7" fill="none" stroke="{K}" stroke-width=".7"/>'
    return path("M0 38C-1 24 0 12 0 0", line=K, width=3) + path("M0 38C-1 24 0 12 0 0", line=V, width=2) + leafs + ball(-9) + ball(9)


def blue_marian_crown():
    """An open blue crown with white stones, three flowers and two half ones. 64 wide, 30 high."""
    out = path("M-25 6C-28 -4 -31 -8 -33 -11C-27 -14 -22 -11 -19 -3C-15 -7 -12 -11 -14 -15C-8 -18 -5 -12 -4 -5L0 -19L4 -5C5 -12 8 -18 14 -15C12 -11 15 -7 19 -3C22 -11 27 -14 33 -11C31 -8 28 -4 25 6z", B, width=.7)
    out += path("M-25 6C-10 1 10 1 25 6V14C10 9 -10 9 -25 14z", B, width=.7) + strokes([(-24, 8), (0, 4), (24, 8)], line=S, width=.6)
    return out + "".join(f'<ellipse cx="{x}" cy="{9 + x * x / 130:.1f}" rx="2" ry="1.500" fill="{S}" stroke="{K}" stroke-width=".35"/>' for x in (-20, -12, -4, 4, 12, 20)) + "".join(path(f"M0 -2C4 -5 4 -10 0 -13C-4 -10 -4 -5 0 -2z", B, width=.55, more=f' transform="translate({x} {y}) rotate({a})"') for x, y, a in ((0, -11, 0), (0, -11, 65), (0, -11, -65))) + circle(0, -12, 1.500, S)


T["140202"] = lambda: arms("b", G, 3, "BUGALHOS", (f'<g transform="scale(1 .75)">{blue_marian_crown()}</g>', 50, 22, None, 70), (oak_of_bugalhos(), 50, 73, 72), folds="looped")


def nest():
    """A green nest seen from the side, gold straw inside. 46 wide, 24 high."""
    r = random.Random(6)
    out = f'<ellipse cy="1" rx="22" ry="11" fill="{V}" stroke="{K}" stroke-width=".6"/><ellipse cy="-2" rx="13" ry="4.500" fill="{G}" stroke="{K}" stroke-width=".6"/>'
    for _ in range(46):
        a = r.uniform(0, 360)
        x, y = 18 * cos_(a), 1 + 8 * sin_(a)
        t = a + 90 + r.uniform(-40, 40)
        out += "".join(path(f"M{x - 6 * cos_(t):.1f} {y - 4 * sin_(t):.1f}L{x + 6 * cos_(t):.1f} {y + 4 * sin_(t):.1f}", line=q, width=w) for q, w in ((K, 1.900), (V, 1.200)))
    return out


def threaded_needles():
    """Two black needles, crossed, a black thread through their eyes. 78 wide, 46 high."""
    thread = path("M-35 -14C-44 -22 -28 -26 -20 -14C-12 0 -8 16 4 20M35 -14C44 -22 28 -26 20 -14C12 0 8 16 -4 20", line=K, width=1.300)
    one = path("M-37 -18C-38 -15 -35 -13 -32 -12.500L34 20L-30 -15.500C-32 -17 -35 -19.500 -37 -18zM-35.500 -17L-32 -14L-34 -14.500z", K, K, .5, more=' fill-rule="evenodd"')
    return thread + one + M(one)


T["140206"] = lambda: arms("b", S, 4, "MINDE", (nest(), 50, 19, None, 48), (threaded_needles(), 50, 54, None, 84), tide(82, [B, S, B, S, B], 2.200, 3), folds="looped")
T["140207"] = lambda: arms("w", V, 3, "MOITAS VENDA", (crossed_twigs(S, G, 34, 60, 9, .2, step=7.500, long=14), 50, 37, 60), (crown_of_mary(), 50, 20, 28), (path("M-10 -5C-24 -8 -26 6 -34 3L-31 7C-20 9 -12 2 0 1C12 2 20 9 31 7L34 3C26 6 24 -8 10 -5z", G, width=.55), 50, 66, None, 60), path("M-2 124C20 96 34 74 50 74C66 74 80 96 102 124z", G, width=.7))


T["140208"] = lambda: arms("w", V, 3, "MONSANTO - ALCANENA", (dove_of_the_ghost(), 50, 23, 42), *pair(sails(S, K), 23, 55, 36), (cog_of_four(G, V), 50, 93, 36))


def cog_of_four(fill=G, hole=V):
    """A cog wheel with twelve teeth and four openings around its hub. 36 wide."""
    out = path("".join(("M" if not i else "L") + f"{r * cos_(a):.1f} {r * sin_(a):.1f}" for i, (r, a) in enumerate((r, k * 30 + o) for k in range(12) for r, o in ((14.500, -9), (18, -6), (18, 6), (14.500, 9)))) + "z", fill, width=.7)
    return out + "".join(path(f"M{4.5 * cos_(a + 20):.1f} {4.5 * sin_(a + 20):.1f}L{11 * cos_(a + 10):.1f} {11 * sin_(a + 10):.1f}A11 11 0 0 1 {11 * cos_(a + 80):.1f} {11 * sin_(a + 80):.1f}L{4.5 * cos_(a + 70):.1f} {4.5 * sin_(a + 70):.1f}z", hole, width=.6) for a in range(0, 360, 90)) + circle(0, 0, 1.900, hole)


T["140209"] = lambda: arms("b", G, 3, "SERRA DE SANTO ANTÓNIO", (red_cross_with_acorns(), 50, 25, 40), *pair(open_book(S, B).replace("#8a9099", B), 25, 60, 22), dry_wall(80))


# Almeirim
def old_shield_besants():
    """A small blue shield with eleven white besants. 24 wide, 28 high."""
    out = path("M-12 -14H12V0C12 9 6 13 0 14C-6 13 -12 9 -12 0z", B, width=.7)
    return out + "".join(circle(x, y, 1.900, S) for y, row in ((-10, (-7.500, 0, 7.500)), (-5, (-3.800, 3.800)), (0, (-7.500, 0, 7.500)), (5, (-3.800, 3.800)), (10, (0,))) for x in row)


def lying_green_melon():
    """A green melon that lies, gold stripes, a curl at its stalk. 44 wide, 26 high."""
    out = path("M-19 1C-24 -2 -22 -7 -25 -8M-20 2C-26 4 -27 0 -25 -1", line=V, width=1.500) + f'<ellipse rx="20" ry="12" fill="{V}" stroke="{K}" stroke-width=".7"/>'
    return out + strokes([(-19, 1), (0, -8), (19, 0)], [(-19, 2), (0, -3), (19, 1)], [(-19, 3), (0, 3), (19, 2)], [(-18, 4), (0, 8), (18, 4)], line=G, width=.75)


T["140301"] = lambda: arms("p", S, 3, "FREGUESIA DE ALMEIRIM", (old_shield_besants(), 50, 20, 26), *pair(c.bunch(P), 21, 49, 31), (lying_green_melon(), 52, 72, None, 46), tide(90, [B, S, B], 2.600, 3))


def tomato_plant():
    """A tomato plant with roots, two boughs with lobed leaves and red fruit. 80 wide, 56 high."""
    out = "".join(tube(p, w, V, .5)[0] for s in (-1, 1) for p, w in (([(0, 24), (s * 6, 10), (s * 18, 2), (s * 30, -14)], [4, 3.200, 2.400, 1.400]), ([(s * 14, 5), (s * 26, 2), (s * 36, 4)], [2.200, 1.700, 1.200]), ([(0, 23), (s * 8, 26), (s * 17, 28)], [2.600, 1.800, .9])))
    leaf = path("M0 0L-4 -2L-3 -5L-6 -8L-3 -10L-3 -13L0 -17L3 -13L3 -10L6 -8L3 -5L4 -2z", V, width=.5) + path("M0 0V-13", width=.35)
    out += "".join(turned(leaf, a, x, y) for s in (-1, 1) for x, y, a in ((s * 30, -14, s * 10), (s * 28, -11, s * 75), (s * 25, -7, s * -50), (s * 18, 2, s * -25), (s * 36, 4, s * 80), (s * 30, 2, s * 25), (s * 8, 8, s * -20)))
    fruit = circle(0, 0, 5, R) + f'<circle r="5" fill="none" stroke="{K}" stroke-width=".6"/>' + path("M0 -3L-3.500 -5.500L-.8 -5L0 -7.500L.8 -5L3.500 -5.500z", V, width=.35)
    return out + "".join(group(fruit, s * x, y) for s in (-1, 1) for x, y in ((18, -14), (18, 11), (30, 12)))


T["140302"] = lambda: arms("Q pw", S, 4, "BENFICA DO RIBATEJO", (c.bunch(P), 50, 20, 34), (tomato_plant(), 50, 60, None, 86), tide(88, [B, S, B], 2.600, 3))


def post_horn():
    """A red hunting horn, once coiled, its mouth to the right. 36 wide, 20 high."""
    coil = "M-17 -4C-10 -4 -6 -9 1 -9C8 -9 9 5 1 6C-6 6 -7 -6 2 -5C8 -4 9 -2 13 -3"
    return path(coil, line=K, width=4.200) + path(coil, line=R, width=3) + path("M7 -5C12 -6 15 -9 17 -10V6C15 4 12 1 7 1z", R, width=.6) + path("M-18.500 -6.500V-1.500", line=R, width=2)


T["140303"] = lambda: arms("Q wp", V, 4, "FAZENDAS DE ALMEIRIM", rect(33.300, -2, 33.400, 42, S, .6), rect(-2, 40, 35.300, 37, S, .6), rect(66.700, 40, 36, 37, S, .6), rect(33.300, 77, 33.400, 48, S, .6), (post_horn(), 50, 20, None, 31), *((c.bunch(P), x, y, 32) for x, y in ((16.500, 58), (83.500, 58), (50, 96))))


def white_fox():
    """A white fox that stands, to the left. 82 wide, 50 high."""
    out = M(recoloured(fox(), G, S)).replace(f'stroke="{G}"', f'stroke="{S}"')
    return out


T["140304"] = lambda: arms("w", V, 3, "RAPOSA - ALMEIRIM", (white_fox(), 53, 25, None, 62), *pair(swapped(rice(), V, G).replace(f'"{B}"', f'"{R}"'), 25, 61, 38), tide(82, [S, B, S, B, S], 2.200, 3))


# Benavente
T["140504"] = lambda: arms("w", P, 3, "BARROSA", *pair(c.ear(G, stalk=16, beard=5, n=9), 12, 45, 52), (stripped_cork_oak(S, G).replace(f'fill="{V}"', f'fill="{S}"'), 50, 43, 70), (share_plough(), 50, 96, None, 68), folds="looped")


def walking_horse(fill=P):
    """A purple horse that walks to the left, free of any tack."""
    import horses
    return horses.horse(fill, None, seat=False, wild=True)[0]


def long_rice_ear():
    """A long green ear whose stalk bends to the right at its foot. 40 wide, 74 high."""
    return twig([(24, 36), (0, 26), (-10, 6), (-11, -32)], V, None, step=4.200, long=8, broad=3.800, bare=.42, spread=28) + d.leaf(-9, 10, 25, 18, 3, V, .5) + d.leaf(-3, 22, -35, 18, 3, V, .5)


def long_oak_twig():
    """A long green oak twig that bends to the left at its foot, green acorns. 40 wide, 70 high."""
    out = path("M-22 34C-4 28 8 10 12 -20", line=K, width=2.600) + path("M-22 34C-4 28 8 10 12 -20", line=V, width=1.700)
    return out + "".join(oak_leaf(x, y, a, .62, V) for x, y, a in ((0, 18, -60), (3, 15, 80), (6, 6, -65), (8, 2, 70), (10, -6, -60), (11, -10, 60), (12, -18, -35), (12, -19, 30))) + "".join(group(acorn(V, V), x, y, .8) for x, y in ((14, 8), (2, -2), (18, -5)))


T["140501"] = lambda: arms("w", S, 4, "FREGUESIA DE BENAVENTE", (c.cross_fleury(V, 16, 1.700, 20), 50, 22, 37), (long_rice_ear(), 27, 66, 72), (long_oak_twig(), 73, 66, 72), (walking_horse(), 49, 61, None, 52))


def upright_belt():
    """A gold strap with its buckle at the top. 7 wide, 46 high."""
    return path("M-1.900 -17H1.900V19L0 23L-1.900 19z", G, width=.6) + path("M-2.900 -23H2.900V-15H-2.900zM-1.200 -21.500V-16.500H1.200V-21.500z", G, width=.5, more=' fill-rule="evenodd"') + path("M0 -17V-20", width=.6) + "".join(circle(0, y, .6, K) for y in (-4, 2, 8))


def lying_ear():
    """An ear whose stalk crosses the middle; it rises to the right. 44 wide, 20 high."""
    return twig([(-12, 9), (4, 7), (20, -1), (31, -12)], V, None, step=3.600, long=8, broad=3.400, bare=.32, spread=26)


def edge_of_samora():
    """The white border with its inner red shield."""
    return path("M20 21H80V64C80 82 66 94 50 95C34 94 20 82 20 64z", R, width=.8)


T["140502"] = lambda: arms("G bw", S, 5, "SAMORA CORREIA", edge_of_samora(), *pair(c.shell(G), 39, 30, 12, False), *((upright_belt(), x, 63, 48) for x in (34, 50, 66)), (M(turned(twig_of_cork(), 76)) + turned(twig_of_cork(), 76), 50, 10.500, None, 56), *pair(c.ox_head(K), 9.500, 47, 13), (M(lying_ear()) + lying_ear(), 50, 103, None, 64))


def twig_of_cork():
    """Half of a twig of cork oak: small lobed leaves, acorns. From its foot at 0, 0 upwards."""
    return path("M0 4V-20", line=V, width=1.500) + "".join(oak_leaf(0, y, a, .55, V) for y, a in ((0, -65), (-2, 65), (-9, -55), (-11, 55), (-19, -25), (-20, 25))) + group(acorn(V, V), 5, -14, .6)


def black_stork():
    """A black stork to the left, white below, red bill and legs, one foot lifted. 34 wide, 62 high."""
    legs = path("M2 8L1 30L-3 31M5 8L6 16L0 17M1 30L5 31", line=K, width=2.400) + path("M2 8L1 30L-3 31M5 8L6 16L0 17M1 30L5 31", line=R, width=1.500)
    out = legs + path("M-7 -26L-22 -19L-8 -22z", R, width=.5)
    out += piece(K, [(-9, -24), (-6, -30), (0, -27)], [(0, -27), (3, -20), (-1, -12)], [(-1, -12), (8, -10), (14, 0), (18, 13)], [(18, 13), (10, 11), (3, 9)], [(3, 9), (-6, 6), (-8, -4)], [(-8, -4), (-8, -14), (-4, -20)], [(-4, -20), (-7, -21), (-9, -24)], width=.5)
    return out + piece(S, [(-7, -3), (-5, 5), (3, 8.500)], [(3, 8.500), (0, 2), (-7, -3)], width=.4) + strokes([(2, -8), (8, -2), (13, 9)], [(0, -4), (5, 3), (9, 9)], line=S, width=.7) + circle(-4.500, -25.500, 1, R)


T["140503"] = lambda: arms("b", G, 3, "SANTO ESTÊVÃO - BENAVENTE", (twig([(-38, 5), (-10, -3), (38, 2)], V, None, step=2.800, long=13, broad=1.700, bare=.12, spread=24), 50, 14, None, 74), (c.cross_fleury(V, 12, 1.700), 50, 47, 32), (M(black_stork()), 19, 53, 50), (M(M(black_stork())), 81, 53, 50), *((c.shell(B), x, y, 16) for x, y in ((50, 78), (32, 96), (68, 96))))
