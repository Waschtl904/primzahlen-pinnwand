# Arithmetisches G-Mittel und numerischer LOP-Vergleich

19.11.2026. Hier werden ausschließlich die beiden Profilformeln verglichen. Keine Primzahlzählung, keine Änderung des Repositorys und kein Test neuer Primzahldaten.

Referenz: Lee–Oliver–Pozdnyakov, *Murmurations of Dirichlet Characters*, arXiv:2307.00256v4, Gleichungen (1.6), (1.7), (1.9), (1.10): https://arxiv.org/html/2307.00256v4 . Die Identifikation dieses Literaturprofils mit einem Grenzwert über Primzahlen setzt dort GRH voraus.

## 1. Der gekoppelte arithmetische Koeffizient

Sei d positiv, ungerade, quadratfrei, gewichtet mit Φ(d/X), wobei Φ glatt ist und kompakten Träger in (0,∞) besitzt. Für festes j ist

\[
A_j=\lim_{X\to\infty}\frac{\sum_d\Phi(d/X)\frac{8d}{\varphi(8d)}\mathbf1_{(j,8d)=1}}{\sum_d\Phi(d/X)}
=\begin{cases}
0,&2\mid j,\\
\dfrac{\pi^2}{4}\dfrac{\varphi(j)}j,&2\nmid j.
\end{cases}
\]

Die beiden arithmetischen Faktoren werden gemeinsam gemittelt. Unter der quadratfreien ungeraden Familie ist für p>2 die lokale Teilbarkeitswahrscheinlichkeit 1/(p+1). Für p∤j ist der lokale Mittelwert

\[
\frac p{p+1}+\frac1{p+1}\frac p{p-1}=\frac{p^2}{p^2-1}.
\]

Für p|j darf d nicht durch p teilbar sein, was stattdessen p/(p+1) liefert. Der relative Faktor ist (p−1)/p. Somit ergibt sich

\[
2\prod_{p>2}(1-p^{-2})^{-1}\prod_{p\mid j}(1-p^{-1})
=\frac{\pi^2}{4}\frac{\varphi(j)}j.
\]

Ein Weg ohne probabilistische Interpretation: Für ungerades j hat die Dirichletreihe von
\(f_j(d)=2\mu^2(d)\mathbf1_{d\text{ ungerade},(d,j)=1}d/\varphi(d)\)
die Form

\[
2\prod_{p\nmid 2j}\left(1+\frac p{p-1}p^{-s}\right)=\zeta(s)H_j(s),\qquad H_j(1)=\frac{\varphi(j)}j.
\]

Die Koeffizienten von H_j sind bei s=1 absolut summierbar. Denn für p∤2j ist der lokale Faktor
\(1+p^{-s}/(p-1)-p^{1-2s}/(p-1)\), dessen nichtkonstante absolute Beiträge bei s=1 insgesamt 2/[p(p−1)] betragen. Das elementare Mittelwertargument für eine Faltung mit 1 ergibt den Mittelwert φ(j)/j. Division durch die Familienmasse 4/π² liefert A_j. Glatte zusätzliche t-Gewichte werden durch partielle Summation einbezogen.

## 2. Das vollständig gemittelte G-Profil

Schreibe I=∫₀∞Φ(t)dt. Mit D=8d und z=u/(8t) folgt

\[
G_\Phi(u)=\frac{\pi}{\sqrt{2u}\,I}
\sum_{j\ge1,\ j\text{ ungerade}}\frac{\varphi(j)}{j^3}
\int_0^\infty\Phi(t)\sqrt t\,
\sin\!\left(\frac{\pi j^2u}{4t}\right)dt.
\]

Der Wechsel von Familienmittel und j-Reihe lässt sich über |sin|≤1, die konvergente Reihe Σj⁻² und einen gleichmäßig beschränkten Familienmittelwert von 2d/φ(d) kontrollieren. Der positive kompakte Träger von Φ hält t von null fern.

Die daraus über die im Ausgangstext angegebene kumulativ-lokale Umrechnung erhaltene Dichte lautet

\[
L_\Phi^{(G)}(u)=-\frac{2I}{\pi^2}
+\sqrt{\frac u2}\sum_{j\ge1,\ j\text{ ungerade}}\frac{\varphi(j)}j
\int_0^\infty\frac{\Phi(t)}{\sqrt t}
\cos\!\left(\frac{\pi j^2u}{4t}\right)dt.
\]

Nach der glatten t-Integration fällt der j-Term auf jedem kompakten u-Intervall innerhalb (0,∞) schneller als jede Potenz von j: Die Phase 1/t hat auf dem Träger keine stationäre Stelle. Daher ist hier auch die Ableitung des gemittelten G-Profils kontrollierbar.

## 3. Warum gerade dieselben Koeffizienten bei LOP erscheinen

Für r>0 liefert die Jacobi-Theta-Transformation, distributions- beziehungsweise Abel-regularisiert,

\[
\sum_{m\ge1}(-1)^m\bigl(\cos(\pi r m^2)+\sin(\pi r m^2)\bigr)
=-\frac12+\sqrt{\frac2r}\sum_{j\ge1,\ j\text{ ungerade}}
\cos\!\left(\frac{\pi j^2}{4r}\right).
\]

Einsetzen von r=t/(a²u) in die LOP-Reihe ergibt den konstanten Teil
\(-I\sum_{a\text{ ungerade}}\mu(a)/a^2/4=-2I/\pi^2\).
Im oszillierenden Teil wird bei n=aj der Koeffizient

\[
\sum_{a\mid n}\frac{\mu(a)}a=\frac{\varphi(n)}n.
\]

Damit entsteht genau die Reihe für \(L_\Phi^{(G)}\). Die glatte Integration macht die transformierten Summen rasch konvergent. Das ist die konkrete algebraisch-analytische Identität, die im gelieferten begrenzten Vergleich noch offen gelassen wurde. Die begleitende numerische Rechnung ist eine Kontrolle dieser Umformung, nicht deren Beweis.

Diese Identität der Profilformeln beweist weder einen Satz über die besondere endliche Musterfamilie noch die Übertragung auf Primzahlpaare. Auch der Übergang von lokalen Grenzwerten einer Primzahlsumme zu ihrem kumulativen Grenzwert benötigt die im Ausgangstext genannten zusätzlichen Kontrollen, falls er auf diesem Weg erfolgen soll.

## 4. Numerische Kontrolle ohne Primzahlen

Verwendet wurde die feste glatte Funktion

\[
\Phi(t)=\begin{cases}\exp[-1/(1-4(t-1.5)^2)],&1<t<2,\\0,&\text{sonst}.\end{cases}
\]

Geprüft wurden u=1/8, 1/4, 1/2, 1, 2, 4, 8, 16. Die direkte LOP-Doppelsumme wurde unabhängig von der transformierten φ(j)/j-Reihe ausgewertet. Die Fourier-Integrale benutzen Gauss-Legendre-Quadratur mit 512, 1024 und 2048 Punkten und Frequenzgrenzen 80, 160 und 320.

Die äußere Möbiussumme wurde zunächst bei a=15,31,63 abgebrochen. Für ihre Konvergenz wurde zusätzlich der bekannte konstante Rest
\(-I(8/\pi^2-\sum_{a\le A,\ a\text{ ungerade}}\mu(a)/a^2)/4\)
separat ergänzt. Dies ist transparent als Beschleunigung der numerischen Kontrolle gekennzeichnet; es ersetzt keine analytische Restabschätzung. Für u=1/8 wurde der äußere Abbruch zusätzlich auf a=127 erhöht.

| u | transformierte lokale Dichte L | Differenz direkte LOP-Summe mit konstantem Rest minus transformierte Reihe |
|---:|---:|---:|
| 0,125 | −0,0042487108699 | +3,29·10⁻¹¹ (a≤127) |
| 0,25 | +0,0212311493456 | +3,96·10⁻¹⁰ |
| 0,5 | +0,0613126017003 | +2,35·10⁻¹¹ |
| 1 | +0,0825043716902 | −1,47·10⁻¹⁰ |
| 2 | −0,0100793973433 | +4,40·10⁻¹⁰ |
| 4 | −0,1827569889719 | +9,16·10⁻¹¹ |
| 8 | −0,1642603776364 | −3,37·10⁻¹⁰ |
| 16 | −0,1826101890016 | +2,39·10⁻¹⁰ |

Ohne die konstante Restergänzung bleibt beim Abbruch a≤63 der erwartete fast konstante Fehler von etwa −1,53·10⁻⁵. Die analytisch differenzierte G-Reihe reproduziert die transformierte lokale Dichte bis auf Gleitkommarundung.

Dateien: `compare.py` und `comparison.json`. Abhängigkeiten: NumPy, SciPy, SymPy. Aufruf: `OPENBLAS_NUM_THREADS=1 python compare.py`. Insgesamt etwa 23 Sekunden im Prüflauf. Das Skript erzeugt keine Primzahldaten.
