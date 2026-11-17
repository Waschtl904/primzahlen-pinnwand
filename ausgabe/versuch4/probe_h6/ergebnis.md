Probe der Auswertung an alten Daten (Abstand 6 im Abschnitt 10⁹ < p ≤ 2·10⁹), vor dem Test. Kein Testergebnis: Diese Zählung war bekannt; sie blieb nur aus der Anpassung des Modells heraus. Erzeugt mit einer Kopie von `versuch4_auswerten.py`, in der nur die Namen der Seiten ersetzt sind. Die Überschrift darunter stammt aus dem Programm; „drei Seiten“ meint hier die zwei Seiten des Abstands 6.

# Versuch 4: Wann gilt −K/2? – Ergebnis am neuen Abschnitt 10⁹ < p ≤ 2·10⁹

Modell und Kriterien: `vorhersage.md` (vor der Zählung festgelegt). Erzeugt von `versuch4_auswerten.py`.
Größen: y = x/d mit x = 10⁹·√2; Einheit E = N/√x; b = Messwert einer Führerklasse / E; k = ΔK/E.

| Seite | Paare N | Fast-Paare ΔK | E | k |
|---|---|---|---|---|
| 6, größere Zahl | 5.924.680 | 169 | 157,5 | 1,07 |
| 6, kleinere Zahl | 5.924.680 | 100 | 157,5 | 0,63 |

## Kriterium 1: Fernfeld (15 Führerklassen mit Mitte bis x/25: d < 10⁸, 42.654 Muster)

| Seite | Größe | Sollwert | gemessen | Fehler im Münzwurf-Modell | Fehler aus 40 Blöcken | Abstand in Blockfehlern | Urteil |
|---|---|---|---|---|---|---|---|
| 6, größere Zahl | Messwert / (−ΔK/2) | 1 | 0,833 | 0,132 | 0,134 | 1,2 | vereinbar |
| 6, kleinere Zahl | Messwert / (−ΔK/2) | 1 | 0,800 | 0,193 | 0,199 | 1,0 | vereinbar |
| drei Seiten mit Vorhersage zusammen | Steigung | 1 | 0,822 | 0,109 (ohne Kovarianzen) | 0,121 | 1,5 | vereinbar |

## Kriterium 2: Übergang (8 Führerklassen, d von 10⁸ bis 10¹², Mitten von x/8 bis 400·x)

| Seite | Quadratsumme gegen das Modell (8 Werte) | Urteil | zum Vergleich: gegen −k/2 ohne Abschwächung | gegen null |
|---|---|---|---|---|
| 6, größere Zahl | 12,4 | vereinbar | 1.412,0 | 461,0 |
| 6, kleinere Zahl | 9,5 | vereinbar | 917,0 | 427,5 |

Einzelwerte: vorhergesagtes b ± Toleranz des Modells, darunter gemessenes b ± Fehler im Münzwurf-Modell.

| log₁₀ y | 6, größere Zahl | 6, kleinere Zahl |
|---|---|---|
| 0,90 Modell | −0,76 ± 0,07 | −0,43 ± 0,03 |
| 0,90 gemessen | **−0,66** ± 0,10 | **−0,28** ± 0,09 |
| 0,40 Modell | −0,35 ± 0,06 | −0,09 ± 0,03 |
| 0,40 gemessen | **−0,21** ± 0,08 | **−0,08** ± 0,07 |
| −0,10 Modell | −1,09 ± 0,05 | −1,09 ± 0,03 |
| −0,10 gemessen | **−1,16** ± 0,07 | **−1,05** ± 0,06 |
| −0,60 Modell | 0,46 ± 0,05 | 0,32 ± 0,02 |
| −0,60 gemessen | **0,26** ± 0,06 | **0,27** ± 0,05 |
| −1,10 Modell | 0,43 ± 0,04 | 0,24 ± 0,02 |
| −1,10 gemessen | **0,34** ± 0,05 | **0,14** ± 0,05 |
| −1,60 Modell | 0,36 ± 0,04 | 0,31 ± 0,02 |
| −1,60 gemessen | **0,41** ± 0,05 | **0,34** ± 0,04 |
| −2,10 Modell | 0,15 ± 0,03 | 0,07 ± 0,02 |
| −2,10 gemessen | **0,12** ± 0,04 | **0,06** ± 0,04 |
| −2,60 Modell | 0,11 ± 0,03 | 0,07 ± 0,02 |
| −2,60 gemessen | **0,14** ± 0,04 | **0,11** ± 0,03 |
