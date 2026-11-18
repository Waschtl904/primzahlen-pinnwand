# Statistikprüfung: Versuch 4 und nachgebesserter Versuch 3

Geprüft am 18.11.2026. Gegenstand ist das bereitgestellte Paket mit Versuch 4,
entsprechend dem vorgelegten Forschungsstand vor der Integration von PR #4.

## Ergebnis für die Integration

**Numerische Nachrechnung bestanden; kein numerischer Blocker für den Merge eines
ehrlich beschriebenen experimentellen Forschungsstands gefunden.**

Die unten genannten Dokumentpräzisierungen sollten vor dem Merge in einem
aktuellen Nachtrag stehen. Historische Festlegungen, eingefrorenes Modell und
ursprüngliche Versuchsergebnisse bleiben erhalten. Die Prüfung bestätigt keine
Primzahlvermutung und keine exakte Kalibrierung der statistischen Fehler.

## Prüfumfang

`reproduce_stats.py` importiert keines der gelieferten Programme. Es liest die
vorhandenen JSON-Daten und prüft insgesamt **436 numerische Werte**:

- 27 Führerklassengrößen durch eigene ganzzahlige Enumeration;
- vier Sätze der Klassennormalisierungen Σ a²;
- Modellparameter, 2×2-Parameterkovarianzen und Anpassungsquadratsummen aus den
  drei festgelegten Trainingsabschnitten;
- alle 40 Quadratpartner-Blockzahlen der vier bereits ausgewerteten Testseiten
  mit unabhängigen SymPy-Primzahlprüfungen;
- Fernfeldschätzer, Modellfehler, Blockfehler und gemeinsame Steigung;
- die vier Übergangsquadratsummen und beide Vergleichsquadratsummen je Seite;
- die ergänzten gemeinsamen Blockfehler von Versuch 3.

Alle Vergleiche stimmen innerhalb numerischer Rundung. Einzelne Differenzen
stehen in `stats_summary.json` unter `checks`. Es wurden keine Primzahlpaare neu
gesiebt und keine ungesehenen Testdaten für h = 18, 24 oder 30 ausgewertet.

## Nachgerechnete Ergebnisse von Versuch 4

| Seite | ΔK | Fernfeldwert | Blockfehler | Übergangs-Q |
|---|---:|---:|---:|---:|
| h = 12, größere Zahl | 248 | 0,9427107295 | 0,1155930062 | 19,8468612836 |
| h = 12, kleinere Zahl | 179 | 0,9540540319 | 0,1369120072 | 15,0207290646 |
| h = 36, kleinere Zahl | 133 | 0,7963413560 | 0,1501385978 | 5,0482657186 |
| h = 36, größere Zahl | 0 | −0,0445056677 | 0,0419809336 | 31,6481081786 |

Bei den ersten drei Seiten ist der Fernfeldwert das Verhältnis zum Sollwert
−ΔK/2; bei der Nullseite ist er das normierte Mittel b.

Gemeinsame Fernfeldsteigung: **0,9148923723 ± 0,0793564478** aus 40 Blöcken.
Die aufgeschriebenen Urteile folgen den eingefrorenen Schwellen: Die Nullseite
überschreitet im Übergang die Schwelle 26,12. Dieses Scheitern wird im Ergebnis
berichtet und nicht durch die nachträgliche Analyse ersetzt.

Die Ausschlussgrenze des Fernfelds ist operativ eine Grenze für **Klassenmitten**.
15 Klassen entsprechen d < 10⁸ und enthalten 42.654 Muster. Daraus folgt keine
zusätzliche punktweise Aussage für jedes einzelne d ≤ x/25.

## Reparierte Blockfehler in Versuch 3

Die Messwerte der verschiedenen Seiten werden je gemeinsamem Zahlenblock
zusammengefasst. Die Varianz der resultierenden Blockbeiträge enthält damit die
Zusammenhänge zwischen den Seiten. Es werden nicht mehr nur die einzelnen
Seitenfehler diagonal zusammengesetzt.

| Auswertung | Steigung | Blockfehler | Blöcke |
|---|---:|---:|---:|
| 10⁸ bis 10⁹, alle aktiven Seiten | 1,0160132350 | 0,0499667439 | 90 |
| 10⁸ bis 10⁹, nur zuvor neue aktive Seiten | 1,0181128906 | 0,0538591841 | 90 |
| Bis 10⁸, nur zuvor neue aktive Seiten | 0,8736085340 | 0,0643578706 | 10 |

Die neue Dokumentation unterscheidet diese Schätzungen von den alten Fehlern
ohne Kovarianzen. Ihre Interpretation bleibt von den Annahmen über die Blöcke
abhängig; eine empirisch geschätzte Varianz beweist keine Blockunabhängigkeit.
Bei zehn Blöcken ist ihre Unsicherheit entsprechend groß.

## Dokumentpräzisierungen

### 1. Die 27 Klassen erfassen nicht die gesamte Musterfamilie

Die Gesamtfamilie hat 3 · 2²¹ = **6.291.456** Muster. In den 27 Klassen mit
10⁰·⁵ ≤ d < 10¹⁴ liegen nur **1.459.725** davon. Der maximale Führer der
Gesamtfamilie ist 356086020919034468474165357323720.

Beide Programme filtern die Führer außerhalb der Klassen explizit mit
`GUELTIG` aus. Es gibt keine unbemerkte Überlaufklasse und keine dadurch falsche
Normalisierung der tatsächlich verwendeten Klassen. Der Satz „alle 3 · 2²¹
Muster“ bei der Beschreibung der 27 Klassen ist deshalb ein Reichweitenfehler
in der Dokumentation, kein Fehler der hier nachgerechneten Ergebnisse.

### 2. Was die Modellkovarianz erfasst

Die Toleranz je Klasse verwendet korrekt die 2×2-Kovarianz von Rand und Anteil:
für z = (1, −k/2) ist die Modellvarianz zᵀ Cov z. Das verhindert den Fehler,
die beiden stark zusammenhängenden Fitparameter getrennt zu behandeln.

Diese Parameterkovarianz stammt allerdings aus einer gewichteten Anpassung mit
**diagonaler Beobachtungsvarianz**. Die Abhängigkeit zwischen der größeren und
kleineren h=6-Seite wird beim Modellfit nicht separat geschätzt. Auch die acht
Übergangsklassen gehen als diagonale Quadratsumme in das Urteil ein; eine volle
empirische Kovarianz über Klassen und Trainingsseiten wird nicht verwendet.

„Volle Kovarianz“ darf daher nur die beiden Parameter innerhalb einer Klasse
meinen, nicht eine umfassend kalibrierte Unsicherheit des gesamten Experiments.
Die Chi-Quadrat-Schwellen bleiben modellabhängige Näherungen. Angemessene
Formulierung: **nach der vorab festgelegten, modellabhängigen Schwelle verworfen**,
nicht eine voraussetzungslose mathematische Widerlegung.

### 3. Was am Test ungesehen war

Der Parameterfit verwendet ausschließlich die Abschnitte (10⁸, 2·10⁸],
(10¹⁰, 2·10¹⁰] und (10¹¹, 2·10¹¹] von h=6. Das wird durch den Code und die
unabhängige Nachrechnung bestätigt. Das Intervall (10⁹, 2·10⁹] wird nicht in
diesen Parameterfit eingeschleust.

Seine h=6-Daten waren aber bereits in der Erkundung und im ausdrücklich
beschriebenen Probelauf vorhanden. Deshalb waren die **h=12- und h=36-Messwerte**
neu; der zugrunde liegende Primzahlbereich war nicht auf allen verwandten
Auswertungswegen ungesehen. Ein vollständig unabhängiger Holdout auf
Primzahlenebene wird dadurch nicht hergestellt. Die Dokumentation sollte diese
Unterscheidung beibehalten.

### 4. Sechs Trainingsbeobachtungen, zwei Gruppen von k

Pro Klasse wird das Modell an sechs Beobachtungen angepasst: zwei Seiten in drei
Abschnitten. Die k-Werte lauten

- kleinere Seite: 0,4938660376; 0,5824925864; 0,5856564428;
- größere Seite: 0,8443516127; 0,9601254920; 0,9443945533.

Es handelt sich um zwei Gruppen von Werten, nicht um exakt zwei Werte 0,58 und
0,96. Der Code verwendet alle sechs tatsächlichen Werte; die vier angegebenen
Freiheitsgrade der Anpassung sind dazu passend.

## Reproduktion

Voraussetzungen: Python 3, NumPy und SymPy. Vom Repositorywurzelverzeichnis aus:

```bash
python PFAD_ZUM_PRUEFSKRIPT/reproduce_stats.py . --out PFAD_ZUM_ERGEBNISORDNER
```

Alternativ kann als erstes Argument ein beliebiger absoluter Repositorypfad
angegeben werden. Das Skript verändert keine Eingabedateien und schreibt seine
Resultate ausschließlich in den gewählten Ausgabeordner (ohne `--out` neben das
Skript). Es beginnt keine weiteren Experimente und greift nicht auf GitHub zu.
