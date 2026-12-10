# Formelvergleich: Das gemittelte G-Profil und Lee–Oliver–Pozdnyakov

Stand: 19. November 2026. Eigene Herleitung im Rahmen der Gegenprüfung des von Perplexity gelieferten „Ergebnisses des begrenzten Formelvergleichs“.

## Ergebnis und genaue Reichweite

Die dort offen gelassene Gleichung (4) lässt sich für die ausdrücklich gewählte Vergleichsfamilie herleiten: **Das über alle positiven ungeraden quadratfreien Parameter glatt gemittelte G-Profil ist genau das kumulative Integral der veröffentlichten LOP-Profilformel.** Die Übereinstimmung betrifft das gesamte Profil, nicht nur die Fernfeldkonstante.

Dieser Bericht beweist eine Identität analytischer Ausdrücke. Er benötigt dafür weder GRH noch eine Ratios-Vermutung. Die Interpretation der LOP-Dichte als Grenzwert tatsächlicher lokaler Primzahlsummen verwendet dagegen die Voraussetzungen des veröffentlichten Satzes. Eine Aussage über tatsächliche kumulative Primzahlsummen wird hier nicht zusätzlich bewiesen.

Nicht enthalten sind die Übertragung auf die endliche Musterfamilie des Projekts, die Paarbedingung, eine Fehlerschranke für die numerische Implementierung oder eine Neuheitsbehauptung. Kein neuer Sieblauf und keine Änderung am Repository gehören zu dieser Prüfung.

## 1. Definitionen

Es sei \(\Phi\in C_c^\infty((0,\infty))\) nichtnegativ und nicht identisch null. Setze

\[
I=\int_0^\infty\Phi(t)\,dt,\qquad \rho=\frac4{\pi^2}I,
\qquad W_X=\sum_{\substack{d>0\\d\text{ ungerade, quadratfrei}}}\Phi(d/X).
\]

Dann gilt \(W_X/X\to\rho\). Der Charakter \(\chi_{8d}\) ist gerade und hat Führer \(D=8d\). Mit \(u=x/X\), \(t=d/X\) ist \(x/D=u/(8t)\).

Die unveränderte gerade G-Formel des Projekts lautet

\[
G_D(z)=\frac{D/\varphi(D)}{\pi\sqrt z}
 \sum_{\substack{j\ge1\\(j,D)=1}}\frac{\sin(2\pi j^2z)}{j^2}.
\]

Ihr zu untersuchendes Familienmittel ist

\[
\mathcal G_\Phi(u)=\lim_{X\to\infty}\frac1{W_X}
 \sum_{\substack{d>0\\d\text{ ungerade, quadratfrei}}}
 \Phi(d/X)G_{8d}\!\left(\frac{uX}{8d}\right),\qquad u>0.
\]

Wir zeigen zunächst die Existenz dieses Grenzwerts. Danach vergleichen wir ihn mit dem analytischen Ausdruck aus LOP v4, Gleichung (1.6):

\[
L_\Phi(u)=\frac12\sum_{a\ge1\text{ ungerade}}\frac{\mu(a)}{a^2}
 \sum_{m\ge1}(-1)^m\widetilde\Phi\!\left(\frac{m^2}{2a^2u}\right),
\]

\[
\widetilde\Phi(\xi)=\int_0^\infty\Phi(t)
 [\cos(2\pi\xi t)+\sin(2\pi\xi t)]\,dt.
\]

Die innere m-Summe wird zuerst ausgeführt. Die folgenden Umformungen begründen die anschließend verwendeten Summenvertauschungen.

## 2. Der gemeinsame arithmetische Mittelwert

Für ein festes ungerades \(j\) setze

\[
f_j(d)=2\mu^2(d)\,\mathbf1_{(d,2j)=1}\,\frac d{\varphi(d)}.
\]

Dies ist genau das Gewicht \((8d/\varphi(8d))\mathbf1_{(j,8d)=1}\) auf der gewählten Familie. Seine Dirichletreihe ist

\[
\sum_{d\ge1}\frac{f_j(d)}{d^s}=\zeta(s)H_j(s),
\]

\[
H_j(s)=2(1-2^{-s})
 \prod_{\substack{\ell>2\text{ prim}\\\ell\nmid j}}
 (1-\ell^{-s})\left(1+\frac\ell{\ell-1}\ell^{-s}\right)
 \prod_{\ell\mid j}(1-\ell^{-s}).
\]

Die Dirichletkoeffizienten von \(H_j\) sind bei \(s=1\) absolut summierbar. Für einen Primfaktor außerhalb \(2j\) beträgt die Summe der Beträge der beiden nichtkonstanten Beiträge dort \(2/[\ell(\ell-1)]\); die Summe über diese Primzahlen konvergiert. Die übrigen Faktoren sind endlich viele.

Bei \(s=1\) gilt

\[
(1-1/\ell)\left(1+\frac1{\ell-1}\right)=1,
\qquad H_j(1)=\prod_{\ell\mid j}(1-1/\ell)=\frac{\varphi(j)}j.
\]

Aus der Faltung mit der konstanten Einsfunktion und dominierter Konvergenz folgt deshalb

\[
\frac1X\sum_{d\ge1}f_j(d)F(d/X)
 \longrightarrow\frac{\varphi(j)}j\int_0^\infty F(t)\,dt
\]

für jede glatte kompakt getragene Testfunktion \(F\) in \((0,\infty)\).

Insbesondere lautet der normierte arithmetische Koeffizient

\[
\lim_{X\to\infty}\frac1{W_X}
 \sum_d\Phi(d/X)\frac{8d}{\varphi(8d)}\mathbf1_{(j,8d)=1}
=\begin{cases}
\displaystyle\frac{\pi^2}4\frac{\varphi(j)}j,&j\text{ ungerade},\\
0,&j\text{ gerade}.
\end{cases}
\]

Die Faktoren werden dabei gemeinsam gemittelt. Die Phase wird im nächsten Schritt über die Testfunktion mitgeführt; sie wird nicht durch ihren Wert bei einem typischen Führer ersetzt.

## 3. Das explizite gemittelte G-Profil

Einsetzen von \(F(t)=\Phi(t)\sqrt t\sin(\pi j^2u/(4t))\) ergibt

\[
\boxed{
\mathcal G_\Phi(u)=\frac{\pi}{I\sqrt{2u}}
 \sum_{j\ge1\text{ ungerade}}\frac{\varphi(j)}{j^3}
 \int_0^\infty\Phi(t)\sqrt t\,
 \sin\!\left(\frac{\pi j^2u}{4t}\right)dt.
}
\tag{G}
\]

Der Grenzwert darf mit der j-Summe vertauscht werden: Der normierte Mittelwert von \(2d/\varphi(d)\) über dem festen skalierten Träger bleibt beschränkt. Mit \(|\sin|\le1\) ist der Rest nach \(j>J\) daher, für festes \(u>0\), gleichmäßig in hinreichend großem \(X\) durch \(C_{\Phi,u}/J\) beschränkt.

Eine elementare solche Mittelwertschranke folgt auch aus
\(d/\varphi(d)=\sum_{e\mid d}\mu^2(e)/\varphi(e)\) und der Konvergenz von
\(\sum_e\mu^2(e)/(e\varphi(e))\).

Definiere nun

\[
B_G(u)=-1+\mathcal G_\Phi(u),\qquad A_G(u)=\sqrt u\,B_G(u),
\]

\[
F_u(r)=\int_0^\infty\Phi(t)t^{-1/2}
 \cos\!\left(\frac{\pi u r^2}{4t}\right)dt.
\]

Da der Träger von \(\Phi\) von null getrennt ist, hat die Phase in t keine stationäre Stelle. Wiederholte partielle Integration liefert für jedes \(N\ge1\)

\[
|F_u(r)|\le C_{\Phi,N}u^{-N}r^{-2N}.
\tag{S}
\]

Entsprechende Schranken gelten für die Sinusintegrale und für Ableitungen nach u, lokal gleichmäßig auf \(u>0\). Deshalb darf (G) nach der t-Integration gliedweise differenziert werden. Es folgt

\[
\boxed{
\rho\sqrt u\,A_G'(u)=
-\frac{2I}{\pi^2}
+\sqrt{\frac u2}\sum_{r\ge1\text{ ungerade}}\frac{\varphi(r)}r F_u(r).
}
\tag{D}
\]

Dies ist eine Aussage über das glatt gemittelte Profil. Die ungemittelte quadratische Fourierreihe wird nicht naiv punktweise differenziert.

## 4. Dieselbe Reihe folgt aus der LOP-Formel

Für festes ungerades a setze

\[
P_a(u)=\sum_{m\ge1}(-1)^m\widetilde\Phi\!\left(\frac{m^2}{2a^2u}\right).
\]

Die Poissonsche Summation mit alternierendem Vorzeichen, angewandt auf die Schwartz-Funktion

\[
q_a(v)=\int_0^\infty\Phi(t)e^{i\pi t v^2/(a^2u)}dt,
\]

ergibt die Theta-Transformation

\[
\boxed{
P_a(u)=-\frac I2+a\sqrt{2u}
 \sum_{j\ge1\text{ ungerade}}F_u(aj).
}
\tag{T}
\]

Zur Kontrolle der Faktoren: Mit der Fourierkonvention
\(\widehat q(\xi)=\int q(v)e^{-2\pi i v\xi}\,dv\) ist

\[
\widehat q_a(\xi)=e^{i\pi/4}a\sqrt u
 \int_0^\infty\Phi(t)t^{-1/2}e^{-i\pi a^2u\xi^2/t}dt.
\]

Der Fresnel-Schritt lässt sich zunächst mit einem Gaußfaktor regularisieren und anschließend im Distributionensinn durchführen. Die Integration gegen die glatte, von null getrennte Testfunktion ergibt die hier verwendete gewöhnliche Schwartz-Funktion. Alternierung verschiebt die dualen Frequenzen auf \(\xi=k-1/2\). Ferner gilt
\(\operatorname{Re}((1-i)e^{i\pi/4}e^{-i\theta})=\sqrt2\cos\theta\).
Die Frequenzen \(k-1/2=\pm j/2\) mit positivem ungeradem j und der getrennte Nullterm liefern genau (T).

Nach (S) konvergiert die folgende Doppelsumme absolut:

\[
\sum_{a\text{ ungerade}}\frac1a
 \sum_{j\text{ ungerade}}|F_u(aj)|
\le C_{\Phi,N}u^{-N}
 \sum_a a^{-2N-1}\sum_j j^{-2N}<\infty.
\]

Damit darf in der LOP-Reihe (T) eingesetzt und nach \(r=aj\) umgeordnet werden. Wegen

\[
\sum_{a\text{ ungerade}}\frac{\mu(a)}{a^2}=\frac8{\pi^2},
\qquad \sum_{a\mid r}\frac{\mu(a)}a=\frac{\varphi(r)}r
\]

erhält man

\[
\boxed{
L_\Phi(u)=-\frac{2I}{\pi^2}
+\sqrt{\frac u2}\sum_{r\ge1\text{ ungerade}}\frac{\varphi(r)}r F_u(r).
}
\tag{L}
\]

Die Ausdrücke (D) und (L) stimmen gliedweise überein.

## 5. Die Integrationskonstante und die gesuchte Gleichung (4)

Aus (G) folgt

\[
A_G(u)=-\sqrt u+\frac{\pi}{I\sqrt2}
 \sum_{j\text{ ungerade}}\frac{\varphi(j)}{j^3}
 \int\Phi(t)\sqrt t\sin\!\left(\frac{\pi j^2u}{4t}\right)dt.
\]

Da \(\varphi(j)/j^3\le1/j^2\), liefert dominierte Konvergenz
\(A_G(0+)=0\). Zusammen mit (D) und (L) ergibt sich, mit dem Integral an null als uneigentlichem Integral,

\[
\boxed{
-1+\mathcal G_\Phi(u)
=\frac1{\rho\sqrt u}\int_0^u\frac{L_\Phi(v)}{\sqrt v}\,dv.
}
\tag{I}
\]

Das ist genau Gleichung (4) des Perplexity-Vergleichs, jetzt als analytische Profilidentität hergeleitet. Die Existenz des uneigentlichen Integrals folgt bereits aus der Ableitungsidentität und \(A_G(0+)=0\).

## 6. Bewertung des eingereichten Vergleichs

Die Führerskalierung, die Familienmasse und die exakte Stieltjes-Identität sind richtig. Auch die Warnung ist richtig, dass punktweise lokale Grenzwerte allein keinen Austausch mit Differentiation oder Integration rechtfertigen.

Eine kleine Präzisierung beim Fernfeld: Aus \(B(u)\to-1\) allein folgt noch nicht \(uB'(u)\to0\). Der Vergleich mit einer konstanten Funktion ist zunächst nur ein Normierungstest. Für das hier hergeleitete glatt gemittelte Profil rechtfertigen die Integrationsschranken den entsprechenden Fernfeldgrenzwert tatsächlich.

Die Aussage „die Profilidentität bleibt offen“ lässt sich durch die vorstehende Herleitung ersetzen. Die andere Lücke bleibt bestehen: Die feste, aus ausgewählten kleinen Primfaktoren gebildete Musterfamilie des Projekts ist nicht die wachsende volle Familie dieses Satzes.

## 7. Konsequenz für die weitere Arbeit

1. **Einzelprimzahlprofil:** In der hier definierten glatten Vergleichsfamilie ist die analytische Grundformel eine Darstellung des bereits veröffentlichten Profils. Das ist ein Konsistenznachweis und kein Beleg für eine neue Primzahlverteilung.
2. **Endliche Musterfamilie:** Gesucht bleibt eine eigenständige Kontrolle des Fehlers beim Wechsel zur tatsächlich verwendeten Familie, einschließlich der nichtquadratischen Beiträge. Die Profilidentität liefert dafür noch keine quantitative Schranke.
3. **Primzahlpaare:** Die Abstandsfaktoren und die Überlagerung verschobener Führerprofile müssen separat begründet und auf neuen Daten geprüft werden. Hier liegt weiterhin ein möglicher eigenständiger Beitrag; dessen Neuheit ist nicht nachgewiesen.
4. **Praktischer nächster Schritt:** Zuerst diese Herleitung unabhängig gegenprüfen und als Literaturanschluss dokumentieren. Danach einen klar abgegrenzten Test der Paarerweiterung bzw. des Familienwechsels festlegen, statt weitere Einzelprimzahlkurven zur bloßen Bestätigung derselben Grundform zu zählen.

## Quellen und Status

- Lee, Oliver, Pozdnyakov: *Murmurations of Dirichlet Characters*, [arXiv:2307.00256v4](https://arxiv.org/html/2307.00256v4), insbesondere (1.5)–(1.7), Theorem 1.2 und (2.7). Theorem 1.2 setzt GRH und \(3/4<\delta<1\) voraus. Diese Voraussetzungen betreffen den dort bewiesenen Primzahlgrenzwert.
- Cowan: *Murmurations and ratios conjectures*, [arXiv:2408.12723v3](https://arxiv.org/html/2408.12723v3), insbesondere Abschnitt 2. Seine Sätze werden für die vorstehende analytische Identität nicht zusätzlich vorausgesetzt.
- Ausgangsformel des Projekts: `ausgabe/versuch5/herleitung.md`, lokaler Prüfstand aus PR #5, Commit `2666c8afaa382ddcf1ce82d65b511cb6fece1f47`. Die Formel wurde für den Vergleich nicht angepasst.
- Eingereichter Text: `Eingefügter Text(1).txt`, „Ergebnis des begrenzten Formelvergleichs“.

Die Herleitung wurde innerhalb dieser Prüfung auf getrennten Rechenwegen auf Faktoren, Parität, arithmetisches Mittel und Summenvertauschungen kontrolliert. Eine externe fachliche Begutachtung steht aus.
