# Woher kommt der Vorsprung von Versuch 4 bei −1,60?

**Bei den Abständen 18, 24 und 30 gibt es einen gemeinsamen räumlichen Schwerpunkt. Die entscheidende Endpunktseite wechselt.** Unter den zehn disjunkten Vierergruppen schwächt das Weglassen der Blöcke 13–16 den Vorsprung von Versuch 4 bei jedem Abstand am stärksten. Diese Gruppe umfasst die kleineren Primzahlen zwischen 1,30 und 1,40 Milliarden. Bei Abstand 18 kippt dadurch der Gewinner. Bei 24 und 30 bleibt Versuch 4 vorn. Über den ganzen Abschnitt trägt bei 18 und 30 hauptsächlich der größere Endpunkt zum Vorsprung bei, bei 24 der kleinere.

Explorative Nachrechnung an den 40 archivierten Blöcken der Folgeprobe (10⁹, 2·10⁹] für die einzelne Klasse log₁₀ y = −1,60. In diesem Bericht ist **D = Q₅ − Q₄** der Vorsprung von Versuch 4 in Punkten des gekoppelten quadratischen Fehlers. Positive Werte begünstigen Versuch 4. Die vorige Tabelle verwendete das umgekehrte Vorzeichen. [Früherer Modellvergleich](../../2026-12-23/folgeprobe_modellvergleich/README.md) · [Alle 40 Blöcke nebeneinander nach Abstand](blocktabelle.md)

## Welche Seite trägt den Vorsprung?

| Abstand | Fehler Q₄ | Fehler Q₅ | Vorsprung V4 | Beitrag größerer Endpunkt | Beitrag kleinerer Endpunkt |
|---:|---:|---:|---:|---:|---:|
| 18 | 0,329 | 2,139 | +1,809 | +1,568 | +0,241 |
| 24 | 1,214 | 4,094 | +2,880 | +0,801 | +2,079 |
| 30 | 11,104 | 18,357 | +7,253 | +9,813 | −2,560 |

Versuch 4 sagt in allen sechs Fällen einen höheren Messwert voraus als Versuch 5. Die Lage der Messwerte erklärt die unterschiedlichen Ergebnisse.

- **Abstand 18.** Am größeren Endpunkt trifft Versuch 4 den Messwert 0,38702 fast genau (V4 0,38653, V5 0,30436). Am kleineren Endpunkt liegt Versuch 4 ebenfalls näher, dort ist der Unterschied geringer.
- **Abstand 24.** An beiden Endpunkten liegt die Messung über beiden Modellwerten. Am kleineren Endpunkt liegt Versuch 4 mit 0,29987 deutlich näher an der Messung 0,33873 als Versuch 5 mit 0,26683. Hier entsteht der größere Anteil des Vorteils.
- **Abstand 30.** Der größere Endpunkt liegt mit 0,42009 über beiden Vorhersagen (V4 0,33040, V5 0,28170). Am kleineren Endpunkt trifft Versuch 5 den Wert 0,27278 bis auf 0,00090. Diese Seite vermindert den Vorsprung von Versuch 4.

Beide Seiten teilen sich dieselben Primzahlpaare. Für die Tabelle haben wir den Kreuzterm der gekoppelten Rechnung hälftig auf die Seiten verteilt. Eine zweite symmetrische Zuordnung mittelt den zusätzlichen Beitrag jeder Seite, wenn man sie zuerst beziehungsweise zuletzt in die Rechnung aufnimmt. Sie ergibt für größer/kleiner bei 18 die Werte +1,544/+0,266, bei 24 +0,804/+2,076 und bei 30 +9,495/−2,242. Die dominante Seite und das Vorzeichen stimmen in beiden Zuordnungen überein. [Messwerte, Modellwerte und beide Seitenzuordnungen](seitenbeitraege.csv)

## Welche räumlichen Blöcke tragen gemeinsam bei?

Jeder Block umfasst 25 Millionen aufeinanderfolgende Zahlen. Die kleinere Primzahl des Paares bestimmt den Block für beide Endpunkte. Die Grafik zeigt den additiven Beitrag zum Vorsprung auf derselben Farbskala für alle drei Abstände. Der Rahmen markiert die nach Sichtung aufgefallenen Blöcke 11–18.

![Blockbeiträge für die Abstände 18, 24 und 30. In den eingerahmten Blöcken 11 bis 18 sind alle drei Beiträge positiv.](blockbild.png)

| Blöcke | Bereich der kleineren Primzahl in Mrd. | Beitrag bei 18 | Beitrag bei 24 | Beitrag bei 30 |
|---:|:---|---:|---:|---:|
| 1–10 | (1,00; 1,25] | −0,079 | +1,792 | +2,887 |
| **11–20** | **(1,25; 1,50]** | **+4,763** | **+1,697** | **+4,953** |
| 21–30 | (1,50; 1,75] | −0,280 | +0,059 | +0,609 |
| 31–40 | (1,75; 2,00] | −2,595 | −0,668 | −1,196 |

Bei 18 und 30 ist der Beitrag des zweiten Viertels am größten. Bei 24 ist das erste Viertel etwas stärker. Im letzten Viertel sprechen die Beiträge bei allen drei Abständen für Versuch 5. Über die 40 Einzelblöcke sind 13 Beiträge bei allen drei Abständen positiv und sechs bei allen negativ. Kein Block gehört bei allen drei Abständen zu den fünf stärksten positiven Beiträgen. Den höchsten additiven Beitrag liefern die Blöcke **32, 15 und 5** für 18, 24 und 30. Die Rangkorrelationen über alle Blöcke betragen 0,047 für 18/24, 0,327 für 18/30 und 0,471 für 24/30. [Viertel und Seiten](viertelbeitraege.csv) · [Vergleich der Blockrangfolgen](blockueberlappung.csv)

Am Stück sind die **Blöcke 11–18** (1,25 bis 1,45 Mrd.] in der Hauptzerlegung durchgehend positiv. Die Stärke dieser Aussage hängt an einer nachvollziehbaren Zuordnungsentscheidung. Verteilt man den beobachteten k-Term von Versuch 4 anhand seiner gespeicherten Blockzählungen, kippt bei Abstand 24 der kleine Beitrag von Block 17 von +0,007 auf −0,020. Die Blöcke 11–16 bleiben bei allen positiv. Die fünf stärksten Blöcke je Abstand sowie die Vorzeichen aller zwölf Viertelbeiträge bleiben gleich. [Alle Blockwerte einschließlich der alternativen Verteilung](blockbeitraege.csv)

## Was passiert, wenn man die Blöcke tatsächlich weglässt?

Hier wird die gesamte Rechnung nach der Auslassung neu durchgeführt. Die Auswahl der räumlichen Blöcke ist für alle Abstände und beide Seiten identisch. Die Werte sind jeweils der **verbleibende V4-Vorsprung**. Die Summenspalte addiert die drei gekoppelten Vergleiche.

| Ausgelassene Blöcke | Abstand 18 | Abstand 24 | Abstand 30 | Summe |
|:---|---:|---:|---:|---:|
| Keine | +1,809 | +2,880 | +7,253 | +11,942 |
| 13–16 (eine der zehn Vierergruppen) | −0,130 | +1,723 | +4,616 | +6,208 |
| 11–20 (zweites Viertel) | −2,882 | +1,286 | +2,331 | +0,736 |
| 11–18 (nach Sichtung ausgewählt) | −2,630 | +0,942 | +1,703 | +0,015 |

Das Weglassen eines einzelnen Blocks lässt bei jedem Abstand Versuch 4 vorn. Den stärksten Rückgang bewirken einzeln die Blöcke 32, 15 und 15 für 18, 24 und 30. Bei den Vierergruppen steht 13–16 an allen drei Abständen an erster Stelle. Bei Abstand 30 folgt die Gruppe 5–8 knapp dahinter. Innerhalb der gemeinsamen Gruppe 13–16 trägt bei 18 und 24 vor allem der kleinere Endpunkt zum additiven Beitrag bei, bei 30 der größere.

Nach Weglassen der acht gemeinsam positiven Blöcke 11–18 heben sich die drei verbleibenden Vorsprünge in der Summe fast auf. Das erklärt den Wert +0,015. Die drei Einzelvergleiche haben weiterhin unterschiedliche Gewinner. Die Auswahl des Achtblockfensters erfolgte anhand genau dieser Daten. Die überlappenden Auslassungen prüfen die räumliche Empfindlichkeit des Befunds. Eine allgemeine Ursache für weitere Zahlenabschnitte lässt sich daraus nicht ableiten. [Alle 40 Einzel-, zehn Gruppen-, vier Viertel- und die gezielte Auslassung](auslassungen.csv)

## Wie die Beiträge berechnet wurden

Für jeden Abstand sei $b_i$ der zweikomponentige Messbeitrag aus Block $i$, $w_i=N_i/N$ sein Paaranteil und $b=\sum_i b_i$. Die gemeinsame Fehlermatrix entspricht der vorigen Auswertung. Für die beiden Modelle gelten dieselben reinen Blockfehler,

$$
\Sigma=\frac{40}{39}\sum_i (b_i-w_i b)(b_i-w_i b)^\mathsf{T},\qquad
Q_m=(b-M_m)^\mathsf{T}\Sigma^{-1}(b-M_m).
$$

$M_5$ ist die eingefrorene Vorhersage. $M_4$ verwendet die archivierten Klassenkoeffizienten und das beobachtete seitenspezifische $k$. Mit $c=(M_4+M_5)/2$ lässt sich die Differenz der beiden quadratischen Fehler exakt als Summe der Blockbeiträge schreiben,

$$
D_i=2(b_i-w_i c)^\mathsf{T}\Sigma^{-1}(M_4-M_5),\qquad \sum_i D_i=Q_5-Q_4.
$$

Die Hauptzerlegung verteilt also die beiden globalen Modellwerte gemäß Paaranteil auf die Blöcke. Der einzelne Beitrag ist eine Zuordnung zum Vergleich im ganzen Abschnitt. Er misst, auf welcher Seite der Modellmitte der Block in der gemeinsamen Fehlermetrik liegt. In der Kontrollvariante wird für den blockweisen V4-Modellbeitrag $w_i\,\mathrm{Rand} - \mathrm{Anteil}\,\Delta K_i/(2E)$ eingesetzt. Die Modellrichtung im vollen Abschnitt bleibt dabei fest. Für eine Auslassung berechnen wir dagegen die Paaranteile, Normierung, Messwerte, beobachteten k-Werte und die Fehlermatrix neu. Bei $m$ verbleibenden Blöcken lautet der Kovarianzfaktor $m/(m-1)$. Deshalb kann ein großer additiver Beitrag anders rangieren als die Änderung nach Weglassen desselben Blocks. [Archivierte Zähldatei](../../../ausgabe/versuch5/test_1e9.npz) · [Originale Blockzuordnung](../../../versuch5_zaehlen.py) · [Eingefrorene Modellwerte](../../../ausgabe/versuch5/vorhersage.json)

## Reproduktion

Vom Repository-Stamm mit Python 3 und NumPy ausführen. Für die Grafik wird zusätzlich Matplotlib benötigt. Die Dezimalrechnung liest die Viertelklassen direkt aus der archivierten Datei, verwendet 50 Dezimalstellen und prüft die Hauptrechnung für alle 120 Blockeinträge und sechs Seitenzeilen. Die gekoppelten Auslassungen lesen die Blockdaten ebenfalls direkt ein. Die Vollwerte und alle zwölf früher veröffentlichten Zusammenfassungen der regulären Auslassungen (drei Abstände sowie deren Summe auf drei Blockskalen) stimmen auf 10⁻¹⁰ Punkte mit der vorigen Auswertung überein.

```bash
pfad=pruefung/2026-12-24/folgeprobe_bloecke_m160
ziel=/tmp/folgeprobe-bloecke-m160
python3 "$pfad/blockbeitraege.py" --repo . --ausgabe "$ziel"
python3 "$pfad/auslassen.py" --repo . --ausgabe "$ziel"
python3 "$pfad/dezimalcheck.py" . "$ziel/kontrolle" --abgleich "$ziel"
python3 "$pfad/blockbild.py" "$ziel" --grafik
```

[Hauptrechnung](blockbeitraege.py) · [Auslassungsrechnung](auslassen.py) · [Unabhängige Dezimalprüfung](dezimalcheck.py) · [Lesetabelle und Grafik](blockbild.py)
