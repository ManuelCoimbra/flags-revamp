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
