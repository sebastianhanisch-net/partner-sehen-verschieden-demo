"""Jede sieht nur die Hälfte - interaktive Konzept-Demo
Sebastian Hanisch - Operations Research und Machine Learning

Zwei Wachen sehen je nur eine von zwei Lampen und sollen sich nach der Regel des CHSH-Spiels aufstellen. Was holt das Team mit einem festen Plan, mit eigenen
Würfeln, mit einem gemeinsamen Los und mit einer Nachricht?

Lauffähig mit: streamlit run app.py
"""

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import modul_frisch

modul_frisch.aktualisieren(__file__)

import streamlit as st

import psv_constants as C
import psv_evaluation as ev
import psv_game as G
from psv_layout import dunkles_design, kopf_css
from psv_pdf_export import bericht
from psv_presets import (
    init_session_state_defaults,
    load_permalink_settings,
    sidebar_presets,
    sync_query_params,
)
from psv_visualization import figur

modul_frisch.aktualisieren(__file__)

st.set_page_config(page_title="Jede sieht nur die Hälfte – Sebastian Hanisch", layout="wide")


def _zeige(v):
    art, text = v
    getattr(st, art)(text)


# Fester Kopf: nur der Titel bleibt beim Scrollen oben (Stylesheet in psv_layout.py).
st.html(kopf_css(dunkles_design()))
with st.container(key="kopf"):
    st.title("💡 Jede sieht nur die Hälfte")
st.markdown(
    """
Ein **Gegner** schaltet zwei **Lampen** an oder aus. **Wache 1** sieht nur Lampe 1, **Wache 2** nur Lampe 2. Dann stellen sich beide gleichzeitig nach links
oder rechts. Die Runde ist **gewonnen**, wenn beide auf **derselben Seite** stehen; brennen **beide** Lampen, müssen sie auf **verschiedenen** Seiten stehen.
Der Gegner kennt den Plan des Teams, aber weder ein Los noch die Würfe. Die Geschichte ist erfunden; die Gewinnregel ist die des CHSH-Spiels und trennt die vier Arten der Absprache.
"""
)

with st.expander("So funktioniert das Spiel", expanded=True):
    st.markdown(
        """
1. **Vorher** spricht sich das Team ab: ein fester Plan, eigene Hüte, ein gemeinsamer Hut oder eine Nachricht.
2. **Dann** schaltet der Gegner die Lampen. Er kennt die Absprache und wählt die Lage, in der das Team am seltensten gewinnt.
3. **Regeln der Wachen:** „immer links“, „immer rechts“, „folgt der Lampe“ (aus: links, an: rechts) oder „gegen die Lampe“ (aus: rechts, an: links).
4. **Gezählt wird**, was das Team **sicher** gewinnt: der kleinste Anteil über die vier Lagen.
        """
    )

st.caption("🔗 Die Adresszeile oben spiegelt Ihre aktuelle Konfiguration wider – einfach kopieren, um ein Szenario zu teilen.")

load_permalink_settings()
init_session_state_defaults()

with st.sidebar:
    sidebar_presets()  # Schnellstart oben, das aktive Preset ist hervorgehoben
    st.header("⚙️ Wie sprecht ihr euch ab?")
    absprache = st.radio("Absprache", C.ABSPRACHEN, key="absprache_wahl", format_func=C.ABSPRACHE_NAMEN.get)
    if absprache == "fest":
        plan_nr = st.selectbox(
            "Welcher feste Plan", tuple(range(C.PLAN_ZAHL)), key="plan_wahl",
            format_func=lambda i: f"{i + 1}. Wache 1 {G.REGEL_NAMEN[G.FESTE_PLAENE[i][0]]}, Wache 2 {G.REGEL_NAMEN[G.FESTE_PLAENE[i][1]]}",
        )
    else:
        st.session_state["plan_wahl"] = st.session_state["plan_wahl"]     # Plan behalten, solange die Auswahl verborgen ist
        plan_nr = st.session_state["plan_wahl"]

sync_query_params({"absprache_wahl": absprache, "plan_wahl": int(plan_nr)})

e = ev.analyse(absprache, int(plan_nr))

# --- Ergebnis ------------------------------------------------------------------------------------------------------------------------------

st.markdown("## 🎯 Was gewinnt das Team sicher?")
spalten = st.columns(2)
spalten[0].metric("Sicher gewonnen", ev.prozent(e.wert), help="Der kleinste Anteil über die vier Lagen: so viel holt das Team gegen einen Gegner, der den Plan kennt.")
spalten[1].metric("Lage des Gegners", ev.lage_text(e), help="Die Lage mit dem kleinsten Anteil; gleichauf liegende sind alle umrandet. Genannt ist die erste, bei Gleichstand aller vier „jede gleich gut“.")

st.plotly_chart(figur(e), width="stretch", key="bild_lagen")
if absprache == "wuerfel":
    st.caption("Jede Zeile ist ein gleich wahrscheinliches Paar „Hut 1 × Hut 2“: Wache 1 zieht „immer links“ oder „folgt der Lampe“, Wache 2 zieht aus vier "
               "Zetteln (zweimal „immer links“, einmal „folgt“, einmal „gegen“). Umrandet: die Lagen, die der Gegner wählen kann.")
elif absprache == "los":
    st.caption("Das Team wählt, welche vier Paare im Hut liegen, und beide sehen dasselbe Los. In jeder Zeile und jeder Spalte genau ein rotes Feld.")
else:
    st.caption("Eine Zeile: Der Plan ist festgelegt. Umrandet: die Lagen, die der Gegner wählen kann.")
st.caption("W1, W2: Wache 1, Wache 2. In jedem Feld stehen die Pfeile für W1 und W2 (← links, → rechts), dahinter ✓ gewonnen oder ✗ verloren.")
pdf_bereich = st.container()

verdikt = ev.verdict_absprache(e)
_zeige(verdikt)
leiter = ev.verdict_leiter(e)
st.markdown(leiter)

with pdf_bereich:
    stand = (absprache, int(plan_nr))
    if st.button("📄 PDF erzeugen", key="pdf_knopf"):
        zeilen = [("Absprache", C.ABSPRACHE_NAMEN[absprache])]
        zeilen += [(name, ", ".join(f"{G.LAGE_NAMEN[i]}: {'gewonnen' if z[2] else 'verloren'}" for i, z in enumerate(zuege))) for name, zuege in e.zeilen]
        zeilen += [("Sicher gewonnen", ev.prozent(e.wert)), ("Lage des Gegners", ev.lage_text(e))]
        st.session_state["pdf"] = (bericht("Jede sieht nur die Hälfte", zeilen, [verdikt[1], leiter]), stand)
    if st.session_state.get("pdf", (None, None))[1] == stand:
        st.download_button("⬇️ PDF herunterladen", st.session_state["pdf"][0], file_name="jede-sieht-nur-die-haelfte.pdf", mime="application/pdf", key="pdf_laden")

st.markdown("---")

st.markdown(
    "**Und wenn niemand die Lampen mit Absicht schaltet?** Brennt jede Lampe unabhängig von der anderen in der Hälfte der Runden, gewinnt schon ein fester Plan 3 von 4 Runden; "
    "ein gemeinsames Los bringt dann nichts. Das ist das Spiel aus der [CHSH-Demo](https://sebastianhanisch-chsh-spiel-demo.streamlit.app/); "
    "dort wird auch untersucht, was über geteilten Zufall hinaus möglich ist."
)

st.markdown("---")

# --- Grenzen -------------------------------------------------------------------------------------------------------------------------------

st.subheader("🚧 Wo die Annahmen enden")
st.markdown(
    """
| Annahme | Was passiert, wenn sie verletzt ist |
|---|---|
| Die Gewinnregel ist die des CHSH-Spiels | Sie trennt die vier Absprachen. Aus den Zahlen folgt nichts für andere Regeln. |
| Zwei Wachen, zwei Lampen, zwei Seiten, eine Runde | Für mehr Lagen oder Seiten ist nichts gerechnet. |
| Die Nachricht ist genau ein Bit, immer gesendet, unverfälscht | Von einer vorher festgelegten Wache, nach dem Blick auf die eigene Lampe, ohne Antwort. Schweigen als zweites Zeichen ist nicht erlaubt. |
| „Eine Nachricht gewinnt immer“ | Gilt für diese Regel, weil ein Bit hier alles enthält, was die andere Wache wissen muss. |
| Der Gegner kennt weder Los noch Würfe | Hört er das Los, bleiben ohne Nachricht höchstens die 50 % der eigenen Würfel. |
| Ob der Gegner die Nachricht hört | Das ändert hier nichts, denn nach der Nachricht tut er nichts mehr. |
"""
)

st.markdown("Weiterlesen: [Zwei Wachen](https://sebastianhanisch-zwei-wachen-demo.streamlit.app/) (beide sehen dasselbe) und "
            "[Wer sieht welchen Würfel?](https://sebastianhanisch-wer-sieht-den-wuerfel-demo.streamlit.app/) (verschieden ist dort die Sicht auf den Zufall).")

st.markdown("---")

with st.expander("📐 Mathematische Formulierung"):
    st.markdown(
        r"""
**Lesehilfe.** Jede Wache übersetzt „was ich sehe“ in „wohin ich gehe“. Die Zahl, um die es geht, ist der kleinste Gewinnanteil über die vier Lagen,
die der Gegner wählen kann.

| Zeichen | Bedeutung |
|---|---|
| $x, y \in \{0, 1\}$ | Lampe 1, Lampe 2 (1 = brennt); $x$ sieht nur Wache 1, $y$ nur Wache 2 |
| $a, b \in \{0, 1\}$ | Seite von Wache 1 bzw. 2 (0 = links, 1 = rechts) |
| $\oplus$ | ungleich: $a \oplus b = 1$, wenn die Seiten verschieden sind |
| $\wedge$ | und: $x \wedge y = 1$ nur, wenn beide Lampen brennen |

**Gewonnen**, wenn $a \oplus b = x \wedge y$. Gesucht ist der größte Wert $\min_{x,y} P(\text{gewonnen} \mid x, y)$.

**Fester Plan:** $a = f(x)$, $b = g(y)$. Es gibt $4 \cdot 4 = 16$ Pläne; 8 gewinnen drei Lagen, 8 eine, keiner alle vier. Wert $0$.

**Eigene Würfel:** Wache 1 geht bei $x$ mit Wahrscheinlichkeit $u_x$ nach rechts, Wache 2 bei $y$ mit $v_y$. Setze $A_x = 1 - 2u_x$, $B_y = 1 - 2v_y$. Dann ist die
Gewinnwahrscheinlichkeit $(1 + A_x B_y)/2$, bei $x = y = 1$ $(1 - A_1 B_1)/2$. Lägen alle vier über $1/2$, hätten $B_0$, $B_1$ und $A_1$ das Vorzeichen von $A_0$,
also wäre $A_1 B_1 > 0$ und die vierte Zahl unter $1/2$. Widerspruch. Zwei faire Münzen erreichen in jeder Lage $1/2$. Wert $1/2$.

**Gemeinsames Los:** vier gleich wahrscheinliche Pläne, jeder verliert genau eine andere Lage. Jede Lage gewinnt mit $3/4$. Mit gewöhnlichem Zufall geht nicht mehr: Würfelt der Gegner die
vier Lagen gleich oft, gewinnt kein fester Plan mehr als drei, also auch keine Mischung. Wert $3/4$.

**Eine Münze genügt**, wenn jede Wache zusätzlich würfeln darf: Bei Kopf geht Wache 1 links, Wache 2 links, bei brennender Lampe würfelt sie. Bei Zahl folgt
Wache 1 ihrer Lampe; Wache 2 würfelt, wenn ihre Lampe aus ist, sonst geht sie links. Im Mittel $3/4$ in jeder Lage. Ohne eigene Würfel genügt eine Münze nicht:
Zwei feste Pläne verlieren je mindestens eine Lage; sollen diese je zu $3/4$ gewonnen werden, müsste derselbe Plan Gewicht $\ge 3/4$ und $\le 1/4$ haben.

**Eine Nachricht:** Wache 1 sendet $x$ und geht links; Wache 2 geht rechts genau bei $x \wedge y = 1$. Alle vier Lagen sind gewonnen. Wert $1$.

**Literatur** (dazu Werte aus eigener Rechnung): B. von Stengel und D. Koller, *Team-Maxmin Equilibria*, Games and Economic Behavior 21 (1997): ein Team, das sich
nicht abstimmen kann, ist nicht wie ein einzelner Spieler. A. Celli und N. Gatti (2018, gelesen: Teile): Absprache mit einem Vermittler während des ganzen Spiels
ist mindestens so viel wert wie nur vorab, diese mindestens so viel wie keine; der Wert eines einzelnen Bits in eine Richtung wird dort nicht bestimmt.
L. Brice, T. A. Henzinger, K. S. Thejaswini, *Dicey Games*, Vorabdruck 2026 (gelesen: Teile): Gegner kennt die Strategie, nicht die privaten Würfe.
        """
    )

st.markdown("---")
st.caption(
    "Diese Demo ist Teil des Portfolios von [Sebastian Hanisch](https://sebastianhanisch.net) – "
    "Operations Research und Machine Learning ([Über mich](https://sebastianhanisch.net/ueber-mich.html)). "
    "Mehr zu den Demos: [Interaktive Demos](https://sebastianhanisch.net/demos.html)."
)
