#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Formelblätter (Formeln F1.1 bis F5.9) der Primzahlen-Pinnwand und die Datei FORMELN.md.

Beide entstehen aus derselben Liste FORMELN weiter unten. Es gibt deshalb nur eine Stelle, an der eine Formel steht.
Jeder Eintrag nennt seinen Status (Definition, bewiesen, Annahme, Vermutung …), das Programm, das ihn benutzt, und die
Prüfung in formeln_pruefen.py, die ihn nachrechnet.

Aufruf: python3 formelblaetter.py
Vorher laufen lassen: formeln_pruefen.py (die Blätter verweisen auf sein Protokoll; fehlt dort eine Prüfung, bricht
dieses Skript ab).
Ergebnis: FORMELN.md, ausgabe/formeln/Formelblaetter.pdf, ausgabe/formeln/blaetter/Formeln_*.png
"""
import glob
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "formeln")
os.makedirs(os.path.join(AUS, "blaetter"), exist_ok=True)

PAPIER, TINTE, GRAU = "#f6f0e1", "#1f1d1a", "#8a8478"
ROT, BLAU, GOLD, GRUEN = "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
RAND = "#b9ad8e"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "mathtext.fontset": "dejavuserif", "text.color": TINTE,
    "figure.facecolor": PAPIER, "savefig.facecolor": PAPIER, "figure.dpi": 200,
})
A4_HOCH = (8.27, 11.69)
STATUSFARBE = {"DEFINITION": GRAU, "MESSGRÖSSE": GRAU, "BEWIESEN": GRUEN, "BEKANNT · UNTER ANNAHMEN": BLAU,
               "VERMUTUNG": ROT, "MODELLANNAHME": GOLD, "ÜBERSCHLAG": GOLD, "IM MODELL": GOLD, "PROTOKOLL": GRAU}

# Jeder Eintrag: (Nummer, Titel, Status, [Formeln in LaTeX], Erläuterung, Beleg)
FORMELN = {
    "F1  Zählen und Nähern  ·  Grundstock und Experiment 1": [
        ("F1.1", "Primzahlfunktion", "DEFINITION",
         [r"\pi(x) = \#\{p \leq x : p\ \mathrm{prim}\}"],
         "Die Anzahl der Primzahlen bis x. Beispiele: π(100) = 25, π(10⁶) = 78.498.",
         "Blatt 12 · erzeuge_pinwand.py · Prüfung F1.1"),
        ("F1.2", "Primzahlsatz", "BEWIESEN",
         [r"\lim_{x \to \infty} \dfrac{\pi(x) \cdot \ln x}{x} = 1"],
         "Bewiesen 1896 von Hadamard und de la Vallée Poussin. Die letzte Spalte der Tabelle auf Blatt 12 zeigt, wie langsam "
         "sich der Quotient der 1 nähert: 1,0845 bei x = 10⁶.",
         "Blatt 12"),
        ("F1.3", "Logarithmisches Integral", "DEFINITION",
         [r"\mathrm{Li}(x) = \int_2^x \dfrac{dt}{\ln t} = \mathrm{Ei}(\ln x) - \mathrm{Ei}(\ln 2)",
          r"\mathrm{Ei}(u) = \gamma + \ln u + \sum_{k=1}^{\infty} \dfrac{u^k}{k \cdot k!}, \qquad \gamma = 0{,}5772156649\ldots"],
         "Die Reihe für Ei gilt für u > 0 und hat nur positive Glieder; so wird Li gerechnet. Werte: Li(10⁵) = 9.628,7638 und "
         "Li(10⁶) = 78.626,5040. Die Untergrenze 2 ist eine Festlegung; mit Untergrenze 0 wäre jeder Wert um 1,0452 größer.",
         "Blatt 12 · erzeuge_pinwand.py, Funktionen ei und li · Prüfung F1.3 (Reihe und Integral)"),
        ("F1.4", "Anteil der hellen Spalten", "BEWIESEN",
         [r"\dfrac{\varphi(m)}{m} = \prod_{p \mid m} \left(1 - \dfrac{1}{p}\right)"],
         "m ist die Spaltenzahl, φ(m) die Zahl der Reste ohne gemeinsamen Teiler mit m. Das Produkt läuft über die "
         "verschiedenen Primfaktoren von m. Deshalb haben 30, 60 und 360 denselben Anteil 4/15, und erst 210 = 2·3·5·7 hat 8/35.",
         "Blatt E6 · experiment_spaltenzahl.py · Prüfung F1.4"),
        ("F1.5", "Spurversatz", "BEWIESEN",
         [r"m + s \equiv 0 \ (\mathrm{mod}\ p), \qquad -\dfrac{p}{2} < s \leq \dfrac{p}{2}"],
         "Steht ein Vielfaches von p in einem Kästchen, dann steht eine Zeile tiefer und s Spalten weiter wieder eines, denn "
         "die Zahl dort ist um m + s größer. Beispiel m = 360, p = 19: 360 + 1 = 19², also s = +1 (die Diagonale). "
         "Für p = 359 ist s = −1.",
         "Blatt E6 · experiment_spaltenzahl.py · Prüfung F1.5 (alle 20 Tabelleneinträge)"),
        ("F1.6", "Trefferquote", "DEFINITION",
         [r"R_m(x) = \dfrac{\#\{p \leq x : p\ \mathrm{prim},\ p \nmid m\}}{\#\{n \leq x : \mathrm{ggT}(n, m) = 1\}}"],
         "Anteil der Primzahlen unter den Kandidaten. Die Primfaktoren von m sind prim, aber keine Kandidaten; sie zählen "
         "oben nicht mit. Ist x mindestens so groß wie der größte Primfaktor von m, steht im Zähler π(x) − ω(m), mit ω(m) als "
         "Zahl der verschiedenen Primfaktoren von m; für kleinere x zieht man nur die Primfaktoren bis x ab. "
         "Bis 10⁶: 78.495 / 266.666 = 29,44 % für 30, 60 und 360. Wegen F1.2 geht R für wachsendes x gegen 0.",
         "Blatt E6 · experiment_spaltenzahl.py · Prüfung F1.6 (zweimal)"),
    ],
    "F2  Schlagseiten  ·  Nachlese zu Experiment 1": [
        ("F2.1", "Primzahlquadrate auf sechs Strahlen", "BEWIESEN",
         [r"p > 5\ \mathrm{prim} \quad \Rightarrow \quad p^2\ \mathrm{mod}\ 360 \ \in \ \{1,\ 49,\ 121,\ 169,\ 241,\ 289\}"],
         "Denn p² hat Rest 1 mod 8, Rest 1, 4 oder 7 mod 9 und Rest 1 oder 4 mod 5. Das sind 1 · 3 · 2 = 6 Kombinationen; "
         "wegen 360 = 8 · 9 · 5 gehört zu jeder genau ein Rest mod 360.",
         "Blatt E7 · erkundung_auswerten.py · Prüfung F2.1"),
        ("F2.2", "Tschebyschow-Schlagseite", "BEKANNT · UNTER ANNAHMEN",
         [r"\mathrm{M}_{\log} \left[\ \dfrac{1}{\pi(\sqrt{x})} \sum_{p \leq x} \chi(p)\ \right] = -\dfrac{1}{2}"],
         "χ ist ein reelles Plus-Minus-Muster der Reste (reeller Charakter, nicht „alles plus“). Die Summe, geteilt durch "
         "π(√x), hat keinen Grenzwert: Sie schwankt für immer. $\\mathrm{M}_{\\log}$ ist der Mittelwert ihrer logarithmischen "
         "Grenzverteilung, also der Mittelwert, wenn man x gleichmäßig in log x gewichtet. Voraussetzungen wie bei "
         "Rubinstein und Sarnak (1994; Blatt Z5, Quelle c): die verallgemeinerte Riemannsche Vermutung (GRH) und die lineare "
         "Unabhängigkeit der Nullstellen (LI). Beide sind unbewiesen. Anschaulich: Mit dem Gewicht aus F3.6 gezählt halten "
         "sich Plus und Minus über alle Primzahlpotenzen die Waage; die Quadrate tragen aber immer Plus bei, also fehlt den "
         "Primzahlen selbst etwas. Gemessen bis 10¹¹ über 31 Muster (Blatt E9): −0,51.",
         "Blatt 11, E7, E9 · Eichung auf Blatt Z2 · Prüfung F5.4"),
        ("F2.3", "Faustregel für die Quadratspalten", "ÜBERSCHLAG",
         [r"\overline{\pi}_{Q}(x) - \overline{\pi}_{N}(x) \ \approx \ -\dfrac{\pi(\sqrt{x}) - 3}{12}"],
         "Links: mittlere Zahl der Primzahlen in den 6 Quadratspalten des 360er-Rasters minus Mittel der 90 übrigen hellen "
         "Spalten. Rechts: Jedes der π(√x) − 3 Primzahlquadrate (ohne 4, 9, 25) kostet seine Spalte eine halbe Primzahl "
         "(F2.2), verteilt auf 6 Spalten. Bis 10¹¹: Faustregel −2.274, gezählt −3.354. Die Abweichung schwankt mit x.",
         "Blatt E7 · erkundung_auswerten.py · Prüfung F2.3 · Zählwert zusätzlich: gegencheck_nachlese.c"),
        ("F2.4", "Schwerpunkt der Primzahlen auf dem Rad", "MESSGRÖSSE",
         [r"M_w(x) = \dfrac{1}{\pi(\sqrt{x})} \left( \sum_{p \leq x,\ p \nmid w} e^{2\pi i\, p/w} \ - \ "
          r"\dfrac{\mu(w)}{\varphi(w)}\, \pi_w(x) \right)"],
         "Jede Primzahl ist ein Pfeil der Länge 1 in Richtung ihres Restes mod w. $\\pi_w(x)$ zählt die Primzahlen bis x, die w "
         "nicht teilen; μ(w)/φ(w) ist der Schwerpunkt bei völliger Gleichverteilung. Gedruckt ist das Mittel von $M_w$ über 201 "
         "Zählstände von 10⁶ bis 10¹¹, gleichmäßig in log x: 0,1966 bei 133,1° im 30er-Rad, 0,4471 bei 145,6° im 60er-Rad.",
         "Blatt E8 · erkundung_auswerten.py, Funktion schwerpunkt · Prüfung F2.4"),
        ("F2.5", "Vorhersage für den Schwerpunkt", "ÜBERSCHLAG",
         [r"A_w = \dfrac{1}{2\,\varphi(w)} \left( \mu(w) \ - \sum_{b\ \mathrm{mod}\ w,\ \mathrm{ggT}(b,w)=1} e^{2\pi i\, b^2/w} \right)"],
         "$A_w$ ist kein Grenzwert von $M_w$: $M_w(x)$ schwankt für immer. $A_w$ ist der Wert, um den $M_w$ im "
         "logarithmischen Mittel (wie in F2.2) liegen sollte, wenn jedes Primzahlquadrat seine Spalte im Mittel eine halbe "
         "Primzahl kostet. Das gilt unter denselben Annahmen wie F2.2 (GRH und LI); das Zusammenzählen über die Spalten ist "
         "eine eigene Rechnung. Werte: 0,279508 bei 180° (w = 5, Betrag √5/8), 0,193484 bei 136,245° (w = 30), 0,404508 bei "
         "150° (w = 60, Betrag φ/4 mit dem goldenen Schnitt φ), 0,197449 bei 48,365° (w = 210), exakt 0 für w = 360.",
         "Blatt E8 · erkundung_auswerten.py · Prüfung F2.5"),
        ("F2.6", "Zeilennachbarn", "VERMUTUNG",
         [r"\dfrac{\#\{n \leq x : n\ \mathrm{und}\ n + w\ \mathrm{prim}\}}{\#\{n \leq x : n\ \mathrm{und}\ n + 2\ \mathrm{prim}\}}"
          r" \ \longrightarrow \ \prod_{p \mid w,\ p > 2} \dfrac{p - 1}{p - 2}"],
         "Hardy und Littlewood (1923), unbewiesen, für gerades w. Der Grenzwert ist 8/3 für w = 30, 60, 360 und 16/5 für 210. "
         "Gleich ist nur das Verhältnis im Grenzwert, nicht die Anzahl: bis 10⁶ sind es 21.990, 21.830 und 21.843 Paare bei "
         "8.169 Zwillingspaaren. Bis 10¹¹: 2,6665, 2,6666, 2,6666 und 3,1999.",
         "Blatt E9 · erkundung_auswerten.py · Prüfung F2.6 (zweimal) · Zählwerte zusätzlich: gegencheck_nachlese.c"),
        ("F2.7", "Wiederholung derselben Spalte", "MESSGRÖSSE",
         [r"W(x) = \dfrac{\#\{k : p_k \leq x,\ \ p_{k+1} \equiv p_k\ (\mathrm{mod}\ 30)\}}{\pi(x)}"],
         "$p_k$ ist die k-te Primzahl, $p_{k+1}$ ihre Nachfolgerin. Wären die Spalten aufeinanderfolgender Primzahlen "
         "unabhängig voneinander und gleichverteilt auf die 8 Spalten gewählt, wäre W = 12,5 %. "
         "Gezählt: 3,6 % bis 10⁷, 5,2 % bis 10⁹, 6,3 % bis 10¹¹. Bekannt seit Lemke Oliver und Soundararajan (2016).",
         "Blatt E9 · erkundung_rechnen.py · Prüfung F2.7 · Zählwerte zusätzlich: gegencheck_nachlese.c"),
    ],
    "F3  Die Vermutung „Quadratpartner“  ·  Versuch 2": [
        ("F3.1", "Die Musterfamilie", "DEFINITION",
         [r"\chi(n) = \psi(n) \cdot \prod_{l \mid m} \left(\dfrac{n}{l}\right), \qquad "
          r"\psi \in \left\{ \left(\dfrac{-4}{n}\right),\ \left(\dfrac{8}{n}\right),\ \left(\dfrac{-8}{n}\right) \right\}"],
         "m ist ein Produkt verschiedener Primzahlen aus 5, 7, 11, …, 83 (21 Stück; m = 1 ist erlaubt). (n/l) ist das "
         "Legendre-Symbol: 0, wenn l die Zahl n teilt; sonst +1, wenn n ein Quadratrest mod l ist, und −1, wenn nicht. "
         "Die drei ψ haben bei n ≡ 1, 3, 5, 7 mod 8 die Werte (+ − + −), (+ − − +), (+ + − −) und sind 0 für gerades n. "
         "Der Führer ist 4m beim ersten ψ und 8m bei den beiden anderen. "
         "Hauptfamilie: Führer bis 10⁶, das sind 6.222 Muster. Zweite Familie: Führer über 10⁶ bis 10⁸, 36.432 Muster.",
         "Blatt Z4 · quadratpartner_auswerten.py · Liste: daten/musterfamilie.csv · Prüfung F3.1"),
        ("F3.2", "Zeichensummen", "MESSGRÖSSE",
         [r"P_h(x) = \{p : 100 < p \leq x,\ \ p\ \mathrm{und}\ p + h\ \mathrm{prim}\}",
          r"T^{+}_{\chi}(x) = \sum_{p \in P_h(x)} \chi(p + h), \qquad T^{-}_{\chi}(x) = \sum_{p \in P_h(x)} \chi(p)"],
         "h = 2 Zwillinge, h = 4 Cousins, h = 6 Sechser-Paare (zwischen p und p + 6 darf eine Primzahl liegen). T⁺ fragt das "
         "Zeichen der größeren Zahl ab, T⁻ das der kleineren. Ein Paar zählt, wenn seine kleinere Zahl über 100 und höchstens "
         "x ist. Beispiel: χ = (−4/n), h = 2, x = 5·10¹¹ ergibt T⁺ = +6.476.",
         "quadratpartner.c (Zählung), quadratpartner_auswerten.py · daten/zeichensummen.npz · Prüfung F3.2 (zweimal)"),
        ("F3.3", "Fast-Paare", "DEFINITION",
         [r"K^{+}_{h}(x) = \#\{q \geq 11\ \mathrm{prim} : q^2 - h\ \mathrm{prim},\ \ q^2 - h \leq x\}",
          r"K^{-}_{h}(x) = \#\{q \geq 11\ \mathrm{prim} : q^2 + h\ \mathrm{prim},\ \ q^2 \leq x\}"],
         "K⁺ zählt die Fast-Paare (q² − h, q²), bei denen das Quadrat die größere Zahl ist, K⁻ die Fast-Paare (q², q² + h). "
         "Die Untergrenze q ≥ 11 entspricht der Grenze 100 in F3.2. Für Zwillinge: K⁺ = 255, 649, 1.591, 4.076, 7.900 bei "
         "x = 10⁸, 10⁹, 10¹⁰, 10¹¹, 5·10¹¹. Ohne Untergrenze kämen (2, 4), (7, 9), (23, 25) und (47, 49) hinzu.",
         "Blatt Z1 bis Z3 · quadratpartner_auswerten.py · Prüfung F3.3"),
        ("F3.4", "Die Vermutung", "VERMUTUNG",
         [r"\dfrac{1}{|F|} \sum_{\chi \in F} T^{\pm}_{\chi}(x) \ \approx \ -\dfrac{1}{2}\, K^{\pm}_{h}(x)"],
         "F ist eine Familie von Mustern nach F3.1, deren Führer klein gegen x sind (Blatt Z2 unten: bis etwa x hoch 0,8). "
         "Eigene Vermutung, unbewiesen. Für andere Muster gilt sie nicht: (n/3) gibt der größeren Zahl jedes Zwillingspaares "
         "über 3 ein Plus. "
         "Gemessen wird mit dem gewichteten Mittel F5.1. Das einfache Mittel links ergibt für Zwillinge bis 5·10¹¹ den Wert "
         "−4.328 bei −K/2 = −3.950.",
         "Blatt Z1 · Prüfung F3.4 (einfaches Mittel aus den Zeichensummen)"),
        ("F3.5", "Die beiden unmöglichen Fälle", "BEWIESEN",
         [r"q > 3\ \mathrm{prim}: \qquad 3 \mid q^2 + 2 \qquad \mathrm{und} \qquad q^2 - 4 = (q - 2)(q + 2)"],
         "Also ist K⁻ = 0 für Zwillinge und K⁺ = 0 für Cousins: Dort sagt die Vermutung „keine Schlagseite“ voraus. "
         "Für q = 3 gibt es die Ausnahmen (9, 11) und (5, 9); sie liegen unter 100. Bis 2·10¹¹ ist K⁻ / K⁺ gleich 0 / 5.416 "
         "(Zwillinge), 3.547 / 0 (Cousins), 2.553 / 4.090 (Sechser-Paare).",
         "Blatt Z3 · Prüfung F3.5"),
        ("F3.6", "Warum ein halbes Paar", "ÜBERSCHLAG",
         [r"\Lambda(q^2) = \ln q = \dfrac{1}{2}\, \ln(q^2)"],
         "Λ ist das natürliche Gewicht einer Primzahlpotenz (von-Mangoldt-Funktion): Λ(p) = ln p, Λ(p²) = ln p. Ein Quadrat "
         "wiegt halb so viel wie eine Primzahl gleicher Größe. Daraus folgt F3.4 nicht: Es fehlen der Ausgleich der Spalten "
         "nach Gewicht für Paare und der Schritt vom Gewicht zur Anzahl. Beides ist für Primzahlpaare unbewiesen.",
         "Blatt Z1, Kasten 3"),
    ],
    "F4  Das Münzwurf-Modell  ·  Versuch 2": [
        ("F4.1", "Das Nullmodell", "MODELLANNAHME",
         [r"P\left(n \equiv a\ \ (\mathrm{mod}\ l)\right) = \dfrac{1}{l - 2} \qquad \mathrm{mit} \quad "
          r"a \in \{1, 2, \ldots, l - 1\}, \quad a \neq v\ \mathrm{mod}\ l"],
         "Jeder erlaubte Rest a ist gleich wahrscheinlich. "
         "n ist die abgefragte Zahl eines Paares: n = p + h mit v = h, oder n = p mit v = −h. Der Rest 0 ist verboten, weil n "
         "prim ist, der Rest v, weil sonst die andere Zahl des Paares durch l teilbar wäre. Mod 8 sind die Reste 1, 3, 5, 7 "
         "gleich wahrscheinlich. Angenommen wird außerdem: Die Reste zu verschiedenen l sind unabhängig, und verschiedene "
         "Paare sind unabhängig. Das ist eine Annahme, kein Satz. Nur ein Teil davon lässt sich an den Daten sehen (F5.3).",
         "quadratpartner_auswerten.py, Kopfkommentar · Blatt Z6, Kasten 1"),
        ("F4.2", "Mittel des Legendre-Symbols", "IM MODELL",
         [r"\mu_l = \mathrm{E}\left[\left(\dfrac{n}{l}\right)\right] = -\dfrac{1}{l - 2} \left(\dfrac{v}{l}\right)"],
         "Über alle Reste außer 0 ist die Summe der Legendre-Symbole null; fehlt der Rest v, bleibt −(v/l). "
         "Beispiel l = 5, v = 2: erlaubt sind die Reste 1, 3, 4 mit den Symbolen +1, −1, +1, also μ = 1/3.",
         "quadratpartner_auswerten.py, Funktion mittelwerte · Prüfung F4.2"),
        ("F4.3", "Entkoppelte Muster", "IM MODELL",
         [r"g_S(n) = \psi(n) \cdot \prod_{l \in S} \dfrac{\left(\frac{n}{l}\right) - \mu_l}{\sqrt{1 - \mu_l^2}}, \qquad "
          r"C_S(x) = \sum_{\mathrm{Paare\ bis}\ x} g_S(n)",
          r"\mathrm{E}[C_S] = 0, \qquad \mathrm{Var}[C_S] = N(x), \qquad \mathrm{Cov}[C_S, C_{S'}] = 0 \quad (S \neq S')"],
         "S ist die Menge der Primfaktoren von m, N(x) die Zahl der Paare. Jedes Legendre-Symbol wird um sein Mittel "
         "verschoben und auf Streuung 1 gebracht. Die zweite Zeile gilt im Modell F4.1 exakt, auch zwischen verschiedenen ψ. "
         "Unkorreliert heißt nicht unabhängig.",
         "quadratpartner_auswerten.py, Funktion entkorrelieren · Prüfung F4.3 (alle Restkombinationen durchgezählt)"),
        ("F4.4", "Gewicht eines Musters", "BEWIESEN",
         [r"a_S = g_S(q^2) = \prod_{l \in S} \sqrt{\dfrac{1 - \mu_l}{1 + \mu_l}} \qquad (q\ \mathrm{prim},\ \ q \nmid 2m)"],
         "So stark schlägt ein Primzahlquadrat im entkoppelten Muster aus, denn jedes Legendre-Symbol von q² ist +1 und "
         "ψ(q²) = +1. Unter der Vermutung liegt $C_S$ deshalb im Mittel bei −½ · K · $a_S$.",
         "quadratpartner_auswerten.py, Funktion gewichte · Prüfung F4.4"),
    ],
    "F5  Schätzung, Fehler und Kurven  ·  Versuch 2": [
        ("F5.1", "Der Messwert", "DEFINITION",
         [r"\hat{\beta}(x) = \dfrac{\sum_{S} a_S \cdot C_S(x)}{\sum_{S} a_S^2}"],
         "Gewichtetes Mittel über alle Muster der Familie; die Summe läuft über S und die drei ψ. Unter der Vermutung schätzt "
         "$\\hat{\\beta}$ die Zahl −K/2. Zwillinge bis 5·10¹¹, größere Zahl: −4.351,9 bei −K/2 = −3.950; kleinere Zahl "
         "(Kontrolle, Soll 0): −943,7. Zweite Familie: −3.648 und 50.",
         "Blatt Z2 bis Z4 · quadratpartner_auswerten.py, Funktion schaetzung · Prüfung F5.1 (fünfmal)"),
        ("F5.2", "Die Fehlerangabe", "IM MODELL",
         [r"\sigma(x) = \sqrt{\dfrac{N(x)}{\sum_{S} a_S^2}}"],
         "Folgt aus F4.3: Sind die $C_S$ unkorreliert mit Varianz N, hat $\\hat{\\beta}$ diese Standardabweichung. Zwillinge "
         "bis 5·10¹¹: N = 986.222.306, σ = 421,8, also Messwert / σ = 10,3. Die Angabe ist nur so gut wie das Modell F4.1. Sie ist nicht aus der "
         "Streuung der Daten gewonnen.",
         "Blatt Z2, Z6 · quadratpartner_auswerten.py, Funktion schaetzung · Prüfung F5.2"),
        ("F5.3", "Gemessene Streuung der Muster", "MESSGRÖSSE",
         [r"s^2 = \dfrac{1}{(|F| - 1) \cdot N} \ \sum_{S} \left( C_S - \hat{\beta}\, a_S \right)^2"],
         "Im Modell wäre s² ≈ 1. Gemessen für Zwillinge, Hauptfamilie: 0,860 bei 10⁸, fallend bis 0,746 bei 5·10¹¹. Die "
         "einzelnen Muster streuen also weniger als Münzwürfe. Ob alle Muster gemeinsam schwanken, sieht s² nicht; genau "
         "das würde die Fehlerangabe F5.2 zu klein machen.",
         "Blatt Z4, Kasten 3 · Prüfung F5.3"),
        ("F5.4", "Eichung an allen Primzahlen", "BEKANNT · UNTER ANNAHMEN",
         [r"\overline{C}(x) = \dfrac{1}{|F|} \sum_{\chi \in F} \ \sum_{100 < p \leq x} \chi(p) \ \approx \ "
          r"-\dfrac{\pi(\sqrt{x}) - 4}{2}"],
         "Dieselbe Zählmaschine, angewandt auf alle Primzahlen statt auf Paare; erwartet wird F2.2. Die 4 steht für die "
         "Quadrate von 2, 3, 5 und 7, die unter 100 liegen. Bis 5·10¹¹: −28.336 ± 1.029 bei Vorhersage −28.540, mit "
         "π(√x) = 57.084. Der Fehler ist hier die Streuung über die Muster, geteilt durch die Wurzel aus ihrer Anzahl.",
         "Blatt Z2 (grau), Z4 · quadratpartner_auswerten.py, Funktion primzeile · Prüfung F5.4"),
        ("F5.5", "Die Kurven auf Blatt Z2", "DEFINITION",
         [r"\mathrm{rot} = \dfrac{\hat{\beta}^{+}}{-K^{+}/2}, \qquad \mathrm{blau} = \dfrac{\hat{\beta}^{-}}{-K^{+}/2}, \qquad "
          r"\mathrm{grau} = \dfrac{\overline{C}}{-(\pi(\sqrt{x}) - 4)/2}"],
         "Rot und Blau sind durch dieselbe Zahl geteilt. Rot liegt bei 1, wenn die Vermutung stimmt, Blau muss bei 0 liegen, "
         "Grau bei 1. Letzter Punkt: Rot 1,102, Blau +0,239. Im unteren Bild stehen dieselben Größen für die Muster mit "
         "Führer zwischen x hoch u und x hoch (u + 0,1).",
         "Blatt Z2 · quadratpartner_blaetter.py · Prüfung F5.5"),
        ("F5.6", "Zuwächse in getrennten Zählabschnitten", "IM MODELL",
         [r"\Delta_i = \hat{\beta}(x_i) - \hat{\beta}(x_{i-1}), \qquad \sigma_i = \sqrt{\sigma(x_i)^2 - \sigma(x_{i-1})^2}",
          r"z_i = \dfrac{\Delta_i + \frac{1}{2}\left(K(x_i) - K(x_{i-1})\right)}{\sigma_i}, \qquad Q = \sum_i z_i^2"],
         "Δ ist der Messwert aus den Paaren eines Abschnitts allein, weil $\\hat{\\beta}$ linear in den Zählungen ist. "
         "$\\sigma_i$ ist im Modell "
         "der Fehler dieser Paare; ohne Modell kämen Kovarianzen hinzu. Zwillinge, größere Zahl: 12 von 12 Zuwächsen "
         "negativ, Q = 11,8 bei 12 Abschnitten (gegen null: 386,3). Kontrolle: Q = 9,0. Das ist ein Konsistenzcheck der "
         "angenommenen Fehlergrößen, keine Prüfung des Modells.",
         "Blatt Z6 · quadratpartner_blaetter.py, Funktion abschnitte · Prüfung F5.6"),
        ("F5.7", "Wenn q den Führer teilt", "BEWIESEN",
         [r"q \mid m \quad \Rightarrow \quad \chi(q^2) = 0 \ \ \mathrm{statt}\ +1, \qquad "
          r"g_S(q^2) = -\dfrac{\mu_q}{1 - \mu_q}\, a_S \ \ \mathrm{statt}\ \ a_S",
          r"V_{\mathrm{einfach}} = \dfrac{1}{2} \sum_{q} \dfrac{\#\{S \ni q\}}{|F|}, \qquad "
          r"V_{\mathrm{gewichtet}} = \dfrac{1}{2} \sum_{q} \dfrac{1}{1 - \mu_q} \cdot \dfrac{\sum_{S \ni q} a_S^2}{\sum_{S} a_S^2}"],
         "Die Auswertung rechnet jedes Quadrat mit +1. Falsch ist das nur für die acht Partner-Primzahlen q = 13, 19, 29, 37, "
         "43, 47, 61, 71, und nur bei den Mustern, deren m sie enthält. V ist der Betrag, um den sich die Vorhersage −K/2 "
         "dadurch in Richtung null verschiebt. Für das einfache Mittel (F3.4): 0,575 (Hauptfamilie) und 0,840 (zweite "
         "Familie). Für den gewichteten Messwert F5.1, der auf den Blättern steht: 0,570 und 0,837 (genau 0,570275 und "
         "0,837477). Die gedruckten Zahlen sind nicht korrigiert.",
         "Blatt Z4, Punkt g · Prüfung F5.7 (zweimal)"),
        ("F5.8", "Vorzeichentest", "IM MODELL",
         [r"P\left(12\ \mathrm{von}\ 12\ \mathrm{negativ}\right) = 2^{-12} = \dfrac{1}{4096}"],
         "Gilt nur, wenn die 12 Vorzeichen unabhängig sind und ohne Effekt Plus und Minus gleich wahrscheinlich wären. "
         "Getrennte Zählabschnitte garantieren das nicht. Der Test braucht kein Modell der Fehlergrößen, wohl aber dieses "
         "Modell der Vorzeichen.",
         "Blatt Z6, Kasten 2 · Prüfung F5.8"),
        ("F5.9", "Reihenfolge der Festlegungen", "PROTOKOLL",
         [],
         "1) Die Hauptfamilie (Führer bis 10⁶) stand im ersten Auswertungsprogramm, bevor Zahlen vorlagen. 2) Die erste "
         "Auswertung bis 10¹¹ nahm das einfache Mittel der rohen Summen (F3.4). 3) Danach wurden Entkopplung und Gewichte "
         "eingeführt (F4.3, F5.1), weil die rohen Summen untereinander korreliert sind. 4) Die Zählstände 2·10¹¹ und "
         "5·10¹¹ kamen erst danach. 5) Die zweite Familie wurde nachträglich gewählt. Einen Zeitstempel von außen gibt es "
         "für keine dieser Festlegungen. Beide Mittel liegen nahe beieinander: −4.328 (einfach) und −4.352 (gewichtet).",
         "Blatt Z4, Kasten 1 · Prüfung F3.4"),
    ],
}


def umbruch(fig, x, y, text, rechts, **stil):
    """Setzt Text ab (x, y), nach gemessener Breite umbrochen. Gibt (Textobjekt, Höhe in Blattanteilen) zurück."""
    renderer = fig.canvas.get_renderer()
    for a, n in ((" ± ", "\u00a0±\u00a0"), ("(2, 4)", "(2,\u00a04)"), ("(7, 9)", "(7,\u00a09)"), ("(23, 25)", "(23,\u00a025)"),
                 ("(47, 49)", "(47,\u00a049)"), ("(9, 11)", "(9,\u00a011)"), ("(5, 9)", "(5,\u00a09)"), ("x hoch ", "x\u00a0hoch\u00a0"),
                 ("mod ", "mod\u00a0"), ("Blatt ", "Blatt\u00a0"), ("Prüfung F", "Prüfung\u00a0F"), (" = ", "\u00a0=\u00a0"),
                 (" / ", "\u00a0/\u00a0"), ("q ≥ 11", "q\u00a0≥\u00a011"), ("+ − + −", "+\u00a0−\u00a0+\u00a0−"),
                 ("+ − − +", "+\u00a0−\u00a0−\u00a0+"), ("+ + − −", "+\u00a0+\u00a0−\u00a0−"), (" %", "\u00a0%"), (" · K · ", "\u00a0·\u00a0K\u00a0·\u00a0")):
        text = text.replace(a, n)
    grenze = (rechts - x) * fig.bbox.width
    zeilen, zeile = [], ""
    for wort in text.split(" "):
        probe = (zeile + " " + wort) if zeile else wort
        t = fig.text(0, 0, probe, **stil)
        breite = t.get_window_extent(renderer).width
        t.remove()
        if breite <= grenze or not zeile:
            zeile = probe
        else:
            zeilen.append(zeile)
            zeile = wort
    zeilen.append(zeile)
    t = fig.text(x, y, "\n".join(zeilen), **stil)
    return t, t.get_window_extent(renderer).height / fig.bbox.height


TEXT = dict(fontsize=8.6, va="top", linespacing=1.5)
BELEG = dict(fontsize=7.3, va="top", color=GRAU, linespacing=1.4)
OBEN, UNTEN = 0.885, 0.076


def abschnittskopf(fig, y, abschnitt):
    kennung, titel, wozu = [teil.strip() for teil in abschnitt.replace("  ·  ", "  ").split("  ") if teil.strip()]
    linie = Line2D([0.05, 0.95], [y - 0.030, y - 0.030], color=TINTE, lw=1.1)
    fig.add_artist(linie)
    obj = [fig.text(0.05, y, kennung, fontsize=13, weight="bold", va="top"),
           fig.text(0.118, y, titel, fontsize=13, weight="bold", va="top"),
           fig.text(0.95, y - 0.004, wozu, fontsize=9, va="top", ha="right", color=GRAU), linie]
    return y - 0.048, obj


def eintrag(fig, y, nr, titel, status, formeln, text, beleg):
    """Zeichnet einen Eintrag ab y. Gibt (Unterkante, Liste der Zeichenobjekte) zurück."""
    renderer = fig.canvas.get_renderer()
    obj = [fig.text(0.05, y, nr, fontsize=10.5, weight="bold", va="top", color=STATUSFARBE[status]),
           fig.text(0.118, y, titel, fontsize=10.5, weight="bold", va="top"),
           fig.text(0.95, y - 0.0015, status, fontsize=6.6, weight="bold", va="top", ha="right", color=PAPIER,
                    bbox=dict(boxstyle="round,pad=0.35", fc=STATUSFARBE[status], ec="none"))]
    y -= 0.029
    for formel in formeln:
        t = fig.text(0.118, y, f"${formel}$", fontsize=11.5, va="top")
        kasten = t.get_window_extent(renderer)
        assert kasten.x1 / fig.bbox.width <= 0.95, f"{nr}: Formel zu breit ({kasten.x1 / fig.bbox.width:.3f})"
        obj.append(t)
        y -= kasten.height / fig.bbox.height + 0.010
    t, hoehe = umbruch(fig, 0.118, y, text, 0.95, **TEXT)
    obj.append(t)
    y -= hoehe + 0.0075
    t, hoehe = umbruch(fig, 0.118, y, beleg, 0.95, **BELEG)
    obj.append(t)
    y -= hoehe + 0.011
    linie = Line2D([0.05, 0.95], [y, y], color=RAND, lw=.6)
    fig.add_artist(linie)
    obj.append(linie)
    return y - 0.013, obj


def blaetter():
    """Setzt alle Einträge fortlaufend. Ein Abschnittskopf bleibt immer bei seinem ersten Eintrag."""
    seiten, fig, y = [], None, 0.0                       # seiten: [Figur, erste Nummer, letzte Nummer]
    for abschnitt, eintraege in FORMELN.items():
        for i, e in enumerate(eintraege):
            for versuch in (0, 1):
                if fig is None:
                    fig, y = plt.figure(figsize=A4_HOCH), OBEN
                    seiten.append([fig, e[0], e[0]])
                obj, y_neu = [], y
                if i == 0:
                    y_neu, obj = abschnittskopf(fig, y_neu - (0.012 if y < OBEN else 0), abschnitt)
                y_neu, obj2 = eintrag(fig, y_neu, *e)
                if y_neu + 0.013 >= UNTEN:
                    y = y_neu
                    seiten[-1][2] = e[0]
                    break
                assert versuch == 0, f"{e[0]} passt auf kein Blatt"
                for o in obj + obj2:                     # passt nicht mehr: auf dem nächsten Blatt neu setzen
                    o.remove()
                fig = None
    for nr, (fig, von, bis) in enumerate(seiten, 1):
        fig.text(0.05, 0.965, f"Formeln {von} bis {bis}", fontsize=20, weight="bold", va="top")
        fig.text(0.05, 0.928, f"Formelblatt {nr} von {len(seiten)}  ·  jede Formel mit Status, Programm und Prüfung",
                 fontsize=11, va="top", color=GRAU)
        fig.text(0.95, 0.965, "FORMELN", fontsize=10, weight="bold", va="top", ha="right", color=PAPIER,
                 bbox=dict(boxstyle="round,pad=0.4", fc=GRAU, ec="none"))
        umbruch(fig, 0.05, 0.022,
                "Farbe der Nummer = Status. Grün: bewiesen. Blau: bekannt, aber nur unter unbewiesenen Annahmen. Gold: Annahme, "
                "Überschlag oder Folgerung im Münzwurf-Modell. Rot: Vermutung. Grau: Definition, Messgröße oder Protokoll. "
                "Alle Formeln stehen auch in FORMELN.md; nachgerechnet werden sie von formeln_pruefen.py.",
                0.95, fontsize=8.5, va="bottom")
    for alt in glob.glob(os.path.join(AUS, "blaetter", "*.png")):
        os.remove(alt)
    with PdfPages(os.path.join(AUS, "Formelblaetter.pdf")) as pdf:
        for nr, (fig, von, bis) in enumerate(seiten, 1):
            fig.savefig(os.path.join(AUS, "blaetter", f"Formeln_{nr}_{von}_bis_{bis}.png"), dpi=200)
            pdf.savefig(fig)
            plt.close(fig)
    return [(von, bis) for _, von, bis in seiten]


def markdown():
    z = ["# Formeln der Primzahlen-Pinnwand", "",
         "Diese Datei entsteht aus `formelblaetter.py`; dieselben Formeln stehen auf den Formelblättern der Gesamtausgabe. "
         "Jede Formel trägt ihren Status, das Programm, das sie benutzt, und die Prüfung in `formeln_pruefen.py`, die sie "
         "nachrechnet.", "",
         "| Status | Bedeutung |", "|---|---|",
         "| BEWIESEN | mathematischer Satz oder elementare Rechnung |",
         "| BEKANNT · UNTER ANNAHMEN | Stand der Fachliteratur, gilt nur unter unbewiesenen Annahmen |",
         "| MODELLANNAHME, IM MODELL | Annahme des Münzwurf-Modells oder Folgerung, die nur darin gilt |",
         "| ÜBERSCHLAG | Plausibilitätsrechnung ohne Beweis |",
         "| VERMUTUNG | unbewiesen |",
         "| DEFINITION, MESSGRÖSSE, PROTOKOLL | Festlegung, gezählte Größe, Ablauf |", "",
         "Nachrechnen: `python3 formeln_pruefen.py` (etwa eine halbe Minute; braucht nur numpy und die Dateien in "
         "`ausgabe/quadratpartner/daten/` und `ausgabe/erkundung/daten/`). Das Protokoll des letzten Laufs steht in "
         "`ausgabe/quadratpartner/daten/formeln_geprueft.txt`.", "",
         "Nicht nachgerechnet wird damit: die Zählung der Siebe über 10⁸ hinaus (dafür `quadratpartner.c` und "
         "`gegencheck_nachlese.c` neu laufen lassen) und die Frage, ob das Münzwurf-Modell F4.1 zutrifft.", ""]
    for abschnitt, eintraege in FORMELN.items():
        z += [f"## {' '.join(abschnitt.split())}", ""]
        for nr, titel, status, formeln, text, beleg in eintraege:
            z += [f"### {nr} {titel}", "", f"Status: **{status}**", ""]
            for formel in formeln:
                z += ["```math", formel, "```", ""]
            z += [text, "", f"Beleg: {beleg}", ""]
    with open(os.path.join(HIER, "FORMELN.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(z))


def belege_pruefen():
    """Jede Prüfung, auf die ein Beleg verweist, muss im Protokoll von formeln_pruefen.py stehen."""
    protokoll = os.path.join(HIER, "ausgabe", "quadratpartner", "daten", "formeln_geprueft.txt")
    with open(protokoll, encoding="utf-8") as f:
        bestanden = [zeile.split("\t")[0] for zeile in f.read().splitlines()[1:]]
    nummern = [e[0] for eintraege in FORMELN.values() for e in eintraege]
    assert len(set(nummern)) == len(nummern), "Formelnummer doppelt"
    for eintraege in FORMELN.values():
        for nr, _, _, _, _, beleg in eintraege:
            for verweis in re.findall(r"Prüfung (F\d\.\d)(?: \((\w+)\))?", beleg):
                anzahl = {"": 1, "zweimal": 2, "fünfmal": 5}.get(verweis[1], 1)
                assert bestanden.count(verweis[0]) >= anzahl, f"{nr}: Prüfung {verweis[0]} fehlt im Protokoll"
    assert set(bestanden) <= set(nummern), set(bestanden) - set(nummern)
    return len(bestanden)


if __name__ == "__main__":
    geprueft = belege_pruefen()
    bereiche = blaetter()
    markdown()
    print(f"OK – {sum(len(e) for e in FORMELN.values())} Formeln auf {len(bereiche)} Blättern "
          f"({', '.join(f'{a}–{b}' for a, b in bereiche)}), FORMELN.md; {geprueft} Prüfungen im Protokoll")
