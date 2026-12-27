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


# Coruche
def coruche_twigs():
    """Two green ears of rice and a cork oak twig, tied red. 64 wide, 44 high."""
    ear = twig([(4, 18), (14, 6), (31, -2)], V, None, step=3.800, long=7, broad=2.800, bare=.3, spread=32)
    oak = path("M0 18V-14", line=V, width=1.500) + "".join(oak_leaf(x, y, a, .72, V) for x, y, a in ((0, 2, -70), (0, 0, 70), (0, -8, -60), (0, -9, 60), (0, -14, 0))) + "".join(group(acorn(V, V), x, y, .8) for x, y in ((-6, 9), (6, 9)))
    return M(ear) + ear + oak + path("M-5 13H5V16.500H-5zM-4 16L-10 23L-6 23L-1 16.500zM4 16L10 23L6 23L1 16.500z", R, width=.45)


T["140907"] = lambda: arms("g", S, 3, "BISCAÍNHO - CORUCHE", (tomato_plant(), 50, 23, None, 58), bar(54, 12, B, 2.400, 3), (coruche_twigs(), 50, 87, None, 64))


def fig_leaf():
    """A green fig leaf with five lobes, black veins. 20 wide, 26 high."""
    return path("M-.7 14V7C-6 11 -11 8 -9 3C-12 0 -11 -5 -6 -5C-7 -10 -3 -13 0 -14C3 -13 7 -10 6 -5C11 -5 12 0 9 3C11 8 6 11 .7 7V14z", V, width=.6) + path("M0 7V-11M0 5L-7 5M0 5L7 5M0 2L-7 -2M0 2L7 -2M0 -3L-3 -7M0 -3L3 -7", width=.5)


def standing_sheaf(fill=V, tie=R):
    """A thick bound sheaf that stands. 34 wide, 42 high."""
    out = path("M-7 21C-5 8 -6 2 -15 -14C-8 -22 8 -22 15 -14C6 2 5 8 7 21z", fill, width=.7)
    out += path("".join(f"M{x * .42:.1f} 21C{x * .3:.1f} 8 {x * .35:.1f} 2 {x} {-19 + x * x / 40:.1f}" for x in range(-12, 13, 3)), width=.5) + "".join(turned(c.ear(fill, stalk=0, beard=0, n=3), a, x, y) for x, y, a in ((-13, -15, -28), (-6.500, -18, -14), (0, -19, 0), (6.500, -18, 14), (13, -15, 28)))
    return out + path("M-6 4H6V8H-6z", tie, width=.5) + path("M-5 5C-12 1 -12 9 -5 7zM5 5C12 1 12 9 5 7z", tie, width=.45)


T["140905"] = lambda: arms("g", S, 3, "BRANCA - CORUCHE", (c.lis(B), 50, 20, 31), *pair(fig_leaf(), 17, 66, 25), (standing_sheaf(), 50, 63, 48), tide(88, [B, S, B], 2.600, 3))


def bull_with_low_head():
    """A black bull to the right that lowers its head to push. 46 wide, 26 high."""
    out = "".join(tube(p, w, K, .3)[0] for p, w in (([(-15, 0), (-17, 6), (-16, 13)], [6, 3, 2.400]), ([(-11, 0), (-10, 7), (-11, 13)], [6, 3, 2.400]), ([(7, 0), (8, 7), (7, 13)], [6, 3, 2.400]), ([(11, 0), (13, 6), (12, 13)], [5, 3, 2.400])))
    out += piece(K, [(-20, -6), (-16, -11), (-4, -9)], [(-4, -9), (6, -14), (14, -10)], [(14, -10), (20, -6), (23, 4)], [(23, 4), (21, 9), (17, 7)], [(17, 7), (13, 6), (10, 5)], [(10, 5), (-4, 6), (-16, 4)], [(-16, 4), (-21, 0), (-20, -6)], width=.3)
    return out + path("M18 1C22 2 26 0 26 -4", line=K, width=1.500) + path("M-20 -6C-25 -5 -24 2 -22 6", line=K, width=1.200) + circle(18.500, 2, .7, S) + strokes([(12, -8), (10, -2), (12, 4)], [(-12, -8), (-9, -2), (-12, 3)], [(-2, 4), (2, 5), (6, 4)], line=S, width=.55)


T["140910"] = lambda: arms("b", S, 3, "FREGUESIA DE CORUCHE", (stripped_cork_oak(), 50, 25, 44), *pair(M(bull_with_low_head()), 75, 63, 24), tide(84, [B, S, B], 2.600, 3))


def bowing_stork():
    """A white stork with black wings that bows to the right, red bill and legs. 30 wide, 46 high."""
    legs = "M-3 4L-4 20L0 21M2 4L3 20L7 21"
    out = path(legs, line=K, width=2.400) + path(legs, line=R, width=1.500) + path("M14 -20L22 -23L13 -17z", R, width=.5)
    out += piece(S, [(15, -20), (11, -25), (7, -21)], [(7, -21), (7, -14), (4, -9)], [(4, -9), (-5, -8), (-14, 4)], [(-14, 4), (-4, 7), (4, 4)], [(4, 4), (11, -2), (11, -9)], [(11, -9), (11, -15), (15, -20)], width=.55)
    return out + piece(K, [(1, -5), (-8, -4), (-17, 8)], [(-17, 8), (-8, 7), (-1, 2)], [(-1, 2), (1, -5)], width=.4) + strokes([(0, -3), (-6, 0), (-12, 5)], line=S, width=.5) + circle(11.500, -20.500, .8, K)


T["140902"] = lambda: arms("Q ry", G, 4, "COUÇO - CORUCHE", (cork_tree_bare(), 50, 45, 82), *pair(bowing_stork(), 17, 68, 42), tide(89, [B, S, B, S], 2.400, 3), folds="looped")


def tau_in_ring():
    """A black tau within a red ring with five green leaves. 44 wide."""
    out = f'<circle r="16.500" fill="none" stroke="{K}" stroke-width="4"/><circle r="16.500" fill="none" stroke="{R}" stroke-width="2.700"/>' + path("M-8 -10H8L9 -4.500C6 -6.500 4 -6.500 2.200 -6.500L3 10H-3L-2.200 -6.500C-4 -6.500 -6 -6.500 -9 -4.500z", K, K, .3)
    return out + "".join(d.leaf(16.500 * cos_(a), 16.500 * sin_(a), a + t, 9, 4, V, .5) for a, t in ((-150, 60), (-60, 70), (0, 70), (75, 60), (165, 60)))


def blue_winged_hand():
    """A winged blue sleeve; the hand holds a blue quill. 40 wide, 34 high."""
    wing = "".join(turned(path("M-2.200 0C-3.500 -10 -2.500 -22 0 -28C2.500 -22 3.500 -10 2.200 0z", B, width=.5), a, 2, 5) for a in (74, 62, 50, 39, 28, 18))
    out = wing + piece(B, [(-7, 9), (-2, 1), (7, 2)], [(7, 2), (14, 6), (12, 12)], [(12, 12), (3, 13), (-5, 13)], [(-5, 13), (-7, 9)], width=.55)
    hand = piece("#f0c8a0", [(-6, 8), (-12, 5), (-14, 9)], [(-14, 9), (-12, 13), (-5, 13)], [(-5, 13), (-6, 8)], width=.5)
    return out + turned(path("M-.6 11V2C-5 -4 -3 -13 0 -17C3 -13 5 -4 .6 2V11z", B, width=.5) + path("M0 2V-13", line=S, width=.45), -22, -12, 6) + hand


def red_apple_leaf():
    """A red apple with one green leaf. 20 wide, 24 high."""
    return path("M0 -5C.5 -9 1 -11 3 -12", line=K, width=1) + path("M0 -5C-5 -9 -10 -5 -9 1C-8 8 -4 11 0 9.500C4 11 8 8 9 1C10 -5 5 -9 0 -5z", R, width=.6) + d.leaf(1, -9, -25, 12, 5, V, .5)


T["140911"] = lambda: arms("b", S, 4, "ERRA", (c.cross_fleury(V, 12, 1.700), 17, 18, 28), (blue_winged_hand(), 48, 19, None, 40), (red_apple_leaf(), 84, 17, 27), (tau_in_ring(), 50, 59, 42), tide(85, [B, S, B], 2.400, 3))
T["140912"] = lambda: arms("g", S, 4, "FAJARDA", (c.cross_fleury(V, 12, 1.700), 50, 18, 27), (tomato_plant(), 50, 59, None, 88), tide(87, [B, S, B], 2.600, 3))


def bough_of_santana():
    """A stout green cork bough that leans to the right, its lower half stripped to red. 52 wide, 92 high."""
    out = path("M-25 38L-21 36L-23 43L-19 38L-19 44L-15 37L3 11L-6 5z", R, width=.6) + tube([(-1, 8), (9, -8), (14, -22)], [9.500, 7, 4], V, .6)[0] + tube([(11, -12), (20, -20), (25, -28)], [4, 2.500, 1.500], V, .45)[0] + tube([(13, -20), (9, -32), (8, -42)], [3.500, 2.400, 1.500], V, .45)[0]
    r = random.Random(8)
    return out + "".join(oak_leaf(x, y, a, .72, V) for x, y, a in ((9, -10, -60), (13, -16, -50), (10, -24, -70), (9, -32, -55), (9, -35, 55), (8, -41, -30), (8, -42, 25), (14, -22, 15), (15, -26, 60), (18, -18, 100), (20, -20, 10), (23, -25, 105), (25, -28, 50), (24, -28, -10), (17, -31, 30)))


def cork_axe():
    """A red cork cutter's axe on a black shaft, its edge to the right. 18 wide, 44 high."""
    return path("M-1.500 -20H1.500V22H-1.500z", K, K, .4) + path("M-2.500 -19H2.500C7 -18 9 -20 11 -22C12.500 -17 12.500 -10 10 -5C8 -9 6 -11.500 2.500 -12H-2.500z", R, width=.6)


T["140908"] = lambda: arms("g", S, 3, "SANTANA DO MATO", (bough_of_santana(), 56, 49, None, 60), (M(bough_of_santana()), 44, 49, None, 60), *pair(cork_axe(), 15, 72, 44))


def staff_of_joseph():
    """A purple knotty staff in white flower. 34 wide, 108 high."""
    out = path("M-2 54C-3 40 -1 30 -3 16C-1 4 -3 -10 -2 -24H3C2 -10 4 4 2 16C4 30 2 40 3 54z", P, width=.65) + "".join(path(f"M{s * 2} {y}L{s * 5} {y - 5}L{s * 2} {y - 6}z", P, width=.5) for s, y in ((1, 34), (-1, 12), (1, -2)))
    out += "".join(turned(path("M-2 0C-4 -7 -2 -11 0 -14C2 -11 4 -7 2 0z", P, width=.5), a, 0, -20) for a in (-60, 60, -30, 30, 0))
    bloom = piece(S, [(0, 6), (-4, 1), (-8, -5)], [(-8, -5), (-3, -4), (0, -9)], [(0, -9), (3, -4), (8, -5)], [(8, -5), (4, 1), (0, 6)], width=.55) + circle(0, -2, 1, G)
    return out + "".join(turned(bloom, a, x, y) for x, y, a in ((-13, -29, -60), (13, -29, 60), (-8, -37, -30), (8, -37, 30), (0, -41, 0)))


def cork_twig_with_nuts():
    """A green twig: three leaves above, four acorns at their feet. 34 wide, 46 high."""
    out = path("M0 24V-4", line=K, width=2.200) + path("M0 24V-4", line=V, width=1.400) + d.leaf(0, 2, -90, 25, 11, V, .6) + d.leaf(0, 6, -8, 18, 9, V, .6) + d.leaf(0, 6, 188, 18, 9, V, .6)
    return out + "".join(turned(acorn(G, V), a, x, y) for x, y, a in ((-5, 1, -45), (5, 1, 45), (-6, 13, -80), (6, 13, 80)))


T["140903"] = lambda: arms("p", G, 3, "SÃO JOSÉ DA LAMAROSA", (staff_of_joseph(), 50, 56, 106), *pair(cork_twig_with_nuts(), 20, 58, 46), folds="looped")


# Chamusca
def ornate_lyre():
    """A white lyre with scrolls and a leafy foot, black strings. 36 wide, 56 high."""
    out = "".join(piece(S, [(s * 2, 15), (s * 14, 10), (s * 11, -4)], [(s * 11, -4), (s * 8, -14), (s * 14, -24)], [(s * 14, -24), (s * 18, -28), (s * 17, -20)], [(s * 17, -20), (s * 13, -12), (s * 16, -2)], [(s * 16, -2), (s * 20, 14), (s * 5, 21)], [(s * 5, 21), (s * 2, 15)], width=.6) + circle(s * 15.500, -23, 3, S) + f'<circle cx="{s * 15.5}" cy="-23" r="3" fill="none" stroke="{K}" stroke-width=".55"/>' for s in (-1, 1))
    out += path("M-6 14H6L4 22L7 28H-7L-4 22z", S, width=.6) + path("M-13 -18H13V-15H-13z", S, width=.5)
    return out + path("M-4.500 -15V14M-1.500 -15V14M1.500 -15V14M4.500 -15V14", line=K, width=.8)


def half_wheel_down():
    """The lower half of a white cog wheel with spokes. 76 wide, 36 high."""
    teeth = "".join(turned(path("M-4 27H4L3 35H-3z", S, width=.55), a) for a in (75, 50, 25, 0, -25, -50, -75))
    out = teeth + path("M-31 -2H31C31 40 -31 40 -31 -2z", S, width=.7) + path("M-25 3H25C22 32 -22 32 -25 3z", V, width=.6)
    return out + "".join(turned(path("M-1.200 0H1.200V25H-1.200z", S, width=.45), a) for a in (66, 40, 14, -14, -40, -66)) + path("M-34 -3H34V3H-34z", S, width=.6) + path("M-8 -3C-8 11 8 11 8 -3z", S, width=.6) + path("M-3 -3.500C-3 2 3 2 3 -3.500z", V, width=.5)


T["140707"] = lambda: arms("y", V, 3, "CARREGUEIRA - CHAMUSCA", *pair(recoloured(orange_with_leaves(), V, G).replace("#f08a1d", G), 14, 37, 34), (ornate_lyre(), 50, 38, 60), (half_wheel_down(), 50, 87, None, 74))


def elm():
    """A green elm with a full crown of small leaves, black roots. 66 wide, 92 high."""
    out = path("M-3 40C-8 43 -14 42 -20 46C-12 47 -6 46 -1 46L1 46C6 46 12 47 20 46C14 42 8 43 3 40z", K, K, .4)
    return out + group(leafy_tree(V, w=68, high=88, leaves=150, seed=9, long=9, thick=5), 0, 44)


T["140704"] = lambda: arms("Q gy", S, 4, "ULME", (elm(), 50, 48, 90), (swapped(rice(), V, G).replace(f'"{B}"', f'"{G}"'), 17, 71, 38), (c.lion(P, R), 83, 71, 40), bar(99, 8, B, 2.400, 3), folds="looped")


def rearing(fill):
    """The rearing horse to the right in a colour."""
    out = M(black_horse()).replace(f'"{S}"', '"#q"').replace(f'"{K}"', f'"{fill}"').replace('"#q"', f'"{K}"')
    return out.replace(f'fill="{fill}" stroke="{fill}"', f'fill="{fill}" stroke="{K}"')


T["140705"] = lambda: arms("w", V, 3, "VALE DE CAVALOS", (dove_of_the_ghost(), 50, 18, 32), (rearing(G), 23, 58, 46), (M(rearing(S)), 77, 58, 46), *(bar(y, 7, col, 2.200, 3) for y, col in ((86, S), (93, B), (100, S))))


# Cartaxo
def masonry(outline, holes=(), rows=6, long=13, fill=S, line=K, top=0, foot=124):
    """A wall of a given outline (shapely polygon) with openings and its courses of stone."""
    from shapely.geometry import MultiLineString, LineString
    wall = outline
    for h in holes:
        wall = wall.difference(h)
    parts = list(wall.geoms) if hasattr(wall, "geoms") else [wall]
    ring = lambda r: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in list(r.coords)[:-1]) + "z"
    out = path("".join(ring(q.exterior) + "".join(ring(i) for i in q.interiors) for q in parts), fill, line, .7, more=' fill-rule="evenodd"')
    lines, i, y = [], 0, top + rows
    while y < foot:
        lines.append(LineString([(-4, y), (104, y)]))
        i, y = i + 1, y + rows
    for j in range(i + 1):
        lines += [LineString([(x, top + j * rows), (x, top + (j + 1) * rows)]) for x in range(-4 + (j % 2) * (long // 2), 106, long)]
    cut = MultiLineString(lines).intersection(wall)
    segs = [g for g in getattr(cut, "geoms", [cut]) if g.geom_type == "LineString" and g.length > .8]
    return out + path("".join("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in g.coords) for g in segs), line=line, width=.45)


def arch(x, y, r, foot):
    """The opening of an arch: its middle, where its curve starts, half its width, where it ends."""
    from shapely.geometry import Point
    return Point(x, y).buffer(r, 24).union(square(x - r, y, x + r, foot))


def arch_ring(x, y, r, w=4, fill=S):
    """The ring of stones above an arch."""
    out = path(f"M{x - r - w} {y}A{r + w} {r + w} 0 0 1 {x + r + w} {y}H{x + r}A{r} {r} 0 0 0 {x - r} {y}z", fill, width=.55)
    return out + path("".join(f"M{x + r * cos_(a):.1f} {y + r * sin_(a):.1f}L{x + (r + w) * cos_(a):.1f} {y + (r + w) * sin_(a):.1f}" for a in range(-165, 0, 15)), width=.45)


def basket_of_harvest():
    """A gold basket with a bunch of grapes at each side and ears. 28 wide, 46 high."""
    out = "".join(turned(c.ear(G, stalk=6, beard=2, n=6), a, x, -12) for x, a in ((-3, -8), (3, 8)))
    out += "".join(circle(x, y, 2.300, G) + f'<circle cx="{x}" cy="{y}" r="2.300" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((-9, -1), (-5, -3), (-1, -4), (3, -4), (7, -3), (10, -1), (-11, 3), (11, 3), (-12, 7), (12, 7), (-7, 1), (-3, 0), (2, 0), (6, 1)))
    out += path("M-11 3H11L9 21H-9z", G, width=.65)
    return out + path("M-10.500 8H10.500M-10 12H10M-9.500 16.500H9.500M-6 3L-5 21M-2 3L-1.700 21M2 3L1.700 21M6 3L5 21", width=.45)


T["140604"] = lambda: arms("Q rw", R, 4, "PONTÉVEL", (c.cross_of_malta_big(S), 50, 27, 42), *pair(basket_of_harvest(), 14, 47, 40), masonry(square(-2, 66, 102, 106), [arch(50, 94, 21, 110)], 6, 13, top=66), arch_ring(50, 94, 21), *(bar(y, 6, col, 1.900, 4) for y, col in ((96, S), (102, B), (108, S), (114, B))))


def vine_across():
    """A white vine with leaves from side to side, three gold bunches. 98 wide, 32 high."""
    leaf = recoloured(c.vine_leaf(V), V, S)
    out = path("M-46 -4C-34 -14 -22 4 -8 -6C4 -14 14 0 26 -7C34 -11 40 -8 47 -4", line=K, width=3.200) + path("M-46 -4C-34 -14 -22 4 -8 -6C4 -14 14 0 26 -7C34 -11 40 -8 47 -4", line=S, width=2.200)
    out += "".join(turned(leaf, a, x, y) for x, y, a in ((-46, -3, -40), (-29, -9, 20), (-27, 5, 160), (-12, 5, 200), (-13, -12, -10), (13, 5, 160), (14, -11, 20), (28, 4, 190), (27, -15, 0), (46, -4, 40), (-47, 9, 200)))
    return out + "".join(group(recoloured(c.bunch(G, S, leaves=0), V, S), x, 7, .75) for x in (-38, 0, 38))


def truss_of_valada():
    """The white iron bridge of Valada: two booms, posts and crosses, from side to side."""
    out = rect(-2, 45, 104, 32, S, .8)
    return out + path("M-2 48.500H102M-2 73.500H102", width=1) + path("".join(f"M{x} 48.500V73.500M{x} 48.500L{x + 16.7:.1f} 73.500M{x} 73.500L{x + 16.7:.1f} 48.500" for x in (-.2, 16.6, 33.300, 50, 66.700, 83.300)), width=1.600)


T["140605"] = lambda: arms("w", V, 3, "VALADA", (vine_across(), 50, 21, None, 96), truss_of_valada(), tide(85, [S, B, S, B, S], 2.400, 3), folds="looped")


def two_vines_down():
    """Two white vine shoots whose feet cross at the bottom, four gold bunches. 84 wide, 40 high."""
    leaf = recoloured(c.vine_leaf(V), V, S)
    one = path("M-9 19C2 12 14 2 22 -10C28 -16 34 -14 40 -10", line=K, width=2.900) + path("M-9 19C2 12 14 2 22 -10C28 -16 34 -14 40 -10", line=S, width=2)
    one += "".join(turned(leaf, a, x, y) for x, y, a in ((22, 11, 130), (14, -8, -30), (24, -18, 0), (34, -17, 20), (41, -6, 90), (33, 1, 150), (5, -4, -40)))
    return M(one) + one + "".join(group(recoloured(c.bunch(G, S, leaves=0), V, S), x, y, .62) for x, y in ((-28, 1), (28, 1), (-13, 7), (13, 7)))


T["140608"] = lambda: arms("w", R, 3, "VALE DA PEDRA", (two_vines_down(), 50, 21, None, 82), (c.beast(G, "bull", horn=S), 50, 64, None, 58), tide(88, [S, B, S], 2.600, 3))


def old_quinas_shield():
    """A blue shield with eleven white besants. 28 wide, 36 high."""
    out = path("M-14 -17C-6 -19 6 -19 14 -17V-2C14 9 8 15 0 18C-8 15 -14 9 -14 -2z", B, width=.75)
    return out + "".join(circle(x, y, 2.500, S) for y, row in ((-12, (-8.500, 0, 8.500)), (-6, (-4.300, 4.300)), (0, (-8.500, 0, 8.500)), (6, (-4.300, 4.300)), (12, (0,))) for x in row)


def long_old_sword():
    """A red sword with a broad tapering blade, black hilt. 22 wide, 100 high."""
    return path("M-4.500 28L0 -52L4.500 28z", R, width=.7) + path("M0 24V-36", width=.5) + path("M-12 28H12V32H-12z", K, S, .3) + path("M-2.500 32H2.500V40H-2.500z", K, S, .3) + path("M-5 44C-5 38 5 38 5 44L3 48H-3z", K, S, .3)


T["140607"] = lambda: arms("Q bw", G, 4, "VILA CHÃ DE OURIQUE", (old_quinas_shield(), 23, 26, 37), (turned(long_old_sword(), 42), 51, 46, None, 74), (c.bunch(P), 70, 84, 38))


# Entroncamento
def end_of_rail(low=False):
    """The white end of a rail with its foot, a gold bolt at each side. 56 wide, 40 high."""
    out = path("M-9 -19C-9 -21 9 -21 9 -19V-12C9 -9 3 -9 3 -5C3 6 4 11 10 13L25 16V20H-25V16L-10 13C-4 11 -3 6 -3 -5C-3 -9 -9 -9 -9 -12z", S, width=.7)
    return out + "".join(path(f"M{s * 21 - 6} 14H{s * 21 + 6}V18H{s * 21 - 6}zM{s * 21 - 3.5} 9H{s * 21 + 3.5}V14H{s * 21 - 3.5}z", G, width=.55) for s in (-1, 1))


def gold_holm_twig():
    """A gold holm oak twig with white acorns. 24 wide, 50 high."""
    out = path("M0 25V-16", line=K, width=2.200) + path("M0 25V-16", line=G, width=1.400) + "".join(oak_leaf(0, y, a, .85, G) for y, a in ((12, -55), (12, 55), (-2, -50), (-2, 50), (-14, 0)))
    return out + "".join(turned(acorn(S, G), a, x, y) for x, y, a in ((-7, 17, -120), (7, 17, 120), (-7, 3, -120), (7, 3, 120), (5, -13, 60)))


def rosary_border():
    """A white rosary that follows the edge of the shield, its cross in the middle above."""
    from shapely.geometry import LineString
    side = [(50, 6), (5.500, 6), (5.500, 66)] + [(50 - 44.500 * cos_(a), 66 + 46 * sin_(a)) for a in range(6, 91, 6)]
    line, out = LineString(side), path("M50 6H5.500V66C5.500 97 26 112 50 112C74 112 94.500 97 94.500 66V6zM50 6V34", line=S, width=.7)
    n = int(line.length // 5.400)
    for i in range(n + 1):
        q = line.interpolate(i * line.length / n)
        for x in {round(q.x, 1), round(100 - q.x, 1)}:
            out += circle(x, round(q.y, 1), 2.300 if i % 6 == 0 else 1.500, S)
    out += "".join(circle(50, y, 1.500, S) for y in (12, 17, 22, 27)) + circle(50, 32, 2.300, S)
    return out + path("M49 34H51V38H54V40H51V48H49V40H46V38H49z", S, width=.35)


T["141002"] = lambda: arms("y", B, 3, "NOSSA SENHORA DE FÁTIMA - ENTRONCAMENTO", rosary_border(), *pair(gold_holm_twig(), 27, 36, 48), (end_of_rail(), 50, 78, 42))
T["141001"] = lambda: arms("y", B, 3, "SÃO JOÃO BAPTISTA - ENTRONCAMENTO", (end_of_rail(), 25, 24, None, 38), (end_of_rail(), 75, 24, None, 38), (lamb_with_banner_and_halo(), 50, 75, 62))


# Ferreira do Zêzere
T["141101"] = lambda: arms("Q rw", S, 4, "ÁGUAS BELAS", (c.cross_fleury(R, 24, 3.200, 29, inner=S), 50, 53, 74), *(path("M{0} -4C{1} 8 {1} 20 {0} 32C{2} 44 {2} 56 {0} 68C{1} 80 {1} 92 {0} 104C{2} 112 {2} 118 {0} 124H{3}C{5} 118 {5} 112 {3} 104C{4} 92 {4} 80 {3} 68C{5} 56 {5} 44 {3} 32C{4} 20 {4} 8 {3} -4z".format(*(q if s < 0 else 100 - q for q in (8, 13, 3, 17, 22, 12))), B, width=.7) for s in (-1, 1)))
T["141103"] = lambda: arms("b", G, 3, "BECO - FERREIRA DO ZÊZERE", (cross_of_christ(), 50, 25, 36), (open_book(S, S).replace("#8a9099", V), 27, 65, 23), (c.bunch(P), 74, 65, 31), tide(89, [B, S, B], 2.600, 3))


def hump_bridge():
    """A white bridge that rises to its middle, one arch."""
    deck = Polygon([(-2, 64), (30, 57), (38, 53), (62, 53), (70, 57), (102, 64), (102, 104), (-2, 104)])
    return masonry(deck, [arch(50, 93, 21, 110)], 7, 15, top=53) + path("M-2 64L30 57L38 53H62L70 57L102 64V68L69 61L61 57H39L31 61L-2 68z", S, width=.6) + arch_ring(50, 93, 21, 5)


def gold_olive_sprig():
    """A gold olive twig, black fruit. 28 wide, 36 high."""
    return twig([(-2, 20), (0, 4), (4, -14)], G, K, step=6, long=13, every=1, nut=2)


T["141104"] = lambda: arms("w", V, 3, "CHÃOS - FERREIRA DO ZÊZERE", (gold_olive_sprig(), 22, 23, 38), (recoloured(c.bunch(P, S), V, S), 72, 23, 36), hump_bridge(), tide(92, [S, B, S], 2.600, 3))


def bent_pine_twig():
    """A green pine twig with long needles and three cones. 30 wide, 58 high."""
    out = path("M-8 -28C-12 -8 -4 10 6 28", line=V, width=1.700) + "".join(needles(x, y, a, 15, 6, 110) for x, y, a in ((-8, -24, 10), (-10, -10, 40), (-6, 4, 60), (0, 16, 70), (-10, -14, -30), (4, 26, 130)))
    cone = path("M0 -4.500C4 -3 4 3 0 5.500C-4 3 -4 -3 0 -4.500z", V, width=.5) + path("M-3 -1L2.500 3M3 -1L-2.500 3M-2 -3L3 1M2 -3L-3 1", width=.35)
    return out + "".join(group(cone, x, y, 1.100) for x, y in ((-3, 2), (-9, 9), (0, 14)))


def eucalyptus_twig():
    """A green eucalyptus twig: long bent leaves, small caps. 28 wide, 58 high."""
    out = path("M10 -28C2 -8 2 8 -8 28", line=V, width=1.700)
    for x, y, a, l in ((8, -24, -120, 22), (9, -26, -60, 14), (4, -12, -130, 20), (5, -14, -30, 20), (2, 2, -140, 20), (3, 0, 10, 20), (-1, 12, -20, 20), (-4, 20, 0, 18), (-4, 20, -150, 14)):
        out += turned(path(f"M0 0C-4 {-l * .3:.1f} -3 {-l * .7:.1f} 3 {-l}C3 {-l * .6:.1f} 4 {-l * .3:.1f} 0 0z", V, width=.45), a + 90, x, y)
    return out + "".join(path("M-2.200 0C-2 -4 2 -4 2.200 0L0 3.500z", V, width=.45, more=f' transform="translate({x} {y})"') for x, y in ((-3, 6), (-7, 4), (-5, 12)))


T["141106"] = lambda: arms("Q gy", G, 4, "FREGUESIA DE FERREIRA DO ZÊZERE", (cross_of_christ(), 50, 22, 34), (bent_pine_twig(), 19, 30, 52), (eucalyptus_twig(), 82, 30, 52), *(path(q, K, S, .6) for q in ("M20 124C22 90 32 48 50 48C68 48 78 90 80 124z", "M46 124C46 100 60 68 78 68C88 68 96 70 102 74V124z", "M-2 124V74C4 70 12 68 22 68C40 68 56 92 58 124z")), tide(99, [S, B, S], 2.200, 3))


def ghost_in_red_glory():
    """A white dove with gold bill in a red glory. 52 wide, 34 high."""
    rays = "M" + "L".join(f"{(26 if i % 2 == 0 else 22) * cos_(i * 6):.1f} {(17 if i % 2 == 0 else 13.5) * sin_(i * 6):.1f}" for i in range(60)) + "z"
    return path(rays, R, width=.55) + group(c.dove(S, G), 0, 0, .95)


T["141107"] = lambda: arms("b", G, 3, "IGREJA NOVA DO SOBRAL", wavy_band([B, S, B], 6, 2.200, 5, -45, (50, 50)), (ghost_in_red_glory(), 29, 20, None, 50), (big_oak(V, 74, 80, 7), 74, 76, 58))


# Golegã
def three_tied_ears():
    """Three green ears with red ribbon. 36 wide, 40 high."""
    one = c.ear(V, stalk=16, beard=4, n=6)
    return "".join(turned(one, a, x, 0) for x, a in ((-7, -32), (7, 32), (0, 0))) + path("M2 0L-6 16M-2 0L6 16M0 0V18", line=V, width=1.200) + path("M-3 1C-10 -4 -14 5 -20 0L-18 6C-12 8 -8 3 -3 5zM3 1C10 -4 14 5 20 0L18 6C12 8 8 3 3 5zM-3.500 0H3.500V6H-3.500z", R, width=.45)


def herdsman_cap():
    """The green cap of a herdsman, its rim red, its red tuft hanging to the right. 32 wide, 28 high."""
    return piece(V, [(-14, 6), (-13, -4), (-12, -12)], [(-12, -12), (-4, -14), (4, -12)], [(4, -12), (13, -4), (15, 6)], [(15, 6), (12, 12), (8, 8)], [(8, 8), (5, 0), (4, -4)], [(4, -4), (4, 2), (4, 6)], [(4, 6), (-14, 6)], width=.65) + path("M-15 5.500H5V9.500H-15z", R, width=.55) + path("M10 10L13 9.500L14.500 14L12.500 17L9.500 14.500z", R, width=.5) + strokes([(3, -11), (3, -7), (4, -3)], width=.5)


T["141201"] = lambda: arms("Q bw", G, 4, "AZINHAGA", wavy_band([B, S, B], 6, 2.400, 5, -45, (50, 50)), (three_tied_ears(), 23, 26, 40), (herdsman_cap(), 72, 88, 30), folds="looped")


BAY = "#9a5f2c"


def horse_head_down():
    """The brown head and neck of a horse to the right. 38 wide, 48 high."""
    out = piece(BAY, [(-15, 22), (-17, 4), (-12, -12)], [(-12, -12), (-7, -20), (-1, -21)], [(-1, -21), (0, -25), (2, -26)], [(2, -26), (4, -23), (5, -18)], [(5, -18), (12, -8), (18, 2)], [(18, 2), (17, 8), (12, 8)], [(12, 8), (5, 2), (0, 2)], [(0, 2), (2, 12), (0, 22)], [(0, 22), (-7, 19), (-15, 22)], width=.7)
    out += piece("#5a3414", [(-1, -22), (-12, -18), (-17, -4)], [(-17, -4), (-18, 6), (-15, 14)], [(-15, 14), (-13, 2), (-11, -6)], [(-11, -6), (-7, -14), (-1, -22)], width=.5)
    return out + circle(6, -10, 1.300, K) + circle(15.500, 3.500, .9, K) + strokes([(-1, 1), (-4, -5), (0, -11)], [(13, 7.500), (12, 5), (14, 4.500)], [(-10, 14), (-8, 6), (-9, -2)], width=.55)


T["141202"] = lambda: arms("g", S, 3, "FREGUESIA DA GOLEGÃ", *pair(horse_head_down(), 27, 23, 44), *(bar(y, 6, col, 2.200, 3) for y, col in ((52, B), (58, S), (64, B))), *pair(rect(-8, -4, 16, 8, V, .7), 19, 80, 8), (jug(R), 50, 93, 33))


def chequered_saltire():
    """A saltire of red and gold squares, two rows of four and one."""
    k, out = 6.200, ""
    for sign in (45, -45):
        out += f'<g transform="translate(50 54) rotate({sign})">' + "".join(rect(i * k, j * k - k, k, k, R if (i + j) % 2 else G, .4) for i in range(-13, 13) for j in range(2)) + "</g>"
    return out


def white_dove_up():
    """A white dove to the right, its wings raised behind it, tail down. 30 wide, 44 high."""
    out = piece(S, [(4, -2), (-2, -12), (-2, -23)], [(-2, -23), (-10, -14), (-8, 2)], [(-8, 2), (-2, 8), (4, -2)], width=.55)
    out += piece(S, [(1, 0), (-10, -6), (-16, -18)], [(-16, -18), (-18, -4), (-10, 8)], [(-10, 8), (-3, 10), (1, 0)], width=.55) + strokes([(-13, -10), (-9, -2), (-3, 3)], [(-14, -4), (-9, 3), (-4, 6)], [(-4, -14), (-3, -8), (0, -3)], width=.45)
    out += path("M12 -10L17 -8L12 -6.500z", G, width=.4) + piece(S, [(13, -8), (11, -14), (6, -11)], [(6, -11), (4, -4), (-1, 2)], [(-1, 2), (-7, 11), (-9, 22)], [(-9, 22), (-4, 20), (1, 22)], [(1, 22), (4, 14), (9, 8)], [(9, 8), (13, 0), (13, -8)], width=.65)
    return out + strokes([(-6, 21), (-4, 15), (-1, 11)], [(-2, 20), (0, 15), (2, 11)], [(4, -1), (7, 2), (6, 7)], width=.45) + circle(10, -9.500, .9, K)


T["141203"] = lambda: arms("y", V, 3, "POMBALINHO - SANTARÉM", chequered_saltire(), (recoloured(c.bunch(S, G), V, G), 50, 17, 31), *pair(white_dove_up(), 16, 55, 42), (distaff(S, S), 50, 92, 50))


# Mação
def almond_boughs():
    """Two gold almond boughs with white almonds, their feet crossed. 88 wide, 44 high."""
    nut = path("M0 -5C4 -2 4 4 0 6C-4 4 -4 -2 0 -5z", S, width=.5) + path("M0 -3V4", width=.4)
    one = twig([(-12, 21), (8, 12), (26, 0), (38, -18)], G, None, step=7.500, long=11, broad=4.500, bare=.25)
    return M(one) + one + "".join(turned(nut, s * a, s * x, y) for s in (-1, 1) for x, y, a in ((18, -4, -25), (29, 10, 40), (30, -12, -30)))


T["141302"] = lambda: arms("w", K, 3, "AMÊNDOA - MAÇÃO", (cross_of_christ().replace(f'stroke="{K}"', f'stroke="{S}"'), 50, 20, 30), (almond_boughs(), 50, 52, None, 86), path("M-2 104C14 92 34 88 50 88C66 88 86 92 102 104V124H-2z", G, width=.7), masonry(square(21, 73, 79, 89), [], 4, 9, top=73, foot=89), folds="looped")


def olives_of_cardigos():
    """Two green olive boughs that rise at both sides, gold fruit, a red ribbon at their feet. 92 wide, 92 high."""
    one = twig([(-7, 46), (16, 38), (34, 14), (34, -14), (22, -42)], V, G, step=6.500, long=12, bare=.12)
    bow = "".join(path(f"M0 34C{s * 6} 24 {s * 17} 22 {s * 18} 30C{s * 18} 38 {s * 6} 36 0 36z", R, width=.6) + path(f"M{s} 36C{s * 6} 40 {s * 9} 46 {s * 20} 47L{s * 17} 50L{s * 20} 54C{s * 8} 53 {s * 3} 46 {s * -1} 38z", R, width=.55) for s in (-1, 1))
    return M(one) + one + bow + path("M-3.500 31.500H3.500V38.500H-3.500z", R, width=.55)


def small_shield_of_malta():
    """A red shield with the white cross of Malta. 26 wide, 30 high."""
    return path("M-13 -15H13V2C13 10 6 13 0 16C-6 13 -13 10 -13 2z", R, width=.7) + group(c.cross_of_malta(S), 0, -1, .58)


T["141303"] = lambda: arms("Q yg", S, 4, "CARDIGOS", (olives_of_cardigos(), 50, 63, 98), (small_shield_of_malta(), 50, 17, 30), (oil_lamp(K, R), 51, 57, None, 46), folds="looped")


def glowing_coals():
    """A heap of black coals edged with gold, red embers between them. 68 wide, 52 high."""
    r = random.Random(5)
    out = path("M-33 24C-34 12 -22 4 -18 -8C-14 -20 -6 -26 0 -26C6 -26 14 -20 18 -8C22 4 34 12 33 24C20 28 -20 28 -33 24z", K, G, .9)
    for y, w in ((20, 28), (11, 24), (2, 18), (-7, 14), (-16, 8)):
        n = max(1, round(w / 4.500))
        for i in range(n):
            x = -w + (2 * i + 1) * w / n + r.uniform(-1, 1)
            pts = [(x + r.uniform(4, 5.600) * cos_(a), y + r.uniform(3.600, 4.800) * sin_(a)) for a in range(0, 360, 51)]
            out += path("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "z", K, G, .7)
            out += path(f"M{x - 2.4:.1f} {y - .5:.1f}L{x:.1f} {y - 1.8:.1f}L{x + 2.4:.1f} {y:.1f}L{x + .3:.1f} {y + 1.6:.1f}z", R, R, .2)
    return out


T["141304"] = lambda: arms("Q wg", V, 4, "CARVOEIRO - MAÇÃO", (c.cross_of_malta_big(S), 50, 27, 38), (glowing_coals(), 50, 78, None, 68))


def bridge_of_envendos():
    """A white bridge that rises slightly, six arches."""
    top = [(x, 64 + (x - 50) ** 2 / 340) for x in range(-2, 103, 4)]
    holes = [arch(x, 87, 5.600, 112) for x in (10, 26, 42, 58, 74, 90)]
    return masonry(Polygon(top + [(102, 112), (-2, 112)]), holes, 5, 11, top=64) + "".join(arch_ring(x, 87, 5.600, 2) for x in (10, 26, 42, 58, 74, 90))


T["141305"] = lambda: arms("y", R, 3, "ENVENDOS", (c.cross_of_malta_big(S), 50, 22, 35), (recoloured(c.bunch(G, S), V, S), 18, 23, 26), (c.bee(G, K, S), 81, 23, 28), bridge_of_envendos(), tide(97, [S, B, S], 2.400, 3))


def tied_olives():
    """Two green olive twigs, crossed, tied red. 38 wide, 30 high."""
    one = twig([(-7, 14), (4, 4), (13, -14)], V, K, step=5, long=9, broad=2.600, bare=.2, nut=1.500)
    return M(one) + one + path("M-2 6C-8 2 -12 10 -19 6L-17 11C-10 13 -7 8 -2 10zM2 6C8 2 12 10 19 6L17 11C10 13 7 8 2 10zM-2.500 5H2.500V11H-2.500z", R, width=.4)


def black_bow():
    """The bow of a black boat seen from ahead, a tall stem, white lines. 34 wide, 38 high."""
    return path("M-2 -19H2L4 -4L16 -7C16 4 12 14 11 21H-11C-12 14 -16 4 -16 -7L-4 -4z", K, S, .5) + path("M0 -15V20M-3 -3C-4 8 -5 14 -5 20M3 -3C4 8 5 14 5 20M-14 -4C-11 6 -10 12 -9 20M14 -4C11 6 10 12 9 20", line=S, width=.7)


T["141307"] = lambda: arms("g", S, 3, "ORTIGA", (c.lis(P), 50, 20, 32), *pair(tied_olives(), 23, 51, 28), (black_bow(), 50, 78, None, 38), tide(93, [B, S, B], 2.400, 3))


# Rio Maior
def open_twigs(wide, high):
    """Two olive twigs that cross at their feet and bend up like a bowl."""
    one = twig([(-10, high / 2), (wide * .4, high * .4), (wide * .88, high * .05), (wide, -high / 2)], V, K, step=6.500, long=11, bare=.14)
    return M(one) + one


def dolmen_with_chapel():
    """The blue dolmen of Alcobertas that became a chapel: a tent-like roof with a cross. 50 wide, 50 high."""
    out = path("M-14 -13L-3 -19H3L18 -13L14 -10H-12zM-1 -19V-22H-3V-24H-1V-27H1V-24H3V-22H1V-19z", B, width=.6) + path("M-24 24C-27 17 -23 12 -25 5C-24 -2 -21 -9 -16 -11C-6 -13 8 -13 17 -11C22 -8 22 -2 24 3C23 10 27 16 24 24H4C5 17 4 11 0 9C-4 11 -5 17 -4 24z", B, width=.75)
    return out + strokes([(-16, -10), (-12, 2), (-14, 14), (-12, 24)], [(-3, -12), (-5, -3), (0, 9)], [(10, -12), (13, 0), (11, 12), (14, 24)], [(-24, 6), (-18, 4), (-12, 5)], [(13, 4), (18, 2), (24, 4)], [(-12, -14), (0, -16), (14, -14)], line=S, width=.6)


def green_perfume_pail():
    """A green vase with a loop above and a ring at each side. 24 wide, 30 high."""
    out = path("M-7 -5C-7 -17 7 -17 7 -5", line=K, width=2.600) + path("M-7 -5C-7 -17 7 -17 7 -5", line=V, width=1.600) + path("M-10 -6H10L7 13C3 15 -3 15 -7 13z", V, width=.65) + f'<ellipse cy="-6" rx="10" ry="2.200" fill="{V}" stroke="{K}" stroke-width=".6"/>'
    return out + "".join(f'<circle cx="{s * 10.500}" cy="-3" r="2" fill="none" stroke="{K}" stroke-width="2"/><circle cx="{s * 10.500}" cy="-3" r="2" fill="none" stroke="{V}" stroke-width="1.100"/>' for s in (-1, 1)) + path("M-8.500 2C-4 4 4 4 8.500 2", width=.5)


def head_of_chough():
    """The torn head of a black chough to the left, long bent red bill. 40 wide, 34 high."""
    out = path("M-5 -7C-10 -12 -18 -14 -22 -13C-16 -10 -10 -5 -5 0z", R, width=.6) + path("M-19 -12.500C-13 -9 -9 -6 -5 -3.500", width=.45)
    out += path("M-6 -8C-3 -15 4 -17 9 -15C16 -12 18 -4 16 4L19 16L14 13L12 18L8 13L5 17L3 12L-2 13L0 7C-2 4 -4 2 -5 0z", K, K, .4)
    return out + circle(1, -7, 1.900, R) + circle(1, -7, .9, K) + path("M6 -3L9 1M10 -7L13 -3M7 5L10 8", line=S, width=.5)


T["141401"] = lambda: arms("Q gw", S, 4, "ALCOBERTAS", (green_perfume_pail(), 22, 23, 28), (head_of_chough(), 78, 23, None, 36), (dolmen_with_chapel(), 50, 74, 54), folds="looped")


def tied_sack():
    """A red sack tied with a white cord. 26 wide, 30 high."""
    out = path("M-3 -7C-7 -10 -7 -13 -8 -15L-3 -14L0 -16L4 -14L8 -15C7 -12 6 -10 3 -7C10 -2 13 8 12 13C6 16 -6 16 -12 13C-13 8 -10 -2 -3 -7z", R, width=.65)
    out += path("M-4 -7.500H4M3 -7L7 -2L6 5M4 -8L9 -7", line=K, width=2.400) + path("M-4 -7.500H4M3 -7L7 -2L6 5M4 -8L9 -7", line=S, width=1.500)
    return out + strokes([(-2, -5), (-6, 3), (-7, 11)], [(0, -4), (0, 4), (-1, 12)], [(-2, -9), (-3, -12), (-3, -13)], [(2, -9), (3, -12), (4, -13)], width=.5)


T["141402"] = lambda: arms("b", G, 3, "ARROUQUELAS", (f'<g transform="scale(1 .95)">{recoloured(crown_of_mary(), G, B)}</g>', 50, 20, 26), *pair(tied_sack(), 22, 50, 28), (swapped(saw_horse(), G, R).replace(f'fill="{S}"', f'fill="{K}"'), 50, 84, None, 62))


def gyron_cross():
    """A cross with lily ends, each half of its arms black and white in turn. 38 wide, 52 high."""
    half = lambda n: f"M0 0L-2.200 -2.200V{-n + 8}C-4 {-n + 10} -8 {-n + 10} -8.500 {-n + 6}C-7 {-n + 7} -5 {-n + 6.500} -4 {-n + 4}C-3 {-n + 2} -1.500 {-n + 1} 0 {-n}z"
    out = ""
    for a, n in ((0, 25), (90, 19), (180, 27), (270, 19)):
        out += turned(path(half(n), K, width=.5) + M(path(half(n), S, width=.5)), a)
    return out


def gold_pine_twig_two_cones():
    """An upright gold pine twig with three cones. 22 wide, 56 high."""
    out = path("M0 27C-1 10 1 -4 0 -14", line=G, width=1.800) + "".join(needles(x, y, a, 13, 5, 70).replace(f'"{V}"', f'"{G}"') for x, y, a in ((0, -13, 0), (0, -4, 35), (0, -4, -35), (0, 6, 40), (0, 6, -40)))
    cone = path("M0 -4.500C4 -3 4 3 0 5.500C-4 3 -4 -3 0 -4.500z", G, width=.5) + path("M-3 -1L2.500 3M3 -1L-2.500 3M-2 -3L3 1M2 -3L-3 1", width=.35)
    return out + "".join(group(cone, x, y, 1.150) for x, y in ((-5, 11), (5, 11), (0, 16)))


T["141410"] = lambda: arms("y", V, 3, "ASSEICEIRA - RIO MAIOR", *pair(gold_pine_twig_two_cones(), 18, 35, 54), (gyron_cross(), 50, 34, 54), masonry(square(-2, 70, 102, 104), [arch(50, 96, 20, 110)], 6, 13, top=70), arch_ring(50, 96, 20, 5), tide(94, [S, B, S], 2.400, 3))


def three_olives_tied():
    """Three green olive twigs from one foot, tied with a red ribbon. 74 wide, 40 high."""
    side = twig([(4, 17), (16, 8), (30, -10)], V, K, step=6, long=11, bare=.15)
    ribbon = "".join(path(f"M0 13C{s * 10} 9 {s * 14} 19 {s * 24} 14L{s * 34} 8L{s * 30} 15C{s * 24} 20 {s * 12} 21 0 16z", R, width=.5) for s in (-1, 1))
    return M(side) + side + twig([(0, 20), (0, 6), (0, -14)], V, K, step=6, long=11, bare=.1) + ribbon


T["141405"] = lambda: arms("g", G, 3, "FRÁGUAS - RIO MAIOR", (water_mill_wheel(), 50, 21, 36), *(bar(y, 5.600, col, 2.200, 3) for y, col in ((45, B), (50.500, S), (56, B), (61.500, S), (67, B))), (three_olives_tied(), 50, 90, None, 74))


def mortar_of_rue():
    """A gold mortar with its pestle and green leaves of rue on it. 26 wide, 34 high."""
    out = path("M1 -17H4.500L3 -2H0z", G, width=.6) + path("M-12 -4H12V0H-12zM-10 0H10L7 15H-7z", G, width=.65)
    return out + "".join(d.leaf(0, 11, a, 6, 2.600, V, .4) for a in (-150, -120, -90, -60, -30)) + path("M0 14V7", line=V, width=1)


def oak_red_acorns():
    """The stripped cork oak with small red acorns."""
    return stripped_cork_oak() + "".join(circle(x, y, 1.700, R) + f'<circle cx="{x}" cy="{y}" r="1.700" fill="none" stroke="{K}" stroke-width=".35"/>' for x, y in ((-24, -8), (-14, -20), (-2, -28), (12, -22), (23, -10), (-10, -8), (4, -12), (14, -6), (-18, -1), (19, 1)))


T["141417"] = lambda: arms("b", S, 3, "UNIÃO DAS FREGUESIAS DE\n=OUTEIRO DA CORTIÇADA E ARRUDA DOS PISÕES", (oak_red_acorns(), 50, 37, 68), *pair(M(jug(R)), 17, 58, 25), path("M-2 92C16 88 36 74 50 74C64 74 84 88 102 92V124H-2z", B, width=.7), (mortar_of_rue(), 50, 94, 32))


T["141408"] = lambda: arms("Q pw", G, 3, "FREGUESIA DE RIO MAIOR", (c.bunch(P), 50, 21, None, 46), mound(56, 124, V, 70, 56), mound(56, 124, V, 28, 54), path("M50 68L62 88L52 93L38 88z", S, width=.65) + path("M50 68L52 93", width=.6), *(bar(y, 5.500, col, 2, 3) for y, col in ((94, S), (99.500, B), (105, S), (110.500, B), (116, S))))


def round_bell_tower():
    """A round white tower with battlements, a pointed roof with a vane, a gold bell in its window. 26 wide, 74 high."""
    out = path("M-.6 -37H.6V-30H-.6zM.6 -36L6 -34.500L.6 -33z", K, S, .3) + path("M0 -31L9 -14H-9z", S, width=.6)
    out += path("M-12 -14H-8.500V-11H-5V-14H-1.700V-11H1.700V-14H5V-11H8.500V-14H12V33C6 37 -6 37 -12 33z", S, width=.7) + path("M-12 -8C-6 -6 6 -6 12 -8", width=.5)
    return out + path("M-5 9V-1C-5 -7 5 -7 5 -1V9z", V, width=.6) + group(bell(G), 0, 3, .55) + path("M-5 -1.500H5", line=G, width=1.300)


def wheel_half_sunk():
    """The upper half of a gold mill wheel. 38 wide, 24 high."""
    return recoloured(water_mill_wheel(), R, G).replace(f'stroke="{R}"', f'stroke="{G}"')


T["141418"] = lambda: arms("w", V, 3, "UNIÃO DAS FREGUESIAS DE\n=SÃO JOÃO DA RIBEIRA E RIBEIRA DE SÃO JOÃO", *pair(upright_twig(G, K), 17, 40, 56), (round_bell_tower(), 50, 36, 72), (wheel_half_sunk(), 50, 88, 32), tide(92, [S, B, S], 2.400, 3), scroll=S)


def blue_bell_tower():
    """A blue bell tower with white walls between its pillars, a pointed roof with a cross, a black bell. 28 wide, 76 high."""
    out = path("M-.9 -38H.9V-35H3.500V-33.300H.9V-28H-.9V-33.300H-3.500V-35H-.9z", B, width=.4) + path("M0 -29L8 -11H-8z", B, width=.6)
    out += "".join(path(f"M{s * 10.500 - 1.300} -11L{s * 10.500} -20L{s * 10.500 + 1.300} -11z", B, width=.5) + circle(s * 10.500, -20, 1.300, B) for s in (-1, 1))
    out += rect(-13, -11, 26, 4, B, .6) + rect(-11, -7, 22, 41, B, .6) + rect(-8, 13, 16, 19, S, .5) + rect(-13, 33, 26, 5, B, .6)
    return out + path("M-7 10V0C-7 -7 7 -7 7 0V10z", G, width=.6) + group(bell(K, K), 0, 4, .6) + path("M-7 -.5H7", line=K, width=1)


T["141411"] = lambda: arms("b", G, 3, "S. SEBASTIÃO - RIO MAIOR", *pair(sails(B, K), 19, 20, 32), (blue_bell_tower(), 50, 46, 76), (open_twigs(38, 46), 50, 87, 48))


# Salvaterra de Magos
def concertina():
    """A white concertina with gold ends and folds. 56 wide, 20 high."""
    out = path("M-14 -7C-6 -10 6 -10 14 -7V7C6 4 -6 4 -14 7z", S, width=.6) + path("".join(f"M{x} {-7 - (1 - x * x / 196) * 2:.1f}V{7 - (1 - x * x / 196) * 2.5:.1f}" for x in range(-12, 13, 3)), line=G, width=1.300) + path("".join(f"M{x} {-7 - (1 - x * x / 196) * 2:.1f}V{7 - (1 - x * x / 196) * 2.5:.1f}" for x in range(-13, 14, 3)), width=.4)
    for s in (-1, 1):
        out += path(f"M{s * 14} -9H{s * 24}L{s * 28} -4V4L{s * 24} 9H{s * 14}z", G, width=.65) + path(f"M{s * 16.500} -6H{s * 22}L{s * 25} -3V3L{s * 22} 6H{s * 16.500}z", S, width=.5) + "".join(circle(s * x, y, .9, K) for x, y in ((19, -3), (19, 0), (19, 3), (22, -1.500), (22, 1.500)))
    return out


def ear_of_silver():
    """A white ear of rice, nearly upright. 12 wide, 42 high."""
    return twig([(4, 20), (2, 6), (-3, -16)], S, None, step=4.500, long=7, broad=2.900, bare=.35, spread=34)


T["141509"] = lambda: arms("y", V, 3, "FOROS DE SALVATERRA", (concertina(), 50, 14, None, 56), (walking_horse(S), 50, 51, None, 52), *pair(ear_of_silver(), 12, 54, 38), (swapped(tomato_plant().replace(f'"{R}"', f'"{G}"'), V, S), 50, 94, None, 48))


def boughs_of_gloria():
    """Two green oak boughs with broad toothed leaves; a red acorn in a gold cup at each foot. 82 wide, 84 high."""
    def leaf(x, y, a, k):
        q = "M0 0C-3 -2 -4 -5 -6 -6L-5.500 -9L-7 -12L-5.500 -15L-6 -18C-4 -20 -2 -23 0 -26C2 -23 4 -20 6 -18L5.500 -15L7 -12L5.500 -9L6 -6C4 -5 3 -2 0 0z"
        return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">{path(q, V, width=.7)}{path("M0 0V-23M0 -6L-4 -9M0 -6L4 -9M0 -12L-4.500 -15M0 -12L4.500 -15", width=.5)}</g>'
    one = path("M-10 38C6 32 24 22 30 0C31 -8 31 -16 30 -24", line=K, width=2.400) + path("M-10 38C6 32 24 22 30 0C31 -8 31 -16 30 -24", line=V, width=1.500)
    one += "".join(leaf(*q) for q in ((30, -22, 5, .95), (31, -8, 52, .8), (30, -4, -42, .85), (27, 12, 62, .85), (25, 16, -45, .7), (12, 29, 95, .85), (15, 27, 20, .62)))
    return M(one) + one + "".join(turned(acorn(R, G), s * 62, s * 8, 28) for s in (-1, 1))


def lynx_face():
    """The red face of a lynx, gold eyes. 24 wide, 26 high."""
    out = path("M-9 -13L-3.500 -9H3.500L9 -13L9 -4L12 2L10 3L11 7L7.500 7L6 11L3 10L0 13L-3 10L-6 11L-7.500 7L-11 7L-10 3L-12 2L-9 -4z", R, width=.65)
    out += "".join(path(f"M{s * 2} -1.500L{s * 6} -3.500L{s * 5.500} -.5z", G, width=.45) + path(f"M{s * 7.500} -10L{s * 6} -7M{s * 3} 5L{s * 8} 4M{s * 3} 6L{s * 7} 7M{s * 1.500} -8L{s * 2} -5M{s * 5} -7L{s * 5} -5", width=.55) for s in (-1, 1))
    return out + path("M-1.800 2H1.800L0 4.200z", K, K, .3) + path("M0 4V6M0 6C-1.500 8 -3 7.500 -4 6.500M0 6C1.500 8 3 7.500 4 6.500", width=.6)


T["141510"] = lambda: arms("Q by", S, 4, "GLÓRIA DO RIBATEJO", (boughs_of_gloria(), 50, 44, None, 84), (path("M-13 -15H13V3C13 11 6 14 0 16C-6 14 -13 11 -13 3z", B, width=.75) + "".join(circle(x, y, 3, S) for x, y in ((-6.500, -8.500), (6.500, -8.500), (0, -1), (-6, 6), (6, 6))), 50, 45, 32), (lynx_face(), 50, 99, 25))


def blue_rosary():
    """The rosary along the edge of the shield, in blue, its cross larger."""
    out = rosary_border().replace(f'"{S}"', f'"{B}"')
    return out + path("M48.500 34H51.500V38H56V41H51.500V50H48.500V41H44V38H48.500z", B, width=.5)


def corded_bugle():
    """A red bugle, its mouth to the left, a blue cord. 42 wide, 30 high."""
    ring = "M-10 -6H18M2 -6C-6 -4 -6 6 4 6H8C16 6 16 -3 10 -6"
    out = path(ring, line=K, width=4) + path(ring, line=R, width=2.800) + path("M-9 -8C-14 -9 -18 -12 -20 -14V2C-18 0 -14 -3 -9 -4z", R, width=.6) + path("M18 -8.500H21V-3.500H18z", R, width=.5)
    cord = "M2 7C6 9 10 7 12 9C16 13 18 9 20 15M4 8C8 11 8 13 13 14"
    return out + path(cord, line=K, width=2.300) + path(cord, line=B, width=1.500)


def red_black_plough():
    """A red plough with black coulter, share, wedge and chain. 62 wide, 30 high."""
    out = share_plough(R)
    return out + path("M-12 16L10 10L22 12L16 17z", K, K, .4) + path("M-3 -2L-1 8", line=K, width=2.400) + path("M-31 -6C-26 4 -18 2 -12 -3", line=K, width=1.300, more=' stroke-dasharray="2 1"')


T["141511"] = lambda: arms("b", G, 3, "GRANHO", blue_rosary(), (corded_bugle(), 50, 57, None, 40), (red_black_plough(), 50, 86, None, 56), folds="looped")


def camarinheira():
    """A green twig of crowberry: long leaves around white berries. 34 wide, 32 high."""
    out = "".join(d.leaf(0, 12, a, l, 4, V, .5) for a, l in ((-165, 18), (-15, 18), (-140, 20), (-40, 20), (-115, 20), (-65, 20))) + path("M-1 16V2H1V16z", V, width=.4)
    return out + "".join(circle(x, y, 1.900, S) + f'<circle cx="{x}" cy="{y}" r="1.900" fill="none" stroke="{K}" stroke-width=".45"/>' for x, y in ((-2, 2), (2, 1), (-2, -2.500), (2, -3.500), (-1.500, -7), (1.500, -8), (0, -11.500), (0, -15)))


T["141502"] = lambda: arms("b", G, 4, "MARINHAIS", *pair(camarinheira(), 29, 20, 32), rect(-2, 39, 104, 29, B, .8), (share_plough(), 50, 53.500, None, 56), (c.bunch(P), 50, 91, 36))


def shell_small(fill=G):
    """A small shell. 9 wide, 9 high."""
    return path("M-2 -3.800H2L1.500 -2.800C4 -2.500 5 0 4 2C3.800 3.500 2.500 3.500 2 3.200C1.500 4.500 -1.500 4.500 -2 3.200C-2.500 3.500 -3.800 3.500 -4 2C-5 0 -4 -2.500 -1.500 -2.800z", fill, width=.5) + path("M0 -2.500V3.800M-.7 -2.500L-2.200 3M.7 -2.500L2.200 3", width=.35)


def gold_swimming_fish():
    """A gold fish to the right. 28 wide, 12 high."""
    return M(recoloured(red_fish(), R, G).replace(f'stroke="{S}"', f'stroke="{K}"'))


T["141503"] = lambda: arms("Q wb", B, 4, "MUGE", (recoloured(c.bunch(G, S), V, S), 50, 23, 36), *("".join(group(shell_small(), x0 + (i - n / 2) * 10, 42 + n * 8.500, .95) for n in range(4) for i in range(n + 1)) for x0 in (24, 76)), tide(80, [S, B, S], 2.600, 3), *((gold_swimming_fish(), x, 98, None, 27) for x in (34, 66)), folds="looped")


def hooded_falcon():
    """A brown falcon to the left with a black hood, white breast with dark spots. 56 wide, 56 high."""
    brown, legs = "#7a4a20", path("M-6 14L-9 25L-14 27M-9 25L-6 28M2 15L2 26L-3 28M2 26L5 28", line=K, width=2.600) + path("M-6 14L-9 25L-14 27M-9 25L-6 28M2 15L2 26L-3 28M2 26L5 28", line=G, width=1.700)
    out = path("M12 10L27 24L23 28L8 15z", brown, width=.6) + legs
    out += piece(S, [(-17, -16), (-16, -6), (-14, 4)], [(-14, 4), (-8, 16), (6, 17)], [(6, 17), (10, 10), (4, 0)], [(4, 0), (-4, -14), (-10, -20)], [(-10, -20), (-17, -16)], width=.6)
    out += piece(brown, [(-9, -17), (0, -14), (10, -4)], [(10, -4), (20, 6), (28, 18)], [(28, 18), (16, 16), (7, 12)], [(7, 12), (-3, 2), (-9, -17)], width=.6) + strokes([(-4, -8), (4, 4), (14, 12)], [(0, -11), (10, 2), (22, 14)], [(4, -8), (14, 3), (24, 14)], line="#3a2008", width=.7)
    out += path("M-17 -15C-20 -22 -14 -28 -8 -26C-3 -25 -2 -20 -5 -16C-8 -14 -14 -13 -17 -15z", K, S, .4) + path("M-17.500 -20C-22 -20 -23 -17 -22 -14L-17 -16z", G, width=.5) + path("M-9 -26L-7 -30L-5 -26z", K, S, .3)
    return out + strokes(*([(x, y), (x + .5, y + 1.200), (x, y + 2.500)] for x, y in ((-12, -9), (-8, -7), (-12, -2), (-7, 0), (-3, 3), (-9, 5), (-4, 9), (1, 9), (3, 13), (-6, 12))), line="#3a2008", width=1)


T["141512"] = lambda: arms("b", G, 3, "FREGUESIA DE SALVATERRA DE MAGOS", *pair(c.ear(V, stalk=12, beard=5, n=8), 13, 39, 48), (hooded_falcon(), 50, 37, 54), tide(77, [B, S, B, S], 2.800, 3))


# Sardoal
def tall_iris(stem, bloom):
    """An iris in one metal with its bloom in the other. 40 wide, 84 high."""
    out = tube([(2, 41), (1, 16), (-2, -14)], [3.200, 2.800, 2], stem, .5)[0]
    out += "".join(turned(path("M0 0C-6 -6 -6 -14 0 -20C3 -14 3 -6 0 0z", stem, width=.55), a, x, y) for x, y, a in ((2, 32, -52), (3, 30, 52), (1, 14, -48), (2, 12, 48)))
    side = piece(bloom, [(0, 4), (-8, 0), (-14, -6)], [(-14, -6), (-20, -4), (-20, 2)], [(-20, 2), (-16, 8), (-10, 8)], [(-10, 8), (-4, 9), (0, 4)], width=.65)
    head = side + M(side) + piece(bloom, [(0, 5), (-8, -4), (-7, -14)], [(-7, -14), (-4, -18), (0, -21)], [(0, -21), (4, -18), (7, -14)], [(7, -14), (8, -4), (0, 5)], width=.65) + piece(bloom, [(0, 2), (-6, 10), (-2, 15)], [(-2, 15), (2, 16), (4, 13)], [(4, 13), (5, 7), (0, 2)], width=.6)
    return out + group(head + strokes([(0, 4), (0, -6), (0, -16)], [(-2, 4), (-10, 1), (-16, 1)], [(2, 4), (10, 1), (16, 1)], width=.5) + path("M-1.200 5L0 -5L1.200 5z", stem, width=.4), -2, -22)


T["141701"] = lambda: arms("w", B, 3, "ALCARAVELA", (tall_iris(G, S), 28, 53, 84), (tall_iris(S, G), 73, 53, 84), folds="looped")


def pine_twig_of_montalegre():
    """A green pine twig with two green cones. 32 wide, 46 high."""
    out = path("M-2 23C0 10 4 0 6 -10", line=V, width=2) + "".join(needles(x, y, a, 14, 6, 90) for x, y, a in ((6, -9, 15), (4, -2, 60), (3, 0, -45), (1, 8, 65), (0, 10, -50)))
    cone = path("M0 -6C5 -4 5 4 0 7C-5 4 -5 -4 0 -6z", V, width=.6) + path("M-3.500 -2L3 3.500M3.500 -2L-3 3.500M-2.500 -4L4 1M2.500 -4L-4 1", width=.45)
    return out + "".join(group(cone, x, y) for x, y in ((-9, 13), (8, 14)))


T["141702"] = lambda: arms("r", S, 3, "SANTIAGO DE MONTALEGRE", (c.shell(R), 50, 22, 34), *pair(M(pine_twig_of_montalegre()), 24, 57, 48), (three_olives_tied().replace(R, V), 50, 92, None, 52))


def orle_of_sardoal():
    """An olive bough at the left and a kermes oak bough at the right that ring the shield, tied red. 90 wide, 104 high."""
    pts = [(7, 50), (-20, 42), (-38, 16), (-39, -16), (-31, -42), (-12, -48)]
    olive = twig(pts, V, K, step=7, long=12, bare=.08)
    oak = path("M-7 50C20 44 38 22 39 -8C39 -30 28 -42 14 -46", line=K, width=2.300) + path("M-7 50C20 44 38 22 39 -8C39 -30 28 -42 14 -46", line=V, width=1.500)
    oak += "".join(oak_leaf(x, y, a, .8, V) for x, y, a in ((14, 42, 20), (17, 40, 120), (26, 31, 0), (28, 29, 105), (34, 16, -20), (36, 12, 80), (38, 0, -45), (39, -5, 60), (38, -16, -60), (37, -19, 40), (33, -30, -80), (30, -35, 25), (22, -42, -100), (18, -45, 0), (13, -46, -60)))
    return olive + oak + path("M-4 40C-16 32 -20 46 -32 38L-29 45C-18 50 -12 40 -4 45zM4 40C16 32 20 46 32 38L29 45C18 50 12 40 4 45zM-4.500 38.500H4.500V46.500H-4.500z", R, width=.55)


T["141703"] = lambda: arms("g", G, 3, "FREGUESIA DE SARDOAL", (orle_of_sardoal(), 50, 58, 106), (open_book(S, K).replace("#8a9099", B), 50, 32, 24), (lizard(), 50, 61, None, 50))


T["141704"] = lambda: arms("g", G, 3, "VALHASCOS", *((c.rose(R, S, V), x, 19, 24) for x in (20, 50, 80)), *pair(square_millstone(R, G), 25, 54, 32), (green_cabbage(), 50, 91, 36), folds="looped")


# Santarém
def crossed_black_distaffs():
    """Two black distaffs with open cages, crossed. 62 wide, 70 high."""
    one = path("M-1.300 -14H1.300V36H-1.300z", K, K, .4) + path("M0 -36C-7 -30 -7 -20 0 -13C7 -20 7 -30 0 -36z", line=K, width=1.700) + path("M0 -40V-12M-4 -30H4M-5 -24H5", line=K, width=1.100) + path("M-2.500 -15H2.500V-10H-2.500zM-2 -8H2V-5H-2z", K, S, .3)
    return turned(one, 41) + turned(one, -41)


T["141601"] = lambda: arms("r", S, 3, "ABITUREIRAS - SANTARÉM", *((c.rose(R, G, V), x, y, 15) for x, y in ((12, 11), (37, 11), (63, 11), (88, 11), (12, 35), (88, 35), (12, 60), (88, 60), (17, 84), (83, 84), (35, 101), (65, 101))), (crossed_black_distaffs(), 50, 57, 62), (c.vine_leaf(V), 50, 32, 23))


def pointed_cross():
    """A blue cross whose arms end in a band and a small point. 40 wide, 42 high."""
    arm = path("M-2.200 0V-15H-3V-18.500H-1L0 -21.500L1 -18.500H3V-15H2.200V0z", B, width=.6)
    return "".join(turned(arm, a) for a in range(0, 360, 90)) + path("M-2.200 -4V4M2.200 -4V4M-4 -2.200H4M-4 2.200H4", line=B, width=1.500)


T["141602"] = lambda: arms("g", S, 3, "ABRÃ - SANTARÉM", (pointed_cross(), 50, 23, 40), (red_cog_open(), 50, 64, 40), (open_twigs(40, 72), 50, 74, 70), folds="looped")
T["141604"] = lambda: arms("y", S, 4, "ALCANEDE", (c.cross_fleury(V, 13, 1.700), 50, 21, 36), (castle(K, R), 50, 71, None, 72))


def black_fountain():
    """A black fountain with blue water. 38 wide, 48 high."""
    out = fountain_with_jets().replace(f'stroke="{S}"', '"#j"').replace(f'fill="{S}"', '"#f"').replace(f'stroke="{K}"', f'stroke="{S}"').replace('"#j"', f'stroke="{B}"').replace('"#f"', f'fill="{K}"')
    return out


T["141605"] = lambda: arms("Q pw", S, 4, "ALCANHÕES", (red_flying_dragon(), 50, 23, None, 50), *pair(c.bunch(P), 19, 64, 38), (black_fountain(), 50, 89, 44))


def two_row_bend_red_white():
    """A bend of red and white squares in two rows."""
    k = 9.500
    return '<g transform="translate(50 48) rotate(46)">' + "".join(rect(i * k, j * k - k, k, k, R if (i + j) % 2 else S, .5) for i in range(-9, 10) for j in range(2)) + "</g>"


def ring_cockade(outer, inner):
    return circle(0, 0, 15, outer) + f'<circle r="15" fill="none" stroke="{K}" stroke-width=".7"/>' + circle(0, 0, 7.500, inner) + f'<circle r="7.500" fill="none" stroke="{K}" stroke-width=".7"/>'


T["141606"] = lambda: arms("r", G, 3, "ALMOSTER - SANTARÉM", two_row_bend_red_white(), (ring_cockade(R, B), 76, 23, 31), (ring_cockade(B, S), 24, 78, 31))


def saw_and_axe():
    """A white saw and a white axe, crossed. 36 wide, 30 high."""
    saw = path("M-2 -14H2V12H-2" + "".join(f"L-4 {y}L-2 {y - 2}" for y in range(10, -13, -3)) + "z", S, width=.55) + path("M-3 -18H3V-14H-3zM-3 12H3V16H-3z", S, width=.5)
    axe = path("M-1.300 -15H1.300V18H-1.300z", S, width=.5) + path("M-2 -15H2V-9C-3 -9 -6 -7 -9 -4C-10 -9 -9 -15 -7 -19C-5 -16 -3 -15 -2 -15z", S, width=.55)
    return turned(saw, -62) + turned(axe, 55)


T["141607"] = lambda: arms("Q rw", R, 4, "AMIAIS DE BAIXO", (leafy_tree(G, w=68, high=84, leaves=110, seed=6, long=9, thick=5), 50, 45, 80), (saw_and_axe(), 21, 68, 26), (M(anvil()), 81, 66, None, 32), *(bar(y, 6, col, 2.200, 3) for y, col in ((92, S), (98, B), (104, S))))


def gold_grid():
    """A gold gridiron, its handle down. 26 wide, 52 high."""
    return turned(recoloured(gridiron(), S, G).replace(f'stroke="{S}"', f'stroke="{G}"'), 180)


def millet_bird():
    """A white bird that alights to the right, red breast, red bill. 28 wide, 28 high."""
    out = piece(S, [(0, 0), (-9, -5), (-12, -14)], [(-12, -14), (-5, -11), (3, -4)], width=.5) + piece(S, [(3, -1), (-1, -8), (0, -16)], [(0, -16), (6, -9), (7, -2)], width=.5)
    out += piece(S, [(13, -8), (11, -13), (6, -10)], [(6, -10), (2, -2), (-6, 4)], [(-6, 4), (-11, 8), (-14, 12)], [(-14, 12), (-6, 12), (0, 9)], [(0, 9), (9, 5), (13, -8)], width=.55) + piece(R, [(12, -5), (7, 2), (0, 7)], [(0, 7), (9, 5), (12, -5)], width=.3)
    return out + path("M13 -10L17 -8L13 -7z", R, width=.35) + circle(10, -9, .9, R) + path("M0 8L1 14M4 7L6 13", line=R, width=1.100)


T["141608"] = lambda: arms("y", V, 4, "ARNEIRO DAS MILHARIÇAS", (gold_grid(), 50, 29, 52), *pair(millet_bird(), 17, 19, 28), *((recoloured(cob(G), V, G), x, y, 27) for x, y in ((20, 56), (80, 56), (50, 90))))


def gold_rose_on_stem():
    """A gold rose with a blue heart on a white stem with two leaves. 32 wide, 56 high."""
    out = path("M-1.500 -4H1.500V28L-1.500 27z", S, width=.55) + "".join(turned(path("M0 0C-6 -4 -6 -13 0 -18C6 -13 6 -4 0 0z", S, width=.6) + path("M0 0V-14", width=.45), a, 0, 17) for a in (-62, 62))
    return out + group(c.rose(G, B, S), 0, -13, 1)


T["141628"] = lambda: arms("y", R, 3, "GANÇARIA", *(path("M{0} -4V124H{1}".format(*(q if s < 0 else 100 - q for q in (12, 23))) + "".join(f"L{(17 if s < 0 else 83)} {y - 2}L{(23 if s < 0 else 77)} {y - 6}" for y in range(124, -4, -6)) + "z", S, width=.6) for s in (-1, 1)), (gold_rose_on_stem(), 50, 35, 58), (jug(S), 50, 88, 40))


def ermine_tail():
    """A black ermine tail. 16 wide, 24 high."""
    return "".join(circle(x, y, 3, K) for x, y in ((0, -9), (-3.800, -5), (3.800, -5))) + path("M-1 -6H1C2 2 4 8 8 11L3.500 9.500L0 13L-3.500 9.500L-8 11C-4 8 -2 2 -1 -6z", K, K, .3)


def bridge_with_battlements():
    """A white bridge with battlements and purple joints, one low arch."""
    top = [(-2, 65), (8, 65), (8, 71), (25, 71), (25, 65), (42, 65), (42, 71), (58, 71), (58, 65), (75, 65), (75, 71), (92, 71), (92, 65), (102, 65)]
    return masonry(Polygon(top + [(102, 124), (-2, 124)]), [arch(50, 118, 26, 130)], 8, 16, line=P, top=71) + arch_ring(50, 118, 26, 5)


T["141613"] = lambda: arms("Q wp", V, 3, "MOÇARRIA", rect(-2, -2, 104, 32, S, .8), *((ermine_tail(), x, 15, 25) for x in (18, 50, 82)), bridge_with_battlements(), folds="looped")


T["141614"] = lambda: arms("Q rb", K, 4, "PERNES", *((c.ear(G, stalk=8, beard=5, n=6), x + (j % 2) * 12.500, 8 + j * 23, 22) for j in range(4) for x in (0, 25, 50, 75, 100)), (c.rose(R, R, V), 50, 40, 46), tide(80, [S, B, S, B, S], 2.400, 3), folds="looped")


def olive_of_silver():
    """A white olive twig, black fruit, upright. 24 wide, 50 high."""
    return twig([(4, 25), (0, 6), (0, -20)], S, K, step=7, long=13, broad=2.800, bare=.2)


T["141616"] = lambda: arms("y", B, 3, "PÓVOA DA ISENTA", (crown_of_mary(), 50, 20, 32), *pair(olive_of_silver(), 18, 49, 52), (group(leafy_tree(G, S, w=66, high=70, leaves=95, seed=13, long=7.500, thick=5), 0, 35), 50, 82, 56))
T["141632"] = lambda: arms("g", S, 3, "UNIÃO DAS FREGUESIAS DE ROMEIRA E VÁRZEA", (olive_with_black(), 50, 36, 60), *(bar(y, 6, col, 2.200, 4) for y, col in ((79, B), (85, S), (91, B), (97, S), (103, B), (109, S), (115, B))), scroll=S)


def blue_ship():
    """A blue ship with two pointed sails and a pennant. 70 wide, 64 high."""
    out = path("M-4 14L6 -32M20 14L28 -18", line=B, width=1.700) + path("M6 -33C-1 -37 -7 -29 -14 -32C-18 -34 -22 -32 -25 -29C-19 -29 -17 -27 -12 -27C-6 -27 -1 -31 6 -30z", B, S, .5)
    out += path("M9 -31C3 -14 6 -2 11 9C0 5 -14 5 -28 8C-12 -4 2 -14 9 -31zM32 -21C26 -8 28 2 34 8C27 5 20 5 13 8C20 0 28 -10 32 -21z", B, S, .6)
    out += path("M-34 6L-22 13C-6 17 10 17 26 13L33 10C32 20 28 27 22 30H-14C-24 26 -28 16 -34 6z", B, S, .6) + path("M-28 14C-10 21 12 21 31 16M-24 20C-8 26 14 26 28 21", line=S, width=.7)
    return out


T["141635"] = lambda: arms("r", S, 3, "S. VICENTE DO PAUL", (blue_ship(), 50, 34, None, 74), (M(figures.raven()), 20, 38, None, 15), (figures.raven(), 82, 36, None, 15), masonry(square(-2, 73, 102, 106), [arch(25, 98, 16, 112), arch(75, 98, 16, 112)], 5, 11, fill=R, top=73), arch_ring(25, 98, 16, 4, R), arch_ring(75, 98, 16, 4, R), tide(95, [B, S, B], 2.400, 3))


T["141636"] = lambda: arms("g", G, 3, "VALE DE FIGUEIRA - SANTARÉM", (turned(M(herdsman_cap()), 150), 50, 22, None, 30), (fig_leaf(), 50, 57, 33), *pair(upright_twig(), 17, 53, 52), tide(82, [B, S, B, S, B], 2.400, 3))


def pine_of_natural():
    """A great pine with brown trunk and boughs, green needles. 96 wide, 74 high."""
    brown = "#7a4a20"
    out = tube([(0, 37), (0, 18), (-2, 0)], [15, 11, 9], brown, .7)[0] + path("M-7 34C-12 38 -14 37 -18 39H18C14 37 12 38 7 34z", brown, width=.5)
    for pts, w in (([(-1, 4), (-14, -6), (-34, -8)], [7, 4.500, 2.500]), ([(0, 4), (14, -8), (36, -10)], [7, 4.500, 2.500]), ([(-1, 2), (-8, -14), (-22, -22)], [6, 4, 2.200]), ([(0, 2), (8, -14), (22, -24)], [6, 4, 2.200]), ([(-1, 2), (0, -14), (0, -26)], [6, 4, 2.200])):
        out += tube(pts, w, brown, .5)[0]
    r = random.Random(2)
    for x, y in [(-40, -6), (-32, -11), (-24, -7), (-30, -20), (-22, -25), (-14, -20), (-8, -30), (0, -30), (8, -31), (15, -21), (23, -27), (31, -21), (25, -9), (34, -13), (42, -8), (-16, -10), (0, -20), (17, -12), (-38, -14), (39, -17)]:
        out += "".join(turned(path("M-.8 0C-1 -5 -.6 -8 0 -10C.6 -8 1 -5 .8 0z", V, width=.35), a + r.uniform(-10, 10), x, y) for a in range(-110, 111, 22))
    return out + "".join(path("M0 -2.600C2.300 -1.500 2.300 1.500 0 3C-2.300 1.500 -2.300 -1.500 0 -2.600z", G, width=.4, more=f' transform="translate({x} {y})"') for x, y in ((-28, -10), (-18, -18), (-4, -25), (10, -24), (24, -16), (32, -9)))


def black_bridge_two_arches():
    """A black bridge that rises to its middle, white joints, two arches."""
    top = [(x, 82 + (x - 50) ** 2 / 300) for x in range(-2, 103, 4)]
    return masonry(Polygon(top + [(102, 116), (-2, 116)]), [arch(32, 104, 12, 120), arch(68, 104, 12, 120)], 5, 11, fill=K, line=S, top=82) + "".join(arch_ring(x, 104, 12, 3.500, K).replace(f'stroke="{K}"', f'stroke="{S}"') for x in (32, 68))


T["141625"] = lambda: arms("Q gw", S, 4, "VALE DE SANTARÉM", (pine_of_natural(), 50, 38, None, 96), (M(black_horse()), 20, 62, 44), (black_horse(), 80, 62, 44), black_bridge_two_arches(), tide(103, [B, S, B], 2, 3), folds="looped")


# Tomar
def round_templar_cross():
    """The red cross of the Templars, its four arms cut from a disc. 32 wide."""
    from shapely.affinity import rotate
    one = [(-2, -2)] + [(-2 - 6.800 * t ** 1.700, -2 - 11.300 * t) for t in (.2, .4, .6, .8, 1)] + [(16 * cos_(a), 16 * sin_(a)) for a in range(-117, -62, 9)] + [(2 + 6.800 * t ** 1.700, -2 - 11.300 * t) for t in (1, .8, .6, .4, .2, 0)]
    pts = [q for a in range(0, 360, 90) for q in rotate(Polygon(one), a, origin=(0, 0)).exterior.coords[:-1]]
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "z", R, width=.6)


def crossed_picks():
    """A black maul and a black pickaxe, crossed. 34 wide, 32 high."""
    maul = path("M-1.300 -8H1.300V19H-1.300z", K, K, .3) + f'<ellipse cy="-12" rx="5" ry="6" fill="{K}"/>'
    pick = path("M-1.300 -14H1.300V18H-1.300z", K, K, .3) + path("M-13 -7C-9 -15 9 -15 13 -7C7 -11.500 -7 -11.500 -13 -7z", K, K, .5)
    return turned(maul, -50) + turned(pick, 50)


def cart_wheel(fill=V, hole=G):
    """A wheel with six spokes. 32 wide."""
    out = circle(0, 0, 16, fill) + f'<circle r="16" fill="none" stroke="{K}" stroke-width=".7"/>'
    out += "".join(path(f"M{4.5 * cos_(a + 16):.1f} {4.5 * sin_(a + 16):.1f}L{12 * cos_(a + 6):.1f} {12 * sin_(a + 6):.1f}A12 12 0 0 1 {12 * cos_(a + 54):.1f} {12 * sin_(a + 54):.1f}L{4.5 * cos_(a + 44):.1f} {4.5 * sin_(a + 44):.1f}z", hole, width=.55) for a in range(30, 390, 60))
    return out + circle(0, 0, 1.700, hole)


T["141817"] = lambda: arms("r", G, 3, UNION + "ALÉM DA RIBEIRA E PEDREIRA", (cross_of_christ(), 50, 20, 30), (c.bunch(P), 21, 49, 27), (crossed_picks(), 78, 49, None, 32), (cart_wheel(), 50, 74, 26), tide(88, [B, S, B], 2.400, 3), scroll=S)


def wavy_pall():
    """A white pall with wavy edges, narrow."""
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    def ribbon(a, b, n):
        (x0, y0), (x1, y1) = a, b
        long = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
        ux, uy = (x1 - x0) / long, (y1 - y0) / long
        pts = [(x0 + ux * t * long / 40 - uy * 1.800 * sin_(t * 9 * n), y0 + uy * t * long / 40 + ux * 1.800 * sin_(t * 9 * n)) for t in range(41)]
        return LineString(pts).buffer(4.800, cap_style=2 if n != 3 else 1)
    whole = unary_union([ribbon((50, 48), (4, -8), 3), ribbon((50, 48), (96, -8), 3), ribbon((50, 46), (50, 126), 4)])
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in list(whole.simplify(.15).exterior.coords)[:-1]) + "z", S, width=.7)


def crown_with_dove(fill=S):
    """The closed crown of the Holy Ghost, a small dove on its orb. 34 wide, 32 high."""
    return group(recoloured(crown_of_mary(), G, fill), 0, 4) + group(c.dove(S, G), 0, -17, .5)


def unrolled_parchment():
    """A gold parchment, rolled at both ends. 30 wide, 42 high."""
    out = path("M-9 -14C-6 -6 -8 6 -6 15H12C10 6 13 -6 10 -14z", G, width=.65)
    out += path("M-12 -21H9C15 -21 15 -13 9 -13H-9C-7 -16 -8 -20 -12 -21z", G, width=.65) + path("M-12 -21C-17 -20 -16 -13 -11 -14C-8 -15 -9 -18 -12 -18", G, width=.6)
    return out + path("M-6 14H12C17 14 17 21 11 21H-8C-13 20 -12 14 -6 14z", G, width=.65) + path("M12 14C8 15 8 19 11 19", width=.6)


T["141802"] = lambda: arms("Q yb", B, 4, "ASSEICEIRA - TOMAR", wavy_pall(), (crown_with_dove(), 50, 20, 31), (unrolled_parchment(), 24, 73, 38), (gold_vase(), 77, 72, 36))


def double_aqueduct():
    """A gold aqueduct of two rows of arches from side to side."""
    small = [arch(x, 58, 3, 63) for x in range(5, 100, 9)]
    great = [arch(x, 76, 5.500, 90) for x in (6, 23.600, 41.200, 58.800, 76.400, 94)]
    return masonry(square(-2, 50, 102, 88), small + great, 6.500, 12, fill=G, top=50, foot=88) + path("M-2 50H102V53H-2zM-2 64H102V66.500H-2z", G, width=.55)


def small_fountain():
    """A roundel of blue and white waves. 14 wide."""
    out = circle(0, 0, 7, B)
    return out + "".join(path(f"M{-w} {y}C{-w * .6:.1f} {y - 2} {-w * .4:.1f} {y - 2} 0 {y}S{w * .6:.1f} {y + 2} {w} {y}", line=S, width=1.500) for y, w in ((-3.600, 5.600), (0, 6.600), (3.600, 5.600))) + f'<circle r="7" fill="none" stroke="{K}" stroke-width=".55"/>'


T["141804"] = lambda: arms("w", V, 3, "CARREGUEIROS", (dove_of_the_ghost(), 50, 13, 23), (recoloured(crown_of_mary(), G, S), 50, 37, 22), double_aqueduct(), *((small_fountain(), x, 97, 13) for x in (26, 42, 58, 74)))


def red_hump_bridge():
    """A red bridge that rises to its middle, white joints, one arch."""
    top = [(x, 80 + (x - 50) ** 2 / 130) for x in range(-2, 103, 4)]
    return masonry(Polygon(top + [(102, 124), (-2, 124)]), [arch(50, 106, 16, 130)], 6, 12, fill=R, line=S, top=80) + arch_ring(50, 106, 16, 5, R)


T["141818"] = lambda: arms("b", S, 3, UNION + "CASAIS E ALVIOBEIRA", (round_templar_cross(), 50, 19, 32), *(path(f"M{x} 38L{x + 16.7:.1f} 57L{x} 76L{x - 16.7:.1f} 57z", V, width=.75) for x in (16.7, 50, 83.300)), (c.ear(G, stalk=8, beard=4, n=6), 16.700, 57, 25), (recoloured(cob(G), V, G), 83.300, 57, 24), red_hump_bridge(), scroll=S)


def cone_of_olalhas():
    """A gold pine cone with its scales, hanging. 18 wide, 24 high."""
    out = path("M0 -13V-10", line=G, width=1.700) + path("M-6 -9C-3 -11 3 -11 6 -9C10 -4 9 4 5 9C3 12 -3 12 -5 9C-9 4 -10 -4 -6 -9z", G, width=.6)
    return out + path("".join(f"M{x} {y}C{x + .6} {y + 3.500} {x + 4.400} {y + 3.500} {x + 5} {y}" for y, xs in ((-6, (-7.500, -2.500, 2.500)), (-2.500, (-8.500, -5, 0, 4)), (1, (-7.500, -2.500, 2.500)), (4.500, (-5, 0))) for x in xs), width=.5)


T["141808"] = lambda: arms("Q bw", V, 4, "OLALHAS", path("M22 27H78V60C78 78 66 88 50 90C34 88 22 78 22 60z", S, width=.75), *((cone_of_olalhas(), x, y, 20) for x, y in ((11, 14), (50, 14), (89, 14), (11, 54), (89, 54), (26, 95), (74, 95))), (c.dove(P, P), 50, 39, None, 32), path("M22 56C28 51 33 51 38 54C43 57 47 57 52 54C57 51 62 51 67 54C71 56 75 57 78 55V61C75 63 71 62 67 60C62 57 57 57 52 60C47 63 43 63 38 60C33 57 28 57 22 62z", B, width=.6), (cross_of_christ(), 50, 74, 17), folds="looped")


def pillory_of_paialvo():
    """A white pillory on four steps, iron arms at its head and a ball. 48 wide, 76 high."""
    out = "".join(path(f"M{-w} {y}H{w}V{y + 6}H{-w}z", S, width=.65) for w, y in ((23, 32), (17.500, 26), (12, 20), (7, 15)))
    out += path("M-3 15V-8H3V15zM-4 -8H4V-11H-4zM-2.700 -11V-26H2.700V-11zM-4 -26H4V-29H-4z", S, width=.65) + path("M-12 -18C-13 -22 -9 -22 -9 -21H9C9 -22 13 -22 12 -18", line=S, width=1.400)
    return out + circle(0, -33, 3.800, S) + f'<circle cy="-33" r="3.800" fill="none" stroke="{K}" stroke-width=".65"/>'


def narrow_palm():
    """An upright gold palm. 14 wide, 54 high."""
    return twig([(0, 27), (0, 0), (0, -22)], G, None, step=2.600, long=9.500, broad=1.500, bare=.1, spread=30)


T["141809"] = lambda: arms("y", R, 4, "PAIALVO", (pillory_of_paialvo(), 50, 58, 76), *pair(narrow_palm(), 17, 52, 56))
T["141814"] = lambda: arms("g", S, 3, "SABACHEIRA", (round_templar_cross(), 50, 18, 29), (sails(V, K), 22, 47, 34), (flat_mill_wheel_red(), 78, 47, 33), masonry(square(-2, 68, 102, 102), [arch(x, 88, 13, 110) for x in (18, 50, 82)], 5, 10, fill=K, line=S, top=68), "".join(arch_ring(x, 88, 13, 2.800, K).replace(f'stroke="{K}"', f'stroke="{S}"') for x in (18, 50, 82)), tide(93, [B, S, B], 2.200, 3))


def lying_purple_key():
    """A purple key laid across, its bit up at the left with a cross cut out. 92 wide, 22 high."""
    out = path("M-46 -1.700H33V1.700H-46zM-43 -1.700V-13C-39 -11 -35 -11 -30 -13V-1.700z", P, width=.6) + path("M-37.300 -10H-35.700V-8H-33.500V-6.500H-35.700V-4H-37.300V-6.500H-39.500V-8H-37.300z", S, width=.3)
    return out + "".join(f'<path d="M33 0C33 -4 35 -5 36 -5C35 -10 44 -11 45 -6C47 -4 47 4 45 6C44 11 35 10 36 5C35 5 33 4 33 0z" fill="none" stroke="{q}" stroke-width="{w}"/>' for q, w in ((K, 3.800), (P, 2.700))) + path("M28 -3H32V3H28z", P, width=.5)


T["141813"] = lambda: arms("p", S, 3, "SÃO PEDRO DE TOMAR", (round_templar_cross(), 50, 20, 34), (lying_purple_key(), 50, 49, None, 90), (c.bunch(P), 50, 66, 29), tide(84, [B, S, B, S, B], 2.200, 3))


# Torres Novas
def natural_olive():
    """An olive tree with brown trunk and open boughs, green leaves, black fruit, roots. 80 wide, 102 high."""
    brown = "#8a5a34"
    out = tube([(0, 48), (1, 22), (-2, 0)], [10, 7.500, 6.500], brown, .6)[0] + "".join(tube(p, [4, 2.500, .8], brown, .4)[0] for p in ([(-1, 46), (-10, 48), (-24, 52)], [(1, 46), (10, 48), (24, 52)], [(-1, 47), (-6, 52), (-12, 57)], [(1, 47), (6, 52), (12, 57)]))
    for pts in ([(-2, 4), (-14, -8), (-36, -8)], [(-2, 0), (-12, -18), (-26, -34)], [(0, 2), (4, -20), (-4, -46)], [(0, 2), (14, -16), (22, -38)], [(1, 6), (16, -6), (38, -16)], [(0, 4), (-8, -20), (-15, -44)], [(0, 6), (16, -12), (34, -30)], [(0, 10), (-14, 2), (-34, 8)]):
        out += tube(pts, [5, 3, 1.300], brown, .45)[0]
        out += twig([pts[1], ((pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2), pts[2]], V, K, stem=brown, step=4.500, long=10, broad=3.200, nut=1.700)
    return out


T["141902"] = lambda: arms("Q gy", R, 3, "ASSENTIS", (natural_olive(), 50, 50, 94), *pair(circle(0, 0, 13, G) + f'<circle r="13" fill="none" stroke="{K}" stroke-width=".8"/>' + circle(0, 0, 4, R) + f'<circle r="4" fill="none" stroke="{K}" stroke-width=".6"/>', 24, 70, 27), folds="looped")
T["141904"] = lambda: arms("Q yr", R, 3, "CHANCELARIA", *pair(M(c.lion(G, G)), 22, 42, 52), (c.sword(S, S), 50, 45, 66), *(bar(y, 6, col, 2.400, 3) for y, col in ((82, S), (88, B), (94, S), (100, B), (106, S))))


def small_vane():
    """A black weathercock on an arrow, red comb. 18 wide, 24 high."""
    out = path("M-9 7L-5 5V6.500H5V5L9 7L5 9V7.500H-5V9z", K, K, .3) + path("M-.6 3V11H.6V3z", K, K, .3)
    out += path("M-5 -6L-7.500 -4.500L-5 -4C-5 1 -2 3 1 3C5 3 6 0 5.500 -3C8 -3 9 -6 8 -9C6 -9 4 -7 3 -4C1 -2 -1 -3 -2 -8C-3 -9.500 -5 -9 -5 -6z", K, K, .3)
    return out + path("M-5 -8.500C-6 -11 -4 -12 -3.500 -10.500C-3 -12 -1.500 -11 -2 -8.500z", R, R, .2) + path("M-5.300 -4C-6 -2 -4.500 -2 -4.700 -4z", R, R, .3)


T["141909"] = lambda: arms("Q wr", V, 3, "PEDRÓGÃO - TORRES NOVAS", rect(-2, 13, 104, 23, G, .7), (small_shield_of_malta(), 50, 24.500, 15), *pair(small_vane(), 24, 24.500, 20), (cart_wheel(S, V), 50, 61, 40), rect(-2, 87, 104, 17, G, .7), (c.lis(B), 50, 95.500, 14), scroll=GOLD)


def linchpin():
    """A gold pin of an ox yoke with two ears of iron. 14 wide, 38 high."""
    return path("M-1.500 -14L0 -19L1.500 -14V19H-1.500z", G, width=.55) + path("".join(f"M{s * 1.5} {y}C{s * 7} {y} {s * 7} {y - 5} {s * 5} {y - 9}C{s * 8} {y - 6} {s * 9} {y + 3} {s * 1.5} {y + 3}z" for s in (-1, 1) for y in (-2, 7)), G, width=.5)


def wavy_saltire_thin():
    """Two thin wavy blue bands, crossed."""
    return "".join(wavy_band([B], 6, 1.200, 9, a, (50, 50)) for a in (45, -45))


T["141910"] = lambda: arms("Q wb", S, 4, "VILA DE RIACHOS", wavy_saltire_thin(), (red_cross_with_acorns(), 50, 21, 34), *pair(linchpin(), 18, 51, 38), (three_olives_tied(), 50, 91, None, 46))


def green_cord_keys():
    """Two gold keys, crossed, tied with a green cord. 44 wide, 40 high."""
    return crossed_keys(G, G, V, 42) + path("M0 4C-12 -2 -16 10 -6 9C2 8 -2 0 0 4C2 0 -2 8 6 9C16 10 12 -2 0 4", line=V, width=1.200)


def black_cloud():
    """A black point with a cloudy edge that rises from the foot."""
    return path("M22 124C22 114 24 107 30 102H70C76 107 78 114 78 124z", K, K, .2) + "".join(turned(rect(-1.500, -6, 3, 8, K, .1) + circle(-2, -7, 2.300, K) + circle(2, -7, 2.300, K), a, x, y) for x, y, a in ((26, 107, -48), (34, 101, -20), (42, 100, -5), (50, 99, 0), (58, 100, 5), (66, 101, 20), (74, 107, 48)))


T["141921"] = lambda: arms("Q yb", R, 4, "UNIÃO DAS FREGUESIAS DE TORRES NOVAS\n=(SÃO PEDRO), LAPAS E RIBEIRA BRANCA", (green_cord_keys(), 50, 21, None, 40), masonry(Polygon([(x, 43 + (x - 50) ** 2 / 170) for x in range(-2, 103, 4)] + [(102, 92), (-2, 92)]), [arch(50, 73, 12, 100), arch(14, 76, 9, 100), arch(86, 76, 9, 100)], 6, 12, fill=G, top=43), arch_ring(50, 73, 12, 3, G), arch_ring(14, 76, 9, 3, G), arch_ring(86, 76, 9, 3, G), tide(78, [S, B, S, B, S], 2.200, 3), rect(-2, 113, 104, 12, B, .1), black_cloud(), scroll=S)


def pelican_on_nest():
    """A gold pelican that feeds its young on a nest. 50 wide, 52 high."""
    return recoloured(figures.pelican(), S, G)


def shell_with_cross():
    """A gold shell, on it a green crescent under the red cross of Saint James. 40 wide, 44 high."""
    out = c.shell(G)
    return out + path("M-5 6C-5 14 5 14 5 6C4 10 -4 10 -5 6z", V, width=.4) + path("M-.6 7V-1.500H-3C-4 0 -5.500 -.5 -5 -2C-5.500 -3.500 -4 -4 -3 -2.700H-.6V-5C-2 -6 -1.500 -8 0 -9C1.500 -8 2 -6 .6 -5V-2.700H3C4 -4 5.500 -3.500 5 -2C5.500 -.5 4 0 3 -1.500H.6V7L0 10z", R, width=.35)


T["141920"] = lambda: arms("Q yg", R, 4, "UNIÃO DAS FREGUESIAS DE TORRES NOVAS\n=SANTA MARIA, SALVADOR E SANTIAGO", (pelican_on_nest(), 26, 31, 44), (gold_eagle_with_two_heads(), 75, 31, 44), (shell_with_cross(), 50, 85, 40), scroll=S)


def wavy_v():
    """A wavy white chevron upside down with two blue lines, from the upper corners to the foot."""
    from shapely.geometry import LineString
    pts = []
    for i in range(41):
        t = i / 40
        x, y, w = -2 + 52 * t, -8 + 112 * t, 2 * sin_(t * 360 * 3) * (1 - t ** 6)
        pts.append((x + .907 * w, y - .421 * w))
    line = LineString(pts + [(100 - x, y) for x, y in pts[-2::-1]])
    ring = lambda q: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in list(q.simplify(.12).exterior.coords)[:-1]) + "z"
    out = path(ring(line.buffer(12, join_style=2, cap_style=2)), S, width=.7)
    return out + "".join(path(ring(line.parallel_offset(o, "left", join_style=2).buffer(1.900, join_style=2, cap_style=2)), B, width=.4) for o in (4.800, -4.800))


T["141916"] = lambda: arms("Q wb", R, 3, "ZIBREIRA", wavy_v(), (circle(0, 0, 14, S) + "".join(path(f"M-14 {y}C-9 {y - 4} -5 {y - 4} 0 {y}S9 {y + 4} 14 {y}V{y + 4.500}C9 {y + 8.500} 5 {y + 8.500} 0 {y + 4.500}S-9 {y + .5} -14 {y + 4.500}z", B, width=.4) for y in (-6.500, 2)) + f'<path d="M-15.500 -15.500H15.500V15.500H-15.500zM-14 0A14 14 0 0 0 14 0A14 14 0 0 0 -14 0z" fill="{R}" fill-rule="evenodd"/><circle r="14" fill="none" stroke="{K}" stroke-width=".7"/>', 50, 21, 31), folds="looped")


# Vila Nova da Barquinha
def broad_tower():
    """A white tower that widens at its foot, red door and windows. 44 wide, 78 high."""
    body = Polygon([(-15, -30), (15, -30), (16, 12), (22, 39), (-22, 39), (-16, 12)])
    door, win = Polygon([(-7.500, 39), (-7, 28), (0, 18), (7, 28), (7.500, 39)]), [square(x - 2, -15, x + 2, -6) for x in (-7, 7)]
    out = path("M-22 39L-16 12L-15 -30H15L16 12L22 39z", S, width=.75) + "".join(rect(x, -39, 5.400, 10, S, .65) for x in (-17, -7.700, 2.300, 11.600)) + path("M-17 -30H17V-27H-17z", S, width=.6)
    rows = "".join(f"M{-15.500 - max(0, y - 12) * .22:.1f} {y}H{15.500 + max(0, y - 12) * .22:.1f}" for y in range(-20, 39, 7)) + "".join(f"M{x + (i % 2) * 4} {-27 + i * 7}v7" for i in range(9) for x in range(-12, 13, 8))
    return out + path(rows, width=.45) + path("M-7.500 39L-7 28C-5 22 -2 20 0 18C2 20 5 22 7 28L7.500 39z", R, width=.65) + "".join(rect(x - 2, -15, 4, 9, R, .55) for x in (-7, 7))


def winged_hand_with_sword():
    """A gold wing that ends in a hand; it holds a white sword upright. 26 wide, 56 high. The hand is at the right."""
    wing = "".join(turned(path(f"M-1.500 0C-3 {-l * .4:.1f} -3 {-l * .8:.1f} 1 {-l}C1.500 {-l * .7:.1f} .5 {-l * .4:.1f} 1.500 0z", G, width=.5), a, x, y) for a, l, x, y in ((-50, 20, -6, 20), (-42, 25, -6, 18), (-34, 30, -5, 17), (-27, 34, -4, 16), (-20, 37, -3, 15), (-13, 38, -2, 14), (-6, 36, -1, 13), (0, 32, 0, 12)))
    out = wing + piece(G, [(-9, 14), (-5, 8), (3, 9)], [(3, 9), (6, 14), (4, 18)], [(4, 18), (0, 26), (-8, 28)], [(-8, 28), (-12, 22), (-9, 14)], width=.6) + strokes([(-6, 14), (-2, 13), (1, 15)], [(-7, 19), (-3, 18), (0, 20)], [(-7, 24), (-4, 23), (-2, 24)], width=.45)
    sword = path("M7.800 14V-22L9 -26L10.200 -22V14zM5 14H13V16H5zM8 16H10V23H8z", S, width=.5)
    return out + sword + path("M3 17C7 15 11 17 12 19C12 22 7 23 3 22z", SKIN, width=.5)


T["142001"] = lambda: arms("w", V, 3, "ATALAIA - VILA NOVA DA BARQUINHA", (broad_tower(), 50, 46, 70), (winged_hand_with_sword(), 14, 45, 48), (M(winged_hand_with_sword()), 86, 45, 48), bar(96, 10.500, S, 2.600, 4), bar(96, 6, B, 2.600, 4))


def rock_of_almourol():
    """A gold rock with green marks. 72 wide, 22 high."""
    out = path("M-35 12C-36 4 -30 0 -26 -5C-20 -9 -10 -8 -4 -9C6 -10 18 -9 24 -6C30 -2 36 4 35 12z", G, width=.65)
    return out + path("M-28 2L-24 -1L-21 2M-18 -3L-13 -6L-10 -2M-22 7L-17 4L-14 8M-8 3L-3 0L0 4M3 -4L8 -6L11 -2M6 6L11 3L14 7M17 -2L22 -3L24 1M20 7L25 4L29 8M-6 8L-2 7M15 1L18 1", line=V, width=1.100)


T["142002"] = lambda: arms("y", B, 4, "PRAIA DO RIBATEJO", (castle(S, V), 50, 52, None, 54), (round_templar_cross(), 50, 49, 12), (rock_of_almourol(), 50, 82, None, 68), tide(88, [S, B, S], 2.600, 3))


def winged_white_hand():
    """A hand with a white wing; it holds a gold rose on its stalk. 60 wide, 84 high."""
    out = "".join(turned(path(f"M-2 0C-1 {-l * .4:.1f} 0 {-l * .8:.1f} -4 {-l}C3 {-l * .85:.1f} 4 {-l * .45:.1f} 2 0z", S, width=.55), a, 6, 20) for a, l in ((108, 22), (99, 26), (90, 31), (81, 36), (72, 41), (63, 46), (54, 51), (45, 55), (36, 58), (27, 60)))
    out += piece(S, [(-12, 12), (-6, 0), (6, 0)], [(6, 0), (16, 4), (20, 14)], [(20, 14), (22, 24), (12, 30)], [(12, 30), (2, 36), (-8, 28)], [(-8, 28), (-14, 22), (-12, 12)], width=.65)
    out += "".join(path(f"M{x} {y}C{x + 1} {y + 5} {x + 6} {y + 5} {x + 7} {y}", width=.5) for x, y in ((-4, 6), (4, 6), (-6, 12), (2, 12), (10, 11), (-3, 18), (5, 18), (12, 18), (0, 24), (8, 24)))
    stalk = path("M-19 12L-21 -10", line=K, width=2.200) + path("M-19 12L-21 -10", line=G, width=1.400) + d.leaf(-20, -4, -30, 10, 5, G, .5) + d.leaf(-20, -4, 215, 10, 5, G, .5)
    hand = piece(SKIN, [(-11, 14), (-15, 6), (-19, 1)], [(-19, 1), (-23, 3), (-22, 9)], [(-22, 9), (-20, 15), (-17, 20)], [(-17, 20), (-14, 25), (-9, 26)], [(-9, 26), (-11, 20), (-11, 14)], width=.55)
    return out + stalk + hand + path("M-22 6H-17M-21 9.500H-16M-20 13H-15", width=.5) + group(c.rose(G, B, G), -21.500, -17, .62)


T["142003"] = lambda: arms("Q ry", S, 4, "TANCOS", path("M50 0L100 37L84 88H16L0 37z", R, width=.75), (winged_white_hand(), 52, 45, 74), tide(83, [B, S, B], 2.400, 3), rect(-2, 113, 104, 12, B, .1), (red_fish(), 50, 98, None, 30))


def signal_rocket():
    """A white rocket on its stick with a gold case, black cord. 10 wide, 58 high."""
    return path("M-3 -14V-29L-.7 -29V29H-3z", S, width=.5) + path("M-.7 -22C2 -25 6 -25 6 -22V-12C6 -8 1 -5 -.7 -3z", G, width=.6) + path("M-3 -20H6M-3 -13H5.500M-3 -7H2", line=K, width=1.200)


def sabre_down():
    """A gold sword with a bow at its grip, point down. 14 wide, 48 high."""
    return path("M-1.800 -9H1.800V20L0 25L-1.800 20z", G, width=.55) + path("M0 -8V18", width=.5) + path("M-7 -11.500C-3 -10 3 -10 7 -11.500V-9C3 -7.500 -3 -7.500 -7 -9z", G, width=.5) + path("M-1.500 -11V-19H1.500V-11z", G, width=.5) + circle(0, -21, 2.300, G) + path("M2 -21C6 -20 7 -15 5 -11", line=G, width=1.100) + f'<circle cy="-21" r="2.300" fill="none" stroke="{K}" stroke-width=".5"/>'


T["142006"] = lambda: arms("Q wb", B, 4, "FREGUESIA DE VILA NOVA DA BARQUINHA", (river_boat(G, S, R), 50, 47, 76), (sabre_down(), 16, 30, 46), (signal_rocket(), 86, 32, 50), tide(80, [S, B, S, B, S, B], 2.200, 4), scroll=S)


# Ourém
def three_olive_sprays():
    """Three green olive twigs that part from one foot, black fruit. 48 wide, 66 high."""
    side = twig([(1, 20), (10, 8), (20, -20)], V, K, step=6, long=11, broad=2.600, nut=1.500)
    return tube([(0, 33), (0, 24), (0, 14)], [2.500, 2.300, 2], V, .4)[0] + M(side) + side + twig([(0, 18), (0, 0), (0, -28)], V, K, step=6, long=11, broad=2.600, nut=1.500)


def three_red_cobs():
    """Three red cobs with green leaves on long stalks, tied blue. 42 wide, 50 high."""
    one = path("M0 27V-4", line=V, width=1.500) + group(recoloured(cob(G), G, R), 0, -10, .85)
    return turned(one, -26, -4, 0) + turned(one, 26, 4, 0) + group(one, 0, -4) + path("M-3 14C-10 9 -13 17 -3 17zM3 14C10 9 13 17 3 17zM-3 13H3V18H-3zM-2 18L-6 26L-3 26L0 18zM2 18L6 26L3 26L0 18z", B, width=.45)


T["142101"] = lambda: arms("b", G, 3, "ALBURITEL", (c.bunch(P), 50, 25, 40), (three_olive_sprays(), 26, 74, 58), (three_red_cobs(), 75, 74, 56), folds="looped")


def lis_cross_open():
    """A white cross whose arms end in lilies, open in the middle. 40 wide."""
    return c.cross_fleury(S, 13, 2.600, inner=R)


def banner_of_atouguia():
    """A square red banner with the white lily cross on a black staff, tied to it. 48 wide, 60 high."""
    out = path("M-22 -27H-20.500V31H-22z", K, K, .4) + path("M-21.300 -31L-23 -27H-19.600z", S, width=.4) + rect(-19, -23, 42, 42, R, .75) + "".join(rect(-23, y, 5, 3, R, .5) for y in (-21, -12.500, -4, 4.500, 13))
    return out + group(lis_cross_open(), 2, -2, 1.050)


def crossed_madonna_lilies():
    """Two long green lily stalks in white flower, crossed low. 80 wide, 18 high."""
    one = path("M-28 7C-6 6 14 0 33 -5", line=V, width=1.600) + "".join(d.leaf(x, y, a, 9, 2.600, V, .4) for x, y, a in ((-18, 6, -35), (-10, 5, 25), (-2, 3, -45), (6, 1, 15), (14, 0, -50), (22, -2, 10)))
    return M(one + "".join(turned(bloom_small(), a, 34, -5) for a in (30, 75, 120))) + one + "".join(turned(bloom_small(), a, 34, -5) for a in (30, 75, 120))


def bloom_small():
    """A small white lily flower that opens upwards. 9 wide, 10 high."""
    return piece(S, [(0, 0), (-3.500, -4), (-4.500, -9)], [(-4.500, -9), (-1.500, -7.500), (0, -10.500)], [(0, -10.500), (1.500, -7.500), (4.500, -9)], [(4.500, -9), (3.500, -4), (0, 0)], width=.45)


T["142102"] = lambda: arms("r", G, 3, "ATOUGUIA - OURÉM", (crossed_madonna_lilies(), 50, 15, None, 84), (banner_of_atouguia(), 49, 53, 58), (twig([(-36, -12), (-16, 6), (12, 8), (36, -8)], V, K, step=6, long=10, broad=3), 50, 98, None, 74))


def broad_knife_red():
    """A broad white knife with a red grip. 12 wide, 54 high."""
    return piece(S, [(-3, 12), (-6, -8), (-1, -27)], [(-1, -27), (5, -12), (3, 12)], width=.6) + path("M-2.500 12H2.500L2 26H-2z", R, width=.55) + path("M-4 11H4V13.500H-4z", R, width=.5)


T["142104"] = lambda: arms("Q wr", B, 4, "CAXARIAS - OURÉM", two_row_bend_red_white(), (recoloured(palm(G, 60), G, G), 83, 31, 56), (broad_knife_red(), 83, 30, 46), bar(97, 5, S, 2.400, 4), bar(106, 5, S, 2.400, 4))
T["142105"] = lambda: arms("g", S, 3, "ESPITE - OURÉM", *pair(c.bunch(P), 18, 19, 30), circle(50, 45, 23, R) + f'<circle cx="50" cy="45" r="23" fill="none" stroke="{K}" stroke-width=".75"/>', (lamb_with_banner(), 50, 45, None, 30), path("M31 81C29 108 71 108 69 81C65 97 35 97 31 81z", V, width=.7), circle(50, 82, 8.500, K))


def lady_of_fatima():
    """Our Lady of Fátima all in white, hands joined, a gold ring behind her head. 34 wide, 100 high."""
    out = f'<circle cy="-41" r="12.500" fill="none" stroke="{K}" stroke-width="2.600"/><circle cy="-41" r="12.500" fill="none" stroke="{G}" stroke-width="1.700"/>'
    out += path("M-5 48L-7 51H-1L0 48L1 51H7L5 48z", SKIN, width=.5) + piece(S, [(0, -48), (-8, -47), (-7, -36)], [(-7, -36), (-13, -26), (-14, -6)], [(-14, -6), (-16, 20), (-17, 47)], [(-17, 47), (0, 51), (17, 47)], [(17, 47), (16, 20), (14, -6)], [(14, -6), (13, -26), (7, -36)], [(7, -36), (8, -47), (0, -48)], width=.75)
    out += path("M-4.500 -40C-4.500 -46 4.500 -46 4.500 -40C4.500 -35 2 -32 0 -32C-2 -32 -4.500 -35 -4.500 -40z", SKIN, width=.55) + strokes([(-2.500, -40), (-1.200, -40.500)], [(2.500, -40), (1.200, -40.500)], [(-1, -35.500), (1, -35.500)], width=.5) + path("M-2 -12C-2.500 -18 -1 -24 0 -26C1 -24 2.500 -18 2 -12z", SKIN, width=.5) + path("M0 -24V-13", width=.4)
    return out + strokes([(-6, -34), (-9, -10), (-10, 46)], [(6, -34), (9, -10), (10, 46)], [(-12, -14), (-6, -9), (-2, -13)], [(12, -14), (6, -9), (2, -13)], [(-4, -8), (-4, 20), (-5, 48)], [(3, -8), (4, 20), (4, 48)], width=.6)


def golden_rose():
    """The golden rose of the popes on its stem with leaves. 26 wide, 54 high."""
    out = path("M0 -10C3 4 3 14 0 27", line=K, width=2.400) + path("M0 -10C3 4 3 14 0 27", line=G, width=1.600) + "".join(d.leaf(x, y, a, 10, 5, G, .5) for x, y, a in ((2, 4, -30), (2, 8, 200), (2, 14, -20), (1, 19, 195)))
    out += circle(0, -18, 9, G) + f'<circle cy="-18" r="9" fill="none" stroke="{K}" stroke-width=".65"/>'
    return out + "".join(path(f"M{r * cos_(a):.1f} {-18 + r * sin_(a):.1f}A{r * .7:.1f} {r * .7:.1f} 0 0 1 {r * cos_(a + s):.1f} {-18 + r * sin_(a + s):.1f}", width=.5) for r, s, k in ((8.500, 60, 0), (5.600, 72, 30), (2.900, 90, 10)) for a in range(k, 360 + k, s))


T["142106"] = lambda: arms("Q by", B, 4, "FÁTIMA", (golden_rose(), 18, 54, 48), (lady_of_fatima(), 50, 54, 92), (gold_holm_twig(), 82, 52, 46))


def shield_of_braganza():
    """White, a red saltire with five small shields of the quinas. 36 wide, 40 high."""
    out = path("M-18 -20H18V2C18 13 9 18 0 20C-9 18 -18 13 -18 2z", S, width=.75) + path("M-18 -20H-12L0 -7L12 -20H18V-14L5.500 -1L15.500 11C14 14 12 15.500 10 17L0 5L-10 17C-12 15.500 -14 14 -15.500 11L-5.500 -1L-18 -14z", R, width=.5)
    q = path("M-2.800 -3H2.800V.5C2.800 2.500 1.500 3.500 0 4C-1.500 3.500 -2.800 2.500 -2.800 .5z", B, width=.45) + "".join(circle(x, y, .6, S) for x, y in ((-1.400, -1.700), (1.400, -1.700), (0, 0), (-1.200, 1.500), (1.200, 1.500)))
    return out + "".join(group(q, x, y) for x, y in ((0, -1.500), (-12, -14), (12, -14), (-10, 10), (10, 10)))


T["142111"] = lambda: arms("b", G, 3, "NOSSA SENHORA DAS MISERICÓRDIAS", (c.crescent(K), 15, 26, 16), (shield_of_braganza(), 50, 27, 42), (path(star_of_six(K, 9), K, K, .3), 86, 26, 17), (castle(B, G), 50, 78, None, 52))


def cork_twig_three():
    """A green twig with four lobed leaves and one great acorn. 32 wide, 36 high."""
    return acorn_on_leaves().replace(f'fill="{G}"', f'fill="{V}"')


T["142115"] = lambda: arms("g", S, 3, "NOSSA SENHORA DA PIEDADE - OURÉM", (c.lis(B), 50, 20, 32), path("M35 40H65V60C65 70 58 74 50 77C42 74 35 70 35 60z", R, width=.75), (lis_cross_open(), 50, 57, 27), *pair(cork_twig_three(), 27, 88, 34))


T["142113"] = lambda: arms("b", P, 3, "SEIÇA - OURÉM", lozenges_of_seica(), (crown_of_seica(), 50, 45, None, 60), tide(94, [S, B, S], 2.600, 3), folds="looped")


def lozenges_of_seica():
    """White lozenges in rows on the purple field."""
    w, h = 8.340, 13.500
    return "".join(path(f"M{i * 2 * w:.1f} {(2 * j - 1) * h:.1f}L{(2 * i + 1) * w:.1f} {2 * j * h:.1f}L{i * 2 * w:.1f} {(2 * j + 1) * h:.1f}L{(2 * i - 1) * w:.1f} {2 * j * h:.1f}z", S, width=.5) for i in range(7) for j in range(6))


def crown_of_seica():
    """A gold crown with three arches seen open, green stones, a small dove on top. 60 wide, 52 high."""
    out = "".join(path("M-22 18C-36 0 -22 -18 0 -14C22 -18 36 0 22 18M0 -14V18", line=q, width=w) for q, w in ((K, 4.200), (G, 3)))
    out += path("M-21 18L-26 8C-21 7 -19 10 -17 13C-15 9 -9 9 -8 14C-7 9 -3 8 0 2C3 8 7 9 8 14C9 9 15 9 17 13C19 10 21 7 26 8L21 18z", G, width=.6) + path("M-22 18C-10 14 10 14 22 18V25C10 21 -10 21 -22 25z", G, width=.65)
    return out + "".join(f'<ellipse cx="{x}" cy="{19 + x * x / 130:.1f}" rx="2.300" ry="1.600" fill="{V}" stroke="{K}" stroke-width=".4"/>' for x in (-15, -5, 5, 15)) + circle(0, -16, 3, G) + f'<circle cy="-16" r="3" fill="none" stroke="{K}" stroke-width=".5"/>' + group(c.dove(G, G), 0, -23, .4)


def dolmen_of_urqueira():
    """A gold dolmen: a thick slab on two leaning stones. 48 wide, 40 high."""
    out = path("M-20 18C-21 10 -18 2 -17 -6H-5C-6 4 -9 12 -9 18C-12 20 -17 20 -20 18zM8 18C8 10 6 2 5 -6H16C18 2 21 10 20 18C17 20 11 20 8 18z", G, width=.7)
    return out + path("M-23 -7C-26 -12 -22 -15 -16 -15C-10 -19 6 -19 14 -16C21 -16 26 -12 23 -7C16 -3 8 -5 0 -5C-8 -5 -16 -3 -23 -7z", G, width=.75) + strokes([(-15, 0), (-14, 6), (-16, 12)], [(12, 0), (13, 8), (12, 14)], [(-14, -10), (-4, -11), (4, -10)], [(8, -12), (14, -11), (18, -9)], width=.6)


T["142114"] = lambda: arms("w", R, 3, "URQUEIRA", *pair(pine_with_roots(V, S), 15, 34, 38), (dolmen_of_urqueira(), 50, 51, None, 40), *(bar(y, 6, col, 2.200, 4) for y, col in ((86, S), (92, B), (98, S), (104, B), (110, S))))
