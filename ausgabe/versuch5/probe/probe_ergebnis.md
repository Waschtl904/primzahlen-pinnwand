# Versuch 5: Folgeprobe zum Übergang – Ergebnis für die Abstände 42, 48, 66 im Abschnitt 10⁹ < p ≤ 2·10⁹

Vorhersage und Kriterien: `vorhersage.md` und `probe_vorhersage.json` (vor der Zählung festgelegt). Erzeugt von `versuch5_auswerten.py`.
Größen: y = x/d mit x = 10⁹·√2; E = N/√x; b = Messwert einer Führerklasse / E; k = ΔK/E. Fehler aus der Streuung der 40 Zählblöcke.

| Seite | Paare N | Fast-Paare ΔK | E | k tatsächlich | k erwartet (in der Rechnung benutzt) |
|---|---|---|---|---|---|
| 42, größere Zahl | 7.115.306 | 198 | 189,2 | 1,05 | 1,04 |
| 42, kleinere Zahl | 7.115.306 | 209 | 189,2 | 1,10 | 1,12 |
| 48, größere Zahl | 5.925.698 | 224 | 157,6 | 1,42 | 1,47 |
| 48, kleinere Zahl | 5.925.698 | 176 | 157,6 | 1,12 | 1,14 |
| 66, größere Zahl | 6.584.633 | 126 | 175,1 | 0,72 | 0,70 |
| 66, kleinere Zahl | 6.584.633 | 80 | 175,1 | 0,46 | 0,49 |

**Gesamturteil zur Rechnung im Übergang (Kriterien A und B): vereinbar.**

## Kriterium A: die auffällige Klasse (log₁₀ y = 0,40; Führer von 10^8,5 bis 10⁹)

| Seite | vorhergesagt | gemessen | Blockfehler | z | zum Vergleich: Modell aus Versuch 4 | −k/2 |
|---|---|---|---|---|---|---|
| 42, größere Zahl | −0,97 | **−0,97** | 0,12 | 0,0 | −0,34 | −0,52 |
| 42, kleinere Zahl | −0,92 | **−1,10** | 0,11 | −1,6 | −0,37 | −0,55 |
| 48, größere Zahl | −1,01 | **−1,18** | 0,12 | −1,3 | −0,56 | −0,71 |
| 48, kleinere Zahl | −0,73 | **−0,76** | 0,13 | −0,2 | −0,38 | −0,56 |
| 66, größere Zahl | −0,35 | **−0,26** | 0,09 | 1,0 | −0,14 | −0,36 |
| 66, kleinere Zahl | −0,14 | **−0,16** | 0,09 | −0,2 | 0,02 | −0,23 |

- A1, Quadratsumme der sechs z: **5,4** (vereinbar bis 16,81; dagegen über 22,46): **vereinbar**.
- A2, gemeinsame Abweichung: −0,052 ± 0,083, das sind **0,6** Fehler (vereinbar bis 2; dagegen über 3): **vereinbar**.
- Zum Vergleich, Quadratsummen der sechs Werte mit Blockfehlern ohne Toleranz: Rechnung 5,6; Modell aus Versuch 4 111,1; „−k/2 überall“ 57,1; „b = 0“ 301,2.

## Kriterium B: der ganze Übergang (8 Klassen, d von 10⁸ bis 10¹²)

- B1, Quadratsumme aller 48 z: **37,1** (vereinbar bis 73,68; dagegen über 84,04): **vereinbar**.
- B2, je Klasse das Mittel der sechs Abweichungen; Quadratsumme der 8 z: **8,8** (vereinbar bis 20,09; dagegen über 26,12): **vereinbar**.
- B3, größte Quadratsumme einer Seite: **10,1** (dagegen über 26,12): **vereinbar**.
- Zum Vergleich, Quadratsummen der 48 Werte mit Blockfehlern ohne Toleranz: Modell aus Versuch 4 242,9; „−k/2 überall“ 7.347,1; „b = 0“ 2.230,1.

| Seite | Quadratsumme (8 Werte) | log₁₀ y = 0,90 | log₁₀ y = 0,40 | log₁₀ y = −0,10 | log₁₀ y = −0,60 | log₁₀ y = −1,10 | log₁₀ y = −1,60 | log₁₀ y = −2,10 | log₁₀ y = −2,60 |
|---|---|---|---|---|---|---|---|---|---|
| 42, größere Zahl | 6,3 | −0,29 / **−0,35** ± 0,10 | −0,97 / **−0,97** ± 0,12 | −0,89 / **−0,85** ± 0,07 | 0,33 / **0,34** ± 0,10 | 0,42 / **0,33** ± 0,05 | 0,26 / **0,31** ± 0,05 | 0,18 / **0,24** ± 0,05 | 0,11 / **0,14** ± 0,03 |
| 42, kleinere Zahl | 5,9 | −0,59 / **−0,49** ± 0,09 | −0,92 / **−1,10** ± 0,11 | −0,91 / **−0,94** ± 0,08 | 0,39 / **0,47** ± 0,11 | 0,45 / **0,43** ± 0,05 | 0,28 / **0,34** ± 0,05 | 0,18 / **0,18** ± 0,05 | 0,12 / **0,11** ± 0,04 |
| 48, größere Zahl | 10,1 | −0,57 / **−0,40** ± 0,12 | −1,01 / **−1,18** ± 0,12 | −0,86 / **−0,81** ± 0,12 | 0,44 / **0,51** ± 0,14 | 0,53 / **0,50** ± 0,06 | 0,31 / **0,45** ± 0,07 | 0,19 / **0,23** ± 0,05 | 0,13 / **0,20** ± 0,04 |
| 48, kleinere Zahl | 4,8 | −0,54 / **−0,50** ± 0,10 | −0,73 / **−0,76** ± 0,13 | −0,95 / **−0,98** ± 0,09 | 0,40 / **0,35** ± 0,09 | 0,43 / **0,33** ± 0,06 | 0,29 / **0,36** ± 0,05 | 0,18 / **0,20** ± 0,05 | 0,11 / **0,10** ± 0,04 |
| 66, größere Zahl | 4,9 | −0,32 / **−0,31** ± 0,09 | −0,35 / **−0,26** ± 0,09 | −1,01 / **−1,01** ± 0,07 | 0,29 / **0,16** ± 0,10 | 0,27 / **0,26** ± 0,05 | 0,26 / **0,33** ± 0,04 | 0,09 / **0,12** ± 0,03 | 0,10 / **0,09** ± 0,03 |
| 66, kleinere Zahl | 5,1 | −0,19 / **−0,13** ± 0,07 | −0,14 / **−0,16** ± 0,09 | −1,03 / **−1,02** ± 0,05 | 0,22 / **0,19** ± 0,06 | 0,18 / **0,11** ± 0,04 | 0,23 / **0,25** ± 0,03 | 0,08 / **0,09** ± 0,03 | 0,07 / **0,12** ± 0,03 |
| Mittel der sechs Abweichungen ± Blockfehler (z) | 8,8 | 0,054 ± 0,049 (1,0) | −0,052 ± 0,083 (−0,6) | 0,009 ± 0,058 (0,2) | −0,007 ± 0,086 (−0,1) | −0,052 ± 0,031 (−1,4) | 0,068 ± 0,027 (2,0) | 0,025 ± 0,022 (0,9) | 0,019 ± 0,017 (0,7) |

In den Zellen: vorhergesagt / **gemessen** ± Blockfehler.

## Kriterium C1: Rand des Fernfelds (log₁₀ y = 1,90 und 1,40; d von 10⁷ bis 10⁸)

| Seite | log₁₀ y = 1,90: vorhergesagt / gemessen ± Blockfehler | log₁₀ y = 1,40 | −k_erwartet/2 |
|---|---|---|---|
| 42, größere Zahl | −0,53 / **−0,54** ± 0,15 | −0,48 / **−0,37** ± 0,11 | −0,52 |
| 42, kleinere Zahl | −0,53 / **−0,77** ± 0,17 | −0,54 / **−0,45** ± 0,13 | −0,56 |
| 48, größere Zahl | −0,80 / **−0,64** ± 0,17 | −0,69 / **−0,71** ± 0,14 | −0,74 |
| 48, kleinere Zahl | −0,57 / **−0,69** ± 0,13 | −0,55 / **−0,39** ± 0,14 | −0,57 |
| 66, größere Zahl | −0,41 / **−0,33** ± 0,11 | −0,31 / **−0,23** ± 0,11 | −0,35 |
| 66, kleinere Zahl | −0,26 / **−0,45** ± 0,12 | −0,24 / **−0,25** ± 0,10 | −0,24 |

- C1, Quadratsumme der zwölf z: **10,0** (vereinbar bis 26,22; dagegen über 32,91): **vereinbar**.
- Zum Vergleich, mit Blockfehlern ohne Toleranz: gegen −k_erwartet/2 11,3; gegen −k_tatsächlich/2 11,9.

## Kriterium C2: tiefes Fernfeld (13 Führerklassen, d < 10⁷, 17.249 Muster)

| Seite | Messwert / (−k_erwartet/2) | Fehler aus 40 Blöcken | zum Vergleich: Messwert / (−k_tatsächlich/2) |
|---|---|---|---|
| 42, größere Zahl | 1,002 | 0,171 | 0,994 |
| 42, kleinere Zahl | 0,996 | 0,154 | 1,007 |
| 48, größere Zahl | 1,186 | 0,153 | 1,230 |
| 48, kleinere Zahl | 1,044 | 0,195 | 1,061 |
| 66, größere Zahl | 0,380 | 0,290 | 0,370 |
| 66, kleinere Zahl | 1,188 | 0,330 | 1,264 |
| sechs Seiten zusammen (Steigung) | **1,002** | 0,082 | 1,011 ± 0,083 |

- C2: 0,0 Blockfehler neben 1 (vereinbar bis 2; dagegen über 3): **vereinbar**.
- Zum Vergleich, Fernfeld wie in Versuch 4 (15 Klassen, d < 10⁸, gegen −k_tatsächlich/2): 0,975 ± 0,078.
