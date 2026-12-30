"""Werte je Einstellung und Verdikte als reine Funktionen."""

from dataclasses import dataclass
from fractions import Fraction

import psv_constants as C
import psv_game as G


@dataclass(frozen=True)
class Ergebnis:
    absprache: str
    plan_nr: int
    zeilen: list
    anteile: list
    wert: Fraction
    gegner: list        # Indizes der Lagen mit dem kleinsten Anteil


def analyse(absprache, plan_nr=0):
    z = G.zeilen(absprache, plan_nr)
    a = G.anteile(z)
    return Ergebnis(absprache, plan_nr, z, a, G.sicherer_wert(a), G.gegner_lagen(a))


def prozent(wert):
    """Anteil als Prozentzahl mit Leerzeichen: 0 %, 50 %, 75 %, 100 %."""
    return f"{float(wert) * 100:.0f} %"


def lage_text(e):
    """Die Lage, die der Gegner nimmt (bei Gleichstand die erste); bei lauter gleichen Anteilen: jede."""
    if len(e.gegner) == len(G.LAGEN):
        return "jede gleich gut"
    return G.LAGE_NAMEN[e.gegner[0]]


def verdict_absprache(e):
    """(Art, Text) zur gewählten Absprache."""
    if e.absprache == "fest":
        return "warning", (
            f"Dieser feste Plan verliert in der Lage **{G.LAGE_NAMEN[e.gegner[0]]}**. Der Gegner kennt den Plan und wählt genau diese Lage: sicher gewonnen "
            f"**{prozent(e.wert)}**. Keiner der {C.PLAN_ZAHL} festen Pläne gewinnt alle vier Lagen."
        )
    if e.absprache == "wuerfel":
        return "info", (
            f"Sicher gewonnen **{prozent(e.wert)}**. In den Hüten liegen dieselben Regeln gleich oft wie beim gemeinsamen Los, aber jede Wache zieht "
            "getrennt: Alle acht Paare kommen vor, auch die schlechten. Mehr als 50 % erreicht das Team mit eigenen Würfeln nicht."
        )
    if e.absprache == "los":
        return "success", (
            f"Sicher gewonnen **{prozent(e.wert)}**: Jede Lage wird von genau einem der vier Lose verloren. Mit gewöhnlichem Zufall geht ohne Nachricht nicht mehr, denn würfelt "
            "der Gegner die vier Lagen gleich oft, gewinnt kein fester Plan mehr als drei davon."
        )
    return "success", (
        f"Sicher gewonnen **{prozent(e.wert)}**, ganz ohne Los. Ein Bit genügt hier, weil es alles enthält, was die andere Wache wissen muss."
    )


def verdict_leiter(e):
    """Vergleich mit den anderen Absprachen, in einem Satz."""
    stufen = {a: analyse(a).wert for a in ("wuerfel", "los", "nachricht")}
    feste = max(analyse("fest", nr).wert for nr in range(C.PLAN_ZAHL))
    teile = [("fester Plan", feste), ("jede zieht für sich", stufen["wuerfel"]), ("gemeinsames Los", stufen["los"]), ("eine Nachricht", stufen["nachricht"])]
    text = " · ".join(f"{name} {prozent(w)}" for name, w in teile)
    return "Die Leiter der Absprachen (sicher gewonnen): " + text + "."
