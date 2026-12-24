# Abstand 12 · Die beiden fehlenden Flanken von S−M

**Anschlussrechnung für 1–2 Milliarden.** [Welchen Beitrag leisten Mustergewichte, zulässige Partnerreste und beobachtete Paarhäufigkeiten zur Spitze?](zellgewichtung/README.md)

**Explorative Nachrechnung vom 23. Dezember 2026.** Zwischen einer und zwei Milliarden ist −1,60 auf beiden Endpunktseiten ein striktes lokales Maximum des standardisierten Restprofils S−M. Zwischen 3,16 und 6,32 Milliarden gilt das nur für den größeren Endpunkt. Das Seitenmittel zeigt in beiden Abschnitten eine Spitze und verdeckt damit den Unterschied.

## Die vollständigen drei Klassen

S ist das normierte mittlere Mustergewicht der Einzelprimzahlen, standardisiert auf die beobachteten Paarhäufigkeiten je Block und Restklasse modulo 35. M ist die Modellvorhersage für dieselbe Seite, denselben Abschnitt und denselben Musterkern. Fett stehen die neu berechneten Flanken. Ein striktes lokales Maximum verlangt, dass die Mitte jeden ihrer beiden unmittelbaren Nachbarn übersteigt.

| Abschnitt | Endpunkt | S−M bei −2,10 | bei −1,60 | bei −1,10 | Mitte höher als beide? |
|---|---|---:|---:|---:|---|
| 1–2 Mrd. | größer | +0,01200 | +0,10205 | **−0,00471** | ja |
| | kleiner | −0,01118 | +0,06501 | **+0,04010** | ja |
| | Seitenmittel | +0,00041 | +0,08353 | **+0,01769** | ja |
| 3,16–6,32 Mrd. | größer | **+0,01608** | +0,09017 | −0,01126 | ja |
| | kleiner | **+0,02467** | +0,01067 | −0,00584 | nein |
| | Seitenmittel | **+0,02037** | +0,05042 | −0,00855 | ja |

Im ersten Abschnitt ist der kleinste Vorsprung der Mitte +0,02490 gegenüber dem rechten Nachbarn auf der kleineren Seite. Im höheren Abschnitt verläuft die kleinere Seite über alle drei Klassen fallend. Dort liegt der linke Nachbar um 0,01399 über der Mitte. [Alle drei Klassen und beide Einzelvergleiche](dreierprofile.csv) · [Neue Flanken mit S, M und Paarzahl](S_flanke.csv)

![Zwei vollständige S−M-Profile für Abstand 12. Im unteren Zahlenabschnitt hat jede Linie bei −1,60 ein Maximum. Im höheren Abschnitt fällt die Linie des kleineren Endpunkts über alle drei Klassen.](S_profil.png)

## Welcher Teil der Paarform schon im Einzelprimzahlvergleich auftritt

P bezeichnet das normierte Profil der tatsächlichen Paarendpunkte. Die Identität P−M = (S−M) + (P−S) gilt auch für jede der beiden Nachbardifferenzen und für deren Mittel C. C misst den Abstand der Mitte vom Durchschnitt ihrer beiden Nachbarn. In der Tabelle stehen die Seitenmittel. Alle Summanden wurden vor dem Runden berechnet.

| Abschnitt | Vergleich | P−M | S−M | P−S |
|---|---|---:|---:|---:|
| 1–2 Mrd. | Mitte minus links | +0,02473 | +0,08312 | −0,05838 |
| | Mitte minus rechts | +0,04352 | +0,06583 | −0,02231 |
| | C | +0,03413 | +0,07447 | −0,04035 |
| 3,16–6,32 Mrd. | Mitte minus links | −0,01556 | +0,03005 | −0,04561 |
| | Mitte minus rechts | +0,08821 | +0,05897 | +0,02924 |
| | C | +0,03632 | +0,04451 | −0,00819 |

Im ersten Abschnitt ist die Spitze bereits in S−M sichtbar. Der Übergang zu den tatsächlichen Paarendpunkten verringert den Vorsprung gegenüber beiden Nachbarn im Seitenmittel. Das rohe Paarprofil P steigt dort im Mittel von 0,21361 über 0,35287 auf 0,48815. Die Spitze gehört also zum **Rest nach Modellabzug**. [Archivierte Profilwerte](../profile.csv)

Im höheren Abschnitt liegen die Maxima der beiden Restprofile sogar auf **verschiedenen Endpunktseiten**. Beim größeren Endpunkt hat S−M eine Spitze, während bei P−M der linke Nachbar höher liegt. Beim kleineren Endpunkt fällt S−M über die drei Klassen, während P−M in der Mitte beide Nachbarn übersteigt. Der Wechsel zu den Paarendpunkten wirkt hier je nach Seite und Flanke unterschiedlich. S enthält bereits die empirischen Paarhäufigkeiten. Diese Zerlegung lokalisiert die Profilform, ihre Ursache bleibt offen. [Formzerlegung je Endpunkt mit gekoppelten Blockdiagnosen](formzerlegung.csv)

## Empfindlichkeit gegenüber den Zahlenblöcken

Jede Auslassung entfernt dieselben aufeinanderfolgenden Blöcke in allen drei Klassen und auf beiden Seiten. Anschließend wird mit der verbleibenden Paarzahl neu normiert. Gezählt wird, wie oft **beide Endpunkte in derselben Auslassung** jeweils beide Nachbarn übertreffen.

| Abschnitt | ein Block entfällt | vier Blöcke entfallen | zehn Blöcke entfallen |
|---|---:|---:|---:|
| 1–2 Mrd. | 40 von 40 | 9 von 10 | 2 von 4 |
| 3,16–6,32 Mrd. | 0 von 40 | 2 von 10 | 1 von 4 |

Die Spitze im ersten Abschnitt übersteht jede einzelne Blockauslassung. Bei den größeren Auslassungen hängt das Ergebnis davon ab, welcher Teil des Zahlenintervalls verbleibt. Die Auslassungen überlappen stark. Ihre Häufigkeiten sind Sensitivitätsangaben ohne kalibriertes Konfidenzniveau. Abschnitt, relative Klassenlage und absoluter Musterkern lassen sich auch mit diesen beiden vollständigen Profilen nicht kausal trennen. Der getrennte Vorhersagetest 12 gegen 48 bei zehn Milliarden behält sein Urteil **unentschieden**. [Alle Auslassungen](auslassungen.csv) · [Ergebnis des Abstandstests](../../abstandstest_12_48/README.md)

## Daten und Gegenprüfung

Die Programme verwenden den [Ausgangsstand a9f37bb](https://github.com/Waschtl904/primzahlen-pinnwand/tree/a9f37bb47dcafd74d4a5942cc48dad84c94a9837). Die früheren vier Felder und die Paarhäufigkeiten stammen aus dem Archiv. Neu berechnet wurden die Einzelprimzahl-Gewichtssummen für den Kern mit 72.657 Mustern bei L = 1.000.000.000 und den Kern mit 140.795 Mustern bei L = 3.162.277.640. Die Abschnitte reichen jeweils von L exklusiv bis 2L inklusiv. Jede neue Flanke umfasst 40 Blöcke, 35 Restklassen und zwei Endpunktseiten. Für größere Endpunkte wird das Einzelprimzahlintervall jedes Blocks um 12 verschoben. Die Paarpopulation beträgt 5.927.939 bzw. 16.858.761. [Alle 5.600 neuen Zellbeiträge](S_flanke_zellen.csv) · [Ältere vier Felder](../../projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/vierfelder_werte.csv)

Für jede Zelle wird die Einzelprimzahl-Gewichtssumme durch die passende Einzelprimzahlanzahl geteilt und mit der Paarzahl der Zelle gewichtet. Die Summe wird mit √(L·√2) multipliziert und durch die Gesamtpaarzahl geteilt. Leere Zellen tragen null bei. Die Modelle werden aus den archivierten Theorie-JSONs gelesen.

Eine Gegenrechnung mit 40-stelliger Dezimalarithmetik reproduziert S, M, S−M und die 40-Block-Diagnose für alle 18 Klassen-, Abschnitts- und Seitenwerte mit einer maximalen Abweichung unter 1,86·10⁻¹⁶. Die Einzelprimzahlhäufigkeiten wurden in allen 80 Blöcken je Restklasse mit dem Archiv abgeglichen. In Block 17 jedes Zahlenabschnitts wurden beide Endpunktintervalle zusätzlich nach einem anderen Verfahren gesiebt und die Kernmuster separat zusammengestellt. In diesen 140 Zellen stimmen alle Häufigkeiten exakt und die unnormierten Gewichtssummen bis auf 2·10⁻¹⁴. [Dezimalgegenrechnung](gegenrechnung.csv) · [Stichprobe der Gewichtssummen](block17.csv)

### Nachrechnen

Vom Wurzelverzeichnis dieses PR-Checkouts aus. Benötigt werden Python ab 3.10, NumPy und für die Grafik Matplotlib. Die ersten Befehle werten die veröffentlichten Zell- und Blockdaten aus. Der letzte Befehl erzeugt die neuen Einzelprimzahl-Gewichtssummen erneut.

```sh
d=pruefung/2026-12-23/profildiagnose/flanken_h12
out=$(mktemp -d)
python -B "$d/dreierprofile.py" . "$d" "$out"
python -B "$d/formzerlegung.py" . "$d" > "$out/formzerlegung.csv"
python -B "$d/block17.py" . > "$out/block17.csv"
python -B "$d/nachpruefen.py" . "$d" "$out/block17.csv" > "$out/gegenrechnung.csv"
python -B "$d/profilbild.py" "$out/dreierprofile.csv" "$out/S_profil.png"
python -B "$d/flanken_zaehlen.py" . "$out"
for f in S_flanke S_flanke_zellen dreierprofile auslassungen formzerlegung block17 gegenrechnung
do
  cmp "$d/$f.csv" "$out/$f.csv"
done
```
