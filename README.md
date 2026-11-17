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
| 08 | Fibonacci-Spirale (Näherung der goldenen Spirale), Fibonacci-Primzahlen | bewiesen + offen |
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
- `gegencheck_nachlese.c`: zweites, eigenständiges Sieb bis 10¹¹ (ca. 11 Minuten); bestätigt die Zählwerte der Blätter E7 und E9
  (−3.354 je Quadratspalte, Verhältnisse 2,6665 / 2,6666 / 2,6666 / 3,1999, Zwillingswettläufe, Wiederholung 3,6 / 5,2 / 6,3 %)

## Versuch 2: Zwillings-Schlagseite (Blätter Z1 bis Z6)

Eigene Vermutung „Quadratpartner“, entstanden aus Erkundung 3 der Nachlese. Für Primzahlpaare (p, p+h) über 100 und ein
Plus-Minus-Muster χ der Spalten aus der untersuchten Familie (reeller Charakter mit Führer 4m oder 8m, m Produkt verschiedener
Primzahlen aus 5 … 83) soll im Mittel über viele Muster gelten:

- Summe von χ(p+h) über alle Paare bis x ≈ −½ · Anzahl der Primzahlen q, für die q² − h prim ist (100 < q² − h ≤ x)
- Summe von χ(p) über alle Paare bis x ≈ −½ · Anzahl der Primzahlen q, für die q² + h prim ist (100 < q² ≤ x)

Für beliebige reelle Charaktere gilt das nicht: Der Charakter mod 3 gibt jedem Zwillingspaar über 3 ein Plus.

Daraus folgt eine Gegenprobe, die schiefgehen kann: Bei Zwillingen (h = 2) darf nur die größere Zahl Schlagseite zeigen
(q² + 2 ist für q > 3 durch 3 teilbar), bei Cousins (h = 4) nur die kleinere (q² − 4 = (q − 2)(q + 2)), bei Sechser-Paaren (h = 6) beide.
Die Ausnahmen (9, 11) und (5, 9) liegen unter 100 und werden nicht gezählt.

Status: Zahlen bis 5·10¹¹ (Zwillinge) und 2·10¹¹ (Cousins, Sechser-Paare) passen zur Vermutung. Eine der beiden
Null-Vorhersagen (Zwillinge, kleinere Zahl) liegt in der Hauptauswertung rund zwei Standardabweichungen unter null; eine zweite,
größere Musterfamilie zeigt das nicht (Blatt Z4, Punkt 4f). Es gibt keinen Beweis und kein Urteil aus der Fachwelt. Drei Suchrunden fanden keine Arbeit, die diese Formel für Paare (p, p+h) nennt; das ist kein Beleg
für Neuheit. Der Grundgedanke, dass Primzahlquadrate Zählungen von Primzahlpaaren korrigieren, steht für Goldbach-Summen bei
Granville (2007), doi.org/10.7169/facm/1229618748.

```
gcc -O2 -o quadratpartner quadratpartner.c -lm
mkdir -p rohdaten
./quadratpartner rohdaten 0 1e7 2e7 5e7 1e8 2e8 5e8 1e9 2e9 5e9 1e10 2e10 5e10 1e11
python3 quadratpartner_gegencheck.py
python3 quadratpartner_auswerten.py
python3 quadratpartner_blaetter.py
```

- `quadratpartner.c` siebt abschnittsweise und sortiert Primzahlen und Paare mit Abstand 2, 4, 6 in 4 · 2²¹ Fächer
  (Rest mod 8 und Quadratrest ja/nein für die 21 Primzahlen 5 … 83). Rund 15 Minuten je 10¹¹ auf einem Kern,
  235 MB je Zählstand. Der Lauf lässt sich fortsetzen: `./quadratpartner rohdaten 1e11 2e11` hängt den nächsten Zählstand an.
- Der Ordner `rohdaten/` gehört nicht ins Repository (steht in `.gitignore`).
- `quadratpartner_auswerten.py [ORDNER]` berechnet mit einer Walsh-Hadamard-Transformation alle 3 · 2²¹ Zeichensummen je
  Zählstand und schreibt `ausgabe/quadratpartner/daten/ergebnis.json` und CSV-Tabellen (ca. 5 Minuten, 2 GB Arbeitsspeicher).
- `quadratpartner_gegencheck.py [ORDNER]` rechnet 1.344 Zeichensummen bis 10⁸ ein zweites Mal ohne das C-Programm nach
  (eigenes Sieb, Kronecker-Symbol je Zahl) und verlangt Gleichheit Zahl für Zahl (ca. 1 Minute).
- `quadratpartner_blaetter.py` zeichnet die Blätter aus `ergebnis.json` (wenige Sekunden).

| Nr | Blatt | Status |
|---|---|---|
| Z1 | Die Zwillings-Schlagseite: Fast-Zwillinge, Vermutung, Begründung, Rechenbeispiel | Vermutung |
| Z2 | Der Test: gemessen gegen vorhergesagt, Tabelle, Übergangskurve | Beobachtung |
| Z3 | Die Gegenprobe: Cousins und Sechser-Paare, sechs Vorhersagen | Beobachtung |
| Z4 | Laborprotokoll 2: Zählweise, Ergebnis, Gegenchecks, offene Fragen | Labor |
| Z5 | Einordnung und Quellen: was bekannt ist, was nicht gefunden wurde, nächste Schritte, Stand der Prüfung von außen | Labor |
| Z6 | Die Fehlerrechnung auf dem Prüfstand: 12 getrennte Zählabschnitte, alle sechs Fälle von Blatt Z3 | Labor |

Die Fehlerangaben („Standardabweichungen“) beruhen auf einem Münzwurf-Modell. Blatt Z6 stellt ihnen Zählabschnitte gegenüber,
die sich nicht überlappen: Bei der größeren Zwillingszahl ist der Zuwachs in 12 von 12 Abschnitten negativ; die Quadratsumme der
Abweichungen von der Vorhersage ist 11,8 bei 12 Abschnitten (über alle sechs Fälle 42,8 bei 68 Werten).

Was das trägt und was nicht: Die Abschnittsprüfung liefert einen zusätzlichen Konsistenzcheck für die angenommenen Fehlergrößen.
Sie ersetzt keine unabhängige Prüfung des Zufallsmodells, der Gewichte und der Kovarianzen. Die Angabe von 10,3
Standardabweichungen bleibt modellabhängig. Im Einzelnen:

- „1 von 4.096“ für 12 negative Zuwächse gilt nur, wenn die Vorzeichen unabhängig sind und Plus und Minus ohne Effekt gleich
  wahrscheinlich; getrennte Abschnitte garantieren das nicht.
- Die Fehler der Abschnitte sind als Wurzel aus der Differenz der Fehlerquadrate angesetzt. Das setzt unkorrelierte Abschnitte
  voraus, wie das Münzwurf-Modell sie annimmt.
- Aus 42,8 bei 68 Werten folgt nicht, dass die Fehler zu groß angesetzt sind: Die sechs Fälle teilen sich Primzahlen.

Hauptauswertung, vor dem Lauf festgelegt: Mittel über alle 6.222 Muster mit Führer bis 10⁶.

Gegenchecks im Skript:

- 192 Muster × 7 Zählungen bis 10⁸ auf zwei unabhängigen Wegen gleich (`quadratpartner_gegencheck.py`)
- π(x) an jeder Zehnerpotenz bis 10¹¹; Zahl der Zwillingspaare zusätzlich bei 2·10¹¹ und 5·10¹¹ (Tabelle von T. R. Nicely)
- Cousins und Sechser-Paare bei 10⁶, 10⁷, 10⁸ gegen die bekannten Werte
- Zwillingszahlen mod 4 an 7 Stellen gegen die veröffentlichte Tabelle in arXiv:2111.09053
- Eichung: dieselbe Auswertung auf alle Primzahlen über 100 angewandt muss −(π(√x) − 4)/2 ergeben (Tschebyschow-Schlagseite)
- Die zwei Fälle ohne Quadratpartner (Zwillinge kleinere Zahl, Cousins größere Zahl) müssen null ergeben

## Erkundung: große Räder

```
python3 erkundung_grosse_raeder.py
```

Prüft die Spur aus Blatt E8, ob der senkrechte Anteil des Schwerpunkts bei großen Spaltenzahlen systematisch negativ ist.
Ergebnis über 698 Räder (3 bis 700 und 840 Spalten, gezählt bis 3·10⁸): nein. Die Abweichungen liegen symmetrisch um null.
Tabelle: `ausgabe/erkundung/daten/grosse_raeder.csv`.

## Gesamtausgabe und Korrekturen vom 17.11.2026

```
python3 gesamtausgabe.py
```

Benötigt zusätzlich pypdf. Hängt die vier Sammel-PDFs aneinander und setzt drei Seiten Korrekturblatt dahinter:
`ausgabe/Primzahlen-Pinnwand_Gesamtausgabe.pdf` (33 Seiten; Grundstock quer, alle übrigen Blätter hoch).

Anlass war ein Prüfbericht von außen (ChatGPT, anhand der PDFs) mit 17 nummerierten Punkten und einem Hinweis zur Aktualität.
Alle Punkte wurden nachgerechnet und treffen zu. Das Korrekturblatt nennt zu jedem den früheren und den korrigierten Stand.
Eigene Fehler in Zahl oder Zeichnung waren drei:

| Blatt | vorher | jetzt |
|---|---|---|
| 12 | Li(10⁵) = 9.635, Li(10⁶) = 78.719 (Simpson-Regel mit 4.000 gleich breiten Streifen) | 9.629 und 78.627 (Reihe für Ei, Prüfwerte im Skript) |
| E8 | Spalte „Vorhersage“ zeigte ohne Hinweis den Mittelwert bei endlichem x (30er-Rad: 0,19 bei 135°) | Grenzwert (0,19 bei 136°; genau 0,193484 bei 136,245°) |
| Z2 | Kontrollkurve durch +K/2 geteilt, Messkurve durch −K/2; letzter Kontrollpunkt bei −0,24 | beide durch −K/2; Punkt bei +0,24 |

Die übrigen Änderungen schränken Aussagen ein, die zu weit gefasst waren (Ausnahmen für kleine Primzahlen, Untergrenze in K(x),
Geltungsbereich der Formel, „Überschlagsrechnung“ statt Herleitung, Fehlerangaben „im Münzwurf-Modell“). Messwerte haben sich
nicht geändert. Blatt 08 heißt jetzt „Fibonacci-Spirale“ (`08_fibonacci_spirale.png`, vorher `08_goldene_spirale.png`).

Eine zweite Prüfrunde am selben Tag bestätigte die Korrekturen und beanstandete drei zu starke Schlüsse auf Blatt Z6
(Vorzeichentest, Quadratsumme, Addition der Fehlerquadrate). Alle drei treffen zu; Blatt Z6 und Korrekturblatt 3 sind angepasst.

Von außen weiter ungeprüft: der Sieblauf über 10⁸ hinaus, die Zählungen der Nachlese bis 10¹¹ und die Fehlerrechnung selbst
(Zufallsmodell, Entkopplung, Gewichte, Kovarianzen).
