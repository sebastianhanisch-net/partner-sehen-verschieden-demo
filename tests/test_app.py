"""End-to-end mit Streamlits AppTest: Start, jedes Preset, jede Absprache, die 16 Pläne, Permalink, PDF."""

import os

import pytest
from streamlit.testing.v1 import AppTest

APP_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")
TIMEOUT = int(os.environ.get("APPTEST_TIMEOUT", "300"))  # unter Last (parallele Läufe) reichen 180 s nicht immer


def _app(**query) -> AppTest:
    at = AppTest.from_file(APP_PATH, default_timeout=TIMEOUT)
    for name, wert in query.items():
        at.query_params[name] = wert
    at.run()
    assert not at.exception, [str(e) for e in at.exception]
    return at


def _werte(at):
    return {m.label: m.value for m in at.metric}


def test_start_zeigt_den_festen_plan():
    at = _app()
    assert at.title[0].value.endswith("Jede sieht nur die Hälfte")
    assert _werte(at) == {"Sicher gewonnen": "0 %", "Lage des Gegners": "beide an"}
    assert len(at.get("plotly_chart")) == 1


@pytest.mark.parametrize("name,wert,lage", [
    ("Fester Plan", "0 %", "beide an"),
    ("Jede zieht für sich", "50 %", "nur Lampe 1 an"),
    ("Gemeinsames Los", "75 %", "jede gleich gut"),
    ("Eine Nachricht", "100 %", "jede gleich gut"),
])
def test_jedes_preset(name, wert, lage):
    at = _app()
    at.sidebar.button(key=f"preset_{name}").click().run()
    assert not at.exception
    assert _werte(at) == {"Sicher gewonnen": wert, "Lage des Gegners": lage}


def test_alle_festen_plaene():
    at = _app()
    for nr in range(16):
        at.sidebar.selectbox(key="plan_wahl").set_value(nr).run()
        assert not at.exception and _werte(at)["Sicher gewonnen"] == "0 %"


def test_plan_bleibt_beim_wechsel_der_absprache_erhalten():
    at = _app()
    at.sidebar.selectbox(key="plan_wahl").set_value(5).run()
    at.sidebar.radio(key="absprache_wahl").set_value("los").run()
    assert not at.sidebar.selectbox and not at.exception
    at.sidebar.radio(key="absprache_wahl").set_value("fest").run()
    assert at.sidebar.selectbox(key="plan_wahl").value == 5


def test_permalink():
    at = _app(absprache="nachricht", plan="3")
    assert _werte(at)["Sicher gewonnen"] == "100 %"
    at = _app(absprache="fest", plan="99")
    assert at.sidebar.selectbox(key="plan_wahl").value == 15
    at = _app(absprache="quatsch", plan="x")
    assert at.sidebar.radio(key="absprache_wahl").value == "fest"


@pytest.mark.parametrize("absprache", ["fest", "wuerfel", "los", "nachricht"])
def test_pdf_je_absprache(absprache):
    at = _app(absprache=absprache)
    at.button(key="pdf_knopf").click().run()
    assert not at.exception and at.session_state["pdf"][0][:4] == b"%PDF"


def test_verdikt_und_formeln():
    at = _app()
    assert len(at.warning) == 1
    assert at.expander[-1].label == "📐 Mathematische Formulierung"
