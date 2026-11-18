# Versuch 4 – unabhängige arithmetische Prüfung

Prüfdatum: 18.11.2026. Ergebnis: **bestanden im unten abgegrenzten Prüfumfang**. Alle nachgerechneten Kennzahlen stimmen mit den gelieferten Ergebnisdateien überein. Dieser Teil findet keinen arithmetischen Blocker für eine Übernahme als dokumentierten Forschungsstand. Er bestätigt weder eine neue Primzahlpaarzählung noch die statistische Kalibrierung des Münzwurf- oder Blockmodells.

## Was unabhängig nachgerechnet wurde

| Prüfung | Umfang | Ergebnis |
|---|---|---|
| Hauptfamilie aus rohen Zeichensummen | 4 Seiten × 40 Blöcke × 11 Führerklassen = 1.760 Klassennumeratoren | stimmt bis zur gespeicherten Rundung |
| Klassennormalisierungen Σa² | 4 Seiten × 27 Klassen = 108 Werte; eigene Aufzählung und ganzzahlige Klassierung | stimmt |
| Fast-Paare ΔK | eigener Primzahltest für q²±h, alle 160 Blockzahlen und 4 Gesamtzahlen | stimmt |
| Fernfeld | vier Einzelwerte und gemeinsame Steigung samt gespeicherter Blockfehlerformel | stimmt |
| Übergang | 32 Mess-/Vorhersage-/Toleranzwerte und 12 Quadratsummen | stimmt |
| Anpassung des eingefrorenen Modells | alle 14 Klassenmodelle aus jeweils sechs alten Profilwerten; Koeffizienten, Kovarianz, Quadratsumme | stimmt |
| Versuch 3: neue Fehlerrechnung | vier Zusammenfassungen, inklusive alter und neuer Daten sowie frischer Teilmengen | stimmt |
| Schutz bestehender Dateien | Gesamtausgabe, Z3, Z7, historische V3-Festlegung und ursprüngliche V3-Mess-/Vorhersagedaten | byteidentisch |

Das Prüfprogramm importiert keine Auswertungsfunktion des Projekts. Die 6.222 Muster der Hauptfamilie werden selbst aufgezählt. Die Rohsummen werden über eine kompakte Dreieckstransformation entkorreliert. Die Führerklassierung erfolgt unabhängig von logarithmischen Gleitkomma-Grenzen anhand der Stellenzahl von d². Die K-Zählung verwendet SymPy-Primzahltests.

Die größte Differenz eines aus Rohsummen rekonstruierten Klassennumerators zur Blockdatei beträgt 4.998967995106796e-07. Die Blockdatei speichert diese Größen auf sechs Nachkommastellen; die Differenz liegt vollständig innerhalb dieser Rundung.

## Wichtigste Zahlen

Gemeinsames Fernfeld: **0,9148923722665134 ± 0,07935644781942935** mit der festgelegten Blockfehlerrechnung. Der Modellfehler ohne Kovarianzen beträgt **0,07494226623065713**.

| Seite | Fernfeldwert | Blockfehler | Übergangs-Quadratsumme |
|---|---:|---:|---:|
| 12_gross | 0.942710729510 | 0.115593006186 | 19.846861283628 |
| 12_klein | 0.954054031944 | 0.136912007184 | 15.020729064610 |
| 36_klein | 0.796341355958 | 0.150138597778 | 5.048265718588 |
| 36_gross | -0.044505667672 | 0.041980933600 | 31.648108178621 |

Bei 36_gross ist der Fernfeldwert das Mittel von b mit Sollwert 0; bei den anderen drei Seiten ist er das Verhältnis zur Vorhersage mit Sollwert 1. Die vier Werte der Hauptfamilie allein (d≤10⁶), aus den rohen NPZ-Summen rekonstruiert, lauten:

| Seite | Gewichteter Messwert der Hauptfamilie im neuen Abschnitt |
|---|---:|
| 12_gross | -114.596259198877 |
| 12_klein | -66.654274138344 |
| 36_klein | -62.294579096933 |
| 36_gross | 2.605214177194 |

## Reichweite der Rohsummenprüfung

`hauptfamilie_1e9.npz` enthält nur 40×6.222 rohe Zeichensummen je Seite. Damit lassen sich die ersten elf Klassen bis d≤10⁶ aus Primärsummen prüfen. Das verwendete Fernfeld reicht dagegen bis d<10⁸ und umfasst 42.654 Muster. Die höheren vier Fernfeldklassen und alle acht Übergangsklassen sind in dieser NPZ nicht enthalten.

Für diese höheren Klassen wurden die Kennzahlen aus den gespeicherten Blockaggregaten `summe_ac` und den unabhängig bestätigten Normalisierungen `summe_a2` reproduziert. Ihre numerische Auswertung ist bestätigt; die Herkunft der höheren Klassennumeratoren aus einer Primzahlpaarzählung wurde in diesem Prüfschritt nicht unabhängig nachgerechnet. Dafür wären höhere rohe Zeichensummen/Fächer oder ein neuer Zähllauf nötig.

## Dokumentarische Präzisierung

Die historische Festlegung und der Docstring des Zählprogramms sprechen von „27 Klassen, alle 3·2²¹ Muster“. In die 27 gespeicherten Klassen mit 10^0,5≤d<10¹⁴ gehen tatsächlich **1.459.725** Muster ein. Der vollständige Würfel hat **6.291.456** Muster; höhere Führer werden durch `GUELTIG` ausgeschlossen. Das ändert keine der konkret berichteten Klassenwerte. Die Aussage sollte in einem datierten Nachtrag präzisiert werden, während die historische Festlegung unverändert bleibt.

## Versuch 3 und Erhalt des alten Stands

| Auswertung | Steigung | Nachgerechneter Blockfehler |
|---|---:|---:|
| new_all | 1.016013235029 | 0.049966743939 |
| new_fresh | 1.018112890631 | 0.053859184073 |
| old_all | 0.879276317250 | 0.063048287839 |
| old_fresh | 0.873608533977 | 0.064357870582 |

Damit ist insbesondere die korrigierte Unsicherheit der alten Steigung bestätigt: **0,879276317250 ± 0,063048287839**, statt des Fehlers 0,0183 ohne Kovarianzen. Die Aussage zur Abschwächung darf deshalb nicht wieder als gemeinsamer 6-Sigma-Befund formuliert werden. Diese Feststellung betrifft die Rechnung mit der angegebenen Blockformel, nicht deren allgemeine statistische Gültigkeit.

Die Korrektur des quadratischen Abstands behandelt die einzige mögliche Ausnahme q=a+1 und das Gegenbeispiel h=6084. Der Ergebnistext berichtigt außerdem „durchgehend kleiner“ zu 22 von 23 und kennzeichnet die Vertauschungsprobe als nicht kalibrierten Vergleich. `vorhersage.md` und `vorhersage.json` von Versuch 3 blieben unverändert.

Vom vorherigen Z7-Paket sind 133 bestehende Dateien byteidentisch geblieben; keine fehlt. Geändert wurden ausschließlich:

- `README.md`
- `abstandsregel_auswerten.py`
- `abstandsregel_vorhersage.py`
- `ausgabe/abstandsregel/ergebnis.json`
- `ausgabe/abstandsregel/ergebnis.md`

Die SHA-256-Werte der ausdrücklich geschützten Dokumente stehen in `verification.json` unter `old_file_protection.protected_sha256`.

## Reproduktion

```bash
python verify_v4.py \
  --package /pfad/zum/neuen/primzahlen-pinnwand \
  --previous-package /pfad/zum/vorherigen/Z7/primzahlen-pinnwand \
  --output verification.json
```

Abhängigkeiten: Python, NumPy, SymPy. Das Programm liest die Eingabepakete ausschließlich. Nur die mit `--output` gewählte Prüfdatei wird geschrieben.

## Grenzen

- Kein neuer Primzahlpaar-Sieblauf.
- Keine unabhängige Rohsummenbestätigung der Klassen oberhalb d=10⁶ in diesem Teilauftrag.
- Keine Prüfung oder Bestätigung von Signifikanzniveaus, Kovarianzannahmen oder der behaupteten zeitlichen Vorregistrierung.
- Keine Beweis- oder Neuheitsbehauptung.
