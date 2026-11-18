# Cousins und Sechser-Paare bis 5·10¹¹: Festlegung vor der Auswertung

Geschrieben am 17.11.2026, bevor die Zeichensummen der Cousins und Sechser-Paare über 2·10¹¹ hinaus ausgewertet wurden.
Einen Zeitstempel von außen gibt es nicht; der Stand ist ein lokaler Commit vor dem Auswertungslauf.

## Was unverändert übernommen wird

- Musterfamilie: Hauptfamilie, Führer bis 10⁶, 6.222 Muster (F3.1), wie auf den Blättern Z1 bis Z6.
- Messwert: gewichtetes Mittel der entkoppelten Zeichensummen (F5.1), Fehler im Münzwurf-Modell (F5.2).
- Paare zählen, wenn die kleinere Zahl über 100 liegt (F3.2). Fast-Paare ab q = 11 (F3.3).
- Programm: `quadratpartner_auswerten.py` mit der Grenze 5·10¹¹ statt 2·10¹¹ für die Abstände 4 und 6. Sonst nichts.

## Vorhersagen −K/2 (aus der Zahl der Fast-Paare, ohne Zähldaten gerechnet)

| Fall | K bis 2·10¹¹ | K bis 5·10¹¹ | Vorhersage bis 5·10¹¹ | Vorhersage für den Zuwachs |
|---|---|---|---|---|
| Cousins, größere Zahl | 0 | 0 | 0 | 0 |
| Cousins, kleinere Zahl | 3.547 | 5.194 | −2.597 | −823,5 |
| Sechser-Paare, größere Zahl | 4.090 | 6.026 | −3.013 | −968 |
| Sechser-Paare, kleinere Zahl | 2.553 | 3.728 | −1.864 | −587,5 |

Die Werte bis 2·10¹¹ sind bekannt und gedruckt (Blatt Z3): 5,5 ± 190,4; −2.065,8 ± 240,4; −1.958,1 ± 349,7; −1.414,8 ± 307,7.
Neu ist also nur der Zuwachs zwischen 2·10¹¹ und 5·10¹¹. Der Wert bis 5·10¹¹ enthält den Wert bis 2·10¹¹.

## Wie gelesen wird

- Zuwachs und sein Fehler wie in F5.6: Δ = β(5·10¹¹) − β(2·10¹¹), σ_Δ = √(σ(5·10¹¹)² − σ(2·10¹¹)²).
- „Bleibt bei null“ heißt hier: weniger als 2 Standardabweichungen im Münzwurf-Modell neben null. Das ist eine Aussage im Modell.
- Erwartete Fehler (aus der Zahl der Paare hochgerechnet): bis 5·10¹¹ etwa 290 und 370 (Cousins), 530 und 470 (Sechser-Paare);
  für den Zuwachs etwa 220, 280, 400 und 350. Der Zuwachs allein kann die Vorhersage also höchstens auf etwa
  3, 2,4 und 1,7 Standardabweichungen von null trennen.

## Gegenprobe der Zähldaten

Die Fächer der Abstände 4 und 6 zwischen 2·10¹¹ und 5·10¹¹ sind bisher nur einmal gezählt. Vor dem Lesen der Ergebnisse
zählt ein zweites, eigenes Sieb (`gegencheck_paare.c`) die Paare und eine Auswahl von Zeichensummen in diesem Abschnitt neu.
Verlangt ist Gleichheit Zahl für Zahl.
