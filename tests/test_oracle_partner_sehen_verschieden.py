"""Orakel: ein anderer Rechenweg als psv_game. Lineare Programme (scipy) über die Pläne gegen den Gegner, Raster über die Würfelpläne und
Zufallsmischungen mit SplitMix64."""

from fractions import Fraction as F
from itertools import product

import numpy as np
import pytest
from scipy.optimize import linprog

import psv_game as G
from psv_rng import SplitMix64

LAGEN = [(x, y) for x in (0, 1) for y in (0, 1)]


def _maximin(matrix):
    """matrix[p, l] = 1, wenn Plan p die Lage l gewinnt. Größter Wert v, den eine Mischung in jeder Lage erreicht."""
    n, m = matrix.shape
    c = np.zeros(n + 1)
    c[-1] = -1
    a_ub = np.hstack([-matrix.T, np.ones((m, 1))])
    res = linprog(c, A_ub=a_ub, b_ub=np.zeros(m), A_eq=[[1] * n + [0]], b_eq=[1], bounds=[(0, None)] * n + [(None, None)], method="highs")
    return res.x[-1]


def test_lp_ueber_die_16_festen_plaene():
    plaene = list(product(product((0, 1), repeat=2), repeat=2))
    matrix = np.array([[((f[x] ^ g[y]) == (x & y)) for x, y in LAGEN] for f, g in plaene], dtype=float)
    assert _maximin(matrix) == pytest.approx(0.75, abs=1e-9)
    assert max(matrix.sum(axis=1)) == 3


def test_lp_mit_nachricht():
    """Wache 2 entscheidet aus (eigene Lampe, Nachricht); Wache 1 sendet ihre Lampe und wählt ihre Seite aus der Lampe."""
    plaene = [(f, g) for f in product((0, 1), repeat=2) for g in product((0, 1), repeat=4)]
    matrix = np.array([[((f[x] ^ g[2 * y + x]) == (x & y)) for x, y in LAGEN] for f, g in plaene], dtype=float)
    assert _maximin(matrix) == pytest.approx(1.0, abs=1e-9)


def test_raster_ueber_eigene_wuerfel():
    raster = [F(i, 8) for i in range(9)]
    beste = F(0)
    for u0, u1, v0, v1 in product(raster, repeat=4):
        u, v = (u0, u1), (v0, v1)
        werte = []
        for x, y in LAGEN:
            gleich = u[x] * v[y] + (1 - u[x]) * (1 - v[y])
            werte.append(1 - gleich if x and y else gleich)
        beste = max(beste, min(werte))
    assert beste == F(1, 2)


def test_zufaellige_mischungen_bleiben_unter_dem_gemeinsamen_los():
    rng = SplitMix64(7)
    for _ in range(200):
        gewichte = [rng.next_u64() % 1000 + 1 for _ in G.FESTE_PLAENE]
        anteil = [F(sum(g for g, p in zip(gewichte, G.FESTE_PLAENE) if G.zuege(p)[i][2]), sum(gewichte)) for i in range(4)]
        assert min(anteil) <= F(3, 4)


def test_ausgewuerfelte_lampen_formel():
    """Jede Lampe brennt mit Wahrscheinlichkeit q: bester fester Plan max(1 - q², 1 - (1 - q)²), auch als Aufzählung."""
    for k in range(11):
        q = F(k, 10)
        pr = [(q if x else 1 - q) * (q if y else 1 - q) for x, y in LAGEN]
        best = max(sum(p for p, z in zip(pr, G.zuege(pl)) if z[2]) for pl in G.FESTE_PLAENE)
        assert best == max(1 - q * q, 1 - (1 - q) ** 2), q
