# Versuch 5 – unabhängige Gegenprüfung

18. November 2026 · ChatGPT/Codex

Geprüfter Stand: [PR #5](https://github.com/Waschtl904/primzahlen-pinnwand/pull/5), Commit `2666c8afaa382ddcf1ce82d65b511cb6fece1f47`.
Vorabstand: `3dbd65ef9a61321a5243e46a70f39f4e3714a4ff`.

## Urteil

Die neue Übergangsrechnung besteht die vorab dokumentierten Kriterien für die Abstände 18, 24 und 30 im Abschnitt 10⁹ < p ≤ 2·10⁹. Ihre Verbesserung gegenüber dem Modell aus Versuch 4 bleibt bei einheitlicher Fehlerdefinition deutlich. Die unabhängigen Nachrechnungen haben im geprüften Umfang keinen blockierenden numerischen Fehler ergeben.

Die Hauptheuristik ist algebraisch plausibel. Die Übertragung der Charakterformel auf das endliche gewichtete Musterensemble und auf Primzahlpaare bleibt unbewiesen. Ein allgemeiner Gültigkeitsnachweis, eine geeichte statistische Signifikanz und die Neuheit der speziellen Paarformel sind damit nicht festgestellt.

## 1. Herkunft und vorab festgelegter Stand

Die 35 für die Prüfung lokal übernommenen Text- und NPZ-Dateien wurden gegen ihre Git-Blob-Hashes am Ergebniscommit geprüft. Das Diagramm wurde aus dem vom Nutzer gelieferten Bild betrachtet; es wurde nicht nochmals aus GitHub heruntergeladen.

Die Git-Historie enthält die Festlegung als eigenen Commit vom 18.11.2026, 06:22:07 UTC, und die Ergebnisse als direkten Nachfolger vom selben Tag, 06:30:37 UTC. Zwischen diesen beiden Commits sind die Festlegung, `vorhersage.json`, `versuch5_theorie.py`, `versuch5_zaehlen.py` und `versuch5_auswerten.py` unverändert. Getrennte dokumentierte Stände sind damit überprüft. Der vom Verfasser genannte Beginn der lokalen Testzählung ist durch die Commit-Historie allein nicht unabhängig belegt.

Keine Originaldatei und kein GitHub-Stand wurde durch diese Prüfung verändert. PR #5 wurde nicht gemergt.

## 2. Unabhängig bestätigte Zahlen

### Zählung

Ein eigener Python-Siebweg, eine eigene Gewichtung/Walsh-Auswertung und SymPy-Primalitätsprüfungen bestätigen:

- 120 Block-Paarzahlen exakt;
- 240 Block-Fast-Paarzahlen exakt;
- 240 gewichtete Hauptfamilienwerte für d ≤ 10⁶, größte Differenz 1,51·10⁻¹⁴;
- die zwölf vollständigen Summen der beiden Führerklassen 10⁸ ≤ d < 10^8,5 und 10^8,5 ≤ d < 10⁹ im ersten Zählblock, größte Differenz 5,24·10⁻¹⁰.

Ein zusätzlicher eigener C-Siebweg bestätigt ebenfalls alle 120 Block-Paarzahlen.

| Abstand | Paarzahl | Fast-Paare, größere Seite | Fast-Paare, kleinere Seite |
|---|---:|---:|---:|
| 18 | 5.927.648 | 208 | 250 |
| 24 | 5.926.373 | 143 | 93 |
| 30 | 7.902.096 | 178 | 188 |

**Grenze:** Für die feinen Muster der übrigen 39 Blöcke erfolgte keine unabhängige Neuzählung. Die vollständige statistische Auswertung dieser Klassen wurde aus den gelieferten Blockaggregaten reproduziert.

### Auswertung

Ein unabhängiges Skript ohne Import der Projektmodule besteht 255 Zahlenvergleiche; größte absolute Differenz 1,82·10⁻¹².

| Prüfgröße | Nachgerechnet |
|---|---:|
| A1, auffällige Klasse | 5,3593748250 |
| A2, gemeinsames Mittel ± Blockfehler | −0,0084764575 ± 0,0768821359 |
| B1, ganzer Übergang | 43,3286628226 |
| B2, Klassenmittel | 5,5512977522 |
| B3, größte Seitenquadratsumme | 15,6211192768 |
| C1, Fernfeldrand | 9,7471173982 |
| C2, tiefes Fernfeld | 1,0195639831 ± 0,1028307740 |

Auch das mitgelieferte `versuch5_pruefen.py` wurde ausgeführt: neuer und alter Transformationsweg stimmen in vier Fällen überein; 6.480 Blocksummen aus Versuch 4 sowie Paar- und Fast-Paarzahlen sind bestätigt. Der numerische Selbsttest von `versuch5_theorie.py` wurde ausgeführt; er zeigt die erwarteten kleinen Abbruchfehler der endlichen Reihen. Er beweist keine Fehlerhülle von 0,02 für sämtliche Vorhersagen.

Die gesamte Vorhersagetafel wurde hier nicht durch eine zweite, unabhängig implementierte Theorie-Numerik neu erzeugt. Geprüft wurden die algebraische Struktur, die ausführbare Implementierung, ausgewählte Identitäten und die Auswertung der eingefrorenen Vorhersagen.

## 3. Vergleich mit einheitlichen Fehlern

Die neue Rechnung erhält in den festgelegten Kriterien eine zusätzliche Toleranz von 0,02 in quadratischer Addition. Die Vergleichsmodelle werden mit reinen Blockfehlern ausgewertet. Für den direkten Vergleich sollten daher diese Werte verwendet werden:

| Bereich | Neue Rechnung, reine Blockfehler | Modell aus Versuch 4, reine Blockfehler |
|---|---:|---:|
| Auffällige Klasse | 5,5989 | 49,8056 |
| Ganzer Übergang | **51,9809** | **161,4953** |

Die Formulierung „43,3 gegen 161,5“ mischt unterschiedliche Nenner. Der Vorteil der neuen Rechnung bleibt nach der Korrektur bestehen.

Eine nachträgliche Robustheitskontrolle ohne jede zusätzliche 0,02-Toleranz ergibt weiterhin das Gesamturteil „vereinbar“ nach der dokumentierten Entscheidungsregel: A1=5,60, B1=51,98, B2=8,35; B3=21,04 liegt unter der Ablehnungsschwelle 26,12. Diese Kontrolle ist ausdrücklich kein nachträglich umdefinierter Haupttest.

## 4. Konkrete Berichtigungen

### Mathematische Darstellung

1. **Führer 1000:** Für einen primitiven reellen Dirichlet-Charakter ist 1000 kein möglicher Führer. Ein gültiges und einfaches Beispiel ist χ(n)=(−8/n), Führer 8: Die volle Periodensumme ist 0, die Summe bis 4 ist 2. Die im Programm tatsächlich erzeugten Führer sind davon nicht betroffen.
2. **Pólyas Formel an ganzen Endpunkten:** Die unendliche Fourierreihe liefert dort die symmetrische Summe. Links muss stehen `Σ_(n<x) χ(n) + ½·1_(x ganzzahlig)·χ(x)`. Beispielsweise ist für den Legendre-Charakter modulo 5 bei x=1 die gewöhnliche Summe 1, die rechte Fourierreihe aber 1/2. Außerhalb ganzzahliger Endpunkte besteht dieser Unterschied nicht. Der zitierte Primärtext gibt seine abgeschnittene Formel mit einem Fehlerterm an.
3. **Veralteter Programmkommentar:** Im Kopf von `versuch5_theorie.py` wird noch eine Korrektur mit `(k_tatsächlich−k_erwartet)/2` behauptet. Der ausgeführte Code und die Festlegung verwenden sie nicht. Der Kommentar muss als veraltet berichtigt werden; die eingefrorene Vorhersage darf nicht nachträglich geändert werden.
4. **Parität:** H muss den jeweiligen Charakter einschließlich seiner Parität kennzeichnen. Der positive Führer allein unterscheidet beispielsweise χ₈ und χ₋₈ nicht. Die Implementierung berücksichtigt die Parität beim Twist korrekt.

Für den Faktor D/φ(D), die lokalen Koeffizienten, die Entkopplung mit Π√(1−c_l²), den Faktor 2 bei K/E und den Fernfeldwert −0,4925857155 wurde kein algebraischer Widerspruch gefunden. Das Weglassen der Nichtquadratterme im endlichen Ensemble bleibt der zentrale heuristische Schritt.

### Fehlerangaben und Aussageumfang

- Die Toleranz 0,02 ist aus Einstellungs- und Keimvergleichen abgeleitet. Sie ist weder eine bewiesene Fehlerschranke noch eine kalibrierte Standardabweichung. Die quadratische Addition ist eine Auswertekonvention.
- „+0,068 ± 0,028 entspricht 2,0 Fehlern“ verwendet im Quotienten zusätzlich 0,02. Mit reinen Blockfehlern sind es 2,42. Der größte Einzelrest, h=30, größere Seite, log₁₀y=−1,60, beträgt 4,17 reine Blockfehler oder 3,57 mit Toleranz. Die jeweilige Definition muss ausdrücklich dabeistehen.
- B3 besitzt in der Festlegungstabelle nur eine Ablehnungsschwelle. Präzise lautet der Befund: „B3 liefert keinen Ablehnungsgrund.“ Der zusätzliche Vereinbarkeitsbereich im Code beeinflusst das vorliegende Gesamturteil nicht.
- Die gemeinsame Blockauswertung berücksichtigt Seitenabhängigkeiten für Mittelwerte, nicht sämtliche Seitenkontraste und Klassenkorrelationen. Eine zusätzliche nachträgliche volle 6×6-/8×8-Kovarianzdiagnostik ergibt hier keinen neuen Widerspruch; sie bleibt von Blockannahmen abhängig. Details stehen in `stats/BERICHT.md`.
- Der Blockfehler kann neben zufallsartig gedeuteten Resten auch einen deterministischen Verlauf des Profils über p enthalten. Sein Anteil wurde nicht bestimmt. Kleine Erkundungsquadratsummen beweisen daher keine konservative Fehlerkalibrierung.

## 5. Erwartete und tatsächlich gezählte Fast-Paare

Die neue Rechnung verwendet die erwartete Dichte der Fast-Paare. Das ist eine inhaltliche Änderung gegenüber einer wörtlich auf der tatsächlich gezählten Zahl beruhenden Vorhersage −K/2.

Der neue Fernfeldtest trennt beide Lesarten nicht: 1,020 ± 0,103 mit erwartetem K und 0,993 ± 0,100 mit tatsächlich gezähltem K. Die entsprechende Erkundung ist kein unabhängiger Beleg dafür, dass nur die erste Lesart richtig sei. Beide Aussagen sollten künftig getrennt bezeichnet werden.

## 6. Literaturanschluss und nächster sinnvoller Test

Ein enger Literaturanschluss sind **Murmurations von Dirichlet-Charakteren**: oszillierende Mittelwerte von Charakteren an Primzahlen in Abhängigkeit vom Verhältnis zwischen Primzahlgröße und Führer.

- Lee, Oliver, Pozdnyakov: [Murmurations of Dirichlet Characters](https://arxiv.org/html/2307.00256v3), insbesondere Einleitung und Theorem 1.2. Dort werden verwandte Charakter-Primzahl-Mittel behandelt; der reelle Fall verwendet zusätzliche Voraussetzungen und eine andere Familienmittelung.
- Cowan: [Murmurations and ratios conjectures](https://arxiv.org/abs/2408.12723), unter anderem primitive quadratische Charaktere unter GRH.
- Granville, Soundararajan: [Large character sums: Pretentious characters and the Pólya–Vinogradov theorem](https://arxiv.org/pdf/math/0503113), Abschnitt 2 zur Fourierentwicklung.

Dieser Anschluss macht die Interpretation der beobachteten Übergänge konkreter. Eine Gleichheit dieser Formeln mit der hier verwendeten endlichen, entkoppelten Primzahlpaarformel wurde nicht nachgewiesen; weder Neuheit noch fehlende Neuheit wird behauptet.

Als nächste unabhängige Probe ist ein für diese Profilanalyse bislang unbenutzter Zahlenabschnitt mit unveränderter Formel sinnvoller als weitere Anpassungen im bekannten Abschnitt. Vorher sollten die numerische Toleranz, die blockweisen erwarteten Modellinkremente und wenige gemeinsame Prüfgrößen feststehen. Eine getrennte Frage ist, ob die Residuen systematisch mit K_tatsächlich−K_erwartet zusammenhängen.

## Inhalt des Prüfarchivs

`stats/` enthält die unabhängige Auswertung, Zahlenvergleiche und Kovarianzdiagnostik; `counts/` enthält die unabhängigen Siebe, Summen und den begrenzten Zählbericht; `derivation/checks.json` dokumentiert die kleine Fourier-Gegenrechnung. `repo/` enthält ausschließlich die für diese Nachrechnungen benötigten Eingabedaten aus dem geprüften Stand. Die vollständigen Projektquellen bleiben über den angegebenen Commit erreichbar. Ein Manifest verzeichnet die Eingabe- und Prüfdateihashes.
