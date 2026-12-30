# Jede sieht nur die Hälfte – Streamlit-Demo

**[→ Demo live ausprobieren](https://sebastianhanisch-partner-sehen-verschieden-demo.streamlit.app/)**

Ein Gegner schaltet zwei **Lampen**, zwei **Wachen** sehen je nur eine davon und müssen sich aufstellen. Was holt das Team mit einem **festen Plan**, mit **eigenen
Würfeln**, mit einem **gemeinsamen Los** und mit einer **Nachricht**? Alles ist exakt gerechnet, nichts gewürfelt. Teil der Konzepte-Demos für die Website
„Sebastian Hanisch – Operations Research und Machine Learning“.

## Die Regel

Die Geschichte ist **erfunden**; die Gewinnregel ist die des CHSH-Spiels und trennt die vier Arten der Absprache. Wache 1 sieht nur Lampe 1, Wache 2 nur Lampe 2. Dann stellen sich
beide gleichzeitig nach links oder rechts. Gewonnen ist die Runde, wenn beide auf derselben Seite stehen; brennen beide Lampen, müssen sie auf verschiedenen Seiten
stehen. Der Gegner kennt den Plan, nicht das Los und nicht die Würfe.

## Ergebnis

| Absprache | sicher gewonnen (kleinster Anteil über die vier Lagen) |
|---|---|
| fester Plan | 0 |
| jede würfelt für sich | 1/2 |
| gemeinsames Los | 3/4 |
| eine Nachricht (mit oder ohne Los) | 1 |

Die Werte gelten für gewöhnlichen Zufall.

**Was „eine Nachricht“ darf:** genau ein Bit, von einer vorher festgelegten Wache zur anderen, **immer** gesendet (Schweigen als zweites Zeichen ist nicht erlaubt);
nach dem Blick auf die eigene Lampe, vor dem Stellen; keine Antwort zurück; der Inhalt folgt einer beliebigen vorher verabredeten Regel. Die Lampen stehen zu
diesem Zeitpunkt fest. Ob der Gegner die Nachricht hört, ändert in diesem Spiel nichts, weil er danach nichts mehr tut.

## Warum die Werte stimmen

- **Fester Plan.** Jede Wache legt für „Lampe aus“ und „Lampe an“ eine Seite fest: 16 Pläne. 8 gewinnen 3 der 4 Lagen, 8 gewinnen 1, keiner alle 4. Der Gegner nimmt die
  verlorene Lage.
- **Eigene Würfel.** Wache 1 geht bei Lampe x mit Wahrscheinlichkeit u_x nach rechts, Wache 2 bei y mit v_y; A_x = 1 − 2u_x, B_y = 1 − 2v_y. Gewinnwahrscheinlichkeit
  (1 + A_x·B_y)/2, bei beiden Lampen an (1 − A_1·B_1)/2. Alle vier können nicht über 1/2 liegen; zwei faire Münzen erreichen 1/2.
- **Gemeinsames Los.** Vier Pläne, jeder verliert genau eine andere Lage: (links, links), (folgt, links), (links, folgt), (folgt, gegen die Lampe). Mit gewöhnlichem Zufall geht
  nicht mehr als 3/4: Würfelt der Gegner die vier Lagen gleich oft, gewinnt kein fester Plan mehr als drei davon.
- **Eine Münze genügt**, wenn jede Wache zusätzlich würfeln darf: Kopf: Wache 1 links; Wache 2 links, bei brennender Lampe würfelt sie. Zahl: Wache 1 folgt ihrer Lampe;
  Wache 2 würfelt, wenn ihre Lampe aus ist, sonst links. Ohne eigene Würfel genügt eine Münze nicht.
- **Eine Nachricht.** Wache 1 sagt ihre Lampe an und geht links; Wache 2 geht rechts genau dann, wenn beide brennen.

Im Bild „jede zieht für sich“ liegen in zwei Hüten dieselben Regeln gleich oft wie beim gemeinsamen Los, aber getrennt gezogen: acht Paare, die Anteile je Lage sind
3/4, 3/4, 1/2, 1/2.

## Wenn niemand die Lampen wählt

Brennt jede Lampe unabhängig von der anderen mit Wahrscheinlichkeit q, ist der beste feste Plan max(1 − q², 1 − (1 − q)²) wert, und ein gemeinsames Los bringt nichts dazu. Bei q = 1/2 sind das 3/4:
das ist die Regel der [CHSH-Demo](https://sebastianhanisch-chsh-spiel-demo.streamlit.app/). Über alle Verteilungen der vier Lagen ist die Gleichverteilung für das Team
die schlechteste (Raster mit Schritt 1/12). Einem Team mit gemeinsamem Los schadet ein Gegner, der die Lampen wählt, damit nicht mehr als der ungünstigste
Zufall (beides 3/4); ohne Los schadet er deutlich mehr.

## Ehrliche Grenzen

- Eine erfundene Geschichte um die CHSH-Regel, zwei Wachen, zwei Seiten, eine Runde. Aus den Zahlen folgt nichts für andere Regeln.
- Die Nachricht kommt sicher und unverfälscht an.
- Der Gegner handelt nur einmal (er schaltet die Lampen) und kennt weder Los noch Würfe. Hört er das Los, bleiben ohne Nachricht höchstens die 1/2 der eigenen Würfel.
- „Eine Nachricht reicht immer“ gilt für diese Regel, weil ein Bit hier alles enthält, was die andere Wache weiß.

## Verwandte Demos

- [Zwei Wachen](https://sebastianhanisch-zwei-wachen-demo.streamlit.app/) und [Jede würfelt für sich](https://sebastianhanisch-ohne-gemeinsames-los-demo.streamlit.app/): dort sehen alle dasselbe.
- [Wie viele Lose braucht das Team?](https://sebastianhanisch-wie-viele-lose-demo.streamlit.app/), [Wer sieht welchen Würfel?](https://sebastianhanisch-wer-sieht-den-wuerfel-demo.streamlit.app/) und [Wenn das Los verrauscht ankommt](https://sebastianhanisch-gestoertes-signal-demo.streamlit.app/): Verteilung und Störung des Zufalls.
- [CHSH-Spiel](https://sebastianhanisch-chsh-spiel-demo.streamlit.app/): dieselbe Regel mit gewürfelten Fragen.

## Literatur

Die Werte 0, 1/2, 3/4 und 1 sind eigene Rechnung.

- B. von Stengel, D. Koller: *Team-Maxmin Equilibria*, Games and Economic Behavior 21 (1997). Ein Team, das sich nicht abstimmen kann, wird nicht wie ein einzelner Spieler behandelt.
- A. Celli, N. Gatti: *Computational Results for Extensive-Form Adversarial Team Games* (2018, arXiv 1711.06930, gelesen: Teile). Absprache mit einem Vermittler während des ganzen Spiels ist mindestens so viel wert wie nur vorab, diese mindestens so viel wie keine; den Wert eines einzelnen Bits in eine Richtung bestimmt die Arbeit nicht.
- L. Brice, T. A. Henzinger, K. S. Thejaswini: *Dicey Games*, Vorabdruck arXiv 2601.18303 (2026; gelesen: Teile). Der Gegner kennt die Strategie, nicht die privaten Würfe.

## Tests

97 Tests (`pytest --collect-only -q tests`): Handtabellen (`test_algorithm.py`), ein zweiter Rechenweg mit linearen Programmen, Raster und Zufallsmischungen
(`test_oracle_partner_sehen_verschieden.py`), alle Zahlen dieser README (`test_claims.py`), Verdikte, Ränder, Presets, AppTest, Layout, Footer, Laufzeit-Importe und
`modul_frisch`.

## Dateistruktur

| Datei | Zweck |
|---|---|
| `app.py` | Streamlit-App mit einem Experiment |
| `psv_game.py` | Lagen, Regeln, Pläne, Lose, Gewinnregel |
| `psv_evaluation.py` | Werte je Absprache, Verdikte |
| `psv_constants.py`, `psv_presets.py` | Absprachen, Presets, Permalink |
| `psv_visualization.py`, `psv_layout.py`, `psv_pdf_export.py` | Bild, fester Kopf, PDF |
| `psv_rng.py` | Zufall (SplitMix64), nur für Tests |
| `modul_frisch.py` | lädt geänderte Hilfsmodule nach einem Update neu |
| `requirements.txt`, `requirements-dev.txt` | Laufzeit- und Testbibliotheken |
| `.streamlit/config.toml`, `.github/workflows/tests.yml`, `.gitignore` | Einstellungen und CI |

## Bewusst nicht umgesetzt

- Kein zweiter Reiter zu gewürfelten Lampen: Bei halb so oft brennenden Lampen wäre es die CHSH-Demo.
- Kein Kartenspiel zu dritt: Es bräuchte ein zweites Spiel mit eigenen Regeln.

## Lokal ausführen

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

## Tests ausführen

```bash
pip install -r requirements-dev.txt
pytest tests/ -v
```

Repo: [sebastianhanisch-net/partner-sehen-verschieden-demo](https://github.com/sebastianhanisch-net/partner-sehen-verschieden-demo)

Gebaut mit Streamlit, Plotly und fpdf2.

---

Diese Demo ist Teil des Portfolios von [Sebastian Hanisch](https://sebastianhanisch.net) – Operations Research und Machine Learning ([Über mich](https://sebastianhanisch.net/ueber-mich.html)). Mehr zu den Demos: [Interaktive Demos](https://sebastianhanisch.net/demos.html).
