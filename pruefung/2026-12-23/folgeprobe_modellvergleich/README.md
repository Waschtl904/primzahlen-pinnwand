# Wo gewinnt die eingefrorene Formel von Versuch 5 auf der Folgeprobe?

Im Übergang von einer bis zwei Milliarden gewinnt Versuch 5 in **15 von 24 Kombinationen** aus Klasse und Abstand. Für jede Kombination werden die beiden Endpunkte desselben Primzahlpaares gemeinsam bewertet. Die Summe der gekoppelten quadratischen Fehler beträgt **55,96 für Versuch 5** und **139,33 für Versuch 4**. Der Vorteil konzentriert sich auf die Abstände 18 und 30 bei log₁₀ y = +0,90 und +0,40. Bei −1,60 passt Versuch 4 an allen drei Abständen besser. Die Aufschlüsselung ist explorativ. [Vollständige Vergleichstabelle](tabelle.md) · [30 Zellen mit Messwerten, Modellwerten und Blockfehlern als CSV](vergleich.csv)

## Fehlerunterschied nach Klasse und Abstand

Δ = Q₄ − Q₅ in Punkten des gekoppelten quadratischen Fehlers. **Plus bedeutet Vorteil für Versuch 5, Minus Vorteil für Versuch 4.** Die letzte Spalte addiert die drei Abstände. Alle Summen entstehen vor der Rundung. Die Klasse +0,40 ist zugleich der archivierte Prüfpunkt A und geht einmal in den Übergang B ein.

| log₁₀ y | Abstand 18 | Abstand 24 | Abstand 30 | Summe |
|---:|---:|---:|---:|---:|
| +0,90 | +36,36 | +0,01 | +21,47 | +57,84 |
| +0,40 | +6,30 | −0,04 | +24,78 | +31,04 |
| −0,10 | −5,54 | +0,58 | +1,71 | −3,25 |
| −0,60 | +2,04 | +0,80 | +1,65 | +4,48 |
| −1,10 | +1,23 | +1,16 | −0,40 | +1,99 |
| −1,60 | −1,81 | −2,88 | −7,25 | −11,94 |
| −2,10 | −0,21 | −0,20 | −0,15 | −0,57 |
| −2,60 | +0,45 | +0,33 | +3,00 | +3,79 |
| **Übergang B** | **+38,81** | **−0,24** | **+44,80** | **+83,37** |

Die Klassen +0,90 und +0,40 liefern zusammen +88,88 Punkte. Die sechs übrigen Klassen ergeben zusammen −5,50 Punkte. Jeder Abstand hat fünf Zellgewinne für Versuch 5. Ihre Größe macht den Unterschied. Bei Abstand 24 liegt Versuch 4 über den gesamten Übergang knapp vorn (12,60 gegenüber 12,84). [Summen nach Klasse und Abstand](summen.csv)

Der Fernfeldrand C1 enthält zwei weitere Klassen mit eingefrorenen Einzelwerten. Auch hier vergleichen wir beide Klassenformeln. Der historische C1-Bericht zog zum Vergleich zusätzlich die Fernfeldreferenzen −k/2 heran. Das tiefe Fernfeld C2 verwendet eine Steigung über 13 Klassen. Dafür enthält die eingefrorene Datei keine Einzelvorhersagen je Klasse und Abstand.

| log₁₀ y am Fernfeldrand | Abstand 18 | Abstand 24 | Abstand 30 | Summe |
|---:|---:|---:|---:|---:|
| +1,90 | +4,17 | −0,23 | +2,96 | +6,90 |
| +1,40 | +2,57 | +1,59 | +3,36 | +7,52 |
| **Fernfeldrand C1** | **+6,74** | **+1,37** | **+6,31** | **+14,42** |

## Was an den beiden Endpunkten passiert

Bei **Abstand 18 und +0,90** unterschätzt Versuch 4 die Messung an beiden Seiten. Die eingefrorene Formel trifft beide Werte bis auf 0,015. Das ist ihr größter Einzelgewinn. Bei **Abstand 30 und −1,60** trifft sie die kleinere Seite bis auf 0,001, unterschätzt aber die größere Seite um 0,13839. Deren Blockfehler beträgt 0,03320. Im gekoppelten Vergleich dieser Zelle gewinnt Versuch 4.

| Abstand | log₁₀ y | Endpunkt | Gemessen | Versuch 4 | Versuch 5 |
|---:|---:|---|---:|---:|---:|
| 18 | +0,90 | größer | −0,62948 | −0,94938 | −0,63247 |
| 18 | +0,90 | kleiner | −0,55605 | −1,15251 | −0,57028 |
| 30 | −1,60 | größer | +0,42009 | +0,33040 | +0,28170 |
| 30 | −1,60 | kleiner | +0,27278 | +0,33605 | +0,27367 |

## Gleiche Fehlerdefinition für beide Modelle

Ausgangspunkt sind die 40 archivierten, räumlich ausgerichteten Blöcke des Abschnitts (10⁹, 2·10⁹]. Versuch 5 verwendet die vor der Messung gespeicherten Werte. Versuch 4 verwendet seine archivierte Klassenformel `Rand(y) − k·Anteil(y)/2` mit dem beobachteten k der jeweiligen Seite, genau wie der damalige Übergangsvergleich. Die Koeffizienten von Versuch 4 und die Vorhersagen von Versuch 5 haben am analysierten Stand denselben Git-Dateiinhalt wie vor der Folgeprobe. [Festlegung vor der Messung](https://github.com/Waschtl904/primzahlen-pinnwand/blob/3dbd65ef9a61321a5243e46a70f39f4e3714a4ff/ausgabe/versuch5/vorhersage.md) · [Koeffizienten von Versuch 4](../../../ausgabe/versuch4/modell.json) · [Blockdaten](../../../ausgabe/versuch5/test_1e9.npz)

Für jede Kombination aus Abstand und Klasse enthält der Vektor $d_m$ die beiden Abweichungen „Messwert minus Modellwert“ des Modells $m$. Hat Block $i$ von $N$ Paaren den Anteil $w_i=N_i/N$ und liefert er den zweikomponentigen Beitrag $b_i$ zum Messvektor $b$, so ist sein zentrierter Beitrag $r_i=b_i-w_i b$. Aus diesen Beiträgen berechnen wir dieselbe Fehlermatrix für beide Modelle,

$$
\Sigma=\frac{40}{39}\sum_{i=1}^{40}r_i r_i^\mathsf{T}.
$$

- **Gekoppelter Fehler.** $Q_m=d_m^\mathsf{T}\Sigma^{-1}d_m$ berücksichtigt, wie die beiden Endpunktseiten innerhalb desselben Blocks gemeinsam schwanken. Alle 30 Matrizen waren positiv definit.
- **Vergleich mit der Archivzahl.** $Q_{m,\mathrm{diag}}=d_{m,g}^2/\Sigma_{gg}+d_{m,k}^2/\Sigma_{kk}$ verwendet dieselben Seitenfehler und lässt die Kovarianz weg. Damit reproduzieren wir im Übergang **51,980884 für Versuch 5** und **161,495265 für Versuch 4**. Beide Definitionen verwenden reine Blockfehler. Der bei den ursprünglichen Kriterien von Versuch 5 quadratisch addierte Toleranzterm 0,02 entfällt beim Vergleich für beide Modelle. [Archivierte Gegenrechnung](../../2026-11-19/versuch5/stats/BERICHT.md)

Bei Abstand 24 und +0,40 kippt die knappe Wertung durch die Kopplung von +0,132 auf −0,038. Die anderen 29 Zellen behalten ihren Gewinner. Dasselbe geschieht mit der Übergangssumme für Abstand 24 (+0,375 diagonal und −0,239 gekoppelt). Die Summen über Klassen und Abstände beschreiben den Fehler auf dieser Folgeprobe. Dieselben Blöcke und teilweise dieselben Primzahlen gehen in mehrere Zellen ein. Die Summen liefern daher keine kalibrierten Signifikanzwerte.

## Empfindlichkeit gegenüber räumlichen Auslassungen

Für jeden Durchgang entfernen wir dieselben räumlichen Blöcke für beide Seiten, alle Klassen, Modelle und Abstände. Paaranteile, Normierung, Messwerte, beobachtetes k und Kovarianz werden aus den verbleibenden Blöcken berechnet. Die Eingangskoeffizienten und die eingefrorenen Vorhersagen bleiben fest. Die Tabelle zählt, wie oft Versuch 5 nach der Auslassung die kleinere gekoppelte Fehlersumme hat.

| Zusammengefasste Zellen | Je 1 von 40 Blöcken weglassen | Je 4 benachbarte Blöcke weglassen | Je ein Viertel weglassen |
|---|---:|---:|---:|
| Übergang insgesamt | 40/40 | 10/10 | 4/4 |
| Übergang, Abstand 18 | 40/40 | 10/10 | 4/4 |
| Übergang, Abstand 24 | 14/40 | 5/10 | 3/4 |
| Übergang, Abstand 30 | 40/40 | 10/10 | 4/4 |
| Klasse −1,60, alle drei Abstände zusammen | 0/40 | 0/10 | 0/4 |
| Klasse −2,10, alle drei Abstände zusammen | 5/40 | 4/10 | 2/4 |

Bei −1,60 bleibt der über die drei Abstände summierte Fehler von Versuch 4 in allen vier Viertelauslassungen kleiner (Δ von −20,63 bis −0,74). Bei −2,10 und bei Abstand 24 über den Übergang wechselt der Gewinner. Die Auslassungen überlappen und zeigen räumliche Empfindlichkeit. Eine Wiederholung an neuen Daten steht außerhalb dieser Auswertung. [Minima, Maxima und Vorzeichen für jede Zelle und Summe](auslassungen.csv)

## Reproduktion

Vom Repository-Stamm mit Python 3 und NumPy ausführen. Die erste Rechnung nutzt die Projektfunktion `Abschnitt.seite` und erzeugt die lesbare Detailtabelle sowie die drei CSV-Dateien. Die zweite liest die archivierten Viertelklassen direkt ein, rechnet mit 50 Dezimalstellen und gibt die sechs Vergleichsgrößen je Zelle auf der Standardausgabe aus.

```bash
pfad=pruefung/2026-12-23/folgeprobe_modellvergleich
python3 "$pfad/vergleich.py" --repo . --ausgabe /tmp/folgeprobe-vergleich
python3 "$pfad/gegenrechnung.py" . /tmp/folgeprobe-vergleich/vergleich.csv > /tmp/folgeprobe-gegenrechnung.csv
```

Beide Rechnungen reproduzieren die archivierten Messwerte, Blockfehler und die Vergleichssummen im Übergang. Der direkte Abgleich umfasst sechs Werte in jeder der 30 Zellen (beide Modellfehler und deren Differenz, jeweils diagonal und gekoppelt). Die beiden Wege stimmen in allen 180 Vergleichswerten bis auf weniger als 10⁻¹⁰ Punkte überein. Für die Blockauslassungen wurde das Hauptskript erneut ausgeführt. Eine neue Primzahlzählung war für diese Auswertung entbehrlich. [Hauptrechnung](vergleich.py) · [Unabhängige Dezimalrechnung](gegenrechnung.py)
