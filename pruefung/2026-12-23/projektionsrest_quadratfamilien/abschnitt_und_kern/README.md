# Abstand 12 · Zahlenabschnitt und Musterkern getrennt vergleichen

**Abgeschlossen:** Die [vier berechneten Felder, Kontraste und Kontrolltabellen](ergebnisse_kreuz/README.md) stehen im Ergebnisordner. Der folgende Text dokumentiert den vor der Rechnung festgehaltenen Datenbestand.

Exploratives Dateninventar und Vergleichsplan vom 23. Dezember 2026. Gegenstand ist der bereits bekannte Überschuss bei Abstand 12. Bei festem relativem Klassenetikett −1,60 wechselt mit dem Zahlenabschnitt die Menge der ausgewerteten Muster. Bei festem absolutem Führerband bleiben für jede Seite die Muster **und ihre Gewichte** gleich. Dann ändert sich mit dem Zahlenabschnitt die relative Lage der Klasse. Beide Vergleiche lassen sich schon jetzt für die Paarmessung auswerten. Für den nach Paarhäufigkeiten standardisierten Vergleich sind erst die bisherigen Diagonalzellen vollständig.

## Welche Größen im Bestand stehen

P bezeichnet das gemessene Paarprofil, M die zu diesem Abschnitt und Kern gehörige Modellvorhersage. S verwendet die mittleren Mustergewichte aller Einzelprimzahlen je Block und Rest modulo 35, gewichtet mit den beobachteten Paarhäufigkeiten derselben Zellen. Für die größere Seite liegen die Vergleichsintervalle um 12 höher als die Intervalle der kleineren Paarzahlen. Die [Definition mit Randbehandlung](../kontrollabschnitte/README.md) gilt auch hier.

Geprüft wurden alle Kombinationen der vier früheren Zahlenabschnitte mit den vier absoluten Halbdekaden von 9,5 bis 11,5 für log₁₀ d. Jede Kombination umfasst zwei Seiten.

| Größe | Direkt gespeicherte oder rekonstruierte Kombinationen im geprüften Stand |
|---|---|
| P und 40 Paarblockbeiträge | 16 von 16. Die Projektfunktion `Abschnitt.seite(12, seite)` liest `summe_ac`, `summe_a2` und die Paarzahlen aus den vier ursprünglichen NPZ-Dateien. Die Klasse wurde über ihre absoluten Führergrenzen gewählt. |
| M | 15 von 16 in den Theorie-JSON. Im kleinsten Abschnitt liegt das Band von 11 bis 11,5 außerhalb der zehn dort veröffentlichten Modellklassen. Alle 30 ebenfalls gespeicherten P-Seitenwerte stimmen mit den aus NPZ rekonstruierten Werten bis auf weniger als 10⁻¹¹ überein. |
| S | 4 von 16 aus der [bisherigen Standardisierung](../kontrollabschnitte/partnerstandardisierung.csv), jeweils die Kombination bei relativem Klassenetikett −1,60. Einzelprimzahl-Gewichtssummen für einen anderen Musterkern lassen sich aus einem fertigen Paarprofil oder den Häufigkeiten allein nicht zurückgewinnen. |

[Alle 32 Seitenzeilen des Inventars, einschließlich Messwert, Modell, S und tatsächlicher Klassenmitte](inventar.csv) · [Prüfer](inventar.py) · [Geprüfter GitHub-Stand](https://github.com/Waschtl904/primzahlen-pinnwand/tree/7554d9f7ed21cbe5dbf8d372c132860841c39bfa)

## Was aus den gespeicherten Paarwerten folgt

Der feste Zielkern enthält alle 92.358 verwendeten Muster mit $10^{10,5}\le d<10^{11}$. Die Tabelle mittelt die beiden Seiten. Die Vergleichszahlen für das relative Verfahren stammen aus dem jeweils passenden absoluten Band. Jeder Zahlenabschnitt reicht von L bis 2L.

| L | Klassenetikett beim festen Kern | P − M, fester Kern | P − M, relative Klasse −1,60 | S − M, relative Klasse −1,60 |
|---:|---:|---:|---:|---:|
| 100.000.000 | −2,60 | +0,01724 | −0,02236 | +0,01152 |
| 316.227.760 | −2,10 | −0,02265 | −0,03703 | +0,00379 |
| 1.000.000.000 | −1,60 | +0,05357 | +0,05357 | +0,08353 |
| 3.162.277.640 | −1,10 | −0,07640 | +0,01181 | +0,05042 |

Im höchsten Abschnitt beträgt der Paarrest-Kontrast »fester Kern minus relative Klasse« −0,08821. Seine gemeinsame 40-Block-Diagnose beträgt 0,06519. Dabei werden erst die Blockbeiträge beider Seiten und Kerne gepaart und dann um ihren jeweiligen Paaranteil zentriert. Die Vorzeichenumkehr beschreibt eine beobachtete Abhängigkeit von der Kernauswahl in diesem Intervall. Sie identifiziert die Quelle des hohen S im Zielabschnitt noch nicht. Im Zielabschnitt selbst ist der Kontrast exakt null, weil dieselben Daten mit demselben Kern gegenüberstehen. [Vier gekoppelte Kontraste](blockkontrast.csv) · [Nachrechnung](blockkontrast.py)

## Abgegrenzte Folgeauswertung für S

Zuerst werden zwei benachbarte, bereits untersuchte Abschnitte A und B mit zwei Kernen gekreuzt. A beginnt bei einer Milliarde, B bei 3.162.277.640. Kern A umfasst das absolute Band [10,5; 11) von log₁₀ d mit 92.358 Mustern, Kern B das Band [11; 11,5) mit 114.893. Für alle vier Kombinationen liegen P und M vor. Die Vergleichsgröße R = S − M hat folgenden Stand (Seitenmittel):

| Abschnitt | Kern A | Kern B |
|---|---:|---:|
| A | **+0,08353**, Klasse −1,60 | **offen**, Klasse −2,10 |
| B | **offen**, Klasse −1,10 | **+0,05042**, Klasse −1,60 |

- Für die beiden offenen Kombinationen fehlen die **Summen der Einzelprimzahl-Mustergewichte** des jeweils anderen Kerns je Block und Rest modulo 35 auf jeder Seite, einschließlich der Verschiebung der größeren Seite. Die Häufigkeiten der Einzelprimzahlen und die tatsächlichen Paarzahlen je Zelle können wiederverwendet werden. Es ist keine neue Suche nach Primzahlpaaren erforderlich.
- Innerhalb desselben Abschnitts wird R für Kern B minus R für Kern A gebildet. Dabei bleiben die tatsächlichen Häufigkeiten der Zellen und die Paarpopulation gleich. Über die Abschnitte wird R in B minus R in A bei festem Kern verglichen. Dabei ändern sich weiterhin die Population, die relativen Zellhäufigkeiten, die Normierung und y. Jede Zelle verwendet das eigene M.
- Der Unterschied der zwei Kernkontraste zeigt, ob die Größe des Kernwechsels vom Abschnitt abhängt. Bei einer Blockdiagnose entfallen innerhalb eines Abschnitts jeweils derselbe Block und seine Paarzahlen für beide Seiten und Kerne. Gleich nummerierte Blöcke verschiedener Abschnitte werden nicht als gepaarte Beobachtungen behandelt. Die bereits betrachteten Abschnitte sind explorativ; für dieses Inventar wurde keine neue Entscheidungsschwelle definiert.

Bliebe R beim Wechsel des Kerns im Zielabschnitt hoch und beim Wechsel des Abschnitts mit demselben Kern deutlich kleiner, würde das eine abschnittsbezogene Spur stützen. Ändert sich R vor allem beim Kernwechsel innerhalb desselben Abschnitts oder hängt der Kernkontrast vom Abschnitt ab, wäre die Auswahl der Muster oder ihre Wechselwirkung mit dem Abschnitt näher zu untersuchen. Auch dann verwendet S die empirischen Paarhäufigkeiten; der Vergleich ergibt keine ausschließlich den Einzelprimzahlen zuzurechnende Ursache.

## Reproduktion des Inventars

In einem Checkout dieses PR-Branches aus dem Verzeichnis dieser README ausführen. Erforderlich sind Python 3.10+ und NumPy. Beide Skripte rechnen ausschließlich mit gespeicherten Daten und geben CSV aus.

```sh
repo_root=$(git rev-parse --show-toplevel)
python -B inventar.py "$repo_root"
python -B blockkontrast.py "$repo_root"
```

Der [vorbereitete Rechenweg für die zwei offenen Felder](kreuzsummen.py) verwendet denselben Gewichtskern wie die ursprünglichen Programme. Sein Selbsttest rechnet in den zwei bekannten Diagonalfeldern jeweils den ersten Block neu. Er prüft für beide Seiten die Gewichtssummen je Restklasse gegen das Archiv (absolute Toleranz 10⁻¹⁰) und reproduziert unter Hinzunahme der übrigen gespeicherten Blöcke alle sechs bisherigen S-Werte (Toleranz 10⁻¹²). In diesem Arbeitsstand wurden nur diese bekannten Kontrollen ausgeführt. Es liegen keine S-Messwerte für die zwei offenen Felder vor.

```sh
python -B kreuzsummen.py selbsttest "$repo_root"
```

Für eine spätere Ausführung berechnet der folgende Aufruf in jedem der zwei Abschnitte die Einzelprimgewichte des jeweils anderen Kerns. Er schreibt sechs Ergebniszeilen für größere Seite, kleinere Seite und Mittel sowie 5.600 Zellzeilen als CSV in das angegebene Ausgabeverzeichnis. Die Zellzeilen enthalten je Feld, Seite, Block und Rest die passende Anzahl der Einzelprimzahlen, ihre Gewichtssumme und die übernommene Paarzahl. Damit stehen auch die Ausgangswerte für die gekoppelten Kernvergleiche zur Verfügung.

```sh
python -B kreuzsummen.py berechnen "$repo_root" ergebnisse_kreuz
```
