# Projektionsrest modulo 35: Testentwurf für einen festen Hauptfamilienkern

20. November 2026. Status: **TESTPLAN_BUDGET_OFFEN — keine neue Zählung beauftragt oder ausgeführt.**

Der Entwurf bindet genau einen bestehenden F5.1-Kern für Abstand 12 und die größere Seite. Er legt die Messgröße und die erforderlichen Daten fest. Eine fachlich begründete numerische Toleranz und ein konkretes Intervall lassen sich aus dem geprüften Bestand noch nicht ableiten. Deshalb ist dies noch keine vollständig eingefrorene Messanweisung.

## 1. Quellen und tatsächlich ausgeführte Vorbereitung

Quellstand: `Waschtl904/primzahlen-pinnwand`, Commit `fcd85e56548d211fb8a9d517bf87a8ee7a1fd074`. Die sieben gelesenen Quellen sind mit Git-Blob und selbst berechnetem SHA256 in `prepared/SOURCE_BINDINGS.json` gebunden; ihre unveränderten Textinhalte liegen in `source_payload.json`.

Maßgeblich sind:

- `abstandsregel_vorhersage.py`: Hauptfamilie, Führergrenze 10^6, 6.222 Muster, Gewichte und Entkopplung.
- `versuch5_zaehlen.py`: lokale Mittelwerte, Charakterwerte modulo 8 und Auswertung der entkoppelten Muster.
- `versuch5_lesen.py`: ursprüngliche globale Normierung des F5.1-Messwerts.
- `pruefung/2026-11-19/lokale_projektion/PRUEFURTEIL_2026-11-19.md` und `STUFE_A.md`: vollständige lokale Dichte, quadratische Projektion, Rest und vorhandene Datenlücke.
- `ausgabe/versuch5/vorhersage.md` und `pruefung/2026-11-19/versuch5/stats/BERICHT.md`: Bedeutung und Grenzen der historischen numerischen Toleranz 0,02.

Neu ausgeführt wurde ausschließlich endliche rationale Algebra: die feste Musterliste erzeugen, ihre Gewichte und ihre Walsh-Koeffizienten ausrechnen, die 24 lokalen Restklassen prüfen und ein Gleichverteilungs-Referenzmoment bestimmen. Keine Primzahl- oder Primzahlpaarzählung, keine G-/H-Profilrechnung, keine Zufallsstichprobe, keine GitHub-Schreibaktion. Historische Dateien wurden nicht verändert. Diese Vorbereitung ist ein eigener Autorenbefund mit algebraischen Kontrollen, keine neue externe Abnahme.

## 2. Genau ein unveränderlicher Musterkern

Es gilt h=12, größere Seite, also verbotener Rest 12 modulo jeder lokalen Primzahl. Verwendet werden

`L = [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]`.

Für ψ=-4,8,-8 sind die Zweierführer d_ψ=4,8,8. Die Musterliste ist vollständig:

\[
\mathcal H=\{(\psi,S):S\subseteq L,\quad d_\psi\prod_{\ell\in S}\ell\le10^6\}.
\]

Sie enthält 6.222 Muster: 2.548 für ψ=-4 und je 1.837 für ψ=8,-8. Keine Stichprobe oder nachträgliche Familienauswahl. `prepared/KERNEL_6222.csv` enthält jede Zeile mit Familie, Bitmaske, Führer und exakten Gewichten. Die Bitpositionen beziehen sich in der angegebenen Reihenfolge auf L.

Mit χ_ℓ(p)=(p/ℓ) und

\[
\mu_\ell=-\frac{\chi_\ell(12)}{\ell-2},\qquad
a_S=\prod_{\ell\in S}\frac{1-\mu_\ell}{\sqrt{1-\mu_\ell^2}},\qquad
g_{\psi,S}(p)=\psi(p)\prod_{\ell\in S}\frac{\chi_\ell(p)-\mu_\ell}{\sqrt{1-\mu_\ell^2}}
\]

ist der festgelegte Kern

\[
A=\sum_{(\psi,S)\in\mathcal H}a_S^2,\qquad
F(p)=\frac1A\sum_{(\psi,S)\in\mathcal H}a_Sg_{\psi,S}(p).
\]

Es handelt sich um den einen globalen F5.1-Nenner. Einzelne Familien werden nicht separat normiert. Für die Reste 1,3,5,7 modulo 8 sind ψ=-4: (1,-1,1,-1), ψ=8: (1,-1,-1,1), ψ=-8: (1,1,-1,-1).

Die Produkte sind rational auswertbar:

\[
a_S^2=\prod_{\ell\in S}\frac{1-\mu_\ell}{1+\mu_\ell},\qquad
a_Sg_{\psi,S}(p)=\psi(p)\prod_{\ell\in S}\frac{\chi_\ell(p)-\mu_\ell}{1+\mu_\ell}.
\]

Damit ist keine Rundung von Quadratwurzeln zur Definition nötig. Der exakte Bruch A steht in `prepared/KERNEL.json`; dezimal ist A≈5038,927730152299. Die positive Wurzel des gespeicherten `a_squared_exact` definiert a_S exakt. `a_squared_over_A_exact` ist das zugehörige normalisierte Gewicht.

`prepared/KERNEL_WALSH.csv` enthält außerdem die vollständig ausmultiplizierte Darstellung

\[
F(p)=\sum_{\psi,T} c_{\psi,T}\,\psi(p)\prod_{\ell\in T}\chi_\ell(p).
\]

Für diesen konkreten Kern ergibt die rationale Auswertung c_{ψ,T}≥0 und Σc_{ψ,T}=1. Deshalb gilt auf den gemeinsamen Einheiten |F|≤1. Bei lauter positiven Symbolen und p≡1 mod8 ist F=1. Das ist eine Schranke des ausgewählten Kerns, keine Gleichverteilungsaussage über Primzahlen.

## 3. Vollständige lokale Maske, Projektion und Zielgröße

Auf den 24 Einheiten a modulo 35:

\[
W(a)=\frac85\,\mathbf1_{a\not\equiv2\ (5),\ a\not\equiv5\ (7)},
\qquad
Q(a)=\left(1+\frac13\chi_5(a)\right)\left(1+\frac15\chi_7(a)\right),
\qquad R=W-Q.
\]

W ist die normierte lokale Dichte aus dem bestehenden Modell, kein unnormierter 0/1-Indikator. Der Faktor 8/5 muss mitgeführt werden. `prepared/LOCAL_35.csv` enthält W,Q,R und den ganzzahligen Multiplikator 15R für jede Einheit. Es gilt |R|≤16/15.

Für ein später einmalig festzulegendes Intervall I=(a,b] mit a≥100 werden **alle Einzelprimzahlen p in I** verwendet. Die Bedingung, dass p-12 prim ist, wird nicht zusätzlich verlangt. Sonst würde eine andere Messgröße entstehen.

\[
S_W=\sum_{p\in I,\ p\text{ prim}}F(p)W(p),\quad
S_Q=\sum_{p\in I,\ p\text{ prim}}F(p)Q(p),\quad
D=S_W-S_Q=\sum_{p\in I,\ p\text{ prim}}F(p)R(p).
\]

Für beide Summen wird derselbe Nenner benutzt. Insbesondere keine separate Normierung durch ΣW oder ΣQ.

Die Einheit wird definiert durch

\[
N_I=\#\{p\in I:p\text{ prim}\},\qquad x=\sqrt{ab},\qquad
E_{\rm prim}=\frac{N_I}{\sqrt{x}},\qquad \delta_{35}=\frac D{E_{\rm prim}}.
\]

Es sind ungewichtete Primzahlsummen, keine θ-Summen mit log(p). Die G-/H-Näherung geht nicht ein. Die Intervalle bleiben bis zur Budgetentscheidung numerisch unbesetzt.

**Koordinatenhinweis:** Der alte Paarzähler ordnet ein Paar nach seiner kleineren Zahl ein. Ein größeres p in (a,b] gehört dort zu einem Paar mit kleinerer Zahl in (a-12,b-12]. Bei einem späteren Vergleich mit alten Paarwerten müssen diese Grenzen und die jeweilige x-Definition ausdrücklich umgerechnet werden. Für den hier definierten Einzelprimzahltest ist I stets das Intervall der ausgewerteten größeren Variable p.

## 4. Welches Fehlerbudget tatsächlich fehlt

Die historische Zahl 0,02 ist laut Gegenprüfung eine numerische Auswertekonvention für die G-/H-Vorhersage, keine bewiesene Fehlerschranke und keine erlaubte Größe des ausgelassenen Projektionsrests. Auch die Größe des Q=5-Ausschlags einer anderen Führerklasse liefert kein Budget für diesen Hauptfamilienkern.

Für die beiden hier definierten lokalen Observablen b_W=S_W/E_prim und b_Q=S_Q/E_prim gilt exakt b_W-b_Q=δ_35. Eine gewünschte Genauigkeit ihres Austauschs wäre daher unmittelbar eine Vorgabe ε_35 in dieser Einheit.

Soll die Toleranz stattdessen aus einem übergeordneten Vorhersagebudget B abgeleitet werden, braucht man eine belegte Zuordnung. Hat diese die Form

\[
|\text{Vorhersagefehler}|\le\kappa_{35}|\delta_{35}|+B_{\rm sonst},
\]

dann wäre bei B>B_sonst und κ_35>0 die hinreichende Vorgabe

\[
\varepsilon_{35}\le\frac{B-B_{\rm sonst}}{\kappa_{35}}.
\]

Im geprüften Bestand sind weder ein solches Gesamtbudget mit reservierten übrigen Beiträgen noch dieser quantitative Transport für den vollständigen Paarvergleich gebunden. Ein rein lokaler Modulo-35-Test kontrolliert insbesondere nicht automatisch die Wechselwirkung mit allen anderen lokalen Paarbedingungen.

**Erste fehlende Festlegung:** die erlaubte Änderung des beabsichtigten Vorhersagewerts und ihre Zuordnung zur oben definierten Einheit δ_35. Ohne sie lässt sich keine wissenschaftlich begründete numerische Toleranz auswählen. Eine nach Betrachtung von D gewählte Toleranz ist ausgeschlossen.

## 5. Deterministische Messung und gemeinsame Blockauswertung

Eine vollständige Zählung aller Primzahlen eines festen Intervalls bestimmt einen endlichen Wert. Bei korrektem Sieb und kontrollierter Arithmetik hat dieser Wert keinen statistischen Stichprobenfehler. Die Streuung zwischen Teilintervallen ist ein Befund über seine örtliche Veränderung; sie ist nicht automatisch ein Konfidenzintervall für den gezählten Gesamtwert.

Die primäre Entscheidung soll deshalb auf einer arithmetischen Einschließung δ_35∈[δ_-,δ_+] beruhen. Für einen Mittelpunkt d und einen sicheren Fehler u mit |δ_35-d|≤u gilt:

| Urteil im festgelegten Intervall | Vorabregel |
|---|---|
| Hinreichend klein | |d|+u < ε_35 |
| Relevant | |d|-u > ε_35 |
| Unentschieden | Sonst, insbesondere bei Grenzberührung oder unvollständiger Zählung/Fehlerkontrolle |

Ein positives Urteil gilt für diesen Kern, diese lokale Maske und dieses Intervall. Ein negatives Urteil widerlegt die lokale Austauschgenauigkeit in diesem Geltungsbereich, nicht automatisch das vollständige Paarmodell: Andere ausgelassene Terme könnten kompensieren. Universelle oder asymptotische Aussagen folgen aus keinem der drei Ausgänge.

Die vorab festgelegten disjunkten Blöcke I_j müssen I exakt überdecken. Zu speichern sind

\[
T_{j,a}=\sum_{p\in I_j,\ p\equiv a\ (35)}F(p),\qquad
n_{j,a}=\#\{p\in I_j:p\equiv a\ (35)\},\quad (a,35)=1.
\]

D_j=Σ_a R(a)T_{j,a}; S_W,j und S_Q,j entstehen aus denselben 24 Summen. Diese gemeinsame Auswertung erhält die gesamte beobachtete Kopplung zwischen W und Q. Getrennte Fehleraddition ist unnötig und würde diese Kopplung verlieren. Grenzen, Zählvollständigkeit und Arithmetikfehler pro Block werden mitgespeichert.

Zusätzliche Summen V_{j,a}=ΣF(p)^2 dienen gegebenenfalls einer vorab begründeten Schwankungsanalyse, sind für den endlichen Wert D aber nicht erforderlich. Sollte ein statistisches Urteil über weitere Intervalle gewünscht sein, müssen dessen Zufalls-/Abhängigkeitsannahmen und Kalibrierung separat vor der Messung formuliert werden. Eine neue Primzahlstatistik lässt sich nicht aus 40 willkürlich gewählten Blöcken allein rechtfertigen.

## 6. Fehlertransport der tatsächlichen Auswertung

Die rationale Kernliste erlaubt eine genaue Spezifikation. Für eine schnelle Auswertung kann eine Tabelle über die 21 Legendre-Bits und die vier Einheiten modulo 8 benutzt werden. Sei ihre punktweise Abweichung nachweislich höchstens e_F. Werden die weiteren Summations- und Multiplikationsfehler in D durch e_sum eingeschlossen, gilt

\[
|\widehat D-D|\le\frac{16}{15}N_I e_F+e_{\rm sum}.
\]

Der erste Anteil in der normierten Größe ist höchstens (16/15)√x·e_F. Der ganzzahlige Faktor 15R(a) aus der Tabelle ermöglicht die gemeinsame Restberechnung mit nur einer abschließenden Division durch 15. Der exakte Zähler N_I wird nicht statistisch geschätzt. Die vierte Wurzel (ab)^(1/4), die Division und die Summation werden ebenfalls gerichtet eingeschlossen.

Ein möglicher Fehlerbeleg für die Kern-Tabelle nutzt die rationale Walsh-Darstellung. Bei Rundung zur nächsten binary64-Zahl, normalem Wertebereich ohne Über-/Unterlauf, 21 Additions-/Subtraktionsstufen pro Walsh-Transformation und zwei anschließenden Additionsstufen für die drei Familien lässt sich aus Σ|c|=1 ein einheitlicher Fehler mit γ_23=23u/(1-23u), u=2^-53, ableiten: e_F≤u+γ_23(1+u). Diese Formel setzt genau diesen Rechenweg voraus; sie ist keine ungeprüfte Aussage über eine beliebige Bibliotheksimplementierung. Summation, Umrechnung und die tatsächliche Implementierung müssen ihren eigenen gerichteten Nachweis erhalten.

Der zur Arithmetik verfügbare Anteil des Toleranzbudgets wird erst mit ε_35 festgelegt. Es wird keine heute angenommene Dezimalgenauigkeit stillschweigend zur Resttoleranz erklärt.

## 7. Datenbestand und technische Machbarkeit

| Bestandteil | Stand |
|---|---|
| Definition W,Q,R auf 24 Resten | Gespeichert und exakt rational reproduziert |
| Eine vollständige Hauptfamilie mit h=12-Gewichten | Jetzt als konkrete, abgeleitete 6.222-Zeilen-Liste gebunden |
| Auswertung von F aus Legendre-Bits und p mod8 | Algebraisch festgelegt; Walsh-Koeffizienten beigefügt |
| Beibehaltener quadratischer Anteil | Laut gebundenem Datenbericht aus alten prim_C-Summen für die Hauptfamilie und Q=1,5,7,35 zugänglich, abhängig von passenden Intervallgrenzen |
| Gemeinsame Summen T_j,a mit vollständigem p mod35 | Im geprüften Bestand nicht vorhanden |
| Nur Legendre-Fächer | Reichen für W und R grundsätzlich nicht aus |
| Alter Modulo-2520-Export | Reicht nur für passende kleinere periodische Kerne, nicht für den gewählten Kern mit Primzahlen bis 83 |
| Bisheriger Nutzungsstand eines zukünftigen Intervalls | Nach Auswahl ausdrücklich zu dokumentieren; bekannte Primzahlen dürfen nicht als ungesehene Daten bezeichnet werden |

Ein Durchlauf muss nur Primzahlen sieben und pro Primzahl die bestehenden 21 Legendre-Bits, p mod8 und p mod35 ermitteln. Danach genügt ein Tabellenzugriff auf F und die Addition in einen der 24 Restklassentöpfe. Es ist weder eine Prüfung der Primalität von p-12 noch eine erneute 6.222-fache Musterauswertung pro Primzahl nötig.

Eine dichte binary64-Tabelle F benötigt 4·2^21=8.388.608 Einträge, also 67.108.864 Byte (64 MiB). Eine Tabelle mit je zwei Intervallgrenzen benötigt 128 MiB, zuzüglich temporärer Arrays und segmentiertem Sieb. Die Vorbereitung über drei Walsh-Transformationen benötigt Größenordnung 3·21·2^21 Additionen/Subtraktionen. Die persistenten Messsummen benötigen nur O(24J) Speicher für J Blöcke, nicht 24 vollständige Legendre-Fächer pro Block.

Das ist ein konkreter technischer Auswertungsweg. Eine verlässliche Wallclock-Zusage fehlt ohne festes Intervall, Zielhardware und Implementierungsdurchsatz. Für diese Testfestlegung wurde kein Benchmark oder Sieblauf angeschlossen.

## 8. Quantitative Referenz für eine spätere Schwankungsplanung

Unter dem **gleichmäßigen CRT-Einheitenmaß**, nicht unter einer bewiesenen Primzahlverteilung, ergibt die rationale Auswertung für genau diesen Kern:

\[
\mathbb E_U F^2\approx0{,}00016681859554351682,\qquad
v_0:=\mathbb E_U(FR)^2\approx0{,}00004168659172406781.
\]

Die exakten Brüche stehen in `prepared/KERNEL.json`. F und R wurden dabei nicht als unabhängig behandelt: Die lokalen R²-Momente gegen 1,χ5,χ7,χ5χ7 werden mit den vier zugehörigen Walsh-Koeffizienten kontrahiert. Orthogonalität der übrigen Zeichen und der drei ψ-Familien gilt unter U. Die Rechnung ist endliche Algebra, kein gemessener Projektionsrest.

Nur unter einer zusätzlichen unabhängigen Gleichverteilungsannahme für die Primzahlreste wäre die Standardabweichung der normierten Summe ungefähr

\[
s_{\rm ref}=\sqrt{\frac{xv_0}{N_I}}.
\]

Diese Referenz liefert weder einen sicheren Fehlerbalken für Primzahlen noch einen Beleg, dass D klein ist. Sie zeigt jedoch eine Planungsgrenze: In dyadischen Intervallen I≈(L,2L] mit x≈√2 L und N_I≈L/log x ergibt sich s_ref≈√(√2 v_0 log x). Größere dyadische Intervalle verkleinern die Schwankung in der gewählten E_prim-Einheit also in diesem einfachen Modell nicht wie 1/√N. Bei x von Größenordnung 10^9 liegt diese Referenz bei ungefähr 0,035. Dies ist kein gewähltes Intervall und keine angenommene Toleranz.

Wer eine statistische Halbbereite m mit einem festgelegten Multiplikator z erreichen möchte, bräuchte selbst unter diesem Referenzmodell N_I≥z²xv_0/m². Ohne akzeptierte Verteilungsannahmen und ohne m ist das keine Freigabe einer Datenerhebung. Für die deterministische Intervallentscheidung aus Abschnitt 5 ist dagegen der arithmetische Einschluss maßgeblich.

## 9. Verbindlicher Ausgang dieses Arbeitsblocks

Erstellt sind der genaue Kern, die normierten lokalen Masken, die Zielgröße, das minimale Datenschema, der Fehlertransport, ein konkreter Auswertungsweg und eine klar begrenzte Referenz zur Trennschärfe. Die vorhandenen Dateien wurden nicht verändert.

Noch offen sind in dieser Reihenfolge:

1. Gewünschte Vorhersagegenauigkeit und Zuordnung zu δ_35; daraus eine begründete Resttoleranz.
2. Genau ein Intervall, sein bisheriger Nutzungsstand und seine vollständigen Blockgrenzen.
3. Für diesen Stand der konkrete arithmetische Fehlernachweis, Ausführungsaufwand und Ressourcenrahmen.

Es wird kein Intervall nachträglich anhand von D ausgewählt, keine Präzisionsleiter gestartet und kein unentschiedenes Ergebnis automatisch durch einen weiteren Lauf ersetzt. **Kein neuer Zähllauf ist aus diesem Entwurf bereits quantitativ gerechtfertigt.** Die erste offene Annahme ist jetzt prüfbar formuliert; ihre zulässige Größe ist noch nicht fachlich festgelegt.

## Reproduktion der Vorbereitung

`python build_kernel.py` erzeugt ausschließlich `prepared/` neu. Das Skript enthält kein Primzahlsieb und importiert keinen historischen Zähler. Es bindet die sieben Originalquellen, erzeugt die endlichen Kern- und Resttabellen und prüft 28 fest vorgegebene Vorzeichen-/Modulo-8-Eingaben durch direkte rationale Mustersumme gegen die ausmultiplizierte Darstellung. Es startet keine Messung.
