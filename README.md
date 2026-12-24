# Primzahlen-Pinnwand – Gesamtpaket

Thema der Wand: **Die Ordnung im Primzahlmuster – welche Struktur kommt vom Raster, und was verraten die Primzahlen selbst?**

Stand: 17.11.2026, nach drei Prüfrunden von außen und einer eigenen Durchsicht.

Das Paket enthält alle Blätter, alle Programme, alle Formeln und die Daten, aus denen sich die gedruckten Zahlen nachrechnen lassen.
Was es nicht enthält und nicht leistet, steht im Abschnitt „Grenzen“.

## Inhalt

| Datei oder Ordner | Zweck |
|---|---|
| `ausgabe/Primzahlen-Pinnwand_Gesamtausgabe.pdf` | alle 44 Seiten: 30 Blätter, 8 Formelblätter, 5 Korrekturblätter, 1 Paketblatt |
| `FORMELN.md` | alle 32 Formeln (F1.1 bis F5.9) mit Status, Programm und Prüfung |
| `formeln_pruefen.py` | rechnet die Formeln und die gedruckten Zahlen nach (35 Prüfungen, etwa 30 Sekunden) |
| `formelblaetter.py` | erzeugt `FORMELN.md` und die Formelblätter aus derselben Liste |
| `erzeuge_pinwand.py` | Grundstock, Blätter 01 bis 15 |
| `experiment_spaltenzahl.py`, `entdeckungen_spaltenzahl.py` | Experiment 1, Blätter E1 bis E6, und die Nachuntersuchung |
| `erkundung_rechnen.py`, `erkundung_auswerten.py`, `erkundung_grosse_raeder.py` | Nachlese, Blätter E7 bis E9 |
| `gegencheck_nachlese.c` | zweites, eigenständiges Sieb bis 10¹¹ zu den Blättern E7 und E9 |
| `quadratpartner.c` | Zählwerk (Sieb) von Versuch 2 |
| `quadratpartner_auswerten.py` | Zeichensummen, Entkopplung, Gewichte, Messwert und Fehler von Versuch 2 |
| `quadratpartner_gegencheck.py` | 1.344 Zeichensummen bis 10⁸ ohne das C-Programm nachgezählt |
| `quadratpartner_export.py` | schreibt die Zeichensummen aller Muster und die Musterliste heraus |
| `quadratpartner_blaetter.py` | Blätter Z1 bis Z6 |
| `gesamtausgabe.py` | fügt alles zu einer PDF-Datei zusammen, zeichnet Korrekturblätter und Paketblatt |
| `zahlenformat.py` | Dezimalkomma und Tausenderpunkt für alle Blätter |
| `ausgabe/quadratpartner/daten/zeichensummen.npz` | rohe Zeichensummen aller 42.654 Muster an allen Zählständen |
| `ausgabe/quadratpartner/daten/musterfamilie.csv` | Liste der 42.654 Muster (ψ, Primfaktoren, Führer, Kronecker-d) |
| `ausgabe/quadratpartner/daten/ergebnis.json` | alle gedruckten Messwerte von Versuch 2 |
| `ausgabe/quadratpartner/daten/formeln_geprueft.txt` | Protokoll des letzten Laufs von `formeln_pruefen.py` |
| `ausgabe/erkundung/daten/zaehlung_bis_1e11.npz` | Zählung der Nachlese: Primzahlen je Rest mod 2520 an 321 Zählständen |

Benötigt: Python 3 mit numpy, matplotlib, openpyxl und pypdf (`pip install -r requirements.txt`); für die beiden C-Programme gcc.
Unter Windows heißt der Aufruf `python` statt `python3`.

## Nachrechnen in drei Stufen

### Stufe 1: Formeln und gedruckte Zahlen (30 Sekunden)

```
python3 formeln_pruefen.py
```

Braucht nur numpy und die beigelegten Daten. Jede der 35 Prüfungen trägt die Nummer ihrer Formel. Geprüft wird unter anderem:

- Messwert, Fehler und Streuung von Versuch 2 an allen 34 Zählständen, aus den rohen Zeichensummen neu gerechnet. Die Entkopplung
  läuft dabei auf einem zweiten Weg (Summe über Teilmengen statt Transformation). Verlangt ist Gleichheit mit `ergebnis.json` auf 10⁻⁹.
- Die Musterfamilie neu aufgezählt (6.222 und 36.432 Muster), K(x) neu gezählt.
- Das Münzwurf-Modell für die Primzahlen 5, 7, 11 und den Rest mod 8 vollständig durchgezählt: Die entkoppelten Muster haben
  dort Mittel 0, Streuung 1 und sind paarweise unkorreliert.
- 606 Zeichensummen der Zwillinge bis 10⁸ mit einem eigenen Sieb nachgezählt.
- Li(x) auf zwei Wegen, Spurversatz, Quadratreste mod 360, Schwerpunkt-Grenzwerte, Hardy–Littlewood-Faktoren, Faustregel,
  Wiederholungswerte.

### Stufe 2: alle Blätter neu zeichnen (wenige Minuten)

```
python3 erzeuge_pinwand.py
python3 experiment_spaltenzahl.py
python3 erkundung_auswerten.py
python3 quadratpartner_blaetter.py
python3 formeln_pruefen.py
python3 formelblaetter.py
python3 gesamtausgabe.py
```

### Stufe 3: die Zählungen selbst (einige Stunden)

```
python3 erkundung_rechnen.py 1e11
gcc -O2 -o gegencheck_nachlese gegencheck_nachlese.c -lm
./gegencheck_nachlese 1e11 > gegencheck.txt
gcc -O2 -o quadratpartner quadratpartner.c -lm
mkdir -p rohdaten
./quadratpartner rohdaten 0 1e7 2e7 5e7 1e8 2e8 5e8 1e9 2e9 5e9 1e10 2e10 5e10 1e11 2e11 5e11
python3 quadratpartner_gegencheck.py
python3 quadratpartner_auswerten.py
python3 quadratpartner_export.py
```

- `erkundung_rechnen.py` zählt in Blöcken bis 10¹¹ (ca. 10 Minuten, unter 1 GB Arbeitsspeicher). Ohne Argument zählt es bis 10¹⁰.
- `gegencheck_nachlese.c` braucht ca. 11 Minuten auf einem Kern.
- `quadratpartner.c` siebt abschnittsweise und sortiert Primzahlen und Paare mit Abstand 2, 4, 6 in 4 · 2²¹ Fächer
  (Rest mod 8 und Quadratrest ja/nein für die 21 Primzahlen 5 … 83). Rund 10 bis 15 Minuten je 10¹¹ auf einem Kern,
  235 MB je Zählstand. Ein Lauf lässt sich fortsetzen: `./quadratpartner rohdaten 1e11 2e11` hängt den nächsten Zählstand an.
- Der Ordner `rohdaten/` gehört nicht ins Repository (steht in `.gitignore`).
- `quadratpartner_auswerten.py [ORDNER]` und `quadratpartner_export.py [ORDNER]` brauchen je ca. 5 Minuten und 2 GB Arbeitsspeicher.

**Zum letzten Abschnitt.** Die Fächer von 2·10¹¹ bis 5·10¹¹ stammten zuerst aus einer früheren Fassung des Zählwerks, die nur
Zwillinge und Primzahlen sortierte; sie liegt nicht im Repository. Deshalb enden Cousins und Sechser-Paare auf den Blättern bei
2·10¹¹. Am 17.11.2026 wurde dieser Abschnitt mit der heutigen Fassung neu gezählt (2·10¹¹ bis 3,5·10¹¹ und 3,5·10¹¹ bis 5·10¹¹):

- Alle 3 · 8.388.608 Fächer der Zwillinge und der Primzahlen stimmen mit der ersten Zählung überein.
- Die Auswertung der neu gezählten Fächer ergibt dieselbe `ergebnis.json`, dieselben CSV-Tabellen und dieselbe `zeichensummen.npz`.

Die Konstante `GEGENPROBE_BIS` in `quadratpartner_auswerten.py` und `quadratpartner_export.py` hält den Stand der Blätter fest:
Cousins und Sechser-Paare sind dort bis 2·10¹¹ ausgewertet.

**Erweiterung bis 5·10¹¹ (nach der Gesamtausgabe, nicht auf den Blättern).** Der Ordner `ausgabe/quadratpartner/paare_bis_5e11`
enthält die Auswertung der Cousins und Sechser-Paare bis 5·10¹¹: `vorhersage.md` (Festlegung vor der Auswertung), `ergebnis.md`
(Tabellen), `ergebnis.json`, die CSV-Tabellen, `zeichensummen.npz` (rohe Zeichensummen aller 42.654 Muster, alle drei Abstände
bis 5·10¹¹) und **Blatt Z7** (`Z7_gegenprobe_bis_5e11.pdf` und `.png`). Blatt Z7 setzt Blatt Z3 fort und zeigt den Stand bis
2·10¹¹, den neuen Abschnitt allein und den Gesamtstand getrennt. Blatt Z3, die Gesamtausgabe und die Daten der Blätter bleiben unberührt.

```
python3 quadratpartner_auswerten.py ROHDATENORDNER 5e11 ausgabe/quadratpartner/paare_bis_5e11
python3 quadratpartner_export.py ROHDATENORDNER 5e11 ausgabe/quadratpartner/paare_bis_5e11
python3 paare_bis_5e11.py
python3 paare_bis_5e11_blatt.py
```

Ohne Rohdaten laufen die letzten beiden Zeilen aus den beigelegten Dateien. `paare_bis_5e11.py` prüft dabei, dass die Ausgaben
des zweiten Siebs zum Zuwachs der Zeichensummen passen (198 Vergleiche).

Gegenprobe der Zähldaten mit einem zweiten Sieb (`gegencheck_paare.c`, etwa 10 Minuten je Abschnitt):

```
gcc -O2 -o gegencheck_paare gegencheck_paare.c -lm
./gegencheck_paare 200000000000 350000000000 > a.txt
python3 gegencheck_paare.py ROHDATENORDNER/faecher_350000000000.bin "200000000000 350000000000 5697701251 285772140 285767489 571555171" a.txt
```

Ergebnis bis 5·10¹¹ (Hauptfamilie, Münzwurf-Modell): größere Cousin-Zahl −27,7 ± 290,4 bei Vorhersage 0; kleinere Cousin-Zahl
−2.890,2 ± 366,5 bei −2.597; Sechser-Paare −2.677,8 ± 533,3 bei −3.013 (größere Zahl) und −2.379,1 ± 469,2 bei −1.864 (kleinere Zahl).

**Externe Gegenprüfung am 17.11.2026 abgeschlossen.** ChatGPT hat das zweite Sieb für beide großen Abschnitte selbst
ausgeführt: sechs Paarzahlen und 396 Zeichensummen für 33 ausgewählte Muster stimmen exakt mit den mitgelieferten
Ausgaben überein. Die Auswertung der gesamten Hauptfamilie wurde außerdem mit eigenem Code aus den Rohzeichensummen
reproduziert. Das ist keine erneute Vollzählung sämtlicher Muster. Prüfprogramme und Protokolle stehen im
[Prüfpaket](pruefung/2026-11-18/Pruefpaket_Z7_und_Versuch3.zip). Frühere Hinweise auf eine noch ausstehende externe
Ausführung in Z7 und im Ergebnisdokument beschreiben den damaligen Stand.

## Versuch 3: die Abstandsregel (nach der Gesamtausgabe, nicht auf den Blättern)

Frage: Bei welchem Abstand h zeigt welche Zahl eines Primzahlpaares (p, p + h) eine Schlagseite? Aus der Vermutung
„Quadratpartner“ folgt für gerades h: Rest 2 mod 6 nur die größere Zahl, Rest 4 mod 6 nur die kleinere, Rest 0 mod 6 beide,
außer h ist eine Quadratzahl a² (36, 144, …), dann nur die kleinere. Genauer: Für h = a² gibt es zur größeren Zahl höchstens
ein Fast-Paar, nämlich (2a + 1, (a + 1)²), falls a + 1 und 2a + 1 beide prim sind. Für a = 6 ist das (13, 49) und liegt unter 100;
für a = 78 ist es (157, 6.241). Bewiesen ist daran nur, wo es keine Fast-Paare gibt.

| Datei | Inhalt |
|---|---|
| `abstandsregel_vorhersage.py` | Regel und Vorhersagen −K/2 für h = 2 bis 36, ohne Zählung von Paaren (Sekunden) |
| `abstandsregel_zaehlen.py` | Paare bis 10⁹ für alle 18 Abstände mit einem numpy-Sieb; Abgleich mit Versuch 2 für h = 2, 4, 6 (5 Minuten, 3 GB) |
| `abstandsregel_bloecke.py` | dieselbe Zählung in 100 Blöcken von 10⁷, für Fehler mit den Abhängigkeiten zwischen den Seiten |
| `abstandsregel_auswerten.py` | Vergleich nach der vorab festgelegten Lesart; Berichtigungen |
| `ausgabe/abstandsregel/vorhersage.md` | Festlegung vor der Messung (Commit `56465eb`, vor dem Zähllauf hochgeladen; bleibt unverändert, Berichtigungen stehen in `ergebnis.md`) |
| `ausgabe/abstandsregel/ergebnis.md` | Tabellen und Lesart |
| `ausgabe/abstandsregel/zeichensummen.npz` | rohe Zeichensummen der 6.222 Muster für alle Abstände, Seiten und Zählstände |

Ergebnis für die neuen Daten (10⁸ < p ≤ 10⁹): Die 13 Seiten ohne Fast-Paare liegen im Mittel bei 0,4; für die 23 Seiten mit
Vorhersage ist die Steigung „gemessen gegen vorhergesagt“ 1,016. Bis 10⁸ liegt sie bei 0,879; dort ist der Messwert bei 22 von
23 Seiten im Betrag kleiner als die Vorhersage.

| Größe | Wert | Fehler ohne Kovarianzen zwischen den Seiten | Fehler aus der Streuung der Zählblöcke |
|---|---|---|---|
| Mittel der Nullseiten, 10⁸ bis 10⁹ | 0,4 | 6,0 | 7,9 (90 Blöcke) |
| Steigung, 10⁸ bis 10⁹ | 1,016 | 0,034 | 0,050 (90 Blöcke) |
| Steigung bis 10⁸ | 0,879 | 0,018 | 0,063 (10 Blöcke) |

Die Seiten stammen aus denselben Primzahlen und sind nicht unabhängig. Für einen Vergleich mit 1 zählt deshalb der Blockfehler:
Die Steigung bis 10⁸ liegt 1,9 Blockfehler unter 1, nicht 6 Standardabweichungen. Die 2.000 Vertauschungen in `ergebnis.md` sind
ein anschaulicher Vergleich, kein geeichter Test. Kein Beweis.

## Versuch 4: Wann gilt −K/2?

Frage: In welchem Bereich der Muster gilt die Vorhersage −K/2, und wo schwächt sie sich ab? Erkundung an den alten Daten,
dann ein eingefrorenes Modell, dann ein Test an zuvor ungesehenen Messwerten für die Abstände 12 und 36 im Abschnitt
10⁹ < p ≤ 2·10⁹. Für Abstand 6 waren Daten aus demselben Primzahlbereich bereits bekannt; der neue Test ist deshalb
keine vollständig unabhängige Stichprobe auf der Ebene der Primzahlen.

| Datei | Inhalt |
|---|---|
| `versuch4_erkunden.py` | alte Zählungen (h = 2, 4, 6 und alle Primzahlen, 11 Abschnitte über 10⁸) nach Führerklassen; braucht die Rohdaten von `quadratpartner.c` |
| `versuch4_modell.py` | Profil gegen y = x/d, Fernfeld, Vergleich y gegen u, Modell b = Rand − ½·k·Anteil |
| `versuch4_zaehlen.py` | Testabschnitt in 40 Blöcken; aus 3·2²¹ erzeugten Mustern werden 1.459.725 mit 10^0,5 ≤ d < 10¹⁴ in 27 Führerklassen ausgewertet; Abgleich Fach für Fach mit `quadratpartner.c` |
| `versuch4_auswerten.py` | wendet die festgelegten Kriterien an |
| `ausgabe/versuch4/erkundung.md` | Befunde der Erkundung (kein Test) |
| `ausgabe/versuch4/vorhersage.md` | Festlegung vor der Messung: Modell, Kriterien, Schwellen |
| `ausgabe/versuch4/ergebnis.md` | Ergebnis des Tests nach den festgelegten Kriterien |
| `ausgabe/versuch4/bloecke_1e9.json`, `hauptfamilie_1e9.npz` | Zählblöcke des Tests: je Block, Seite und Führerklasse die Summe Σ a·C; rohe Zeichensummen der Hauptfamilie je Block |
| `ausgabe/versuch4/probe_h6/` | Probe der Auswertung an Abstand 6 im selben Abschnitt (alte Daten, vor dem Test) |
| `versuch4_nachlese.py`, `ausgabe/versuch4/nachlese.md` | nachträgliche Proben zum Testergebnis (nicht vorab festgelegt) |
| `versuch4_bild.py`, `ausgabe/versuch4/profil.png` | Bild: Messwerte der vier Seiten gegen y, mit Vorhersage und Modell |

Reihenfolge: Erkundung, Modell, Programme und Festlegung sind als Commit `4cef30b` hochgeladen worden, bevor der Testabschnitt
gezählt wurde. Zähl- und Auswerteprogramm sind seither unverändert.

Größen: y = x/d (Zählgrenze durch Führer des Musters), Einheit E = N/√x, b = Messwert einer Führerklasse / E, k = ΔK/E.

**Erkundung (alte Daten, kein Test).** Für Muster mit d bis etwa x/25 („Fernfeld“) ist das Verhältnis Messwert / (−ΔK/2) mit 1
vereinbar (0,96 bis 1,01 bei Fehlern von 0,02 bis 0,05). Zwischen d ≈ x/8 und d ≈ 400·x weicht der Messwert stark von −K/2 ab,
auch auf Seiten ohne Fast-Paare: Bei d ≈ x steht ein Ausschlag von etwa −1,1 E, danach wechselt das Vorzeichen. Die Profile
verschiedener Zählabschnitte fallen in y zusammen, in u = log d / log x schlechter (Quadratsumme 446 gegen 59 bei 48 Werten).

**Test (10⁹ < p ≤ 2·10⁹, Abstände 12 und 36).**

| Aussage | Ergebnis | Urteil nach festgelegtem Kriterium |
|---|---|---|
| Fernfeld, 12 größere Zahl: Verhältnis 1 | 0,943 ± 0,116 (Blockfehler) | vereinbar |
| Fernfeld, 12 kleinere Zahl: Verhältnis 1 | 0,954 ± 0,137 | vereinbar |
| Fernfeld, 36 kleinere Zahl: Verhältnis 1 | 0,796 ± 0,150 | vereinbar |
| Fernfeld, drei Seiten zusammen: Steigung 1 | 0,915 ± 0,079 | vereinbar |
| Fernfeld, 36 größere Zahl (keine Fast-Paare): b = 0 | −0,045 ± 0,042 | vereinbar |
| Übergang, 12 größere Zahl | Quadratsumme 19,8 bei 8 Werten (Schwelle 20,09) | vereinbar, knapp |
| Übergang, 12 kleinere Zahl | 15,0 | vereinbar |
| Übergang, 36 kleinere Zahl | 5,0 | vereinbar |
| Übergang, 36 größere Zahl (keine Fast-Paare) | 31,6 (Schwelle für „dagegen“ 26,12) | spricht dagegen |

Damit wird die Aussage „der Übergang hängt nur von y und k ab, für jeden durch 3 teilbaren Abstand gleich“ nach der vorab
festgelegten, modellabhängigen Schwelle verworfen. Das ist keine mathematische Widerlegung und kein unabhängig
kalibrierter Signifikanznachweis. Bestanden hat die schärfste Einzelvorhersage: Auch die Seite ohne Fast-Paare zeigt bei d ≈ x den
Ausschlag (vorhergesagt −1,09 ± 0,10, gemessen −0,99 ± 0,05). Die beiden einfachen Lesarten passen im Übergang gar nicht:
„−k/2 überall“ ergibt Quadratsummen von 533 bis 1.760, „b = 0“ 364 bis 533.

Nachlese (nachträglich): Die Abweichung der Nullseite sitzt in einer Klasse, Führer zwischen 10^8,5 und 10⁹ (20,2 von 31,6).
Dort liegen die Abstände 6, 12 und 36 auf verschiedenen Höhen; b hängt dort offenbar auch vom Abstand selbst ab. Woran, ist offen.

Grenzen: Der Test im Fernfeld trennt 1 von 0, aber nicht 1 von 0,88. Ein Abschnitt, zwei Abstände. Die vier Seiten sind nicht
unabhängig. Kriterium 2 stützt sich auf das Münzwurf-Modell; dessen Fehler sind im Übergang im Mittel um den Faktor 1,11 kleiner
als die Blockfehler. Verwandte Mathematik: Conrey, Farmer und Soundararajan, „Transition mean values of real characters“
(https://arxiv.org/abs/math/9903197), für Summen über alle ungeraden Zahlen; ob sich das Profil hier daraus herleiten lässt,
ist nicht geprüft.

**Nachtrag zur Prüfung vom 18.11.2026:** Die „volle Kovarianz“ in der Festlegung ist die 2×2-Matrix der Modellparameter
Rand und Anteil je Klasse. Sie berücksichtigt nicht alle Abhängigkeiten der Trainingsseiten und zwischen den Klassen.
Die Blockfehler im Fernfeld berücksichtigen gemeinsame Blockbeiträge, setzen für ihre Interpretation aber weiterhin
ausreichend unabhängige Blöcke voraus. Die 27 Klassen erfassen nicht alle 6.291.456 erzeugten Muster; Fernfeld
(42.654 Muster) und Übergang verwenden die korrekt ausgewählten Teilmengen. Der Modellfit benutzt sechs Beobachtungen
mit sechs unterschiedlichen k-Werten in zwei Gruppen, nicht exakt zwei k-Werte. Die ursprüngliche Festlegung, das Modell
und die Testprogramme bleiben unverändert. Prüfumfang und Nachrechnungen stehen im
[Prüfbericht](pruefung/2026-11-18/PRUEFBERICHT.md).


## Versuch 5: Folgeprobe zum Übergang (Abstände 18, 24, 30)

Frage: Woran liegt es, dass in Versuch 4 die Abstände 6, 12 und 36 in der Führerklasse 10^8,5 bis 10⁹ auf verschiedenen Höhen
lagen, und lässt sich das für 18, 24 und 30 vorhersagen?

| Datei | Inhalt |
|---|---|
| `versuch5_theorie.py` | Rechnung ohne angepasste Zahlen für b je Führerklasse, Abstand und Seite |
| `ausgabe/versuch5/herleitung.md` | Herleitung der Rechnung, Grenzen, Rechengenauigkeit, Literatur |
| `versuch5_zaehlen.py`, `versuch5_lesen.py` | Zählung eines Abschnitts in Blöcken, Führerklassen in Viertel-Zehnerpotenzen, drei Familien getrennt |
| `versuch5_pruefen.py` | neuer Rechenschritt gegen den alten; 6.480 Blocksummen gegen die Zählblöcke von Versuch 4 |
| `versuch5_erkunden.py`, `versuch5_erkundung_md.py`, `ausgabe/versuch5/erkundung.md` | Erkundung an bekannten Abständen (kein Test) |
| `versuch5_vorhersage.py`, `ausgabe/versuch5/vorhersage.json`, `vorhersage.md` | Festlegung vor der Messung: Vorhersage, Kriterien, Schwellen |
| `versuch5_auswerten.py`, `ausgabe/versuch5/ergebnis.md`, `ergebnis.json` | Ergebnis des Tests nach den festgelegten Kriterien |
| `ausgabe/versuch5/probe/` | Probe der Auswertung an den Abständen 42, 48, 66 (bekannte Daten, vor dem Test) |
| `versuch5_gegenprobe.py`, `ausgabe/versuch5/gegenprobe.md` | nach dem Test: Paare, Fast-Paare und zwei Führerklassen auf einem zweiten Rechenweg nachgezählt |
| `ausgabe/versuch5/anmerkungen.md` | nach dem Test: Auffälligkeiten und was der Test nicht zeigt |
| `versuch5_bild.py`, `ausgabe/versuch5/profil.png` | Bild: Messwerte der sechs Seiten gegen y, mit Rechnung und altem Modell |
| `ausgabe/versuch5/*.npz`, `theorie_*.json` | Zählblöcke (vier Erkundungsabschnitte, ein Testabschnitt) und die Rechnung dazu |

Reihenfolge: Rechnung, Erkundung, Programme und Festlegung sind als Commit `3dbd65e` hochgeladen worden, bevor für die Abstände
18, 24 und 30 gezählt wurde. `versuch5_theorie.py`, `versuch5_zaehlen.py`, `versuch5_auswerten.py` und `vorhersage.json` sind
seither unverändert. Das Hochladen belegt die Reihenfolge der Stände, nicht den Beginn der Rechnung auf dem eigenen Rechner.

**Die Rechnung.** Drei Zutaten: Pólyas Formel für Charaktersummen (bewiesen), die Primzahlquadrate, und die Schieflage der
Paarzahlen modulo l: Die größere Zahl eines Paares mit Abstand h kann modulo l nicht den Rest h haben. Das verschiebt das
Mittel des Legendre-Symbols auf c_l = −χ_l(h)/(l − 2) (kleinere Zahl: −h statt h; 0, wenn l den Abstand teilt). Ein Muster
mit Führer d „sieht“ dadurch auch die Führer d·Q mit Gewicht c_Q. Im Fernfeld ergibt sich −k/2 mit einem berechenbaren k;
im Übergang hängt b von den Vorzeichen χ_5(h), χ_7(h), χ_11(h), … ab. Beispiel: χ_5(6) = χ_5(36) = +1, χ_5(12) = −1. Das ist
der Unterschied, an dem das Modell aus Versuch 4 gescheitert ist. Die Rechnung ist eine Überschlagsrechnung, kein Beweis.

**Erkundung (bekannte Daten, kein Test).** Quadratsummen im Übergang gegen die Rechnung: 35,9 / 49,4 / 40,8 / 36,6 bei je
56 Werten (Daten aus Versuch 4, vier Abschnitte) und 136,8 / 112,1 / 127,5 / 125,6 bei je 176 Werten (elf Abstände, vier
neu gezählte Abschnitte). „−k/2 überall“ ergibt dort 10.874 bis 30.409, „b = 0“ 3.890 bis 13.768. Außerdem: Der Messwert
folgt der erwarteten Zahl der Fast-Paare (aus der Rechnung), nicht der tatsächlich gezählten; im Übergang ist der Hebel der
Differenz mit 0 vereinbar (zum Beispiel −0,03 ± 0,34 in der auffälligen Klasse).

**Test (10⁹ < p ≤ 2·10⁹, Abstände 18, 24, 30, 40 Blöcke).**

| Kriterium | Ergebnis | Schwellen (vereinbar bis / dagegen über) | Urteil |
|---|---|---|---|
| A1: auffällige Klasse, Quadratsumme der sechs Abweichungen | 5,4 | 16,81 / 22,46 | vereinbar |
| A2: auffällige Klasse, gemeinsames Mittel in Blockfehlern | 0,1 (−0,008 ± 0,077) | 2 / 3 | vereinbar |
| B1: ganzer Übergang, 48 Werte | 43,3 | 73,68 / 84,04 | vereinbar |
| B2: ganzer Übergang, Klassenmittel mit gemeinsamem Blockfehler, 8 Werte | 5,6 | 20,09 / 26,12 | vereinbar |
| B3: größte Quadratsumme einer Seite (30, größere Zahl) | 15,6 | – / 26,12 | vereinbar |
| C1: Rand des Fernfelds, zwölf Werte | 9,7 | 26,22 / 32,91 | vereinbar |
| C2: tiefes Fernfeld, Messwert / (−k_erwartet/2), sechs Seiten | 1,020 ± 0,103 | 2 / 3 Blockfehler neben 1 | vereinbar |

Zum Vergleich mit denselben Messwerten und Blockfehlern: In der auffälligen Klasse ergibt das Modell aus Versuch 4 49,8,
„−k/2 überall“ 33,6 und „b = 0“ 198,3 (Rechnung: 5,6). Über den ganzen Übergang: 161,5, 7.429 und 2.454 (Rechnung: 43,3 mit
Toleranz).

Auffällig (nachträglich, `anmerkungen.md`): Zwei Einzelwerte liegen deutlich neben der Rechnung – Abstand 30, größere Zahl,
Klasse log₁₀ y = −1,60 (0,42 ± 0,03 gegen 0,28; 3,6 Fehler) und Abstand 18, kleinere Zahl, Klasse −0,10 (−1,03 ± 0,06 gegen
−0,84; 2,8 Fehler). Die Klasse −1,60 liegt in diesem Abschnitt für alle Abstände etwas über der Rechnung (Test: +0,068 ± 0,028;
Erkundungsdaten desselben Abschnitts: +0,053 und +0,069), in den anderen Abschnitten nicht.

Grenzen: Die Rechnung ist nach Ansicht der Daten für 13 andere Abstände (2, 4, 6, 12, 36, 42, 48, 54, 60, 66, 72, 90, 96) und für
alle Primzahlen entstanden; sie hat keine angepassten Zahlen, aber
ihre Form ist nicht unabhängig von diesen Daten. Ein Abschnitt, drei Abstände, alle durch 3 teilbar; dieselben Primzahlen
wie in einem Teil der Erkundung. Die sechs Seiten sind nicht unabhängig (A2 und B2 berücksichtigen das, die übrigen
Quadratsummen nicht). Die Chi-Quadrat-Schwellen gelten bei 40 Blöcken nur näherungsweise. Der Test unterscheidet im Fernfeld
nicht zwischen erwarteter und tatsächlicher Zahl der Fast-Paare (1,020 ± 0,103 gegen 0,993 ± 0,100). Die Gegenprobe der
Zählung stammt vom selben Verfasser; eine Prüfung von außen steht aus. Ob die Formel in der Literatur schon steht, ist nicht
geprüft. Verwandt: Granville und Soundararajan, „Large character sums: pretentious characters and the Pólya–Vinogradov
theorem“ (https://arxiv.org/abs/math/0503113); Conrey, Farmer und Soundararajan (https://arxiv.org/abs/math/9903197);
Fiorilli, Parks und Södergren (https://arxiv.org/abs/1601.06833).

## Blätter

### Grundstock

| Nr | Blatt | Status |
|---|---|---|
| 01 | 30er-Raster 1–300 | bewiesen |
| 02 | Teilerspuren 7, 11, 13, 17 | Beobachtung → erklärt |
| 03 | Sieb des Eratosthenes | Werkzeug |
| 04 | Primzahllücken (erste 101 Primzahlen) | Beobachtung |
| 05 | Lückenhäufigkeit und Rekordlücken unter 10⁶ | Beobachtung |
| 06 | Ulam-Spirale | Beobachtung |
| 07 | Sacks-Spirale | Beobachtung |
| 08 | Fibonacci-Spirale (Näherung der goldenen Spirale), Fibonacci-Primzahlen | bewiesen + offen |
| 09 | Wurzelschnecke (Theodorus) | Werkzeug |
| 10 | Primzahlrad mod 30 | bewiesen |
| 11 | Restklassen mod 30, Wettlauf mod 4 | bewiesen + Beobachtung |
| 12 | π(x), x/ln x, Li(x) | bewiesen |
| 13 | Zwillingsprimzahlen | offen |
| 14 | Goldbach-Komet bis 10.000 | offen |
| 15 | Beweiskarten zum Ausschneiden | Werkzeug |

Gegenchecks in `erzeuge_pinwand.py` (das Skript bricht ab, wenn einer fehlschlägt):

- Sieb gegen unabhängige Probedivision für 0 bis 20.000
- π(10⁵) = 9.592, π(10⁶) = 78.498
- 8.169 Zwillingspaare unter 10⁶
- größte Lücke unter 10⁶: 492.113 → 492.227 (114)
- Faktorisierungen 2 bis 5.000 multiplizieren zurück
- Fibonacci-Primtest gegen Probedivision (F₁ bis F₄₀), F₈₃ prim
- Ulam-Spirale enthält jede Zahl 1 bis 90.601 genau einmal
- 10!+2 … 10!+10 zusammengesetzt, n²+n+41 prim für n = 0 … 39, 1681 = 41²
- jede Primzahl > 5 hat einen der 8 Reste mod 30
- Li(x) aus der Reihe gegen vier Prüfwerte und eine unabhängige Probe

### Experiment 1: 30, 60 oder 360 Spalten?

| Nr | Blatt | Status |
|---|---|---|
| E1 | Versuchskarte mit Feldern für die eigene Vermutung | Vermutung |
| E2 | Raster mit 30 Spalten, Zahlen 1–720 | Beobachtung |
| E3 | Raster mit 60 Spalten, Zahlen 1–720 | Beobachtung |
| E4 | Raster mit 360 Spalten, Zahlen 1–36.000 | Beobachtung |
| E5 | Gradkreis: das 360er-Raster aufgerollt | Beobachtung |
| E6 | Auflösung mit Tabellen und Beweis | bewiesen |

Blatt E6 enthält die Auflösung. Wer selbst vermuten will, füllt zuerst E1 aus.
Das Raster mit 210 Spalten wird nicht gezeichnet; 210 steht nur als Kontrollzeile in der Auflösung.

Gegenchecks in `experiment_spaltenzahl.py`:

- kleinster Primfaktor gegen Probedivision für 2 bis 36.000
- Anzahl heller Spalten: direktes Abzählen gegen die Eulersche Produktformel
- Kandidaten bis 10⁶: direktes Abzählen gegen Einschluss-Ausschluss
- jede Primzahl, die die Spaltenzahl nicht teilt, steht in einer hellen Spalte; keine helle Spalte bleibt leer
- Kandidatenmengen für 30, 60 und 360 werden elementweise verglichen, ebenso gegen 210
- Spurversatz: eine Zeile tiefer und s Spalten weiter ist wieder ein Vielfaches von p

`entdeckungen_spaltenzahl.py` prüft bis 10⁸ drei Beobachtungen zum Experiment (Quadratspalten, Tschebyschow-Schlagseite,
Spurversatz über die Nachbarn der Spaltenzahl). Laufzeit ca. 5 Sekunden, etwa 200 MB Arbeitsspeicher.

### Nachlese zu Experiment 1

| Nr | Blatt | Status |
|---|---|---|
| E7 | Sechs Strahlen: Primzahlquadrate auf dem Gradkreis, Wettlauf der Quadratspalten | bewiesen + Beobachtung |
| E8 | Der goldene Schnitt im Primzahlrad: Schwerpunkt der Primzahlen | Beobachtung, Folgerung aus Bekanntem |
| E9 | Laborprotokoll: vier Erkundungen mit Vorhersage, Ergebnis und Quelle | Labor |

[Potenzen auf dem 360er-Rad](pruefung/2026-12-23/zahlenrad_modulo_360/README.md) ergänzt E5 und E7 um alle zwölf Potenzbilder, die Bahn der 7 und den Vergleich mit zwei Primzahlabschnitten.

Keine der vier Erkundungen ist ein neuer mathematischer Satz. Das Laborprotokoll nennt zu jeder den Stand der Literatur.

Gegenchecks:

- π(x) und Zahl der Zwillingspaare an jeder Zehnerpotenz bis 10¹¹ gegen die bekannten Werte; größte Lücke 464
- Zwillingszahlen mod 4 gegen die veröffentlichte Tabelle in arXiv:2111.09053 (10⁸, 10⁹, 10¹⁰)
- Schwerpunkt-Vorhersage gegen Messung für alle 46 Teiler von 2520
- 31 reelle Charaktere mod 840: Mittel von Σχ(p)/π(√x) muss nahe −0,5 liegen
- `gegencheck_nachlese.c`: zweites Sieb bis 10¹¹, teilt keinen Code mit `erkundung_rechnen.py`; bestätigt die Zählwerte der
  Blätter E7 und E9 (−3.353,7 je Quadratspalte; Verhältnisse 2,6665 / 2,6666 / 2,6666 / 3,1999; Zwillingswettläufe;
  Wiederholung 3,57 % / 5,15 % / 6,27 %)

`erkundung_grosse_raeder.py` prüft die Spur aus Blatt E8, ob der senkrechte Anteil des Schwerpunkts bei großen Spaltenzahlen
systematisch negativ ist. Ergebnis über 698 Räder (3 bis 700 und 840 Spalten, gezählt bis 3·10⁸): nein.

### Versuch 2: Zwillings-Schlagseite

| Nr | Blatt | Status |
|---|---|---|
| Z1 | Die Zwillings-Schlagseite: Fast-Zwillinge, Vermutung, Begründung, Rechenbeispiel | Vermutung |
| Z2 | Der Test: gemessen gegen vorhergesagt, Tabelle, Übergangskurve | Beobachtung |
| Z3 | Die Gegenprobe: Cousins und Sechser-Paare, sechs Vorhersagen | Beobachtung |
| Z4 | Laborprotokoll 2: Zählweise, Ergebnis, Gegenchecks, offene Fragen | Labor |
| Z5 | Einordnung und Quellen | Labor |
| Z6 | Die Fehlerrechnung auf dem Prüfstand: 12 getrennte Zählabschnitte | Labor |

## Versuch 2 im Einzelnen

Eigene Vermutung „Quadratpartner“, entstanden aus Erkundung 3 der Nachlese. Für Primzahlpaare (p, p+h) über 100 und ein
Plus-Minus-Muster χ aus der untersuchten Familie (reeller Charakter mit Führer 4m oder 8m, m Produkt verschiedener
Primzahlen aus 5 … 83) soll im Mittel über viele Muster gelten:

- Summe von χ(p+h) über alle Paare bis x ≈ −½ · Anzahl der Primzahlen q ≥ 11, für die q² − h prim ist (q² − h ≤ x)
- Summe von χ(p) über alle Paare bis x ≈ −½ · Anzahl der Primzahlen q ≥ 11, für die q² + h prim ist (q² ≤ x)

Die genauen Definitionen stehen in `FORMELN.md` (F3.1 bis F3.4). Für beliebige reelle Charaktere gilt das nicht: Der Charakter
mod 3 gibt der größeren Zahl jedes Zwillingspaares über 3 ein Plus.

Daraus folgt eine Gegenprobe, die schiefgehen kann: Bei Zwillingen (h = 2) darf nur die größere Zahl Schlagseite zeigen
(q² + 2 ist für q > 3 durch 3 teilbar), bei Cousins (h = 4) nur die kleinere (q² − 4 = (q − 2)(q + 2)), bei Sechser-Paaren
(h = 6) beide. Die Ausnahmen (9, 11) und (5, 9) liegen unter 100 und werden nicht gezählt.

### Ergebnis

Hauptfamilie: 6.222 Muster mit Führer bis 10⁶. Fehlerangaben sind Standardabweichungen im Münzwurf-Modell (F4.1, F5.2).

| Paare | Zahl | gezählt bis | Vorhersage | gemessen |
|---|---|---|---|---|
| Zwillinge | größere | 5·10¹¹ | −3.950 | −4.351,9 ± 421,8 |
| Zwillinge | kleinere | 5·10¹¹ | 0 | −943,7 ± 447,4 |
| Zwillinge | größere | 2·10¹¹ | −2.708 | −2.828,4 ± 276,6 |
| Zwillinge | kleinere | 2·10¹¹ | 0 | −654,5 ± 293,4 |
| Cousins | kleinere | 2·10¹¹ | −1.773,5 | −2.065,8 ± 240,4 |
| Cousins | größere | 2·10¹¹ | 0 | 5,5 ± 190,4 |
| Sechser-Paare | kleinere | 2·10¹¹ | −1.276,5 | −1.414,8 ± 307,7 |
| Sechser-Paare | größere | 2·10¹¹ | −2.045 | −1.958,1 ± 349,7 |

- Zweite Familie (36.432 Muster, Führer über 10⁶ bis 10⁸, nicht vorab festgelegt), Zwillinge bis 5·10¹¹: −3.648 ± 176, das sind
  20,7 Standardabweichungen neben null und 1,7 neben der Vorhersage; Kontrolle 50 ± 190.
- Drei Teilfamilien der Hauptfamilie nach dem Muster mod 8 (2.548, 1.837 und 1.837 Muster; dieselben Paare, also keine
  unabhängigen Versuche): −4.783 ± 660, −4.218 ± 775, −3.891 ± 775.
- Eichung an allen Primzahlen über 100: −28.336 ± 1.029 bei erwartetem −(π(√x) − 4)/2 = −28.540.
- Blatt Z6, zwölf getrennte Zählabschnitte: Der Zuwachs der größeren Zwillingszahl ist in 12 von 12 Abschnitten negativ;
  Quadratsumme der Abweichungen von der Vorhersage 11,8 (genau 11,774), gegen null 386,3; Kontrolle 9,0 (genau 8,996).
- Offener Punkt: Die Null-Vorhersage „Zwillinge, kleinere Zahl“ liegt 2,1 Standardabweichungen unter null, und ihr Zuwachs war
  in den letzten 6 Abschnitten jedes Mal negativ. Die zweite Familie zeigt das nicht.

### Was die Fehlerangaben tragen

Die Abschnittsprüfung auf Blatt Z6 liefert einen zusätzlichen Konsistenzcheck für die angenommenen Fehlergrößen. Sie ersetzt
keine unabhängige Prüfung des Zufallsmodells, der Gewichte und der Kovarianzen. Die Angabe von 10,3 Standardabweichungen
bleibt modellabhängig. Im Einzelnen:

- „1 von 4.096“ für 12 negative Zuwächse gilt nur, wenn die Vorzeichen unabhängig sind und Plus und Minus ohne Effekt gleich
  wahrscheinlich; getrennte Abschnitte garantieren das nicht.
- Die Fehler der Abschnitte sind als Wurzel aus der Differenz der Fehlerquadrate angesetzt. Das setzt unkorrelierte Abschnitte
  voraus, wie das Münzwurf-Modell sie annimmt.
- Aus 42,8 bei 68 Werten (alle sechs Fälle) folgt nicht, dass die Fehler zu groß angesetzt sind: Die Fälle teilen sich Primzahlen.
- Die gemessene Streuung der einzelnen Muster (F5.3) liegt bei 0,86 bis 0,75 der Münzwurf-Varianz. Ob alle Muster gemeinsam
  schwanken, misst sie nicht.

### Was vorab feststand

1. Die Hauptfamilie (Führer bis 10⁶) stand im ersten Auswertungsprogramm, bevor Zahlen vorlagen.
2. Die erste Auswertung bis 10¹¹ nahm das einfache Mittel der rohen Zeichensummen.
3. Danach wurden Entkopplung und Gewichte eingeführt (F4.3, F5.1), weil die rohen Summen untereinander korreliert sind.
4. Die Zählstände 2·10¹¹ und 5·10¹¹ kamen erst danach.
5. Die zweite Familie wurde nachträglich gewählt.

Einen Zeitstempel von außen gibt es für keine dieser Festlegungen; die Entwicklung von Versuch 2 liegt in einem einzigen Commit.
Beide Mittel liegen nahe beieinander: −4.328 (einfach) und −4.352 (gewichtet) bei Vorhersage −3.950.

### Gegenchecks

- 192 Muster × 7 Zählungen bis 10⁸ auf zwei unabhängigen Wegen gleich (`quadratpartner_gegencheck.py`)
- 303 Muster × 2 Zeichensummen bis 10⁸ aus der Exportdatei mit einem dritten Sieb gleich (`formeln_pruefen.py`)
- π(x) an jeder Zehnerpotenz bis 10¹¹; Zahl der Zwillingspaare zusätzlich bei 2·10¹¹ und 5·10¹¹ (Tabelle von T. R. Nicely)
- Cousins und Sechser-Paare bei 10⁶, 10⁷, 10⁸ gegen die bekannten Werte
- Zwillingszahlen mod 4 an 7 Stellen gegen die veröffentlichte Tabelle in arXiv:2111.09053
- Eichung: dieselbe Auswertung auf alle Primzahlen über 100 angewandt muss −(π(√x) − 4)/2 ergeben
- Die zwei Fälle ohne Quadratpartner (Zwillinge kleinere Zahl, Cousins größere Zahl) müssen null ergeben

### Einordnung

Es gibt keinen Beweis und kein Urteil aus der Fachwelt. Drei Suchrunden fanden keine Arbeit, die diese Formel für Paare
(p, p+h) nennt; das ist kein Beleg für Neuheit. Der Grundgedanke, dass Primzahlquadrate Zählungen von Primzahlpaaren
korrigieren, steht für Goldbach-Summen bei Granville (2007), doi.org/10.7169/facm/1229618748. Weitere Quellen: Blatt Z5.

## Für eine Prüfung von außen

| Gebraucht wird | Liegt hier |
|---|---|
| Quelltext des Siebs und seine Parameter | `quadratpartner.c` (Kopfkommentar), Aufruf oben unter Stufe 3 |
| vollständige Liste der Muster | `ausgabe/quadratpartner/daten/musterfamilie.csv`, Definition F3.1 |
| die Zeichensummen selbst | `ausgabe/quadratpartner/daten/zeichensummen.npz` (Felder im Kopf von `quadratpartner_export.py`) |
| Definition der normierten Kurven | F5.5, `quadratpartner_blaetter.py` |
| Programm für Gewichte und Fehler | `quadratpartner_auswerten.py` (Funktionen `mittelwerte`, `entkorrelieren`, `gewichte`, `schaetzung`), zweiter Weg in `formeln_pruefen.py` |
| das Zufallsmodell | F4.1 bis F4.4 |
| was vorab feststand | Abschnitt oben, F5.9, Blatt Z4 |

## Korrekturen

Die Korrekturblätter 1 bis 5 der Gesamtausgabe nennen jeden Punkt mit früherem und jetzigem Stand.

**Erste Prüfrunde** (ChatGPT, anhand der PDFs): 17 nummerierte Punkte und ein Hinweis zur Aktualität. Alle treffen zu.
**Zweite Prüfrunde:** drei zu starke Schlüsse auf Blatt Z6 (Vorzeichentest, Quadratsumme, Addition der Fehlerquadrate). Alle drei treffen zu.
**Dritte Durchsicht** (eigene, ohne Anstoß von außen): acht Punkte.
**Dritte Prüfrunde von außen** (ChatGPT, anhand von Gesamtausgabe und Gesamtpaket): Das Prüfprogramm lief dort selbst durch
(33 von 33 Prüfungen im damaligen Stand), die Auswertung aus den Zeichensummen ergab die gedruckten Ergebnisse. Beanstandet
sind fünf Stellen im Formelanhang. Alle fünf treffen zu.
**Vierte Prüfrunde von außen** (ChatGPT, zu Versuch 3, nach der Gesamtausgabe): drei Punkte – die Ausnahme der Regel für
Quadratzahlen, Fehler ohne Kovarianzen, „durchgehend kleiner“. Alle drei treffen zu. Die Blätter der Gesamtausgabe sind nicht betroffen.

**Fünfte Prüfrunde von außen** (ChatGPT, zu Versuch 4, vor dem Zusammenführen von PR #4; `pruefung/2026-11-18/PRUEFBERICHT.md`):
vier Präzisierungen zur Festlegung von Versuch 4 – Umfang der ausgewerteten Muster, „volle Kovarianz“, „zwei Werte von k“,
„ungesehener Abschnitt“. Alle vier treffen zu. Die eingefrorene Festlegung `ausgabe/versuch4/vorhersage.md` und das Bild
`ausgabe/versuch4/profil.png` bleiben als historische Dokumente im alten Wortlaut; maßgeblich ist der Nachtrag oben.

Eigene Fehler in Zahl, Zeichnung oder Beschriftung:

| Blatt | vorher | jetzt |
|---|---|---|
| 12 | Li(10⁵) = 9.635, Li(10⁶) = 78.719 (Simpson-Regel mit 4.000 gleich breiten Streifen) | 9.629 und 78.627 (Reihe für Ei, Prüfwerte im Skript) |
| E8 | Spalte „Vorhersage“ zeigte ohne Hinweis den Mittelwert bei endlichem x (30er-Rad: 0,19 bei 135°) | Grenzwert (0,19 bei 136°; genau 0,193484 bei 136,245°) |
| Z2 | Kontrollkurve durch +K/2 geteilt, Messkurve durch −K/2; letzter Kontrollpunkt bei −0,24 | beide durch −K/2; Punkt bei +0,24 |
| Z2 | „Fehlerbalken: eine Standardabweichung im Münzwurf-Modell“, auch für die graue Eichkurve | Rot und Blau: Münzwurf-Modell; Grau: Streuung über die Muster |
| Z4 | „drei getrennte Drittel der Muster“ | drei Teilfamilien mit 2.548, 1.837 und 1.837 Mustern |
| Z6 | drei zu starke Schlüsse aus der Abschnittsprobe | Konsistenzcheck, keine Prüfung des Modells |
| F1.6 | Zähler π(x) − ω(m) ohne Voraussetzung (m = 210, x = 5 ergäbe −1) | Zahl der Primzahlen bis x, die m nicht teilen; π(x) − ω(m) nur für x ab dem größten Primfaktor von m |
| F2.5 | A als „Grenzwert von M“ | M hat keinen Grenzwert; A ist der Wert, um den M im logarithmischen Mittel liegen sollte (unter GRH und LI) |
| F5.7 | Verschiebung 0,575 und 0,840 ohne Angabe des Mittels | einfaches Mittel 0,575 und 0,840; gewichteter Messwert 0,570275 und 0,837477 |
| Versuch 3, Regel | für h = a²: „einzelne Ausnahmen mit q = a + 1 liegen unter 100“ | höchstens ein Fast-Paar, (2a + 1, (a + 1)²), wenn a + 1 und 2a + 1 prim sind; über 100 zuerst bei a = 78: (157, 6.241) |
| Versuch 3, Ergebnis | Steigung „1,02 ± 0,03“ und „0,88 ± 0,02“, Fehler ohne Kovarianzen zwischen den Seiten | 1,016 mit Blockfehler 0,050; 0,879 mit Blockfehler 0,063 |
| Versuch 3, Ergebnis | „bis 10⁸ durchgehend kleiner als die Vorhersage“ | 22 von 23; bei h = 30, größere Zahl, 111,63 gegen 110,43 |
| Versuch 4, Festlegung | „27 Klassen, alle 3·2²¹ Muster“ | die 27 Klassen enthalten 1.459.725 der 6.291.456 erzeugten Muster |
| Versuch 4, Festlegung | „volle Kovarianz“ des Modells | 2×2-Matrix von Rand und Anteil je Klasse; Abhängigkeiten zwischen Seiten und Klassen sind nicht enthalten |
| Versuch 4, Festlegung | Modell „mit nur zwei Werten von k“ angepasst | sechs Werte in zwei Gruppen (0,494; 0,582; 0,586 und 0,844; 0,944; 0,960) |
| Versuch 4, Festlegung, Bild, erste Fassung dieser Datei | „Test am ungesehenen Abschnitt“; Übergangsmodell „widerlegt“ | ungesehen waren nur die Messwerte für h = 12 und 36; die Primzahlen des Abschnitts waren für h = 6 schon benutzt. Das Modell ist nach vorab festgelegter, modellabhängiger Schwelle verworfen |

Zu ungenau oder überholt waren außerdem: Blatt Z4 „vor dem Lauf festgelegt“ (jetzt die Reihenfolge oben), Blatt Z4 zweite Familie
ohne Abstand zur Vorhersage, Blatt E7 Legende der Faustregel ohne „− 3“, Blatt 15 Karte „Unsere Wandfrage“ noch als offen,
Dezimalpunkte und uneinheitliche Tausendertrennung auf mehreren Blättern, Blatt 04 Achse mit halben Abständen.
Im Formelanhang: F2.2 als „≈“ geschrieben und nur mit GRH (jetzt: Mittelwert der logarithmischen Grenzverteilung, unter GRH
und LI wie bei Rubinstein und Sarnak), F2.7 „8 gleich wahrscheinliche Spalten“ (jetzt: unabhängig und gleichverteilt),
F3.1 Legendre-Symbol ohne den Fall 0.
Die übrigen Änderungen der ersten Runde schränken Aussagen ein, die zu weit gefasst waren (Ausnahmen für kleine Primzahlen,
Untergrenze in K(x), Geltungsbereich der Formel, „Überschlagsrechnung“ statt Herleitung, Fehlerangaben „im Münzwurf-Modell“).
Kein Messwert hat sich in einer der fünf Runden geändert.

## Grenzen

- Fehlerfreiheit lässt sich nicht garantieren. Zugesagt ist: Kein bekannter Fehler steht mehr auf den Blättern, und jeder
  gefundene ist genannt.
- Alle Prüfungen in diesem Paket stammen von derselben Hand wie die Blätter. Sie zeigen, dass Formeln, Programme und gedruckte
  Zahlen zueinander passen. Ein bestandenes Protokoll sagt nur etwas über das, was die Prüfung rechnet: Die Verschiebung
  von F5.7 war zuerst nur für das einfache Mittel geprüft, nicht für den gewichteten Messwert.
- Von außen nachvollzogen (dritte Prüfrunde): `formeln_pruefen.py` samt Nachzählung der 606 Zeichensummen bis 10⁸ und die
  Auswertung aus den Zeichensummen.
- Von außen ungeprüft sind: die Zählung der Siebe über 10⁸ hinaus, ob das Münzwurf-Modell zutrifft, und die Neuheit der Formel.
- Versuch 3, 4 und 5 stehen nicht in der Gesamtausgabe und sind von `formeln_pruefen.py` nicht erfasst. Von außen
  nachgerechnet sind aus Versuch 3 die vier Werte für h = 12 und 36 bis 10⁸ und die Steigungen, aus Versuch 4 Paarzahlen,
  Fast-Paare, Hauptfamilie und die Auswertung aus den Blockaggregaten (Prüfbericht vom 18.11.2026); die feineren Muster sind
  von außen nicht neu gezählt. Versuch 5 ist von außen ungeprüft.
- Die Vermutung ist unbewiesen.
- Das Repository ist inzwischen öffentlich. Die gedruckte Gesamtausgabe vom 17.11.2026 nennt es noch als privat.
