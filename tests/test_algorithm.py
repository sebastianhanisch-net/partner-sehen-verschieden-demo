"""Die Handtabelle des Spiels: jede Zeile selbst hingeschrieben, nicht aus dem Code."""

from fractions import Fraction as F

import psv_game as G


def test_gewinnregel():
    assert G.gewinnt(0, 0, 0, 0) and G.gewinnt(1, 1, 1, 0) and G.gewinnt(0, 1, 1, 1)
    assert not G.gewinnt(0, 1, 0, 0) and not G.gewinnt(1, 1, 1, 1)


def test_vier_lose_jedes_verliert_genau_eine_andere_lage():
    # (0,0) (0,1) (1,0) (1,1); True = gewonnen
    hand = [(True, True, True, False), (True, True, False, True), (True, False, True, True), (False, True, True, True)]
    assert [tuple(z[2] for z in G.zuege(p)) for p in G.LOS_PLAENE] == hand


def test_feste_plaene_acht_mit_drei_acht_mit_einer_lage():
    treffer = [sum(z[2] for z in G.zuege(p)) for p in G.FESTE_PLAENE]
    assert len(treffer) == 16 and treffer.count(3) == 8 and treffer.count(1) == 8


def test_huete_getrennt_gezogen():
    assert len(G.HUETE_PAARE) == 8
    assert G.anteile(G.zeilen("wuerfel")) == [F(3, 4), F(3, 4), F(1, 2), F(1, 2)]


def test_werte_der_vier_absprachen():
    assert G.sicherer_wert(G.anteile(G.zeilen("fest", 0))) == 0
    assert G.sicherer_wert(G.anteile(G.zeilen("wuerfel"))) == F(1, 2)
    assert G.anteile(G.zeilen("los")) == [F(3, 4)] * 4
    assert G.anteile(G.zeilen("nachricht")) == [F(1)] * 4


def test_eine_muenze_plus_wuerfel():
    h = F(1, 2)
    kopf = ((F(0), F(0)), (F(0), h))
    zahl = ((F(0), F(1)), (h, F(0)))
    assert [G.p_gewinn(*kopf, x, y) for x, y in G.LAGEN] == [1, h, 1, h]
    assert [G.p_gewinn(*zahl, x, y) for x, y in G.LAGEN] == [h, 1, h, 1]
    assert [(G.p_gewinn(*kopf, x, y) + G.p_gewinn(*zahl, x, y)) / 2 for x, y in G.LAGEN] == [F(3, 4)] * 4
