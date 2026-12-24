# Messdaten als CSV

Für den Projektionsrest bei **log₁₀ y = −1,60** ist [einzelprimzahlen35.csv](einzelprimzahlen35.csv) der direkte Einstieg. Jede Zeile enthält einen Block, den Rest modulo 35, die Zahl der Einzelprimzahlen und die sechs Gewichtssummen für die Familien 6, 12, 18 auf beiden Seiten. Die Zeilen für Block 1 und Rest 2 oder 23 zum Beispiel lassen sich direkt miteinander vergleichen.

Alle vier NPZ-Dateien des Quadratfamilien-Pakets sind in diesen 23 CSV-Tabellen abgebildet. Sie haben eine Kopfzeile, UTF-8-Kodierung, Kommatrennung und Dezimalpunkte. Die Zahlen sind unnormierte Zählungen und Gewichtssummen aus den archivierten Blöcken. Die Darstellung der Gleitkommazahlen erlaubt das bitgenaue Wiedereinlesen als binary64. Auch Restklassen mit null Treffern sind enthalten. Die Daten stammen aus einer explorativen Untersuchung.

## Einzelprimzahlen und Primzahlpaare

| Dateien | Inhalt je Zeile | Felder der NPZ |
|---|---|---|
| [Einzelprimzahlen modulo 35](einzelprimzahlen35.csv) | Anzahl aller Primzahlen im Block mit diesem Rest und Summe der tatsächlichen Mustergewichte je Familie und Seite | `primecount`, `primes35` |
| Paar-Endpunkte modulo 35, Familie [6 groß](paar35_g6_gross.csv) / [klein](paar35_g6_klein.csv), [12 groß](paar35_g12_gross.csv) / [klein](paar35_g12_klein.csv), [18 groß](paar35_g18_gross.csv) / [klein](paar35_g18_klein.csv) | Anzahl und Gesamtgewicht je Abstand, Seite, Block und Rest 0 bis 34 | `c35`, `s35` |
| Paar-Endpunkte modulo 8, Familie [6](paar8_g6.csv), [12](paar8_g12.csv), [18](paar8_g18.csv) | Anzahl, Gesamtgewicht und Gewichtsanteil der Charakterfamilien 8 und −8 je Abstand, Seite, Block und Rest 1, 3, 5 oder 7 | `c8`, `s8`, `pair8` |
| Negative Zeichen, Familie [6](zeichen_g6.csv), [12](zeichen_g12.csv), [18](zeichen_g18.csv) | Gesamtgewicht der Paar-Endpunkte je Anzahl negativer Legendre-Zeichen unter den 21 verwendeten lokalen Primzahlen | `pop` |
| Gemeinsame Endpunkte, Familie [6](schnittmengen_g6.csv), [12](schnittmengen_g12.csv), [18](schnittmengen_g18.csv) | Anzahl und Gewichtssumme der Schnittmenge je Abstandspaar, Seite und Block des kleineren Abstands | `shared`, `shared_score` |
| Paarzahlen je Block, Abschnitte [1e8](paare_1e8.csv), [3e8](paare_3e8.csv), [1e9](paare_1e9.csv), [3e9](paare_3e9.csv) | Anzahl je Abstand und Block. Für die drei Vergleichsabschnitte zusätzlich beide Gewichtsanteile je Seite (`m4` für −4, `pm8` für 8 und −8 zusammen) | `cnt`, in den Vergleichsabschnitten zusätzlich `vals` |

Die Tabellen nach Resten, Zeichen und Schnittmengen gelten für den Zielabschnitt (10⁹, 2·10⁹]. Die sechs Spalten `F6_gross` bis `F18_klein` in der Einzelprimzahltabelle sind **Summen** der Gewichte F(p). Die Zahlen beider Seiten eines Abstands stammen bei den Paartabellen aus denselben Paaren. Beide Endpunkte werden dem Block der kleineren Zahl zugeordnet. Die Einzelprimzahltabelle ordnet jede Primzahl ihrem eigenen Block zu.

## Zuordnung der Achsen

Die [Abschnittsachse](abschnittsachse.csv) gibt für jeden Abschnitt die zugehörige Quelldatei und untere Grenze L an. Block b reicht von L + (b−1)·L/40 (exklusiv) bis L + b·L/40 (inklusiv), b = 1 bis 40. In den drei Vergleichsdateien ist L im Skalar `lo` gespeichert. Für den Zielabschnitt stammt L aus `radtest.py`.

Die [Abstandsachse](abstandsachse.csv) bildet die Indizes der NPZ auf Familie g, Multiplikator m und Abstand h = g·m² ab. Das Array `h` ist in allen vier NPZ identisch. Die [Vergleichsachse](vergleichsachse.csv) enthält die vollständige Tabelle `compare` samt beiden Abständen. Die Spalten mit Suffix `_index` beginnen bei null. Der Index der Seite beträgt in den NPZ 0 für `gross` und 1 für `klein`.

Der Exporteur prüft die Feldnamen und Formen aller 25 Arrays, liest jede erzeugte CSV erneut ein und vergleicht alle Zellen mit ihrer Quelle. Die 23 CSV-Dateien enthalten insgesamt 129.192 Datenzeilen.
