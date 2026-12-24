# Abstand 12 gegen 48 · Vorhersagetest im Abschnitt von 10 bis 20 Milliarden

**Urteil nach der vorab festgelegten Regel: unentschieden.** In der primären Klasse betragen die Messunterschiede 48 minus 12 auf der größeren Seite −0,03760 und auf der kleineren +0,03578. Beide Punktschätzer liegen innerhalb der praktischen Grenze von ±0,05 Profileinheiten. Die gekoppelte räumliche Blockstreuung ist zu groß, um die Nähe in diesem Bereich zu bestätigen oder eine relevante Trennung zu zeigen.

## Zeitliche Reihenfolge und Abgrenzung

1. Im [Diagnose-Commit](https://github.com/Waschtl904/primzahlen-pinnwand/blob/5721fc3faa04a871169cf7004c69de650226c52b/pruefung/2026-12-23/projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/README.md) wurde die explorative h12-Auswertung für die bereits bekannten Abschnitte abgeschlossen. In der dortigen 2×2-Tafel kehrte sich beim Wechsel des Abschnitts die Richtung des Kernunterschieds um. Das passt auch zu einer Krümmung des Profils bei relativem log₁₀ y = −1,60.
2. Der [Vorab-Commit](https://github.com/Waschtl904/primzahlen-pinnwand/blob/582f474a35753ef906b1b8f1e58cab3f8df835f3/pruefung/2026-12-23/abstandstest_12_48/TESTPLAN.md) bindet Zielabschnitt, Haupt- und Nebenklassen, beide Seiten, den unveränderten Modellcode, die numerischen Vorhersagen und die Entscheidungsregel. Dieser GitHub-Stand wurde vor dem Zähllauf zurückgelesen. Für den Kontrast der Abstände 12 und 48 wurde im Projektbestand für dieses Intervall keine frühere Profilmessung gefunden. Im selben Zahlenbereich waren bereits andere Abstände untersucht worden.
3. Der anschließende Lauf nutzte die festgelegten Programme. Er erfasste in 40 Blöcken 48.186.022 Paare mit Abstand 12 und 48.195.440 Paare mit Abstand 48. Die Blöcke werden über die kleinere Paarzahl zugeordnet. Das System verwendete Python 3.12.16 und NumPy 2.3.5. [Alle 480 Blockzeilen](ergebnisse/paarbloecke.csv) · [Zählprotokoll](ergebnisse/zaehllauf.txt)

## Primäre Entscheidung für log₁₀ y ≈ −1,60

Die unveränderte Rechnung liefert für jeden der beiden Abstände dieselben Vorhersagen (größere Seite 0,340396, kleinere Seite 0,310947). Die Hauptklasse enthält 140.795 Muster im Intervall 11,5 ≤ log₁₀ d < 12. Der Profilwert b verwendet die Paarzahl des jeweiligen Abstands als Teil des Nenners.

| Seite | b bei h=12 | b bei h=48 | Differenz 48−12 | JK40 | JK10 | Vorab festgelegtes Diagnoseband | Urteil |
|---|---:|---:|---:|---:|---:|---|---|
| Größere | 0,347137 | 0,309540 | −0,037597 | 0,052911 | 0,058600 | [−0,15480; +0,07960] | unentschieden |
| Kleinere | 0,306339 | 0,342117 | +0,035778 | 0,071217 | 0,073019 | [−0,11026; +0,18182] | unentschieden |

Die Entscheidungsbänder verwenden je Seite das Maximum aus der Auslassung einzelner Blöcke und der Auslassung zusammenhängender Vierergruppen, jeweils mit dem vorab festgelegten Faktor 2. Sämtliche Auslassungen sind über beide Abstände und beide Endpunktseiten gekoppelt. Die Bänder beschreiben räumliche Streuung. Sie überschreiten beide Relevanzgrenzen und besitzen kein kalibriertes Konfidenzniveau. Der Seitenmittelkontrast von −0,000910 erklärt sich aus der teilweisen Aufhebung zweier entgegengesetzter Einzeldifferenzen. Für das Urteil zählen die beiden primären Seiten. [Vorhersagetabelle](vorhersage.csv) · [Alle Kontraste, Entscheidungsbänder und Urteile](ergebnisse/kontraste.csv)

## Gemeinsamer Profilrest

Der Mittelwert der gemessenen Profile beider Abstände liegt in der Hauptklasse auf der größeren Seite um −0,01206 und auf der kleineren um +0,01328 neben M. Über beide Seiten gemittelt ergibt das +0,000612 (JK40 0,03002). Die Seitenmittel der gemeinsamen Paarreste in den Nachbarklassen −1,10 und −2,10 betragen −0,01360 und −0,03375. Das sind sekundäre Größen. Dieses Paarergebnis lässt sich nicht unmittelbar mit dem h12-Standardisierungsrest S−M der vorherigen 2×2-Untersuchung gleichsetzen. [Gemeinsame Profile und Blockdiagnosen](ergebnisse/gemeinsames_profil.csv)

## Technische Gegenprüfungen und direkt lesbare Dateien

- Eine unabhängige C++17-Zählung bestätigt alle 80 Paarzahlen je Block und Abstand, einschließlich der Grenzen. [CSV](ergebnisse/pruefung/paarzahlen.csv) · [C++-Quelle](ergebnisse/pruefung/paarzahlen.cpp) · [Vergleichsskript](ergebnisse/pruefung/paarzahlen_vergleichen.py) · [Prüfprotokoll](ergebnisse/pruefung/paarzahlen_pruefung.txt)
- Für Block 20 wurden die vier unnormierten Gewichtssummen der Hauptklasse auf einem anderen Weg geprüft. Die Endpunkte wurden mit einem anderen Teilblockraster und dem Schnitt verschobener Primzahllisten bestimmt. Die Gewichtung stammt aus derselben Pilotdefinition, die Summierung aus einer separaten Implementierung. Beide Paarzahlen stimmen exakt; die größte absolute Differenz einer Gewichtssumme beträgt 8,89 × 10⁻¹⁶. [Kontrollwerte](ergebnisse/pruefung/block20_summen.csv) · [Abgleich](ergebnisse/pruefung/block20_abgleich.csv) · [Prüfskript](ergebnisse/pruefung/block20_pruefen.py)
- Eine separate Rechnung mit 50-stelliger Dezimalarithmetik reproduzierte aus den 480 Blockzeilen zwölf Kontrast- und neun gemeinsame Profilzeilen. Bei 129 numerischen Vergleichen beträgt die größte absolute Abweichung 2,07 × 10⁻¹⁶ (aufgerundet). Beide Einzelurteile und das primäre Gesamturteil stimmen überein. [Dezimalprüfer](ergebnisse/pruefung/gegenrechnung.py) · [Prüfausgabe](ergebnisse/pruefung/pruefausgabe.txt)

In diesem Verzeichnis können die Auswertungen ohne erneute Zählung wiederholt werden. Die [Testfestlegung](TESTPLAN.md) beschreibt außerdem den Zähllauf ab den ganzen Zahlen.

```sh
python -B auswerten.py ergebnisse/paarbloecke.csv
python -B gemeinsames_profil.py ergebnisse/paarbloecke.csv vorhersage.csv
python -B ergebnisse/pruefung/gegenrechnung.py ergebnisse vorhersage.csv
python -B ergebnisse/pruefung/paarzahlen_vergleichen.py ergebnisse/pruefung/paarzahlen.csv ergebnisse/paarbloecke.csv
```
