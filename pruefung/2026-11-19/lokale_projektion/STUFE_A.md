# Stufe A: exakte lokale Projektion für h=12, größere Seite

Gleichmäßiges Mittel über die 24 Einheiten modulo 35; alle Zahlen sind exakt rational.

| n | n mod 5 | n mod 7 | χ₅ | χ₇ | W | Q | R=W−Q | r₅q₇ | q₅r₇ | r₅r₇ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 8/5 | 8/5 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | -1 | 1 | 0 | 4/5 | -4/5 | -4/5 | 0 | 0 |
| 3 | 3 | 3 | -1 | -1 | 8/5 | 8/15 | 16/15 | 8/15 | 4/15 | 4/15 |
| 4 | 4 | 4 | 1 | 1 | 8/5 | 8/5 | 0 | 0 | 0 | 0 |
| 6 | 1 | 6 | 1 | -1 | 8/5 | 16/15 | 8/15 | 0 | 8/15 | 0 |
| 8 | 3 | 1 | -1 | 1 | 8/5 | 4/5 | 4/5 | 4/5 | 0 | 0 |
| 9 | 4 | 2 | 1 | 1 | 8/5 | 8/5 | 0 | 0 | 0 | 0 |
| 11 | 1 | 4 | 1 | 1 | 8/5 | 8/5 | 0 | 0 | 0 | 0 |
| 12 | 2 | 5 | -1 | -1 | 0 | 8/15 | -8/15 | -8/15 | -8/15 | 8/15 |
| 13 | 3 | 6 | -1 | -1 | 8/5 | 8/15 | 16/15 | 8/15 | 4/15 | 4/15 |
| 16 | 1 | 2 | 1 | 1 | 8/5 | 8/5 | 0 | 0 | 0 | 0 |
| 17 | 2 | 3 | -1 | -1 | 0 | 8/15 | -8/15 | -8/15 | 4/15 | -4/15 |
| 18 | 3 | 4 | -1 | 1 | 8/5 | 4/5 | 4/5 | 4/5 | 0 | 0 |
| 19 | 4 | 5 | 1 | -1 | 0 | 16/15 | -16/15 | 0 | -16/15 | 0 |
| 22 | 2 | 1 | -1 | 1 | 0 | 4/5 | -4/5 | -4/5 | 0 | 0 |
| 23 | 3 | 2 | -1 | 1 | 8/5 | 4/5 | 4/5 | 4/5 | 0 | 0 |
| 24 | 4 | 3 | 1 | -1 | 8/5 | 16/15 | 8/15 | 0 | 8/15 | 0 |
| 26 | 1 | 5 | 1 | -1 | 0 | 16/15 | -16/15 | 0 | -16/15 | 0 |
| 27 | 2 | 6 | -1 | -1 | 0 | 8/15 | -8/15 | -8/15 | 4/15 | -4/15 |
| 29 | 4 | 1 | 1 | 1 | 8/5 | 8/5 | 0 | 0 | 0 | 0 |
| 31 | 1 | 3 | 1 | -1 | 8/5 | 16/15 | 8/15 | 0 | 8/15 | 0 |
| 32 | 2 | 4 | -1 | 1 | 0 | 4/5 | -4/5 | -4/5 | 0 | 0 |
| 33 | 3 | 5 | -1 | -1 | 0 | 8/15 | -8/15 | 8/15 | -8/15 | -8/15 |
| 34 | 4 | 6 | 1 | -1 | 8/5 | 16/15 | 8/15 | 0 | 8/15 | 0 |

## Normen und Mittelwerte

| Funktion | Mittel | L²-Norm² | L²-Norm ≈ | L¹-Norm | Maximum Betrag |
|---|---:|---:|---:|---:|---:|
| W | 1 | 8/5 | 1.2649110641 | 1 | 8/5 |
| Q | 1 | 52/45 | 1.0749676998 | 1 | 8/5 |
| R | 0 | 4/9 | 0.6666666667 | 5/9 | 16/15 |
| r5q7 | 0 | 52/225 | 0.4807401701 | 1/3 | 4/5 |
| q5r7 | 0 | 8/45 | 0.4216370214 | 4/15 | 16/15 |
| r5r7 | 0 | 8/225 | 0.1885618083 | 4/45 | 8/15 |

## Orthogonalitäten

| Testfunktion f | E(Rf) |
|---|---:|
| 1 | 0 |
| chi5 | 0 |
| chi7 | 0 |
| chi5chi7 | 0 |
| Q | 0 |
| W | 4/9 |

## Projektion und Grenzen

Q ist genau die orthogonale Projektion von W auf span{1, χ₅, χ₇, χ₅χ₇}. Ihre Koeffizienten sind 1, 1/3, 1/5, 1/15.
Stärker formuliert: Q = E(W | χ₅, χ₇). Daher ist E(R f(χ₅,χ₇))=0 für jede Funktion der beiden Legendre-Vorzeichen, nicht nur für eines der drei nichtkonstanten Basisprodukte.
Die drei Restterme sind paarweise orthogonal. Ihre quadrierten Normen addieren sich zu 4/9.
Daher ||R||₂/||W||₂ = sqrt(5/18) ≈ 0,5270463; der ausgelassene Anteil der quadrierten Norm ist 5/18.
Dieser nicht kleine Rest widerlegt das projizierte Modell nicht: Er koppelt exakt nicht an den genannten quadratischen Projektionsraum.
Für einen beliebigen globalen Gewichtskern K gilt dagegen nur E(RK)=E(R(K−P K)) und |E(RK)|≤(2/3)||K−P K||₂.
Beispielsweise E(RW)=4/9 zeigt, dass allgemeine Gewichtungen nicht automatisch ausgelöscht werden. Das ist ein algebraischer Kontrollfall, keine Aussage über den tatsächlichen Primzahlkern.
Zur tatsächlichen Kopplung mit Primzahl- und Mustergewichten sind deren bedingte Restklassenmittel erforderlich. Diese werden hier nicht erzeugt oder vorausgesetzt.

## Allgemeine lokale Restnorm

Für eine ungerade Primzahl ℓ∤h, Gleichverteilung auf den ℓ−1 Einheiten, c=−χℓ(h)/(ℓ−2), w=(ℓ−1)/(ℓ−2)·1(a≠h), q=1+cχ und r=w−q:

- E(r)=E(rχ)=0.
- E(w²)=(ℓ−1)/(ℓ−2), E(q²)=1+1/(ℓ−2)².
- **E(r²)=(ℓ−3)/(ℓ−2)².**
- E(|r|)=2(ℓ−3)/((ℓ−1)(ℓ−2)).
- Für ℓ≥5: max|r|=(ℓ−3)/(ℓ−2); für ℓ=3 ist r identisch null.

Der Wert am ausgeschlossenen Rest h ist −(ℓ−3)/(ℓ−2). An den (ℓ−3)/2 übrigen Resten mit χ(a)=χ(h) ist er 2/(ℓ−2), an den Resten mit entgegengesetztem Symbol null.
Falls ℓ|h, gibt es auf den Einheiten keinen zusätzlichen Ausschluss; dann ist die korrekt normierte lokale Dichte w=q=1 und r=0.

Reproduktion: `python stufe_a.py`. Ausschließlich Standardbibliothek; keine Primzahlsiebe oder Zufallssimulationen.
