# Versuch 5: Folgeprobe zum Übergang – Festlegung vor der Messung

Geschrieben am 18.11.2026, bevor für die Abstände 18, 24 und 30 ein Wert für Muster mit Führer über 10⁶ erzeugt wurde.
Dieser Stand wird vor dem Zähllauf auf GitHub hochgeladen (Zweig `versuch-5-folgeprobe`). Der Zeitpunkt des Hochladens ist dort
festgehalten; er belegt die Reihenfolge der Stände, nicht den Beginn der Rechnung auf dem eigenen Rechner.

## Frage

In Versuch 4 ist das Modell für den Übergang an einer Führerklasse durchgefallen: d zwischen 10^8,5 und 10⁹, knapp unter der
Zählgrenze (log₁₀ y = 0,40). Dort lagen die Abstände 6, 12 und 36 auf verschiedenen Höhen. Woran liegt das, und lässt es sich
für die Abstände 18, 24 und 30 vorhersagen?

## Was sich seit Versuch 4 geändert hat

An die Stelle des angepassten Modells (zwei Zahlen je Klasse) tritt eine Rechnung ohne angepasste Zahlen:
`versuch5_theorie.py`, Herleitung in `herleitung.md`. Kurz:

- Für alle Primzahlen: b = −2^(1/4)·[√2·H(√2·y) − H(y/√2)], H = 1 − G, mit einer festen Funktion G aus Pólyas Formel für
  Charaktersummen und den Primzahlquadraten.
- Für Paare: dieselbe Funktion, überlagert für die Führer d·Q, mit Gewichten c_Q aus den Legendre-Symbolen des Abstands
  modulo der Primzahlen, die nicht im Muster stecken. Beispiel: χ_5(6) = +1, χ_5(12) = −1 – daher der Unterschied zwischen
  den Abständen 6 und 12 in der auffälligen Klasse.

Die Rechnung ist eine Überschlagsrechnung, kein Beweis.

## Was vor dem Test bekannt war (Erkundung, kein Test)

Quelle: `erkundung.md`. Die Rechnung ist an diesen Daten aufgestellt und geprüft worden; sie enthält keine angepasste Zahl,
aber Entscheidungen, die im Wissen um diese Daten gefallen sind (welche Glieder mitgenommen werden, erwartete statt
tatsächliche Zahl der Fast-Paare).

| Daten | Werte im Übergang | Quadratsumme gegen die Rechnung | gegen „−k/2 überall“ | gegen „b = 0“ |
|---|---|---|---|---|
| Versuch 4: Abstände 2, 4, 6 und alle Primzahlen, vier Abschnitte von 10⁸ bis 2·10¹¹ | 4 × 56 | 35,9 / 49,4 / 40,8 / 36,6 | 10.874 bis 30.409 | 3.890 bis 13.768 |
| neu gezählt: Abstände 6, 12, 36, 42, 48, 54, 60, 66, 72, 90, 96, vier Abschnitte von 10⁸ bis 2·10^9,5 | 4 × 176 | 136,8 / 112,1 / 127,5 / 125,6 | 19.254 bis 28.968 | 5.856 bis 9.153 |

Die auffällige Klasse aus Versuch 4 (Abschnitt (10⁹, 2·10⁹], log₁₀ y = 0,40), Rechnung gegen Messung:

| Seite | Rechnung | gemessen ± Blockfehler | Modell aus Versuch 4 |
|---|---|---|---|
| 6, größere Zahl | −0,21 | −0,21 ± 0,09 | −0,35 |
| 6, kleinere Zahl | −0,05 | −0,08 ± 0,08 | −0,09 |
| 12, größere Zahl | −1,01 | −0,99 ± 0,12 | −0,65 |
| 12, kleinere Zahl | −0,73 | −0,69 ± 0,11 | −0,39 |
| 36, größere Zahl (keine Fast-Paare) | −0,26 | −0,26 ± 0,07 | +0,29 |
| 36, kleinere Zahl | −0,29 | −0,33 ± 0,10 | −0,21 |

Weitere Befunde der Erkundung:

- Rand des Fernfelds (log₁₀ y = 1,90 und 1,40): Die Rechnung passt in allen acht Datensätzen besser als −k/2.
- Erwartete statt tatsächliche Zahl der Fast-Paare: Der Messwert folgt dem Erwartungswert (Abschnitt 3 von `erkundung.md`).
- Zur ungeklärten Auffälligkeit aus Versuch 4 (größere Cousin-Zahl im Fernfeld bei +0,06 statt 0): Die Rechnung sagt für diese
  Seite am Rand des Fernfelds keine Null voraus, sondern +0,08 und +0,12 (Abschnitt (10⁹, 2·10⁹]). Ob das die +0,06 ganz
  erklärt, ist nicht nachgerechnet.

Was nicht bekannt war: Für die Abstände 18, 24 und 30 gibt es bisher nur die Hauptfamilie (d ≤ 10⁶) bis 10⁹ aus Versuch 3.
Kein Wert für feinere Muster, kein Wert über 10⁹. Die Primzahlen des Testabschnitts sind dagegen nicht ungesehen: Für elf
andere Abstände ist derselbe Abschnitt schon ausgewertet. Neu sind die Messwerte, nicht die Primzahlen.

## Test

Abschnitt 10⁹ < p ≤ 2·10⁹, Abstände 18, 24 und 30, in 40 Blöcken von 2,5·10⁷.

    python3 versuch5_zaehlen.py 1e9 18,24,30 test_1e9 40 ROHDATENORDNER
    python3 versuch5_auswerten.py

Beide Programme, `versuch5_theorie.py` und `vorhersage.json` liegen in diesem Stand vor und werden nach dem Hochladen nicht
mehr geändert. Ausgewertet werden die Muster mit 10^0,5 ≤ d < 10¹⁴ (1.459.725 der 6.291.456 erzeugten Muster).

### Vorhersage (`vorhersage.json`, erzeugt von `versuch5_vorhersage.py` ohne Zählung von Primzahlpaaren)

Vorhergesagtes b je Seite und Führerklasse. ΔK: gezählte Fast-Paare im Abschnitt; k erwartet: aus der Rechnung.

| Seite | ΔK | k erwartet | 1,90 | 1,40 | 0,90 | **0,40** | −0,10 | −0,60 | −1,10 | −1,60 | −2,10 | −2,60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 18, größere Zahl | 208 | 1,26 | −0,63 | −0,64 | −0,63 | **−0,71** | −0,97 | 0,43 | 0,45 | 0,30 | 0,18 | 0,11 |
| 18, kleinere Zahl | 250 | 1,53 | −0,81 | −0,83 | −0,57 | **−1,04** | −0,84 | 0,46 | 0,55 | 0,32 | 0,20 | 0,13 |
| 24, größere Zahl | 143 | 0,95 | −0,55 | −0,39 | −0,69 | **−0,21** | −1,08 | 0,39 | 0,33 | 0,31 | 0,10 | 0,10 |
| 24, kleinere Zahl | 93 | 0,60 | −0,24 | −0,36 | −0,38 | **−0,05** | −1,11 | 0,28 | 0,21 | 0,27 | 0,09 | 0,08 |
| 30, größere Zahl | 178 | 0,81 | −0,42 | −0,50 | −0,27 | **−0,43** | −1,11 | 0,32 | 0,31 | 0,28 | 0,13 | 0,10 |
| 30, kleinere Zahl | 188 | 0,86 | −0,38 | −0,37 | −0,36 | **−0,69** | −1,03 | 0,31 | 0,35 | 0,27 | 0,13 | 0,12 |

Spaltenköpfe: log₁₀ y der Klassenmitte. Führer d der Klassen: 10⁷ bis 10^7,5 (1,90), dann je eine halbe Zehnerpotenz weiter
bis 10^11,5 bis 10¹² (−2,60). Die auffällige Klasse 0,40 ist 10^8,5 bis 10⁹.

Drei Aussagen, die man der Tabelle ansieht:

1. Abstand 24 verhält sich wie Abstand 6 (24 = 6·2², dieselben Legendre-Symbole): in der auffälligen Klasse −0,21 und −0,05.
2. Abstand 18 liegt dort tief (−0,71 und −1,04), Abstand 30 dazwischen (−0,43 und −0,69).
3. Das Modell aus Versuch 4 sagt für dieselbe Klasse etwas anderes: etwa −0,47 / −0,63 (18), −0,28 / −0,07 (24),
   −0,19 / −0,22 (30). Bei vier der sechs Seiten liegen beide Vorhersagen 0,24 bis 0,47 auseinander.

### Fehler und Abweichung

- Fehler jedes Messwerts: aus der Streuung der 40 Zählblöcke um den Anteil jedes Blocks an den Paaren.
- Rechengenauigkeit der Vorhersage: 0,02 (Probe mit anderem Zufallskeim und schärferen Einstellungen, `herleitung.md`).
- Abweichung z = (gemessen − vorhergesagt) / √(Blockfehler² + 0,02²).
- Gemeinsame Auswertung: Für das Mittel der sechs Abweichungen einer Klasse wird der Fehler aus den Blockbeiträgen des Mittels
  gerechnet. Er enthält damit die Abhängigkeit zwischen den sechs Seiten, die aus denselben Primzahlen stammen.

### Kriterien

| | Gegenstand | Prüfgröße | vereinbar | spricht dagegen |
|---|---|---|---|---|
| A1 | auffällige Klasse (log₁₀ y = 0,40), sechs Seiten | Quadratsumme der sechs z | bis 16,81 | über 22,46 |
| A2 | auffällige Klasse, gemeinsam | Mittel der sechs Abweichungen in Blockfehlern des Mittels | bis 2 | über 3 |
| B1 | ganzer Übergang (8 Klassen von 0,90 bis −2,60), sechs Seiten | Quadratsumme der 48 z | bis 73,68 | über 84,04 |
| B2 | ganzer Übergang, gemeinsam | je Klasse das Mittel der sechs Abweichungen mit seinem Blockfehler; Quadratsumme der 8 z | bis 20,09 | über 26,12 |
| B3 | ganzer Übergang, je Seite | größte Quadratsumme einer Seite (8 z) | – | über 26,12 |
| C1 | Rand des Fernfelds (1,90 und 1,40), sechs Seiten | Quadratsumme der zwölf z | bis 26,22 | über 32,91 |
| C2 | tiefes Fernfeld (13 Klassen, d < 10⁷, 17.249 Muster), sechs Seiten gemeinsam | Messwert / (−k_erwartet/2), Abstand von 1 in Blockfehlern | bis 2 | über 3 |

Dazwischen: unentschieden. Die Schwellen der Quadratsummen sind die 1-%- und 0,1-%-Punkte der Chi-Quadrat-Verteilung
(6, 48, 8, 12 Werte).

**Gesamturteil zur Rechnung im Übergang:** „dagegen“, wenn eines von A1, A2, B1, B2, B3 „dagegen“ ergibt. „Vereinbar“, wenn
A1, A2, B1 und B2 alle „vereinbar“ ergeben. Sonst „unentschieden“. C1 und C2 werden getrennt berichtet.

Zum Vergleich werden mit denselben Messwerten und Blockfehlern gerechnet: das Modell aus Versuch 4, „−k/2 überall“ und
„b = 0“. Die Rechnung ist nur dann ein Gewinn, wenn sie deutlich besser passt als alle drei.

### Was die Aussagen widerlegen würde

- „Die Rechnung beschreibt die auffällige Klasse“: A1 über 22,46 oder A2 über 3.
- „Die Rechnung beschreibt den Übergang für durch 3 teilbare Abstände“: B1, B2 oder B3 über der Schwelle.
- „Abstand 24 verhält sich wie Abstand 6“: steckt in A und B; Abweichungen dort fallen auf die Seiten des Abstands 24.
- „Im Fernfeld gilt −K/2 mit der erwarteten Zahl der Fast-Paare“: C2 über 3.

### Probe der Auswertung (bekannte Daten, kein Test)

Dieselben Programme, angewandt auf die Abstände 42, 48 und 66 im selben Abschnitt (`probe/probe_ergebnis.md`): A1 = 5,4;
A2 = 0,6; B1 = 37,1; B2 = 8,8; B3 = 10,1; C1 = 10,0; C2: 1,002 ± 0,082. Das zeigt, dass die Auswertung läuft. Es ist kein
Test, weil diese Daten in der Erkundung schon verwendet wurden.

Prüfung des neuen Zählprogramms (`versuch5_pruefen.py`): 6.480 Blocksummen der Abstände 6, 12 und 36 stimmen mit den
Zählblöcken von Versuch 4 überein; die Zählung stimmt für h = 2, 4, 6 Fach für Fach mit `quadratpartner.c` überein
(Abschnitte (10⁸, 2·10⁸] und (10⁹, 2·10⁹]).

## Einschränkungen

- Die Rechnung ist nach Ansicht der Daten für die Abstände 2, 4, 6, 12, 36 und der neun weiteren Abstände entstanden. Sie hat
  keine angepassten Zahlen, aber ihre Form ist nicht unabhängig von diesen Daten. Der Test an 18, 24 und 30 ist der erste,
  bei dem die Vorhersage vor den Messwerten feststand.
- Der Testabschnitt enthält dieselben Primzahlen wie ein Teil der Erkundung. Zufällige Eigenheiten dieses Abschnitts, die
  alle Abstände gemeinsam treffen, kann der Test nicht von der Rechnung trennen.
- Die sechs Seiten sind nicht unabhängig. A2 und B2 berücksichtigen das; A1, B1, B3 und C1 addieren Quadrate, als wären die
  Werte unabhängig. Auch die Klassen untereinander werden als unabhängig behandelt.
- 40 Blöcke: Jeder Blockfehler ist selbst auf etwa ein Neuntel unsicher. Die Chi-Quadrat-Schwellen gelten deshalb nur
  näherungsweise und setzen ausreichend unabhängige Blöcke voraus. In der Erkundung lagen die Quadratsummen mit Blockfehlern
  bei etwa 0,7 je Wert; die Fehler sind also eher zu groß als zu klein angesetzt, der Test damit eher zu milde.
- Ein Abschnitt, drei Abstände, alle durch 3 teilbar. Ein Bestehen ist kein Beweis.
- Neuheit ist nicht geprüft (siehe `herleitung.md`).
