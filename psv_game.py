"""Das Spiel: Der Gegner schaltet zwei Lampen, Wache 1 sieht Lampe 1, Wache 2 sieht Lampe 2, beide stellen sich nach links (0) oder rechts (1).

Gewonnen ist die Runde, wenn beide auf derselben Seite stehen; brennen beide Lampen, müssen sie auf verschiedenen Seiten stehen.
Alles wird durch Aufzählen und mit Brüchen gerechnet."""

from fractions import Fraction as F
from itertools import product

LAGEN = ((0, 0), (0, 1), (1, 0), (1, 1))        # (Lampe 1, Lampe 2)
LAGE_NAMEN = ("beide aus", "nur Lampe 2 an", "nur Lampe 1 an", "beide an")
SEITE = ("links", "rechts")
PFEIL = ("←", "→")

# Eine Regel sagt, wohin eine Wache bei ausgeschalteter und bei brennender eigener Lampe geht
REGELN = {"L": (0, 0), "F": (0, 1), "G": (1, 0), "R": (1, 1)}
REGEL_NAMEN = {"L": "immer links", "F": "folgt der Lampe", "G": "gegen die Lampe", "R": "immer rechts"}

FESTE_PLAENE = tuple(product(REGELN, REGELN))   # 16 Paare (Regel Wache 1, Regel Wache 2)
LOS_PLAENE = (("L", "L"), ("F", "L"), ("L", "F"), ("F", "G"))
# „Jede zieht für sich“: dieselben Regeln gleich oft wie im Los, aber getrennt gezogen
HUT_1 = tuple(p[0] for p in LOS_PLAENE[:2])
HUT_2 = tuple(p[1] for p in LOS_PLAENE)
HUETE_PAARE = tuple(product(HUT_1, HUT_2))


def gewinnt(a, b, x, y):
    return (a ^ b) == (x & y)


def zuege(plan):
    """Je Lage (a, b, gewonnen) eines festen Plans (Regel Wache 1, Regel Wache 2)."""
    f, g = REGELN[plan[0]], REGELN[plan[1]]
    return [(f[x], g[y], gewinnt(f[x], g[y], x, y)) for x, y in LAGEN]


def zuege_nachricht():
    """Wache 1 sagt ihre Lampe an und geht links; Wache 2 geht rechts genau dann, wenn beide Lampen brennen."""
    return [(0, x & y, gewinnt(0, x & y, x, y)) for x, y in LAGEN]


def zeilen(absprache, plan_nr=0):
    """Zeilen des Bildes: Liste (Beschriftung, Züge je Lage). Alle Zeilen sind gleich wahrscheinlich."""
    if absprache == "fest":
        p = FESTE_PLAENE[plan_nr]
        return [(f"Wache 1 {REGEL_NAMEN[p[0]]} · Wache 2 {REGEL_NAMEN[p[1]]}", zuege(p))]
    if absprache == "wuerfel":
        return [(f"{i}. Wache 1 {REGEL_NAMEN[p[0]]} · Wache 2 {REGEL_NAMEN[p[1]]}", zuege(p)) for i, p in enumerate(HUETE_PAARE, 1)]
    if absprache == "los":
        return [(f"Los {i}: Wache 1 {REGEL_NAMEN[p[0]]} · Wache 2 {REGEL_NAMEN[p[1]]}", zuege(p)) for i, p in enumerate(LOS_PLAENE, 1)]
    if absprache == "nachricht":
        return [("Wache 1 sagt Lampe an, links · Wache 2 rechts, wenn beide an", zuege_nachricht())]
    raise ValueError(absprache)


def anteile(zeilen_liste):
    """Je Lage der Anteil der Zeilen, in denen die Runde gewonnen ist."""
    return [F(sum(z[i][2] for _, z in zeilen_liste), len(zeilen_liste)) for i in range(len(LAGEN))]


def sicherer_wert(anteile_je_lage):
    """Was das Team gegen einen Gegner sicher gewinnt, der den Plan kennt und die Lage wählt."""
    return min(anteile_je_lage)


def gegner_lagen(anteile_je_lage):
    """Alle Lagen mit dem kleinsten Anteil; der Gegner nimmt eine davon (im Text die erste)."""
    m = min(anteile_je_lage)
    return [i for i, a in enumerate(anteile_je_lage) if a == m]


def p_gewinn(u, v, x, y):
    """Eigene Würfel: Wache 1 geht bei Lampe x mit Wahrscheinlichkeit u[x] nach rechts, Wache 2 bei y mit v[y]."""
    gleich = u[x] * v[y] + (1 - u[x]) * (1 - v[y])
    return 1 - gleich if x & y else gleich
