# Versuch 4: unabhängige Prüfung des Zählwegs

Geprüft wurde ausschließlich der bereits offengelegte Abschnitt
10^9 < p <= 2*10^9 mit den Abständen h=12 und h=36.
Die früher geprüften Zählungen bis 5*10^11 wurden nicht wiederholt.
Neue Daten für h=18,24,30 wurden weder geöffnet noch erzeugt.
Kein Modell wurde angepasst und kein Folgeversuch gestartet.

## Ergebnis

Im Zählweg für den konkret verwendeten Aufruf wurde kein blockierender
Fehler gefunden. Eine eigene segmentierte Siebrechnung mit dem bereits
zuvor unabhängig geschriebenen Pilot-/Holdout-Verfahren bestätigt:

- 80 Paarzahlen: 40 Blöcke für jeden der beiden Abstände;
- 160 Fast-Paarzahlen K: vier Seiten in 40 Blöcken, Primzahlentscheidungen
  unabhängig mit SymPy;
- 160 gewichtete Messwerte der Hauptfamilie: jeweils aus der eigenen
  Primzahlliste direkt summiert, gegenüber der Rekonstruktion aus den
  gelieferten Rohzeichensummen;
- 5.280 ausgewählte rohe Zeichensummen: 33 Muster, vier Seiten, 40 Blöcke.

Die größte Differenz der Hauptfamilienmesswerte beträgt 1,16e-14.
Die vollständige eigene Rechnung dauerte 22,30 Sekunden.

Die Hauptfamilie hat 6.222 Muster mit Führer bis 10^6. Ihre Gesamtwerte sind:

| Fall | Paare | K | Vorhersage -K/2 | Messwert | Modellfehler |
|---|---:|---:|---:|---:|---:|
| h=12, größere Zahl | 5.927.939 | 248 | -124,0 | -114,596259 | 34,299106 |
| h=12, kleinere Zahl | 5.927.939 | 179 | -89,5 | -66,654274 | 31,883522 |
| h=36, größere Zahl | 5.927.187 | 0 | 0 | 2,605214 | 22,512081 |
| h=36, kleinere Zahl | 5.927.187 | 133 | -66,5 | -62,294579 | 28,415781 |

Diese Werte betreffen die Hauptfamilie bis 10^6. Sie sind nicht mit den
Fernfeldwerten aus 42.654 Mustern bis 10^8 zu verwechseln.

Ein zweiter eigener Rechenweg, das ältere C-Sieb mit ausschließlich auf
10^9 und 2*10^9 angepassten Bereichsgrenzen, bestätigt beide Paarzahlen
erneut. Es zählt außerdem 47.374.753 Primzahlen im Intervall.

Die gelieferten JSON-Klassensummen der ersten elf Führerklassen
(zusammen die Hauptfamilie) ergeben dieselben 160 Blockwerte. Ihre
Abweichungen bis 5,64e-10 liegen innerhalb der dokumentierten Rundung
der Klassenzähler auf sechs Dezimalstellen. Alle vier Nenner stimmen.

## Codeprüfung

Für LO=10^9, HI=2*10^9 und h=12,36 sind geprüft:

- Start und Ende des segmentierten Siebs einschließlich des Randbereichs
  bis hi+36;
- Zuordnung eines Paares über seine kleinere Zahl, auch an Blockgrenzen;
- 40 Blöcke zu je 25.000.000 Zahlen;
- Zuordnung der größeren und kleineren Zahlen zu den Zeichenfächern;
- Walsh-Transformation, Entkorrelation und Gewichtung;
- Bestimmung der Fast-Paare mit q^2-h beziehungsweise q^2+h;
- Ordnung der 6.222 exportierten Muster und Rückrechnung daraus.

Die allgemein parametrisierte CLI setzt derzeit implizit voraus, dass LO
durch 40 teilbar und groß genug ist. Für den tatsächlich verwendeten
Aufruf ist diese Voraussetzung erfüllt. Eine beliebige andere LO-Eingabe
ist durch diese Prüfung nicht freigegeben.

## Reichweite

Die eigene Vollzählung bestätigt alle Paarzahlen, K-Werte und gewichteten
Hauptfamilienpunkte im geprüften neuen Intervall. Von den einzelnen rohen
Zeichensummen wurden 33 Muster pro Seite und Block direkt gegengeprüft.
Die feinen Führerklassen oberhalb 10^6 wurden hier nicht vollständig durch
einen weiteren unabhängigen Vollzählweg reproduziert. Diese Prüfung
entscheidet nicht über Modellanpassung, statistische Kalibrierung,
Präregistrierung oder das Urteil über die Übergangskurve.

## Reproduktion

Benötigt werden Python 3, NumPy, SymPy und für den zusätzlichen C-Weg GCC.
Im Ordner dieser Datei:

```sh
python recount_main.py --package-path /pfad/zum/entpackten/primzahlen-pinnwand
gcc -O3 -o gegencheck_paarzahlen gegencheck_paarzahlen.c -lm
./gegencheck_paarzahlen > gegencheck_paarzahlen.txt
python check_main_classes.py --package-path /pfad/zum/entpackten/primzahlen-pinnwand
```

`pilot.py` ist die unveränderte Kopie des zuvor verwendeten eigenen
Pilotprogramms. `independent_recount.json` enthält alle 40 Blockergebnisse,
`class_sums_check.json` den Abgleich mit den JSON-Klassen und dem C-Sieb.
Die SHA-256-Werte der geprüften Eingabedateien sind im Rechenprotokoll
enthalten. Es läuft kein weiterer Rechenprozess dieses Prüfauftrags.
