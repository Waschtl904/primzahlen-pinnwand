# Versuch 5 · Hat das Profil bei −1,60 eine Spitze?

**Fortsetzung für Abstand 12.** Die beiden seinerzeit fehlenden Flanken sind inzwischen berechnet. [Vollständige S−M-Profile, Seitenvergleiche und Zerlegung des Paarrests](flanken_h12/README.md). Der folgende Bericht dokumentiert den Datenstand vor dieser Ergänzung.

**Explorative Auswertung vom 23. Dezember 2026.** Zwischen einer und zwei Milliarden liegt die Paarmessung bei −1,60 für die Abstände 12 und 48 auf beiden Endpunktseiten über ihren beiden Nachbarklassen, jeweils nach Abzug des Modells. Ob auch der standardisierte Einzelprimzahlvergleich dort eine Spitze hat, bleibt offen. Die beiden bekannten Flanken dieses Vergleichs gehören zu verschiedenen Zahlenabschnitten.

## Wo der standardisierte Vergleich über dem Modell liegt

`P` ist das normierte Profil der tatsächlichen Primzahlpaare. Für `S` werden die durchschnittlichen Mustergewichte der Einzelprimzahlen je Block und Restklasse modulo 35 nach den beobachteten Paarhäufigkeiten gewichtet. `M` ist die gespeicherte Vorhersage für Abschnitt, Kern und Seite. Die Tabelle zeigt das arithmetische Mittel der beiden Seiten für **S−M bei Abstand 12**. Jede Zeile umfasst die kleineren Paarendpunkte im Intervall (L, 2L].

| Untergrenze L | −2,10 | −1,60 | −1,10 |
|---:|---:|---:|---:|
| 100.000.000 | fehlt | +0,01152 | fehlt |
| 316.227.760 | fehlt | +0,00379 | fehlt |
| 1.000.000.000 | +0,00041 | **+0,08353** | fehlt |
| 3.162.277.640 | fehlt | **+0,05042** | −0,00855 |
| 10.000.000.000 | fehlt | fehlt | fehlt |

Im Abschnitt ab einer Milliarde beträgt der Anstieg vom linken Nachbarn zur Mitte **+0,08312**. Er ist auf beiden Seiten sichtbar (+0,09005 am größeren und +0,07619 am kleineren Endpunkt). Im Abschnitt ab 3,16 Milliarden liegt die Mitte **+0,05897** über dem rechten Nachbarn. Hier trägt die größere Seite deutlich mehr bei (+0,10143 gegenüber +0,01651). Die gekoppelten Blockdiagnosen bei zehn Gruppen betragen 0,05146 und 0,07029. Im höheren Abschnitt dreht sich das Vorzeichen des Seitenmittel-Kontrasts bei einer von vier Viertelauslassungen. [Gespeicherte Kontraste](../projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/vierfelder_kontraste.csv) · [Viertelauslassungen](../projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/gruppenauslassung.csv)

In jedem dieser Vergleiche wechseln die relative Klasse und der absolute Kern gemeinsam. Der Kern mit 92.358 Mustern liegt im ersten Abschnitt bei −1,60 und im höheren bei −1,10. Der mit 114.893 Mustern liegt im ersten bei −2,10 und im höheren bei −1,60. Eine durchgehende Linie durch diese vier Werte würde den Wechsel der Primzahlpopulation verdecken. Aus den gespeicherten S-Werten lässt sich in keinem einzelnen Abschnitt bestimmen, ob die Mitte höher ist als **beide** Nachbarn. Die Umkehr der Kernwirkung um +0,14208 bleibt mit einem abschnittsabhängigen Verlauf und mit einem Einfluss der relativen Klassenlage vereinbar. [Vierfelderdiagnose](../projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/README.md)

![Abstand 12. Links S−M mit den fehlenden Klassen in Grau, rechts P−M. Fünf Abschnittszeilen zeigen beide Endpunkte und ihr Mittel.](vergleich_h12.png)

## Was die Paarmessungen über die lokale Form zeigen

Für **P−M** sind die Mitte und beide Nachbarn bei beiden Abständen in allen fünf Abschnitten vorhanden. In der Tabelle stehen die drei Restwerte für Abstand 12. Die letzte Spalte zeigt zum Vergleich die Lage der Mitte bei Abstand 48. Ein Maximum bedeutet hier, dass der beobachtete Mittelwert bei −1,60 beide unmittelbar benachbarten Klassen übersteigt.

| Untergrenze L | h = 12 bei −2,10 | bei −1,60 | bei −1,10 | Lage der Mitte, h = 12 | Lage der Mitte, h = 48 |
|---:|---:|---:|---:|---|---|
| 100.000.000 | −0,08010 | −0,02236 | +0,06399 | zwischen den Nachbarn | Minimum |
| 316.227.760 | −0,02265 | −0,03703 | +0,01999 | Minimum | zwischen den Nachbarn |
| 1.000.000.000 | +0,02883 | **+0,05357** | +0,01004 | Maximum | Maximum |
| 3.162.277.640 | +0,02737 | +0,01181 | −0,07640 | zwischen den Nachbarn | Maximum, links nur +0,00071 Vorsprung |
| 10.000.000.000 | −0,02394 | +0,00107 | −0,00774 | Maximum | Maximum |

Bei einer Milliarde ist die Wölbung im Paarprofil für Abstand 48 stärker ausgeprägt. Sein Seitenmittel verläuft von +0,02648 über **+0,10464** auf −0,06160. Der Überschuss der Mitte über das Mittel der beiden Nachbarn beträgt +0,12221 gegenüber +0,03413 für Abstand 12. Die 40-Block-Diagnosen dieser beiden Wölbungen betragen 0,06630 und 0,05938. Das sind getrennte Größen je Abstand. Für den Unterschied zwischen den Wölbungen wurde kein eigener Test festgelegt. [Formkontraste samt Einzelseiten](formkontraste.csv)

Der Überschuss gehört damit im Zielabschnitt zu einem sichtbaren lokalen Verlauf der Paarwerte. In anderen Abschnitten steigt das h12-Profil durch die Zielklasse hindurch, fällt durch sie hindurch oder hat dort ein Minimum. Die Daten stützen keine überall wiederkehrende Spitze. Abschnittsschwankungen und eine von der Profilposition abhängige Modellabweichung bleiben mögliche Erklärungen. Der zuvor festgelegte Test 12 gegen 48 im Intervall von 10 bis 20 Milliarden ergab bei der Grenze ±0,05 **unentschieden**. [Testplan](../abstandstest_12_48/TESTPLAN.md) · [Testergebnis](../abstandstest_12_48/README.md)

## Grafiken, Daten und Nachrechnung

Die Grafiken verwenden die numerische Klassenmitte `log10(L·√2) − (logd_von + logd_bis)/2`. Beispielsweise steht die Beschriftung −1,60 bei einer Milliarde für −1,599485. Die obere Achse gibt das absolute Führerband in log₁₀ d an. Die CSV nennt zusätzlich die Zahl seiner Muster. Die Linien in den Paarprofilen verbinden unmittelbar benachbarte Messpunkte.

- [Paarprofil für Abstand 12](paarprofil_h12.png) · [Paarprofil für Abstand 48](paarprofil_h48.png) · [Alle drei Grafiken als PDF](profilgrafiken.pdf)
- [Profiltabelle](profile.csv) mit 86 Kombinationen aus Abschnitt, Abstand und Klasse. Jede Kombination hat drei Zeilen für größeren Endpunkt, kleineren Endpunkt und Seitenmittel. Alle 258 Zeilen enthalten P und M. Genau sechs Kombinationen haben S-Werte, alle bei Abstand 12. Fehlende Werte sind leere CSV-Felder. Die zehn Klassen je Abstand in den vier älteren Abschnitten haben gespeicherte Modellwerte. Die 17 weiteren gemessenen Halbdekaden dieser Archive haben in den herangezogenen Theorie-JSONs keine zugehörige Vorhersage. Im Abschnitt ab zehn Milliarden sind drei Klassen dokumentiert.
- [Lokale Formkontraste](formkontraste.csv) für die Mitte und ihre beiden unmittelbaren Nachbarn. `formkontrast_C` ist der Rest der Mitte abzüglich der durch beide Nachbarn bestimmten linearen Vergleichshöhe. Bei gleichen Abständen ist das die Mitte minus das arithmetische Nachbarmittel. Die Lage der Mitte wird zusätzlich aus beiden einzelnen Vergleichen bestimmt. Alle 30 P-Dreiergruppen sind vollständig. Für S bleiben alle 30 Formkontraste leer.
- [Tabellenerzeugung](profile.py) · [Formkontraste und Blockdiagnosen](formkontraste.py) · [Grafikskript](profile_zeichnen.py). Die Tabellen verknüpfen die [archivierten Erkundungsdaten](../../../ausgabe/versuch5), die [Partnerstandardisierung](../projektionsrest_quadratfamilien/kontrollabschnitte/partnerstandardisierung.csv), die [vier Kreuzfelder](../projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/vierfelder_werte.csv) und die [Paarblöcke des Abstandstests](../abstandstest_12_48/ergebnisse/paarbloecke.csv). Jede Profilzeile nennt ihre Quelldateien. [Eingabestand auf GitHub](https://github.com/Waschtl904/primzahlen-pinnwand/tree/bb5928dedd20d6b610f7f94a60a4c0f5437347d9)

Für die Blockdiagnosen entfallen pro Schritt derselbe räumliche Block (JK40) oder dieselben vier benachbarten Blöcke (JK10) in allen beteiligten Klassen und auf beiden Seiten. Die verbleibende Paarzahl bestimmt den neuen Nenner. Das Seitenmittel wird vor der Berechnung der Streuung gebildet. M bleibt die Vorhersage des ganzen Abschnitts. Die S-Diagnosen stammen aus den gespeicherten gemeinsamen Auslassungen. Diese Zahlen beschreiben die Empfindlichkeit gegenüber der Blockwahl und haben kein kalibriertes Konfidenzniveau.

Beide CSVs und die Grafiken lassen sich vom Wurzelverzeichnis dieses PR-Checkouts mit Python ab 3.10, NumPy und Matplotlib neu erzeugen. Die Befehle schreiben in einen temporären Ordner und gleichen die CSVs mit den veröffentlichten Dateien ab.

```sh
d=pruefung/2026-12-23/profildiagnose
out=$(mktemp -d)
python -B "$d/profile.py" . > "$out/profile.csv"
python -B "$d/formkontraste.py" . "$out/profile.csv" > "$out/formkontraste.csv"
python -B "$d/profile_zeichnen.py" "$out/profile.csv" "$out"
cmp "$d/profile.csv" "$out/profile.csv"
cmp "$d/formkontraste.csv" "$out/formkontraste.csv"
```
