# Nächster Engpass: lokale Projektion und tatsächliche Primzahlsummen

Stand: 19. November 2026. Gegenprüfung der Rückmeldung „Eingefügter Text(2).txt“ und Ausführung ihrer Stufe A. Keine neue Primzahlzählung und keine Repositoryänderung.

## Ergebnis

Die Rückmeldung bestätigt den Literaturanschluss im richtigen Umfang: eine Identität der geglätteten analytischen Profilformeln. Ihre Abgrenzung gegenüber tatsächlichen kumulativen Primzahlsummen, der endlichen Projektfamilie und den Primzahlpaaren ist richtig.

Die vorgeschlagene lokale Rechnung ist jetzt vollständig mit rationalen Zahlen ausgeführt. Sie ergibt einen zusätzlichen strukturellen Befund: **Die Legendre-Näherung ist unter gleichmäßiger Restklassenverteilung die exakte orthogonale Projektion der vollständigen lokalen Dichte.** Ein nicht kleiner ausgelassener Rest ist deshalb für sich kein Einwand gegen einen quadratischen Muster-Messwert.

Die offene Aussage betrifft den Wechsel zum tatsächlichen, endlichen Primzahlmaß und die dafür erforderliche Genauigkeit. Ein weiterer Test nur derselben quadratischen Aggregate kann diese Frage nicht entscheiden.

## 1. Exakte Rechnung modulo 35

Wir verwenden h=12, die größere Seite und die beiden lokalen Primzahlen 5 und 7. Das Mittel E_U ist das gleichmäßige Mittel über die 24 Einheiten modulo 35. Für l=5,7 gilt

\[
w_l(a)=\frac{l-1}{l-2}\mathbf1_{a\not\equiv12\pmod l},
\quad c_l=-\frac{\chi_l(12)}{l-2},
\quad q_l=1+c_l\chi_l,\quad r_l=w_l-q_l.
\]

Damit sind c_5=1/3 und c_7=1/5. Setze W=w_5w_7, Q=q_5q_7 und R=W-Q. Es folgt exakt:

| Größe | Wert |
|---|---:|
| E_U(W), E_U(Q) | 1, 1 |
| E_U(R) | 0 |
| E_U(R chi_5) | 0 |
| E_U(R chi_7) | 0 |
| E_U(R chi_5 chi_7) | 0 |
| E_U(W²) | 8/5 |
| E_U(Q²) | 52/45 |
| E_U(R²) | 4/9 |
| E_U(abs(R)) | 5/9 |
| max abs(R) | 16/15 |

Die Zerlegung R=r_5q_7+q_5r_7+r_5r_7 stimmt an jeder der 24 Stellen. Die drei Summanden sind paarweise orthogonal und haben die Energien 52/225, 8/45 und 8/225. Diese addieren sich zu 4/9.

Alle 24 Restklassenwerte stehen in `STUFE_A.md`; `stufe_a.json` enthält die rationalen Ergebnisse und `stufe_a.py` reproduziert sie mit der Python-Standardbibliothek.

## 2. Warum der Rest den quadratischen Test exakt besteht

Die vier Funktionen 1, chi_5, chi_7 und chi_5 chi_7 bilden eine orthonormale Basis des Raums aller Funktionen der beiden Legendre-Vorzeichen. Es gilt

\[
Q=1+\frac13\chi_5+\frac15\chi_7+\frac1{15}\chi_5\chi_7
=\mathbb E_U[W\mid\chi_5,\chi_7].
\]

Daher gilt für jede Funktion F der beiden Vorzeichen

\[
\mathbb E_U[R F(\chi_5,\chi_7)]=0.
\]

Dieser Satz ist stärker als die Orthogonalität zu einem einzelnen Legendre-Symbol. Unter gleichmäßiger Verteilung auf einem vollständigen gemeinsamen Restklassensystem bleibt er auch mit weiteren quadratischen Musterfaktoren gültig: Der chinesische Restsatz trennt die lokalen Komponenten. Zentrierung, feste Projektionsgewichte und feste lineare Kombinationen der Muster ändern daran nichts.

Das ist für F5.1 relevant: Die gespeicherten entkoppelten Muster sind Produkte aus lokalen Faktoren (chi_l-mu_l)/sqrt(1-mu_l²) und einem Faktor modulo 8. Der Klassen-Messwert ist eine feste gewichtete lineare Kombination davon. Als Funktion der Restklasse liegt er weiterhin im Raum der quadratischen Vorzeichenfunktionen.

**Folgerung:** Der reine lokale Gleichverteilungstest muss die quadratische Projektion exakt bestätigen. Sein Bestehen ist keine neue experimentelle Bestätigung des Primzahlmodells; sein Restbetrag allein ist auch keine Widerlegung.

## 3. Was unter dem tatsächlichen Primzahlmaß fehlt

Bezeichne nu das empirische Maß der Einzelprimzahlen in einem vorab festgelegten Abschnitt, abgebildet auf ein vollständiges gemeinsames Restklassensystem; U sei dessen gleichmäßiges Einheitenmaß. Endliche Ausnahmen durch Primteiler des Moduls sind separat zu behandeln. Für einen festen quadratischen Musterkern F gilt dann exakt

\[
\mathbb E_\nu[F(W-Q)]
=\langle FR,\nu-U\rangle,
\]

weil der U-Anteil null ist. Benötigt wird eine quantitative Schranke für diesen Ausdruck, nicht nur die Feststellung, dass R unter U Mittel null hat.

Bei einem ungewichteten Primzahlsummen-Test mit Normierung E=N/sqrt(x) entspricht eine hinreichend kleine Differenz der beiden Summen einer entsprechend kleinen gewichteten empirischen Korrelation auf der Skala 1/sqrt(x). Eine bloße führende Gleichverteilung ohne passende Fehlerkontrolle reicht dafür nicht. Die exakten Anforderungen hängen vom festgelegten Kern, Intervall und Toleranzbudget ab.

Dies isoliert zunächst den Unterschied der beiden endlichen lokalen Faktoren W und Q. Auch ein erfolgreicher solcher Test ersetzt noch keine Kontrolle der vollständigen Primzahlpaarbedingung über alle relevanten Primzahlen.

## 4. Die ausgelassenen Komponenten sind nichtquadratisch

Für eine Primzahl l, einen nichtverschwindenden verbotenen Rest v und die multiplikativen Charaktere eta der Einheiten modulo l gilt die endliche Fourier-Identität

\[
w_l(a)=1-\frac1{l-2}\sum_{\eta\ne1}\overline{\eta(v)}\eta(a).
\]

Sie folgt unmittelbar aus der Charakterorthogonalität für den Indikator a=v. Der Faktor q_l behält davon nur den trivialen und den quadratischen Charakter. In r_l stehen ausschließlich Charaktere mit Ordnung größer als zwei.

Modulo 35 gibt es 24 multiplikative Charaktere; die Projektion behält vier quadratische Komponenten. Die anderen 20 Komponenten bilden R. Multipliziert man einen solchen ausgelassenen Charakter mit einem quadratischen Mustercharakter, bleibt er nichtquadratisch: Wäre das Produkt quadratisch, wäre auch der ursprüngliche Charakter quadratisch.

Damit sind zwei verschiedene Arten von Verdrehungen zu unterscheiden:

| Teil der Prüfung | Benötigte Summen |
|---|---|
| Beibehaltene Legendre-Überlagerung und G-Näherung | Quadratische Verdrehungen chi mal chi_Q |
| Ausgelassener Projektionsrest | Zusätzlich nichtquadratische Verdrehungen oder gleichwertige feinere Restklasseninformationen |

Die in Abschnitt 6 der Rückmeldung verlangte Kontrolle quadratischer Q-Verdrehungen erfasst die zweite Zeile noch nicht.

## 5. Welche vorhandenen Daten helfen

Geprüft wurde der hier vorliegende lokale Projektsnapshot aus der Gegenprüfung von Versuch 5, nicht der gesamte möglicherweise inzwischen erweiterte Bestand bei Perplexity.

- Die V5-Dateien speichern Paarzahlen, Fast-Paarzahlen und entkoppelte Klassenaggregate. Sie speichern keine gemeinsame Verteilung vollständiger Reste modulo 35 und Musterwerte.
- Die älteren Einzelprimzahl-Zeichensummen `prim_C` enthalten 42.654 quadratische Muster unter Führer 10^8. Für alle 6.222 Hauptmuster sind die vier quadratischen Verdrehungen Q=1,5,7,35 tatsächlich vorhanden: 24.888 geprüfte Zuordnungen, keine fehlend. Daraus ist der beibehaltene Anteil q_5q_7 mit tatsächlichen ungewichteten Einzelprimzahlsummen zugänglich. Für feine Übergangsmuster bei Führern um 10^9 reicht dieser Export nicht.
- Ein älterer Export vollständiger Reste modulo 2520 ermöglicht kleinere Kontrollen für Kerne mit Periode als Teiler von 2520. Er ersetzt keine gemeinsame Restklassenverteilung für den großen Projektkern. Die gespeicherten Grenzen müssen genau verwendet werden; beispielsweise ist 2·10^9 dort keine exakte Grenze.
- Die angegebenen Rohsummen sind ungewichtet. Für einen exakten Vergleich mit theta(x,chi) fehlen die Gewichte log(p).

Dass quadratische Aggregate den Rest grundsätzlich nicht rekonstruieren, zeigt bereits ein lokales Beispiel:

| Rest modulo 35 | chi_5 | chi_7 | R |
|---|---:|---:|---:|
| 2 | -1 | +1 | -4/5 |
| 23 | -1 | +1 | +4/5 |

Die Vorzeichen sind identisch, die Restwerte verschieden. Durch den chinesischen Restsatz lassen sich zusätzlich dieselben übrigen Musterreste vorgeben. Die Information geht somit bereits bei der Zusammenfassung zu reinen Legendre-Fächern verloren.

Für einen festgelegten Kern F würden beispielsweise blockweise Summen von F(p) nach vollständigem Rest p mod35 ausreichen, um den W-Anteil zu bestimmen; alternativ genügen die direkt gespeicherten Summen von F(p)R(p). Eine universelle Wiederverwendung für viele Kerne verlangt entsprechend feinere gemeinsame Daten. Daraus wird hier kein neuer Zähllauf abgeleitet.

## 6. Empfohlener nächster Auftrag

1. Den bestätigten Literaturanschluss und diese exakte Projektionsidentität dokumentieren.
2. Im gesamten Bestand bei Perplexity prüfen, ob die fehlenden feineren Restklasseninformationen bereits existieren. Die hier geprüften quadratischen Aggregate reichen für den vollständigen Test nicht.
3. Einen einzigen klar definierten Projektionsrest-Test vorbereiten: Abstand und Seite, tatsächlicher F5.1-Kern, Intervall, Normalisierung und gemeinsames Blockverfahren ausdrücklich festlegen. W und Q sollen zunächst mit tatsächlichen Einzelprimzahlsummen verglichen werden, damit keine G-Näherung als zusätzliche Fehlerquelle eingeht.
4. Vor einer neuen Zählung festhalten, welche Summen fehlen und welche konkrete Aussage das Ergebnis unterscheiden würde. Erst danach eine gezielte Messung ansetzen.

Die Definition des Familienrests R_F im eingereichten Text ist als Messgröße brauchbar. Zu einer prüfbaren Behauptung wird sie erst mit einem festgelegten Gültigkeitsbereich und einer quantitativen Schranke. Der Projektionsrest ist daneben ein eigener, nun genauer identifizierter Fehlerterm.

## Reproduktion und Status

`python3 stufe_a.py` erzeugt die exakte Tabelle und JSON-Ausgabe. Die Rechnung enumeriert nur 24 Restklassen und verwendet rationale Arithmetik; sie zählt keine Primzahlen. Die allgemeine Projektionsaussage und die Vollcharakterzerlegung sind endliche Algebra. Der Übergang zum tatsächlichen Primzahlmaß bleibt offen.

Dieser Bericht ist eine eigene Gegenprüfung und keine externe fachliche Begutachtung.
