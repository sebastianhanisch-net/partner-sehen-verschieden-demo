"""Die Zahlen aus README, App-Texten und Hilfetexten, nachgerechnet."""

import re
import subprocess
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import psv_constants as C
import psv_evaluation as ev
import psv_game as G

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
APP = (ROOT / "app.py").read_text(encoding="utf-8")


def test_ergebnistabelle():
    soll = {"fester Plan": "0", "jede würfelt für sich": "1/2", "gemeinsames Los": "3/4", "eine Nachricht (mit oder ohne Los)": "1"}
    feste = max(ev.analyse("fest", i).wert for i in range(16))
    ist = {"fester Plan": feste, "jede würfelt für sich": ev.analyse("wuerfel").wert, "gemeinsames Los": ev.analyse("los").wert,
           "eine Nachricht (mit oder ohne Los)": ev.analyse("nachricht").wert}
    for name, wert in soll.items():
        assert f"| {name} | {wert} |" in README
        assert ist[name] == F(wert)


def test_nachricht_in_beide_richtungen_und_mit_los():
    assert all(G.gewinnt(0, x & y, x, y) for x, y in G.LAGEN)
    assert all(G.gewinnt(x & y, 0, x, y) for x, y in G.LAGEN)


def test_sechzehn_plaene_acht_mal_drei_acht_mal_eine():
    t = [sum(z[2] for z in G.zuege(p)) for p in G.FESTE_PLAENE]
    assert (len(t), t.count(3), t.count(1)) == (16, 8, 8)
    assert "16 Pläne" in README and "8 gewinnen 3 der 4 Lagen, 8 gewinnen 1" in README


def test_acht_paare_bild_eigene_wuerfel():
    anteile = G.anteile(G.zeilen("wuerfel"))
    assert [str(a) for a in anteile] == ["3/4", "3/4", "1/2", "1/2"] and "3/4, 3/4, 1/2, 1/2" in README
    # dieselben Regeln gleich oft wie im Los
    for wache in (0, 1):
        for regel in G.REGELN:
            assert F(sum(p[wache] == regel for p in G.HUETE_PAARE), 8) == F(sum(p[wache] == regel for p in G.LOS_PLAENE), 4)


def test_eine_muenze_ohne_eigene_wuerfel_genuegt_nicht():
    """Zwei feste Pläne, Münze mit beliebigem Gewicht p (Raster 1/100): nie 3/4 in jeder Lage."""
    for p1, p2 in product(G.FESTE_PLAENE, repeat=2):
        w1 = [z[2] for z in G.zuege(p1)]
        w2 = [z[2] for z in G.zuege(p2)]
        for k in range(101):
            q = F(k, 100)
            assert min(q * a + (1 - q) * b for a, b in zip(w1, w2)) < F(3, 4)


def test_hoert_der_gegner_das_los_bleiben_hoechstens_die_eigenen_wuerfel():
    assert all(min(sum([z[2]]) for z in G.zuege(p)) == 0 for p in G.LOS_PLAENE)
    assert ev.analyse("wuerfel").wert == F(1, 2)
    assert "höchstens die 50 %" in APP and "höchstens die 1/2" in README


def test_gewuerfelte_lampen():
    q = F(1, 2)
    best = max(sum((q if x else 1 - q) * (q if y else 1 - q) for (x, y), z in zip(G.LAGEN, G.zuege(p)) if z[2]) for p in G.FESTE_PLAENE)
    assert best == F(3, 4) and "3 von 4 Runden" in APP and "Bei q = 1/2 sind das 3/4" in README


def test_gleichverteilung_ist_die_schlechteste():
    M, kleinst, wo = 12, F(1), None
    for a in range(M + 1):
        for b in range(M + 1 - a):
            for c in range(M + 1 - a - b):
                pr = (F(a, M), F(b, M), F(c, M), F(M - a - b - c, M))
                w = max(sum(p for p, z in zip(pr, G.zuege(pl)) if z[2]) for pl in G.FESTE_PLAENE)
                if w < kleinst:
                    kleinst, wo = w, pr
    assert kleinst == F(3, 4) and wo == (F(1, 4),) * 4 and "Schritt 1/12" in README


def test_hilfetexte_der_presets():
    for name, preset in C.PRESETS.items():
        wert = ev.prozent(ev.analyse(preset["absprache"], preset["plan"]).wert)
        assert wert in C.PRESET_HELP[name], (name, wert)
    assert ev.analyse("fest", 0).gegner == [3]                    # beide Lampen an
    assert G.FESTE_PLAENE[0] == ("L", "L")


def test_testzahl_in_der_readme():
    aus = subprocess.run([sys.executable, "-m", "pytest", "tests", "--collect-only", "-q", "-p", "no:cacheprovider"], cwd=ROOT,
                         capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL).stdout
    anzahl = int(re.search(r"(\d+) tests collected", aus).group(1))
    assert f"{anzahl} Tests (`pytest --collect-only -q tests`)" in README
