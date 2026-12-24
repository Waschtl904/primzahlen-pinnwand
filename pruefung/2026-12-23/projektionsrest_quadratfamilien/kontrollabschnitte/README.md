# Abstand 12 bei log₁₀ y = −1,60 · Kontrollabschnitte und Partnerwahl

Explorative Fortsetzung zu [PR #5](https://github.com/Waschtl904/primzahlen-pinnwand/pull/5), 23. Dezember 2026. Die drei Vergleichsabschnitte sind jetzt nachgezählt. Im Zielabschnitt von einer bis zwei Milliarden liegt ein Vergleichswert aus allen Einzelprimzahlen bereits um **+0,08353** über dem Modell, wenn jede Block- und Restklasse dasselbe Gewicht erhält wie in der tatsächlichen Paarmessung. Mit den Gewichten der tatsächlichen Paarendpunkte sinkt der Überschuss auf **+0,05357**. Beide Werte sind Mittel über die zwei Seiten des Abstands 12.

## Wo der Überschuss auftritt

Für jede Seite erhält jeder der 40 Blöcke und jeder Rest modulo 35 eine eigene Zelle. Der Vergleichswert S nimmt für jede Zelle das mittlere Mustergewicht aller Einzelprimzahlen und multipliziert es mit der Zahl der tatsächlichen Paarendpunkte in dieser Zelle. Die Summe wird wie die Paarmessung normiert. Dadurch haben S und die Paarmessung P dieselben Block- und Restklassenhäufigkeiten. Sie können sich innerhalb einer Zelle unterscheiden, wenn die Primzahlen mit einem echten Partner andere mittlere Mustergewichte haben. Die Vergleichsgruppe aller Primzahlen schließt die Paarendpunkte selbst ein.

| Untergrenze L, Abschnitt (L, 2L] | S minus Modell, Seitenmittel | P minus S, Seitenmittel | P minus Modell, Seitenmittel |
|---:|---:|---:|---:|
| 100.000.000 | +0,01152 | −0,03388 | −0,02236 |
| 316.227.760 | +0,00379 | −0,04082 | −0,03703 |
| **1.000.000.000** | **+0,08353** | **−0,02996** | **+0,05357** |
| 3.162.277.640 | +0,05042 | −0,03861 | +0,01181 |

S minus Modell und P minus S ergeben vor Rundung genau den Paarrest P minus Modell. Im Zielabschnitt liegt S auf der größeren Seite um +0,10205 und auf der kleineren um +0,06501 über dem jeweiligen Modell. Die Paarendpunkte liegen auf beiden Seiten unter S, um −0,05006 bzw. −0,00987. Die Unterschiede P minus S liegen im Seitenmittel in allen vier Abschnitten zwischen −0,04082 und −0,02996. Ihre Block-Jackknife-Diagnosen liegen zwischen 0,03167 und 0,04423. Das gemeinsame Minus gilt für das Mittel der beiden Seiten. Einzeln ergibt sich auch ein Plus, auf der größeren Seite bei 100 Millionen (+0,00641) und auf der kleineren Seite bei rund 3,16 Milliarden (+0,03549). Ob der Unterschied andernorts stabil ist, bleibt offen. [Alle zwölf Ergebnisse mit Blockdiagnosen und Randkorrektur](partnerstandardisierung.csv)

Formal gilt mit der Anzahl der Paarendpunkte $N^P_{br}$, der Zahl der Einzelprimzahlen $N^I_{br}$ und der Summe ihrer Mustergewichte $T^I_{br}$ im Block b und Rest r:

$$
S = \frac{\sqrt{x}}{N^P}\sum_{b,r:\,N^I_{br}>0} N^P_{br}\,\frac{T^I_{br}}{N^I_{br}},
\qquad x=\sqrt{L\cdot 2L}.
$$

Die Paarzählung teilt nach der kleineren Primzahl ein. Für den größeren Endpunkt wird deshalb auch der Einzelprimzahl-Vergleichsblock $(a,b]$ nach $(a+12,b+12]$ verschoben. Dazu wurden an allen 41 Grenzen die Häufigkeiten und Gewichte in den zwölf Randpositionen berücksichtigt. Die größte dadurch verursachte Änderung von S beträgt 0,00000418. Die Blöcke, die Paarhäufigkeiten und beide Seiten bleiben bei jedem Jackknife-Schritt gekoppelt. Da die Paarhäufigkeiten bereits in S eingehen, liefert die Zerlegung einen deskriptiven Vergleich. Sie identifiziert keine kausale Wirkung der Partnerprimalität.

## Gegenprobe zur Modulo-35-Projektion

Hier dienen W als vollständige lokale Zulässigkeitsmaske und Q als ihr Mittel innerhalb der vier Legendre-Zeichenzellen. Diese Gegenprobe verwendet alle Einzelprimzahlen im unverschobenen Abschnitt. Gemessen wird die gewichtete Differenz W − Q, auf beiden Seiten jeweils mit derselben Normierung nach der Zahl aller Einzelprimzahlen. Für die Blockdiagnose entfallen derselbe Block und seine Primzahlen auf beiden Seiten.

| L | W − Q, größere Seite | W − Q, kleinere Seite | Mittel beider Seiten | Block-Jackknife des Mittels |
|---:|---:|---:|---:|---:|
| 100.000.000 | +0,00241 | −0,00486 | −0,00122 | 0,00863 |
| 316.227.760 | −0,01542 | +0,00044 | −0,00749 | 0,00699 |
| 1.000.000.000 | −0,00991 | +0,01446 | +0,00228 | 0,00653 |
| 3.162.277.640 | +0,01139 | −0,00293 | +0,00423 | 0,00620 |

In allen vier Abschnitten haben die beiden Seiten verschiedene Vorzeichen. Ihre Mittel weisen dieselbe Vorzeichenfolge auf wie die Paarreste, bei kleineren Beträgen. Für die relative Klasse −1,60 ändern sich mit dem Abschnitt auch die Führergrenzen und die Anzahl der Muster. In aufsteigender Reihenfolge sind es 55.433, 72.657, 92.358 und 114.893. Die Daten lassen räumliche Schwankungen und eine abschnitts- oder kernabhängige Modellabweichung weiterhin zu. Der separat entworfene Hauptfamilientest mit 6.222 Mustern bleibt offen. Die Blockdiagnosen beschreiben räumliche Streuung. [Einzelseiten, gekoppelte Mittel, Paarwerte und Nenner](vergleich_h12.csv)

## Prüfungen und Daten

- Der vollständige frühere Lauf mit den vier NumPy-Dateien reproduzierte die [gespeicherte Prüfausgabe](../Pruefausgabe.txt) bytegenau. SHA-256 der Ausgabe: `2825921be8849f1632a11c58224771699a29159ed6dcbeaf47c5a80f147b91bb`. Die 51 Quelldateien wurden mit den Git-Blobs von [0b5241e](https://github.com/Waschtl904/primzahlen-pinnwand/commit/0b5241ebf3e9e1e57013128acfd53278332b1a84) abgeglichen.
- Der [rationale Maskentest](maskenidentitaeten.py) baut die Projektionswerte mit der Produktformel aus den zwei lokalen Zeichen auf. Für drei Grundabstände, zwei Seiten und 24 Reste gelten beide Summenidentitäten exakt. [144 CSV-Zeilen mit den 288 Einzelprüfungen](maskenidentitaeten.csv)
- Die drei neuen Zählungen umfassen zusammen 163.230.554 Einzelprimzahlen. Alle 120 Paarzahlen je Block stimmen mit dem bisherigen Archiv überein. Für die 480 unnormierten Gewichtssummen der beiden Seiten und beiden Charakteranteile beträgt die größte absolute Abweichung 1,78 × 10⁻¹⁵. Im ersten Block des Zielabschnitts wurden zusätzlich die Häufigkeiten und Gewichtssummen je Rest für Paare und Einzelprimzahlen mit dem Bestand abgeglichen. Die Gesamtprimzahlzahlen in allen vier Abschnitten stimmen mit `sympy.primepi(2*L) - sympy.primepi(L)` (SymPy 1.14.0) überein. [Zählprotokoll](kontrollzaehlung-lauf.log) · [Primzahlanzahlen](primzahlanzahlen.csv)
- Die neuen CSVs enthalten je 1.400 Zeilen (40 Blöcke × 35 Reste): [100 Millionen](werte_h12_1e8.csv), [316 Millionen](werte_h12_3e8.csv), [3,16 Milliarden](werte_h12_3e9.csv). `primecount` zählt alle Einzelprimzahlen, `F12_gross` und `F12_klein` summieren deren Mustergewichte. Die vier `paarzahl_`- und `paargewicht_`-Spalten beziehen sich auf die tatsächlichen Paarendpunkte. Für den [Zielabschnitt](../tabellen/README.md) werden die bereits gespeicherten Tabellen verwendet.

## Nachrechnen

Die Befehle gelten in einem Checkout des PR-Branches, im Ordner dieser README. Benötigt werden Python 3.10+ und NumPy. Die beiden Auswertungen lesen die bereits gespeicherten Zählungen. Für die Standardisierung berechnet das Skript zusätzlich die Einzelprimgewichte an den Blockrändern.

```sh
repo_root=$(git rev-parse --show-toplevel)
python -B auswerten.py . ..
python -B partnerstandardisierung.py "$repo_root" ../quadratfamilien .
python -B maskenidentitaeten.py
```

Zur vollständigen Wiederholung der drei Kontrollzählungen in einem separaten Ausgabeverzeichnis:

```sh
python -B kontrollzaehlung.py "$repo_root" ../quadratfamilien nachgezaehlt
python -B auswerten.py nachgezaehlt ..
```

Die [gekreuzte Vergleichsanordnung für Zahlenabschnitt und Musterkern](../abschnitt_und_kern/README.md) inventarisiert die gespeicherten Werte für dieselben absoluten Führerbänder in vier Abschnitten.
