# Versuch 3: die Abstandsregel – Festlegung vor der Messung

Geschrieben am 17.11.2026, bevor für die neuen Abstände ein Messwert erzeugt wurde. Dieser Stand wird vor dem Zähllauf
auf GitHub hochgeladen (Zweig `versuch-3-abstandsregel`); der Zeitpunkt des Hochladens ist dort festgehalten.

## Frage

Bei welchem Abstand h zeigt welche Zahl eines Primzahlpaares (p, p + h) eine Schlagseite?
Paare heißen hier: p und p + h prim, dazwischen dürfen weitere Primzahlen liegen (wie bei den Sechser-Paaren).

## Regel

Die Vermutung „Quadratpartner“ (F3.5) macht die Schlagseite an Fast-Paaren fest: (q² − h, q²) für die größere Zahl,
(q², q² + h) für die kleinere. Für Primzahlen q > 3 gilt (bewiesen, elementar):

| Bedingung | Folge | Seite ohne Schlagseite |
|---|---|---|
| h ≡ 1 mod 3 | 3 teilt q² − h | größere Zahl |
| h ≡ 2 mod 3 | 3 teilt q² + h | kleinere Zahl |
| h = a² | q² − h = (q − a)(q + a) | größere Zahl |

Für gerades h: Rest 2 mod 6 nur die größere Zahl, Rest 4 mod 6 nur die kleinere, Rest 0 mod 6 beide – außer h ist eine
Quadratzahl (36, 144, 324, …), dann nur die kleinere. Einzelne Ausnahmen mit q = a + 1 oder q² − h = 3 liegen unter 100.

Bewiesen ist nur, dass in den genannten Fällen kein Fast-Paar existiert. Dass es sonst unendlich viele gibt, ist unbewiesen
(Bateman–Horn-Vermutung). Dass Fast-Paare eine Schlagseite der Größe −K/2 erzeugen, ist die Vermutung selbst.

## Vorhersagen

Erzeugt von `abstandsregel_vorhersage.py` ohne Zählung von Primzahlpaaren (nur Fast-Paare gezählt). Werte für den gewichteten
Messwert F5.1 in der Hauptfamilie (6.222 Muster, Führer bis 10⁶), einschließlich der Korrektur F5.7. Genaue Zahlen: `vorhersage.json`.

| h | h mod 6 | größere Zahl bis 10⁸ | größere Zahl, 10⁸ bis 10⁹ | kleinere Zahl bis 10⁸ | kleinere Zahl, 10⁸ bis 10⁹ | Grund für die Null |
|---|---|---|---|---|---|---|
| 2 | 2 | −126,9 | −197,0 | 0 | 0 | 3 teilt q² + h |
| 4 | 4 | 0 | 0 | −89,6 | −122,0 | 3 teilt q² − h; q² − h = (q − 2)(q + 2) |
| 6 | 0 | −99,4 | −145,0 | −61,6 | −81,0 | – |
| 8 | 2 | −133,9 | −183,5 | 0 | 0 | 3 teilt q² + h |
| 10 | 4 | 0 | 0 | −96,0 | −131,0 | 3 teilt q² − h |
| 12 | 0 | −163,7 | −215,0 | −108,8 | −159,5 | – |
| 14 | 2 | −86,0 | −117,0 | 0 | 0 | 3 teilt q² + h |
| 16 | 4 | 0 | 0 | −79,1 | −116,0 | 3 teilt q² − h; q² − h = (q − 4)(q + 4) |
| 18 | 0 | −126,3 | −192,0 | −162,6 | −224,0 | – |
| 20 | 2 | −167,1 | −228,5 | 0 | 0 | 3 teilt q² + h |
| 22 | 4 | 0 | 0 | −140,8 | −217,0 | 3 teilt q² − h |
| 24 | 0 | −98,1 | −132,5 | −63,6 | −83,5 | – |
| 26 | 2 | −77,6 | −112,5 | 0 | 0 | 3 teilt q² + h |
| 28 | 4 | 0 | 0 | −168,1 | −224,5 | 3 teilt q² − h |
| 30 | 0 | −110,4 | −144,5 | −114,8 | −155,5 | – |
| 32 | 2 | −134,8 | −177,0 | 0 | 0 | 3 teilt q² + h |
| 34 | 4 | 0 | 0 | −59,8 | −84,5 | 3 teilt q² − h |
| 36 | 0 | 0 | 0 | −90,0 | −120,0 | q² − h = (q − 6)(q + 6) |

## Was vor der Messung schon bekannt war

- h = 2, 4, 6: alle Werte (Blätter Z1 bis Z6). Diese drei Abstände sind hier keine neuen Daten, nur Abgleich des neuen Zählwegs.
- h = 12 und 36 bis 10⁸: vier Messwerte aus einer Rechnung von außen (ChatGPT): −93,5 ± 12,3 und −146,0 ± 13,2 (h = 12, kleinere
  und größere Zahl), −70,9 ± 11,0 und −7,3 ± 8,7 (h = 36). Die Vorhersagen dort (−108,8; −163,7; −90,0; 0) stimmen mit der Tabelle
  oben überein. Code und Daten dieser Rechnung lagen hier nicht vor.
- Sonst nichts: Für h = 8, 10, 14 bis 34 gibt es noch keine Zählung, und für kein h > 6 eine über 10⁸ hinaus.

## Messung

- Neue Daten: Paare mit 10⁸ < p ≤ 10⁹ für alle 18 Abstände h = 2, 4, …, 36. Dazu der Bereich bis 10⁸ für die 13 Abstände,
  die dort noch niemand angesehen hat (h = 8, 10, 14 bis 34).
- Auswertung unverändert: Hauptfamilie, gewichteter Messwert F5.1, Fehler im Münzwurf-Modell F5.2, Paare mit p > 100.
  Für Primzahlen l, die h teilen, ist nur der Rest 0 verboten; das Mittel des Legendre-Symbols ist dann 0.
- Abgleich des Zählwegs: h = 2, 4, 6 müssen an den Zählständen 10⁸, 2·10⁸, 5·10⁸ und 10⁹ die Werte aus `ergebnis.json` ergeben.

## Wie gelesen wird (festgelegt)

1. Nullseiten (13 Stück, davon 11 neu): gewichtetes Mittel der Messwerte im Bereich 10⁸ bis 10⁹ und Quadratsumme gegen null.
   Erwartet: Mittel bei null, Quadratsumme um 13.
2. Seiten mit Vorhersage (23 Stück, davon 19 neu): Steigung s der gewichteten Ausgleichsgeraden „gemessen = s · vorhergesagt“
   durch den Ursprung, im Bereich 10⁸ bis 10⁹. Erwartet: s = 1. Ohne Effekt wäre s = 0. Dazu die Quadratsumme gegen die Vorhersage (um 23).
3. Gegen die Regel spräche: Mittel der Nullseiten mehr als 3 Fehler neben null, oder s mehr als 3 Fehler neben 1.
4. Schärfste Einzelprobe: h = 36, größere Zahl. Dort wirkt nur der algebraische Grund, nicht die Teilbarkeit durch 3.
   Daneben h = 12 und 36 im neuen Bereich, wie von außen vorgeschlagen.

Alle Fehler gelten im Münzwurf-Modell. Die 36 Seiten sind nicht unabhängig (dieselben Primzahlen kommen in Paaren verschiedener
Abstände vor); die zusammengefassten Fehler in 1 und 2 sind deshalb nur ein Anhalt.
