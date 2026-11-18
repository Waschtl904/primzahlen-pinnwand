# Versuch 4: Nachlese zum Test (nachträglich, nicht vorab festgelegt)

Geschrieben nach dem Test. Alles hier ist Erkundung an schon gesehenen Daten und entscheidet nichts. Erzeugt von `versuch4_nachlese.py`.

## 1. Wo liegt die Nullseite (Abstand 36, größere Zahl) neben dem Modell?

| log₁₀ y | Modell (nur Rand, weil k = 0) | gemessen | Abweichung in Fehlereinheiten | Beitrag zur Quadratsumme |
|---|---|---|---|---|
| 0,90 | 0,06 ± 0,13 | −0,13 ± 0,07 | −1,3 | 1,7 |
| 0,40 | 0,29 ± 0,11 | −0,26 ± 0,06 | −4,5 | 20,2 |
| −0,10 | −1,09 ± 0,10 | −0,99 ± 0,05 | 0,9 | 0,9 |
| −0,60 | 0,12 ± 0,08 | 0,11 ± 0,04 | −0,1 | 0,0 |
| −1,10 | −0,03 ± 0,07 | 0,13 ± 0,04 | 2,0 | 3,9 |
| −1,60 | 0,23 ± 0,07 | 0,21 ± 0,03 | −0,2 | 0,1 |
| −2,10 | −0,04 ± 0,06 | 0,09 ± 0,03 | 1,9 | 3,7 |
| −2,60 | 0,01 ± 0,06 | 0,08 ± 0,02 | 1,1 | 1,3 |
| Summe | | | | 31,6 |

## 2. Fehler im Übergang: Münzwurf-Modell gegen Streuung der 40 Zählblöcke

Blockfehler von b je Führerklasse, geteilt durch den Fehler im Münzwurf-Modell. Ein Wert um 1 heißt: beide stimmen überein. Der Blockfehler ist selbst auf etwa ein Neuntel unsicher.

| log₁₀ y | 6, kleinere | 6, größere | 36, größere | 36, kleinere | 12, kleinere | 12, größere |
|---|---|---|---|---|---|---|
| 0,90 | 1,09 | 1,13 | 0,91 | 1,14 | 0,89 | 0,86 |
| 0,40 | 1,18 | 1,11 | 1,26 | 1,22 | 1,21 | 1,20 |
| −0,10 | 1,15 | 1,16 | 1,08 | 0,88 | 1,23 | 1,31 |
| −0,60 | 1,53 | 1,51 | 1,32 | 1,56 | 1,91 | 1,64 |
| −1,10 | 1,02 | 1,12 | 0,94 | 1,11 | 1,14 | 1,04 |
| −1,60 | 0,87 | 1,08 | 0,96 | 0,90 | 0,92 | 0,99 |
| −2,10 | 1,01 | 1,02 | 1,06 | 0,98 | 0,90 | 0,96 |
| −2,60 | 1,04 | 1,05 | 0,80 | 0,88 | 1,08 | 1,09 |

Mittel aller 48 Verhältnisse: 1,11; kleinstes 0,80, größtes 1,91.

## 3. Hängt b im Übergang nur von y und k ab?

Sechs Seiten desselben Abschnitts 10⁹ < p ≤ 2·10⁹, geordnet nach k. Je Klasse von y eine Gerade b = Rand − ½·k·Anteil durch alle sechs Werte (Fehler im Münzwurf-Modell; die Seiten sind nicht unabhängig). Wäre das Modell richtig, läge die Quadratsumme bei etwa 4.

| log₁₀ y | 6, kleinere (k = 0,63) | 6, größere (k = 1,07) | 36, größere (k = 0,00) | 36, kleinere (k = 0,84) | 12, kleinere (k = 1,14) | 12, größere (k = 1,57) | Rand | Anteil | Quadratsumme (4 Freiheitsgrade) |
|---|---|---|---|---|---|---|---|---|---|
| 0,90 | −0,28 ± 0,09 | −0,66 ± 0,10 | −0,13 ± 0,07 | −0,55 ± 0,10 | −0,65 ± 0,11 | −0,66 ± 0,12 | −0,13 ± 0,06 | 0,82 ± 0,15 | 4,4 |
| 0,40 | −0,08 ± 0,07 | −0,21 ± 0,08 | −0,26 ± 0,06 | −0,33 ± 0,08 | −0,69 ± 0,09 | −0,99 ± 0,10 | −0,12 ± 0,05 | 0,65 ± 0,12 | 45,7 |
| −0,10 | −1,05 ± 0,06 | −1,16 ± 0,07 | −0,99 ± 0,05 | −1,00 ± 0,07 | −0,92 ± 0,08 | −0,77 ± 0,09 | −1,03 ± 0,04 | −0,09 ± 0,10 | 12,9 |
| −0,60 | 0,27 ± 0,05 | 0,26 ± 0,06 | 0,11 ± 0,04 | 0,35 ± 0,06 | 0,35 ± 0,07 | 0,43 ± 0,08 | 0,12 ± 0,04 | −0,40 ± 0,09 | 2,4 |
| −1,10 | 0,14 ± 0,05 | 0,34 ± 0,05 | 0,13 ± 0,04 | 0,32 ± 0,05 | 0,45 ± 0,06 | 0,53 ± 0,07 | 0,10 ± 0,03 | −0,50 ± 0,08 | 9,4 |
| −1,60 | 0,34 ± 0,04 | 0,41 ± 0,05 | 0,21 ± 0,03 | 0,33 ± 0,05 | 0,34 ± 0,05 | 0,36 ± 0,06 | 0,23 ± 0,03 | −0,24 ± 0,07 | 3,0 |
| −2,10 | 0,06 ± 0,04 | 0,12 ± 0,04 | 0,09 ± 0,03 | 0,06 ± 0,04 | 0,20 ± 0,05 | 0,22 ± 0,05 | 0,07 ± 0,03 | −0,13 ± 0,06 | 7,5 |
| −2,60 | 0,11 ± 0,03 | 0,14 ± 0,04 | 0,08 ± 0,02 | 0,10 ± 0,04 | 0,17 ± 0,04 | 0,12 ± 0,05 | 0,08 ± 0,02 | −0,08 ± 0,05 | 1,7 |
| Summe | | | | | | | | | 87,2 (32 Freiheitsgrade) |

## Lesart

- Die Abweichung der Nullseite sitzt fast ganz in einer Klasse: log₁₀ y = 0,40, also Führer zwischen 10^8,5 und 10⁹, knapp unter der Zählgrenze. Dort trägt sie 20,2 von 31,6 bei. Ohne diese Klasse bliebe 11,4 bei 7 Werten.
- In derselben Klasse passt auch keine gemeinsame Gerade durch die sechs Seiten (Quadratsumme 45,7 bei 4 Freiheitsgraden). Die Werte der Abstände 6, 12 und 36 liegen dort auf verschiedenen Höhen: Zwischen k = 1,07 (Abstand 6) und k = 1,14 (Abstand 12) springt b um etwa 0,5. Die einfachste Lesart: b hängt in dieser Klasse nicht nur von y und k ab, sondern auch vom Abstand selbst. Woran, ist offen.
- Der Ausschlag bei d ≈ x (log₁₀ y = −0,10) ist bei allen sechs Seiten da; die gemeinsame Gerade hat dort Rand −1,03 und Anteil −0,09. Er hängt also kaum von k ab.
- Der Fehler im Münzwurf-Modell ist im Übergang im Mittel um den Faktor 1,11 kleiner als der Blockfehler, in der Klasse log₁₀ y = −0,60 um 1,58. Die Quadratsummen von Kriterium 2 sind deshalb etwas zu groß. Mit dem Blockfehler statt des Modellfehlers läge die Nullseite bei 29,5 statt 31,6.
