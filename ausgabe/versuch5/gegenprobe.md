# Versuch 5: Gegenprobe der Testzählung auf einem zweiten Rechenweg

Erzeugt von `versuch5_gegenprobe.py`, geschrieben nach der Testzählung. Das Programm benutzt keine Teile von
`versuch5_zaehlen.py`: eigenes Sieb, Paare aus Wahrheitsfeldern, Legendre-Symbole nach Euler, jedes Muster einzeln
ausmultipliziert. Es ist vom selben Verfasser und auf demselben Rechner gelaufen – eine Prüfung von außen ersetzt es nicht.

## 1. Paare je Block (40 Blöcke, Abschnitt 10⁹ < p ≤ 2·10⁹)

| Abstand | Paare, zweiter Rechenweg | Paare, Testzählung | alle 40 Blöcke gleich |
|---|---|---|---|
| 18 | 5.927.648 | 5.927.648 | ja |
| 24 | 5.926.373 | 5.926.373 | ja |
| 30 | 7.902.096 | 7.902.096 | ja |

## 2. Fast-Paare je Block

| Abstand | Seite | zweiter Rechenweg | Testzählung | alle 40 Blöcke gleich |
|---|---|---|---|---|
| 18 | größere Zahl | 208 | 208 | ja |
| 18 | kleinere Zahl | 250 | 250 | ja |
| 24 | größere Zahl | 143 | 143 | ja |
| 24 | kleinere Zahl | 93 | 93 | ja |
| 30 | größere Zahl | 178 | 178 | ja |
| 30 | kleinere Zahl | 188 | 188 | ja |

## 3. Zeichensummen im ersten Zählblock (10⁹ < p ≤ 1,025·10⁹)

Einzeln ausmultiplizierte Muster: 21.694 und 30.717 (drei Familien zusammen).

| Seite | Führerklasse | Σ a_S·C_S, zweiter Rechenweg | Testzählung | Unterschied |
|---|---|---|---|---|
| 18, größere Zahl | 10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90) | −44.125,829757 | −44.125,829757 | 3,6·10^−11 |
| 18, größere Zahl | 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40) | −92.846,853937 | −92.846,853937 | 9,0·10^−10 |
| 18, kleinere Zahl | 10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90) | −19.550,003472 | −19.550,003472 | 1,0·10^−9 |
| 18, kleinere Zahl | 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40) | 41.773,235149 | 41.773,235149 | 4,7·10^−10 |
| 24, größere Zahl | 10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90) | −201.830,051155 | −201.830,051155 | 8,7·10^−10 |
| 24, größere Zahl | 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40) | 94.759,696718 | 94.759,696718 | 1,0·10^−9 |
| 24, kleinere Zahl | 10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90) | 20.854,467144 | 20.854,467144 | 1,1·10^−10 |
| 24, kleinere Zahl | 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40) | 77.159,781602 | 77.159,781602 | 1,7·10^−9 |
| 30, größere Zahl | 10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90) | −215.902,691591 | −215.902,691591 | 1,7·10^−10 |
| 30, größere Zahl | 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40) | −41.158,851840 | −41.158,851840 | 4,7·10^−10 |
| 30, kleinere Zahl | 10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90) | −136.094,013240 | −136.094,013240 | 1,8·10^−9 |
| 30, kleinere Zahl | 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40) | 59.659,755119 | 59.659,755119 | 1,0·10^−9 |

Größter Unterschied: 1,8·10^−9 (Rundung der Gleitkommarechnung).

## Ergebnis

- Paare: stimmen in allen Blöcken überein.
- Fast-Paare: stimmen in allen Blöcken überein.
- Zeichensummen (12 Werte): stimmen überein.

Nicht geprüft: die übrigen 39 Blöcke und die übrigen Führerklassen der Zeichensummen; die Rechnung `versuch5_theorie.py`.
