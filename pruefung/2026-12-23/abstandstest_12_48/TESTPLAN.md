# Festlegung vor der Messung · Abstand 12 gegen 48

Dies ist ein eigener Vorhersagetest nach Abschluss der [explorativen Diagnose für h = 12](https://github.com/Waschtl904/primzahlen-pinnwand/blob/5721fc3faa04a871169cf7004c69de650226c52b/pruefung/2026-12-23/projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz/README.md). Dieser Stand enthält die numerischen Vorhersagen, die Entscheidungsvorschrift und die Programme vor dem Zähllauf. Der Test prüft die vom Modell vorhergesagte Gleichheit auf jeder Paarseite.

## Gegenstand und Vorbenutzung

Gezählt werden Primzahlpaare (p, p+h) für h = 12 und 48 in 40 gleich breiten, aufeinanderfolgenden Blöcken mit kleinerem Endpunkt 10¹⁰ < p ≤ 2·10¹⁰. Der größere Endpunkt darf die obere Blockgrenze um h übersteigen. Dieser konkrete Abstandskontrast wurde in den gesichteten Unterlagen bisher nicht ausgewertet. Das Zahlengebiet ist aus dem Raster und Profilen anderer Abstände bekannt. Der [frühere Erkundungsbericht](https://github.com/Waschtl904/primzahlen-pinnwand/blob/725f5212250c72bd6cc77ea233b32239875dc5b3/ausgabe/versuch5/erkundung.md) nennt für genau dieses Intervall die Einzelprimzahlen und die Abstände 2, 4 und 6. Die Forschungsfrage und die Wahl von 12/48 stammen aus den früheren Daten. Entsprechend wird das Ergebnis als prospektive Probe dieses Abstandskontrasts bezeichnet.

## Vorhersage und primäre Entscheidung

Die unveränderte Rechnung liefert pro gemeinsamer Führerklasse für 12 und 48 je Seite denselben Modellwert. Beide Abstände haben dieselben Primteiler, und die Multiplikation mit dem Quadrat 4 erhält die verwendeten quadratischen Zeichen. Das Programm hat beide Modellwerte für jede der sechs Kombinationen vor der Datenaufnahme berechnet. [Vorhersagen](vorhersage.csv) · [Berechnung aus dem Projektmodell](vorhersage.py)

- Primär sind die beiden signierten Differenzen D = b(48) − b(12), getrennt nach größerem und kleinerem Endpunkt, bei log₁₀ y ≈ −1,60. In diesem Abschnitt ist das Führerband $10^{11,5}\le d<10^{12}$ mit 140.795 Mustern gemeint. Das Modell sagt D = 0 für beide Seiten voraus. Der einzelne Profilwert b verwendet den Nenner E_h = N_h/√x des eigenen Abstands mit x = L·√2, L = 10¹⁰ und N_h der gezählten Paarzahl.
- Die praktische Relevanzgrenze wird vor dem Zähllauf auf 0,05 in normierten b-Einheiten festgelegt. Sie entspricht der Größenordnung des früheren zentralen h12-Paarrests von rund +0,054. Es handelt sich um eine projektinterne Anforderung an die Gleichheit, keine theoretische Fehlergrenze.
- Für jede Seite gelten die beiden gepaarten räumlichen Jackknife-Diagnosen JK40 und JK10. Pro Schritt entfallen bei beiden Abständen dieselben Blöcke und die zugehörigen abstandsspezifischen Paarzahlen. JK40 lässt einen von 40 Blöcken aus, JK10 eine von zehn zusammenhängenden Vierergruppen. Das deskriptive Entscheidungsband ist D ± 2·max(JK40, JK10).
- **Hinreichend nahe** gilt genau dann, wenn beide primären Bänder vollständig im offenen Bereich (−0,05, +0,05) liegen. **Hinweis auf relevante Trennung** gilt, wenn mindestens ein primäres Band vollständig über +0,05 oder unter −0,05 liegt. Alle übrigen Fälle einschließlich Berührung liefern **unentschieden**. Die Regel hat kein kalibriertes Signifikanzniveau. Alte Kontraststreuungen machen das Urteil »unentschieden« plausibel. Das Ergebnis wird unabhängig vom Urteil veröffentlicht.
- Pro Abstand und Seite werden die Gewichte der tatsächlichen Paarendpunkte über die gesamte Zielklasse summiert. Für die Interpretation der räumlichen Streuung ist der lokale Profilverlauf relevant. Die Profilvorhersagen beider h sind bei jeweils identischem Seitenkern und denselben Abschnittsgrenzen gleich; es wird kein h-spezifischer Modelltrend nach der Messung angepasst. Die Auslassungsdiagnosen belassen x als gemeinsamen Skalenfaktor des gesamten Tests.

## Sekundäre Größen und Kontrollen

Das Seitenmittel und der Unterschied große minus kleine Seite, die beiden Nachbarklassen −1,10 und −2,10 sowie der gemeinsame Profilrest (b12 + b48)/2 minus M je Seite werden als Zusatzgrößen berichtet. Keiner dieser Werte ändert das primäre Urteil. Die drei Klassen bilden einen begrenzten Ausschnitt des Übergangsprofils. Eine Trennung beträfe die Vorhersage der Modellgleichheit. Ihre mathematische Ursache, etwa die Geometrie modulo 35, wäre eigens zu untersuchen.

Die Gewichte stammen aus der bestehenden F5.1-Routine für genau das absolute Band. Der [Archivcheck](altcheck.txt) des Zählers trifft die beiden Paarzahlen und die zwölf unnormierten Gewichtssummen im ersten früheren Block bei 10⁹. Der neue Testlauf startet erst nach Veröffentlichung und Rücklesung dieser Festlegung auf dem Branch von PR #5.

Im Ordner dieser Datei, mit Python 3.10+ und NumPy, lassen sich die Schritte nachvollziehen:

```sh
repo_root=$(git rev-parse --show-toplevel)
python -B vorhersage.py "$repo_root"
python -B zaehlen.py altcheck "$repo_root"
python -B zaehlen.py messen "$repo_root" neulauf
python -B auswerten.py neulauf/paarbloecke.csv
python -B gemeinsames_profil.py neulauf/paarbloecke.csv vorhersage.csv
```
