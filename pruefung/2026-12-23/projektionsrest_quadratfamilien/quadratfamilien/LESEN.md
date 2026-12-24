# Primzahlen-Pinnwand · Quadratfamilien

Explorative Auswertung vom 6. Dezember 2026 zum [PR 5](https://github.com/Waschtl904/primzahlen-pinnwand/pull/5). Alle neuen Daten und Skripte liegen außerhalb des Projekts. Die ursprünglichen Kriterien und Vorhersagen bleiben unverändert.

## Dateien und Schnellstart

Die Tabellen sind UTF-8-CSV mit Semikolon und Dezimalkomma. Die Zählungen sind in vier komprimierten NPZ-Dateien enthalten. Für die Neuberechnung der Tabellen mit diesen Dateien genügen Python ab 3.10, NumPy und der angegebene Projektstand. Das Skript importiert die vorhandenen Lesefunktionen und die Gewichtung des Prüfprogramms pilot_v5.py.

Im entpackten Verzeichnis in einer Shell ausführen. Bei schon vorhandenem Checkout den Pfad entsprechend anpassen und die ersten beiden Befehle überspringen.

```sh
git clone -b versuch-5-folgeprobe https://github.com/Waschtl904/primzahlen-pinnwand.git repo
git -C repo checkout --detach 40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b
python -B auswertung.py repo
```

Für eine vollständige Wiederholung ab dem Sieb mit einem C++17-Compiler ausführen. Dabei werden lokale Ergebnisdateien im entpackten Arbeitsverzeichnis erneuert. Der Checkout dient nur als Eingabe.

```sh
python -B radtest.py repo
python -B abschnitte.py repo
g++ -O3 -std=c++17 gegenprobe.cpp -o sieb
./sieb > kontrolle.csv
python -B auswertung.py repo
```

Die vier Durchläufe benötigen je nach Rechner mehrere Minuten. Die mitgelieferte Datei kontrolle.csv erlaubt die Auswertung auch ohne C++-Compiler. Die Anzeige der Zahlen im PDF ist gerundet.

## Daten und Interpretation

- Abstaende.csv enthält je Abschnitt, Abstand und Seite Messung, Modell, Rest, Fehler und die additiven Beiträge der drei Charakterfamilien, wobei 8 und −8 zusammengefasst sind. Die Gruppierung beruht auf beiden Seiten und zehn Klassen des PR. Alle neuen Messungen betreffen log₁₀ y = −1,60. Die Spalte im_PR_Ziel bezieht sich ausschließlich auf die acht bereits im Zielabschnitt vorhandenen Abstände dieser drei Familien.
- Abschnitte.csv fasst die alten acht und die zusätzlichen 16 Abstände getrennt und zusammen. Die früheren sechs Einzelabstände 30, 36, 42, 60, 66, 90 außerhalb der drei Familien gehen nicht in diese Mittel ein. Die Bezeichnungen 3e8 und 3e9 stehen für die tatsächlichen Untergrenzen 316227760 und 3162277640. Jeder Abschnitt endet beim Doppelten seiner Untergrenze. Die kleinere Zahl p liegt in (L,2L]. Die größere Zahl darf bis 2L+h reichen.
- Kontraste.csv enthält 672 gepaarte Differenzen über alle vier Abschnitte. Delta ist der Messwert bei Abstand b minus der bei Abstand a. Der gleiche Modellwert hebt sich auf. Viertel 1 bis 4 sind Beiträge aus je zehn aufeinanderfolgenden Blöcken in der Normierung des ganzen Abschnitts.
- Blockbeitraege.csv enthält die 40 Einzelbeiträge der 48 Seiten im Zielabschnitt. Für jede Seite wird der Beitrag um den gesamten Messwert mal Paaranteil dieses Blocks zentriert. Für die Fehler werden diese zentrierten Werte zuerst innerhalb desselben Blocks kombiniert. Für die Summe gilt die diagnostische Fehlerformel sqrt(B/(B−1) mal Summe der quadrierten kombinierten Blockreste), B=40. Für die Gruppierung zu zehn Blöcken werden je vier benachbarte Blockreste addiert. Die 0,02-Toleranz ist hier nie enthalten. Keine Unabhängigkeit der Seiten oder kalibrierten p-Werte vorausgesetzt.
- Endpunkte.csv listet pro Vergleich und Seite die tatsächliche Schnittmenge, die Hardy–Littlewood-Näherung und zwei verschiedene Zerlegungen der gewichteten Differenz. Die Normierung je Abstand ist E=N/sqrt(L·sqrt(2)). Auf der gemeinsamen Menge tragen feste Endpunkte dieselben unnormierten Gewichte. Deshalb lautet ihr Nettobeitrag Summe gemeinsamer Gewichte mal (1/E_b − 1/E_a). Alle übrigen Endpunkte bilden den exklusiven Beitrag. Die zweite Zerlegung teilt nach Zulässigkeit auf dem Rad modulo 35. Sie ist keine Zerlegung nach tatsächlicher Partnerprimalität. Beide Zerlegungen ergeben je für sich die ganze Differenz. Die Spalte relativ_prozent ist 100 mal (Messzahl/HL − 1).
- Neun_Gruppen.csv aggregiert die 168 Endpunktzählungen nach den verschiedenen Primteilern ab 5 der Abstandsdifferenz. Die Gruppengrenzen ergeben sich rein arithmetisch. Die Messungen teilen Primzahlen, Seiten und Abstände.
- kontrolle.csv enthält 216 C++-Zählungen. i, j, k und seite sind nullbasiert. i bezeichnet 6,12,18 und j,k die Multiplikatoren 1,2,3,4,6,8,9,12 in dieser Reihenfolge, vor dem Quadrieren. Seite 0 ist groß, 1 klein. Die Diagonalen sind die 48 Paarzahlen, die 168 übrigen Werte die Schnittmengen. Das Zweitsieb prüft keine Charaktergewichte.
- radwerte.npz enthält die Zielzählungen mit den Achsen Familie, Multiplikator, Seite, Block und gegebenenfalls Speiche. s8 und s35 sind Summen nach Rest modulo 8 (1,3,5,7) bzw. 35 (0 bis 34), vor Division durch E. c8 und c35 sind Häufigkeiten. pair8 enthält nur die beiden Beiträge 8 und −8. shared und shared_score sind Zahl und Gewichtssumme an gemeinsamen Endpunkten mit den Achsen Vergleich, Seite und Block des kürzeren Abstandes. Die weiteren Dateien werte_*.npz enthalten für die drei äußeren Abschnitte die Paarzahlen und beide gewichteten Teilbeiträge vor Division durch E.

## Herleitung und Grenzen

Die ausgewählten Abstände h=g·m² haben g aus 6,12,18 und m aus 1,2,3,4,6,8,9,12. Die Primfaktoren 2 und 3 sind bereits in g enthalten. Für alle ungeraden Primzahlen außer 3 ist m² ein invertierbares Quadrat. Bei 3 sind die Symbolwerte null. Daher bleiben die lokalen Daten und die Messfunktion am festen Endpunkt je Seite exakt erhalten. Zur Übertragung wird der jeweilige gespeicherte Modellwert von 6, 12 oder 72 gelesen. Bei 18 dient also 72 als Repräsentant, auch in den äußeren Abschnitten. Die übertragenen Kurven sind keine vorab registrierten neuen Vorhersagen.

Für 0 < a < b und einen gemeinsamen kleineren Endpunkt n werden die Zahlen n, n+a, n+b gezählt. Für einen gemeinsamen größeren Endpunkt sind es n, n−a, n−b. Die zulässigen Bereiche für n sind (L,2L] bzw. (L+b,2L+a]. Der neutrale Vorfaktor der Dreierkonstellation für die untersuchten Abstände ist

C = 9 · Produkt über Primzahlen p ≥ 5 von (1−3/p)/(1−1/p)³.

Die 9 entsteht aus den lokalen Faktoren 4 und 9/4 an 2 und 3. Für jeden Primteiler p ≥ 5 von b−a wird der Faktor (p−2)/(p−3) einmal zusätzlich multipliziert. Das ist der exakte Quotient der lokalen Dichten, da zwei verbotene Restklassen zusammenfallen. Die Zahlen selbst werden mit C mal Radfaktor mal Integral von 1/(ln n · ln(n±a) · ln(n±b)) über den jeweiligen Bereich angenähert. drilling.py verwendet Primzahlen bis 10⁶ und 48-Punkt-Gauß-Legendre-Quadratur. Kein Parameter wurde an die Messungen angepasst. Es handelt sich um einen nachträglichen Vergleich mit einer Vermutung. Die Näherung gilt für ungewichtete Anzahlen und erklärt die gewichtete Abweichung nicht automatisch.

Quelle zur singulären Reihe und zur Vermutung: D. A. Goldston, J. Pintz und C. Y. Yıldırım, Clay Mathematics Proceedings 7, S. 132, Gl. (21)–(22), https://www.claymath.org/wp-content/uploads/2022/03/cmip07c.pdf#page=141
