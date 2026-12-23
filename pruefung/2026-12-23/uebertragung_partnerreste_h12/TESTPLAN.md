# Ein Übertragbarkeitstest für die Wirkung der Partnerreste bei Abstand 12

**Festlegung vor der Auswertung, 23. Dezember 2026.** Der [Entdeckungsabschnitt](https://github.com/Waschtl904/primzahlen-pinnwand/blob/3f77150ffd9dc96b7c3896aae365d47321a85808/pruefung/2026-12-23/profildiagnose/flanken_h12/zellgewichtung/README.md) lieferte für den Wechsel von allen Einzelprimzahlen zu den Einzelprimzahlen mit zulässigem Partnerrest die Änderungen der Wölbung +0,12791 am größeren und −0,04311 am kleineren Endpunkt. Wir prüfen diese Richtung einmal bei gleicher relativer Profilposition in einer anderen Population. Beide Endpunktseiten sind primär. Das Seitenmittel ist kein Entscheidungskriterium.

## Population und Kern

Die [Abschnittsliste](../projektionsrest_quadratfamilien/tabellen/abschnittsachse.csv) der Zelluntersuchungen beginnt bei 100 Millionen. Gewählt ist die direkt darunterliegende Standard-Halbdekade, auf das 40-Block-Raster abgerundet. Damit gilt L = 31.622.760, 2L = 63.245.520, mit 40 Blöcken zu je 790.569 Zahlen. Das Intervall für den kleineren Endpunkt ist (L,2L]. Für den größeren Endpunkt wird jeder Block einschließlich beider Grenzen um +12 verschoben. Ältere kumulative Primzahl- und Paarzählungen überdecken Teile des Zahlengebiets. Im Ausgangsstand wurde für dieses Abschnitts- und Klassenraster keine frühere Auswertung des h12-Maskeneffekts gefunden. Die Kennzahlen der neuen Population werden erst nach Rücklesung dieses Plan-Commits auf GitHub ermittelt.

| Klasse | Relatives Etikett log₁₀ y | Absolutes Halbdekadenband log₁₀ d | Muster |
|---|---:|---|---:|
| links | −2,10 | [9,5; 10) | 55.433 |
| Mitte | −1,60 | [9; 9,5) | 41.532 |
| rechts | −1,10 | [8,5; 9) | 30.717 |

Die genauen relativen Mitten sind log₁₀(L√2) abzüglich der Mitte des absoluten Bandes. Übertragen wird die relative Lage, dadurch wechseln die absoluten Kerne gegenüber der Entdeckung. Die Bandgrenzen werden als ganzzahlige Grenzen für d² umgesetzt. Die Einzelprimzahlgewichte stammen unverändert aus `pilot_v5.score_tables` und `pilot_v5.encode` für h=12 und die jeweilige Seite. Die sechs [Modellwerte](modell.csv) für die sekundären Profile sind mit `versuch5_theorie.Klasse(..., keim=0).vorhersage` vor der Messung berechnet.

## Primäre Änderung und Entscheidung

Für jede Seite und Klasse j sei Aⱼ das mittlere Mustergewicht aller Einzelprimzahlen und Gⱼ das entsprechende Mittel der Einzelprimzahlen mit zulässigem Partnerrest. Beide Werte werden mit √(L√2) multipliziert. Für einen Endpunkt mit Rest r modulo 35 muss r selbst zu 35 teilerfremd sein. Zusätzlich muss das beim größeren Endpunkt für r−12 gelten, beim kleineren für r+12. Das ergibt je Seite 15 zulässige der 24 primzahlfähigen Reste. Die Normierung verwendet die jeweilige eigene Einzelprimzahlanzahl. Empirische Paarhäufigkeiten gehen in keine der beiden Verteilungen ein.

Für eine Kurve V ist C(V) = V(Mitte) − [V(links) + V(rechts)]/2. Die primäre Änderung ΔC = C(G−M) − C(A−M) = C(G−A) wird je Seite in denselben normierten Profileinheiten wie bei der Entdeckung ausgewertet. Das Modell M kürzt sich heraus. Erwartet wird ΔC > 0 am größeren und ΔC < 0 am kleineren Endpunkt. Für die Entscheidungsregel setzen wir D = ΔC am größeren, D = −ΔC am kleineren Endpunkt.

**Projektinterne Relevanzgrenze ε = 0,020 für D.** Das ist knapp die Hälfte des kleineren absoluten Entdeckungswerts 0,04311. Die Schwelle operationalisiert eine merkliche Wirkung für diesen Test. Es gibt keine theoretische oder extern kalibrierte Mindestgröße. Mit der Streuung des Entdeckungsabschnitts hätte die kleinere Seite allein die nachstehende Bandregel nicht erfüllt.

In jedem Schritt entfallen dieselben räumlichen Blöcke auf beiden Seiten, in allen drei Klassen und für beide Gewichtungen. A und G werden aus den verbleibenden Summen und Anzahlen neu normiert. JK40 lässt jeweils einen von 40 Blöcken aus, JK10 jeweils vier zusammenhängende Blöcke aus zehn gleich großen Gruppen. Die Jackknife-Diagnose verwendet √[(g−1)/g · Σ(D₋ᵢ−Mittel(D₋ᵢ))²]. Das Entscheidungsband ist D ± 2·max(JK40, JK10), ohne kalibriertes Konfidenzniveau.

- **Gestützt** gilt gemeinsam, wenn auf beiden Seiten die Untergrenze des orientierten Bandes strikt über 0,020 liegt.
- **Gegen die festgelegte Übertragungsstärke** gilt, wenn auf mindestens einer Seite die Obergrenze des orientierten Bandes strikt unter 0,020 liegt. Ein solcher Befund kann eine zu kleine Wirkung oder eine entgegengesetzte Richtung anzeigen.
- **Unentschieden** gilt in allen übrigen Fällen. Eine bloße Berührung der Grenze gibt auf der betreffenden Seite keine Entscheidung. Die beiden Punktschätzer und ihre tatsächlichen Vorzeichen werden unabhängig vom Urteil ausgewiesen.

## Sekundäre Größen und Gegenprüfungen

Berichtet werden je Seite die drei Reste von A−M und G−M sowie die zwei einzelnen Nachbardifferenzen. Ein striktes lokales Maximum verlangt zwei positive Unterschiede. Zusätzlich geben wir vier gekoppelte Viertelauslassungen für ΔC an. Keine dieser Größen verändert das primäre Urteil. Der ältere Abstandstest 12 gegen 48 ist ein eigener Test.

Der [Zähler](zaehlen.py), die [Entscheidungsrechnung](auswerten.py), die [Modellrechnung](modell.py) und die [Gegenprüfung](gegenpruefung.py) werden mit diesem Plan abgelegt. Die primäre Auswertung und die Dezimal-Gegenrechnung wurden vorab an den bekannten Zellwerten des Entdeckungsabschnitts geprüft. [Historische Kontrollwerte](altprobe.csv)

Nach Festlegung genügen die 2.800 neuen Zellzeilen zur Reproduktion der primären Ergebnisse und Auslassungen. Der Gegenprüfer aggregiert die Zellwerte separat mit Dezimalarithmetik und kontrolliert für Block 17 beide Endpunktseiten sowie alle drei Klassen mit einer anderen Gewichtsrechnung. Dieser eine Abschnitt wird unabhängig vom Urteil veröffentlicht. Ein Ergebnis löst keinen Ersatztest in einem zweiten Abschnitt aus.
