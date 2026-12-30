"""Konstanten: Absprachen, Farben und Presets."""

ABSPRACHEN = ("fest", "wuerfel", "los", "nachricht")
ABSPRACHE_NAMEN = {"fest": "Fester Plan", "wuerfel": "Jede zieht für sich", "los": "Gemeinsames Los", "nachricht": "Eine Nachricht"}
PLAN_ZAHL = 16
DEFAULT_ABSPRACHE, DEFAULT_PLAN = "fest", 0

FARBE_GEWONNEN = "#2F6B65"
FARBE_VERLOREN = "#B4553F"
FARBE_ANTEIL = "#8A8F98"
FARBE_GEGNER = "#E0A100"

PRESETS = {
    "Fester Plan": {"absprache": "fest", "plan": 0},
    "Jede zieht für sich": {"absprache": "wuerfel", "plan": 0},
    "Gemeinsames Los": {"absprache": "los", "plan": 0},
    "Eine Nachricht": {"absprache": "nachricht", "plan": 0},
}
PRESET_HELP = {
    "Fester Plan": "Beide gehen immer links. Der Gegner schaltet beide Lampen an: sicher gewonnen 0 %.",
    "Jede zieht für sich": "Jede Wache zieht ihre Regel aus dem eigenen Hut: sicher 50 %.",
    "Gemeinsames Los": "Vier Paare im gemeinsamen Hut: in jeder Lage 75 %.",
    "Eine Nachricht": "Wache 1 sagt ihre Lampe an: immer gewonnen, 100 %.",
}
