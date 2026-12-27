"""The towns of Portugal's former colonies, with the arms that they had until 1975.

Written like portugal.py. The codes have the letters of the country as it is now, and four letters of the name on the
arms: ISO 3166-2 has no code of four letters, so that none of these can be taken for a province. The arms are of their
time, and so are the names; overseas.json also tells what each place is called today, and which text describes its arms.
Where that text and the published picture differ, these follow the text.
"""
import json
import math

import draw_towns as d
import figures as fig
from draw_flags import circle, f, group, path, rect
from draw_towns import Arms, quina, quinas, santiago
from portugal import B, G, K, M, P, R, S, V, arms, bow, cloth, lay, pair, robed, waves
from tropics import *

T = {}
FOUR = ((20, 22), (80, 22), (20, 78), (80, 78))
five = lambda k=1: group(quina(few=True), 0, 0, k)


def seme(charge, high, rows, wide=100, skip=()):
    """Charges in rows over the whole field, those of the next row between them. rows: their middles."""
    out = []
    for j, y in enumerate(rows):
        for x in ((0, 36, 64, 100) if j % 2 == 0 else (18, 50, 82)):
            if (j, x) not in skip:
                out.append((charge, x, y, high))
    return out


def fess(y0, y1, fill, width=.6):
    return path(f"M-2 {y0}H102V{y1}H-2z", fill, width=width)


def pale(x0, x1, fill):
    return path(f"M{x0} -2H{x1}V124H{x0}z", fill, width=.6)


# ---------------------------------------------------------------- Angola

T["AO-TRJA"] = lambda: arms("Q yr", V, 3, "31 DE JANEIRO", "".join(path(f"M{x} {y - 20}L{x + 12} {y}L{x} {y + 20}L{x - 12} {y}z", G, width=.4) + path(f"M{x} {y - 16.800}L{x + 10} {y}L{x} {y + 16.800}L{x - 10} {y}z", R, width=.4) for y in (20, 60, 100) for x in (12.500, 37.500, 62.500, 87.500)))
T["AO-GABE"] = lambda: arms("G wy", V, 5, "CIDADE DA GABELA", path("M-2 72L50 28L102 72V100L50 56L-2 100z", G, width=.7), (coffee_flower(turn=-12), 23, 21, 35), (coffee_flower(turn=-12), 78, 21, 35), (coffee_flower(turn=-12), 50, 88, 37))
T["AO-AMBZ"] = lambda: arms("Q kr", S, 4, "VILA DE AMBRIZ", *[(salt_cellar(), x, 18, 28) for x in (21, 79)], (tower(R, K, levels=1, w=30, tall=48), 50, 17, 28), waves(93, 8, [V, S, V, S], 2.500, 2), (tint(M(threemaster(K, R, K, G)), silver=R), 50, 65, 60, 84))
T["AO-AMBT"] = lambda: arms("Q wk", V, 4, "VILA DE AMBRIZETE", path("M50 0L99 61L50 122L1 61z", G, width=.7), (d_quina(), 50, 23, 25), (guineafowl(), 49, 56, 56), (tint(anchor(), gold=B), 50, 100, 33))
T["AO-NCAI"] = lambda: arms("Q yw", R, 3, "BATALHA DE AMBUÍLA - 29 DE OUTUBRO DE 1665", (old_sword(), 50, 60, 108), scroll=R)
T["AO-BEMB"] = lambda: arms("Q kg", S, 4, "VILA DE BEMBE", chief(K, 32), *[(coffee_flower(turn=-12), x, 17, 29) for x in (18, 50, 82)], *[path(f"M{x} {y - 24}L{x + 14} {y}L{x} {y + 24}L{x - 14} {y}z", V, width=.6) for x, y in ((26, 62), (74, 62), (50, 91))])
T["AO-BENG"] = lambda: arms("G rw", G, 5, "CIDADE DE S. FILIPE DE BENGUELA", chief(B, 32), (fort(), 50, 16.500, 27, 84), (elephant(), 50, 65, 58, 74), fess(93, 105, V))
T["AO-RWIL"] = lambda: arms("G ry", R, 5, "CIDADE DE ROBERT WILLIAMS", (coronet_plain(), 50, 22, 24), (maize(), 50, 72, 66), border=(S, [(turned(five(), 45 if i == 5 else -45 if i == 6 else 0), x, y, 17 if i < 5 or i > 6 else 19) for i, (x, y) in enumerate([(11, 11), (50, 11), (89, 11), (11, 53), (89, 53), (19, 93), (81, 93), (50, 110)])], 20, 24, 60))
T["AO-CABI"] = lambda: arms("Q rb", B, 5, "CIDADE DE CABINDA", saltire(P, 25, G), (turned(sceptre(), -41), 50, 57, 104), (turned(hand_of_justice(), 41), 50, 57, 104), *[(whelk(), x, y, 32) for x, y in ((50, 17), (12, 57), (88, 57), (50, 101))])
T["AO-CACU"] = lambda: arms("Q yb", S, 4, "VILA DE CACUACO", waves(33, 11, [V, S] * 5, 4, 2.500), chief(R, 28), (wheel(G), 50, 14, 24), *[(anchor(S), x, 14, 23) for x in (18, 82)], *[(old_dolphin(), x, y, 34) for x, y in ((24, 53), (76, 53), (50, 93))])
T["AO-DOND"] = lambda: arms("Q wg", K, 4, "VILA DO DONDO", path("M36 -2H64V36.500H102V63.500H64V124H36V63.500H-2V36.500H36z", G, width=.5), path("M39 -2H61V39.500H102V60.500H61V124H39V60.500H-2V39.500H39z", V, width=.6), *[(circle(0, 0, 10, S, .7, "#aeb3bd"), x, y, 19) for x, y in ((19, 19), (81, 19), (20, 80), (80, 80))])
T["AO-SALA"] = lambda: arms("Q wr", S, 5, "É PORTUGAL QUE REVIVE", rect(50, 0, 50, 58, R) + rect(0, 58, 50, 66, R) + path("M50 0V122M0 58H100", width=.8), (up_quinas(), 25, 29, 50), (up_quinas(), 73, 87, 46), (curly_tree(), 75, 29, 53), (curly_tree(), 28, 87, 50))
T["AO-CHIN"] = lambda: arms("Q wb", G, 4, "VILA DO CHINGUAR", path("M-2 124C10 84 34 77 50 77C66 77 90 84 102 124z", V, width=.8), (robed(S, B, B, nimbus=None, hands="together"), 50, 41, 60), *[(star(5, R), 50 + 14 * math.cos(math.radians(a)), 19 - 12 * math.sin(math.radians(a)), 5.500) for a in (-15, 20, 55, 90, 125, 160, 195)])
T["AO-CUBA"] = lambda: arms("G ry", V, 5, "CIDADE DE CUBAL", *[(sisal(), x, 23, 26) for x in (20, 50, 80)], (ox(S), 50, 72, 54, 88))
T["AO-CUIM"] = lambda: arms("X wk", R, 3, "POVOAÇÃO DE CUIMBA", (bend(S, 26), 50, 61, None, 160), *[(turned(spearhead(), -45), x, y, 27) for x, y in ((18, 23), (48, 54), (78, 85))], (assegai(), 78, 33, 56), (assegai(), 22, 84, 56))
T["AO-DAMB"] = lambda: arms("Q wk", G, 4, "VILA DE DAMBA", path("M2 0H98L50 118z", V, width=.7), (turned(M(bush_axe()), 27), 58, 45, 80), (turned(bush_axe(), -27), 42, 45, 80))
T["AO-CAXI"] = lambda: arms("Q yg", S, 4, "VILA DE CAXITO", pale(33, 67, R), *[(dendem(), 50, y, 33) for y in (20, 60, 100)], *[(cane(), x, 53, 90) for x in (17, 82)])
T["AO-QUIT"] = lambda: arms("Q kg", S, 3, "POVOAÇÃO DE QUITEXE", *pair(M(ox(K, B, buffalo=True)), 24, 16, 29, 45), (coffee_branch(), 50, 71, 90))
T["AO-QUIB"] = lambda: arms("Q gk", G, 4, "VILA DE QUIBAXE", (coffee_tree(), 50, 60, 114, 96))
T["AO-MMAC"] = lambda: arms("G kw", G, 5, "CIDADE DE MARIANO MACHADO", (ox_face(), 50, 58, 96, 94))
T["AO-GMAC"] = lambda: arms("G by", S, 5, "CIDADE GENERAL MACHADO", (lion(R, R), 50, 57, 112, 94))
T["AO-NLIS"] = lambda: arms("G kw", R, 5, "CIDADE DE NOVA LISBOA", *[(maize(), x, y, 25) for y, xs in ((38, (6, 37, 63, 94)), (59, (22, 78)), (87, (7, 93)), (112, (24, 50, 76))) for x in xs], chief(G, 27), waves(21, 2.400, [V, S, V, S, V], .7, 7, .25), path("M0 32.800H100", width=.8), (solid(fig.ship()), 50, 12, 24), (castle(S, R, foot=True), 50, 73, 60, 56))
T["AO-CATE"] = lambda: arms("Q yw", R, 4, "VILA DE CATETE", *[path(ripple(y, 4, 1.500) + ripple(y + 18, 4, 1.500, start=False, back=True) + "z", G, width=.6) + path(ripple(y + 3, 4, 1.500) + ripple(y + 15, 4, 1.500, start=False, back=True) + "z", B, width=.45) for y in (9, 92)], (cotton(), 50, 58, 58))
T["AO-JAMB"] = lambda: arms("Q wr", R, 4, "VILA DA JAMBA", (elephant_head(), 50, 54, 88), border=(S, [(maize(V, V), 11, 14, 25), (pick_and_shovel(), 50, 11, 18), (maize(V, V), 89, 14, 25), (pick_and_shovel(), 10.500, 60, 18), (pick_and_shovel(), 89.500, 60, 18), (turned(maize(V, V), -38), 21, 97, 22), (turned(maize(V, V), 38), 79, 97, 22), (pick_and_shovel(), 50, 111, 17)], 20, 22, 60))
T["AO-LOBI"] = lambda: arms("w", S, 5, "CIDADE DO LOBITO", waves(11, 14, [V, S] * 4 + [V], 5, 2.500), border=(B, [(anchor(), 13, 12, 17), (anchor(), 87, 12, 17), (anchor(), 10, 57, 17), (anchor(), 90, 57, 17), (turned(anchor(), -30), 20, 94, 17), (turned(anchor(), 30), 80, 94, 17), (anchor(), 50, 108, 17), (anchor(), 50, 9.500, 14)], 19, 19, 62))
T["AO-LUAN"] = lambda: arms("G py", B, 5, "S. PAULO DA|ASSUNÇÃO|DE LUANDA", rect(50, 0, 50, 122, R) + path("M50 0V122", width=.8), (white_lady(), 26, 63, 98), *[(star(5, S), 26 + 14 * math.cos(math.radians(a)), 20 - 13.500 * math.sin(math.radians(a)), 4.600) for a in (-15, 20, 55, 90, 125, 160, 195)], (saint_paul(), 74, 58, 104), metal=G, collar=True, folds="turned")
T["AO-SABA"] = lambda: arms("G by", G, 5, "CIDADE DE SÁ DA BANDEIRA", *[path(shape, R, width=.7) for shape in ("M4 124C10 76 24 60 34 60C46 60 56 88 58 124z", "M42 124C46 88 56 60 68 60C80 60 90 78 96 124z", "M26 124C30 70 40 41 50 41C62 41 72 72 74 124z")], chief(B, 31), *[(sugar_white(), x, 17, 23) for x in (18, 50, 82)])
T["AO-SCRU"] = lambda: arms("X yk", R, 3, "POVOAÇÃO DE SANTA CRUZ", (group(templar(G), 0, 0), 50, 57, 100, 84), (templar(K, 3), 50, 57, 93, 77))
T["AO-MASS"] = lambda: arms("p", G, 4, "VILA DA VITÓRIA|DE|MASSANGANO", (turned(palm(V, 40), -22), 27, 31, 48), (robed(P, B, B, child=True, nimbus=G, trim=S), 52, 60, 106), collar=True)
T["AO-GFRE"] = lambda: arms("Q wk", V, 4, "VILA GENERAL FREIRE", *[(rect(-14, -9, 28, 18, S, .8) + path("M-1.700 -7H1.700V-1.700H7V1.700H1.700V7H-1.700V1.700H-7V-1.700H-1.700z", K, width=.2), x, y, 19) for x in (28, 71) for y in (24, 54, 84)])
T["AO-NEGA"] = lambda: arms("G rk", V, 5, "CIDADE DE NEGAGE", pale(26, 76, G), (group(two_headed_eagle(), 0, 0, 1, 1.200), 51, 61, 84, 49))
T["AO-NOQU"] = lambda: arms("Q rw", S, 3, "VILA DE NOQUI", (M(bend(V, 30, True)), 50, 60, None, 170), (tied_spears(), 24, 30, 44), (up_quinas(), 72, 82, 46))
T["AO-NRED"] = lambda: arms("Q wg", S, 5, "NÃO PERDOAREI A FADIGA, DESPESA OU AFLIÇÃO", (palm_tree(high=92, thick=6), 50, 42, 78), *[(cannon(), x, 49, 46) for x in (17, 83)], waves(90, 9.500, [V, S, V, S], 3, 2))
T["AO-SPOM"] = lambda: arms("Q yw", V, 4, "VILA DE SANZA-POMBO", (rice(), 50, 60, 108, 90), *pair(M(pigeon(S)), 25, 62, 32))
T["AO-SONG"] = lambda: arms("Q gk", G, 4, "VILA DE SONGO", (palm_tree(foot=True, thick=12, high=92, roots=False, long=36, bush=.2), 50, 59, 104), *[(fat_arrow(), x, 50, 88) for x in (12, 87)])
T["AO-TOMB"] = lambda: arms("Q rw", B, 4, "VILA DE TOMBOCO", (coffee_tree(), 50, 44, 78), *[(spearhead(), x, y, 25) for x, y in ((19, 91), (81, 91), (50, 104))])
T["AO-CARM"] = lambda: arms("Q rb", B, 5, "CIDADE|DE|CARMONA", rect(50, 0, 50, 122, R), group(serpent_bend(), 0, 29, .5, .8), path("M50 0V122", width=.8), *[(lis(), x, y, 20) for x, y in ((37, 45), (14, 80))], *[(hatchet(), x, y, 21) for x, y in ((62, 43), (87, 43), (75, 66), (62, 89), (87, 84))], chief(G, 28), (coffee_across(), 50, 14, 24, 86), collar=True, folds="turned")
T["AO-VIAN"] = lambda: arms("Q rw", R, 4, "VILA DE VIANA", (baobab(), 50, 60, 108, 90), *[(cashew(), x, 76, 26) for x in (19, 82)])
T["AO-MZOM"] = lambda: arms("Q wy", B, 4, "VILA DE MAQUELA DO ZOMBO", saltire(S, 24), *[(cassava(), x, y, 35) for x, y in ((50, 20), (17, 58), (83, 58), (50, 96))])
T["AO-MUXI"] = lambda: arms("b", R, 4, "VILA DE NOSSA|| SENHORA DE MUXIMA", (castle_for_lady(), 50, 73, 66), (robed(S, B, S, crown=G, nimbus=None, trim=G), 50, 24, 56), collar=True)
T["AO-QUIM"] = lambda: arms("Q yw", R, 3, "POVOAÇÃO DE QUIMBELE", chief(B, 32), *pair(hippo(), 25, 17, 20), *[(catana(), x, 76, 78) for x in (28, 71)])
T["AO-MUCA"] = lambda: arms("X wk", B, 3, "POVOAÇÃO DE MUCABA", (church(), 50, 55, 100))
T["AO-SCOM"] = lambda: arms("G wr", B, 5, "CIDADE DE SANTA COMBA", (sunburst(), 50, 53, 100), (dove_up(), 50, 53, 78))
T["AO-SAZA"] = lambda: arms("r", B, 4, "VILA DE SANTO ANTÓNIO DO ZAIRE", (padrao(), 50, 58, 110), *pair(M(lion(G, R)), 25, 57, 66))
T["AO-SSAL"] = lambda: arms("y", R, 5, "CIDADE DE S. SALVADOR DO CONGO", *[(held_dagger(), x, y, 61) for x, y in ((17, 38), (50, 38), (83, 38), (33, 81), (67, 81))])
T["AO-SPOR"] = lambda: silva_porto()



# ---------------------------------------------------------------- Cape Verde

def silver_vessel(shade=S):
    return salt_cellar(shade, G)


def catherine():
    return wheel_of_knives(G)


def big_crook():
    """The head of a bishop's staff with small knobs around it. 14 wide, 24 high."""
    curl = "M0 14V0C-6 -2 -7 -10 0 -11C7 -11.500 8 -3 3 -2.500C0 -2.500 0 -6.500 2.500 -6.500"
    return "".join(circle(6.800 * math.cos(math.radians(a)) + .5, 6.800 * math.sin(math.radians(a)) - 5.500, 1.100, S, .35, K) for a in range(140, 400, 32)) + path(curl, line=K, width=3) + path(curl, line=S, width=2)


def with_cross(content=""):
    """A small shield with the cross of Christ, over four quarters. 34 wide, 42 high."""
    return path("M-17 -20H17V4A17 17 0 0 1 -17 4z", S, width=.8) + group(cross_of_christ(), 0, -1, 1.250)


def stones_and_mitre():
    """Five cut stones, and a bishop's staff and hat below them. In the last quarter."""
    return [(gem(), x, y, 14) for x, y in ((69, 62), (88, 62), (78, 73), (67, 84), (89, 84))] + [(mitre(S, S), 77, 100, 22), (big_crook(), 62, 104, 30)]


QUARTERS = path("M50 0V122M0 52H100", width=.8)

T["CV-SREI"] = lambda: arms("Q wr", S, 4, "VILA DE SAL-REI", rect(0, 0, 50, 52, R) + rect(50, 52, 50, 70, R) + QUARTERS, (silver_vessel(), 25, 26, 47), (silver_vessel(), 76, 79, 47), (barbel(), 76, 26, 46), (barbel(), 28, 80, 47))
T["CV-NSIN"] = lambda: arms("Q yr", G, 4, "VILA DE NOVA SINTRA", chief(R, 35), (keep_of_sintra(), 50, 17.500, 33), *[(crescent(S), x, 19, 17) for x in (17, 83)], *[(star(5, S), x, 12, 11) for x in (17, 83)], *[(pale_rose(), x, y, 29) for x, y in ((19, 53), (81, 53), (50, 102))], (sea_anchor(K, S), 50, 62, 47))
T["CV-SFIL"] = lambda: arms("G rw", S, 5, "CIDADE DE S. FILIPE", mountain_of_fire(), chief(V, 30), (coffee_across(G, K), 50, 15, 24, 88), *[(five(), x, 48, 25) for x in (17, 83)])
T["CV-MAIO"] = lambda: arms("Q yr", G, 4, "VILA DO MAIO", chief(B, 34), (sea_anchor(G, S), 50, 17, 31), *[(silver_vessel(), x, 17, 28) for x in (17, 83)], *[(turned(goat(), 24), x, y, 47) for x, y in ((21, 61), (79, 61), (50, 92))])
T["CV-POMB"] = lambda: arms("Q wg", V, 4, "VILA DAS POMBAS", *[(pigeons_fan(), x, y, 43) for x, y in ((28, 34), (75, 34), (53, 82))])
T["CV-PNOV"] = lambda: arms("Q ry", R, 4, "VILA DE PORTO NOVO", (ship_bell(), 50, 59, 106), *[(d.scallop(G), x, 22, 26) for x in (21, 79)])
T["CV-PRAI"] = lambda: arms("G wb", S, 5, "CIDADE DA PRAIA", rect(50, 0, 50, 52, V) + rect(0, 52, 50, 70, B) + rect(50, 52, 50, 70, P), waves(92, 7, [S, V, S, V, S], 2.500, 4), path("M-1 124V92C2 85 5 84 8 85C12 80 18 82 20 82C26 79 34 80 38 83C43 82 47 86 51 90V96L-1 98z", V, width=.6), path("M50 52V124H102V52z", P, width=.6), QUARTERS, (castle(S, R, brick=False, w=44), 24, 71, 27),
                             (up_quinas(), 24, 25, 48), *[(star(6, S), x, y, 11) for x, ys in ((63, (12, 25)), (75, (6, 18, 31, 44)), (87, (12, 25, 38))) for y in ys], (star(6, S), 63, 38, 11), *stones_and_mitre(), (with_cross(), 50, 56, 42), metal=G)
T["CV-VMAR"] = lambda: arms("Q wb", S, 4, "VILA MARIA PIA", rect(0, 0, 100, 51, B) + path("M0 51H100", width=.8), (bright_sun(), 50, 25, 43), path(ripple(74, 4.500, 1.500) + ripple(93, 4.500, 1.500, start=False, back=True) + "z", B, width=.6))
T["CV-SMAR"] = lambda: arms("Q wb", B, 4, "VILA DE SANTA MARIA", path("M-2 73L50 28L102 73V97L50 52L-2 97z", S, width=.9), *[(star(5, G), x, 20, 30) for x in (20, 79)], (salt_cellar(G, G), 50, 92, 60), border=(S, [(turned(tear(), a), x, y, 15) for x, y, a in ((9, 10, 0), (50, 10, 0), (91, 10, 0), (9, 55, 0), (91, 55, 0), (24, 101, -40), (76, 101, 40))], 18, 19, 64))
T["CV-ASSO"] = lambda: arms("Q wr", S, 4, "VILA DE ASSOMADA", rect(50, 0, 50, 52, V) + rect(0, 52, 50, 70, V) + rect(50, 52, 50, 70, P) + QUARTERS, (up_quinas(), 24, 25, 48), (catherine(), 77, 26, 45), (catherine(), 24, 81, 45), *stones_and_mitre(), (with_cross(), 50, 56, 42))
T["CV-RBRA"] = lambda: arms("Q yb", B, 4, "VILA DA RIBEIRA BRAVA", (bishop(), 50, 59, 112), *pair(dolphin(G), 18, 60, 52))
T["CV-MIND"] = lambda: arms("G gw", S, 5, "CIDADE DO MINDELO", rect(50, 0, 50, 122, V) + waves(76, 7.500, [S, V] * 4, 2, 6), rect(0, 0, 50, 122, S) + path("M50 0V122", width=.8), (cross_of_christ(), 25, 55, 45), (mindelo_ship(), 76, 41, 76, 47))
T["CV-TARR"] = lambda: arms("Q wg", S, 4, "VILA DO TARRAFAL", rect(50, 0, 50, 56, V) + rect(0, 56, 50, 66, V) + path("M50 0V122M0 56H100", width=.8), (long_cob(), 25, 29, 48), (long_cob(), 74, 84, 48), (ox_head(S), 75, 28, 46), (ox_head(S), 27, 83, 46))


def keep_of_sintra():
    """A gold tower with five small shields on it. 24 wide, 34 high."""
    out = path("M-11 17L-9 -2H9L11 17z", G, width=.6) + path("M-10.500 -2V-5" + teeth(-10.500, 10.500, -5, 5, 2.300) + "V-2z", G, width=.55) + path("M-5.500 -7L-5 -14H5L5.500 -7z", G, width=.55) + path("M-6.500 -14V-15.500" + teeth(-6.500, 6.500, -15.500, 4, 2) + "V-14z", G, width=.5)
    out += courses(-9.500, 9.500, -1, 17, G, 3, 5, 1, avoid=((-4, 4, 5, 18),)) + gate(0, 17, 6.500, 10.500, B) + slot(-6.300, 9, 2, 4, B) + slot(6.300, 9, 2, 4, B)
    return out + "".join(rect(x - 1, y - 1.100, 2, 2.200, B, .3) for x, y in ((0, -12.200), (-2.600, -10.300), (0, -9.500), (2.600, -10.300)))


def pale_rose():
    """Of silver, edged, veined and seeded with red. 30 wide."""
    out = "".join(turned(path("M-3.500 -3C-12 -6 -12 -14.500 -5.500 -15.500C-3 -15.700 -1.200 -14.800 0 -13.500C1.200 -14.800 3 -15.700 5.500 -15.500C12 -14.500 12 -6 3.500 -3z", R, width=.6) + path("M-2.500 -4C-9 -6.500 -9 -12.700 -5 -13.500C-2.800 -13.800 -1.200 -12.700 0 -11.500C1.200 -12.700 2.800 -13.800 5 -13.500C9 -12.700 9 -6.500 2.500 -4z", S, width=.4) + path("M0 -4.500V-9.500M-1.700 -4.500L-3.500 -9M1.700 -4.500L3.500 -9", line=R, width=.6), 72 * i) for i in range(5))
    return "".join(turned(path("M0 -10L1.500 -14L0 -16.500L-1.500 -14z", R, width=.4), 72 * i + 36) for i in range(5)) + out + circle(0, 0, 3.800, R, .5, BLACK) + "".join(circle(5.300 * math.cos(math.radians(36 * i)), 5.300 * math.sin(math.radians(36 * i)), .6, R) for i in range(10))


def bright_sun(fill=G):
    """A round sun with many thin rays like flames. 44 wide."""
    ray = path("M-1.500 -10C-2.800 -14 1.200 -16 -.8 -22C2.800 -17.500 0 -14 1.600 -10z", fill, width=.4)
    return "".join(turned(ray, 360 / 26 * i) for i in range(26)) + circle(0, 0, 10.500, fill, .6, BLACK)


def tear(fill=B):
    return path("M-.5 -8C1 -3 4 0 4 3.800A4 4.200 0 0 1 -4 3.800C-4 0 -.8 -2 -.5 -8z", fill, width=.5)


def mindelo_ship():
    """A caravel to the left: a high slanting sail and a lower one, a flag with the shields, a raven on its fore mast."""
    out = path("M-20 24V-24M6 26V-26", line=BLACK, width=1.300)
    out += path("M-22 23C-20 4 -8 -28 21 -44C16 -26 14 -4 18 19C6 24 -8 25 -22 23z", S, width=.6) + "".join(path(d_, line="#5a6070", width=.4) for d_ in ("M-14 23.500C-12 4 -3 -22 18 -36", "M-6 23.500C-5 4 1 -14 16 -26", "M3 23C2 8 6 -6 15 -14", "M10 21.500C9 12 11 4 15 0"))
    out += path("M-23 25C-21 2 -9 -30 22 -46", line=BLACK, width=1.100) + path("M19 -30C24 -12 27 6 25 20C21 21 18 20 17 18C15 0 16 -16 19 -30z", S, width=.55)
    out += path("M-26 24L-22 26C-10 31 8 30 24 22L27 20C27 27 24 33 20 37H-15C-20 35 -24 30 -26 24z", "#5a3a12", width=.7) + path("M-24 28C-10 33 8 32 25.500 25M-20 32C-8 35.500 10 35 23.500 30", line=G, width=.8)
    out += rect(-19, -33, 14, 13, S, .55) + "".join(rect(x - 1.200, y - 1.300, 2.400, 2.600, B, .25) for x, y in ((-12, -30.500), (-15.300, -26.800), (-12, -26.800), (-8.700, -26.800), (-12, -23)))
    return out + group(solid(fig.raven()), 14, -17, .8)


# ---------------------------------------------------------------- Guinea

T["GW-BAFA"] = lambda: arms("Q yp", G, 4, "VILA DE BAFATÁ", turned_band(), *[(turned(bee(), 40), x, y, 21) for x, y in ((23, 26), (50, 56), (77, 86))])
T["GW-BISS"] = lambda: arms("G kr", S, 5, "CIDADE DE BISSAU", (tower_in_three(), 50, 56, 100), *pair(M(profile(cloth=R, wrap=True)), 16, 43, 40), metal=G)
T["GW-BSRA"] = lambda: arms("Q ky", B, 4, "VILA DE BISSORÃ", (palm_tree(G, leaves=9, long=42, high=96, thick=8, droop=2.600, bush=.13, span=235, fruit=circle(0, 0, 2.200, G, .4, BLACK)), 50, 60, 112, 90), (turned(paddle_plough(), -52), 50, 72, None, 74), (turned(musket(), 52), 50, 72, None, 76))
T["GW-BOLA"] = lambda: arms("G gw", V, 5, "CIDADE DE BOLAMA", (path("M-5 -50H5V50H-5z", G, width=.8) + path("M-5 -45H5M-5 45H5", width=.6), 50, 59, 104), *[(c, x, 59, 104, 45) for c, x in ((winged_seahorse(), 21), (M(winged_seahorse()), 79))], border=(S, [(turned(tint(d.scallop(R)), a), x, y, 14) for x, y, a in ((10, 9, 0), (50, 9, 0), (90, 9, 0), (10, 53, 0), (90, 53, 0), (18, 95, 25), (82, 95, -25), (50, 110, 0))], 18, 19, 65))
T["GW-TPIN"] = lambda: arms("Q yr", B, 4, "VILA DE TEIXEIRA PINTO", *[(palm_tree(G, leaves=7, long=30, high=66, thick=6, droop=2, bush=.2, span=240, scales=False), x, y, 45) for x, y in ((20, 28), (80, 28), (50, 62), (20, 84), (80, 84))], border=(G, [(c, x, y, h) for c, x, y, h in ((pot(), 11, 10, 15), (jug(), 50, 9.500, 16), (pot(), 89, 10, 15), (jug(), 10, 53, 17), (jug(), 90, 53, 17), (pot(), 19, 91, 15), (pot(), 81, 91, 15), (jug(), 50, 111, 16))], 18, 19, 65))
T["GW-CATI"] = lambda: arms("Q yb", V, 4, "VILA DE CATIÓ", (rice_tuft(), 24, 40, 72), (rice_tuft(), 72, 84, 70), (turned(paddle_plough(S), 41), 52, 50, 94), border=(S, [(turned(five(), a), x, y, 16 if not a else 19) for x, y, a in ((11, 9, 0), (37, 9, 0), (63, 9, 0), (89, 9, 0), (11, 38, 0), (89, 38, 0), (11, 67, 0), (89, 67, 0), (17, 92, -32), (83, 92, 32), (37, 108, -14), (63, 108, 14))], 19, 18, 62))
T["GW-FARI"] = lambda: arms("Q yk", G, 4, "VILA DE FARIM", *[(profile(cloth=R, ear=G), x, y, 53) for x, y in ((26, 33), (76, 33), (51, 88))])
T["GW-NLAM"] = lambda: arms("Q wb", R, 4, "VILA DE NOVA LAMEGO", (sword(S, G), 50, 59, 108), (M(fula_sword()), 79, 52, 100), (fula_sword(), 21, 52, 100), border=(S, [(five(), 50, 9.500, 16), (five(), 11, 55, 16), (five(), 89, 55, 16), (five(), 50, 110.500, 16), *[(crescent(R), x, y, 14) for x, y in ((11, 10), (89, 10), (17, 93), (83, 93))]], 18, 19, 65))
T["GW-MANS"] = lambda: arms("Q yg", V, 4, "VILA DE MANSOA", (turned(path(ripple(-12, 3, 2.500, -70, 70) + ripple(12, 3, 2.500, -70, 70, False, True) + "z", S, width=.6) + path(ripple(-8, 3, 2.500, -70, 70) + ripple(8, 3, 2.500, -70, 70, False, True) + "z", B, width=.5), 90), 51, 60, 140), (tint(caravel(R, R, R, K), silver=R), 50, 21, 46), fess(43.500, 67.500, G))


def turned_band():
    """A purple bend with a wavy line of blue on each side of it."""
    out = path("M-90 -13.500H90V13.500H-90z", P, width=.6)
    for y in (-26, 21):
        out += path(ripple(y, 2.600, 4, -90, 90) + ripple(y + 5, 2.600, 4, -90, 90, False, True) + "z", B, width=.5)
    return f'<g transform="translate(50 56) rotate(48)">{out}</g>'


def tower_in_three():
    """A red tower of three parts, each narrower. 44 wide, 100 high."""
    out = ""
    for w, w2, y0, y1, n in ((40, 44, 0, -22, 6), (31, 37, -22, -58, 5), (25, 30, -58, -94, 5)):
        out += path(f"M{-w / 2} {y0}L{-w * .42} {y1}H{w * .42}L{w / 2} {y0}z", R, width=.6) + courses(-w / 2 + .5, w / 2 - .5, y1, y0, R, 3.600, 6, w * .07)
        out += path(f"M{-w2 / 2} {y1 + 3}V{y1 - 2}" + teeth(-w2 / 2, w2 / 2, y1 - 2, n, 3.600) + f"V{y1 + 3}L0 {y1 + 5}z", R, width=.6)
    return out + gate(0, 0, 9, 17, S, pointed=True) + slot(-10, -30, 2.500, 8, S) + slot(10, -30, 2.500, 8, S) + gate(0, -70, 5, 11, S, pointed=True)


# ---------------------------------------------------------------- India, Macau, São Tomé, Timor

T["IN-DAMA"] = lambda: arms("G br", S, 5, "CIDADE E PRAÇA DE DAMÃO", bar(55, 12, B, 3.500, 4.500), (tower(R, B, levels=1, w=28, tall=46), 50, 23, 35), (tower(R, B, levels=2, w=32, tall=62), 50, 91, 46))
T["IN-GOAX"] = lambda: arms("w", P, 5, "SENHORA DE TODO O ORIENTE", (wheel_of_knives(S), 50, 57, 84), metal=G, scroll=G)
T["MO-NDEU"] = lambda: macau()
T["MO-ILHA"] = lambda: ilhas()
T["ST-SANT"] = lambda: arms("w", K, 5, "CIDADE DE SANTO ANTÓNIO", (tall_pelican(), 17, 55, 48), (M(tall_pelican()), 83, 55, 48), (saint_anthony(), 50, 61, 108))
T["ST-STOM"] = lambda: arms("G bw", R, 5, "CIDADE DE S. TOMÉ", *[(cocoa(), x, y, 47) for x, y in ((20, 28), (80, 28), (50, 56), (20, 85), (80, 85))], border=(S, [(turned(five(), a), x, y, 17 if not a else 20) for x, y, a in ((11, 10, 0), (50, 10, 0), (89, 10, 0), (11, 56, 0), (89, 56, 0), (21, 97, 45), (79, 97, -45))], 18, 19, 65), metal=G)
T["TL-DILI"] = lambda: arms("G gw", R, 5, "O SOL LOGO EM NASCENDO VÊ PRIMEIRO", (sandal_tree(), 50, 59, 114, 97), *[(trophy(), x, 75, 50) for x in (23, 77)], metal=G)


def angel():
    """An angel on its knees that looks to the right and holds a shield there. From -118 to 10 wide, 0 to 200 high."""
    line = "#5a6070"

    def wing(root, bend, tip, n, long, spread):
        """Long feathers that rise from a bone, close to each other; two shorter rows cover their feet."""
        bone = fig.soft([root, bend, tip], 14)
        out = ""
        for row, (share, w) in enumerate(((1, 6.500), (.6, 6), (.32, 5))):
            for i in range(n):
                t = i / (n - 1)
                x, y = bone[round(t * (len(bone) - 1))]
                out += turned(plume(long * share * (.7 + .3 * t), w, S, K, -4 * (1 - row * .4), .7, line), spread[0] + (spread[1] - spread[0]) * t, x, y)
        return out + tube([root, bend, tip], [9, 8, 4], S, .8)[0]

    out = wing((-24, 74), (-32, 52), (-32, 26), 8, 50, (128, 166))
    out += wing((-40, 84), (-56, 66), (-66, 40), 11, 78, (108, 148))
    out += circle(-20, 36, 19, S, .9, K) + circle(-20, 36, 16.500, "none", .5, line)
    # feet and gown: she kneels, the cloth spreads on the ground
    out += path("M-84 171C-92 172 -99 180 -103 190C-102 194 -98 194 -96 190L-86 181z", SKIN, width=.8) + path("M-101 188l2.500 1.500M-99.500 185.500l2.500 1.500", line=K, width=.5)
    gown = "M-36 67C-28 62 -18 62 -11 67C-5 76 -5 92 -8 102C-4 120 -1 142 1 164C2 174 -1 181 -8 182C-34 187 -62 186 -86 182C-93 181 -94 172 -87 170C-72 167 -58 160 -52 146C-46 130 -46 114 -40 100C-42 88 -42 76 -36 67z"
    out += path(gown, S, width=1)
    for x, y, a in ((-32, 77, 0), (-18, 75, 60), (-26, 88, 120), (-13, 90, 30), (-36, 93, 80), (-22, 106, 0), (-35, 110, 45), (-14, 120, 90), (-27, 122, 20), (-39, 128, 70), (-19, 136, 0), (-33, 140, 110), (-8, 142, 40), (-46, 146, 0), (-25, 153, 60), (-12, 158, 10), (-40, 160, 90), (-56, 162, 30), (-28, 170, 0), (-68, 172, 60), (-48, 174, 20), (-10, 173, 80), (-82, 176, 0)):
        out += turned("".join(turned(path("M0 -.5C-2.200 -1.500 -2 -4.300 0 -4.500C2 -4.300 2.200 -1.500 0 -.5z", G, "#8a6200", .4), t) for t in (0, 72, 144, 216, 288)) + circle(0, 0, 1, "#8a6200") + path("M0 3Q1.500 6 4 6.500", line="#b98a10", width=1), a, x, y)
    out += strokes([(-34, 104), (-38, 126), (-46, 148), (-60, 166), (-76, 174)], [(-28, 104), (-31, 130), (-38, 158), (-46, 183)], [(-20, 104), (-20, 132), (-24, 160), (-28, 184)], [(-13, 104), (-9, 130), (-10, 158), (-13, 182)], line=line, width=.75)
    out += path("M-40 99Q-24 105 -8 101L-8.500 104.500Q-24 109 -40 103z", G, width=.7)
    # neck, hair to the shoulders, a face turned three quarters
    hair = "#17110d"
    out += path("M-35 40C-39 22 -30 13 -20 13C-9 13 -3 21 -5 33C-6 44 -5 52 -2 62C-8 67 -14 64 -16 60L-26 60C-28 66 -35 70 -42 66C-36 58 -34 50 -35 40z", hair, width=.7)
    out += path("M-24 50L-25 66Q-18 72 -10 66L-13 50z", SKIN, width=.6)
    out += path("M-29 33C-30 45 -25 55 -17 57.500C-10 56 -6.500 47 -6.500 36C-7 24 -12 19 -18 19C-25 19 -28.500 25 -29 33z", SKIN, width=.7)
    out += path("M-30 38C-31 26 -26 17 -17 17C-9 17 -5 25 -6 36C-8 30 -11 25 -14 21.500C-18 28 -25 30 -30 38z", hair, width=.5)
    out += path("M-25.500 34Q-22 31.500 -18.500 33.500M-12.500 33.500Q-10 31.800 -7.800 33.500M-13.500 35L-11.500 43.500L-14.500 44.500", line=K, width=.8) + path("M-25 37.500Q-22 34.800 -19 37.500Q-22 39.300 -25 37.500zM-12.500 37.500Q-10 35 -7.700 37.300Q-10 39.200 -12.500 37.500z", WHITE, width=.6)
    return out + circle(-21.700, 37.200, 1.300, K) + circle(-9.800, 37.100, 1.200, K) + path("M-18.500 49.200Q-14.500 47.200 -11 48.800Q-14 52 -18.500 49.200z", "#c2453c", width=.4)


def macau():
    """The arms of the old kingdom held up by two angels, under an open royal crown; a scroll in three parts."""
    sheen, half, hands = d.Sheen(), "", ""
    for s, held in ((1, cross_of_christ()), (-1, armillary(G))):
        x0, y0, x1, y1 = d.bounds(held)
        k = 34 / (y1 - y0)
        stem = "".join(circle(-24, y, 2.300, G, .6, K) for y in (0, 4.500, 9, 13))
        whole = angel() + stem + group(held, -24 - (x0 + x1) / 2 * k, -17 - (y0 + y1) / 2 * k, k)
        half += sheen(group(whole, s * -57, 30, s * .9, .9))
        hands += sheen(group(arms_of_angel(), s * -57, 30, s * .9, .9))
    shield = "M-58 28H58V106A58 58 0 0 1 -58 106z"
    inner = "M-33 54H33V106A33 33 0 0 1 -33 106z"
    gates_ = "".join(sheen(group(castle(G, B, brick=False, w=44, tall=44), x, y, .4) if not a else f'<g transform="translate({x} {y}) rotate({a}) scale(.4)">{castle(G, B, brick=False, w=44, tall=44)}</g>') for x, y, a in ((-44, 50, 0), (0, 50, 0), (44, 50, 0), (-45, 96, 0), (45, 96, 0), (-29, 148, 40), (29, 148, -40)))
    body = path(shield, R, width=0) + gates_ + sheen(path(inner, S, width=1.300)) + "".join(sheen(group(quina(few=True), x, y, 1.900)) for x, y in ((0, 71), (0, 94), (0, 117), (-20, 94), (20, 94))) + path(shield, width=2)
    crown_ = sheen(group(crown_of_macau(), 0, 12, .8))
    ends = "".join(group(path("M-62 172C-100 184 -140 196 -180 190V212C-140 218 -100 208 -62 194z", WHITE, width=1.300) + path("M-180 190C-188 188 -190 178 -180 176C-174 176 -173 182 -178 183M-180 190V212C-190 210 -192 202 -190 184", line=K, width=1.300) + path("M-62 172L-50 176V186L-62 194z", "#d9dce2", width=1), 0, 0, s, 1) for s in (1, -1))
    middle = path("M-34 172Q0 162 34 172V192Q0 182 -34 192z", WHITE, width=1.300) + path("M-34 192L-34 172L-50 176V186zM34 192L34 172L50 176V186z", "#d9dce2", width=1)
    words = along_line("CIDADE DO NOME DE DEUS", [(-174, 206.500), (-140, 210), (-100, 202), (-66, 188.500)], 11) + along_line("DE MACAU", [(-31, 187), (0, 182), (31, 187)], 11.500) + along_line("NÃO HÁ OUTRA MAIS LEAL", [(66, 188.500), (100, 202), (140, 210), (174, 206.500)], 11)
    everything = half + body + hands + crown_ + group(ends + middle + words, 0, 11)
    return cloth("b") + sheen.defs() + group(everything, 375, 104, 1.550)


def along_line(text, points, high):
    """Letters on a bent line, from its one end to the other."""
    q = fig.soft(points, 12)
    far = [0]
    for a, b in zip(q, q[1:]):
        far.append(far[-1] + math.dist(a, b))
    signs = list(zip(d.outlines(text, high / d.CAPITALS), text))
    full = sum(w for (_, w), _ in signs)
    thin = min(1, far[-1] * .9 / full)  # a long text gets narrower letters
    gap, at, out = (far[-1] - full * thin) / len(signs), 0, ""
    for (shape, w), _ in signs:
        w *= thin
        t = at + (w + gap) / 2
        at += w + gap
        i = next((i for i, v in enumerate(far) if v >= t), len(far) - 1)
        a, b, p = q[i - 1], q[i], (t - far[i - 1]) / ((far[i] - far[i - 1]) or 1)
        out += f'<path d="{shape}" fill="{K}" transform="translate({f(a[0] + (b[0] - a[0]) * p)} {f(a[1] + (b[1] - a[1]) * p)}) rotate({f(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))}) scale({f(thin)} 1)"/>' if shape else ""
    return out


def ilhas():
    """The two islands: two silver fish before a red sun and two gold peaks on a sea of blue and green. No crown; a gold ribbon."""
    sheen, sea = d.Sheen(), ""
    for i in range(7):
        y = 8 + i * 17
        sea += path(ripple(y, 4, 2) + ripple(y + 8.500, 4, 2, start=False, back=True) + "z", V, width=.5)
    peaks = path("M31 14A19 19 0 0 1 69 14L62 22H38z", R, width=.6) + path("M50 4L64 21H36z", G, width=.6) + path("M50 12L66 31H34z", G, width=.7)
    k, x0, y0 = 2.700, 240, 62
    shield = "M0 0H100V66A50 50 0 0 1 0 66z"
    inside = path(shield, "#3b4ab8", width=0) + f'<clipPath id="i"><path d="{shield}"/></clipPath><g clip-path="url(#i)">' + sea + sheen(peaks, (30, 70)) + "</g>"
    fish = big_fish()
    fx0, fy0, fx1, fy1 = d.bounds(fish)
    q = 78 / (fy1 - fy0)
    both = "".join(sheen(group(fish, 24 if s > 0 else 76, 57, s * q, q)) for s in (1, -1))
    tail = path("M-23 62L-33 60C-29 80 -34 94 -49 88L-42 96L-56 100C-42 116 -20 112 -15 94z", G, width=.9)
    band = path("M-26 48L-11 54C-6 92 18 121 50 121C82 121 106 92 111 54L126 48C126 104 94 138 50 138C6 138 -26 104 -26 48z", G, width=1.100)
    ribbon = sheen(tail + group(tail, 100, 0, -1, 1) + band, (-50, 150))
    words = along_line("CÂMARA MUNICIPAL DAS ILHAS", [(-16.500, 76), (-3, 105), (20, 125), (50, 133), (80, 125), (103, 105), (116.500, 76)], 10.500)
    return cloth("o") + sheen.defs() + group(ribbon + words + inside + both + path(shield, width=1.300), x0, y0, k)


# ---------------------------------------------------------------- Mozambique

def saw(y0, y1, fill, n=9, deep=7):
    """A fess whose lower edge is a row of teeth, like a saw."""
    w = 104 / n
    return path(f"M-2 {y0}H102V{y1}" + "".join(f"L{f(102 - w * (i + 1))} {y1 + deep}V{y1}" for i in range(n)) + "z", fill, width=.7)


def wavy_fess(y, high, fill, edge=None, thick=3.500, amp=4.500, n=1.500):
    one = lambda a, b, c: path(ripple(a, amp, n) + ripple(b, amp, n, start=False, back=True) + "z", c, width=.55)
    return (one(y - high / 2 - thick, y + high / 2 + thick, edge) if edge else "") + one(y - high / 2, y + high / 2, fill)


def scattered(charge, high, rows, xs=((20, 50, 80), (5, 35, 65, 95))):
    return [(charge, x, y, high) for j, y in enumerate(rows) for x in xs[j % 2]]


SEA = lambda y, n=5, high=6.500, first=V: waves(y, high, [first, S if first == V else V] * n, 2.500, 3)
grain = lambda: ear(G, 6, 5, n=8)
crop = lambda: rice_tuft(n=3)

T["MZ-AMOL"] = lambda: arms("4 bwwp", G, 4, "VILA DO ALTO MOLÓCUÈ", path("M46.500 24L45.500 21C34 17 18 16 2 20C16 8 34 5 50 5C66 5 84 8 98 20C82 16 66 17 54.500 21L53.500 24V112Q50 117 46.500 112z", K, width=.6), (capsule(), 24, 57, 46), (ruby(), 77, 57, 43))
T["MZ-NFRE"] = lambda: arms("G wy", B, 5, "CIDADE DE NOVA FREIXO", group(golden_ash(), 50, 0), *[(M(turned(old_blade(), 180)), x, 72, 64) for x in (36, 64)], *[(cotton(), x, 73, 25) for x in (19, 81)])
T["MZ-VCOU"] = lambda: arms("4 gyyb", V, 4, "VILA COUTINHO", fess(44, 66, G), *[(star(5, R), x, 55, 18) for x in (17, 50, 83)], (ox_head(G, G), 50, 22, 42), *[(maize(), x, 23, 36) for x in (16, 84)], (potato_plant(), 50, 92, 50, 86))
T["MZ-AENE"] = lambda: under("QUERENDO É QUE SE VENCE", "G ry", G, 5, "CIDADE DE ANTÓNIO ENES", *[(crescent(R), x, y, 38) for x, y in ((25, 37), (75, 37), (50, 83))])
T["MZ-TMOR"] = lambda: arms("G kw", R, 5, "CIDADE DE TRIGO DE MORAIS", *scattered(grain(), 33, (4, 25, 51, 82, 106), ((26, 74), (3, 50, 97))), wavy_fess(61, 21, B))
T["MZ-VGOU"] = lambda: arms("Q yg", B, 4, "VILA GOUVEIA", *scattered(maize(), 32, (2, 27, 57, 84, 112), ((25, 75), (2, 50, 98))), turned(rect(-90, -9, 180, 18, R, .7), -45, 52, 57))
T["MZ-BEIR"] = lambda: arms("G ky", G, 5, "CIDADE DA BEIRA", SEA(91), (carrack(flag=B), 50, 47, 92, 94))
T["MZ-MACI"] = lambda: arms("Q wy", B, 4, "VILA DA MACIA", (sabre(), 50, 60, 108), (turned(stirrup(), -14), 22, 47, 38), (turned(stirrup(), 14), 78, 47, 38))
T["MZ-NLUS"] = lambda: arms("4 pwwg", G, 4, "VILA DE NOVA LUSITÂNIA", *[rect(x, 0, 14.300, 56, B, .5) for x in (14.300, 42.900, 71.500)], *[(cotton(), 50, y, 15) for y in (10, 28, 46)], *[(cane(G, wide=5), x, 28, 48) for x in (21.500, 78.500)], rect(0, 56, 100, 70, S, .7), *[wavy_fess(y, 7, V, amp=2.500, n=2) for y in (68, 84, 100)])
T["MZ-ACHA"] = lambda: arms("Q yr", S, 4, "VILA ALFERES CHAMUSCA", pale(41, 59, R), (capsule(), 20, 50, 46), (maize(G, V), 80, 53, 58))
T["MZ-INHA"] = lambda: arms("w", V, 4, "VILA DE INHAMINGA", (rail(S), 50, 21, 29), saw(43, 58, S), *[(c, x, 91, 36) for c, x in ((M(hatchet(S, G)), 71), (hatchet(S, G), 29))])
T["MZ-CHIB"] = lambda: arms("G bw", R, 5, "CIDADE DO CHIBUTO", (broad_sword(), 21, 33, 52), (broad_sword(), 79, 79, 52), f'<g transform="translate(50 57) rotate(-50)">' + path(ripple(-13, 4.500, 3, -90, 90) + ripple(13, 4.500, 3, -90, 90, False, True) + "z", S, width=.6) + path(ripple(-8.500, 4.500, 3, -90, 90) + ripple(8.500, 4.500, 3, -90, 90, False, True) + "z", B, width=.5) + "</g>")
T["MZ-VPER"] = lambda: arms("G kg", V, 5, "CIDADE DE VILA PERY", chief(S, 28), *[(pick_mushroom(), x, 14, 21) for x in (17, 50, 83)], *[(maize(), x, y, 43) for x, y in ((50, 52), (20, 72), (80, 72))])
T["MZ-CHIN"] = lambda: arms("Q wb", R, 4, "VILA DO CHINDE", *[(loaf(tied=False), x, y, 28) for x, y in ((24, 23), (76, 23), (50, 97))], wavy_fess(57, 11, V, S, 4))
T["MZ-DOND"] = lambda: arms("Q kr", S, 4, "VILA DO DONDO", *[(ribbon_hammer(), x, y, 38) for x, y in ((21, 28), (79, 28), (50, 53), (21, 78), (79, 78))])
T["MZ-NAMP"] = lambda: arms("4 byyp", R, 4, "VILA DE NAMAPA", *scattered(cotton(), 19, (0, 17, 37, 55, 73)), "".join(path(f"M{x - 34} 124L{x} {y}L{x + 34} 124z", G, width=.7) for x, y in ((76, 62), (26, 62), (50, 56))))
T["MZ-NACA"] = lambda: arms("G wy", V, 5, "CIDADE DE NACALA", (roped_anchor(), 50, 50, 70), *[(d.scallop(S), x, y, 27) for x in (17, 83) for y in (18, 81)])
T["MZ-JBEL"] = lambda: arms("Q yw", V, 5, "JOÃO BELO", (turned(broad_sword(G, G), 90), 50, 14, None, 82), (turned(short_arrow(), -90), 50, 34, None, 70), wavy_fess(59, 16, S, amp=6), (roped_anchor(), 50, 93, 50))
T["MZ-VJUN"] = lambda: arms("G gw", G, 5, "CIDADE DE VILA JUNQUEIRO", path("M50 0L95 124H5z", P, width=.7), (tea_twig(), 50, 74, 84))
T["MZ-HOMO"] = lambda: arms("4 rwwg", P, 4, "VILA DE HOMOÍNE", (pliers(), 50, 24, 40), *[(nut(), x, 24, 23) for x in (22, 78)], saw(46, 61, S), (claw_hammer(), 50, 94, 44))
T["MZ-INHB"] = lambda: arms("G by", B, 5, "TERRA DA BOA-GENTE", (bare_ship(), 50, 57, 94, 88))
T["MZ-MALV"] = lambda: arms("Q wg", V, 4, "VILA DA MALVÉRNIA", *[(rail(G), x, 26, 31) for x in (14, 86)], (giraffe(), 48, 28, 48), wavy_fess(57, 11, S, amp=3), (ostrich(), 53, 86, 50))
T["MZ-LMAR"] = lambda: arms("g", B, 5, "DESCOBERTA E SOBERANIA PORTUGUESA", path("M0 0H100L50 57z", G, width=0), "".join(path("M" + f"{f(50 - (57 - y) * .88)} {y}H{f(50 + (57 - y) * .88)}L{f(50 + (57 - y - 4) * .88)} {f(min(57, y + 4))}H{f(50 - (57 - y - 4) * .88)}z", c, width=.25) for y, c in ((37, V), (41, S), (45, V), (49, S), (53, V))), path("M100 0L50 57L100 114z", R, width=0), path("M50 57L-7 122H107z", S, width=0), path("M0 0L107 122M100 0L-7 122", width=.8), (carrack(flag="", streamers=R), 50, 21, 39, 44), (palm_tree(V, K, leaves=11, long=28, high=70, thick=9, droop=1.400), 50, 91, 54), (globe(), 80, 56, 38), (dawn(), 21.500, 47, 46, 41), metal=G)
T["MZ-FURA"] = lambda: arms("4 yrky", V, 4, "VILA DE FURANCUNGO", path("M-2 65L17 42L42 72V124H-2zM102 65L83 42L58 72V124H102z", K, width=.5), pale(33, 67, R), (broad_sword(), 50, 60, 113))
T["MZ-MAGA"] = lambda: arms("Q py", B, 4, "VILA DE MAGANJA DA COSTA", (palm_tree(S, leaves=9, long=28, high=92, thick=4.500, droop=1.700, scales=False, span=230, dark="#8a9099", fruit=circle(0, 2, 3, G, .5, K)), 50, 60, 112), (crop(), 23, 68, 38), (cotton(S, S), 77, 68, 38))
T["MZ-MAGU"] = lambda: arms("Q ry", G, 4, "VILA DE MAGUDE", chief(R, 28), rect(0, 95, 100, 30, R, .7), (turned(sabre(), 90), 50, 8.500, None, 88), (turned(spear(G, S), 90), 50, 21.500, None, 88), (ox(R, S, WHITE), 50, 62, 60, 88), (rail(G), 50, 107, 18))
T["MZ-MNHI"] = lambda: arms("Q wg", S, 4, "VILA DE MANHIÇA", (banana_tree(), 50, 75, 76, 84), chief(R, 33), *[(loaf(), x, 17, 26) for x in (17, 50, 83)])
T["MZ-MANI"] = lambda: arms("Q yr", R, 4, "VILA DE MANICA", (elephant_head(), 50, 58, 68), *[(circle(0, 0, 10, G, .7, K), x, y, 17.500) for x, y in ((15, 13), (50, 13), (85, 13), (15, 50), (85, 50), (19, 83), (81, 83), (50, 107))])
T["MZ-BVIS"] = lambda: arms("Q wr", R, 4, "VILA DA BELA VISTA", *[(elephant_head(), x, y, 48) for x, y in ((21, 46), (79, 46), (50, 86))], (lis(G), 50, 22, 27))
T["MZ-VLUI"] = lambda: arms("Q wb", R, 4, "VILA LUÍSA", *[(turned(sabre(G, G), a), 50, 58, 82) for a in (37, -37)], *[(spear(S, S), x, 51, 98) for x in (10, 90)], path("M31 32H69V63A19 19 0 0 1 31 63z", S, width=.8), (up_quinas(), 50, 57, 43))
T["MZ-MARR"] = lambda: arms("4 ryyg", V, 4, "VILA DE MARROMEU", f'<g transform="translate(47 57) rotate(52)">' + path(ripple(-15, 4, 3, -90, 90) + ripple(11, 4, 3, -90, 90, False, True) + "z", S, width=.6) + path(ripple(-11, 4, 3, -90, 90) + ripple(7, 4, 3, -90, 90, False, True) + "z", B, width=.5) + "</g>", (buffalo_face(), 71, 30, 50, 52), *[(cane(S, long=44, n=2), x, y, 44) for x, y in ((12, 71), (26, 84), (40, 97))])
T["MZ-MASS"] = lambda: arms("Q by", B, 4, "VILA DE MASSINGA", (elephant_head(), 50, 41, 64), *[(husk(), x, 32, 28) for x in (16, 84)], *[(cotton(), x, y, 29) for x, y in ((17, 83), (83, 83), (50, 102))])
T["MZ-SALA"] = lambda: arms("G kr", S, 5, "CIDADE DE SALAZAR", (black_head(), 50, 22, 40), wavy_fess(59, 21, V, amp=5.500), *[(mallet(K, R), x, 95, 32) for x in (29, 71)])
T["MZ-MAXI"] = lambda: arms("4 rwwb", B, 4, "VILA DA MAXIXE", SEA(85, first=S), (curved_fish(), 21, 28, 50), (dhow(), 56, 45, 84))
T["MZ-MECO"] = lambda: arms("Q py", R, 4, "VILA DE MECONTA", (turned(spear(S, G), -42), 50, 53, None, 88), (turned(sabre(), 42), 50, 53, None, 88), (bow(B, 1), 50, 60, None, 38), *[(cotton(), 50, y, 34) for y in (22, 98)], *[(crop(), x, 57, 40) for x in (16, 84)])
T["MZ-MILA"] = lambda: arms("Q bw", G, 4, "VILA DE MILANGE", chief(V, 29), *[(tea_flower(S, S), x, y, 14) for y, xs in ((1, (24, 50, 76)), (14, (10, 37, 63, 90)), (27, (24, 50, 76))) for x in xs], path("M0 29H100", width=.8), rect(0, 29.400, 100, 6, G, 0), (castle(R, G, w=60, tall=60), 50, 71, 70))
T["MZ-MOAT"] = lambda: arms("Q yk", K, 4, "VILA DE MOATIZE", wavy_fess(59, 13, B, S, 4.500, 4.500, 2), *[(long_pick(), x, 63, 82) for x in (19, 81)], (lamp(), 50, 62, 108))
T["MZ-MOCA"] = lambda: arms("G ry", R, 5, "ESTA ILHA PEQUENA, QUE HABITAMOS", (castle(G, R, w=60, tall=62), 50, 59, 82), *[(five_arrows(), x, 21, 31) for x in (22, 78)])
T["MZ-MOCU"] = lambda: arms("G wy", V, 5, "CIDADE DE MOCUBA", rope_frame(), *[(hoe_blade(), x, y, 31) for x, y in ((31, 38), (69, 38), (50, 56), (31, 74), (69, 74))])
T["MZ-MOMA"] = lambda: arms("4 pyyg", V, 4, "VILA DE MOMA", *[(crescent(S), x, 49, 37) for x in (22, 78)], (sea_anchor(G), 50, 59, 104), border=(G, [(turned(c, a), x, y, 17 if c == NUT else 15) for c, x, y, a in ((NUT, 10.500, 10, 180), (HUSK, 50, 9.500, 0), (NUT, 89.500, 10, 180), (HUSK, 9.500, 53, 0), (HUSK, 90.500, 53, 0), (NUT, 18, 93, 150), (NUT, 82, 93, 210), (HUSK, 50, 111, 0))], 18, 19, 65))
T["MZ-MONA"] = lambda: arms("Q wr", R, 4, "VILA DE MONAPO", (agave(G), 50, 58, 108, 92), border=(S, [(turned(c, a), x, y, 16) for c, x, y, a in ((groundnut(), 10, 10, 8), (capsule(), 50, 9.500, 0), (groundnut(), 90, 10, -8), (capsule(), 10, 54, 0), (capsule(), 90, 54, 0), (groundnut(), 18, 93, -32), (groundnut(), 82, 93, 32), (capsule(), 50, 111, 0))], 18, 19, 65))
T["MZ-MORR"] = lambda: arms("Q gy", S, 4, "VILA DE MORRUMBENE", SEA(90, 2, 7.500), (turned(curved_fish(B, B), 8), 49, 47, 80), (cotton(G, V), 19, 28, 32), (husk(R), 83, 24, 27))
T["MZ-MOSS"] = lambda: arms("Q yp", B, 4, "VILA DO MOSSURIL", SEA(84), (carrack(G, S, "#7a5200", rope="#d8dbe0", yards=G, streamers=S), 50, 43, 84, 84))
T["MZ-MANJ"] = lambda: arms("Q yb", R, 4, "VILA DE MANJACAZE", (bow_and_quina(), 50, 17.500, None, 90), *[(turned(arrow(G, 60), 180), x, y, 70) for x, y in ((22, 65), (50, 80), (78, 65))])
T["MZ-DANA"] = lambda: arms("Q ky", S, 4, "VILA DE DONA ANA", (turned(path(ripple(-10, 3, 4, -70, 70) + ripple(10, 3, 4, -70, 70, False, True) + "z", B, width=.6), 90), 50, 60, 140), path("M-2 47H102V69Q50 40 -2 69z", R, width=.7), *[(rail(), x, y, 27) for x in (21, 79) for y in (26, 82)])
T["MZ-NAMA"] = lambda: arms("Q yb", B, 4, "VILA DA NAMAACHA", path("M41 -2H59V48H102V67H59V124H41V67H-2V48H41z", G, width=.7), (open_book(), 21, 24, 32), "".join(path(f"M{x} 124V{y + 8}C{x} {y - 3} {x + 14} {y - 3} {x + 14} {y + 8}V124z", S, width=.6) for x, y in ((62, 92), (72, 84), (84, 78))))
T["MZ-NMCU"] = lambda: arms("4 gwwb", G, 4, "VILA DE NAMACURRA", (agave(V), 50, 68, 98, 96), *[(husk(R), x, 22, 30) for x in (18, 82)])
T["MZ-NPLA"] = lambda: arms("G gw", V, 5, "CIDADE DE NAMPULA", *scattered(cotton(S, G), 19, (0, 16, 35, 53, 71, 90, 108), ((33, 67), (15, 85))), (lady_of_fatima(), 49, 61, 114))
T["MZ-QUEL"] = lambda: arms("G rw", R, 5, "E AQUI PUSEMOS UM PADRÃO", (saint_martin(), 50, 60, 116), *[(c, x, 55, 44) for c, x in ((M(head_of_lion()), 15), (head_of_lion(), 86))])
T["MZ-RIBA"] = lambda: arms("Q pw", S, 4, "VILA DE RIBÁUÈ", (tower(R, G, levels=2, w=34, tall=76), 50, 56, 88), *[(tobacco(), x, 56, 60) for x in (17, 83)])
T["MZ-MOAM"] = lambda: arms("Q wk", V, 4, "VILA DA MOAMBA", path("M-3 -4L50 47L103 -4V20L59 62V124H41V62L-3 20z", S, width=.6), path("M-3 0L50 51L103 0V16L56 60.500V124H44V60.500L-3 16z", B, width=.6), (ox_head(S, G), 50, 20, 36), *[(c, x, 73, 40) for c, x in ((orange(), 21), (M(orange()), 79))], border=(S, [(turned(rail(), a), x, y, 14) for x, y, a in ((10, 11, 0), (50, 11, 0), (90, 11, 0), (10, 58, 0), (90, 58, 0), (24, 101, 40), (76, 101, -40))], 18, 19, 65))
T["MZ-VFON"] = lambda: arms("Q yk", R, 4, "VILA FONTES", wavy_fess(103, 9, B, S, 3, 3.500, 1.500), (castle(G, B, w=62), 50, 71, 52, 58), path("M47.500 46L49 12L50 5L51 12L52.500 46z", G, width=.6), (scales(G), 50, 24, 38), *[(hoe_blade(S, True), x, 29, 26) for x in (13, 87)])
T["MZ-TETE"] = lambda: arms("Q wr", S, 4, "VILA DE S. TIAGO DE TETE", (tower(R, G, levels=2, w=30, tall=76), 50, 59, 102), *[(santiago(R), x, 53, 74) for x in (17, 83)])
T["MZ-VCAB"] = lambda: arms("G yr", S, 5, "CIDADE DE VILA CABRAL", chief(B, 29), *[(small_fry(), x, 14.500, 20, 30) for x in (18, 50, 82)], *[(broad_sword(R, R), x, y, 60) for x, y in ((25, 67), (75, 67), (50, 80))])
T["MZ-VLAN"] = lambda: arms("Q gw", S, 4, "VILA DE VILANCULOS", "".join(wavy_fess(y, 9.500, V, amp=4.500, n=1.500) for y in range(8, 130, 20)), border=(R, [(circle(0, 0, 10, S, .7, K), x, y, 14.500) for x, y in ((50, 9.500), (10.500, 56), (89.500, 56), (50, 109))] + [(c, x, y, h, w) for c, x, y, h, w in ((slim_fish(), 11, 23, 43, 26), (M(slim_fish()), 89, 23, 43, 26), (turned(slim_fish(), -24), 21, 85, 43, 34), (turned(M(slim_fish()), 24), 79, 85, 43, 34))], 21, 20, 58))

NUT, HUSK = cashew(B, R), husk(V)


def under(words, *all_):
    """Arms with a second line in small letters below the scroll."""
    a = Arms(all_[1], all_[2], all_[3])
    lay(a, all_[4:])
    return cloth(all_[0]) + a.draw() + group(d.arc_text(words, 68, 87.500, 6.500, -42, 42, colour=K), 375, a.y, a.w / 100)


def old_blade():
    """A short sword with a round pommel; it points up. 16 wide, 76 high."""
    out = path("M-2.200 22V-36L0 -41L2.200 -36V22z", S, width=.55) + path("M0 20V-34", line="#8a9099", width=.4) + path("M-7.500 24C-6.500 21 -3 22 0 22C3 22 6.500 21 7.500 24C5.500 25 3 25.500 0 25.500C-3 25.500 -5.500 25 -7.500 24z", G, width=.55)
    return out + path("M-1.400 25.500H1.400V32H-1.400z", G, width=.5) + circle(0, 34, 3.300, G, .6, K)


def roped_anchor():
    """A gold anchor, its rope around the shank."""
    return sea_anchor(G, G)


def long_pick(fill=S):
    """A miner's pick on a very long shaft. 32 wide, 80 high."""
    return path("M-1.300 -36H1.300V42H-1.300z", fill, width=.5) + path("M-16 -29C-9 -34.500 9 -34.500 16 -29C10 -30.500 5 -30.500 3 -30L2.500 -27.500H-2.500L-3 -30C-5 -30.500 -10 -30.500 -16 -29zM-2 -33V-36.500H2V-33", fill, width=.6)


def small_fry(fill=G):
    """A round fish that swims to the left, its fins and tail curled. 44 wide, 26 high."""
    out = path("M10 0C15 -2 16 -8 20 -11C22 -8 22 -5 20 -3C22 -1 23 4 22 8C19 7 14 5 10 2zM-6 -6C-3 -12 3 -13 8 -11C6 -9 6 -7 7 -4zM-3 6C-4 10 -2 13 2 14C2 11 4 9 6 6z", fill, width=.55)
    out += path("M-21 1C-18 -6 -10 -9 -3 -8C4 -7 9 -4 13 -1C13 1 12 2 11 3C5 7 -3 9 -10 8C-14 7 -17 6 -19 4L-15 3z", fill, width=.65)
    return out + path("M-9 -7.500Q-5 0 -10 7.500M-4 -4q2.500 2 0 4M1 -3.500q2.500 2 0 4M-4 1.500q2.500 2 0 4M1 1.500q2.500 1.500 0 3.500M6 -2q2 1.500 0 3.500M12 0L19 -7M12 1L20 5", line=ink(fill), width=.5) + circle(-13.500, -2, 1.500, S, .45, K) + circle(-13.500, -2, .7, K)


def short_arrow():
    """A thick arrow with a broad tail; it points up. 14 wide, 60 high."""
    return path("M0 -30L6.500 -13L1.800 -15.500V5L6 12V30L0 24.500L-6 30V12L-1.800 5V-15.500L-6.500 -13z", G, width=.6)


def slim_fish():
    """It stands on its tail, its head up and to the right. 18 wide, 46 high."""
    out = path("M-2 14L-8 23C-4 21.500 -1 21.500 1 23C4 21 6 21 9 21.500L2 13z", G, width=.55) + path("M-7 -5L-11 0L-6 3zM3 -5L7 -2L2 2z", G, width=.5)
    out += tube([(7, -18), (0, -17), (-3.500, -8), (-3, 3), (.5, 15)], [2, 8.500, 9.500, 7, 2.500], G, .6)[0]
    return out + path("M1.500 -21.500Q-1.500 -17 1 -12.500M4.500 -16.300L8 -17.500", line=ink(G), width=.55) + circle(3.200, -18.300, 1.100, K)


def lady_of_fatima():
    """Our Lady of Fátima: slender, all in white, a gold crown with an orb, a long rosary from her hands, a star, a cloud. 40 wide, 118 high."""
    line = "#4a5266"
    out = "".join(circle(x, y, r, S, .55, K) for x, y, r in ((-11, 1, 5), (11, 1, 5), (-4, 4, 5.500), (5, 4.500, 5.500), (-14, -1, 3), (14.500, -1, 3))) + path("M-12 1C-6 -4 6 -4 12 1C8 6 -8 6 -12 1z", S, width=0)
    out += path("M-4 0C-5.500 1.500 -5 3 -3 2.800L-.5 1zM4 0C5.500 1.500 5 3 3 2.800L.5 1z", SKIN, width=.4)
    # tunic, then the mantle that falls open at both sides from the head
    out += path("M-6 -68L-9 -30L-10 -1C-6 1.500 -3 0 0 1.500C3 0 6 1.500 10 -1L9 -30L6 -68z", S, width=.55)
    out += fig.strokes([(-3, -44), (-4.500, -24), (-5, -1)], [(-1, -42), (-1.500, -22), (-1.500, 0)], [(2, -42), (2, -22), (2, 0)], [(4, -44), (5, -24), (5.500, -1)], [(-3, -60), (-2, -54), (0, -51)], [(3, -60), (2, -54), (0, -51)], line=line, width=.35) + path("M-6.500 -45Q0 -42.500 6.500 -45", line=line, width=.5)
    for s in (-1, 1):
        out += fig.piece(S, [(0, -91.500), (s * 5.500, -89), (s * 7, -82), (s * 7.500, -74), (s * 12, -66), (s * 13.500, -50), (s * 15.500, -26), (s * 18, -4)], [(s * 18, -4), (s * 14, -2), (s * 11, -4), (s * 8, -2.500)], [(s * 8, -2.500), (s * 8.500, -26), (s * 7, -46)], [(s * 7, -46), (s * 5.500, -56), (s * 3.500, -64)], [(s * 3.500, -64), (s * 4.300, -72), (s * 4, -80), (s * 3.600, -86), (0, -88.500)], width=.6)
        out += fig.strokes([(s * 5.700, -80), (s * 6, -72), (s * 9.500, -62), (s * 10.500, -46), (s * 11.500, -26), (s * 12, -4)], [(s * 11, -64), (s * 12, -46), (s * 13.500, -24), (s * 15.500, -4)], [(s * 6.500, -66), (s * 9, -54), (s * 9.500, -40), (s * 10, -14)], [(s * 12.700, -54), (s * 13, -38), (s * 15, -20)], [(s * 4.800, -86), (s * 5.200, -80)], line=line, width=.35)
        gold = fig.soft([(s * 3.500, -64), (s * 5.500, -56), (s * 7, -46), (s * 8.500, -26), (s * 8, -2.500)], 4)
        out += path("M" + "L".join(f"{f(x)} {f(y)}" for x, y in gold), line="#b98a10", width=.8)
        out += fig.piece(S, [(s * 7.500, -63), (s * 9, -56), (s * 6, -51)], [(s * 6, -51), (s * 2, -54), (s * .8, -57)], [(s * .8, -57), (s * 4, -60), (s * 7.500, -63)], width=.5)
    # face and hands
    out += path("M-3 -74V-70Q0 -67 3 -70V-74z", SKIN, width=.4) + path("M-3.700 -81C-3.800 -77 -2.300 -73.500 0 -72.700C2.300 -73.500 3.800 -77 3.700 -81C3.500 -87.500 -3.500 -87.500 -3.700 -81z", SKIN, width=.45)
    out += path("M-2.700 -81.500Q-1.700 -82.300 -.8 -81.600M2.700 -81.500Q1.700 -82.300 .8 -81.600M-2.500 -80.200Q-1.700 -79.700 -1 -80.200M2.500 -80.200Q1.700 -79.700 1 -80.200M0 -80L.4 -77.700L-.3 -77.500", line=K, width=.35) + path("M-1.100 -75.800Q0 -76.500 1.100 -75.800Q0 -75 -1.100 -75.800z", "#c2453c", width=0)
    out += path("M0 -67C-1.300 -66 -1.900 -61 -2 -57L0 -55.500L2 -57C1.900 -61 1.300 -66 0 -67z", SKIN, width=.45) + path("M0 -66.500V-56", line=K, width=.35)
    # the rosary, and a star near the hem
    beads = [(-1.500 - 1.700 * math.sin(math.pi * i / 13), -56 + i * 2.300) for i in range(14)] + [(1.500 + 1.700 * math.sin(math.pi * i / 13), -56 + i * 2.300) for i in range(14)]
    out += "".join(circle(x, y, .62, G, .2, K) for x, y in beads) + path("M-.55 -25V-23.500H-2V-22.300H-.55V-18.500H.55V-22.300H2V-23.500H.55V-25z", G, width=.25)
    out += star(5, G, 2.200).replace("<path", '<path transform="translate(-4 -11)"', 1)
    # crown: arches of small leaves under an orb with a cross
    crown_ = "".join(tube([(x * 5.200, -93), (x * 6.500, -98.500), (x * 3, -103.500), (0, -104.500)], [1.900, 2.100, 1.700, 1.200], G, .4)[0] for x in (-1, 1, -.45, .45)) + path("M-.9 -93.500L-1.200 -99L0 -104.500L1.200 -99L.9 -93.500z", G, width=.35)
    crown_ += path("M-5.600 -94.500Q0 -91.800 5.600 -94.500L5 -90Q0 -87.500 -5 -90z", G, width=.5) + "".join(circle(x, y, .65, c, .2, K) for x, y, c in ((-3.400, -91.300, R), (0, -90.500, B), (3.400, -91.300, R))) + "".join(circle(x, y, .8, G, .3, K) for x, y in ((-5.600, -95.400), (-2.900, -94.300), (0, -93.800), (2.900, -94.300), (5.600, -95.400)))
    return out + crown_ + circle(0, -106, 1.700, G, .4, K) + path("M-.4 -107.500V-109H-1.500V-110H-.4V-111.500H.4V-110H1.500V-109H.4V-107.500z", G, width=.25)


def up_quinas():
    """The five blue shields as a cross, all of them upright. 34 wide."""
    return "".join(group(quina(few=True), x, y, 1) for x, y in ((0, 0), (0, -11), (0, 11), (-9, 0), (9, 0)))


def d_quina():
    """One of the blue shields as it was of old, with eleven dots. 17 wide, 24 high."""
    return path("M-8.500 -12H8.500V0C8.500 5 4 9.500 0 12C-4 9.500 -8.500 5 -8.500 0z", B, width=.6) + "".join(circle(x, y, 1.400, S, .3, BLACK) for y, xs in ((-9, (-5, 0, 5)), (-5, (-2.500, 2.500)), (-1, (-5, 0, 5)), (3, (-2.500, 2.500)), (7, (0,))) for x in xs)


def old_sword():
    """A sword of the 17th century with a small cup and a bent guard, its point up. 24 wide, 100 high."""
    out = path("M0 -50L3.200 -44L2.800 24H-2.800L-3.200 -44z", S, width=.6) + path("M0 -46V22", line="#8a9099", width=.4)
    out = group(out, 0, 0) + path("M-11 30C-11 24 -4 23.500 0 23.500C4 23.500 11 24 11 30C7 31.500 -7 31.500 -11 30z", G, width=.6) + path("M-13 22.500C-15.500 22.500 -15.500 26.500 -13 26.500H13C15.500 26.500 15.500 22.500 13 22.500z", G, width=.6)
    out += path("M-1.900 31H1.900L2.500 38L1.900 45H-1.900L-2.500 38z", G, width=.55) + path("M-2.200 34L2.200 35.500M-2.400 37L2.400 38.500M-2.200 40L2.200 41.500", line=ink(G), width=.45)
    return out + circle(0, 48, 3.200, G, .6, BLACK) + path("M-8 27.500Q0 30 8 27.500", line=ink(G), width=.45)


def saltire(fill, broad, edge=None):
    """From corner to corner of a shield, with edges of another colour."""
    def cross(w, width):
        a = w / 2 * 1.380
        return path(f"M{f(50 - 0)} {f(57 - a)}L{f(100 + 9)} {f(57 - a - 68)}L{f(109 + a * .87)} {f(-11)}L{f(50 + a * .87)} 57L{f(109 + a * .87)} 125L109 {f(125 + a)}L50 {f(57 + a)}L-9 {f(125 + a)}L{f(-9 - a * .87)} 125L{f(50 - a * .87)} 57L{f(-9 - a * .87)} -11L-9 {f(-11 - a)}z", fill if w == broad else edge, width=width)
    return (cross(broad + 6, .5) if edge else "") + cross(broad, .5)


def bend(fill, broad, wavy=False):
    """From the top left to the foot at the right, straight or in waves, around 0, 0."""
    if wavy:
        one = path(ripple(-broad / 2, 5, 2.500, -85, 85) + ripple(broad / 2, 5, 2.500, -85, 85, False, True) + "z", fill, width=.6)
    else:
        one = path(f"M-90 {-broad / 2}H90V{broad / 2}H-90z", fill, width=.6)
    return turned(one, 45 if not wavy else 44)


def templar(fill, less=0):
    """A long cross whose ends spread. less: how much smaller on every side."""
    a, b, c = 6 - less * .85, 11 - less * .85, 50 - less
    side = 40 - less
    return path(f"M{-b} {-c}H{b}Q{a} {-c + 12} {a} {-c + 26}V{-a - 6}H{side - 16}Q{side - 6} {-a - 6} {side} {-b - 6}V{b - 6}Q{side - 6} {a - 6} {side - 16} {a - 6}H{a}V{c - 26}Q{a} {c - 12} {b} {c}H{-b}Q{-a} {c - 12} {-a} {c - 26}V{a - 6}H{-side + 16}Q{-side + 6} {a - 6} {-side} {b - 6}V{-b - 6}Q{-side + 6} {-a - 6} {-side + 16} {-a - 6}H{-a}V{-c + 26}Q{-a} {-c + 12} {-b} {-c}z", fill, BLACK, .5)


def sugar_white():
    """A loaf of sugar, white, on a chief. 18 wide, 24 high."""
    return path("M-8.500 12C-8.500 0 -4 -9 0 -12.500C4 -9 8.500 0 8.500 12z", S, width=.7) + path("M-4 6C-3.500 0 -2 -4 -.5 -7", line="#8a9099", width=.4)


def ox_face():
    """The head of a black bull with great red horns, as in the arms of Uri but with our own strokes. 60 wide, 62 high."""
    out = ""
    for s in (-1, 1):
        out += path(f"M{s * 10} -11C{s * 19} -12 {s * 27} -17 {s * 26} -25C{s * 25} -30 {s * 20} -30.500 {s * 17.500} -31.500C{s * 16.500} -34 {s * 18} -36.500 {s * 19} -39C{s * 14} -36 {s * 11.500} -31.500 {s * 13.500} -28C{s * 15.500} -25.500 {s * 19} -25 {s * 18.500} -22.500C{s * 17.500} -19 {s * 12} -19 {s * 7} -19z", R, width=.7)
        out += path(f"M{s * 11} -10C{s * 17} -14 {s * 24} -14 {s * 31} -12C{s * 29} -10 {s * 28} -7.500 {s * 25} -6L{s * 23.500} -3.500L{s * 21.500} -4.500L{s * 19.500} -2L{s * 17.500} -4L{s * 12} -3z", K, "#aeb3bd", .5) + path(f"M{s * 15} -9.500Q{s * 21} -12 {s * 27} -10.800M{s * 15} -7.500Q{s * 20} -8.500 {s * 23.500} -7.500", line="#b98a2e", width=.8)
    edge = [(0, -19.500), (4, -20.500), (8, -18.500), (12, -18.500), (12.500, -13), (13.500, -9), (12.500, -5), (14, -1), (12, 2), (12.500, 6), (10, 9), (10.500, 13), (8.500, 15), (9.500, 20), (8.500, 26), (4, 29), (0, 30)]
    out += path("M" + "L".join(f"{x} {y}" for x, y in edge + [(-x, y) for x, y in edge[-2:0:-1]]) + "z", K, "#aeb3bd", .5)
    out += "".join(path(d_, line=G, width=.75) for d_ in ("M-6 -12Q0 -13.500 6 -12M-8.500 -13Q-2 -8 -1.500 0Q-2.500 10 -6.500 16M8.500 -13Q2 -8 1.500 0Q2.500 10 6.500 16M-6 -11.500Q-2.500 -7 0 -1Q2.500 -7 6 -11.500", "M-7 25Q0 20.500 7 25M-6.500 18Q0 15.500 6.500 18M-10 3Q-8 8 -8 13M10 3Q8 8 8 13"))
    for s in (-1, 1):
        out += path(f"M{s * 11} -5.500Q{s * 7} -7 {s * 4} -2Q{s * 8} 0 {s * 11} -5.500z", R, G, .5) + circle(s * 7.500, -3.700, 1, BLACK) + path(f"M{s * 6} 21.500Q{s * 3} 17.500 {s * 2.600} 21.500Q{s * 4} 23.500 {s * 6} 21.500z", K, G, .6)
    return out


def tied_spears():
    """Three black spears spread like a fan, bound with a red ribbon. 32 wide, 40 high."""
    one = path("M-.7 -10H.7V18H-.7z", K, width=.2) + path("M0 -20L4 -6L.7 -8.500H-.7L-4 -6z", K, width=.3)
    return "".join(turned(one, a, 0, 10) for a in (-28, 28, 0)).replace("translate(0 10)", "translate(0 0)") + group(bow(R, 1.300), 0, 4)


def sunburst(fill=G):
    """Rays of gold, in turn straight and like flames. 100 across."""
    out = ""
    for i in range(32):
        ray = path("M-1.500 -26L0 -48L1.500 -26z", fill, width=.35) if i % 2 else path("M-2.200 -26C-4.500 -33 .5 -36 -2 -42C-2.500 -45 -1 -47.500 .5 -50C.2 -46 3.500 -43 1.800 -38C.5 -34.500 4 -32 2.200 -26z", fill, width=.35)
        out += turned(ray, 11.250 * i)
    return out


def castle_for_lady():
    """Two high towers and between them a lower one on which she stands. 64 wide, 62 high."""
    out = turret(-22, -2, -58, 16, G, B, 4, True, 1.150, 4, windows=((.62, 3.500, 8),)) + turret(22, -2, -58, 16, G, B, 4, True, 1.150, 4, windows=((.62, 3.500, 8),))
    out += path("M-14 -2V-18" + teeth(-14, 14, -18, 5, 3) + "V-2z", G, width=.6) + courses(-14, 14, -17, -2, G)
    out += turret(0, -2, -32, 15, G, None, 4, True, 1.150, 4) + rect(-31, -2, 62, 4, G, .6)
    return out + "".join(gate(x, 2, 11, 16, B, pointed=True) for x in (-22, 0, 22))


def white_lady():
    """Our Lady, all in white, her hands together. 30 wide, 64 high."""
    line = "#4a5266"
    out = piece(S, [(-7, -52), (-10, -42), (-12, -28), (-13.500, -10), (-13, 0)], [(-13, 0), (-6, 1.500), (1, .5), (7, 2), (13, .5)], [(13, .5), (13.500, -12), (12, -30), (10, -42), (7, -52)], [(7, -52), (0, -61.500), (-7, -52)], width=.6)
    out += fig.face(0, -52, 1.100) + piece(S, [(-4.500, -46), (-4.700, -54), (0, -60.800), (4.700, -54), (4.500, -46)], [(4.500, -46), (3.200, -53), (0, -56.500), (-3.200, -53), (-4.500, -46)], width=.45)
    out += path("M-1.900 -30C-2.100 -34 -1 -38 0 -40C1 -38 2.100 -34 1.900 -30z", SKIN, width=.4) + path("M0 -39V-30", line=BLACK, width=.3)
    return out + strokes([(-5, -45), (-8, -36), (-2, -30)], [(5, -45), (8, -36), (2, -30)], [(-9, -38), (-9.500, -22), (-11, -3)], [(-2, -28), (-6, -16), (-5, 0)], [(2, -28), (4, -18), (0, 0)], [(9, -38), (8, -24), (-3, -8)], [(11, -28), (7, -16), (0, -6)], [(11.500, -16), (8, -8), (6, 1)], line=line, width=.45)


def saint_paul():
    """In green under a purple mantle, a long sword and a gold book. 32 wide, 66 high."""
    out = group(halo(8.500, G), -1, -53)
    out += piece(V, [(-8, -41), (-10, -24), (-11, -4), (-9, 0)], [(-9, 0), (0, 1), (9, -1)], [(9, -1), (9, -22), (7, -41)], [(7, -41), (0, -44), (-8, -41)], width=.55)
    out += piece(P, [(3, -43.500), (9, -41), (13, -30), (14, -14), (12, -2)], [(12, -2), (6, -3), (-2, -5)], [(-2, -5), (-3, -16), (1, -28), (3, -43.500)], width=.55) + piece(P, [(12, -30), (6, -21), (-4, -14), (-8, -3)], [(-8, -3), (0, -5.500), (8, -4)], [(8, -4), (14, -16), (12, -30)], width=.5)
    out += strokes([(3.200, -43), (.8, -28), (-3.300, -15)], [(12, -30), (6, -21), (-4, -14), (-8, -3), (0, -5.500), (12, -2.500)], line=G, width=.9) + strokes([(8, -38), (10, -28), (6, -20)], [(10, -18), (6, -10), (3, -5)], line=light(P), width=.45)
    out += fig.face(-1, -52.500, 1.100) + piece("#1d130c", [(-5, -51), (-5.200, -57), (-1, -60.500), (3.200, -57), (3, -51)], [(3, -51), (1.800, -55.500), (-3.800, -55.500), (-5, -51)], width=.35) + piece("#1d130c", [(-4.700, -52), (-3, -49.800), (1, -49.800), (2.700, -52)], [(2.700, -52), (2.500, -46), (-1, -40), (-4.500, -46), (-4.700, -52)], width=.35)
    out += path("M3 -37L11 -35.500L12.500 -25L4.500 -26.500z", G, width=.55) + path("M4.300 -35.300L5.500 -27.500", line=ink(G), width=.4) + piece(SKIN, [(3.500, -29), (7, -26), (11, -26)], [(11, -26), (9, -23.500), (5, -24.500), (3.500, -29)], width=.4)
    out += piece(V, [(-8, -40.500), (-13, -33), (-12, -29)], [(-12, -29), (-8, -30), (-4, -35), (-8, -40.500)], width=.5)
    sword_ = path("M-1.300 -24H1.300L1 2L0 6L-1 2z", S, width=.5) + path("M-6 -26.500H6V-24H-6z", S, width=.5) + path("M-1.200 -26.500V-33H1.200V-26.500z", S, width=.5) + circle(0, -34.500, 1.800, S, .5, BLACK)
    return out + group(sword_, -11, 0) + piece(SKIN, [(-13.500, -30.500), (-10, -31.500), (-8.300, -29)], [(-8.300, -29), (-10, -27), (-13, -27.500), (-13.500, -30.500)], width=.4)


def silva_porto():
    """Porto's arms below a lion, between two sides of blue."""
    sides = "".join(path(f"M{x} -2C{i} 20 {i} 70 {x2} 124H{o}V-2z", B, width=.7) for x, i, x2, o in ((-1, 19, 10, -4), (101, 81, 90, 104)))
    return arms("G wp", S, 5, "CIDADE DE SILVA PORTO", (lion(P, P), 50, 24, 48), rect(0, 50, 100, 74, B) + path("M0 50H100", width=.8),
                *[(quinas(1, True), x, 59, 15) for x in (31, 69)], (group(d.castle_of_porto(G, R), 0, 0), 50, 86, None, 47), (halo(9, G, 16), 50, 63, 29, 20), (d.bracket(G), 50, 82, 6), (fig.virgin_of_porto(), 50, 65, 27), waves(103, 3.500, [V, S, V, S, V, S], 1.200, 5, .35), sides)


def arms_of_angel():
    """Its sleeves and hands, which lie over the edge of the shield."""
    line, out = "#5a6070", ""
    for y, x1, y1 in ((78, -4, 82), (108, -2, 116)):
        out += path(f"M{x1 - 2} {y1 - 3}C{x1 + 3} {y1 - 5} {x1 + 8} {y1 - 6} {x1 + 13} {y1 - 7}C{x1 + 15} {y1 - 6} {x1 + 14} {y1 - 4.500} {x1 + 9} {y1 - 3}L{x1 + 14} {y1 - 2.500}C{x1 + 16} {y1 - 1} {x1 + 14} {y1} {x1 + 9} {y1}L{x1 + 12} {y1 + 1.500}C{x1 + 12} {y1 + 4} {x1 + 5} {y1 + 5} {x1 - 2} {y1 + 4}z", SKIN, width=.7)
        out += fig.piece(S, [(-30, y - 7), (-18, y - 4), (x1, y1 - 5)], [(x1, y1 - 5), (x1 + 2, y1), (x1, y1 + 5.500)], [(x1, y1 + 5.500), (-14, y1 + 10), (-26, y + 9)], [(-26, y + 9), (-31, y + 1), (-30, y - 7)], width=.8)
        out += strokes([(-24, y), (-14, y + 3), (x1 - 2, y1 - 1)], [(-24, y + 5), (-14, y1 + 5), (x1 - 4, y1 + 3)], line=line, width=.6) + path(f"M{x1 - .5} {y1 - 5}Q{x1 + 1.500} {y1} {x1 - .5} {y1 + 5.300}", line="#b98a10", width=1.800)
    return out


def crown_of_macau():
    """A royal crown without arches: five crosses on leaves that lean outwards, points between them, the inside to be seen. 132 wide, 60 high."""
    lines = "#3d3000"
    out = '<ellipse cx="0" cy="-3" rx="46" ry="9" fill="#8a6200" stroke="#16161a" stroke-width="1.200"/>' + path("".join(f"M{x} {f(5 - abs(x) * .05)}V{f(-9 + abs(x) * .08)}" for x in range(-42, 43, 4)), line=lines, width=.8)
    # the wall, wider above, its top line hangs between the leaves
    top = [(-66, -34), (-52, -19), (-36, -30), (-18, -17), (0, -28), (18, -17), (36, -30), (52, -19), (66, -34)]
    d_ = f"M-47 1L{top[0][0]} {top[0][1]}" + "".join(f"Q{(a[0] + b[0]) / 2} {max(a[1], b[1]) + 1} {b[0]} {b[1]}" for a, b in zip(top, top[1:])) + "L47 1Q0 21 -47 1z"
    out += path(d_, G, width=1.300)
    out += path("M-51 -10Q0 9 51 -10M-48.500 -3Q0 16.500 48.500 -3", line=K, width=1)
    for x, y, a, c in ((-36, -.8, 14, R), (-18, 3, 8, V), (0, 4.200, 0, R), (18, 3, -8, V), (36, -.8, -14, R)):
        out += turned(rect(-6, -2, 12, 4, c, .8, K), a, x, y)
    for x, y, a in ((-52, -20, -26), (-18, -18, -8), (18, -18, 8), (52, -20, 26)):
        out += turned(path("M-3 2L-1.500 -8H1.500L3 2z", G, width=.8) + circle(0, -10.500, 3, G, .9, K), a, x, y)
    leaf_ = path("M-4 6C-4 -2 -5 -6 -11 -7C-15 -8 -15.500 -14 -11.500 -15.500C-8.500 -16.500 -5.500 -14 -5 -11.500C-6 -17 -3 -22 0 -25C3 -22 6 -17 5 -11.500C5.500 -14 8.500 -16.500 11.500 -15.500C15.500 -14 15 -8 11 -7C5 -6 4 -2 4 6z", G, width=1.100) + path("M0 4V-19M-3 -4Q-6 -9 -10.500 -11.500M3 -4Q6 -9 10.500 -11.500", line=lines, width=.8)
    leaf_ += path("M-1.600 -23V-28H-6V-31.500H-1.600V-36H1.600V-31.500H6V-28H1.600V-23z", G, width=.9)
    for x, y, a, k in ((-65, -35, -38, .72), (65, -35, 38, .72), (-36, -31, -16, .92), (36, -31, 16, .92), (0, -28, 0, 1)):
        out += turned(group(leaf_, 0, 0, k), a, x, y)
    return out


import overseas_more
import territories

T.update(overseas_more.T)
T.update(territories.T)


if __name__ == "__main__":
    names, folder = json.loads((d.ROOT / "overseas.json").read_text()), d.ROOT / "towns-overseas"
    assert set(names) == set(T), set(names) ^ set(T)
    folder.mkdir(exist_ok=True)
    for code, draw in T.items():
        (folder / f"{code}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{d.W}" height="{d.H}" viewBox="0 0 {d.W} {d.H}">{draw()}</svg>\n')
        print(code, names[code]["name"])
