# Q=5: Familien und Intervallenden

19. November 2026 — eigene nachträgliche Zerlegung des unveränderten endlichen Modells.

**Ergebnis:** Alle drei Charakterfamilien tragen in der auffälligen Klasse gleichgerichtet zum negativen Kontrast bei. Das untere Intervallendglied liefert rund 72,35 % des gesamten Q=5-Kontrasts. Es wurde keine Primzahlpaar-Zählung ausgeführt, nichts auf GitHub geschrieben und nichts auf Objekt X übertragen.

## Bindung und Prüfumfang

Quelle: `Waschtl904/primzahlen-pinnwand`, Commit `40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b`.
[Originalmodell](https://github.com/Waschtl904/primzahlen-pinnwand/blob/40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b/versuch5_theorie.py) · [bestehende Q-Zerlegung](https://github.com/Waschtl904/primzahlen-pinnwand/tree/40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b/pruefung/2026-11-19/q_filter)

Neu ausgeführt wurde nur die Zerlegung von Q=5 für die bestehenden zehn Klassen und die Abstände 6 und 12. Alle 191 Q-Beiträge und die Messzählungen wurden nicht erneut erzeugt. Die Eingangsdateien wurden bytegleich von GitHub übernommen und gegen ihre Git-Blobs sowie die historischen SHA256 geprüft.

Unverändert: Originalcode, Tabellengröße, Reihenabbrüche, Interpolation, Führerklassen, globaler Zufallskeim 0, ursprüngliche globale Musterstichprobe, Q=5-Zulässigkeitsfilter und der abstandsabhängige globale Nenner. Die Familien wurden nachträglich markiert; keine Familie wurde neu beprobt oder separat normiert.

## Auffällige Klasse

Intervall 10^9 < p <= 2*10^9, größere Seite, 10^8,5 <= D < 10^9.
30.717 Muster insgesamt; unveränderte globale Stichprobe von 12.000 Mustern. Es tragen nur Muster ohne Faktor 5 zum expliziten Q=5-Term bei.

| Familie ψ | Beitrag h=6 | Beitrag h=12 | Differenz | oberes Endglied: Differenz | unteres Endglied: Differenz |
|---|---:|---:|---:|---:|---:|
| -4 | 0.089617189195 | -0.138596865513 | -0.228214054708 | -0.066437307612 | -0.161776747096 |
| 8 | 0.074460253335 | -0.115105869020 | -0.189566122356 | -0.049997558895 | -0.139568563461 |
| -8 | 0.075631227875 | -0.116050219731 | -0.191681447606 | -0.052093890170 | -0.139587557436 |

Die Familienanteile am Betrag des Kontrasts sind ungefähr 37,45 %, 31,10 % und 31,45 %. Diese Prozente sind Anteile dieser endlichen Modellsumme, keine empirisch gemessenen Familienanteile.

Endglieder sind hier bereits mit ihren Vorzeichen, dem Koeffizienten, dem gemeinsamen Stichprobenfaktor und dem jeweiligen globalen Nenner verbucht. Das untere Endglied ist also nicht einfach der rohe Wert H am unteren Ende.

| Aufteilung der Differenz | gerade verdrehte Charaktere | ungerade verdrehte Charaktere | Summe |
|---|---:|---:|---:|
| oberes Endglied | -0.441369521595 | 0.272840764919 | -0.168528756676 |
| unteres Endglied | -0.029948433725 | -0.410984434268 | -0.440932867993 |

Das untere Endglied trägt -0,440932867993 bei; das obere -0,168528756676. Insbesondere liefert die ungerade Teilgruppe des unteren Endglieds -0,410984434268. Die ψ-Familie allein bestimmt die Parität nicht: Die Parität des gesamten ursprünglichen Charakters hängt auch vom ungeraden Mustermodul ab. Da χ_5(-1)=+1, ändert die Q=5-Verdrehung diese Parität nicht.

## Koeffizient und übriger Beitrag

Exakt auf der Koeffizientenebene: c_5(6)=-1/3, c_5(12)=+1/3. Für b_5(h)=c_5(h)T_h ergibt die Auswertung:
- T_6 = -0,7191260112145398
- T_12 = -1,1092588627922824
- (T_12+T_6)/3 = -0,6094616246689407.

Für festes Q=5, diese Klasse und dasselbe Zählintervall sind im Originalcode y=x/(5D), die beiden H-Profile, die Parität und die Musterstichprobe unabhängig von h. Zwischen h=6 und h=12 ändern sich c_5, die Mustergewichte und der globale Normierungsnenner. Die Profilfunktion wird nicht zusätzlich mit h verschoben.

Die globalen Nenner sind 33.745,115422239774 für h=6 und 23.697,696945027274 für h=12. Die Zerlegung isoliert keine kausale Wirkung allein der Primzahl 5: Gewichte und Nenner enthalten weiterhin die ursprünglichen lokalen Faktoren.

In der Fokusklasse liegen die tatsächlich verwendeten mittleren Argumente y=x/(5D) ungefähr zwischen 0,2829 und 0,8944. Für die ganze Führerklasse ergeben sich die Intervallendargumente lo/(5D) zwischen 0,2 und 0,63246 sowie hi/(5D) zwischen 0,4 und 1,26492 (Grenzwerte; tatsächliche Muster sind diskret). Diese Bereiche ersetzen nicht die Muster- und Gewichtssumme.

## Alle zehn bestehenden Klassen

| log10(y) Klassenlabel | Δ Familie -4 | Δ Familie 8 | Δ Familie -8 | Δ Q=5 gesamt |
|---:|---:|---:|---:|---:|
| 1.9 | -0.080035400133 | -0.068546675726 | -0.068104378489 | -0.216686454349 |
| 1.4 | -0.074482154343 | -0.063512952028 | -0.061378826158 | -0.199373932529 |
| 0.9 | -0.028235720189 | -0.017668766044 | -0.017366573073 | -0.063271059305 |
| 0.4 | -0.228214054708 | -0.189566122356 | -0.191681447606 | -0.609461624669 |
| -0.1 | 0.176011351062 | 0.141195355120 | 0.141386101950 | 0.458592808133 |
| -0.6 | 0.024526618517 | 0.019791615399 | 0.018659699814 | 0.062977933731 |
| -1.1 | 0.066896913179 | 0.055136816694 | 0.052147049581 | 0.174180779455 |
| -1.6 | 0.000289193323 | -0.001810278305 | -0.000078911511 | -0.001599996494 |
| -2.1 | 0.013652881557 | 0.011198666362 | 0.009942397503 | 0.034793945422 |
| -2.6 | -0.000576033417 | -0.001630957826 | -0.001122647399 | -0.003329638643 |

Die Fokusklasse ist somit keine durchgehend negative Q=5-Regel: Bereits die benachbarte Klasse mit Label -0,1 hat einen positiven Q=5-Kontrast. Die ganze historische Auswahl wird beibehalten.

## Rekonstruktionskontrollen und Grenzen

- Größte Abweichung von den 20 gespeicherten Q=5-Einzelbeiträgen: 1.1102230246251565e-16.
- Größte numerische Abweichung der Summen-/Differenzidentitäten mit T_h: 2.7755575615628914e-17.
- Familien- und Paritätsaufteilungen ergeben die Endgliedbeiträge; die ursprünglichen globalen Nenner werden beibehalten.
- Die kleinen Differenzen kontrollieren die additive Buchführung. Sie sind keine Schranken für Reihenabbruch, Interpolation, Stichproben- oder Modellfehler.
- Es handelt sich um eine erneute Auswertung desselben Modellcodes, nicht um eine unabhängige Implementierung der ursprünglichen Theorie.
- Weder die Familien- noch die Endgliedbeiträge sind separat empirisch gemessen. Der nichtquadratische Rest bleibt offen.

## Paket und Reproduktion

`output/q5_family_endpoints.csv` enthält 60 Zeilen (10 Klassen × 2 Abstände × 3 Familien), mit Musterzahlen, tatsächlich verwendeten Stichprobenzahlen, Paritäten, globalen Nennern, Gewichten, Endgliedern und Argumentbereichen. `output/q5_family_results.json` enthält dieselben Daten und die Kontraste.

Nach Entpacken mit Python und NumPy: `python decompose_q5.py`. Die drei unveränderten Eingangskopien liegen unter `source/`. Die Laufzeit betrug hier rund 28 Sekunden. Der Aufruf wiederholt ausschließlich die endliche Q=5-Modellauswertung und überschreibt ihre Ausgaben im Paketordner.

`MANIFEST.json` bindet alle Paketdateien außer sich selbst. Keine Dateien oder Artefakte wurden in das GitHub-Repository geschrieben.
