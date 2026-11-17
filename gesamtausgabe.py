#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gesamtausgabe der Primzahlen-Pinnwand: alle Blätter in einer PDF-Datei, dazu Formelblätter und ein Korrekturblatt.

Das Skript rechnet nichts neu. Es hängt die fünf vorhandenen Sammel-PDFs aneinander
(Grundstock, Experiment 1, Nachlese, Versuch 2, Formelblätter) und setzt fünf Seiten „Korrekturblatt“ und ein
„Paketblatt“ dahinter. Die Korrekturblätter nennen jeden Punkt des Prüfberichts vom 17.11.2026, der zweiten Prüfrunde,
der eigenen dritten Durchsicht und der dritten Prüfrunde von außen mit früherem und korrigiertem Stand. Das Paketblatt sagt, was im Gesamtpaket liegt.

Vorher laufen lassen: erzeuge_pinwand.py, experiment_spaltenzahl.py, erkundung_auswerten.py, quadratpartner_blaetter.py,
formeln_pruefen.py, formelblaetter.py

Aufruf: python3 gesamtausgabe.py
"""
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from pypdf import PdfReader, PdfWriter

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe")
ZIEL = os.path.join(AUS, "Primzahlen-Pinnwand_Gesamtausgabe.pdf")
KORREKTUR = os.path.join(AUS, "korrekturblatt", "Korrekturblatt.pdf")
os.makedirs(os.path.join(AUS, "korrekturblatt"), exist_ok=True)

TEILE = [
    ("Grundstock (Blätter 01 bis 15)", os.path.join(AUS, "Primzahlen-Pinnwand_Grundstock.pdf"), 15),
    ("Experiment 1 (Blätter E1 bis E6)", os.path.join(AUS, "experiment_spaltenzahl", "Experiment-1_Spaltenzahl.pdf"), 6),
    ("Nachlese (Blätter E7 bis E9)", os.path.join(AUS, "erkundung", "Experiment-1_Nachlese.pdf"), 3),
    ("Versuch 2 (Blätter Z1 bis Z6)", os.path.join(AUS, "quadratpartner", "Versuch-2_Zwillings-Schlagseite.pdf"), 6),
    ("Formelblätter (Formeln F1.1 bis F5.9)", os.path.join(AUS, "formeln", "Formelblaetter.pdf"), 8),
]

with open(os.path.join(AUS, "quadratpartner", "daten", "formeln_geprueft.txt"), encoding="utf-8") as _f:
    PRUEFUNGEN = len(_f.read().splitlines()) - 1         # Zahl der bestandenen Prüfungen im letzten Protokoll

PAPIER, TINTE, GRAU = "#f6f0e1", "#1f1d1a", "#8a8478"
ROT, BLAU, GOLD, GRUEN = "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
KARTE, RAND = "#fbf7ec", "#b9ad8e"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "text.color": TINTE, "figure.facecolor": PAPIER, "savefig.facecolor": PAPIER,
    "figure.dpi": 200,
})
A4_HOCH = (8.27, 11.69)
STIL = dict(fontsize=8.3, va="top", linespacing=1.5)
ZEILE = STIL["fontsize"] * STIL["linespacing"] / (A4_HOCH[1] * 72)

# (Kennung im Prüfbericht, Blatt, Urteil, früherer Stand, korrigierter Stand)
FEHLER, GENAUER, FORM, UEBERHOLT = "eigener Fehler", "zu ungenau formuliert", "Schreibweise", "überholt"
SEITE_1 = [
    ("G1", "Blatt 08", GENAUER,
     "Titel „Goldene Spirale und Fibonacci-Zahlen“.",
     "„Fibonacci-Spirale und Fibonacci-Zahlen“. Die Viertelkreise nähern die goldene Spirale nur an; das steht jetzt auf dem Blatt."),
    ("G2", "Blatt 09", GENAUER,
     "„Die n-te Hypotenuse hat die Länge √n“. Die erste Hypotenuse ist aber √2.",
     "„Speichenlängen √1, √2, √3, …“."),
    ("G3", "Blatt 11, 13", GENAUER,
     "Gleichverteilung „Dirichlet“ zugeschrieben; „Rest 3 mod 4 führt fast immer“; drei Zwillings-Spaltenpaare ohne Einschränkung.",
     "„Primzahlsatz in Restklassen, 1896“; „führt meistens, aber nicht immer“, dazu 99,59 % als logarithmisches Maß unter zwei "
     "unbewiesenen Annahmen; Spaltenpaare „für p > 5“, Ausnahmen (3, 5) und (5, 7)."),
    ("G4", "Blatt 12", FEHLER,
     "Li(10⁵) = 9.635 und Li(10⁶) = 78.719. Ursache: Simpson-Regel mit nur 4.000 gleich breiten Streifen, nahe t = 2 zu grob.",
     "9.629 und 78.627 (genau 9.628,7638 und 78.626,5040). Gerechnet über eine Reihe, mit vier Prüfwerten und einer unabhängigen "
     "Probe im Programm. Die übrigen Tabellenwerte waren richtig."),
    ("S. 13", "Blatt 13", GENAUER,
     "Nur der Preprint mit Schranke 240 genannt.",
     "240 (Stadlmann, 31.8.2026) und 212 (Charton u. a., 3.9.2026), beide ohne Begutachtung. Bewiesen bleibt 246."),
    ("E1", "Blatt E1, E6", GENAUER,
     "„Im 360er-Raster läuft eine Spur genau diagonal.“ Das gilt auch für die 359.",
     "Die Frage nennt die drei gefärbten Spuren (7, 13, 19). Blatt E6 erwähnt die 359 als Diagonale, die rückwärts läuft."),
    ("E2", "Blatt E6", GENAUER,
     "„Die Trefferquote sinkt, je weiter man zählt.“ Gegenbeispiel: bis 36 sind 8 von 9 Kandidaten prim, bis 37 sind es 9 von 10.",
     "„Die Trefferquote schwankt und geht auf lange Sicht gegen 0.“"),
    ("N1", "Blatt E7", GENAUER,
     "„Alle Quadrate liegen auf sechs Strahlen.“",
     "„Für jede Primzahl p > 5 liegt p² auf einem von sechs Strahlen (nicht für 2, 3, 5).“ Die sechs Strahlen selbst waren richtig."),
    ("N2", "Blatt E8", FEHLER,
     "Spalte „Vorhersage“ für das 30er-Rad: 0,19 bei 135°. Das war der Mittelwert der Rechnung mit den bis 10¹¹ vorhandenen "
     "Quadraten (0,191 bei 134,7°), ohne dass das Blatt das sagte.",
     "Grenzwert 0,19 bei 136° (genau 0,193484 bei 136,245°). 360er-Rad: „0 (exakt)“, mit dem Hinweis, dass die Schwankung bleibt."),
    ("N3", "Blatt E8", GENAUER,
     "„gemittelt“, ohne zu sagen worüber.",
     "201 Zählstände von 10⁶ bis 10¹¹, gleichmäßig in log x verteilt. Rubinstein–Sarnak: „unter zwei unbewiesenen Annahmen“."),
    ("N4", "Blatt E9", GENAUER,
     "„30, 60 und 360 liefern gleich viele Paare.“",
     "Gleich ist nur das Verhältnis 8/3 auf lange Sicht. Die Anzahlen sind verschieden (bis 10⁶: 21.990, 21.830 und 21.843)."),
]
SEITE_2 = [
    ("Z1", "Blatt Z1, Z3", GENAUER,
     "„Das Quadrat einer Primzahl hat Rest 1 mod 4“; Regeln auf Blatt Z3 ohne Einschränkung.",
     "„ungerade Primzahl“; sechs Reste „ab 7²“; Blatt Z3: „für q > 3“, Ausnahmen (9, 11) und (5, 9), beide unter 100."),
    ("Z2", "Blatt Z1, Z2", GENAUER,
     "K(x) ohne Untergrenze erklärt. Wörtlich genommen wären es 7.904 statt 7.900.",
     "K(x) zählt die Primzahlen q ≥ 11, also Fast-Zwillinge über 100. Die gedruckten Zahlen waren richtig und bleiben."),
    ("Z3", "Blatt Z1, Z4", GENAUER,
     "Formel für „ein Plus-Minus-Muster“ ganz allgemein.",
     "Nur für die Familie von Blatt Z4 (gerader Führer 4m oder 8m). Das Gegenbeispiel „Rest mod 3“ steht auf Blatt Z1. "
     "Blatt Z4, Punkt g: Teilt q den Führer, wäre null statt Plus richtig; das verschiebt die Vorhersage um weniger als 1."),
    ("Z4", "Blatt Z1", GENAUER,
     "Die Begründung „ein halbes Paar je Fast-Zwilling“ las sich wie eine Herleitung.",
     "„Überschlagsrechnung, kein Beweis“. Die beiden unbewiesenen Schritte sind genannt."),
    ("Z5", "Blatt Z2", FEHLER,
     "Blau (Kontrolle) war durch +K/2 geteilt, Rot durch −K/2. Der letzte blaue Punkt stand bei −0,24.",
     "Beide durch −K/2 geteilt; der Punkt steht bei +0,24. Die Achse nennt die Normierung. Die Messwerte sind unverändert."),
    ("Z6", "Blatt Z2, Z4, Z6", GENAUER,
     "„10,3 Standardabweichungen“ ohne Hinweis auf das Modell; „drei unabhängige Drittel“; "
     "„Ein einzelnes Muster zeigt den Effekt nie allein“.",
     "Überall „im Münzwurf-Modell“; „keine unabhängigen Versuche“; „bisher viel kleiner als die Schwankung“. "
     "Neues Blatt Z6: Probe an 12 getrennten Zählabschnitten."),
    ("Z7", "Blatt Z4", GENAUER,
     "Eichung: „bekannt ist −π(√x)/2 = −28.540“. Die Formel ergibt −28.542.",
     "„−(π(√x) − 4)/2 = −28.540“. Die vier Primzahlquadrate unter 100 zählen nicht mit."),
]
SEITE_4 = [
    ("D1", "alle Blätter", FORM,
     "Dezimalpunkte auf Achsen und in den Tabellen von Blatt 08 und 12 (1.618034; 1.0845). Große Zahlen teils mit Leerzeichen "
     "(3 628 800), teils ohne Trennung (30031).",
     "Überall Dezimalkomma und Tausenderpunkt (1,618034; 3.628.800; 30.031). Der Punkt steht ab fünf Stellen, in Tabellen und "
     "auf Achsen immer."),
    ("D2", "Blatt 04", FORM,
     "Achse „Abstand“ mit 2.5, 5.0, 7.5 … beschriftet. Abstände zwischen Primzahlen sind ganze Zahlen.",
     "Achse mit 0, 2, 4, … 18."),
    ("D3", "Blatt 15", UEBERHOLT,
     "Karte „Unsere Wandfrage“, Status OFFEN, „nächster Test: Raster mit 210 Spalten zeichnen“. Experiment 1 hat die Frage "
     "beantwortet.",
     "Karte „Unsere Wandfrage – beantwortet in Experiment 1“, Status BEWIESEN, mit Verweis auf Blatt E6."),
    ("D4", "Blatt E7", GENAUER,
     "Legende „Faustregel: −π(√x) / 12“. Gerechnet und gezeichnet war −(π(√x) − 3) / 12.",
     "Legende „−(π(√x) − 3) / 12“: Die Quadrate 4, 9 und 25 zählen nicht mit. Kurve und Zahlen sind unverändert."),
    ("D5", "Blatt Z2, Z3", FEHLER,
     "Z2: „Fehlerbalken: eine Standardabweichung im Münzwurf-Modell“. Für die graue Eichkurve stimmt das nicht. "
     "Z3: „Standardabweichungen“ ohne Hinweis auf das Modell.",
     "Z2: „Rot und Blau: Münzwurf-Modell; Grau: Streuung über die Muster“ (Formel F5.4). Z3: „Standardabweichungen "
     "(Münzwurf-Modell, Blatt Z6)“. Die Zeichnungen sind unverändert."),
    ("D6", "Blatt Z4", FEHLER,
     "„Drei getrennte Drittel der Muster“. Die drei Teile sind nicht gleich groß.",
     "„Drei getrennte Teilfamilien nach dem Muster mod 8“ mit 2.548, 1.837 und 1.837 Mustern. Die drei Messwerte sind unverändert."),
    ("D7", "Blatt Z4", GENAUER,
     "„Hauptauswertung, vor dem Lauf festgelegt“. Verschwiegen war, dass die Schätzformel nach einer ersten Auswertung bis "
     "10¹¹ geändert wurde.",
     "Die Reihenfolge steht auf dem Blatt und als F5.9: Familie vorab, Schätzformel danach ersetzt, 2·10¹¹ und 5·10¹¹ erst "
     "später, kein Zeitstempel von außen. Das einfache Mittel der ersten Auswertung ergibt −4.328, das gewichtete −4.352."),
    ("D8", "Blatt Z4", GENAUER,
     "Zweite Familie: nur „20,7 Standardabweichungen neben null“.",
     "Dazu „1,7 neben der Vorhersage“: gemessen −3.648 ± 176, vorhergesagt −3.950."),
]
SEITE_5 = [
    ("F1.6", "Formelblatt 2", FEHLER,
     "Zähler π(x) − ω(m) ohne Voraussetzung. Für x unter dem größten Primfaktor von m ist das falsch: m = 210 und x = 5 "
     "ergäbe −1.",
     "Zähler: Zahl der Primzahlen bis x, die m nicht teilen. π(x) − ω(m) steht nur noch für x ab dem größten Primfaktor von m."),
    ("F2.2", "Formelblatt 2", GENAUER,
     "Formel „Σ χ(p) ≈ −½ π(√x)“, im Text „im Mittel über log x … unter der verallgemeinerten Riemannschen Vermutung“. "
     "Die Formel las sich wie eine Näherung Punkt für Punkt, und die zweite Annahme fehlte.",
     "Die Formel nennt den Mittelwert der logarithmischen Grenzverteilung der normierten Summe; die Summe selbst schwankt für "
     "immer. Annahmen GRH und LI wie bei Rubinstein und Sarnak, beide unbewiesen."),
    ("F2.5", "Formelblatt 3", FEHLER,
     "„Grenzwert von M“. M hat keinen Grenzwert.",
     "A ist der Wert, um den M im logarithmischen Mittel liegen sollte, unter denselben Annahmen. "
     "Blatt E8 meint mit „Grenzwert der Rechnung“ die Formel für A, nicht M."),
    ("F2.7", "Formelblatt 4", GENAUER,
     "„Bei 8 gleich wahrscheinlichen Spalten wäre W = 12,5 %.“ Gleiche Häufigkeit allein reicht dafür nicht.",
     "„Wären die Spalten aufeinanderfolgender Primzahlen unabhängig voneinander und gleichverteilt gewählt …“"),
    ("F3.1", "Formelblatt 4", GENAUER,
     "Legendre-Symbol nur mit den Werten +1 und −1 erklärt.",
     "Dritter Fall ergänzt: 0, wenn l die Zahl n teilt; dazu ψ(n) = 0 für gerades n. Das Programm rechnete schon so."),
    ("F5.7", "Formelblatt 8, K3", FEHLER,
     "Verschiebung 0,575 und 0,840, ohne zu sagen, für welches Mittel. Die Werte gelten für das einfache Mittel, nicht für "
     "den gewichteten Messwert, der auf den Blättern steht.",
     "Beide angegeben: einfaches Mittel 0,575 und 0,840; gewichteter Messwert 0,570 und 0,837 (genau 0,570275 und 0,837477). "
     "„Weniger als 1“ auf Blatt Z4 bleibt richtig."),
]


def umbruch(fig, x, y, text, rechts, stil=STIL, **kw):
    """Setzt Text ab (x, y) und bricht ihn nach gemessener Breite um. Gibt die Zeilenzahl zurück."""
    renderer = fig.canvas.get_renderer()
    for a, n in ((" ± ", "\u00a0±\u00a0"), (" / (", "\u00a0/\u00a0("), (") = ", ")\u00a0=\u00a0"), ("(5, 9)", "(5,\u00a09)"),
                 ("(9, 11)", "(9,\u00a011)"), ("(3, 5)", "(3,\u00a05)"), ("(5, 7)", "(5,\u00a07)"), ("p > 5", "p\u00a0>\u00a05"),
                 ("q > 3", "q\u00a0>\u00a03"), ("q ≥ 11", "q\u00a0≥\u00a011"), ("t = 2", "t\u00a0=\u00a02"), ("Punkt g", "Punkt\u00a0g"), ("Blatt Z", "Blatt\u00a0Z"), ("mod 3", "mod\u00a03")):
        text = text.replace(a, n)
    grenze = (rechts - x) * fig.bbox.width
    zeilen, zeile = [], ""
    for wort in text.split(" "):
        probe = (zeile + " " + wort) if zeile else wort
        t = fig.text(0, 0, probe, **dict(stil, **kw))
        breite = t.get_window_extent(renderer).width
        t.remove()
        if breite <= grenze or not zeile:
            zeile = probe
        else:
            zeilen.append(zeile)
            zeile = wort
    zeilen.append(zeile)
    fig.text(x, y, "\n".join(zeilen), **dict(stil, **kw))
    return len(zeilen)


def kopf(fig, titel, untertitel, notiz, marke="KORREKTUR", farbe=GOLD):
    fig.text(0.05, 0.965, titel, fontsize=20, weight="bold", va="top")
    fig.text(0.05, 0.928, untertitel, fontsize=11, va="top", color=GRAU)
    fig.text(0.95, 0.965, marke, fontsize=10, weight="bold", va="top", ha="right", color=PAPIER,
             bbox=dict(boxstyle="round,pad=0.4", fc=farbe, ec="none"))
    renderer = fig.canvas.get_renderer()
    for breite in range(130, 60, -2):
        t = fig.text(0.05, 0.022, textwrap.fill(notiz, breite, break_long_words=False, break_on_hyphens=False),
                     fontsize=8.5, va="bottom")
        if t.get_window_extent(renderer).x1 / fig.bbox.width <= 0.95:
            return
        t.remove()


def kasten(fig, y1, marke, farbe, text):
    """Kasten mit Überschrift und Fließtext; gibt die Unterkante zurück."""
    y = y1 - 0.037
    for teil in text.split("\n"):
        y -= umbruch(fig, 0.07, y, teil, 0.93) * ZEILE
    y0 = y - 0.008
    fig.patches.append(Rectangle((0.05, y0), 0.9, y1 - y0, transform=fig.transFigure, fc=KARTE, ec=RAND, lw=.8))
    fig.text(0.07, y1 - 0.013, marke, fontsize=8.5, weight="bold", color=PAPIER, va="top",
             bbox=dict(boxstyle="round,pad=0.3", fc=farbe, ec="none"))
    return y0


def liste(fig, y, eintraege):
    """Zeichnet die Einträge untereinander: links Kennung und Blatt, rechts früherer und korrigierter Stand."""
    for kennung, blatt, urteil, vorher, jetzt in eintraege:
        farbe = ROT if urteil == FEHLER else GRAU if urteil in (FORM, UEBERHOLT) else BLAU
        fig.text(0.05, y, kennung, fontsize=10.5, weight="bold", va="top", color=farbe)
        fig.text(0.05, y - 1.25 * ZEILE, blatt, fontsize=7.6, va="top", color=GRAU)
        fig.text(0.05, y - 2.25 * ZEILE, urteil, fontsize=7.0, va="top", color=farbe)
        yy = y
        for marke, text, ton in (("Vorher:", vorher, GRAU), ("Jetzt:", jetzt, TINTE)):
            fig.text(0.215, yy, marke, weight="bold", color=ton, **STIL)
            yy -= umbruch(fig, 0.285, yy, text, 0.95, color=ton) * ZEILE
        y = min(yy, y - 3.3 * ZEILE) - 0.0075
        fig.add_artist(plt.Line2D([0.05, 0.95], [y + 0.0028, y + 0.0028], color=RAND, lw=.6))
        y -= 0.0050
    return y


def korrekturblatt():
    seiten = []
    grundstock = [e for e in SEITE_1 if e[0][0] in "GS"]
    experiment = [e for e in SEITE_1 if e[0][0] == "E"]
    nachlese = [e for e in SEITE_1 if e[0][0] == "N"]
    assert len(grundstock) + len(experiment) + len(nachlese) == len(SEITE_1)

    fig = plt.figure(figsize=A4_HOCH)
    y = kasten(fig, 0.885, "ERGEBNIS DER GEGENPRÜFUNG", GRUEN,
               "Der Prüfbericht vom 17.11.2026 (ChatGPT, anhand der vier PDFs) nennt 17 nummerierte Punkte und einen Hinweis zur "
               "Aktualität. Alle 18 wurden hier nachgerechnet oder am Programm und an den Quellen nachgesehen: Der Bericht hat in jedem "
               "dieser Punkte recht.\n"
               "Drei Punkte sind eigene Fehler in Zahl oder Zeichnung (rot: G4, N2, Z5). Die übrigen sind Aussagen, die zu weit gefasst "
               "oder zu ungenau beschriftet waren (blau). Kein Messwert der Versuche hat sich geändert.")
    y -= 0.020
    fig.text(0.05, y, "Grundstock", fontsize=10.5, weight="bold", va="top")
    y = liste(fig, y - 0.030, grundstock)
    y -= 0.010
    fig.text(0.05, y, "Experiment 1", fontsize=10.5, weight="bold", va="top")
    y = liste(fig, y - 0.030, experiment)
    y = kasten(fig, y - 0.010, "WIE GEPRÜFT WURDE", GRUEN,
               "Li(x): über eine Reihe und über numerische Integration mit 25 Stellen gerechnet; beide ergeben 9.628,7638 und "
               "78.626,5040.\n"
               "Neu gerechnet und in Übereinstimmung mit dem Prüfbericht: die Grenzwerte auf Blatt E8, die Paarzahlen bis 10⁶ zu "
               "Blatt E9, K(x) mit und ohne Untergrenze (7.900 und 7.904) und der blaue Endpunkt auf Blatt Z2 (+0,239).\n"
               "Blatt 13: beide Preprints an der Quelle nachgesehen.")
    assert y > 0.06, f"Korrekturblatt 1 läuft unten über ({y:.3f})"
    print(f"K1 Unterkante {y:.3f}")
    kopf(fig, "Korrekturblatt 1", "Was der Prüfbericht vom 17.11.2026 fand und was geändert wurde",
         "Kennung links = Nummer im Prüfbericht. Quellen zu Blatt 13: arxiv.org/abs/2608.31126 (Schranke 240) und "
         "primegaps.axiommath.ai/bgp212.pdf (Schranke 212). Weiter auf Korrekturblatt 2.")
    seiten.append(fig)

    fig = plt.figure(figsize=A4_HOCH)
    y = 0.885
    fig.text(0.05, y, "Nachlese", fontsize=10.5, weight="bold", va="top")
    y = liste(fig, y - 0.030, nachlese)
    y -= 0.016
    fig.text(0.05, y, "Versuch 2: Zwillings-Schlagseite", fontsize=10.5, weight="bold", va="top")
    y = liste(fig, y - 0.030, SEITE_2)
    assert y > 0.06, f"Korrekturblatt 2 läuft unten über ({y:.3f})"
    print(f"K2 Unterkante {y:.3f}")
    kopf(fig, "Korrekturblatt 2", "Nachlese und Versuch 2",
         "Rot = eigener Fehler in Zahl oder Zeichnung, blau = zu weit gefasst oder zu ungenau beschriftet. "
         "Weiter auf Korrekturblatt 3: die neue Probe und was von außen noch ungeprüft ist.")
    seiten.append(fig)

    fig = plt.figure(figsize=A4_HOCH)
    y = kasten(fig, 0.885, "WAS DIE NEUE PROBE AUF BLATT Z6 ERGIBT", BLAU,
               "Der Prüfbericht hält fest, dass „10,3 Standardabweichungen“ nur so viel wert sind wie das Fehlermodell dahinter. "
               "Dazu eine Probe an 12 Zählabschnitten, die sich nicht überlappen (Rechnung: Blatt Z6).\n"
               "Größere Zwillingszahl: Der Zuwachs ist in 12 von 12 Abschnitten negativ. Wären die 12 Vorzeichen unabhängig und Plus und "
               "Minus ohne Effekt gleich wahrscheinlich, käme das in 1 von 4.096 Fällen vor; beides ist angenommen, nicht nachgewiesen.\n"
               "Quadratsumme der Abweichungen von der Vorhersage: 11,8 bei 12 Abschnitten; gegen null wären es 386,3. Über alle sechs "
               "Fälle von Blatt Z3: 42,8 bei 68 Werten. Weil die Fälle zusammenhängen, sagt diese Zahl nicht, ob die Fehler zu groß oder "
               "zu klein angesetzt sind.\n"
               "Kontrolle (kleinere Zwillingszahl, Soll null): 9 von 12 Zuwächsen negativ, die letzten 6 alle; zusammen 2,1 "
               "Standardabweichungen unter null. Das bleibt als offener Punkt stehen (Blatt Z4, Punkt 4f).\n"
               "Die Abschnittsprüfung liefert einen zusätzlichen Konsistenzcheck für die angenommenen Fehlergrößen. Sie ersetzt keine "
               "unabhängige Prüfung des Zufallsmodells, der Gewichte und der Kovarianzen. Die Angabe von 10,3 Standardabweichungen "
               "bleibt modellabhängig.")
    y = kasten(fig, y - 0.012, "NACHTRAG  ·  ZWEITE PRÜFRUNDE", GOLD,
               "Eine zweite Durchsicht (ChatGPT, anhand der vorigen Fassung dieser Ausgabe) bestätigt die Korrekturen und rechnet 11,8 und 9,0 auf "
               "Blatt Z6 nach. Sie beanstandet drei zu starke Schlüsse auf Blatt Z6 und auf diesem Blatt. Alle drei treffen zu.\n"
               "1) Vorher: „1 von 4.096 … Diese Probe braucht kein Fehlermodell.“ Jetzt: Die Zahl gilt nur für unabhängige Vorzeichen "
               "mit gleicher Wahrscheinlichkeit für Plus und Minus; das ist ein Modell der Vorzeichen.\n"
               "2) Vorher: „Die Fehlerangabe ist demnach eher zu groß als zu klein.“ Jetzt: Dieser Schluss ist gestrichen. Die "
               "Quadratsumme zeigt nur, dass Abschnitte und angenommene Fehlergrößen zusammenpassen.\n"
               "3) Vorher: „Die Schätzung ist linear, also … addieren sich die Fehlerquadrate.“ Jetzt: Das gilt nur für unkorrelierte "
               "Abschnitte, wie das Münzwurf-Modell sie annimmt; sonst kämen Kovarianzen hinzu.\n"
               "Vorher auf beiden Blättern: „Geprüft ist damit die Fehlerangabe.“ Jetzt steht dort der Satz vom Konsistenzcheck (oben).\n"
               "Zu N2 hält die zweite Runde fest: Die früheren 135° waren kein Rechenfehler, sondern der Wert der endlichen Mittelung "
               "(134,74°) ohne Kennzeichnung; der Grenzwert ist 136,245°. Zu Blatt Z4, Punkt g: Verschiebung 0,575 und 0,840 für die beiden "
               "Familien, hier nachgerechnet. Nachtrag: Diese Werte gelten für das einfache Mittel (Korrekturblatt 5).")
    y = kasten(fig, y - 0.012, "WAS VON AUSSEN WEITER UNGEPRÜFT IST", ROT,
               "a) Der Sieblauf über 10⁸ hinaus (Versuch 2) und die Zählungen bis 10¹¹ der Nachlese, darunter die 3.354 auf Blatt E7 "
               "und die Wiederholungswerte auf Blatt E9. Ein zweites, eigenes Sieb bestätigt die Werte der Nachlese "
               "(Paketblatt); eine Prüfung von außen ist das nicht.\n"
               "b) Die Fehlerrechnung selbst: Zufallsmodell, Entkopplung der Muster, Gewichte, Kovarianzen.\n"
               "c) Die Neuheit der Formel. Drei Suchrunden fanden sie nicht; das belegt nichts.\n"
               "Den Prüfrunden lagen nur die PDFs vor. Programme, Formeln und Zeichensummen liegen im Gesamtpaket und im Repository "
               "github.com/Waschtl904/primzahlen-pinnwand (privat, Einsicht nur auf Einladung). Die rohen Zähldateien (mehrere "
               "Gigabyte) liegen nicht dort, sie lassen sich mit dem Sieb neu erzeugen.\n"
               "Das ist der Stand nach der zweiten Prüfrunde. Was die dritte Prüfrunde nachvollzogen hat, steht auf Korrekturblatt 5.")
    y = kasten(fig, y - 0.012, "EINSTUFUNG", GRAU,
               "Blätter Z1 bis Z6: Hypothese mit berichteter Messung, von außen erst teilweise nachvollzogen. "
               "Die elementaren Ausschlüsse auf Blatt Z3 („für q > 3“) sind bewiesen. Kein Beweis der Vermutung, kein Urteil aus der Fachwelt.")
    assert y > 0.06, f"Korrekturblatt 3 läuft unten über ({y:.3f})"
    print(f"K3 Unterkante {y:.3f}")
    kopf(fig, "Korrekturblatt 3", "Die neue Probe und der offene Rest",
         "Weiter auf Korrekturblatt 4: die eigene dritte Durchsicht. Was sich mit dem Gesamtpaket nachrechnen lässt, steht auf dem "
         "Paketblatt.")
    seiten.append(fig)

    fig = plt.figure(figsize=A4_HOCH)
    y = kasten(fig, 0.885, "DRITTE DURCHSICHT  ·  ohne Anstoß von außen", GOLD,
               "Nach den beiden Prüfrunden wurde jede Seite noch einmal gegen Programm und Daten gelesen. Gefunden wurden acht Punkte: "
               "zwei falsche Beschriftungen (rot), drei zu ungenaue Angaben (blau), drei Punkte zu Schreibweise und Aktualität (grau). "
               "Kein Messwert hat sich geändert.")
    y = liste(fig, y - 0.022, SEITE_4)
    assert y > 0.06, f"Korrekturblatt 4 läuft unten über ({y:.3f})"
    print(f"K4 Unterkante {y:.3f}")
    kopf(fig, "Korrekturblatt 4", "Dritte Durchsicht: Beschriftungen, Schreibweise, Offenlegung",
         "Rot = eigener Fehler, blau = zu ungenau formuliert, grau = Schreibweise oder überholt. "
         "Weiter auf Korrekturblatt 5: die dritte Prüfrunde von außen.")
    seiten.append(fig)

    fig = plt.figure(figsize=A4_HOCH)
    y = kasten(fig, 0.885, "DRITTE PRÜFRUNDE VON AUSSEN  ·  Formelanhang", GRUEN,
               "Eine dritte Prüfrunde (ChatGPT, anhand der Gesamtausgabe und des Gesamtpakets) meldet: Die früheren Kritikpunkte "
               "sind behoben. Das Prüfprogramm wurde dort selbst ausgeführt und bestand alle 33 Prüfungen; die Auswertung aus den "
               "mitgelieferten Zeichensummen ergab die gedruckten Ergebnisse.\n"
               "Beanstandet sind fünf Stellen im neuen Formelanhang. Alle fünf treffen zu. Sie stammen aus der dritten "
               "Durchsicht, nicht aus den Blättern davor. Kein Messwert hat sich geändert.")
    y = liste(fig, y - 0.022, SEITE_5)
    y = kasten(fig, y - 0.006, "WAS DIESE RUNDE ÜBER DAS PRÜFPROGRAMM ZEIGT", BLAU,
               "Das Prüfprogramm hatte F5.7 nur für das einfache Mittel gerechnet und als bestanden gemeldet; die Übertragung auf "
               "den gewichteten Messwert prüfte es nicht. Ein bestandenes Protokoll sagt nur etwas über das, was die Prüfung rechnet.\n"
               f"Jetzt sind es {PRUEFUNGEN} Prüfungen. Die Verschiebung des gewichteten Messwerts wird auf zwei Wegen gerechnet, "
               "direkt aus F4.3 und über die Formel F5.7; beide ergeben die Werte der Prüfrunde auf sechs Stellen. Das Quadrat dort "
               "einfach null zu setzen ergäbe 0,550 und 0,810 und wäre falsch: Das entkoppelte Muster ist dort nicht null.")
    y = kasten(fig, y - 0.012, "STAND DER PRÜFUNG VON AUSSEN", ROT,
               "Nachvollzogen laut dritter Prüfrunde: das Prüfprogramm mit der Nachzählung von 606 Zeichensummen bis 10⁸ und die "
               "Auswertung aus den Zeichensummen. Nicht wiederholt: die Siebläufe bis 5·10¹¹.\n"
               "Unverändert offen: ob das Münzwurf-Modell zutrifft, ein Beweis der Vermutung, die Neuheit der Formel.")
    assert y > 0.06, f"Korrekturblatt 5 läuft unten über ({y:.3f})"
    print(f"K5 Unterkante {y:.3f}")
    kopf(fig, "Korrekturblatt 5", "Dritte Prüfrunde von außen: fünf Stellen im Formelanhang",
         "Rot = eigener Fehler, blau = zu ungenau formuliert. Alle Blätter dieser Gesamtausgabe tragen den Stand vom 17.11.2026 "
         "nach der dritten Prüfrunde. Frühere Fassungen sind überholt.")
    seiten.append(fig)

    fig = plt.figure(figsize=A4_HOCH)
    y = kasten(fig, 0.885, "WAS IM GESAMTPAKET LIEGT", GRAU,
               "Blätter: diese Gesamtausgabe als PDF, dazu jedes Blatt einzeln als PNG im Ordner ausgabe.\n"
               "Formeln: FORMELN.md und die Formelblätter (32 Formeln, F1.1 bis F5.9), jede mit Status, Programm und Prüfung.\n"
               "Programme der Blätter: erzeuge_pinwand.py (Grundstock), experiment_spaltenzahl.py (E1 bis E6), erkundung_rechnen.py "
               "und erkundung_auswerten.py (E7 bis E9), quadratpartner_blaetter.py (Z1 bis Z6), formelblaetter.py, gesamtausgabe.py.\n"
               "Zählwerke: quadratpartner.c (Sieb von Versuch 2), gegencheck_nachlese.c (zweites Sieb zur Nachlese).\n"
               "Auswertung von Versuch 2: quadratpartner_auswerten.py (Zeichensummen, Entkopplung, Gewichte, Fehler), "
               "quadratpartner_gegencheck.py, quadratpartner_export.py.\n"
               "Daten: zeichensummen.npz (rohe Zeichensummen aller 42.654 Muster an allen Zählständen), musterfamilie.csv (die "
               "Musterliste), ergebnis.json (alle gedruckten Messwerte), zaehlung_bis_1e11.npz (Zählung der Nachlese), CSV-Tabellen.\n"
               "Nicht im Paket: die rohen Fächerdateien des Siebs (3 Gigabyte). Sie entstehen mit quadratpartner.c neu; der Weg "
               "steht in README.md.")
    y = kasten(fig, y - 0.012, "NACHRECHNEN IN DREI STUFEN", BLAU,
               "Stufe 1, eine halbe Minute: python3 formeln_pruefen.py. Braucht nur Python mit numpy und die beigelegten Daten.\n"
               "Stufe 2, wenige Minuten: alle Blätter neu zeichnen. Die Reihenfolge der sieben Programme steht in README.md.\n"
               "Stufe 3, einige Stunden: die Zählwerke neu laufen lassen (quadratpartner.c, erkundung_rechnen.py, "
               "gegencheck_nachlese.c) und die Zeichensummen neu erzeugen. Erst diese Stufe prüft die Zählung selbst.\n"
               "Am 17.11.2026 einmal durchlaufen für den Abschnitt von 2·10¹¹ bis 5·10¹¹, den zuerst eine frühere Fassung des "
               "Zählwerks gezählt hatte (nur Zwillinge und Primzahlen; deshalb enden Cousins und Sechser-Paare bei 2·10¹¹): Alle "
               "25.165.824 Fächer stimmen überein, und die Auswertung ergibt dieselben Zahlen wie gedruckt.")
    y = kasten(fig, y - 0.012, "WAS STUFE 1 PRÜFT", GRUEN,
               f"{PRUEFUNGEN} Prüfungen, jede mit der Nummer ihrer Formel. Das Protokoll liegt bei (formeln_geprueft.txt).\n"
               "Messwert, Fehler und Streuung sind an allen 34 Zählständen aus den rohen Zeichensummen neu gerechnet, auf einem "
               "zweiten Rechenweg (Summe über Teilmengen statt Transformation), und stimmen mit den gedruckten Zahlen überein.\n"
               "Die Musterfamilie ist neu aufgezählt (6.222 und 36.432 Muster), K(x) neu gezählt, das Münzwurf-Modell für die "
               "Primzahlen 5, 7 und 11 vollständig durchgezählt: Die entkoppelten Muster haben dort Mittel 0, Streuung 1 und sind "
               "unkorreliert.\n"
               "606 Zeichensummen der Zwillinge bis 10⁸ sind mit einem eigenen Sieb nachgezählt und stimmen Zahl für Zahl.\n"
               "Zur Nachlese: Ein zweites Sieb bis 10¹¹ (gegencheck_nachlese.c) bestätigt die Zählwerte der Blätter E7 und E9, "
               "darunter −3.353,7 und die Wiederholungswerte 3,57 %, 5,15 % und 6,27 %.\n"
               "Blatt Z6: Die gedruckten 11,8 und 9,0 sind gerundet aus 11,774 und 8,996.")
    y = kasten(fig, y - 0.012, "WAS KEINE DER STUFEN LEISTET", ROT,
               "Alle Prüfungen stammen von derselben Hand wie die Blätter. Sie zeigen, dass Formeln, Programme und gedruckte "
               "Zahlen zueinander passen.\n"
               "Sie zeigen nicht, dass das Münzwurf-Modell zutrifft (Formel F4.1); davon hängt jede Angabe in Standardabweichungen ab.\n"
               "Sie beweisen die Vermutung nicht, und sie belegen nicht, dass die Formel neu ist.\n"
               "Fehlerfreiheit lässt sich nicht garantieren. Zugesagt ist nur: Kein bekannter Fehler steht mehr auf den Blättern, "
               "und jeder gefundene ist auf den Korrekturblättern 1 bis 5 mit früherem und jetzigem Stand genannt.")
    assert y > 0.06, f"Paketblatt läuft unten über ({y:.3f})"
    print(f"Paketblatt Unterkante {y:.3f}")
    kopf(fig, "Paketblatt", "Was im Gesamtpaket liegt und wie man nachrechnet",
         "Repository: github.com/Waschtl904/primzahlen-pinnwand (privat, Einsicht nur auf Einladung). "
         "Stand: 17.11.2026.", marke="PAKET", farbe=GRAU)
    seiten.append(fig)

    with PdfPages(KORREKTUR) as pdf:
        for nr, f in enumerate(seiten, 1):
            name = f"K{nr}_korrekturblatt.png" if nr < len(seiten) else "P_paketblatt.png"
            f.savefig(os.path.join(AUS, "korrekturblatt", name), dpi=200)
            pdf.savefig(f)
            plt.close(f)


def main():
    korrekturblatt()
    aus = PdfWriter()
    seite = 0
    for titel, pfad, soll in TEILE + [("Korrekturblatt (K1 bis K5) und Paketblatt", KORREKTUR, 6)]:
        leser = PdfReader(pfad)
        assert len(leser.pages) == soll, f"{pfad}: {len(leser.pages)} Seiten statt {soll}"
        for blatt in leser.pages:
            aus.add_page(blatt)
        aus.add_outline_item(title=titel, page_number=seite)
        seite += soll
    aus.add_metadata({"/Title": "Primzahlen-Pinnwand – Gesamtausgabe (korrigiert am 17.11.2026)"})
    with open(ZIEL, "wb") as f:
        aus.write(f)
    print(f"OK – {seite} Seiten in {os.path.relpath(ZIEL, HIER)}")


if __name__ == "__main__":
    main()
