# Abstand 12 · Wie entsteht die Spitze bei −1,60 aus den Zellgewichten?

**Explorative Auswertung für 1–2 Milliarden, 23. Dezember 2026.** Auf der größeren Endpunktseite wird aus einer lokalen Senke eine Spitze, sobald man auf Restklassen einschränkt, in denen der Partner im Abstand 12 eine Primzahl sein kann. Auf der kleineren Seite ist die Spitze bereits unter allen Einzelprimzahlen vorhanden. Dieselbe Auswahlregel schwächt sie dort ab. Die darüber hinaus beobachteten Unterschiede der Paarhäufigkeiten verändern die Wölbung auf jeder Seite um rund zwei Tausendstel.

## Wie viel die Gewichtung verändert

Für jede Seite bezeichnet **Wölbung** den Rest der Mitte bei −1,60 abzüglich des Mittels der Reste bei −2,10 und −1,10. Die Modellvorhersage M bleibt in allen Spalten dieselbe. Die drei Beiträge jeder Zeile addieren sich vor Rundung zur beobachteten Wölbung.

| Endpunkt | Ausgangswert bei Gewichtung nach allen Einzelprimzahlen, nach Modellabzug | Änderung durch zulässige Partnerreste modulo 35 | Weitere Änderung durch beobachtete Paarhäufigkeiten | Beobachtete Wölbung von S−M |
|---|---:|---:|---:|---:|
| Größer | −0,03159 | **+0,12791** | +0,00208 | **+0,09840** |
| Kleiner | +0,09210 | **−0,04311** | +0,00156 | **+0,05054** |
| Seitenmittel | +0,03025 | +0,04240 | +0,00182 | +0,07447 |

Der gesamte Wechsel von der Einzelprimzahlverteilung zur Paarverteilung verändert die Wölbung also um **+0,13000** auf der größeren und **−0,04155** auf der kleineren Seite. Der erste Zahlenwert in der Tabelle enthält das Modell. Die unbereinigten Einzelprimzahl-Wölbungen betragen −0,08149 und +0,07772, die entsprechenden Modellwölbungen −0,04990 und −0,01437. Die Zuordnung gilt relativ zur angegebenen Vergleichsverteilung. Ein eindeutiger kausaler Prozentsatz für Muster und Häufigkeiten folgt daraus nicht. [Ursprüngliche Profilwerte, Modell und Reste](profile.csv) · [Additive Zerlegung beider Flanken und der Wölbung](kontraste.csv)

![Restprofile links, mittig und rechts der Zielklasse für beide Endpunkte. Am größeren Endpunkt wird die mittlere Klasse durch die Auswahl der Partnerreste vom lokalen Minimum zum Maximum. Am kleineren bleibt das Maximum bestehen.](profile.png)

### Hat die Mitte wirklich beide Nachbarn übertroffen?

Die Tabelle verwendet die Reihenfolge **Mitte minus links / Mitte minus rechts**. Zwei positive Werte bedeuten ein striktes lokales Maximum.

| Endpunkt | Alle Einzelprimzahlen | Einzelprimzahlen mit zulässigem Partnerrest | Beobachtete Paarhäufigkeiten |
|---|---:|---:|---:|
| Größer | −0,00426 / −0,05892 | +0,08877 / +0,10387 | +0,09005 / +0,10676 |
| Kleiner | +0,08936 / +0,09483 | +0,07505 / +0,02292 | +0,07619 / +0,02490 |

Auch die **Höhe der mittleren Klasse** lässt sich von ihrer Wölbung unterscheiden. Am größeren Endpunkt setzt sich die Höhe +0,10205 aus −0,03271 bei allen Einzelprimzahlen, +0,13378 durch die Partnerreste und +0,00098 durch die weiteren Häufigkeitsunterschiede zusammen. Am kleineren Endpunkt ergeben +0,07214, −0,00793 und +0,00080 zusammen +0,06501. [Werte je Klasse](profile.csv)

## Welche Information für die Spitze genügt

Eine Zelle umfasst einen von 40 Zahlenblöcken und einen Rest modulo 35. Für jede der drei Klassen bleibt das mittlere Mustergewicht in jeder Zelle fest. Nur der Anteil, mit dem die Zelle in den Vergleich eingeht, wechselt.

1. **Alle Einzelprimzahlen.** Jede Zelle erhält ihren Anteil an allen Einzelprimzahlen der betreffenden Seite. Auch Einzelprimzahlen, deren Partner durch 5 oder 7 teilbar wäre, fließen ein.
2. **Zulässige Partnerreste.** Unter den 24 primzahlfähigen Resten können je Seite 15 einen Primzahlpartner haben. Für den größeren Endpunkt mit Rest r muss r−12, für den kleineren r+12 zu 35 teilerfremd sein. Gewichtet wird weiter nach der Zahl der Einzelprimzahlen, jetzt innerhalb dieser 15 Reste. Dazu braucht es keine beobachteten Paarzahlen. Die Regel prüft ausschließlich die lokalen Ausschlüsse durch 5 und 7.
3. **Beobachtete Paarhäufigkeiten.** Jede Zelle erhält ihren Anteil an den 5.927.939 archivierten Paaren. Damit entsteht der veröffentlichte Vergleich S. In der zusätzlichen Änderung der Wölbung lassen sich zuerst die unterschiedlichen Paaranteile der 40 Blöcke und danach die Verteilung der Paare auf die zulässigen Reste innerhalb der Blöcke einsetzen. Am größeren Endpunkt tragen diese Schritte +0,00196 und +0,00012 bei, am kleineren +0,00137 und +0,00020. Diese feinere Aufteilung gilt für die genannte Reihenfolge.

Innerhalb jeder Vergleichsverteilung sind die Häufigkeitsanteile der Zellen für alle drei Klassen identisch, ihre mittleren Musterwerte unterscheiden sich von Klasse zu Klasse. Eine Umgewichtung kann die Spitze daher nur verändern, wenn die stärker und die schwächer gewichteten Zellen im Musterprofil verschieden verlaufen. Das erklärt auch die entgegengesetzten Vorzeichen: Die Auswahl der 15 Reste gewichtet am größeren Endpunkt eine stärker gewölbte Mischung und am kleineren eine schwächer gewölbte. Die absoluten Musterkerne sowie die Zahlenpopulation stammen aus diesem Abschnitt. [Alle 2.800 Zellen mit Häufigkeiten und drei Gewichtssummen](zellen.csv)

## Gegenprüfungen und räumliche Empfindlichkeit

Die Flankengewichte stammen aus der [Kreuzrechnung](../../../projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/S_kreuz_zellen.csv) und der [Flankenrechnung](../S_flanke_zellen.csv). Für die Mitte wurden die [archivierten Einzelprimzahlsummen](../../../projektionsrest_quadratfamilien/tabellen/einzelprimzahlen35.csv) und für den größeren Endpunkt die zwölf Zahlen an jeder der 41 Blockgrenzen verwendet. Die beiden Endpunktintervalle enthalten 47.374.752 bzw. 47.374.753 Einzelprimzahlen. Nach Einschränkung auf die zulässigen Reste bleiben 29.608.947 bzw. 29.609.669.

Die vier Viertelauslassungen ergeben für die Änderung durch die Partnerreste **+0,10373 bis +0,15251** am größeren und **−0,07222 bis −0,00325** am kleineren Endpunkt. Die zusätzliche Änderung durch die tatsächlichen Häufigkeiten bleibt in allen vier Fällen positiv und unter +0,0025. Für die eingeschränkte Einzelprimzahlverteilung und für die Paarverteilung bleibt das gleichzeitige Maximum beider Endpunkte in 40 von 40 Einzelblock-, 9 von 10 Vierergruppen- und 2 von 4 Viertelauslassungen erhalten. Je Auslassung entfallen dieselben Blöcke beider Seiten in allen Klassen, anschließend werden die verbleibenden Populationen neu normiert. Diese räumlichen Diagnosen haben kein kalibriertes Konfidenzniveau. [Blockdiagnosen und alle vier Viertelwerte](blockdiagnosen.csv) · [Maximum je Gewichtung](maxima_auslassungen.csv)

Eine zweite Rechnung prüft die beiden Partnerrest-Mengen durch Verschieben der Restklassen um 12, rekonstruiert die archivierten Häufigkeiten und berechnet die Mustergewichte der Randprimzahlen direkt. Die 8.400 Zellgewichtssummen stimmen bis auf 2,16·10⁻¹⁶ überein. Alle 54 Komponenten der neun Kontrastzeilen wurden mit 45-stelliger Dezimalarithmetik abgeglichen. Die größte absolute Differenz liegt unter 1,04·10⁻¹⁵. [Numerische Gegenprüfung](zellgegenprobe.csv) · [Vergleich mit der vorherigen Flankendiagnose](../dreierprofile.csv)

## Rechenregel und Reproduktion

Für Zellanteile q, Einzelprimzahlanzahlen n und Gewichtssummen w ist der Vergleichswert einer Klasse j

$$
T_j(q)=\sqrt{10^9\sqrt{2}}\sum_{c:\,n_c>0}q_c\,\frac{w_{cj}}{n_c}.
$$

Für die drei Hauptvergleiche ist q proportional zu n, zu n auf den zulässigen Resten oder zur Paarzahl k. Jede Verteilung summiert sich je Seite zu eins. Wendet man den linearen Formkontrast C auf T(q)−M an, ergibt der Wechsel zwischen zwei Verteilungen unmittelbar den in der Tabelle ausgewiesenen Beitrag. Alle Rechnungen verwenden die archivierten Vorhersagen des [Ausgangsstands 4faf478](https://github.com/Waschtl904/primzahlen-pinnwand/tree/4faf478e08fe797c850ce6eefff5ada0fa58d13d).

Vom Wurzelverzeichnis dieses PR-Checkouts aus mit Python ab 3.10, NumPy und für die Grafik Matplotlib:

```sh
d=pruefung/2026-12-23/profildiagnose/flanken_h12/zellgewichtung
out=$(mktemp -d)
python -B "$d/zellzerlegung.py" . "$out"
python -B "$d/auslassungen.py" . "$out/zellen.csv" "$out"
python -B "$d/zellgegenprobe.py" . "$out" > "$out/zellgegenprobe.csv"
python -B "$d/profilbild.py" "$out/profile.csv" "$out/profile.png"
for f in zellen profile kontraste blockdiagnosen maxima_auslassungen zellgegenprobe
do
  cmp "$d/$f.csv" "$out/$f.csv"
done
```
