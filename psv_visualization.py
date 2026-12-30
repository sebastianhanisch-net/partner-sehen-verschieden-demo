"""Das Bild: Spalten = die vier Lagen, Zeilen = Paare (Regel Wache 1, Regel Wache 2), darunter je Lage der Anteil gewonnener Zeilen."""

import plotly.graph_objects as go

import psv_constants as C
import psv_evaluation as ev
import psv_game as G

SPALTEN = ("beide aus", "nur Lampe 2 an", "nur Lampe 1 an", "beide an<br>(verschieden!)")
ANTEIL_ZEILE = "Anteil gewonnen"


def zelltext(a, b, gewonnen):
    return f"{G.PFEIL[a]} {G.PFEIL[b]}  {'✓' if gewonnen else '✗'}"


def kurz(name):
    """Zeilenbeschriftung für schmale Fenster: Wache 1 als W1, Wache 2 in der zweiten Zeile."""
    return name.replace("Wache 1", "W1").replace(" · Wache 2", "<br>W2")


def figur(e):
    """`e`: psv_evaluation.Ergebnis. Zeile 0 oben, die Anteile unten; die Lage(n) des Gegners sind umrandet."""
    namen = [kurz(n) for n, _ in e.zeilen]
    z = [[1 if zug[2] else 0 for zug in zuege] for _, zuege in e.zeilen]
    text = [[zelltext(*zug) for zug in zuege] for _, zuege in e.zeilen]
    hover = [[f"{n}<br>{G.LAGE_NAMEN[i]}: Wache 1 {G.SEITE[zug[0]]}, Wache 2 {G.SEITE[zug[1]]}, {'gewonnen' if zug[2] else 'verloren'}"
              for i, zug in enumerate(zuege)] for n, zuege in e.zeilen]
    z.append([2] * 4)
    text.append([ev.prozent(a) for a in e.anteile])
    hover.append([f"{G.LAGE_NAMEN[i]}: {ev.prozent(a)} der Zeilen gewonnen" for i, a in enumerate(e.anteile)])
    y = namen + [ANTEIL_ZEILE]
    farben = [[0, C.FARBE_VERLOREN], [0.333, C.FARBE_VERLOREN], [0.334, C.FARBE_GEWONNEN], [0.666, C.FARBE_GEWONNEN], [0.667, C.FARBE_ANTEIL], [1, C.FARBE_ANTEIL]]
    fig = go.Figure(go.Heatmap(
        x=list(SPALTEN), y=y, z=z, zmin=0, zmax=2, colorscale=farben, showscale=False, xgap=3, ygap=3, text=text, texttemplate="%{text}",
        textfont=dict(color="#ffffff", size=13), hovertext=hover, hovertemplate="%{hovertext}<extra></extra>",
    ))
    for i in e.gegner:
        fig.add_shape(type="rect", x0=i - 0.5, x1=i + 0.5, y0=-0.5, y1=len(y) - 0.5, line=dict(color=C.FARBE_GEGNER, width=4), fillcolor="rgba(0,0,0,0)")
    fig.update_layout(
        height=110 + 48 * len(y), margin=dict(l=10, r=10, t=60, b=10), showlegend=False,
        xaxis=dict(side="top", fixedrange=True), yaxis=dict(autorange="reversed", fixedrange=True, automargin=True),
    )
    return fig
