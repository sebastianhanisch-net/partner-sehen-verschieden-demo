"""Ränder: jeder feste Plan, jede Absprache, Gleichstände, unbekannte Eingaben, Permalink."""

from fractions import Fraction as F

import pytest

import psv_constants as C
import psv_evaluation as ev
import psv_game as G
import psv_presets as P


@pytest.mark.parametrize("plan_nr", range(16))
def test_jeder_feste_plan_hat_eine_verlorene_lage(plan_nr):
    e = ev.analyse("fest", plan_nr)
    assert e.wert == 0 and e.gegner and all(e.anteile[i] == 0 for i in e.gegner)


def test_gleichstand_alle_lagen():
    e = ev.analyse("los")
    assert e.gegner == [0, 1, 2, 3] and ev.lage_text(e) == "jede gleich gut"
    assert ev.analyse("nachricht").gegner == [0, 1, 2, 3]
    assert ev.analyse("wuerfel").gegner == [2, 3] and ev.lage_text(ev.analyse("wuerfel")) == "nur Lampe 1 an"


def test_leiter_ist_geordnet():
    werte = [max(ev.analyse("fest", i).wert for i in range(16)), ev.analyse("wuerfel").wert, ev.analyse("los").wert, ev.analyse("nachricht").wert]
    assert werte == [0, F(1, 2), F(3, 4), 1] and werte == sorted(werte)


def test_seiten_umbenennen_und_wachen_tauschen_aendert_keinen_wert():
    gespiegelt = [(1 - a, 1 - b) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))]
    for (a, b), (c, d) in zip(((0, 0), (0, 1), (1, 0), (1, 1)), gespiegelt):
        for x, y in G.LAGEN:
            assert G.gewinnt(a, b, x, y) == G.gewinnt(c, d, x, y) == G.gewinnt(b, a, y, x)


def test_unbekannte_absprache():
    with pytest.raises(ValueError):
        G.zeilen("keine")


def test_permalink_werte():
    plan = P.SETTING_SPECS["plan_wahl"]
    assert P.aus_adresszeile(plan, "99") == 15 and P.aus_adresszeile(plan, "-3") == 0 and P.aus_adresszeile(plan, "x") is None
    ab = P.SETTING_SPECS["absprache_wahl"]
    assert P.aus_adresszeile(ab, "los") == "los" and P.aus_adresszeile(ab, "LOS") is None


def test_presets_decken_die_absprachen_ab():
    assert [p["absprache"] for p in C.PRESETS.values()] == list(C.ABSPRACHEN)
    assert next(iter(C.PRESETS.values()))["absprache"] == C.DEFAULT_ABSPRACHE
    assert set(C.PRESET_HELP) == set(C.PRESETS)
