# Cousins und Sechser-Paare bis 5·10¹¹: Ergebnis

Hauptfamilie (Führer bis 10⁶, 6.222 Muster), gewichteter Messwert F5.1, Fehler im Münzwurf-Modell (F5.2).
Festlegungen: `vorhersage.md`. Erzeugt von `paare_bis_5e11.py` aus `ergebnis.json` in diesem Ordner.

## Stand bis 5·10¹¹

| Fall | Paare über 100 | K | Vorhersage −K/2 | gemessen | Fehler | neben der Vorhersage | neben null | Streuung |
|---|---|---|---|---|---|---|---|---|
| Cousins, größere Zahl | 986.220.860 | 0 | 0,0 | −27,7 | 290,4 | −0,1 σ | −0,1 σ | 0,762 |
| Cousins, kleinere Zahl | 986.220.860 | 5.194 | −2.597,0 | −2.890,2 | 366,5 | −0,8 σ | −7,9 σ | 0,754 |
| Sechser-Paare, größere Zahl | 1.972.434.298 | 6.026 | −3.013,0 | −2.677,8 | 533,3 | 0,6 σ | −5,0 σ | 0,726 |
| Sechser-Paare, kleinere Zahl | 1.972.434.298 | 3.728 | −1.864,0 | −2.379,1 | 469,2 | −1,1 σ | −5,1 σ | 0,747 |

## Nur der neue Abschnitt von 2·10¹¹ bis 5·10¹¹

| Fall | Vorhersage für den Zuwachs | gemessener Zuwachs | Fehler | neben der Vorhersage | neben null |
|---|---|---|---|---|---|
| Cousins, größere Zahl | 0,0 | −33,2 | 219,2 | −0,2 σ | −0,2 σ |
| Cousins, kleinere Zahl | −823,5 | −824,4 | 276,7 | 0,0 σ | −3,0 σ |
| Sechser-Paare, größere Zahl | −968,0 | −719,7 | 402,7 | 0,6 σ | −1,8 σ |
| Sechser-Paare, kleinere Zahl | −587,5 | −964,3 | 354,2 | −1,1 σ | −2,7 σ |

## Alle 12 Zählabschnitte

| Fall | negative Zuwächse | Quadratsumme gegen die Vorhersage | Quadratsumme gegen null |
|---|---|---|---|
| Cousins, größere Zahl | 6 von 12 | 3,0 | 3,0 |
| Cousins, kleinere Zahl | 12 von 12 | 4,2 | 246,0 |
| Sechser-Paare, größere Zahl | 12 von 12 | 8,7 | 137,2 |
| Sechser-Paare, kleinere Zahl | 12 von 12 | 7,6 | 98,4 |

## Die drei Teilfamilien bis 5·10¹¹ (nach dem Muster mod 8)

| Fall | ψ = −4 | ψ = 8 | ψ = −8 |
|---|---|---|---|
| Cousins, größere Zahl | −39 ± 451 | 82 ± 537 | −122 ± 537 |
| Cousins, kleinere Zahl | −2.561 ± 570 | −3.632 ± 677 | −2.612 ± 677 |
| Sechser-Paare, größere Zahl | −3.549 ± 830 | −1.539 ± 984 | −2.593 ± 984 |
| Sechser-Paare, kleinere Zahl | −2.371 ± 730 | −2.213 ± 866 | −2.557 ± 866 |

## Lesart

- Größere Cousin-Zahl: bleibt bei null (weniger als 2 Standardabweichungen im Münzwurf-Modell, bis 5·10¹¹ und im neuen Abschnitt allein). Bewiesen ist nur K = 0: q² − 4 = (q − 2)(q + 2) ist für q > 3 nie prim (q = 3 gibt 5, das liegt unter 100). Vorhergesagt ist damit ein Mittel von null, kein Messwert von genau null.
- Die drei übrigen Fälle liegen bis 5·10¹¹ jeweils weniger als 1,2 Standardabweichungen neben der Vorhersage.
- Der neue Abschnitt allein trennt nur die kleinere Cousin-Zahl deutlich von null. Bei den Sechser-Paaren ist er mit der Vorhersage vereinbar, entscheidet aber für sich genommen wenig.
- Alle Angaben in Standardabweichungen gelten im Münzwurf-Modell (F4.1). Die vier Fälle sind untereinander und mit den Zwillingen nicht unabhängig: Es sind dieselben Primzahlen.
- Kein Beweis. Die Werte bis 2·10¹¹ waren vorher bekannt; neu ist nur der Abschnitt darüber.

## Gegenprobe der Zähldaten

Vor dem Lesen der Ergebnisse hat `gegencheck_paare.c` (zweites Sieb, Kronecker-Symbol direkt aus einer Tafel) die Abschnitte von 2·10¹¹ bis 3,5·10¹¹ und von 3,5·10¹¹ bis 5·10¹¹ neu gezählt. `gegencheck_paare.py` vergleicht mit den Fächern von `quadratpartner.c`: 6 Paarzahlen und 396 Zeichensummen (je Abschnitt 33 Muster, drei Abstände, größere und kleinere Zahl) stimmen Zahl für Zahl überein. Die Ausgaben des zweiten Siebs liegen in diesem Ordner.
Aus den beigelegten Dateien nachrechenbar (dieses Programm tut es): Für alle 33 Muster und alle drei Abstände ist die Summe der beiden Sieb-Ausgaben gleich dem Zuwachs der Zeichensummen in `zeichensummen.npz` zwischen 2·10¹¹ und 5·10¹¹ (198 Vergleiche). Das zeigt, dass die Dateien zueinander passen. Unabhängig bestätigt wird die Zählung erst, wenn jemand `gegencheck_paare.c` selbst laufen lässt (etwa 10 Minuten je Abschnitt).
Die erweiterte Auswertung gibt die Zwillinge und alle Werte bis 2·10¹¹ unverändert wieder (hier geprüft).
