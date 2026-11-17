# Formeln der Primzahlen-Pinnwand

Diese Datei entsteht aus `formelblaetter.py`; dieselben Formeln stehen auf den Formelblättern der Gesamtausgabe. Jede Formel trägt ihren Status, das Programm, das sie benutzt, und die Prüfung in `formeln_pruefen.py`, die sie nachrechnet.

| Status | Bedeutung |
|---|---|
| BEWIESEN | mathematischer Satz oder elementare Rechnung |
| BEKANNT · UNTER ANNAHMEN | Stand der Fachliteratur, gilt nur unter unbewiesenen Annahmen |
| MODELLANNAHME, IM MODELL | Annahme des Münzwurf-Modells oder Folgerung, die nur darin gilt |
| ÜBERSCHLAG | Plausibilitätsrechnung ohne Beweis |
| VERMUTUNG | unbewiesen |
| DEFINITION, MESSGRÖSSE, PROTOKOLL | Festlegung, gezählte Größe, Ablauf |

Nachrechnen: `python3 formeln_pruefen.py` (etwa eine halbe Minute; braucht nur numpy und die Dateien in `ausgabe/quadratpartner/daten/` und `ausgabe/erkundung/daten/`). Das Protokoll des letzten Laufs steht in `ausgabe/quadratpartner/daten/formeln_geprueft.txt`.

Nicht nachgerechnet wird damit: die Zählung der Siebe über 10⁸ hinaus (dafür `quadratpartner.c` und `gegencheck_nachlese.c` neu laufen lassen) und die Frage, ob das Münzwurf-Modell F4.1 zutrifft.

## F1 Zählen und Nähern · Grundstock und Experiment 1

### F1.1 Primzahlfunktion

Status: **DEFINITION**

```math
\pi(x) = \#\{p \leq x : p\ \mathrm{prim}\}
```

Die Anzahl der Primzahlen bis x. Beispiele: π(100) = 25, π(10⁶) = 78.498.

Beleg: Blatt 12 · erzeuge_pinwand.py · Prüfung F1.1

### F1.2 Primzahlsatz

Status: **BEWIESEN**

```math
\lim_{x \to \infty} \dfrac{\pi(x) \cdot \ln x}{x} = 1
```

Bewiesen 1896 von Hadamard und de la Vallée Poussin. Die letzte Spalte der Tabelle auf Blatt 12 zeigt, wie langsam sich der Quotient der 1 nähert: 1,0845 bei x = 10⁶.

Beleg: Blatt 12

### F1.3 Logarithmisches Integral

Status: **DEFINITION**

```math
\mathrm{Li}(x) = \int_2^x \dfrac{dt}{\ln t} = \mathrm{Ei}(\ln x) - \mathrm{Ei}(\ln 2)
```

```math
\mathrm{Ei}(u) = \gamma + \ln u + \sum_{k=1}^{\infty} \dfrac{u^k}{k \cdot k!}, \qquad \gamma = 0{,}5772156649\ldots
```

Die Reihe für Ei gilt für u > 0 und hat nur positive Glieder; so wird Li gerechnet. Werte: Li(10⁵) = 9.628,7638 und Li(10⁶) = 78.626,5040. Die Untergrenze 2 ist eine Festlegung; mit Untergrenze 0 wäre jeder Wert um 1,0452 größer.

Beleg: Blatt 12 · erzeuge_pinwand.py, Funktionen ei und li · Prüfung F1.3 (Reihe und Integral)

### F1.4 Anteil der hellen Spalten

Status: **BEWIESEN**

```math
\dfrac{\varphi(m)}{m} = \prod_{p \mid m} \left(1 - \dfrac{1}{p}\right)
```

m ist die Spaltenzahl, φ(m) die Zahl der Reste ohne gemeinsamen Teiler mit m. Das Produkt läuft über die verschiedenen Primfaktoren von m. Deshalb haben 30, 60 und 360 denselben Anteil 4/15, und erst 210 = 2·3·5·7 hat 8/35.

Beleg: Blatt E6 · experiment_spaltenzahl.py · Prüfung F1.4

### F1.5 Spurversatz

Status: **BEWIESEN**

```math
m + s \equiv 0 \ (\mathrm{mod}\ p), \qquad -\dfrac{p}{2} < s \leq \dfrac{p}{2}
```

Steht ein Vielfaches von p in einem Kästchen, dann steht eine Zeile tiefer und s Spalten weiter wieder eines, denn die Zahl dort ist um m + s größer. Beispiel m = 360, p = 19: 360 + 1 = 19², also s = +1 (die Diagonale). Für p = 359 ist s = −1.

Beleg: Blatt E6 · experiment_spaltenzahl.py · Prüfung F1.5 (alle 20 Tabelleneinträge)

### F1.6 Trefferquote

Status: **DEFINITION**

```math
R_m(x) = \dfrac{\#\{p \leq x : p\ \mathrm{prim},\ p \nmid m\}}{\#\{n \leq x : \mathrm{ggT}(n, m) = 1\}}
```

Anteil der Primzahlen unter den Kandidaten. Die Primfaktoren von m sind prim, aber keine Kandidaten; sie zählen oben nicht mit. Ist x mindestens so groß wie der größte Primfaktor von m, steht im Zähler π(x) − ω(m), mit ω(m) als Zahl der verschiedenen Primfaktoren von m; für kleinere x zieht man nur die Primfaktoren bis x ab. Bis 10⁶: 78.495 / 266.666 = 29,44 % für 30, 60 und 360. Wegen F1.2 geht R für wachsendes x gegen 0.

Beleg: Blatt E6 · experiment_spaltenzahl.py · Prüfung F1.6 (zweimal)

## F2 Schlagseiten · Nachlese zu Experiment 1

### F2.1 Primzahlquadrate auf sechs Strahlen

Status: **BEWIESEN**

```math
p > 5\ \mathrm{prim} \quad \Rightarrow \quad p^2\ \mathrm{mod}\ 360 \ \in \ \{1,\ 49,\ 121,\ 169,\ 241,\ 289\}
```

Denn p² hat Rest 1 mod 8, Rest 1, 4 oder 7 mod 9 und Rest 1 oder 4 mod 5. Das sind 1 · 3 · 2 = 6 Kombinationen; wegen 360 = 8 · 9 · 5 gehört zu jeder genau ein Rest mod 360.

Beleg: Blatt E7 · erkundung_auswerten.py · Prüfung F2.1

### F2.2 Tschebyschow-Schlagseite

Status: **BEKANNT · UNTER ANNAHMEN**

```math
\mathrm{M}_{\log} \left[\ \dfrac{1}{\pi(\sqrt{x})} \sum_{p \leq x} \chi(p)\ \right] = -\dfrac{1}{2}
```

χ ist ein reelles Plus-Minus-Muster der Reste (reeller Charakter, nicht „alles plus“). Die Summe, geteilt durch π(√x), hat keinen Grenzwert: Sie schwankt für immer. $\mathrm{M}_{\log}$ ist der Mittelwert ihrer logarithmischen Grenzverteilung, also der Mittelwert, wenn man x gleichmäßig in log x gewichtet. Voraussetzungen wie bei Rubinstein und Sarnak (1994; Blatt Z5, Quelle c): die verallgemeinerte Riemannsche Vermutung (GRH) und die lineare Unabhängigkeit der Nullstellen (LI). Beide sind unbewiesen. Anschaulich: Mit dem Gewicht aus F3.6 gezählt halten sich Plus und Minus über alle Primzahlpotenzen die Waage; die Quadrate tragen aber immer Plus bei, also fehlt den Primzahlen selbst etwas. Gemessen bis 10¹¹ über 31 Muster (Blatt E9): −0,51.

Beleg: Blatt 11, E7, E9 · Eichung auf Blatt Z2 · Prüfung F5.4

### F2.3 Faustregel für die Quadratspalten

Status: **ÜBERSCHLAG**

```math
\overline{\pi}_{Q}(x) - \overline{\pi}_{N}(x) \ \approx \ -\dfrac{\pi(\sqrt{x}) - 3}{12}
```

Links: mittlere Zahl der Primzahlen in den 6 Quadratspalten des 360er-Rasters minus Mittel der 90 übrigen hellen Spalten. Rechts: Jedes der π(√x) − 3 Primzahlquadrate (ohne 4, 9, 25) kostet seine Spalte eine halbe Primzahl (F2.2), verteilt auf 6 Spalten. Bis 10¹¹: Faustregel −2.274, gezählt −3.354. Die Abweichung schwankt mit x.

Beleg: Blatt E7 · erkundung_auswerten.py · Prüfung F2.3 · Zählwert zusätzlich: gegencheck_nachlese.c

### F2.4 Schwerpunkt der Primzahlen auf dem Rad

Status: **MESSGRÖSSE**

```math
M_w(x) = \dfrac{1}{\pi(\sqrt{x})} \left( \sum_{p \leq x,\ p \nmid w} e^{2\pi i\, p/w} \ - \ \dfrac{\mu(w)}{\varphi(w)}\, \pi_w(x) \right)
```

Jede Primzahl ist ein Pfeil der Länge 1 in Richtung ihres Restes mod w. $\pi_w(x)$ zählt die Primzahlen bis x, die w nicht teilen; μ(w)/φ(w) ist der Schwerpunkt bei völliger Gleichverteilung. Gedruckt ist das Mittel von $M_w$ über 201 Zählstände von 10⁶ bis 10¹¹, gleichmäßig in log x: 0,1966 bei 133,1° im 30er-Rad, 0,4471 bei 145,6° im 60er-Rad.

Beleg: Blatt E8 · erkundung_auswerten.py, Funktion schwerpunkt · Prüfung F2.4

### F2.5 Vorhersage für den Schwerpunkt

Status: **ÜBERSCHLAG**

```math
A_w = \dfrac{1}{2\,\varphi(w)} \left( \mu(w) \ - \sum_{b\ \mathrm{mod}\ w,\ \mathrm{ggT}(b,w)=1} e^{2\pi i\, b^2/w} \right)
```

$A_w$ ist kein Grenzwert von $M_w$: $M_w(x)$ schwankt für immer. $A_w$ ist der Wert, um den $M_w$ im logarithmischen Mittel (wie in F2.2) liegen sollte, wenn jedes Primzahlquadrat seine Spalte im Mittel eine halbe Primzahl kostet. Das gilt unter denselben Annahmen wie F2.2 (GRH und LI); das Zusammenzählen über die Spalten ist eine eigene Rechnung. Werte: 0,279508 bei 180° (w = 5, Betrag √5/8), 0,193484 bei 136,245° (w = 30), 0,404508 bei 150° (w = 60, Betrag φ/4 mit dem goldenen Schnitt φ), 0,197449 bei 48,365° (w = 210), exakt 0 für w = 360.

Beleg: Blatt E8 · erkundung_auswerten.py · Prüfung F2.5

### F2.6 Zeilennachbarn

Status: **VERMUTUNG**

```math
\dfrac{\#\{n \leq x : n\ \mathrm{und}\ n + w\ \mathrm{prim}\}}{\#\{n \leq x : n\ \mathrm{und}\ n + 2\ \mathrm{prim}\}} \ \longrightarrow \ \prod_{p \mid w,\ p > 2} \dfrac{p - 1}{p - 2}
```

Hardy und Littlewood (1923), unbewiesen, für gerades w. Der Grenzwert ist 8/3 für w = 30, 60, 360 und 16/5 für 210. Gleich ist nur das Verhältnis im Grenzwert, nicht die Anzahl: bis 10⁶ sind es 21.990, 21.830 und 21.843 Paare bei 8.169 Zwillingspaaren. Bis 10¹¹: 2,6665, 2,6666, 2,6666 und 3,1999.

Beleg: Blatt E9 · erkundung_auswerten.py · Prüfung F2.6 (zweimal) · Zählwerte zusätzlich: gegencheck_nachlese.c

### F2.7 Wiederholung derselben Spalte

Status: **MESSGRÖSSE**

```math
W(x) = \dfrac{\#\{k : p_k \leq x,\ \ p_{k+1} \equiv p_k\ (\mathrm{mod}\ 30)\}}{\pi(x)}
```

$p_k$ ist die k-te Primzahl, $p_{k+1}$ ihre Nachfolgerin. Wären die Spalten aufeinanderfolgender Primzahlen unabhängig voneinander und gleichverteilt auf die 8 Spalten gewählt, wäre W = 12,5 %. Gezählt: 3,6 % bis 10⁷, 5,2 % bis 10⁹, 6,3 % bis 10¹¹. Bekannt seit Lemke Oliver und Soundararajan (2016).

Beleg: Blatt E9 · erkundung_rechnen.py · Prüfung F2.7 · Zählwerte zusätzlich: gegencheck_nachlese.c

## F3 Die Vermutung „Quadratpartner“ · Versuch 2

### F3.1 Die Musterfamilie

Status: **DEFINITION**

```math
\chi(n) = \psi(n) \cdot \prod_{l \mid m} \left(\dfrac{n}{l}\right), \qquad \psi \in \left\{ \left(\dfrac{-4}{n}\right),\ \left(\dfrac{8}{n}\right),\ \left(\dfrac{-8}{n}\right) \right\}
```

m ist ein Produkt verschiedener Primzahlen aus 5, 7, 11, …, 83 (21 Stück; m = 1 ist erlaubt). (n/l) ist das Legendre-Symbol: 0, wenn l die Zahl n teilt; sonst +1, wenn n ein Quadratrest mod l ist, und −1, wenn nicht. Die drei ψ haben bei n ≡ 1, 3, 5, 7 mod 8 die Werte (+ − + −), (+ − − +), (+ + − −) und sind 0 für gerades n. Der Führer ist 4m beim ersten ψ und 8m bei den beiden anderen. Hauptfamilie: Führer bis 10⁶, das sind 6.222 Muster. Zweite Familie: Führer über 10⁶ bis 10⁸, 36.432 Muster.

Beleg: Blatt Z4 · quadratpartner_auswerten.py · Liste: daten/musterfamilie.csv · Prüfung F3.1

### F3.2 Zeichensummen

Status: **MESSGRÖSSE**

```math
P_h(x) = \{p : 100 < p \leq x,\ \ p\ \mathrm{und}\ p + h\ \mathrm{prim}\}
```

```math
T^{+}_{\chi}(x) = \sum_{p \in P_h(x)} \chi(p + h), \qquad T^{-}_{\chi}(x) = \sum_{p \in P_h(x)} \chi(p)
```

h = 2 Zwillinge, h = 4 Cousins, h = 6 Sechser-Paare (zwischen p und p + 6 darf eine Primzahl liegen). T⁺ fragt das Zeichen der größeren Zahl ab, T⁻ das der kleineren. Ein Paar zählt, wenn seine kleinere Zahl über 100 und höchstens x ist. Beispiel: χ = (−4/n), h = 2, x = 5·10¹¹ ergibt T⁺ = +6.476.

Beleg: quadratpartner.c (Zählung), quadratpartner_auswerten.py · daten/zeichensummen.npz · Prüfung F3.2 (zweimal)

### F3.3 Fast-Paare

Status: **DEFINITION**

```math
K^{+}_{h}(x) = \#\{q \geq 11\ \mathrm{prim} : q^2 - h\ \mathrm{prim},\ \ q^2 - h \leq x\}
```

```math
K^{-}_{h}(x) = \#\{q \geq 11\ \mathrm{prim} : q^2 + h\ \mathrm{prim},\ \ q^2 \leq x\}
```

K⁺ zählt die Fast-Paare (q² − h, q²), bei denen das Quadrat die größere Zahl ist, K⁻ die Fast-Paare (q², q² + h). Die Untergrenze q ≥ 11 entspricht der Grenze 100 in F3.2. Für Zwillinge: K⁺ = 255, 649, 1.591, 4.076, 7.900 bei x = 10⁸, 10⁹, 10¹⁰, 10¹¹, 5·10¹¹. Ohne Untergrenze kämen (2, 4), (7, 9), (23, 25) und (47, 49) hinzu.

Beleg: Blatt Z1 bis Z3 · quadratpartner_auswerten.py · Prüfung F3.3

### F3.4 Die Vermutung

Status: **VERMUTUNG**

```math
\dfrac{1}{|F|} \sum_{\chi \in F} T^{\pm}_{\chi}(x) \ \approx \ -\dfrac{1}{2}\, K^{\pm}_{h}(x)
```

F ist eine Familie von Mustern nach F3.1, deren Führer klein gegen x sind (Blatt Z2 unten: bis etwa x hoch 0,8). Eigene Vermutung, unbewiesen. Für andere Muster gilt sie nicht: (n/3) gibt der größeren Zahl jedes Zwillingspaares über 3 ein Plus. Gemessen wird mit dem gewichteten Mittel F5.1. Das einfache Mittel links ergibt für Zwillinge bis 5·10¹¹ den Wert −4.328 bei −K/2 = −3.950.

Beleg: Blatt Z1 · Prüfung F3.4 (einfaches Mittel aus den Zeichensummen)

### F3.5 Die beiden unmöglichen Fälle

Status: **BEWIESEN**

```math
q > 3\ \mathrm{prim}: \qquad 3 \mid q^2 + 2 \qquad \mathrm{und} \qquad q^2 - 4 = (q - 2)(q + 2)
```

Also ist K⁻ = 0 für Zwillinge und K⁺ = 0 für Cousins: Dort sagt die Vermutung „keine Schlagseite“ voraus. Für q = 3 gibt es die Ausnahmen (9, 11) und (5, 9); sie liegen unter 100. Bis 2·10¹¹ ist K⁻ / K⁺ gleich 0 / 5.416 (Zwillinge), 3.547 / 0 (Cousins), 2.553 / 4.090 (Sechser-Paare).

Beleg: Blatt Z3 · Prüfung F3.5

### F3.6 Warum ein halbes Paar

Status: **ÜBERSCHLAG**

```math
\Lambda(q^2) = \ln q = \dfrac{1}{2}\, \ln(q^2)
```

Λ ist das natürliche Gewicht einer Primzahlpotenz (von-Mangoldt-Funktion): Λ(p) = ln p, Λ(p²) = ln p. Ein Quadrat wiegt halb so viel wie eine Primzahl gleicher Größe. Daraus folgt F3.4 nicht: Es fehlen der Ausgleich der Spalten nach Gewicht für Paare und der Schritt vom Gewicht zur Anzahl. Beides ist für Primzahlpaare unbewiesen.

Beleg: Blatt Z1, Kasten 3

## F4 Das Münzwurf-Modell · Versuch 2

### F4.1 Das Nullmodell

Status: **MODELLANNAHME**

```math
P\left(n \equiv a\ \ (\mathrm{mod}\ l)\right) = \dfrac{1}{l - 2} \qquad \mathrm{mit} \quad a \in \{1, 2, \ldots, l - 1\}, \quad a \neq v\ \mathrm{mod}\ l
```

Jeder erlaubte Rest a ist gleich wahrscheinlich. n ist die abgefragte Zahl eines Paares: n = p + h mit v = h, oder n = p mit v = −h. Der Rest 0 ist verboten, weil n prim ist, der Rest v, weil sonst die andere Zahl des Paares durch l teilbar wäre. Mod 8 sind die Reste 1, 3, 5, 7 gleich wahrscheinlich. Angenommen wird außerdem: Die Reste zu verschiedenen l sind unabhängig, und verschiedene Paare sind unabhängig. Das ist eine Annahme, kein Satz. Nur ein Teil davon lässt sich an den Daten sehen (F5.3).

Beleg: quadratpartner_auswerten.py, Kopfkommentar · Blatt Z6, Kasten 1

### F4.2 Mittel des Legendre-Symbols

Status: **IM MODELL**

```math
\mu_l = \mathrm{E}\left[\left(\dfrac{n}{l}\right)\right] = -\dfrac{1}{l - 2} \left(\dfrac{v}{l}\right)
```

Über alle Reste außer 0 ist die Summe der Legendre-Symbole null; fehlt der Rest v, bleibt −(v/l). Beispiel l = 5, v = 2: erlaubt sind die Reste 1, 3, 4 mit den Symbolen +1, −1, +1, also μ = 1/3.

Beleg: quadratpartner_auswerten.py, Funktion mittelwerte · Prüfung F4.2

### F4.3 Entkoppelte Muster

Status: **IM MODELL**

```math
g_S(n) = \psi(n) \cdot \prod_{l \in S} \dfrac{\left(\frac{n}{l}\right) - \mu_l}{\sqrt{1 - \mu_l^2}}, \qquad C_S(x) = \sum_{\mathrm{Paare\ bis}\ x} g_S(n)
```

```math
\mathrm{E}[C_S] = 0, \qquad \mathrm{Var}[C_S] = N(x), \qquad \mathrm{Cov}[C_S, C_{S'}] = 0 \quad (S \neq S')
```

S ist die Menge der Primfaktoren von m, N(x) die Zahl der Paare. Jedes Legendre-Symbol wird um sein Mittel verschoben und auf Streuung 1 gebracht. Die zweite Zeile gilt im Modell F4.1 exakt, auch zwischen verschiedenen ψ. Unkorreliert heißt nicht unabhängig.

Beleg: quadratpartner_auswerten.py, Funktion entkorrelieren · Prüfung F4.3 (alle Restkombinationen durchgezählt)

### F4.4 Gewicht eines Musters

Status: **BEWIESEN**

```math
a_S = g_S(q^2) = \prod_{l \in S} \sqrt{\dfrac{1 - \mu_l}{1 + \mu_l}} \qquad (q\ \mathrm{prim},\ \ q \nmid 2m)
```

So stark schlägt ein Primzahlquadrat im entkoppelten Muster aus, denn jedes Legendre-Symbol von q² ist +1 und ψ(q²) = +1. Unter der Vermutung liegt $C_S$ deshalb im Mittel bei −½ · K · $a_S$.

Beleg: quadratpartner_auswerten.py, Funktion gewichte · Prüfung F4.4

## F5 Schätzung, Fehler und Kurven · Versuch 2

### F5.1 Der Messwert

Status: **DEFINITION**

```math
\hat{\beta}(x) = \dfrac{\sum_{S} a_S \cdot C_S(x)}{\sum_{S} a_S^2}
```

Gewichtetes Mittel über alle Muster der Familie; die Summe läuft über S und die drei ψ. Unter der Vermutung schätzt $\hat{\beta}$ die Zahl −K/2. Zwillinge bis 5·10¹¹, größere Zahl: −4.351,9 bei −K/2 = −3.950; kleinere Zahl (Kontrolle, Soll 0): −943,7. Zweite Familie: −3.648 und 50.

Beleg: Blatt Z2 bis Z4 · quadratpartner_auswerten.py, Funktion schaetzung · Prüfung F5.1 (fünfmal)

### F5.2 Die Fehlerangabe

Status: **IM MODELL**

```math
\sigma(x) = \sqrt{\dfrac{N(x)}{\sum_{S} a_S^2}}
```

Folgt aus F4.3: Sind die $C_S$ unkorreliert mit Varianz N, hat $\hat{\beta}$ diese Standardabweichung. Zwillinge bis 5·10¹¹: N = 986.222.306, σ = 421,8, also Messwert / σ = 10,3. Die Angabe ist nur so gut wie das Modell F4.1. Sie ist nicht aus der Streuung der Daten gewonnen.

Beleg: Blatt Z2, Z6 · quadratpartner_auswerten.py, Funktion schaetzung · Prüfung F5.2

### F5.3 Gemessene Streuung der Muster

Status: **MESSGRÖSSE**

```math
s^2 = \dfrac{1}{(|F| - 1) \cdot N} \ \sum_{S} \left( C_S - \hat{\beta}\, a_S \right)^2
```

Im Modell wäre s² ≈ 1. Gemessen für Zwillinge, Hauptfamilie: 0,860 bei 10⁸, fallend bis 0,746 bei 5·10¹¹. Die einzelnen Muster streuen also weniger als Münzwürfe. Ob alle Muster gemeinsam schwanken, sieht s² nicht; genau das würde die Fehlerangabe F5.2 zu klein machen.

Beleg: Blatt Z4, Kasten 3 · Prüfung F5.3

### F5.4 Eichung an allen Primzahlen

Status: **BEKANNT · UNTER ANNAHMEN**

```math
\overline{C}(x) = \dfrac{1}{|F|} \sum_{\chi \in F} \ \sum_{100 < p \leq x} \chi(p) \ \approx \ -\dfrac{\pi(\sqrt{x}) - 4}{2}
```

Dieselbe Zählmaschine, angewandt auf alle Primzahlen statt auf Paare; erwartet wird F2.2. Die 4 steht für die Quadrate von 2, 3, 5 und 7, die unter 100 liegen. Bis 5·10¹¹: −28.336 ± 1.029 bei Vorhersage −28.540, mit π(√x) = 57.084. Der Fehler ist hier die Streuung über die Muster, geteilt durch die Wurzel aus ihrer Anzahl.

Beleg: Blatt Z2 (grau), Z4 · quadratpartner_auswerten.py, Funktion primzeile · Prüfung F5.4

### F5.5 Die Kurven auf Blatt Z2

Status: **DEFINITION**

```math
\mathrm{rot} = \dfrac{\hat{\beta}^{+}}{-K^{+}/2}, \qquad \mathrm{blau} = \dfrac{\hat{\beta}^{-}}{-K^{+}/2}, \qquad \mathrm{grau} = \dfrac{\overline{C}}{-(\pi(\sqrt{x}) - 4)/2}
```

Rot und Blau sind durch dieselbe Zahl geteilt. Rot liegt bei 1, wenn die Vermutung stimmt, Blau muss bei 0 liegen, Grau bei 1. Letzter Punkt: Rot 1,102, Blau +0,239. Im unteren Bild stehen dieselben Größen für die Muster mit Führer zwischen x hoch u und x hoch (u + 0,1).

Beleg: Blatt Z2 · quadratpartner_blaetter.py · Prüfung F5.5

### F5.6 Zuwächse in getrennten Zählabschnitten

Status: **IM MODELL**

```math
\Delta_i = \hat{\beta}(x_i) - \hat{\beta}(x_{i-1}), \qquad \sigma_i = \sqrt{\sigma(x_i)^2 - \sigma(x_{i-1})^2}
```

```math
z_i = \dfrac{\Delta_i + \frac{1}{2}\left(K(x_i) - K(x_{i-1})\right)}{\sigma_i}, \qquad Q = \sum_i z_i^2
```

Δ ist der Messwert aus den Paaren eines Abschnitts allein, weil $\hat{\beta}$ linear in den Zählungen ist. $\sigma_i$ ist im Modell der Fehler dieser Paare; ohne Modell kämen Kovarianzen hinzu. Zwillinge, größere Zahl: 12 von 12 Zuwächsen negativ, Q = 11,8 bei 12 Abschnitten (gegen null: 386,3). Kontrolle: Q = 9,0. Das ist ein Konsistenzcheck der angenommenen Fehlergrößen, keine Prüfung des Modells.

Beleg: Blatt Z6 · quadratpartner_blaetter.py, Funktion abschnitte · Prüfung F5.6

### F5.7 Wenn q den Führer teilt

Status: **BEWIESEN**

```math
q \mid m \quad \Rightarrow \quad \chi(q^2) = 0 \ \ \mathrm{statt}\ +1, \qquad g_S(q^2) = -\dfrac{\mu_q}{1 - \mu_q}\, a_S \ \ \mathrm{statt}\ \ a_S
```

```math
V_{\mathrm{einfach}} = \dfrac{1}{2} \sum_{q} \dfrac{\#\{S \ni q\}}{|F|}, \qquad V_{\mathrm{gewichtet}} = \dfrac{1}{2} \sum_{q} \dfrac{1}{1 - \mu_q} \cdot \dfrac{\sum_{S \ni q} a_S^2}{\sum_{S} a_S^2}
```

Die Auswertung rechnet jedes Quadrat mit +1. Falsch ist das nur für die acht Partner-Primzahlen q = 13, 19, 29, 37, 43, 47, 61, 71, und nur bei den Mustern, deren m sie enthält. V ist der Betrag, um den sich die Vorhersage −K/2 dadurch in Richtung null verschiebt. Für das einfache Mittel (F3.4): 0,575 (Hauptfamilie) und 0,840 (zweite Familie). Für den gewichteten Messwert F5.1, der auf den Blättern steht: 0,570 und 0,837 (genau 0,570275 und 0,837477). Die gedruckten Zahlen sind nicht korrigiert.

Beleg: Blatt Z4, Punkt g · Prüfung F5.7 (zweimal)

### F5.8 Vorzeichentest

Status: **IM MODELL**

```math
P\left(12\ \mathrm{von}\ 12\ \mathrm{negativ}\right) = 2^{-12} = \dfrac{1}{4096}
```

Gilt nur, wenn die 12 Vorzeichen unabhängig sind und ohne Effekt Plus und Minus gleich wahrscheinlich wären. Getrennte Zählabschnitte garantieren das nicht. Der Test braucht kein Modell der Fehlergrößen, wohl aber dieses Modell der Vorzeichen.

Beleg: Blatt Z6, Kasten 2 · Prüfung F5.8

### F5.9 Reihenfolge der Festlegungen

Status: **PROTOKOLL**

1) Die Hauptfamilie (Führer bis 10⁶) stand im ersten Auswertungsprogramm, bevor Zahlen vorlagen. 2) Die erste Auswertung bis 10¹¹ nahm das einfache Mittel der rohen Summen (F3.4). 3) Danach wurden Entkopplung und Gewichte eingeführt (F4.3, F5.1), weil die rohen Summen untereinander korreliert sind. 4) Die Zählstände 2·10¹¹ und 5·10¹¹ kamen erst danach. 5) Die zweite Familie wurde nachträglich gewählt. Einen Zeitstempel von außen gibt es für keine dieser Festlegungen. Beide Mittel liegen nahe beieinander: −4.328 (einfach) und −4.352 (gewichtet).

Beleg: Blatt Z4, Kasten 1 · Prüfung F3.4
