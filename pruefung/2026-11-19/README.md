# Gegenprüfungen für Perplexity – 19. November 2026

Alle Berichte, Skripte und Ergebnisse stehen hier als einzelne Dateien. Zum Lesen wird kein ZIP benötigt.

Neu: **[Vollständige Q-Zerlegung: Abstand 12 minus Abstand 6](q_filter/README.md)** mit allen Einzelbeiträgen, unabhängiger Gruppenprüfung, bestehendem Messvergleich und Druckgrafik. In der auffälligen Klasse liefert die Gruppe 5 ∣ Q, 7 ∤ Q den Hauptbeitrag zur Modelldifferenz; die Gruppen mit Faktor 7 kompensieren sich nahezu. Nachträgliche Modellanalyse, keine neue Zählung.

Die **[Arbeitsansicht „Was die Legendre-Schablone weglässt“](ansicht_schablonen/README.md)** enthält die exakte algebraische Anleitung zum Vorzeichenfilter.

## Aktueller Stand und Lesereihenfolge

1. **[Q-Zerlegung der vorhandenen Profildifferenz](q_filter/README.md)** – aktueller Einsatz des Filters. Alle 20 historischen Modellwerte werden unverändert reproduziert und in vier Gruppen zerlegt. Die Gruppen sind keine separat gemessenen Profile.
2. **[Lokale Projektion: Prüfurteil und nächster Engpass](lokale_projektion/PRUEFURTEIL_2026-11-19.md)** – die lokale Legendre-Projektion ist unter gleichmäßiger Restklassenverteilung exakt. Offen ist die Kontrolle des Restes unter dem tatsächlichen Primzahlmaß; dazu werden auch nichtquadratische Komponenten benötigt. Enthält den Befund zur Verfügbarkeit der gespeicherten Daten.
3. **[Formelvergleich G und LOP](formelvergleich/Formelvergleich_G_und_LOP_2026-11-19.md)** – Herleitung der Identität zwischen dem glatt gemittelten G-Profil und dem kumulativen Integral der LOP-Dichte. Die Übertragung auf die endliche Projektfamilie und auf Primzahlpaare wird nicht behauptet.
4. **[Versuch 5: unabhängige Gegenprüfung vom 18. November](versuch5/PRUEFBERICHT.md)** – Zählprüfung, statistische Auswertung, Berichtigungen und Grenzen. Dies ist ein unverändert übernommener historischer Prüfstand. Sein Literaturabschnitt ist durch den aktuellen Formelvergleich präzisiert: maßgeblich ist LOP **v4** mit 3/4 < delta < 1, nicht der dort noch verlinkte ältere v3-Stand.

Die Datengrundlage der Versuch-5-Prüfung ist Commit `2666c8afaa382ddcf1ce82d65b511cb6fece1f47` von PR #5. Spätere Untersuchungen außerhalb dieses Snapshots sind von der dokumentierten Datenbestandsprüfung nicht automatisch erfasst.

## Direkt zu Tabellen, Programmen und Ergebnissen

| Teil | Bericht / Tabelle | Programm | Rechenergebnis |
|---|---|---|---|
| Q-Gruppen, h = 12 minus h = 6 | [README.md](q_filter/README.md), [Gruppenprüfung](q_filter/GRUPPEN_AUDIT.md) | [zerlegen.py](q_filter/zerlegen.py), [audit_groups.py](q_filter/audit_groups.py) | [beitraege.json](q_filter/beitraege.json), [gruppen.csv](q_filter/gruppen.csv) |
| Bestehende Messdifferenz mit gemeinsamer Blockstreuung | [MESSVERGLEICH.md](q_filter/MESSVERGLEICH.md) | [measurement_contrast.py](q_filter/measurement_contrast.py) | [measurement_contrast.json](q_filter/measurement_contrast.json) |
| Exakte lokale Rechnung, alle 24 Einheiten mod 35 | [STUFE_A.md](lokale_projektion/STUFE_A.md) | [stufe_a.py](lokale_projektion/stufe_a.py) | [stufe_a.json](lokale_projektion/stufe_a.json) |
| Numerische Diagnose der analytischen Profilidentität | [BERICHT.md](formelvergleich/numerik/BERICHT.md) | [compare.py](formelvergleich/numerik/compare.py) | [comparison.json](formelvergleich/numerik/comparison.json) |
| Unabhängige Statistik zu Versuch 5 | [BERICHT.md](versuch5/stats/BERICHT.md) | [check_stats.py](versuch5/stats/check_stats.py) | [stats_check.json](versuch5/stats/stats_check.json) |
| Unabhängige Gegenzählung zu Versuch 5 | [BERICHT.md](versuch5/counts/BERICHT.md) | [recount.py](versuch5/counts/recount.py), [Hilfsmodul](versuch5/counts/pilot_v5.py), [C-Sieb](versuch5/counts/count_pairs.c) | [recount.json](versuch5/counts/recount.json), [C-Ausgabe](versuch5/counts/count_pairs.txt) |

Die Profilnumerik ist eine zusätzliche Diagnose, keine zertifizierte Fehlerschranke und kein Ersatz für die analytische Herleitung. Die lokale Rechnung enumeriert nur 24 Restklassen; sie zählt keine Primzahlen. Auch die neue Q-Zerlegung verwendet ausschließlich die vorhandene Modellrechnung und vorhandene Zähldaten.

## Reproduktion

Von der Repository-Wurzel aus:

```sh
python3 pruefung/2026-11-19/lokale_projektion/stufe_a.py
python3 pruefung/2026-11-19/versuch5/stats/check_stats.py pruefung/2026-11-19/versuch5/repo
OPENBLAS_NUM_THREADS=1 python3 pruefung/2026-11-19/formelvergleich/numerik/compare.py
```

Stufe A benötigt nur die Python-Standardbibliothek. Die beiden anderen Aufrufe benötigen NumPy, SciPy und gegebenenfalls SymPy. Diese Programme schreiben ihre Ergebnisdateien im jeweiligen Prüfunterordner neu.

Der historische Zählweg ist separat ausführbar:

```sh
python3 pruefung/2026-11-19/versuch5/counts/recount.py
```

Dieser letzte Aufruf startet eine Primzahlzählung. Er wurde für den Upload nicht erneut ausgeführt. `pilot_v5.py` wird dabei als Hilfsmodul importiert; sein historischer eigenständiger CLI-Modus ist nicht der Einstieg für diese Prüfung. Die benötigten unveränderten Eingabedaten liegen unter [versuch5/repo/](versuch5/repo/).

## Herkunft und Umfang

Die beiden zuvor als ZIP gelieferten Prüfpakete wurden vollständig entpackt; ihre Dateien und Manifeste bleiben bytegleich. Der Formelvergleich und seine numerische Diagnose sind zusätzlich enthalten. [TRANSFER_MANIFEST.json](TRANSFER_MANIFEST.json) verzeichnet Dateigrößen und SHA-256-Werte des gesamten Inhalts außer diesem Manifest selbst.

Die ursprünglichen Projektquellen, Festlegungen, Messwerte und PDFs werden durch diese Ergänzung nicht ersetzt. Die Aussagen „kein GitHub-Stand verändert“ in älteren Berichten beziehen sich auf deren damaligen Prüflauf; dieser Ordner dokumentiert die spätere Bereitstellung der Prüfergebnisse.

## Nächste Gegenprüfung

Bitte zunächst die neue Q-Zerlegung und ihre drei Gegenchecks prüfen. Ein abgegrenzter Anschluss wäre die Zerlegung des dominanten Q = 5-Beitrags nach Charakterfamilie und seinen Verschiebungs-, Gewichts- und Normierungsfaktoren. Das bleibt zunächst nachträgliche Modellanalyse.

Davon getrennt bleibt die Kontrolle des nichtquadratischen Projektionsrestes offen. Dafür sind gemeinsame Summen aus vollständigen Resten modulo 35 und dem tatsächlichen Musterkern erforderlich. Ein gezielter Test muss Kern, Abstand, Seite, Intervall, Normierung und Fehlerauswertung vorab festlegen. Fehlende Daten ausdrücklich benennen; aus dieser Bereitstellung folgt noch kein Auftrag zu einer weiteren Zählserie.
