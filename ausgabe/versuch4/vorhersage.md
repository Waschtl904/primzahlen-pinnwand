# Versuch 4: Wann gilt −K/2? – Festlegung vor der Messung

Geschrieben am 17.11.2026, bevor für die Abstände 12 und 36 ein Wert über 10⁹ erzeugt wurde. Dieser Stand wird vor dem
Zähllauf auf GitHub hochgeladen (Zweig `versuch-3-abstandsregel`); der Zeitpunkt des Hochladens ist dort festgehalten.

## Frage

Die Vermutung „Quadratpartner“ sagt für jedes Muster eine Schlagseite von −K/2 voraus (mal Gewicht des Musters, F5.1).
In Versuch 3 lag die Steigung „gemessen gegen vorhergesagt“ bis 10⁸ bei 0,88, darüber bei 1,02. Wann gilt −K/2, und wann
schwächt sich die Schlagseite ab?

## Größen, an einem Beispiel

Ein Zählabschnitt ist (lo, 2·lo]; als seine Zählgrenze gilt x = lo·√2. Für den Testabschnitt (10⁹, 2·10⁹] ist x = 1,41·10⁹.

- Führer d eines Musters: die Zahl, deren Reste das Muster abfragt. Beispiel: d = 5·7·4 = 140.
- y = x/d. Für d = 140 im Testabschnitt: y ≈ 10⁷ (ein grobes Muster). Für d ≈ 1,4·10⁹: y ≈ 1.
- Führerklasse: alle Muster mit Führer in einer halben Zehnerpotenz, von 10^0,5 bis 10^14 (27 Klassen, alle 3·2²¹ Muster).
- Einheit E = N/√x, mit N = Zahl der Paare im Abschnitt. Im Test etwa 5,92 Mio/37.600 ≈ 157.
- b = gewichteter Messwert (F5.1) der Muster einer Führerklasse, geteilt durch E.
- k = ΔK/E, mit ΔK = Zahl der Fast-Paare des Abschnitts. Ohne Abschwächung wäre b = −k/2 in jeder Klasse.
- Verhältnis = Messwert / (−ΔK/2). Zielwert 1.

## Was die alten Daten zeigten (Erkundung, kein Test)

Quelle: `erkundung.md`, erzeugt von `versuch4_erkunden.py` und `versuch4_modell.py` aus den schon ausgewerteten Zählungen
(Abstände 2, 4, 6 und alle Primzahlen bis 5·10¹¹, 11 Zählabschnitte über 10⁸).

1. **Fernfeld.** Für d ≤ x/25 ist das Verhältnis mit 1 vereinbar: 0,980 ± 0,021 (Zwillinge, größere Zahl), 0,964 ± 0,027
   (Cousins, kleinere), 1,012 ± 0,034 und 0,959 ± 0,047 (Sechser-Paare), 0,994 ± 0,010 (alle Primzahlen). Fehler im
   Münzwurf-Modell.
2. **Übergang.** Zwischen d ≈ x/8 und d ≈ 400·x weicht b stark von −k/2 ab, und zwar auch auf Seiten ohne Fast-Paare.
   Bei d ≈ x steht ein Ausschlag von etwa −1,1 E, der nicht von K abhängt; danach wechselt das Vorzeichen, und b klingt ab.
3. **Ordnende Größe.** In y fallen die Profile der Abschnitte (10⁸, 2·10⁸], (10⁹, 2·10⁹], (10¹⁰, 2·10¹⁰], (10¹¹, 2·10¹¹]
   zusammen (Quadratsummen 11 bis 32 bei 24 Freiheitsgraden für die sechs Paarseiten). In u = log d / log x passen der
   unterste und der oberste Abschnitt schlechter zusammen: Quadratsumme 446 gegen 59 bei 48 Werten (Näherung mit
   Interpolation). Die Abschwächung hängt also mit der Feinheit zusammen, aber über y = x/d, nicht über u.
4. **Abhängigkeit vom Abstand.** Sechser-Paare und alle Primzahlen haben im Übergang dieselbe Form. Zwillinge und Cousins
   haben eine andere, um etwa log 3 verschobene. Deutung: Bei h = 2 und h = 4 ist der Rest mod 3 jeder Paarzahl erzwungen,
   bei durch 3 teilbarem h nicht. Deshalb gilt das Modell unten nur für durch 3 teilbare Abstände.
5. **Ungeklärt.** Größere Cousin-Zahl im Fernfeld: Mittel von b = +0,059 ± 0,016 statt 0.

Die Abschwächung bis 10⁸ aus Versuch 3 erklärt sich damit so: Die Hauptfamilie reicht bis d = 10⁶. Bei kleinem x liegt ein
Teil davon nicht mehr im Fernfeld (für x = 10⁷ ist x/25 = 4·10⁵). Das ist eine Erklärung im Nachhinein.

## Modell (aus den alten Daten, eingefroren in `modell.json`)

Für durch 3 teilbare Abstände, je Klasse von y:

    b(y) = Rand(y) − ½ · k · Anteil(y)

Rand und Anteil sind an den Sechser-Paaren angepasst (größere und kleinere Zahl, Abschnitte (10⁸, 2·10⁸], (10¹⁰, 2·10¹⁰],
(10¹¹, 2·10¹¹]). Der Abschnitt (10⁹, 2·10⁹] der Sechser-Paare blieb heraus, weil dort dieselben Primzahlen vorkommen wie im Test.

| log₁₀ y | Führer d im Test etwa | Rand | Anteil |
|---|---|---|---|
| ab 1,40 (Fernfeld) | unter 10⁸ | 0 | 1 |
| 0,90 | 1,8·10⁸ | 0,06 ± 0,13 | 1,52 ± 0,34 |
| 0,40 | 5,6·10⁸ | 0,29 ± 0,11 | 1,21 ± 0,29 |
| −0,10 | 1,8·10⁹ | −1,09 ± 0,10 | 0,00 ± 0,26 |
| −0,60 | 5,6·10⁹ | 0,12 ± 0,08 | −0,64 ± 0,23 |
| −1,10 | 1,8·10¹⁰ | −0,03 ± 0,07 | −0,86 ± 0,20 |
| −1,60 | 5,6·10¹⁰ | 0,23 ± 0,07 | −0,24 ± 0,18 |
| −2,10 | 1,8·10¹¹ | −0,04 ± 0,06 | −0,35 ± 0,17 |
| −2,60 | 5,6·10¹¹ | 0,01 ± 0,06 | −0,18 ± 0,15 |

Rand und Anteil einer Klasse sind stark miteinander verknüpft (sie stammen aus nur zwei Werten von k, 0,58 und 0,96);
die Toleranz einer Vorhersage wird deshalb mit der vollen Kovarianz aus `modell.json` gerechnet.

## Test

Abschnitt 10⁹ < p ≤ 2·10⁹, Abstände 12 und 36, in 40 Blöcken von 2,5·10⁷. Programm: `versuch4_zaehlen.py 1e9 12,36 ROHDATENORDNER`,
Auswertung: `versuch4_auswerten.py`. Beide Programme liegen in diesem Stand vor und werden nach dem Hochladen nicht mehr geändert.

Fast-Paare im Testabschnitt (gezählt ohne Primzahlpaare, in Sekunden):

| Seite | ΔK | −ΔK/2 | k (mit N ≈ 5,92 Mio) |
|---|---|---|---|
| 12, größere Zahl | 248 | −124,0 | etwa 1,57 |
| 12, kleinere Zahl | 179 | −89,5 | etwa 1,14 |
| 36, kleinere Zahl | 133 | −66,5 | etwa 0,84 |
| 36, größere Zahl | 0 | 0 | 0 (Nullseite) |

### Kriterium 1: Fernfeld (15 Führerklassen, 42.654 Muster)

Fernfeld heißt hier: alle Führerklassen, deren Mitte bei höchstens x/25 liegt. Im Test sind das die Muster mit d < 10⁸.

Vorhersage: Verhältnis 1 für die drei Seiten mit Fast-Paaren, einzeln und gemeinsam (Steigung durch den Ursprung).
Für die Nullseite: Mittel von b gleich 0.

Fehler: aus der Streuung der 40 Zählblöcke um ihren erwarteten Anteil (bei Seiten mit Fast-Paaren: Anteil des Blocks an ΔK).
Dieser Fehler enthält die Abhängigkeiten zwischen den Seiten und zwischen den Mustern. Der Fehler im Münzwurf-Modell wird
daneben angegeben, entscheidet aber nicht.

| Abstand vom Sollwert | Urteil |
|---|---|
| höchstens 2 Blockfehler | vereinbar |
| über 2 bis 3 | unentschieden |
| über 3 | spricht dagegen |

Erwartete Trennschärfe (Fehler im Münzwurf-Modell, aus den Sechser-Paaren desselben Abschnitts geschätzt): ± 0,09, ± 0,13,
± 0,17 für die drei Seiten; in der Probe mit Abstand 6 waren die Blockfehler etwa so groß wie diese Modellfehler.
Der Test kann also 1 von 0 trennen, aber nicht 1 von 0,88.

### Kriterium 2: Übergang (8 Führerklassen, d von 10⁸ bis 10¹², Klassenmitten von x/8 bis 400·x)

Vorhersage je Seite und Klasse: b = Rand − ½·k·Anteil mit dem gemessenen N und dem gezählten ΔK. Ungefähre Werte
(mit N ≈ 5,92 Mio; ± ist die Toleranz des Modells, der Messfehler kommt hinzu):

| log₁₀ y | 12, größere | 12, kleinere | 36, kleinere | 36, größere (Nullseite) |
|---|---|---|---|---|
| 0,90 | −1,14 ± 0,15 | −0,81 ± 0,08 | −0,59 ± 0,04 | +0,06 ± 0,13 |
| 0,40 | −0,65 ± 0,13 | −0,39 ± 0,07 | −0,21 ± 0,03 | +0,29 ± 0,11 |
| −0,10 | −1,09 ± 0,11 | −1,09 ± 0,06 | −1,09 ± 0,03 | −1,09 ± 0,10 |
| −0,60 | +0,62 ± 0,10 | +0,48 ± 0,05 | +0,38 ± 0,03 | +0,12 ± 0,08 |
| −1,10 | +0,64 ± 0,09 | +0,46 ± 0,05 | +0,33 ± 0,02 | −0,03 ± 0,07 |
| −1,60 | +0,42 ± 0,08 | +0,36 ± 0,04 | +0,33 ± 0,02 | +0,23 ± 0,07 |
| −2,10 | +0,24 ± 0,07 | +0,16 ± 0,04 | +0,11 ± 0,02 | −0,04 ± 0,06 |
| −2,60 | +0,15 ± 0,07 | +0,11 ± 0,04 | +0,09 ± 0,02 | +0,01 ± 0,06 |

Prüfgröße je Seite: Quadratsumme der 8 Abweichungen, jede geteilt durch die Wurzel aus (Messfehler im Münzwurf-Modell)² +
(Toleranz des Modells)².

| Quadratsumme (8 Werte) | Urteil |
|---|---|
| höchstens 20,09 (Wahrscheinlichkeit über 1 %) | vereinbar |
| über 20,09 bis 26,12 | unentschieden |
| über 26,12 (Wahrscheinlichkeit unter 0,1 %) | spricht dagegen |

Zum Vergleich werden zwei einfachere Lesarten mit denselben Werten gerechnet: „−k/2 gilt überall“ und „b = 0“.
Das Modell ist nur dann ein Gewinn, wenn es deutlich besser passt als beide.

### Was die Aussagen widerlegen würde

- „−K/2 gilt im Fernfeld“: ein Verhältnis, das mehr als 3 Blockfehler neben 1 liegt, bei einer Seite oder gemeinsam.
- „Die Abstandsregel gilt“: ein Mittel der Nullseite 36 (größere Zahl) im Fernfeld mehr als 3 Blockfehler neben 0.
- „Der Übergang hängt nur von y und k ab, für jeden durch 3 teilbaren Abstand gleich“: eine Quadratsumme über 26,12 bei
  einer der vier Seiten. Die schärfste Einzelaussage: Auch die Nullseite zeigt bei d ≈ x den Ausschlag −1,09 ± 0,10.

### Nebenfrage (nicht entscheidend)

Zeigt die Nullseite 36 im Fernfeld 0 oder einen kleinen positiven Wert wie die größere Cousin-Zahl (+0,06)? Der erwartete
Fehler ist etwa 0,07; der Test kann das nicht entscheiden. Der Wert wird nur berichtet.

## Was vor dem Test bekannt war

- Abstände 12 und 36 bis 10⁹: nur die Hauptfamilie (d ≤ 10⁶, also Fernfeld), aus Versuch 3. Kein Wert über 10⁹, kein Wert
  für feinere Muster.
- Abstände 2, 4, 6 und alle Primzahlen: alles bis 5·10¹¹, auch der Abschnitt (10⁹, 2·10⁹].
- Probelauf des Zählprogramms: nur Abstand 6 im Abschnitt (10⁸, 2·10⁸] (alte Daten). Er stimmt Fach für Fach mit
  `quadratpartner.c` überein (6 Felder zu je 8.388.608 Fächern für h = 2, 4, 6), die Klassenwerte stimmen mit
  `versuch4_erkunden.py` auf 6 Stellen. Ein erster Probelauf brach am Abgleich ab: Abstand 6 wurde doppelt gezählt, weil er
  zugleich gemessen und abgeglichen wurde. Der Fehler lag im Abgleich, nicht in den Messsummen; er ist behoben.
- Probe der Auswertung: Abstand 6 im Testabschnitt (10⁹, 2·10⁹] (alte Daten, aus der Anpassung des Modells herausgehalten),
  mit einer Kopie von `versuch4_auswerten.py`, in der nur die Namen der Seiten ersetzt sind. Ergebnis (`probe_h6/ergebnis.md`):
  Fernfeld 0,833 ± 0,134 und 0,800 ± 0,199 (Blockfehler); Übergang Quadratsummen 12,4 und 9,5 bei 8 Werten, gegen
  „−k/2 überall“ 1.412 und 917, gegen null 461 und 428. Auch dieser Zähllauf stimmt Fach für Fach mit `quadratpartner.c` überein.
  Das ist kein Test, weil diese Zählung schon bekannt war; es zeigt, dass die Auswertung läuft und was sie bei Abstand 6 ergibt.

## Einschränkungen

- Die vier Seiten stammen aus denselben Primzahlen und sind nicht unabhängig. Die vier Urteile zu Kriterium 2 sind deshalb
  keine vier unabhängigen Tests; auch die Toleranz des Modells ist allen Seiten gemeinsam.
- Kriterium 2 stützt sich auf das Münzwurf-Modell (F5.2), das nicht bewiesen ist. Die Schwellen 20,09 und 26,12 sind die
  einer Chi-Quadrat-Verteilung und gelten nur näherungsweise.
- Das Modell ist an einem einzigen Abstand (h = 6) angepasst, mit nur zwei Werten von k. Für k = 1,57 und k = 0 wird über
  diesen Bereich hinaus verlängert; dort ist die Toleranz entsprechend größer.
- 40 Blöcke: Der Blockfehler ist selbst auf etwa ein Neuntel unsicher.
- Ein Testabschnitt, zwei Abstände. Ein Bestehen ist kein Beweis.

## Einordnung

Dass Summen reeller Charaktere ihr Verhalten ändern, wenn Führer und Zählgrenze gleich groß werden, ist für Summen über alle
ungeraden Zahlen bekannt: Conrey, Farmer und Soundararajan, „Transition mean values of real characters“
(https://arxiv.org/abs/math/9903197). Sind dort die beiden Längen sehr verschieden, kommt der Hauptterm von den Quadratzahlen;
sind sie vergleichbar, steht an seiner Stelle eine nicht glatte Funktion des Verhältnisses beider Längen. Das ist verwandt, aber nicht dasselbe: Hier wird über Primzahlpaare
summiert, und die Führer sind Produkte aus 21 festen Primzahlen. Ob sich das Profil hier aus jener Arbeit herleiten lässt,
ist nicht geprüft.
