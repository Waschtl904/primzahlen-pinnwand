# Versuch 5 · Woher kommt der Überschuss bei log₁₀ y = −1,60?

Die [Fortsetzung mit drei neu gezählten Kontrollabschnitten](kontrollabschnitte/README.md) prüft den Modulo-35-Rest bei Abstand 12 in allen vier Abschnitten und vergleicht die tatsächlichen Paarendpunkte mit allen Primzahlen desselben Blocks und derselben Restklasse.

Explorative Nachrechnung vom 23. Dezember 2026 zu [PR #5](https://github.com/Waschtl904/primzahlen-pinnwand/pull/5). Zwischen einer und zwei Milliarden zeigen viele Paarmessungen positive Abweichungen. Die zusätzlichen Abstände zeigen im selben Abschnitt dasselbe Muster. In den drei Vergleichsabschnitten ist der mittlere Überschuss kleiner oder wechselt das Vorzeichen. Die folgenden Einzelprimzahlwerte prüfen, wie viel bei der Zusammenfassung der Restklassen modulo 35 nach ihren quadratischen Vorzeichen verloren geht.

## Gleiche Primzahlen, zwei verschiedene Gewichtungen

Im Zielabschnitt liegen für alle 47.374.753 Einzelprimzahlen die Anzahl und die Summe der tatsächlichen Mustergewichte je Block und Restklasse vor. Für Abstand 12 bezeichnen W die vollständige normierte Zulässigkeitsmaske modulo 35 und Q ihren Mittelwert über die Reste mit denselben Legendre-Zeichen modulo 5 und 7. Beide Gewichtungen werden auf dieselben 40 Blöcke angewandt. Die Tabelle verwendet den globalen Nenner N/√x, wobei x das geometrische Mittel der Intervallgrenzen und N die Anzahl der Einzelprimzahlen ist.

| Seite bei h = 12 | Mit W | Mit Q | Differenz W − Q | Paarmessung minus Modell |
|---|---:|---:|---:|---:|
| Größere Seite | 0,413335 | 0,423244 | −0,009909 | +0,051991 |
| Kleinere Seite | 0,350558 | 0,336095 | +0,014463 | +0,055139 |

Der mittlere Projektionsrest beider Seiten beträgt +0,002277 mit einer Blockdiagnose von 0,006528. Dafür entfällt bei jedem Jackknife-Schritt derselbe Block auf beiden Seiten. Auf das Viertel von 1,25 bis 1,50 Milliarden entfallen additive Beiträge von −0,008298 und +0,008295. In der Paarmessung muss auch die Partnerzahl prim sein. Ihr Abschnitt wird über die kleinere Paarzahl festgelegt. Eine Umrechnung des Einzelprimzahlrests in einen Fehler der Paarvorhersage ist offen. [Gewichtssummen je Rest und Block](tabellen/einzelprimzahlen35.csv) · [Prüfausgabe mit voller Genauigkeit der Anzeige](Pruefausgabe.txt)

## Weshalb sich sechs Beiträge exakt aufheben

Für die acht Multiplikatoren 1, 2, 3, 4, 6, 8, 9, 12 lauten die Quadrate modulo 35 der Reihe nach 1, 4, 9, 16, 1, 29, 11, 4. Die sechs verschiedenen Werte bilden die Gruppe der invertierbaren Quadrate modulo 35. Für jeden invertierbaren Rest a durchläuft a/u genau dessen Legendre-Zeichenzelle, wenn u diese Gruppe durchläuft. Weil das Mustergewicht am festen Endpunkt innerhalb einer Quadratfamilie und Seite gleich bleibt, summiert sich W − Q über diese sechs Masken dort exakt zu null. Bei den acht Masken bleiben die Beiträge der beiden wiederholten Klassen 1 und 4 übrig. Das sehr kleine Mittel über alle 24 Abstände und beide Seiten (−0,000039) ist daher teilweise schon durch die Abstandswahl erklärt.

## Die 16 zusätzlichen Abstände in vier Abschnitten

Jeder Abschnitt reicht von seiner Untergrenze L bis 2L. Für den Blockfehler werden die Beiträge der 32 Seitenwerte innerhalb jedes Blocks gemeinsam ausgewertet.

| L | Paarmessung minus Modell, Mittel | Blockfehler | Positive Seitenwerte |
|---:|---:|---:|---:|
| 100.000.000 | −0,000646 | 0,027636 | 21/32 |
| 316.227.760 | −0,019634 | 0,021634 | 11/32 |
| 1.000.000.000 | +0,068162 | 0,025039 | 28/32 |
| 3.162.277.640 | +0,021800 | 0,021755 | 20/32 |

Das spricht für eine gemeinsame Schwankung in diesem Abschnitt. Der Modulo-35-Rest bei h = 12 liefert keine Erklärung für einen gleichgerichteten Überschuss beider Seiten. Die Ursache des Abschnittseffekts bleibt offen. Die Blockwerte beschreiben räumliche Streuung. Die feine Klasse umfasst 92.358 Muster. Für die drei Vergleichsabschnitte liegen nur Paaraggregate vor. Der gesondert entworfene Test mit 6.222 Mustern bleibt eine eigene Untersuchung. [Abschnittsmittel](quadratfamilien/Abschnitte.csv) · [Alle Abstände und Seiten](quadratfamilien/Abstaende.csv) · [Testentwurf vom 20. November](https://github.com/Waschtl904/primzahlen-pinnwand/blob/fb9fc2eb977a8d1c9dcc0171f146a7ae9402fa5b/pruefung/2026-11-20/projektionsrest_h12_mod35/TESTFESTLEGUNG.md)

## Quellen und Nachrechnung ohne ZIP

- Die beiden früheren Berichte liegen als [Text zum Ausschlag](berichte/Pinnwand-160.txt), [Text zu den Quadratfamilien](berichte/Pinnwand-Quadratfamilien.txt) und als PDFs im [Berichtsordner](berichte/) vor.
- [Tabellenverzeichnis](tabellen/README.md) mit Spaltenerklärungen für die vollständigen CSV-Fassungen der vier NumPy-Datendateien. [Blockbeiträge der Paarmessungen](quadratfamilien/Blockbeitraege.csv) und [gemeinsame Endpunkte](quadratfamilien/Endpunkte.csv) stehen ebenfalls direkt als CSV zur Verfügung.
- [Ursprüngliches Prüfmaterial](quadratfamilien/) einschließlich der unveränderten Daten, Zählprogramme, C++-Kontrolltabelle und Prüfsummen. [Auswertung der Modulo-35-Projektion](Pinnwand-Projektionsrest.py) und [CSV-Export](export_npz.py).

Nach einem Checkout dieses Stands im Verzeichnis dieser README ausführen. Für die Nachrechnung genügen Python 3.10+ und NumPy.

```sh
python -B Pinnwand-Projektionsrest.py
```

Die Ausgabe wird auf dem Bildschirm ausgegeben und kann mit [Pruefausgabe.txt](Pruefausgabe.txt) verglichen werden. Der Prüfer gleicht 17 Datei-Prüfsummen, 168 gespeicherte Schnittmengen und 48 Seiten-Paarzahlen ab. Die Berechnung verwendet die gespeicherten Gewichte und erfordert keine neue Primzahlzählung. Der damalige Projektstand der Zählung ist [40d905b](https://github.com/Waschtl904/primzahlen-pinnwand/commit/40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b).
