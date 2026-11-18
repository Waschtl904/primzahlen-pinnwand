# Gegenprüfung vor der Integration von PR #4

Datum: 18.11.2026. Prüfer: ChatGPT/Codex, mit unabhängig geschriebenen Nachrechnungen.
Geprüfter Ergebnisstand: `f9f1fb4aaf9305b3787a54fe126d75402df41928`.
Vorheriger Bestand auf main: `214a30dda4110f0f237ccaab3418029d04695835`.

## Ergebnis und Integrationsumfang

Kein blockierender numerischer Fehler im geprüften Umfang gefunden. PR #4 kann als dokumentierter experimenteller Forschungsstand integriert werden. Das umfasst die Erweiterung bis 5·10¹¹, das eigenständige Z7, Versuch 3 mit Berichtigungen und Versuch 4 mit seinem negativen Ergebnis für das Übergangsmodell. Es ist keine Bestätigung einer bewiesenen Quadratpartner-Vermutung oder einer vollständig kalibrierten statistischen Signifikanz.

Vor der Integration wurden ausschließlich die aktuelle README und dieser Prüfbestand ergänzt. Historische Festlegungen, das eingefrorene Modell, Testprogramme, Messdaten, Diagramme und bisherige Druckausgabe bleiben unverändert. Ein normaler Merge erhält insbesondere die getrennten Vorhersage- und Ergebniscommits.

## Identität und zeitliche Dokumentation

Das angehängte Paket entspricht vor den hier dokumentierten Ergänzungen allen 158 Dateien des gelesenen PR-Heads; kein Git-Blob fehlt oder weicht ab. Die abgeschlossene Gesamtausgabe, Z3, Z7, die ursprüngliche Versuch-3-Festlegung und die ursprünglichen Versuch-3-Mess-/Vorhersagedaten sind gegenüber dem zuvor geprüften Paket byteidentisch.

Die Git-Historie enthält die Versuch-4-Festlegung in `4cef30b40fdca5f64ea306987a9f2a539dba7993` und die Ergebnisse im direkten Nachfolger `f9f1fb4aaf9305b3787a54fe126d75402df41928`. Der Ergebniscommit ändert weder die Festlegung noch `modell.json`, `versuch4_zaehlen.py` oder `versuch4_auswerten.py`. Damit sind die getrennten dokumentierten Stände nachvollziehbar; Commitdaten allein belegen keinen unabhängigen Zeitstempel des lokalen Rechenbeginns.

## Bestandstests

`python formeln_pruefen.py` wurde im aktuellen Paket ausgeführt: **35 von 35 Prüfungen bestanden**. Dazu gehört eine eigene Zählung von 303 Mustern auf beiden Zwillingsseiten bis 10⁸. Abgeschlossene große Zählungen bis 5·10¹¹ wurden bei diesem Integrationsschritt nicht nochmals wiederholt.

## Versuch 3: reparierte Fehlerrechnung

Die gemeinsame Steigung im Bereich 10⁸<p≤10⁹ ist 1,0160132350 mit Blockfehler 0,0499667439 aus 90 Blöcken. Die gemeinsame Blockauswertung berücksichtigt, dass die Beiträge verschiedener Seiten zusammen auftreten. Ausreichende Unabhängigkeit zwischen Blöcken bleibt eine Annahme.

Die mathematische Ausnahme für quadratische Abstände und die Formulierung „22 von 23“ sind in den aktuellen Erläuterungen berücksichtigt. Die Vertauschungsprobe wird als anschaulicher Vergleich behandelt. Die ursprüngliche Festlegung bleibt als historisches Dokument erhalten.

## Versuch 4: numerische Nachrechnung

Aus den gespeicherten Blockaggregaten und den alten Erkundungsprofilen wurden Führerklassen, Gewichte, Modellparameter, die 2×2-Parameterkovarianzen, Fernfeldwerte, Blockfehler und Übergangsquadratsummen unabhängig reproduziert. Sämtliche 160 Fast-Paarzahlen der 40 Blöcke und vier Seiten wurden zusätzlich separat mit SymPy geprüft.

| Seite | Fernfeldwert | Blockfehler | Übergang Q |
|---|---:|---:|---:|
| 12, größere Zahl | 0,9427107295 | 0,1155930062 | 19,8468612836 |
| 12, kleinere Zahl | 0,9540540319 | 0,1369120072 | 15,0207290646 |
| 36, kleinere Zahl | 0,7963413560 | 0,1501385978 | 5,0482657186 |
| 36, größere Zahl, Nullseite | −0,0445056677 | 0,0419809336 | 31,6481081786 |

Bei den aktiven Seiten ist der Fernfeldwert das Verhältnis zur Vorhersage, bei der Nullseite das Mittel von b. Gemeinsam ergibt sich 0,9148923723 ± 0,0793564478. Die Urteile nach den eingefrorenen Schwellen werden korrekt wiedergegeben: Die Nullseite verfehlt das Übergangskriterium.

Aus den vorhandenen rohen Zeichensummen wurden darüber hinaus 1.760 Block-Klassen-Numeratoren eigenständig berechnet: vier Seiten, 40 Blöcke und die ersten elf Klassen (d≤10⁶). Alle passen innerhalb der sechsstelligen Rundung der gespeicherten Klassensummen. Die Normalisierungen sämtlicher 27 Klassen wurden aus einer eigenen ganzzahligen Klassierung aller Muster überprüft.

## Versuch 4: unabhängige neue Paarzählung

Mit einem unabhängig geschriebenen Sieb- und Auswertungsweg wurde ausschließlich der bereits berichtete Bereich 10⁹<p≤2·10⁹ für h=12 und36 neu gerechnet:

- 80 Paarzahlen der 40 Blöcke, exakt gleich;
- 160 Fast-Paarzahlen, exakt gleich;
- 160 gewichtete Hauptfamilienwerte (d≤10⁶), größte Differenz 1,16·10⁻¹⁴;
- 5.280 ausgewählte rohe Zeichensummen, exakt gleich.

Ein zusätzlicher eigener C-Zählweg bestätigt die Gesamtpaarzahlen N₁₂=5.927.939 und N₃₆=5.927.187.

Die rohen Zeichensummen oberhalb von d=10⁶ sind im Paket nicht vollständig enthalten. Fernfeld und Übergang wurden dort aus den gespeicherten Blockaggregaten nachgerechnet; sämtliche feinen Muster wurden nicht unabhängig erneut gezählt. Diese Grenze darf nicht mit einer vollständigen unabhängigen Rohdatenbestätigung aller Übergangsklassen verwechselt werden.

## Präzisierungen gegenüber der eingefrorenen Festlegung

1. **Familienumfang:** Die 27 Klassen 10^0,5≤d<10¹⁴ enthalten 1.459.725 der 6.291.456 erzeugten Muster. Der Code verwirft höhere Führer korrekt. Die Angabe „alle 3·2²¹ Muster“ beschreibt die Erzeugung, nicht den Umfang der 27 ausgewerteten Klassen. Das Fernfeld umfasst korrekt 42.654 Muster.
2. **Modellkovarianz:** „Volle Kovarianz“ bedeutet im vorhandenen Programm die 2×2-Matrix von Rand und Anteil je Klasse. Die Anpassung verwendet diagonale Fehler der Trainingsbeobachtungen; Abhängigkeiten zwischen Trainingsseiten und zwischen Klassen sind damit nicht vollständig berücksichtigt. Die Chi-Quadrat-Schwellen sind modellabhängige Entscheidungskriterien, kein extern geeichter Test.
3. **Trainingswerte:** Verwendet werden sechs Beobachtungen mit k≈0,494;0,582;0,586 beziehungsweise 0,844;0,944;0,960. Das sind zwei Gruppen, nicht exakt zwei Werte. Code und vier Freiheitsgrade je Anpassung sind konsistent.
4. **Neuheit der Testdaten:** Neu waren die Messwerte für h=12 und36 oberhalb 10⁹. Daten für h=6 aus demselben Primzahlbereich waren bereits Teil der Erkundung und des Probelaufs. Der Abschnitt wurde aus dem Parameterfit ausgeschlossen, ist aber auf der Ebene der Primzahlen keine vollständig unabhängige Stichprobe.

Diese Punkte stehen als datierter Nachtrag in der README. Die eingefrorenen Kriterien werden nicht rückwirkend geändert, und das negative Übergangsergebnis wird nicht durch nachträgliche Anpassung entfernt.

## Bereits abgeschlossene Z7-Prüfung

Das beigefügte `Pruefpaket_Z7_und_Versuch3.zip` ist das unveränderte Prüfarchiv vom 17.11.2026 (SHA-256 `9ee05c9af3960fc1108c936d4acc32fdeebe5e8f0f52403d7c61fcef3404ae0c`). Es dokumentiert die vollständige eigene Ausführung des zweiten Siebs für 2·10¹¹<p≤5·10¹¹, sechs bestätigte Paarzahlen, 396 Zeichensummen für 33 ausgewählte Muster sowie die unabhängige Auswertung der vollständigen Hauptfamilie aus gelieferten Rohsummen. Die Prüfung wurde nicht auf sämtliche Rohzeichensummen ausgeweitet.

## Reproduktion und nächste Untersuchung

Die Verzeichnisse `stats`, `arithmetic` und `sieve` enthalten unabhängige Skripte, Berichte und Ergebnisse. Die jeweilige Anleitung beschreibt die Paketpfade. Benötigt werden Python, NumPy und SymPy, für den zusätzlichen C-Zählweg ein C-Compiler. Ein ZIP mit Quelldaten ist nicht nochmals dupliziert.

Für die vorgeschlagenen Abstände 18,24,30 wurden keine neuen Daten im Abschnitt oberhalb 10⁹ geöffnet oder erzeugt. Eine Folgestudie sollte die ausgewählten Klassen, quantitativ überprüfbare Vorhersagen und eine gemeinsame Fehlerbehandlung vor dem nächsten Zähllauf festlegen. Die inhaltliche Neuheit gegenüber der Literatur bleibt gesondert zu prüfen; die verwandte Arbeit von Conrey, Farmer und Soundararajan über Summen über ungerade Zahlen ist kein Beweis für dieses Primzahlpaar-Modell.
