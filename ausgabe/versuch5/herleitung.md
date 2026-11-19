# Versuch 5: Woher das Profil im Übergang kommt – Herleitung der Rechnung

Stand 18.11.2026. Das ist eine Überschlagsrechnung (Heuristik), kein Beweis. Bewiesen ist nur Schritt 1.
Was die Rechnung taugt, zeigt der Vergleich mit Zählungen: `erkundung.md` (bekannte Daten) und `ergebnis.md` (Test).
Programm: `versuch5_theorie.py`.

## Worum es geht

Versuch 4 hat gezeigt: Für grobe Muster (Führer d viel kleiner als die Zählgrenze x) passt die Vorhersage −K/2. Für Muster
mit d in der Nähe von x weicht der Messwert stark ab, auch auf Seiten ohne Fast-Paare. Das dort angepasste Modell
(zwei Zahlen je Klasse, nur von y = x/d und k abhängig) ist am Abstand 36 durchgefallen. Die Rechnung hier hat keine
angepassten Zahlen. Sie erklärt das Profil aus drei Zutaten: einer bewiesenen Formel für Charaktersummen, den
Primzahlquadraten und den Resten des Abstands h modulo kleiner Primzahlen.

## Schritt 1: eine Charaktersumme, anders aufgeschrieben (bewiesen)

Beispiel. χ sei ein reeller Charakter mit Führer D = 1.000 (er hat die Periode D). Zählt man χ(1) + χ(2) + … + χ(x), so kommt
für x = D genau 0 heraus, für x = D/2 meist nicht. Pólyas Formel sagt, was herauskommt, als Summe von Wellen in x/D:

    Σ_{n ≤ x} χ(n) = (√D / π) · Σ_{m ≥ 1} χ(m) · s(2π·m·x/D) / m

mit s = sin für gerade Charaktere (χ(−1) = +1) und s = 1 − cos für ungerade (χ(−1) = −1).
Quelle: Pólyas Fourier-Entwicklung, z. B. in Granville und Soundararajan, „Large character sums: pretentious characters and the
Pólya–Vinogradov theorem“ (https://arxiv.org/abs/math/0503113), dort als Pólyas Entwicklung zitiert.

Wichtig ist: Auf der rechten Seite steht wieder χ, jetzt an den Stellen m = 1, 2, 3, …

## Schritt 2: von allen Zahlen zu den Primzahlen

Mittelt man über viele verschiedene Charaktere, so heben sich Glieder mit wechselndem Vorzeichen weg. Stehen bleiben die
Stellen, an denen jeder Charakter +1 ist: die Quadratzahlen (χ(j²) = +1, wenn j zum Führer teilerfremd ist).

- Links, in der Summe über Primzahlen: Die Primzahlquadrate q² liefern alle +1. Das ist die bekannte Schlagseite
  (Tschebyschow): In ψ(x, χ) = Σ Λ(n)·χ(n) stecken sie mit +√x; die Primzahlen allein liegen deshalb im Mittel um √x darunter.
- Rechts, in Pólyas Formel: Schreibt man Λ(n) = −Σ_{e teilt n} μ(e)·log e und setzt Schritt 1 ein, so bleiben die Glieder mit
  m·e = Quadratzahl. Aufsummiert ergibt das für ψ(x, χ) den mittleren Wert √x · G_D(x/D) mit

      G_D(y) = (D/φ(D)) / (π·√y) · Σ_{j ≥ 1, ggT(j, D) = 1} s(2π·j²·y) / j²

Für die Primzahlen allein bleibt im Mittel

    Σ_{p ≤ x} χ(p)·log p  ≈  −√x · H_D(x/D),     H = 1 − G.

Zwei Grenzfälle, die man prüfen kann:

- y → ∞ (grobes Muster): G → 0 im Mittel, H → 1. Das ist die Schlagseite −π(√x)/2 aus F2.2.
- y → 0 (sehr feines Muster): G → 1, H → 0. Keine Schlagseite. Rechnerisch: Für kleines y wird die Summe über j zu einem
  Integral, und heraus kommt genau √x – die Zahl der Primzahlquadrate. Beide Seiten zählen dann dasselbe.

Dazwischen, bei y ≈ 1, steht die Reihe Σ sin(2π·j²·y)/j². Sie ist verwandt mit Riemanns Beispiel einer stetigen, fast nirgends
differenzierbaren Funktion. Daher die scharfe Struktur bei d ≈ x, die in Versuch 4 „Rand“ hieß.

Im Zählabschnitt (lo, 2·lo] mit x = lo·√2 und in Einheiten E = N/√x wird daraus für ein Muster mit Führer d und y = x/d:

    b = −2^(1/4) · [ √2 · H_d(√2·y) − H_d(y/√2) ]

Im Fernfeld ist das −2^(1/4)·(√2 − 1) = −0,4926, dasselbe wie −k/2 für alle Primzahlen. In Versuch 4 lag das Verhältnis
Messwert / Vorhersage dort bei 0,994 ± 0,010.

## Schritt 3: von den Primzahlen zu den Paaren

Beispiel h = 12, größere Zahl n = p + 12, Primzahl l = 5. Weder n noch n − 12 darf durch 5 teilbar sein: Die Reste 0 und 2
sind für n verboten, erlaubt sind 1, 3, 4. Davon sind 1 und 4 quadratische Reste, 3 nicht. Das Legendre-Symbol mod 5 ist
auf den Paarzahlen also im Mittel (1 − 1 + 1)/3 = +1/3 statt 0. Allgemein, für eine Primzahl l, die h nicht teilt:

    c_l = −χ_l(v) / (l − 2),     v = h für die größere Zahl, v = −h für die kleinere

Teilt l den Abstand, ist c_l = 0. Für l = 3 und einen nicht durch 3 teilbaren Abstand ist c_3 = ±1: Der Rest mod 3 ist erzwungen.

Diese Schieflage ist in Versuch 2 schon vorgekommen: Für die Primzahlen l im Muster beseitigt die Entkopplung (F4.3) sie,
μ_l ist dasselbe wie c_l. Für alle anderen Primzahlen l bleibt sie stehen und wirkt wie ein Faktor (1 + c_l·χ_l(n)) an der
Dichte der Paarzahlen. Ausmultipliziert über alle l außerhalb des Musters:

    Π (1 + c_l·χ_l) = Σ_Q c_Q · χ_Q,     Q quadratfrei aus solchen Primzahlen,  c_Q = Π c_l

Aus dem einen Charakter χ_d werden so viele Charaktere χ_d·χ_Q mit Führern d·Q. Auf jeden wird Schritt 2 angewandt.

## Schritt 4: die Formel

Für das entkoppelte Muster S mit Führer d (y = x/d, x = lo·√2, Einheit E = N/√x):

    C_S / E = −2^(1/4) · s_S · Σ_Q c_Q · [ √2 · H_{dQ}(√2·y/Q) − H_{dQ}(y/(√2·Q)) ],     s_S = Π_{l ∈ S} √(1 − μ_l²)

Der Messwert einer Führerklasse ist Σ a_S·C_S / Σ a_S² über ihre Muster (F5.1). In der Formel steht keine angepasste Zahl.

Was daraus folgt:

1. **Fernfeld.** Sind alle H = 1, so ist C_S = −(K/2)·a_S mit K/E = 2·(√2 − 1)·2^(1/4)·σ und σ = Π (1 + c_l) über alle
   ungeraden Primzahlen, die h nicht teilen. Das ist die Vermutung „Quadratpartner“, mit K als erwarteter Zahl der Fast-Paare:
   σ ist bis auf einen festen Faktor die Dichte, mit der q² − h (oder q² + h) prim ist.
   Beispiele: Zwillinge, größere Zahl: σ = 2,56, also −k/2 = −1,26 (aus den gezählten Fast-Paaren in Versuch 4: −1,28).
   Abstand 12, größere Zahl: σ = 1,50.
2. **Seiten ohne Fast-Paare.** Für h ≡ 1 mod 3 ist c_3 = −1 (größere Zahl), also σ = 0. Die Glieder mit Q und 3·Q heben sich
   im Fernfeld weg, im Übergang nicht: Dort bleibt H(y) − H(y/3) + … stehen. Für h = 36 (größere Zahl) ist σ = 0 als Grenzwert
   eines Produkts, das langsam gegen 0 geht. In beiden Fällen sagt die Rechnung ein Profil ohne Schlagseite im Fernfeld,
   aber mit Struktur im Übergang voraus.
3. **Verschiebung um log 3.** Bei Zwillingen und Cousins hat das Glied Q = 3 volles Gewicht. Das Profil ist deshalb das der
   Primzahlen plus oder minus dasselbe Profil, um log₁₀ 3 verschoben. Das war in Versuch 4 als Beobachtung notiert.
4. **Die auffällige Klasse.** Die Abstände 6, 12 und 36 unterscheiden sich in den Vorzeichen χ_5(h), χ_7(h), χ_11(h), …
   Beispiel: χ_5(6) = χ_5(36) = +1, aber χ_5(12) = −1. Das Glied Q = 5 hat Gewicht 1/3 und sitzt bei y/5; in der Klasse
   log₁₀ y = 0,40 trifft es gerade den großen Ausschlag bei d·Q ≈ x. Daher liegen die drei Abstände dort auf verschiedenen Höhen.
   Das Modell aus Versuch 4 kannte nur y und k und konnte das nicht abbilden.
5. **Abstände mit denselben Vorzeichen.** h und h·a² haben dieselben Legendre-Symbole. Die Rechnung sagt deshalb für die
   Abstände 6 und 24 dasselbe Profil voraus (ebenso 12 und 48), solange a zu keinem beteiligten l gehört.

## Was nicht bewiesen ist

- Das Weglassen aller Glieder ohne festes Vorzeichen („bleiben stehen“ heißt: im Mittel über die Muster einer Klasse).
- Die Dichte der Paare: Hier wird die Hardy–Littlewood-Vermutung in der Form benutzt, dass Paarzahlen modulo l gleichmäßig
  auf die erlaubten Reste verteilt sind, unabhängig für verschiedene l.
- Von der Schieflage wird nur der Anteil in Richtung des Legendre-Symbols mitgenommen.
- Das Vertauschen und Abbrechen der Summen. Für Summen über alle ungeraden Zahlen ist ein solcher Übergang bewiesen: Conrey,
  Farmer und Soundararajan, „Transition mean values of real characters“ (https://arxiv.org/abs/math/9903197). Für Nullstellen
  quadratischer L-Funktionen ist ein Phasenübergang an derselben Stelle (Primzahlen so groß wie der Führer) bekannt: Fiorilli,
  Parks und Södergren (https://arxiv.org/abs/1601.06833). Ob die Formel hier in dieser oder ähnlicher Form schon in der
  Literatur steht, ist nicht geprüft. Neuheit wird nicht behauptet.

## Erwartete oder tatsächliche Zahl der Fast-Paare?

Die Rechnung enthält K nur als Erwartungswert (über σ). In einem Zählabschnitt weicht die tatsächliche Zahl ΔK zufällig davon
ab, um etwa √ΔK, das sind hier 6 bis 10 %. Die Erkundung zeigt: Der Messwert folgt dem Erwartungswert, nicht der tatsächlichen
Zahl (Ansatz mit Faktor λ vor der Abweichung: λ = −0,19 ± 0,21 im Fernfeld der vier Erkundungsabschnitte, λ = 1 wäre „jedes
tatsächliche Fast-Paar zählt“). Für die Vermutung „Quadratpartner“ heißt das: Die Schlagseite hängt an der Dichte der
Fast-Paare. Die gezählten Fast-Paare sind ein Maß für diese Dichte, mit eigenem Zufallsfehler. Bei den großen Zählständen
(K über 3.000) ist der Unterschied unter 2 % und ändert an den bisherigen Blättern nichts Sichtbares. Das ist ein Befund
der Erkundung, kein Testergebnis.

## Numerik

- Die Reihen Σ sin(2π j² y)/j² und Σ cos(2π j² y)/j² haben Periode 1 und liegen als Tafeln mit 131.072 Stützstellen vor
  (1.500 Glieder), dazwischen wird linear interpoliert.
- Die Bedingung ggT(j, D) = 1 wird über Teiler e des Führers aufgelöst, e bis 150 (Teiler aus dem Muster) mal Teiler von Q.
- Schieflagen: alle Q bis 3.000 mit |c_Q| ab 0,002 (143 bis 191 Glieder je Seite).
- Je Klasse eine Zufallsstichprobe der Muster mit festem Keim: 12.000 für die großen Glieder, 1.500 für die kleinen.
- Probe: anderer Keim ändert die Werte um bis zu 0,015; schärfere Einstellungen (|c_Q| ab 0,0005, Q bis 12.000, 40.000 und
  6.000 Muster) um 0,003. Als Rechengenauigkeit wird 0,02 angesetzt.
- Selbsttest: `python3 versuch5_theorie.py` prüft die Grenzfälle der Reihen.
