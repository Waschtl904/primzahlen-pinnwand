# Überträgt sich die Wirkung der Partnerreste bei Abstand 12?

**Gesamturteil nach dem vorab veröffentlichten Testplan: unentschieden.** Im neuen Abschnitt (31.622.760, 63.245.520] haben beide Änderungen das vorhergesagte Vorzeichen. Am größeren Endpunkt ist die Zunahme der Wölbung groß genug, um die festgelegte Regel zu erfüllen. Am kleineren Endpunkt ist der Schätzwert negativ, sein Diagnoseband umfasst aber auch null und positive Werte. [Festlegung und Modellwerte vor der Messung](https://github.com/Waschtl904/primzahlen-pinnwand/blob/0b7276431c24ef5733c84a814a934faff63a045a/pruefung/2026-12-23/uebertragung_partnerreste_h12/TESTPLAN.md)

## Die zwei primären Ergebnisse

ΔC misst die Änderung der Wölbung bei −1,60, wenn von allen Einzelprimzahlen auf jene mit zulässigem Partnerrest modulo 35 gewechselt wird. Wölbung ist jeweils der Wert der Mitte abzüglich des Mittels der beiden Nachbarn bei −2,10 und −1,10. Das abschnitts- und seitenspezifische Modell kürzt sich in ΔC heraus. Die Tabelle zeigt das Diagnoseband mit dem tatsächlichen Vorzeichen der jeweiligen Seite.

| Endpunkt | ΔC im Entdeckungsabschnitt 1–2 Mrd. | ΔC im neuen Abschnitt | JK40 | JK10 | Diagnoseband im neuen Abschnitt | Einzelurteil |
|---|---:|---:|---:|---:|---|---|
| Größer | +0,12791 | **+0,11460** | 0,03748 | 0,02268 | [+0,03964; +0,18957] | gestützt |
| Kleiner | −0,04311 | **−0,03059** | 0,03189 | 0,04117 | [−0,11293; +0,05175] | unentschieden |

Der Plan verlangt auf der größeren Seite ein ganzes Band oberhalb von +0,020 und auf der kleineren ein ganzes Band unterhalb von −0,020, damit die gemeinsame Vorhersage als gestützt gilt. Die kleinere Seite verfehlt auch das Kriterium für ein Ergebnis gegen die festgelegte Stärke. Die Bänder beschreiben räumliche Empfindlichkeit nach einer projektinternen Entscheidungsregel ohne kalibriertes Konfidenzniveau. [Entscheidungswerte](ergebnisse/entscheidung.csv) · [Maschinenlesbares Gesamturteil](ergebnisse/gesamturteil.txt)

Die vier Viertelauslassungen belassen ΔC am größeren Endpunkt zwischen +0,09599 und +0,13529. Am kleineren Endpunkt ergeben sich nach Weglassen des ersten Viertels **+0,02378**, nach Weglassen der übrigen Viertel −0,03458, −0,02889 und −0,08218. Pro Auslassung entfallen dieselben Blöcke in allen Klassen und auf beiden Seiten. Die Gruppen überlappen in ihren verbleibenden Daten. [Alle gekoppelten Auslassungen](ergebnisse/auslassungen.csv)

## Was mit der Profilform passiert

Im neuen Abschnitt macht die Auswahl der Partnerreste das Profil am größeren Endpunkt weniger stark nach unten gewölbt. C steigt von −0,12640 auf −0,01179. An der Mitte entsteht dabei keine Spitze: Nach Modellabzug liegt sie unter dem linken und knapp über dem rechten Nachbarn. Am kleineren Endpunkt sinkt C von −0,00842 auf −0,03901. Dort wird die Mitte zum lokalen Minimum.

| Endpunkt | Gewichtung | Rest bei −2,10 | bei −1,60 | bei −1,10 | Lage der Mitte |
|---|---|---:|---:|---:|---|
| Größer | alle Einzelprimzahlen | +0,01197 | −0,12307 | −0,00532 | Minimum |
| Größer | zulässiger Partnerrest | +0,02359 | −0,00070 | −0,00140 | zwischen den Nachbarn |
| Kleiner | alle Einzelprimzahlen | +0,01578 | −0,01996 | −0,03886 | zwischen den Nachbarn |
| Kleiner | zulässiger Partnerrest | +0,02689 | −0,03317 | −0,01522 | Minimum |

Die Richtung der Änderung hat sich in den beiden Punktschätzern wiederholt. Ein aus der Entdeckungspopulation übertragbares beidseitiges Maximum oder eine allgemeine Korrektur des Paarmodells folgt daraus nicht. Dieser Lauf verwendete die gleiche relative Klassenlage mit anderen absoluten Musterkernen. Gemessen wurde die Auswahl nach zulässigen Resten bei 5 und 7. Tatsächliche Paarendpunkte und empirische Paarhäufigkeiten werden für diesen Vergleich nicht benötigt. [Sekundäre Restprofile und beide Nachbarvergleiche](ergebnisse/restprofile.csv)

## Daten und Prüfungen

Die drei Halbdekaden enthalten 55.433, 41.532 und 30.717 Muster. Für den größeren Endpunkt wurden die Blockgrenzen um +12 verschoben. Die Anzahlen aller Einzelprimzahlen und der Einzelprimzahlen mit zulässigem Partnerrest betragen am größeren Endpunkt 1.791.028 und 1.119.314, am kleineren 1.791.026 und 1.119.065. Die Rohdatei enthält je Seite und Block für alle 35 Reste die Einzelprimzahlanzahl und drei Gewichtssummen. [2.800 Zellzeilen](ergebnisse/zellen.csv) · [Genaue Klassenmitten und Musterzahlen](ergebnisse/baender.csv)

Eine separate 45-stellige Dezimalrechnung reproduziert ΔC, JK40, JK10 und die vier Viertelauslassungen auf beiden Seiten. Die größte Abweichung der 14 ausgegebenen Werte liegt unter 5,5·10⁻¹⁶. Zusätzlich wurden in Block 17 beide Endpunktintervalle mit eigenem Sieb und anderer Berechnung der Mustergewichte geprüft. Alle 70 Zellhäufigkeiten stimmen exakt, die 210 Gewichtssummen bis auf 7,78·10⁻¹⁶. Der wiederholte Gesamtlauf reproduziert die Ergebnisdateien bytegenau. [Dezimal-Gegenrechnung](ergebnisse/kontraste_check.csv) · [Blockstichprobe](ergebnisse/block17.csv)

## Reproduktion

Vom Wurzelverzeichnis des PR-Checkouts mit Python ab 3.10 und NumPy. Die Programme sowie die Modellwerte sind im Plan-Commit festgelegt. Zum schnellen Wiederholen der Auswertung kann `ergebnisse/zellen.csv` direkt verwendet werden.

```sh
d=pruefung/2026-12-23/uebertragung_partnerreste_h12
out=$(mktemp -d)
python -B "$d/zaehlen.py" . "$out"
python -B "$d/auswerten.py" "$out/zellen.csv" "$d/modell.csv" "$out"
python -B "$d/gegenpruefung.py" kontraste "$out/zellen.csv" > "$out/kontraste_check.csv"
python -B "$d/gegenpruefung.py" block . "$out/zellen.csv" > "$out/block17.csv"
for f in zellen.csv baender.csv entscheidung.csv gesamturteil.txt restprofile.csv auslassungen.csv kontraste_check.csv block17.csv
do
  cmp "$d/ergebnisse/$f" "$out/$f"
done
```
