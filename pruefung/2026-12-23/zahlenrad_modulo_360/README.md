# Was auf dem 360er-Rad vor der zwölften Potenz passiert

Auf Sebastians Gradkreis entspricht jeder Rest einem Winkel. Blatt E7 zeigt bereits die sechs Strahlen der Primzahlquadrate. Verfolgt man alle Potenzen, fällt ein Wechsel auf: Auf sechs erreichbare Plätze beim Quadrieren folgen 32 beim Kubieren, drei bei der vierten Potenz und wieder alle 96 bei der fünften. Bei der zwölften Potenz stehen sämtliche teilerfremden Startreste auf der 1. Bei der dreizehnten steht jeder wieder auf seinem eigenen Startplatz. [Original-Gradkreis E5](../../../ausgabe/experiment_spaltenzahl/blaetter/E5_gradkreis_360.png) · [Die sechs Quadratstrahlen in E7](../../../ausgabe/erkundung/blaetter/E7_sechs_strahlen.png)

## Zwei Startplätze, ein Quadratrest

> Jedes Potenzbild entsteht neu aus den ursprünglichen Startplätzen.

| Startrest | Quadrat modulo 360 | Fünfte Potenz modulo 360 |
|---|---:|---:|
| 7 | 49 | 247 |
| 187 | 49 | 67 |

Wer nur die 49 sieht, kann die beiden Startplätze nicht mehr unterscheiden. Die Ziele 247 und 67 lassen sich bestimmen, weil für die fünfte Potenz die ursprüngliche 7 beziehungsweise 187 vorliegt. Ob eine Zahl prim ist, bleibt eine andere Frage. So haben etwa 7 und 1.807 denselben Startrest und damit dieselbe vollständige Bahn, obwohl 1.807 zusammengesetzt ist.

![Sechs Potenzbilder auf dem Gradkreis. Die Quadrate bilden zwei gleichseitige Dreiecke, die vierten Potenzen ein Dreieck und die sechsten Potenzen zwei Punkte.](potenzrad.png)

## Ein Rundgang mit der 7

| Exponent k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rest von 7ᵏ | 7 | 49 | 343 | 241 | 247 | 289 | 223 | 121 | 127 | 169 | 103 | **1** |
| Erreichbare Plätze aus allen 96 Startresten | 96 | 6 | 32 | 3 | 96 | 2 | 96 | 3 | 32 | 6 | 96 | **1** |

Die erste Zeile folgt immer derselben 7. Die zweite potenziert bei jedem k das **gesamte ursprüngliche Rad**. Daher können nach einer Potenz mit wenigen Zielplätzen bei der nächsten wieder viele auftauchen. Genau 32 der 96 Startreste erreichen die 1 erstmals bei k = 12. Die übrigen haben kürzere Perioden. Für die Perioden 1, 2, 3, 4 und 6 lauten ihre Anzahlen 1, 15, 2, 16 und 30. [Alle 96 Bahnen einzeln](bahnen.csv) · [Exakte Prüfung je Exponent](geometrie_gegenprobe.csv)

## Die Formen kommen vom Raster

| Exponenten | Zielplätze | Startreste je Zielplatz | Was auf dem Rad zu sehen ist |
|---|---:|---:|---|
| 1, 5, 7, 11 | 96 | 1 | Jeder teilerfremde Platz wird genau einmal getroffen. |
| 2, 10 | 6 | 16 | Zwei gleichseitige Dreiecke mit Ecken bei **1, 121, 241** und **49, 169, 289**. Das zweite ist um 48° gedreht. |
| 3, 9 | 32 | 3 | Genau die teilerfremden Plätze, die modulo 9 den Rest 1 oder 8 haben. |
| 4, 8 | 3 | 32 | Übrig bleibt das Dreieck **1, 121, 241**. |
| 6 | 2 | 48 | Die beiden Punkte **1 und 289**. |
| 12 | 1 | 96 | Alle landen bei **1**. |

Ein geometrisches Detail lässt sich ohne Tabelle sehen. Nimm gegenüberliegende Startplätze, etwa 7 und 187. Bei **ungeraden** Potenzen liegen ihre Ziele einander wieder genau gegenüber. Bei **geraden** Potenzen fallen sie zusammen. In der Entwicklung von (a + 180)ᵏ verschwinden modulo 360 alle Terme mit 180². Weil a ungerade ist, bleibt als Abstand der Zielplätze 180·k modulo 360. Das gilt für sämtliche 96 teilerfremden Startreste.

**Warum genau diese Anzahlen?** Die drei Koordinaten eines Platzes sind seine Reste modulo 8, 9 und 5. Zusammen bestimmen sie den Platz modulo 360 eindeutig. Modulo 8 haben alle vier teilerfremden Reste Quadrat 1. Modulo 9 durchläuft die 2 einen Zyklus der Länge 6, modulo 5 einen der Länge 4. Beim Quadrieren ergeben sich damit 1 × 3 × 2 = 6 Ziele. Bei der sechsten Potenz bleibt modulo 8 und 9 jeweils die 1, modulo 5 noch die 1 oder 4. Genau die Plätze 1 und 289 erfüllen das. Die 12 ist der kleinste gemeinsame Exponent, der alle drei Koordinaten zugleich auf 1 bringt.

Allgemein lässt sich für **dieses Rad** die Zahl der Startreste pro erreichbarem Ziel als ggT(k,2)² · ggT(k,6) · ggT(k,4) schreiben. Der erste Faktor kommt von den beiden unabhängigen Zweierzyklen modulo 8. Das Prüfsystem hat alle 96 × 12 Werte sowohl durch wiederholtes Multiplizieren als auch über die drei Koordinaten berechnet. [Rechenweg](geometrie_gegenprobe.py)

## Was die Primzahlen beitragen

Jede Primzahl größer als 5 liegt auf einem der 96 teilerfremden Startplätze. Eine zusammengesetzte Zahl desselben Restes folgt derselben Bahn. 7 und 1.807 liegen beispielsweise beide bei 7°, obwohl 1.807 = 13 · 139 ist. Die Primzahlen 2, 3 und 5 liegen außerhalb dieser 96 Plätze. Ihre zwölften Potenzen haben die Reste 136, 81 und 145.

Für den Häufigkeitsvergleich wurden zwei disjunkte Abschnitte mit je **1.000 vollen Radumdrehungen** gezählt. In jedem Abschnitt enthält jeder einzelne Startrest genau 1.000 ganze Zahlen. Die Primzahlen ab 7 belegen in beiden Abschnitten alle 96 Startreste. **Wie viele auf dem jeweiligen Strahl landen, hängt vom Zahlenabschnitt ab.**

| Was gezählt wurde | Einzelprimzahlen 7 bis 360.000 | Einzelprimzahlen 360.001 bis 720.000 |
|---|---:|---:|
| Zahl der betrachteten Primzahlen | 30.754 | 27.272 |
| p² landet auf 49 | **5.151** | **4.526** |
| p² landet auf 121 | **5.100** | **4.572** |
| p⁶ landet auf 1 | 15.357 | 13.623 |
| p⁶ landet auf 289 | 15.397 | 13.649 |

Die Quadratziele **49 und 121** haben jeweils genau 16 Startreste. Im ersten Abschnitt liegt 49 um **51** Treffer vorn, im zweiten 121 um **46**. Bei der sechsten Potenz gehören zu jedem der beiden Ziele 48 Startreste. Eine gleichmäßige Verteilung der Primzahlen auf alle Startreste ergäbe dort 15.377 bzw. 13.636 Treffer je Ziel. Die Summe der Primzahlhäufigkeiten in den zugehörigen Startresten ergibt die beobachteten Werte exakt. Die Rangumkehr ist ein Beispiel aus diesen zwei Abschnitten, keine Vorhersage eines dauerhaften Überschusses.

Hier bedeutet ein Treffer auf 49, dass **das Quadrat** einer Primzahl auf 49 landet. Die Zahl der Primzahlen, die **selbst** im Rest 49 liegen, steht getrennt in der Starttabelle. [Primzahlen je Startrest](primzahlen_start.csv) · [Alle Zielreste und exakten Häufigkeitsvergleiche](primzahlen_ziele.csv)

## Nachrechnen

Der Primzahlvergleich prüft für jeden Exponenten und Abschnitt zwei Wege. Einmal werden die gefundenen Primzahlen direkt potenziert. Einmal werden nur die Primzahlhäufigkeiten der Startreste auf die Ziele verteilt. Ein weiterer Zähler prüft alle 192 Startrest-Anzahlen der Vergleichsfenster und die 96 gespeicherten Werte des ursprünglichen Experiments bis eine Million. Alle stimmen überein. [Archivierte Zählung bis eine Million](../../../ausgabe/experiment_spaltenzahl/daten/restklassen_mod360_bis_1e6.csv) · [Prüfausgabe](archivabgleich.txt)

Vom Wurzelverzeichnis des PR-Checkouts aus mit Python ab 3.10. Nur die Abbildung benötigt zusätzlich Matplotlib.

```sh
d=pruefung/2026-12-23/zahlenrad_modulo_360
out=$(mktemp -d)
python -B "$d/geometrie_gegenprobe.py" --bahnen "$out/bahnen.csv" > "$out/geometrie_gegenprobe.csv"
python -B "$d/primzahlvergleich.py" "$out"
python -B "$d/archivabgleich.py" . "$out/primzahlen_start.csv" > "$out/archivabgleich.txt"
python -B "$d/radbild.py" "$out/potenzrad.png"
for f in bahnen.csv geometrie_gegenprobe.csv primzahlen_start.csv primzahlen_ziele.csv archivabgleich.txt
do
  cmp "$d/$f" "$out/$f"
done
```
