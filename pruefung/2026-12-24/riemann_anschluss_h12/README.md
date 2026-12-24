# Wie weit reicht die neue Riemann-Arbeit für Versuch 5?

**Für Abstand 12 bei log₁₀ y = −1,60 lässt sich ein Teil der Rechnung theoretisch beschränken. Die Schranke lässt aber beide Vorzeichen und den gesamten beobachteten Ausschlag zu.** Banks’ Satz 1.2 aus der Darstellung des neuen Beweises behandelt eine andere Summe. Aus der Dirichlet-GRH folgt über einen publizierten Satz von Grenié und Molteni eine explizite Schranke für das tatsächlich verwendete, ungefilterte Einzelprimzahlprofil. Hier ist ihre Größe in den Einheiten der Pinnwand.

| Endpunkt | Einzelprimzahlen im Fenster | Messwert des ungefilterten Profils | Obergrenze für seinen Betrag, aufgerundet |
|---|---:|---:|---:|
| größer | 47.374.752 | +0,279557 | 862 |
| kleiner | 47.374.753 | +0,358487 | 740 |

Die Rechnung verwendet die archivierten 92.358 Muster und die Zellaggregate. Zum Vergleich beträgt in derselben mittleren Klasse das über die beobachteten Paarhäufigkeiten standardisierte S−M im Seitenmittel +0,083527. Die Tabelle beschränkt eine Vorstufe dieser Größe. Ein Fehlerbalken für S−M oder für die Wölbung über drei Klassen folgt daraus nicht. [Rechenergebnisse als CSV](einzelkern.csv) · [Archivierte Messgrößen und Modellwerte](../../2026-12-23/profildiagnose/flanken_h12/zellgewichtung/profile.csv)

## Was Banks’ Satz 1.2 erfasst

Sei $q_0$ ein positives Vielfaches von 18.480 und $d$ eine Hilfsprimzahl mit $d\equiv q_0/2-1\pmod{q_0}$. Für den Legendre-Charakter $\chi_d$ betrachtet Banks eine kumulative Summe bis $t$ mit Gewicht

$$
\mathbf{1}_{n\equiv1\pmod{q_0}}\,\Lambda(n)\,(1-\chi_d(n))\,(1/n-1/t).
$$

Nach Abzug von $\log(t)/\varphi(q_0)$ und einer von $q_0,d$ abhängigen Konstanten heißt der Rest $R_{q_0}(t)$. Für jedes $\varepsilon>0$ gilt für hinreichend große $t$ die einseitige Schranke $R_{q_0}(t)\le(128\varphi(q_0)+32)t^{-1/2+\varepsilon}$. Der Satz gibt keinen numerischen Startwert für unser Fenster an. [Banks, §1.2, Gleichungen (1.1)–(1.2) und Satz 1.2](https://arxiv.org/html/2612.09198v1#S1.SS2)

Drei Unterschiede entscheiden über die Anwendbarkeit.

| Merkmal | Satz 1.2 | Versuch 5 |
|---|---|---|
| Auswahl | Eine Restklasse mit besonderem Hilfscharakter | Im Ausgangsprofil alle Einzelprimzahlen. Bei der Partnerrest-Auswahl je Endpunkt 15 von 24 Einheiten modulo 35 |
| Gewicht | Von-Mangoldt-Gewichte auf Primzahlpotenzen und glatter Faktor bis zur Obergrenze | Primzahlen in einem scharf begrenzten Intervall mit seitenspezifischem Mustergewicht |
| Fehler | Einseitig, ab einer nicht bezifferten Schwelle | Für einen vorzeichenbehafteten Kontrast in einem bestimmten Fenster braucht es quantitative Kontrolle beider Richtungen oder eine passende direkte Kontrastschranke |

Schon beim kleinsten erlaubten $q_0=18.480$ hebt sich jeder der 24 invertierbaren Reste modulo 35 zu 160 invertierbaren Restklassen modulo 18.480. Die 15 zulässigen Reste entsprechen also 2.400 solcher Klassen. Der Satz erfasst die eine Klasse 1 modulo 18.480. Auch zwei obere Schranken an den Intervallenden ergeben durch Subtraktion keine obere Schranke für ihre Differenz. Damit bleibt der in Schritt 2 der Herleitung angenommene mittlere Profilverlauf offen. [Herleitung, Schritte 2 und 3](../../../ausgabe/versuch5/herleitung.md)

## Eine tatsächlich anwendbare Konsequenz der Dirichlet-GRH

Schreibe $T_s$ für den archivierten Wert „alle“ auf der Seite $s$. Die Zählgrenzen sind $(10^9,2\cdot10^9]$ für die kleinere Seite und um 12 nach rechts verschoben für die größere. Mit $N_s$ Einzelprimzahlen und $x_*=10^9\sqrt2$ gilt

$$
T_s=\frac{\sqrt{x_*}}{N_s}\sum_{p\in I_s} F_s(p).
$$

$F_s$ ist das projektübliche entkoppelte Mustergewicht einschließlich seines Nenners $Z_s=\sum_J a_J^2$, wobei über alle drei Musterfamilien summiert wird. Die Rohführer dieser Klasse reichen von 31.625.217.052 bis 99.996.421.868. Durch Ausmultiplizieren der zentrierten Faktoren entstehen auch kleinere Führer. Für eine lokale Primzahl $\ell$ setze $u=\ell-2$ und $e=u\mu_{s,\ell}\in\{-1,1\}$. Einschließlich des Faktors aus $a_J$ lautet der lokale Beitrag $(u\chi_\ell-e)/(u+e)$. So ergibt sich auf den ausgewerteten Primzahlen die endliche Entwicklung $F_s=\sum_D c_{s,D}\chi_D$ in primitive quadratische Charaktere. Die Grundcharaktere mit Führer 4 oder 8 bleiben in jedem Summanden erhalten. Gleiche Charaktere werden **vor** der Betragsbildung zusammengefasst. [Zählkonvention und Konstruktion](../../../pruefung/2026-11-19/versuch5/counts/pilot_v5.py) · [Zellgewichtungsanalyse](../../2026-12-23/profildiagnose/flanken_h12/zellgewichtung/README.md)

Für einen quadratischen Charakter zum Fundamentaldiskriminanten $D$ gilt $\zeta_{\mathbb Q(\sqrt D)}=\zeta L(\cdot,\chi_D)$. Damit deckt die Dirichlet-GRH die Nullstellenannahme von Grenié und Molteni für jeden hier benötigten Zahlkörper. Korollar 1.2, angewandt auf die zwei Frobeniusklassen des quadratischen Zahlkörpers über den rationalen Zahlen, gibt für $t\ge2$

$$
\left|\sum_{p\le t}\chi_D(p)\right|\le B_D(t)
=\sqrt t\left[\left(\frac1{2\pi}+\frac3{\log t}\right)\log|D|
+2\left(\frac{\log t}{8\pi}+\frac1{4\pi}+\frac6{\log t}\right)\right].
$$

Dazu subtrahiert man die beiden Zählungen der zerlegten und trägen Primzahlen. Ihre logarithmischen Integrale heben sich auf. Bei verzweigten Primzahlen ist der Charakterwert null. Diese zweiseitige Schranke gilt auch bei $|D|>t$. Das Korollar stammt von 2019. Die Verbindung zur neuen Arbeit ist die Dirichlet-GRH als seine hier ausreichende Voraussetzung. Für die eigenen Aussagen wird diese Voraussetzung ausdrücklich mitgeführt. [Grenié und Molteni, Korollar 1.2](https://arxiv.org/pdf/1709.07609v3#page=3) · [Faktorisierung der Zetafunktion, MIT Lecture 20, S. 1](https://math.mit.edu/classes/18.785/2018fa/LectureNotes20.pdf) · [Clay-Mitteilung vom 23. Dezember 2026](https://www.claymath.org/news/millennium-prize-problems-update-2/)

Für $I_s=(a_s,b_s]$ ist somit
$$
|T_s|\le\frac{\sqrt{x_*}}{N_s}\sum_D |c_{s,D}|\,[B_D(a_s)+B_D(b_s)].
$$

Mit den tatsächlichen Koeffizienten sind die Summen $\sum_D|c_{s,D}|$ gleich 1,458933 und 1,248774 (größere bzw. kleinere Seite). Die rechte Seite beträgt rund **861,603751** und **739,185594**. Zwei Informationsverluste sind hier sichtbar. Bei der Subtraktion der Endpunktzählungen addieren sich ihre Fehlergrenzen. Bei der Summation über die Charaktere addieren sich nochmals Beträge. Die Messung kann durch das Zusammenspiel der Vorzeichen viel kleiner ausfallen. Die Grenzen sind keine Schätzwerte für den tatsächlichen Fehler.

## Urteil für die Forschung

Für den ungefilterten Einzelprimzahlkern gibt es eine mathematisch passende, numerisch grobe Schranke. Sie kontrolliert den Betrag um null. Die Modellrechnung braucht eine präzise, vorzeichenbehaftete Aussage um ihren vorhergesagten Verlauf. Der Wechsel zur lokalen Maske, die empirische Paarstandardisierung und schließlich die Paarselektion erfordern weitere Argumente. Der positive oder negative Beitrag einer Seite und die Ursache der Spitze bei −1,60 bleiben offen. Ein aussagekräftiger Anschlusssatz müsste die gewichtete **Summe über die Musterfamilie** mit ihrem Hauptterm und einer im endlichen Fenster kleinen Restschranke kontrollieren. Auf Basis dieser Prüfung gibt es keinen Anlass, die eingefrorene Formel zu ändern.

Für Objekt X wäre gesondert zu prüfen, ob eine konkrete Gitterungleichung der neuen Arbeit mit den Räumen, der Form und der verlangten Schrankenrichtung eines offenen Objekt-X-Lemmas übereinstimmt. Die Auswertung hier betrifft ausschließlich die Pinnwand.

## Reproduktion

Vom Repository-Stamm mit Python 3.11 oder neuer und NumPy ausführen. Die archivierten Zellzahlen und Gewichte genügen. Die erste Rechnung entwickelt die Charakterkoeffizienten mit ganzzahligen Zählern und wertet die Logarithmen mit 48 Dezimalstellen aus. Die Gegenrechnung multipliziert die einzelnen Mustermonome direkt aus.

```bash
pfad=pruefung/2026-12-24/riemann_anschluss_h12
python3 "$pfad/einzelkern.py" --repo . > /tmp/pinnwand-einzelkern.csv
python3 "$pfad/gegenprobe.py" /tmp/pinnwand-einzelkern.csv
diff "$pfad/einzelkern.csv" /tmp/pinnwand-einzelkern.csv
```

[Rechnung](einzelkern.py) · [Direkte Gegenprobe](gegenprobe.py) · [Alle numerischen Ergebnisse](einzelkern.csv)
