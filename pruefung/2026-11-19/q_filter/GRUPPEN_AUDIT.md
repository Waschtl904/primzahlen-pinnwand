# Unabhängige Prüfung der Q-Gruppen und Walsh-Filter

Geprüft wird die nachträgliche Zerlegung des unveränderten historischen Modells für h=12 minus h=6, größere Seite. Keine neue Primzahlzählung, kein neuer Vorhersagetest und kein erneuter Lauf der Theorie-Numerik.

## Rechenprüfung

- Die 191 ausgewählten quadratfreien Q wurden separat als endliche Koeffizientenmenge Q≤3000, |c_Q|≥1/500 rekonstruiert. Beide Abstände verwenden exakt dieselbe Menge.
- Die Koeffizienten wurden unabhängig mit rationaler Arithmetik aus den lokalen Legendre-Symbolen berechnet.
- Für alle Q gilt exakt c_Q(12)=χ_Q(2)c_Q(6). Das ist eine Koeffizientenidentität; für die vollständigen Beiträge gilt sie wegen der unterschiedlichen Mustergewichte und Normalisierungen nicht automatisch.
- Alle 20 gespeicherten Original-Gesamtsummen stimmen bitgleich mit den historischen JSON-Werten überein.
- Die vier Gruppen wurden unabhängig aus den Einzelbeiträgen über die Teilbarkeit von Q durch 5 und 7 gebildet.
- Vier vorzeichenveränderte Summen (++), (−+), (+−), (−−) wurden direkt aus den Einzelbeiträgen gerechnet und mit der 4×4-Walsh-Matrix zurücktransformiert.
- Größte Differenz der unabhängigen Gruppensumme: 0; Walsh-Rekonstruktion: 5.55e-17; direkte Einzelbeitragssumme gegen historische Gesamtsumme: 1.11e-15.

| log₁₀ y | Δ00 | Δ10 | Δ01 | Δ11 | Summe Δ |
|---:|---:|---:|---:|---:|---:|
| 1.90 | 0.017321546138 | -0.231304366664 | -0.003995599412 | -0.032372282006 | -0.250350701943 |
| 1.40 | -0.065780224544 | -0.174585677722 | 0.012294352900 | -0.071777700036 | -0.299849249401 |
| 0.90 | 0.165670406264 | -0.060463337082 | -0.035024434426 | 0.053042148209 | 0.123224782967 |
| 0.40 | -0.200551571548 | -0.600694303536 | -0.027038801494 | 0.026050560386 | -0.802234116193 |
| -0.10 | -0.273201101140 | 0.456856960953 | 0.005688916360 | 0.032495583235 | 0.221840359408 |
| -0.60 | -0.012286024124 | 0.064042307277 | 0.000405857615 | 0.003412592951 | 0.055574733719 |
| -1.10 | 0.015783571802 | 0.174567777476 | 0.009306582832 | 0.001881085591 | 0.201539017701 |
| -1.60 | -0.000187359505 | -0.002623840277 | 0.003197274492 | -0.001316301286 | -0.000930226576 |
| -2.10 | 0.062734205690 | 0.033765979909 | 0.000575254230 | -0.001917086138 | 0.095158353691 |
| -2.60 | 0.032688969030 | -0.004286121715 | 0.003818489161 | -0.004281469142 | 0.027939867334 |

00 bedeutet 5∤Q und 7∤Q; 10 bedeutet 5|Q und 7∤Q; 01 bedeutet 5∤Q und 7|Q; 11 bedeutet 35|Q.

## Aussagegrenze

Diese Identitäten prüfen Buchführung, Koeffizientenselektion und Filterrekonstruktion. Die Walsh-Filter ändern rechnerisch Vorzeichen der ausgewählten Beiträge; sie sind keine neuen Primzahldaten und keine eigenständige kausale Probe der lokalen Paarbedingung.
Die Einzelbeiträge der ursprünglichen Theorie-Numerik wurden hier nicht ein zweites Mal erzeugt. Insbesondere wird durch die exakte Rekonstruktion keine neue Fehlerschranke für Stichproben, Tabelleninterpolation oder Reihenabbrüche bewiesen.

Reproduktion: `python audit_groups.py PFAD_ZU_BEITRAEGE_JSON PFAD_ZUM_REPOSITORY`. Ausschließlich Python-Standardbibliothek.
