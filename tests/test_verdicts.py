"""Verdikte: Art und Zahl im Text je Absprache."""

import psv_evaluation as ev


def test_prozent():
    from fractions import Fraction as F

    assert [ev.prozent(F(a, 4)) for a in range(5)] == ["0 %", "25 %", "50 %", "75 %", "100 %"]


def test_fester_plan_warnt_und_nennt_die_lage():
    art, text = ev.verdict_absprache(ev.analyse("fest", 0))
    assert art == "warning" and "beide an" in text and "**0 %**" in text


def test_wuerfel():
    art, text = ev.verdict_absprache(ev.analyse("wuerfel"))
    assert art == "info" and "**50 %**" in text and "acht Paare" in text


def test_los():
    art, text = ev.verdict_absprache(ev.analyse("los"))
    assert art == "success" and "**75 %**" in text


def test_nachricht():
    art, text = ev.verdict_absprache(ev.analyse("nachricht"))
    assert art == "success" and "**100 %**" in text and "ohne Los" in text


def test_leiter():
    assert ev.verdict_leiter(ev.analyse("los")).endswith("fester Plan 0 % · jede zieht für sich 50 % · gemeinsames Los 75 % · eine Nachricht 100 %.")
