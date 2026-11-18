# Versuch 4: Wann gilt −K/2? – Erkundung an den alten Daten

Erkundung, kein Test: Alle Zählungen hier (Abstände 2, 4, 6 und alle Primzahlen bis 5·10¹¹) waren schon ausgewertet.
Erzeugt von `versuch4_erkunden.py` und `versuch4_modell.py`.

Größen: y = x/d (Zählgrenze durch Führer), Einheit E = N/√x (Paare des Abschnitts durch Wurzel der Zählgrenze), b = Messwert der Muster einer Führerklasse geteilt durch E, k = ΔK/E. Ohne Abschwächung wäre b = −k/2.

## Profil b gegen y, gemittelt über die vier Abschnitte (10⁸, 2·10⁸], (10⁹, 2·10⁹], (10¹⁰, 2·10¹⁰], (10¹¹, 2·10¹¹]

| log₁₀ y | 2, größere | 2, kleinere | 4, größere | 4, kleinere | 6, größere | 6, kleinere | Primzahlen |
|---|---|---|---|---|---|---|---|
| 3,90 | −1,10 ± 0,21 | 0,19 ± 0,22 | 0,07 ± 0,13 | −0,74 ± 0,18 | −0,44 ± 0,13 | −0,26 ± 0,11 | −0,46 ± 0,03 |
| 3,40 | −1,08 ± 0,17 | −0,01 ± 0,18 | −0,01 ± 0,11 | −0,53 ± 0,14 | −0,35 ± 0,10 | −0,34 ± 0,09 | −0,50 ± 0,03 |
| 2,90 | −1,24 ± 0,14 | −0,27 ± 0,15 | 0,11 ± 0,09 | −0,88 ± 0,12 | −0,54 ± 0,09 | −0,34 ± 0,07 | −0,47 ± 0,02 |
| 2,40 | −1,16 ± 0,11 | −0,01 ± 0,12 | 0,08 ± 0,07 | −0,93 ± 0,10 | −0,50 ± 0,07 | −0,27 ± 0,06 | −0,48 ± 0,02 |
| 1,90 | −1,34 ± 0,10 | 0,05 ± 0,10 | 0,13 ± 0,06 | −0,72 ± 0,08 | −0,54 ± 0,06 | −0,19 ± 0,05 | −0,49 ± 0,02 |
| 1,40 | −1,40 ± 0,08 | −0,30 ± 0,09 | 0,05 ± 0,05 | −0,86 ± 0,07 | −0,39 ± 0,05 | −0,36 ± 0,04 | −0,50 ± 0,02 |
| 0,90 | −1,36 ± 0,07 | 0,56 ± 0,07 | 0,12 ± 0,04 | −0,82 ± 0,06 | −0,67 ± 0,04 | −0,35 ± 0,04 | −0,53 ± 0,01 |
| 0,40 | −1,81 ± 0,06 | −0,16 ± 0,06 | 1,05 ± 0,03 | −1,50 ± 0,05 | −0,27 ± 0,04 | −0,05 ± 0,03 | −0,51 ± 0,01 |
| −0,10 | −0,16 ± 0,05 | −1,83 ± 0,06 | −1,13 ± 0,03 | −0,57 ± 0,04 | −1,10 ± 0,03 | −1,08 ± 0,03 | −1,15 ± 0,01 |
| −0,60 | 1,69 ± 0,05 | −0,91 ± 0,05 | −0,52 ± 0,03 | 1,41 ± 0,04 | 0,39 ± 0,03 | 0,29 ± 0,02 | 0,38 ± 0,01 |
| −1,10 | 0,62 ± 0,04 | 0,44 ± 0,05 | −0,06 ± 0,02 | 0,51 ± 0,03 | 0,36 ± 0,03 | 0,19 ± 0,02 | 0,39 ± 0,01 |
| −1,60 | 0,39 ± 0,04 | 0,27 ± 0,04 | 0,14 ± 0,02 | 0,37 ± 0,03 | 0,35 ± 0,02 | 0,31 ± 0,02 | 0,35 ± 0,01 |
| −2,10 | 0,17 ± 0,03 | 0,20 ± 0,04 | 0,04 ± 0,02 | 0,09 ± 0,03 | 0,12 ± 0,02 | 0,06 ± 0,02 | 0,15 ± 0,01 |
| −2,60 | 0,07 ± 0,03 | 0,19 ± 0,03 | 0,05 ± 0,02 | 0,08 ± 0,03 | 0,11 ± 0,02 | 0,07 ± 0,02 | 0,12 ± 0,01 |

Mittleres −k/2 der vier Abschnitte: 2_gross: −1,28, 2_klein: 0,00, 4_gross: 0,00, 4_klein: −0,84, 6_gross: −0,48, 6_klein: −0,29, prim: −0,49.

## Fällt das Profil in y zusammen?

Streuung der vier Abschnitte um ihr Mittel im Übergangsbereich (log₁₀ y unter 1,4), als Quadratsumme in Fehlereinheiten:

| Seite | Quadratsumme | Freiheitsgrade |
|---|---|---|
| 2_gross | 27,3 | 24 |
| 2_klein | 22,9 | 24 |
| 4_gross | 24,1 | 24 |
| 4_klein | 31,7 | 24 |
| 6_gross | 25,0 | 24 |
| 6_klein | 11,0 | 24 |
| prim | 46,2 | 24 |

## Fernfeld (d ≤ x/25): Verhältnis Messwert / (−ΔK/2), alle 11 Abschnitte über 10⁸

| Seite | Verhältnis (Nullseiten: Mittel von b) | Fehler im Modell | Quadratsumme gegen −k/2 | Werte |
|---|---|---|---|---|
| 2_gross | 0,980 | 0,021 | 131,2 | 176 |
| 2_klein | −0,045 | 0,028 | 152,4 | 176 |
| 4_gross | 0,059 | 0,016 | 144,3 | 176 |
| 4_klein | 0,964 | 0,027 | 133,7 | 176 |
| 6_gross | 1,012 | 0,034 | 140,1 | 176 |
| 6_klein | 0,959 | 0,047 | 133,0 | 176 |
| prim | 0,994 | 0,010 | 225,5 | 176 |

## Modell für durch 3 teilbare Abstände (aus den Sechser-Paaren): b = Rand − ½·k·Anteil

| log₁₀ y | Rand | Anteil | Quadratsumme (4 Freiheitsgrade) |
|---|---|---|---|
| 3,90 | −0,18 ± 0,38 | 0,33 ± 1,00 | 4,9 |
| 3,40 | −0,02 ± 0,31 | 0,79 ± 0,81 | 3,0 |
| 2,90 | −0,21 ± 0,25 | 0,59 ± 0,67 | 5,8 |
| 2,40 | 0,11 ± 0,21 | 1,29 ± 0,55 | 2,0 |
| 1,90 | 0,35 ± 0,17 | 1,92 ± 0,46 | 0,2 |
| 1,40 | −0,30 ± 0,15 | 0,30 ± 0,39 | 2,1 |
| 0,90 | 0,06 ± 0,13 | 1,52 ± 0,34 | 13,9 |
| 0,40 | 0,29 ± 0,11 | 1,21 ± 0,29 | 3,0 |
| −0,10 | −1,09 ± 0,10 | 0,00 ± 0,26 | 1,5 |
| −0,60 | 0,12 ± 0,08 | −0,64 ± 0,23 | 1,4 |
| −1,10 | −0,03 ± 0,07 | −0,86 ± 0,20 | 3,0 |
| −1,60 | 0,23 ± 0,07 | −0,24 ± 0,18 | 1,3 |
| −2,10 | −0,04 ± 0,06 | −0,35 ± 0,17 | 2,5 |
| −2,60 | 0,01 ± 0,06 | −0,18 ± 0,15 | 0,9 |

## Ordnet y = x/d oder u = log d / log x?

Vergleich der Abschnitte (10⁸, 2·10⁸] und (10¹¹, 2·10¹¹] im Übergangsbereich (log₁₀ y unter 1,4). Lesart y: gleiches b bei gleichem y. Lesart u: gleiches b bei gleichem u; dazu wird das Profil des unteren Abschnitts linear interpoliert (Näherung).

| Seite | Quadratsumme Lesart y | Quadratsumme Lesart u | Werte |
|---|---|---|---|
| 2_gross | 13,9 | 99,0 | 8 |
| 2_klein | 9,4 | 69,3 | 8 |
| 4_gross | 9,2 | 49,6 | 8 |
| 4_klein | 15,3 | 92,2 | 8 |
| 6_gross | 6,5 | 63,7 | 8 |
| 6_klein | 4,3 | 72,4 | 8 |
| prim | 35,9 | 399,2 | 8 |
| Summe der sechs Paarseiten | 58,6 | 446,2 | 48 |
