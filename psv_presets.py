"""Permalink (Prüfen), Presets (Schnellstart in der Seitenleiste, aktives Preset hervorgehoben)."""

from dataclasses import dataclass

import streamlit as st

import psv_constants as C


@dataclass(frozen=True)
class SettingSpec:
    url_param: str
    caster: type
    default: object
    wahl: tuple

    @property
    def lo(self):
        return self.wahl[0]

    @property
    def hi(self):
        return self.wahl[-1]


SETTING_SPECS = {
    "absprache_wahl": SettingSpec("absprache", str, C.DEFAULT_ABSPRACHE, C.ABSPRACHEN),
    "plan_wahl": SettingSpec("plan", int, C.DEFAULT_PLAN, tuple(range(C.PLAN_ZAHL))),
}
PRESET_KEYS = {"absprache": "absprache_wahl", "plan": "plan_wahl"}


def init_session_state_defaults():
    for state_key, spec in SETTING_SPECS.items():
        if state_key not in st.session_state:
            st.session_state[state_key] = spec.default


def aus_adresszeile(spec, text):
    """Wert aus der Adresszeile: Zahlen werden auf die Grenzen begrenzt; Unbekanntes: None."""
    try:
        wert = spec.caster(text)
    except (ValueError, TypeError):
        return None
    if spec.caster is int:
        return min(spec.wahl, key=lambda w: (abs(w - wert), w))
    return wert if wert in spec.wahl else None


def load_permalink_settings():
    """Einmal je Sitzung: Werte aus der Adresszeile übernehmen."""
    if "permalink_loaded" in st.session_state:
        return
    qp = st.query_params
    for state_key, spec in SETTING_SPECS.items():
        if spec.url_param in qp:
            wert = aus_adresszeile(spec, qp[spec.url_param])
            if wert is not None:
                st.session_state[state_key] = wert
    st.session_state["permalink_loaded"] = True


def sync_query_params(values):
    """`values`: {state_key: aktueller Wert}; die Adresszeile spiegelt die Konfiguration."""
    try:
        for state_key, value in values.items():
            st.query_params[SETTING_SPECS[state_key].url_param] = str(value)
    except Exception:
        pass


def apply_preset(name):
    """Setzt JEDEN Regler: ein Preset ohne Eintrag für einen Regler meint dessen Standardwert."""
    for key, state_key in PRESET_KEYS.items():
        st.session_state[state_key] = C.PRESETS[name].get(key, SETTING_SPECS[state_key].default)


def aktives_preset():
    """Name des Presets, dessen Werte den aktuellen Einstellungen entsprechen, sonst None. Der Plan zählt nur beim festen Plan."""
    absprache = st.session_state.get("absprache_wahl", C.DEFAULT_ABSPRACHE)
    for name, preset in C.PRESETS.items():
        if preset["absprache"] != absprache:
            continue
        if absprache == "fest" and st.session_state.get("plan_wahl", C.DEFAULT_PLAN) != preset["plan"]:
            continue
        return name
    return None


def sidebar_presets():
    """Schnellstart oben in der Seitenleiste; das aktive Preset ist hervorgehoben."""
    st.header("🎯 Schnellstart")
    st.caption("Ein Beispiel laden:")
    aktiv = aktives_preset()
    for name in C.PRESETS:
        st.button(name, width="stretch", on_click=apply_preset, args=(name,), help=C.PRESET_HELP.get(name, ""), key=f"preset_{name}",
                  type="primary" if aktiv == name else "secondary")
