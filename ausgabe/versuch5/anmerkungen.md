# Versuch 5: Anmerkungen nach dem Test

Geschrieben nach der Auswertung. Nichts hiervon war vorab festgelegt; es ändert kein Urteil in `ergebnis.md`.

## Reihenfolge

- Festlegung, Programme und `vorhersage.json`: Commit `3dbd65e`, hochgeladen am 18.11.2026 um 06:22 UTC.
- Testzählung danach (06:22 bis 06:24 UTC), Auswertung mit dem unveränderten `versuch5_auswerten.py`.
- `versuch5_theorie.py`, `versuch5_zaehlen.py`, `versuch5_auswerten.py` und `vorhersage.json` sind seit `3dbd65e` unverändert
  (`git diff 3dbd65e -- <Datei>` ist leer).

## Ergebnis in einem Absatz

Alle sieben Kriterien ergeben „vereinbar“. In der auffälligen Klasse (Führer von 10^8,5 bis 10⁹) liegt die Quadratsumme der
sechs Abweichungen bei 5,4; mit denselben Messwerten und Fehlern ergibt das Modell aus Versuch 4 49,8, „−k/2 überall“ 33,6
und „b = 0“ 198,3. Über den ganzen Übergang: 43,3 bei 48 Werten, gegen 161,5 (Modell aus Versuch 4), 7.429 und 2.454.

## Was am Ergebnis auffällt

1. **Zwei einzelne Werte liegen deutlich neben der Rechnung.**
   - Abstand 30, größere Zahl, Klasse log₁₀ y = −1,60: vorhergesagt 0,28, gemessen 0,42 ± 0,03, das sind 3,6 Fehler.
   - Abstand 18, kleinere Zahl, Klasse log₁₀ y = −0,10: vorhergesagt −0,84, gemessen −1,03 ± 0,06, das sind −2,8 Fehler.
   Von den 60 Werten (zehn Klassen, sechs Seiten) liegen 2 über 2 Fehlern und 14 über 1 Fehler. Bei 60 unabhängigen Werten
   wären etwa 3 und 19 zu erwarten. Ein Wert bei 3,6 ist darunter aber selten. Die Seite „30, größere Zahl“ hat mit 15,6 die
   größte Quadratsumme (Schwelle 26,12).
2. **Die Klasse log₁₀ y = −1,60 liegt in diesem Abschnitt für alle Abstände etwas über der Rechnung.** Im Test: Mittel der sechs
   Abweichungen +0,068 ± 0,028 (2,0 Fehler). Dasselbe zeigt sich nachträglich in den Erkundungsdaten desselben Abschnitts
   (10⁹, 2·10⁹]: elf andere Abstände im Mittel +0,053 (21 von 22 Seiten darüber), die Daten aus Versuch 4 +0,069 (6 von 7).
   In den anderen Abschnitten wechselt das Vorzeichen: −0,025 (10⁸), −0,013 (10^8,5), +0,030 (10^9,5), −0,022 (10¹⁰),
   +0,013 (10¹¹). Das passt zu einer gemeinsamen Eigenheit der Primzahlen dieses Abschnitts, die alle Abstände trifft – die
   Einschränkung, die in der Festlegung steht. Ein Mangel der Rechnung nur bei dieser Zählgrenze ist damit nicht ausgeschlossen.
   Diese Auswertung ist nachträglich und einfach gemittelt (ohne gemeinsamen Blockfehler).
3. **A1 im Test (5,36) und in der Probe (5,37) sind fast gleich.** Das ist Zufall: Die Einzelwerte sind verschieden
   (A2: 0,1 gegen 0,6; B1: 43,3 gegen 37,1), und die Testdatei ist nachweislich neu gezählt (`gegenprobe.md`).

## Was der Test nicht zeigt

- Er prüft drei Abstände in einem Abschnitt. Alle drei sind durch 3 teilbar.
- Die Trennschärfe gegen das Modell aus Versuch 4 kommt vor allem aus zwei Klassen (0,90 und 0,40).
- Die Rechnung bleibt eine Überschlagsrechnung. Bewiesen ist nur Pólyas Entwicklung; der Übergang von den Charaktersummen über
  alle Zahlen zu den Summen über Primzahlpaare ist nicht bewiesen.
- Ob die Formel in der Literatur schon steht, ist nicht geprüft.
- „Erwartete statt tatsächliche Zahl der Fast-Paare“: Im tiefen Fernfeld ergibt der Test 1,020 ± 0,103 (erwartet) und
  0,993 ± 0,100 (tatsächlich). Der Test unterscheidet die beiden Lesarten nicht.

## Berichtigung zur Festlegung

`vorhersage.md` nennt unter „Einschränkungen“ die Abstände „2, 4, 6, 12, 36 und der neun weiteren Abstände“. Richtig sind acht
weitere (42, 48, 54, 60, 66, 72, 90, 96), zusammen 13. Die Festlegung bleibt im alten Wortlaut stehen; Vorhersage und Kriterien
sind nicht betroffen.

## Gegenprobe der Zählung

`versuch5_gegenprobe.py` (nach dem Test geschrieben, zweiter Rechenweg ohne Teile des Zählprogramms): Paare und Fast-Paare
stimmen in allen 40 Blöcken überein; die Zeichensummen der Klassen 0,90 und 0,40 im ersten Block stimmen für alle sechs Seiten
auf 2·10⁻⁹ überein (21.694 und 30.717 einzeln ausmultiplizierte Muster). Einzelheiten in `gegenprobe.md`.
Nicht nachgezählt: die übrigen 39 Blöcke und die übrigen Klassen. Eine Prüfung von außen steht aus.
