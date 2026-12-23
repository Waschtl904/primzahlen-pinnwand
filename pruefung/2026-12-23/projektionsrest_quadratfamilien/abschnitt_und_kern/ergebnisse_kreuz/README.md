# Abstand 12 · Die Wirkung des Musterkerns kehrt sich zwischen den beiden Abschnitten um

Explorative Diagnose, abgeschlossen am 23. Dezember 2026 vor dem getrennten Abstandstest 12 gegen 48. Verglichen wird R = S − M. S ist das mittlere Mustergewicht aller Einzelprimzahlen je Block und Rest modulo 35, gewichtet nach der tatsächlichen Häufigkeit der Paarendpunkte und normiert wie das Paarprofil. M ist die unveränderte Vorhersage für diesen Abschnitt, diesen Kern und diese Seite. P bezeichnet die tatsächliche Paarmessung. [Plan vor der Kreuzrechnung](https://github.com/Waschtl904/primzahlen-pinnwand/blob/725f5212250c72bd6cc77ea233b32239875dc5b3/pruefung/2026-12-23/projektionsrest_quadratfamilien/abschnitt_und_kern/README.md)

## Die vollständig berechneten Felder

| Abschnitt (L, 2L] | 92.358 Muster, log₁₀ d in [10,5; 11) | 114.893 Muster, log₁₀ d in [11; 11,5) | Kernwechsel, rechts minus links |
|---|---:|---:|---:|
| A, L = 1.000.000.000 | +0,083527 | **+0,000411** | **−0,083116** |
| B, L = 3.162.277.640 | **−0,008547** | +0,050420 | **+0,058967** |
| Abschnittswechsel B minus A | −0,092073 | +0,050009 | **+0,142083** |

Alle Angaben sind Mittel beider Seiten. In den neuen Kreuzfeldern ergeben sich getrennt für größere und kleinere Seite +0,01200 / −0,01118 (A mit großem Kern) und −0,01126 / −0,00584 (B mit kleinem Kern). Die gepaarten 40-Block-Diagnosen für die neuen Seitenmittel betragen 0,01913 bzw. 0,02951. [Sechs neue Werte](S_kreuz.csv) · [Alle vier Felder einschließlich S, M, P und Differenzen](vierfelder_werte.csv)

## Was das Muster trägt

Der Kernwechsel senkt den Überschuss in A und erhöht ihn in B. Die Differenz dieser zwei Kernänderungen beträgt +0,14208. Auf der größeren Seite beträgt sie +0,19147, auf der kleineren +0,09269. Für den einfachen Kernkontrast innerhalb eines Abschnitts ergeben sich gekoppelte Blockdiagnosen von 0,03373 in A und 0,04118 in B (40 Blöcke), bei zehn Gruppen 0,05146 und 0,07029. Die disjunkten Abschnitte haben jeweils eigene Blockschwankungen. Für die Interaktion werden beide Beiträge separat ausgewiesen.

Bei gleichem Gewicht für jedes der vier Felder beträgt die mittlere Änderung durch den Abschnittswechsel −0,02103, durch den Kernwechsel −0,01207. Die beiden Diagonalen unterscheiden sich im Mittel um +0,07104 (Hauptdiagonale +0,06697, Kreuzfelder −0,00407). Diese halbe Differenz der Kernänderungen ist mit den mittleren Abschnitts- und Kernänderungen auf derselben Kontrastskala vergleichbar. Die Umkehr der Wirkung ist das stärkste deskriptive Muster.

Werden je Abschnitt zehn zusammenhängende Blöcke ausgelassen, bleibt der Interaktionskontrast im Seitenmittel in allen 16 Kombinationen positiv (+0,01770 bis +0,30293). Das Vorzeichen des einfachen Kernwechsels in B bleibt in drei von vier solchen Auslassungen positiv. Die Auslassungen sind überlappende Sensitivitätsrechnungen. [Gekoppelte Kontraste](vierfelder_kontraste.csv) · [Zehntel- und Viertelauslassungen](gruppenauslassung.csv)

**Einordnung.** Die beiden erhöhten Felder haben beide das relative Klassenetikett log₁₀ y = −1,60. Die Kreuzfelder liegen bei −2,10 und −1,10. Eine Krümmung des Profils als Funktion der relativen Lage y kann daher denselben Kontrast erzeugen wie eine spezielle Wechselwirkung zwischen Abschnitt und Kern. Vier Felder mit diesen Klassenmitten entscheiden die Ursache nicht. Auch die älteren beiden Abschnitte haben bei −1,60 deutlich kleinere S−M-Seitenmittel (+0,01152 und +0,00379). S enthält die empirischen Paarhäufigkeiten. Diese Ergebnisse betreffen h = 12 und erlauben keine universelle Erklärung für alle Abstände.

Der Unterschied ist auch bei den Paarwerten sichtbar, aber S und P messen verschiedene Größen. Im unteren Kreuzfeld (A, großer Kern) betragen P−M und P−S +0,02883 und +0,02842; im oberen Kreuzfeld (B, kleiner Kern) −0,07640 und −0,06785. Die Vorzeichen dieser beiden P−S-Werte zeigen, warum aus den früheren negativen Diagonal-Seitenmitteln keine konstante Partnerkorrektur folgt.

## Daten, Nachrechnung und Kontrollen

- Die [5.600 Zellzeilen](S_kreuz_zellen.csv) geben pro Kreuzfeld, Seite, Block und Rest die zum Endpunktintervall passende Einzelprimzahlanzahl, Gewichtssumme und Paarhäufigkeit an. Für die größere Seite gelten die um 12 verschobenen Grenzen. Die [480 Blockzeilen](vierfelder_bloecke.csv) reichen zur gekoppelten Nachrechnung aller Kontraste aus.
- Alle 5.600 Zellhäufigkeiten, die Nullzellen und die Ränder wurden mit dem bisherigen Archiv kontrolliert. Eine unabhängige Aggregation mit 40-stelliger Dezimalarithmetik reproduzierte alle sechs neuen S/M/Rest-Werte und ihre Blockdiagnosen mit einer maximalen absoluten Abweichung unter 8 × 10⁻¹⁷. Eine zusätzliche Gegenprobe hat in beiden neuen Feldern Block 20 mit einem anderen Teilblockraster gerechnet. Dafür wurden die größeren Einzelprimzahlintervalle direkt um 12 verschoben; der Vergleich mit den archivierten Paarblockwerten benutzt den Projektleser. Größte Differenz der Einzelprimzahl-Gewichtssummen je Rest unter 2 × 10⁻¹⁴. [Gegenrechnung](gegenrechnung.csv) · [Stichprobe der vollständigen Blockzählung](blockprobe.csv)
- Der folgende Ablauf verwendet den Checkout des PR-Branches, Python 3.10+ und NumPy. Im Verzeichnis dieser README ausführen. Die ersten drei Befehle nach der Pfadzuweisung werten die archivierten Daten aus und berücksichtigen die Blockränder. Die anschließende Blockprobe zählt zwei Prüfblöcke. Der optionale letzte Befehl erzeugt die neuen Kreuzfelder erneut in einem eigenen Ordner.

```sh
repo_root=$(git rev-parse --show-toplevel)
python -B vierfelder.py "$repo_root" . --ausgabe nachrechnung
python -B gruppenauslassung.py nachrechnung/vierfelder_bloecke.csv
python -B gegenrechnung.py "$repo_root" .
python -B blockprobe.py "$repo_root" .
python -B ../kreuzsummen.py berechnen "$repo_root" neulauf
```
