# Versuch 5: unabhängige Gegenzählung

Geprüfter GitHub-Stand: `2666c8afaa382ddcf1ce82d65b511cb6fece1f47`.
Eingabe: `ausgabe/versuch5/test_1e9.npz`; der SHA-256 der tatsächlich gelesenen Datei steht in `recount.json`.
Umfang: `10^9 < p <= 2*10^9`, Abstände 18, 24 und 30, 40 Blöcke mit jeweils 25.000.000 Zahlen.

## Ergebnis

Alle nachgerechneten Werte stimmen mit den gelieferten Daten überein.

| Prüfung | Anzahl | Ergebnis |
|---|---:|---|
| Paarzahlen je Abstand und Block, eigenes Python-Sieb | 120 | exakt gleich |
| Fast-Paarzahlen je Abstand, Seite und Block, SymPy-Primalität | 240 | exakt gleich |
| Gewichtete Hauptfamilienwerte, Führer bis 10^6 | 240 | größte Differenz 1,51·10^−14 |
| Vollständige Summen zweier feiner Führerklassen im ersten Block | 12 | größte Differenz 5,24·10^−10 |
| Paarzahlen je Abstand und Block, zusätzlicher eigener C-Zählweg | 120 | exakt gleich |

| Abstand | Paare | Fast-Paare, größere Zahl | Fast-Paare, kleinere Zahl |
|---|---:|---:|---:|
| 18 | 5.927.648 | 208 | 250 |
| 24 | 5.926.373 | 143 | 93 |
| 30 | 7.902.096 | 178 | 188 |

Der Python-Lauf einschließlich der beiden feinen Klassen dauerte hier 15,3 Sekunden. Das ist eine Laufzeit dieses Prüfprogramms und keine Aussage zur Laufzeit der vollständigen Versuch-5-Zählung.

## Rechenweg

`recount.py` verwendet einen eigenen segmentierten NumPy-Siebweg und den schon für Versuch 4 geschriebenen unabhängigen Pilotcode. Die Paarzuordnung geschieht über Primzahlindizes. Die Fast-Paare werden unabhängig durch SymPy entschieden und dem Block der kleineren Zahl zugeordnet.

Die Hauptfamilie mit 6.222 Mustern wird unabhängig rekursiv erzeugt. Ihre gewichtete Messfunktion wird als Walsh-Tafel berechnet, direkt an den neu gesiebten Paarzahlen ausgewertet und mit der Summe der ersten elf halben Führerklassen verglichen. Auch deren gesamte Normalisierung stimmt überein. `pilot_v5.py` ist die vorbestehende eigene Pilotfassung mit entfernter Beschränkung auf Abstände, die zu allen Musterprimzahlen teilerfremd sind: Die vorhandene Formel liefert für den neuen Fall 5|30 korrekt μ_5=0.

Für die zwei feinen Klassen werden die Führer mit exakter Ganzzahlarithmetik klassiert:

- `10^8 <= d < 10^8.5`: 21.694 Muster;
- `10^8.5 <= d < 10^9`: 30.717 Muster.

Alle Muster dieser beiden Klassen werden für sämtliche sechs Seiten im ersten Block `(10^9, 1.025*10^9]` über eine eigene Walsh-Auswertung vollständig summiert. Der Rechenweg benutzt nicht die 128×128-Matrizen des gelieferten Zählprogramms und importiert weder `versuch5_zaehlen.py` noch `versuch5_gegenprobe.py`.

`count_pairs.c` ist ein zusätzlicher segmentierter C-Siebweg mit ausschließlich ungeraden Speicherplätzen; er zählt die Paare und ordnet sie unabhängig den 40 Blöcken zu. Die Ergebnisse stehen in `count_pairs.txt`.

## Sichtprüfung der gelieferten Gegenprobe

`versuch5_gegenprobe.py` wurde gelesen, nicht nochmals ausgeführt. Die überprüften Intervallgrenzen, Zuordnung des Primzahlquadrats zur größeren bzw. kleineren Seite, Behandlung der Primteiler des Abstands und ganzzahlige Klassierung sind konsistent. Die Gegenprobe verändert bei Ausführung ihren Ergebnisbericht; sie wurde für diesen Audit nicht zur Erzeugung der eigenen Prüfergebnisse benutzt.

## Grenze

Keine vollständige Neuzählung aller feinen Muster in allen 40 Blöcken. Über Führer 10^6 hinaus wurden nur die genannten zwei Klassen im ersten Block unabhängig bestätigt. Die theoretische Übergangsformel, ihre numerischen Abschneidefehler und die statistischen Kriterien sind nicht Gegenstand dieses Zählaudits.

## Reproduktion

Der Ordner `counts` liegt neben `repo`, das den geprüften Repository-Stand enthält. Benötigt werden Python, NumPy und SymPy sowie für den zusätzlichen Zählweg GCC und die mathematische C-Bibliothek.

```sh
python recount.py
gcc -O3 -Wall -Wextra count_pairs.c -lm -o count_pairs
./count_pairs > count_pairs.txt
```

`recount.json` enthält die Blockwerte, Vergleiche und den Quelldateihash. Der C-Lauf liefert 120 Zeilen `Abstand Blockindex Paarzahl`; diese wurden zusätzlich alle mit `test_1e9.npz` verglichen.
