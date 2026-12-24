# Versuch 5: Folgeprobe zum Übergang – Ergebnis für die Abstände 18, 24, 30 im Abschnitt 10⁹ < p ≤ 2·10⁹

Vorhersage und Kriterien: `vorhersage.md` und `vorhersage.json` (vor der Zählung festgelegt). Erzeugt von `versuch5_auswerten.py`.
Größen: y = x/d mit x = 10⁹·√2; E = N/√x; b = Messwert einer Führerklasse / E; k = ΔK/E. Fehler aus der Streuung der 40 Zählblöcke.

| Seite | Paare N | Fast-Paare ΔK | E | k tatsächlich | k erwartet (in der Rechnung benutzt) |
|---|---|---|---|---|---|
| 18, größere Zahl | 5.927.648 | 208 | 157,6 | 1,32 | 1,26 |
| 18, kleinere Zahl | 5.927.648 | 250 | 157,6 | 1,59 | 1,53 |
| 24, größere Zahl | 5.926.373 | 143 | 157,6 | 0,91 | 0,95 |
| 24, kleinere Zahl | 5.926.373 | 93 | 157,6 | 0,59 | 0,60 |
| 30, größere Zahl | 7.902.096 | 178 | 210,1 | 0,85 | 0,81 |
| 30, kleinere Zahl | 7.902.096 | 188 | 210,1 | 0,89 | 0,86 |

**Gesamturteil zur Rechnung im Übergang (Kriterien A und B): vereinbar.**

## Kriterium A: die auffällige Klasse (log₁₀ y = 0,40; Führer von 10^8,5 bis 10⁹)

| Seite | vorhergesagt | gemessen | Blockfehler | z | zum Vergleich: Modell aus Versuch 4 | −k/2 |
|---|---|---|---|---|---|---|
| 18, größere Zahl | −0,71 | **−0,84** | 0,11 | −1,2 | −0,50 | −0,66 |
| 18, kleinere Zahl | −1,04 | **−0,96** | 0,14 | 0,6 | −0,66 | −0,79 |
| 24, größere Zahl | −0,21 | **−0,28** | 0,11 | −0,6 | −0,25 | −0,45 |
| 24, kleinere Zahl | −0,05 | **0,07** | 0,08 | 1,4 | −0,06 | −0,30 |
| 30, größere Zahl | −0,43 | **−0,52** | 0,10 | −0,9 | −0,22 | −0,42 |
| 30, kleinere Zahl | −0,69 | **−0,65** | 0,08 | 0,5 | −0,24 | −0,45 |

- A1, Quadratsumme der sechs z: **5,4** (vereinbar bis 16,81; dagegen über 22,46): **vereinbar**.
- A2, gemeinsame Abweichung: −0,008 ± 0,077, das sind **0,1** Fehler (vereinbar bis 2; dagegen über 3): **vereinbar**.
- Zum Vergleich, Quadratsummen der sechs Werte mit Blockfehlern ohne Toleranz: Rechnung 5,6; Modell aus Versuch 4 49,8; „−k/2 überall“ 33,6; „b = 0“ 198,3.

## Kriterium B: der ganze Übergang (8 Klassen, d von 10⁸ bis 10¹²)

- B1, Quadratsumme aller 48 z: **43,3** (vereinbar bis 73,68; dagegen über 84,04): **vereinbar**.
- B2, je Klasse das Mittel der sechs Abweichungen; Quadratsumme der 8 z: **5,6** (vereinbar bis 20,09; dagegen über 26,12): **vereinbar**.
- B3, größte Quadratsumme einer Seite: **15,6** (dagegen über 26,12): **vereinbar**.
- Zum Vergleich, Quadratsummen der 48 Werte mit Blockfehlern ohne Toleranz: Modell aus Versuch 4 161,5; „−k/2 überall“ 7.428,8; „b = 0“ 2.454,0.

| Seite | Quadratsumme (8 Werte) | log₁₀ y = 0,90 | log₁₀ y = 0,40 | log₁₀ y = −0,10 | log₁₀ y = −0,60 | log₁₀ y = −1,10 | log₁₀ y = −1,60 | log₁₀ y = −2,10 | log₁₀ y = −2,60 |
|---|---|---|---|---|---|---|---|---|---|
| 18, größere Zahl | 4,8 | −0,63 / **−0,63** ± 0,12 | −0,71 / **−0,84** ± 0,11 | −0,97 / **−0,95** ± 0,08 | 0,43 / **0,33** ± 0,11 | 0,45 / **0,51** ± 0,07 | 0,30 / **0,39** ± 0,06 | 0,18 / **0,21** ± 0,05 | 0,11 / **0,10** ± 0,04 |
| 18, kleinere Zahl | 9,2 | −0,57 / **−0,56** ± 0,10 | −1,04 / **−0,96** ± 0,14 | −0,84 / **−1,03** ± 0,06 | 0,46 / **0,45** ± 0,11 | 0,55 / **0,53** ± 0,08 | 0,32 / **0,38** ± 0,07 | 0,20 / **0,23** ± 0,06 | 0,13 / **0,15** ± 0,05 |
| 24, größere Zahl | 4,9 | −0,69 / **−0,69** ± 0,12 | −0,21 / **−0,28** ± 0,11 | −1,08 / **−1,05** ± 0,09 | 0,39 / **0,28** ± 0,09 | 0,33 / **0,29** ± 0,04 | 0,31 / **0,37** ± 0,05 | 0,10 / **0,13** ± 0,04 | 0,10 / **0,14** ± 0,04 |
| 24, kleinere Zahl | 7,0 | −0,38 / **−0,43** ± 0,08 | −0,05 / **0,07** ± 0,08 | −1,11 / **−1,15** ± 0,08 | 0,28 / **0,17** ± 0,09 | 0,21 / **0,24** ± 0,04 | 0,27 / **0,34** ± 0,04 | 0,09 / **0,09** ± 0,04 | 0,08 / **0,07** ± 0,03 |
| 30, größere Zahl | 15,6 | −0,27 / **−0,23** ± 0,08 | −0,43 / **−0,52** ± 0,10 | −1,11 / **−1,12** ± 0,06 | 0,32 / **0,30** ± 0,10 | 0,31 / **0,32** ± 0,05 | 0,28 / **0,42** ± 0,03 | 0,13 / **0,11** ± 0,04 | 0,10 / **0,14** ± 0,03 |
| 30, kleinere Zahl | 1,8 | −0,36 / **−0,36** ± 0,09 | −0,69 / **−0,65** ± 0,08 | −1,03 / **−1,02** ± 0,07 | 0,31 / **0,26** ± 0,10 | 0,35 / **0,31** ± 0,06 | 0,27 / **0,27** ± 0,05 | 0,13 / **0,13** ± 0,04 | 0,12 / **0,15** ± 0,03 |
| Mittel der sechs Abweichungen ± Blockfehler (z) | 5,6 | 0,003 ± 0,052 (0,0) | −0,008 ± 0,077 (−0,1) | −0,032 ± 0,046 (−0,6) | −0,067 ± 0,086 (−0,8) | −0,001 ± 0,039 (0,0) | 0,068 ± 0,028 (2,0) | 0,010 ± 0,023 (0,3) | 0,021 ± 0,019 (0,8) |

In den Zellen: vorhergesagt / **gemessen** ± Blockfehler.

## Kriterium C1: Rand des Fernfelds (log₁₀ y = 1,90 und 1,40; d von 10⁷ bis 10⁸)

| Seite | log₁₀ y = 1,90: vorhergesagt / gemessen ± Blockfehler | log₁₀ y = 1,40 | −k_erwartet/2 |
|---|---|---|---|
| 18, größere Zahl | −0,63 / **−0,70** ± 0,16 | −0,64 / **−0,74** ± 0,15 | −0,63 |
| 18, kleinere Zahl | −0,81 / **−0,87** ± 0,17 | −0,83 / **−0,71** ± 0,13 | −0,76 |
| 24, größere Zahl | −0,55 / **−0,42** ± 0,15 | −0,39 / **−0,30** ± 0,10 | −0,47 |
| 24, kleinere Zahl | −0,24 / **−0,20** ± 0,12 | −0,36 / **−0,24** ± 0,11 | −0,30 |
| 30, größere Zahl | −0,42 / **−0,59** ± 0,12 | −0,50 / **−0,66** ± 0,12 | −0,41 |
| 30, kleinere Zahl | −0,38 / **−0,22** ± 0,13 | −0,37 / **−0,31** ± 0,11 | −0,43 |

- C1, Quadratsumme der zwölf z: **9,7** (vereinbar bis 26,22; dagegen über 32,91): **vereinbar**.
- Zum Vergleich, mit Blockfehlern ohne Toleranz: gegen −k_erwartet/2 15,7; gegen −k_tatsächlich/2 14,4.

## Kriterium C2: tiefes Fernfeld (13 Führerklassen, d < 10⁷, 17.249 Muster)

| Seite | Messwert / (−k_erwartet/2) | Fehler aus 40 Blöcken | zum Vergleich: Messwert / (−k_tatsächlich/2) |
|---|---|---|---|
| 18, größere Zahl | 0,785 | 0,159 | 0,751 |
| 18, kleinere Zahl | 1,108 | 0,167 | 1,068 |
| 24, größere Zahl | 1,007 | 0,209 | 1,052 |
| 24, kleinere Zahl | 1,147 | 0,233 | 1,169 |
| 30, größere Zahl | 1,133 | 0,244 | 1,086 |
| 30, kleinere Zahl | 1,017 | 0,221 | 0,975 |
| sechs Seiten zusammen (Steigung) | **1,020** | 0,103 | 0,993 ± 0,100 |

- C2: 0,2 Blockfehler neben 1 (vereinbar bis 2; dagegen über 3): **vereinbar**.
- Zum Vergleich, Fernfeld wie in Versuch 4 (15 Klassen, d < 10⁸, gegen −k_tatsächlich/2): 0,985 ± 0,064.
