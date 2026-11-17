# Primzahlen-Pinnwand – Grundstock

Thema der Wand: **Die Ordnung im Primzahlmuster – welche Struktur kommt vom Raster, und was verraten die Primzahlen selbst?**

## Erzeugen

```
python3 erzeuge_pinwand.py
```

Benötigt: Python 3, numpy, matplotlib, openpyxl. Laufzeit ca. 15 s.
Ergebnis liegt in `ausgabe/`: 15 A4-Blätter als PNG (200 dpi), ein Sammel-PDF und eine XLSX-Datei mit allen Tabellen.

## Blätter

| Nr | Blatt | Status |
|---|---|---|
| 01 | 30er-Raster 1–300 | bewiesen |
| 02 | Teilerspuren 7, 11, 13, 17 | Beobachtung → erklärt |
| 03 | Sieb des Eratosthenes | Werkzeug |
| 04 | Primzahllücken (erste 101 Primzahlen) | Beobachtung |
| 05 | Lückenhäufigkeit und Rekordlücken < 10⁶ | Beobachtung |
| 06 | Ulam-Spirale | Beobachtung |
| 07 | Sacks-Spirale | Beobachtung |
| 08 | Goldene Spirale, Fibonacci-Primzahlen | bewiesen + offen |
| 09 | Wurzelschnecke (Theodorus) | Werkzeug |
| 10 | Primzahlrad mod 30 | bewiesen |
| 11 | Restklassen mod 30, Wettlauf mod 4 | bewiesen + Beobachtung |
| 12 | π(x), x/ln x, Li(x) | bewiesen |
| 13 | Zwillingsprimzahlen | offen |
| 14 | Goldbach-Komet bis 10 000 | offen |
| 15 | Beweiskarten zum Ausschneiden | Werkzeug |

## Gegenchecks im Skript

Das Skript bricht ab, wenn einer dieser Tests fehlschlägt:

- Sieb gegen unabhängige Probedivision für 0–20 000
- π(10⁵) = 9 592, π(10⁶) = 78 498
- 8 169 Zwillingspaare unter 10⁶
- größte Lücke unter 10⁶: 492 113 → 492 227 (114)
- Faktorisierungen 2–5 000 multiplizieren zurück
- Fibonacci-Primtest gegen Probedivision (F₁–F₄₀), F₈₃ prim
- Ulam-Spirale enthält jede Zahl 1–90 601 genau einmal
- 10!+2 … 10!+10 zusammengesetzt, n²+n+41 prim für n = 0…39, 1681 = 41²
- jede Primzahl > 5 hat einen der 8 Reste mod 30

## Experiment 1: 30, 60 oder 360 Spalten?

```
python3 experiment_spaltenzahl.py
```

Dieselben Zahlen in Rastern mit 30, 60 und 360 Spalten. Ergebnis liegt in `ausgabe/experiment_spaltenzahl/`:
6 A4-Blätter (PNG, 200 dpi), ein Sammel-PDF und 3 CSV-Tabellen. Laufzeit ca. 8 s.
Das Raster mit 210 Spalten wird nicht gezeichnet; 210 steht nur als Kontrollzeile in der Auflösung.

| Nr | Blatt | Status |
|---|---|---|
| E1 | Versuchskarte mit Feldern für die eigene Vermutung | Vermutung |
| E2 | Raster mit 30 Spalten, Zahlen 1–720 | Beobachtung |
| E3 | Raster mit 60 Spalten, Zahlen 1–720 | Beobachtung |
| E4 | Raster mit 360 Spalten, Zahlen 1–36 000 | Beobachtung |
| E5 | Gradkreis: das 360er-Raster aufgerollt | Beobachtung |
| E6 | Auflösung mit Tabellen und Beweis | bewiesen |

Blatt E6 enthält die Auflösung. Wer selbst vermuten will, füllt zuerst E1 aus.

Gegenchecks im Skript:

- kleinster Primfaktor gegen Probedivision für 2–36 000
- Anzahl heller Spalten: direktes Abzählen gegen die Eulersche Produktformel
- Kandidaten bis 10⁶: direktes Abzählen gegen Einschluss-Ausschluss
- jede Primzahl, die die Spaltenzahl nicht teilt, steht in einer hellen Spalte; keine helle Spalte bleibt leer
- Kandidatenmengen für 30, 60 und 360 werden elementweise verglichen, ebenso gegen 210
- Spurversatz: eine Zeile tiefer und d Spalten weiter ist wieder ein Vielfaches von p

### Nachuntersuchung

```
python3 entdeckungen_spaltenzahl.py
```

Prüft bis 10⁸ drei Beobachtungen zum Experiment (Quadratspalten, Tschebyschow-Schlagseite, Spurversatz über die
Nachbarn der Spaltenzahl) und schreibt `ausgabe/experiment_spaltenzahl/daten/quadratspalten.csv`. Laufzeit ca. 5 s, braucht etwa 200 MB Arbeitsspeicher.

## Nachlese zu Experiment 1: Blätter E7 bis E9

```
python3 erkundung_rechnen.py 1e11
python3 erkundung_auswerten.py
```

`erkundung_rechnen.py` zählt in Blöcken bis 10¹¹ (ca. 10 Minuten, unter 1 GB Arbeitsspeicher) und speichert 321 Zwischenstände
in `ausgabe/erkundung/daten/zaehlung_bis_1e11.npz`. Diese Datei liegt im Repository; die Auswertung läuft damit in wenigen Sekunden.
Ohne Argument zählt das Skript bis 10¹⁰ (ca. 1 Minute).

| Nr | Blatt | Status |
|---|---|---|
| E7 | Sechs Strahlen: Primzahlquadrate auf dem Gradkreis, Wettlauf der Quadratspalten | bewiesen + Beobachtung |
| E8 | Der goldene Schnitt im Primzahlrad: Schwerpunkt der Primzahlen | Beobachtung, Folgerung aus Bekanntem |
| E9 | Laborprotokoll: vier Erkundungen mit Vorhersage, Ergebnis und Quelle | Labor |

Keine der vier Erkundungen ist ein neuer mathematischer Satz. Das Laborprotokoll nennt zu jeder den Stand der Literatur.

Gegenchecks:

- π(x) und Zahl der Zwillingspaare an jeder Zehnerpotenz bis 10¹¹ gegen die bekannten Werte; größte Lücke 464
- Zwillingszahlen mod 4 gegen die veröffentlichte Tabelle in arXiv:2111.09053 (10⁸, 10⁹, 10¹⁰)
- Schwerpunkt-Vorhersage gegen Messung für alle 46 Teiler von 2520
- 31 reelle Charaktere mod 840: Mittel von Σχ(p)/π(√x) muss nahe −0,5 liegen
