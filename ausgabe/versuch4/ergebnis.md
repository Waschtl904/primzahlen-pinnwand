# Versuch 4: Wann gilt −K/2? – Ergebnis am neuen Abschnitt 10⁹ < p ≤ 2·10⁹

Modell und Kriterien: `vorhersage.md` (vor der Zählung festgelegt). Erzeugt von `versuch4_auswerten.py`.
Größen: y = x/d mit x = 10⁹·√2; Einheit E = N/√x; b = Messwert einer Führerklasse / E; k = ΔK/E.

| Seite | Paare N | Fast-Paare ΔK | E | k |
|---|---|---|---|---|
| 12, größere Zahl | 5.927.939 | 248 | 157,6 | 1,57 |
| 12, kleinere Zahl | 5.927.939 | 179 | 157,6 | 1,14 |
| 36, kleinere Zahl | 5.927.187 | 133 | 157,6 | 0,84 |
| 36, größere Zahl | 5.927.187 | 0 | 157,6 | 0,00 |

## Kriterium 1: Fernfeld (15 Führerklassen mit Mitte bis x/25: d < 10⁸, 42.654 Muster)

| Seite | Größe | Sollwert | gemessen | Fehler im Münzwurf-Modell | Fehler aus 40 Blöcken | Abstand in Blockfehlern | Urteil |
|---|---|---|---|---|---|---|---|
| 12, größere Zahl | Messwert / (−ΔK/2) | 1 | 0,943 | 0,108 | 0,116 | 0,5 | vereinbar |
| 12, kleinere Zahl | Messwert / (−ΔK/2) | 1 | 0,954 | 0,137 | 0,137 | 0,3 | vereinbar |
| 36, kleinere Zahl | Messwert / (−ΔK/2) | 1 | 0,796 | 0,162 | 0,150 | 1,4 | vereinbar |
| 36, größere Zahl | Mittel von b | 0 | −0,045 | 0,051 | 0,042 | 1,1 | vereinbar |
| drei Seiten mit Vorhersage zusammen | Steigung | 1 | 0,915 | 0,075 (ohne Kovarianzen) | 0,079 | 1,1 | vereinbar |

## Kriterium 2: Übergang (8 Führerklassen, d von 10⁸ bis 10¹², Mitten von x/8 bis 400·x)

| Seite | Quadratsumme gegen das Modell (8 Werte) | Urteil | zum Vergleich: gegen −k/2 ohne Abschwächung | gegen null |
|---|---|---|---|---|
| 12, größere Zahl | 19,8 | vereinbar | 1.760,5 | 364,1 |
| 12, kleinere Zahl | 15,0 | vereinbar | 1.337,6 | 385,1 |
| 36, kleinere Zahl | 5,0 | vereinbar | 1.016,9 | 388,7 |
| 36, größere Zahl | 31,6 | dagegen | 532,9 | 532,9 |

Einzelwerte: vorhergesagtes b ± Toleranz des Modells, darunter gemessenes b ± Fehler im Münzwurf-Modell.

| log₁₀ y | 12, größere Zahl | 12, kleinere Zahl | 36, kleinere Zahl | 36, größere Zahl |
|---|---|---|---|---|
| 0,90 Modell | −1,14 ± 0,15 | −0,81 ± 0,08 | −0,59 ± 0,04 | 0,06 ± 0,13 |
| 0,90 gemessen | **−0,66** ± 0,12 | **−0,65** ± 0,11 | **−0,55** ± 0,10 | **−0,13** ± 0,07 |
| 0,40 Modell | −0,65 ± 0,13 | −0,39 ± 0,07 | −0,21 ± 0,03 | 0,29 ± 0,11 |
| 0,40 gemessen | **−0,99** ± 0,10 | **−0,69** ± 0,09 | **−0,33** ± 0,08 | **−0,26** ± 0,06 |
| −0,10 Modell | −1,09 ± 0,11 | −1,09 ± 0,06 | −1,09 ± 0,03 | −1,09 ± 0,10 |
| −0,10 gemessen | **−0,77** ± 0,09 | **−0,92** ± 0,08 | **−1,00** ± 0,07 | **−0,99** ± 0,05 |
| −0,60 Modell | 0,62 ± 0,10 | 0,48 ± 0,05 | 0,38 ± 0,03 | 0,12 ± 0,08 |
| −0,60 gemessen | **0,43** ± 0,08 | **0,35** ± 0,07 | **0,35** ± 0,06 | **0,11** ± 0,04 |
| −1,10 Modell | 0,64 ± 0,09 | 0,45 ± 0,05 | 0,33 ± 0,02 | −0,03 ± 0,07 |
| −1,10 gemessen | **0,53** ± 0,07 | **0,45** ± 0,06 | **0,32** ± 0,05 | **0,13** ± 0,04 |
| −1,60 Modell | 0,42 ± 0,08 | 0,36 ± 0,04 | 0,33 ± 0,02 | 0,23 ± 0,07 |
| −1,60 gemessen | **0,36** ± 0,06 | **0,34** ± 0,05 | **0,33** ± 0,05 | **0,21** ± 0,03 |
| −2,10 Modell | 0,24 ± 0,07 | 0,16 ± 0,04 | 0,11 ± 0,02 | −0,04 ± 0,06 |
| −2,10 gemessen | **0,22** ± 0,05 | **0,20** ± 0,05 | **0,06** ± 0,04 | **0,09** ± 0,03 |
| −2,60 Modell | 0,15 ± 0,07 | 0,11 ± 0,04 | 0,09 ± 0,02 | 0,01 ± 0,06 |
| −2,60 gemessen | **0,12** ± 0,05 | **0,17** ± 0,04 | **0,10** ± 0,04 | **0,08** ± 0,02 |
