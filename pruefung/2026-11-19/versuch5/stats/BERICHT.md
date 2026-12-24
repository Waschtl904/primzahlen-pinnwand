# Versuch 5: unabhängige Auswertung und Kovarianzdiagnostik

Geprüfter Stand: `2666c8afaa382ddcf1ce82d65b511cb6fece1f47`, 18.11.2026.
Prüfung aus `test_1e9.npz`, `vorhersage.json`, dem älteren `modell.json` und den gedruckten Kriterien. Kein Projektmodul wurde importiert; das Prüfskript liest und aggregiert die NPZ-Felder selbst. Es zählt keine Primzahlen neu und prüft nicht die Herleitung der Vorhersage.

## Numerischer Befund

**255 Vergleiche bestanden**, größte absolute Differenz 1,82·10⁻¹² (bei einer großen Vergleichsquadratsumme). Die eigenen Nachrechnungen bestätigen alle Einzelwerte und Blockfehler der zehn berichteten Klassen, die eingefrorenen Vorhersagewerte, die Kriterien A1–C2, die Fernfeldvarianten sowie die Vergleichsquadratsummen.

| Größe | unabhängig nachgerechnet |
|---|---:|
| A1 | 5,3593748250 |
| A2, Mittel ± Blockfehler | −0,0084764575 ± 0,0768821359 |
| B1 | 43,3286628226 |
| B2 | 5,5512977522 |
| B3 | 15,6211192768 |
| C1 | 9,7471173982 |
| C2 | 1,0195639831 ± 0,1028307740 |

Das Gesamturteil „vereinbar“ folgt aus den veröffentlichten Regeln. Die χ²-Quantile sind korrekt abgedruckt. Ihre Verwendung bleibt angesichts geschätzter Blockfehler und korrelierter Seiten/Klassen näherungsweise, wie in der Festlegung bereits eingeräumt.

## Faire Vergleichszahlen und die Toleranz 0,02

Die neue Rechnung benutzt für ihre Kriterien `sqrt(Blockfehler² + 0,02²)`. Die Vergleichsmodelle werden mit reinen Blockfehlern gerechnet. Für einen direkten Vergleich mit denselben Nennern sind deshalb folgende Zahlen anzugeben:

| Bereich | neue Rechnung, ohne Toleranz | Modell aus Versuch 4, ohne Toleranz |
|---|---:|---:|
| auffällige Klasse | 5,5989 | 49,8056 |
| ganzer Übergang | **51,9809** | **161,4953** |

Am Rand des Fernfelds (C1) beträgt die Quadratsumme der neuen Rechnung ohne Toleranz 10,0056. Die dokumentierten Vergleichswerte mit denselben reinen Blockfehlern sind 15,7 gegen −k_erwartet/2 und 14,4 gegen −k_tatsächlich/2. Für diesen Bereich ist der Vorteil deutlich kleiner als in A und B. Im tiefen Fernfeld (C2) werden keine 0,02 addiert: 1,01956 ± 0,10283 bei erwartetem k und 0,99282 ± 0,10041 bei tatsächlichem k; diese Daten trennen die beiden Lesarten nicht.

Die Aussage, dass die neue Rechnung hier wesentlich besser passt, bleibt bestehen. „43,3 gegen 161,5“ mischt jedoch unterschiedliche Fehlernenner und sollte im erläuternden Text durch „52,0 gegen 161,5 bei gleichen Blockfehlern“ ersetzt oder ausdrücklich aufgeschlüsselt werden.

Die 0,02 sind eine numerische Toleranz aus Keim- und Einstellungsvergleichen, keine nachgewiesene Standardabweichung und keine bewiesene Fehlerschranke. Ihre Behandlung durch quadratische Addition ist eine vorab festgelegte Auswertekonvention. Sie sollte als solche bezeichnet werden.

Auch bei vollständigem Weglassen dieser Toleranz bleiben A1=5,60, B1=51,98, B2=8,35 und C1=10,01 unter den jeweiligen Vereinbarkeitsschwellen; A2 bleibt nahe null. B3=21,04 liegt unter der einzigen in der Tabelle für B3 festgelegten Ablehnungsschwelle 26,12. Das Gesamturteil würde nach der dokumentierten Regel daher gleich bleiben. Dies ist eine nachträgliche Robustheitsprüfung, kein neuer vorab festgelegter Test.

Die Darstellung „+0,068 ± 0,028, also 2,0 Fehler“ enthält die Toleranz nur im letzten Quotienten: Mit reinen Blockfehlern beträgt die Abweichung etwa 2,4; nach Addition der 0,02 etwa 2,0. Entsprechend liegt der größte Einzelrest bei rund 4,17 reinen Blockfehlern statt rund 3,6 mit Toleranz. Die Unsicherheitsdefinition sollte in diesen Sätzen explizit werden.

Der größte Einzelrest ist **h=30, größere Zahl, log₁₀ y=−1,60**: vorhergesagt 0,2816969534, gemessen 0,4200873748, Blockfehler 0,0331967033. Daraus ergeben sich exakt 4,16880 reine Blockfehler bzw. 3,57082 nach quadratischer Addition von 0,02.

## Gezielte nachträgliche Kovarianzdiagnostik

Für die sechs Werte der auffälligen Klasse wurde die vollständige 6×6-Kovarianz aus den 40 Blockresiduen gebildet. Für die acht Klassenmittel wurde zusätzlich eine vollständige 8×8-Kovarianz berechnet. Ohne numerische Toleranz ergeben sich:

| Vektor | Mahalanobis-Quadrat | bedingte Hotelling-F-Diagnostik |
|---|---:|---:|
| sechs Seiten, auffällige Klasse | 9,9429 | F(6,34)=1,4447 |
| acht Klassenmittel | 11,9941 | F(8,32)=1,2302 |

Unter der zusätzlichen Annahme unabhängiger normalverteilter Blöcke entsprächen diese Werte p≈0,227 bzw. p≈0,314. **Dies sind keine kalibrierten p-Werte für die tatsächlichen Primzahldaten und kein Ersatz für die eingefrorenen Kriterien.** Sie zeigen in dieser begrenzten nachträglichen Diagnose keinen zusätzlichen Widerspruch. Der gemeinsame 48-dimensionale Kovarianzansatz wäre mit nur 40 zentrierten Blöcken singulär; eine nachträgliche beliebige Regularisierung wurde deshalb nicht vorgenommen.

Die Mittelwertauswertung A2/B2 berücksichtigt Abhängigkeiten zwischen den Seiten, aber nur für den jeweiligen Mittelwert. Sie ersetzt keinen Test aller Unterschiede zwischen Seiten; B2 berücksichtigt auch nicht die Kovarianz zwischen Klassen. Diese Grenzen sind im Vorabtext bereits erkennbar und sollten in Kurzfassungen nicht verschwinden.

Das Programm zentriert gemeinsame Blockmittel mit einem ungewichteten Mittel der Paaranteile. Das Mittel der einzeln zentrierten Seiten wäre genauer; die größte Änderung des Standardfehlers über die zehn Klassen ist hier nur 1,53·10⁻⁵ und ändert kein Urteil.

**Deterministischer Verlauf innerhalb des Intervalls:** Bei jedem einzelnen Messwert werden die Blockbeiträge um den Gesamtwert mal Paaranteil N_j/N zentriert. Das entfernt einen Verlauf proportional zur Paarzahl, aber keine weitere Veränderung des mittleren Charakterbeitrags pro Paar mit p. Gerade im Übergang hängt die theoretische kumulative Kurve von p/d ab; deshalb muss ihr Beitrag auf Teilintervalle nicht proportional zur jeweiligen Paarzahl sein. Die empirische Streuung kann somit neben zufallsartig gedeuteten Resten auch einen deterministischen Profilverlauf enthalten. Ein solcher Beitrag kann die ausgewiesenen Blockfehler vergrößern und wäre eine mögliche Erklärung niedriger Erkundungsquadratsummen. Sein tatsächlicher Anteil wurde hier nicht bestimmt; insbesondere folgt aus den niedrigen Quadratsummen allein keine bewiesene konservative Fehlerkalibrierung. Für eine gezielte spätere Kalibrierung wären die blockweisen Modellinkremente vorab festzulegen.

## Weitere Textpräzisierungen

- B3 hat in der Festlegungstabelle keinen eigenen „vereinbar“-Bereich, sondern nur eine Ablehnungsschwelle. Der Code führt zusätzlich 20,09 als Vereinbarkeitsschwelle ein. Das berührt das vorliegende Gesamturteil nicht, weil B3 dafür lediglich kein Ablehnungsgrund sein darf. Im Bericht wäre „B3 liefert keinen Ablehnungsgrund“ die genaue Lesart.
- Niedrige Quadratsummen in Erkundungsdaten belegen allein nicht, dass die Fehler zu groß seien: Die Modellform wurde anhand dieser Daten gewählt, und die Quadratsummen sind korreliert. „In der Erkundung beobachtete niedrige Quadratsummen“ ist die belastbare Beschreibung.
- Der Test enthält neue Abstände im bereits bekannten Primzahlbereich. Er ist eine Prüfung der Übertragbarkeit auf diese Abstände, keine vollständig unabhängige Stichprobe von Primzahlen. Dies wird in den Dokumenten bereits korrekt eingeräumt.

## Reproduktion

`python check_stats.py PFAD_ZUM_REPOSITORY`

Benötigt NumPy und SciPy. Die maschinenlesbaren Vergleiche, Residuen, Kovarianzen und Diagnosen stehen in `stats_check.json`. Die ursprünglichen Programme, Messdateien, Vorhersage und Kriterien bleiben unverändert.
