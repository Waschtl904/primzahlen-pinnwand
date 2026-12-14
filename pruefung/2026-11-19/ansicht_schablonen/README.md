# Schablonen überlagern: exakte Ansicht und ein gezielter Filter

19. November 2026. Ergänzung zur Gegenprüfung der lokalen Projektion. Keine neue Primzahlzählung und keine Anpassung der Versuch-5-Vorhersagen.

## Die Arbeitsansicht

![Volle lokale Maske, Legendre-Projektion und Rest](Legendre_Schablone_und_Rest.png)

- [PNG in voller Auflösung](Legendre_Schablone_und_Rest.png)
- [Druckfassung als Vektor-PDF, A3 quer](Legendre_Schablone_und_Rest.pdf) – beim Drucken auf A4 skalierbar.
- [Reproduzierbares Zeichenprogramm](zeichnen.py)
- [Vollständige rationale Tabelle und Gegenprüfung](../lokale_projektion/STUFE_A.md)

Die obere Reihe zeigt die vier Einheiten modulo 5. Die untere Reihe zeigt die Restklassen modulo 35; grau sind die nicht zu 35 teilerfremden Klassen. Jede Zelle enthält links oben die Restklasse und mittig den exakten Wert. Bei der oberen Reihe stehen W, Q und R für die entsprechenden einzelnen lokalen Faktoren; unten für ihre Produkte über 5 und 7.

Die volle Maske ist eine **auf Mittelwert 1 normierte lokale Zulässigkeitsdichte**, kein Primzahlindikator. Ihre positiven Werte sind deshalb 4/3 beziehungsweise 8/5, nicht 1. Die Zeichnung zeigt Restklassen, nicht die Behauptung, dass die beschrifteten kleinen Zahlen selbst Primzahlpaare bilden.

Für h=12 und die größere Seite lautet der Rest modulo 5, in der Reihenfolge a=1,2,3,4:

\[
r_5=(0,-2/3,+2/3,0).
\]

Die beiden nichtverschwindenden Einträge liegen in derselben Legendre-Vorzeichenklasse. Deshalb heben sie sich beim gleichmäßigen Mitteln sowohl gegen 1 als auch gegen chi_5 auf. Modulo 35 gilt entsprechend

\[
\langle R,1\rangle=\langle R,\chi_5\rangle
=\langle R,\chi_7\rangle=\langle R,\chi_5\chi_7\rangle=0,
\qquad \langle R,R\rangle=4/9.
\]

Die Klammern bezeichnen das gleichmäßige Mittel über die 24 Einheiten. Die Energie des Restes ist also nicht null. Null sind seine Korrelationen mit den quadratischen Mustern unter diesem Maß. Die entsprechende Auslöschung in den tatsächlichen Primzahldaten bleibt die offene Frage.

`zeichnen.py` berechnet die Werte mit rationaler Arithmetik, gleicht alle 24 Klassen gegen die bereits geprüfte `stufe_a.json` ab und kontrolliert die vier Orthogonalitäten vor dem Zeichnen. Benötigt wird Matplotlib. Aufruf von der Repository-Wurzel:

```sh
python3 pruefung/2026-11-19/ansicht_schablonen/zeichnen.py
```

## Ein exakter Filter für die vorhandene Modellüberlagerung

Die folgende Zerlegung ist endliche Algebra. Sie ist ein Werkzeug zum Verständnis des Modells, keine neue Verteilungsaussage über Primzahlen.

Für **einen festgehaltenen Abstand, eine Seite, eine Klasse und eine feste endliche Q-Auswahl** schreibe die Modellvorhersage als

\[
B(t)=\sum_Q b_Q(t).
\]

In b_Q stecken sämtliche ursprünglichen Führer-, Paritäts-, Koeffizienten- und Projektionsfaktoren. Sie bleiben unverändert. Definiere zwei synthetische Profile

\[
B_+(t)=\sum_Q b_Q(t),\qquad
B_-(t)=\sum_Q(-1)^{\mathbf1_{5\mid Q}}b_Q(t).
\]

Dann folgt exakt

\[
\boxed{\frac{B_+(t)-B_-(t)}2=\sum_{5\mid Q}b_Q(t).}
\]

Die halbe Summe isoliert entsprechend die Q ohne Faktor 5. Der Filter nimmt **alle** betroffenen zusammengesetzten Q mit, beispielsweise 15, 35 und 55, sofern sie in der festgelegten Auswahl liegen.

Für zwei Primzahlen ist die Vierfachzerlegung ebenso exakt:

\[
B_{\sigma_5,\sigma_7}(t)
=\sum_Q\sigma_5^{\mathbf1_{5\mid Q}}
          \sigma_7^{\mathbf1_{7\mid Q}}b_Q(t),
\qquad \sigma_5,\sigma_7\in\{-1,+1\},
\]

\[
H_{ab}(t)=\frac14\sum_{\sigma_5,\sigma_7=\pm1}
 \sigma_5^a\sigma_7^b B_{\sigma_5,\sigma_7}(t)
=\sum_{\substack{\mathbf1_{5\mid Q}=a\\\mathbf1_{7\mid Q}=b}}b_Q(t).
\]

Damit entstehen vier eindeutig definierte Anteile: Q ohne 5 und 7, nur mit 5, nur mit 7 sowie mit beiden Faktoren. Das ist die elementare Walsh-/Hadamard-Zerlegung der beiden Vorzeichenvariablen; Neuheit wird nicht behauptet.

### Was der Filter aussagt und was er nicht aussagt

- Er isoliert explizite Q-Beiträge einer festgehaltenen Modellformel. Die Normierungen, Klassen und Gewichte dürfen dabei nicht neu angepasst werden.
- Ein synthetisch umgekehrtes Koeffizientenvorzeichen ist kein neues gemessenes Primzahlpaarprofil.
- Ein Wechsel von h verändert im Allgemeinen mehrere lokale Koeffizienten und auch Projektionsgewichte. Deshalb ist eine Differenz wie B_12 minus B_6 nicht automatisch ein reiner 5-Anteil.
- Auch die Gruppe 5 teilt Q nicht kann über ihre sonstigen Gewichte vom lokalen Koeffizienten bei 5 abhängen. Die Zerlegung trennt Q-Gruppen, nicht jede mögliche Abhängigkeit von der Primzahl 5.
- Der Filter arbeitet innerhalb der beibehaltenen quadratischen Modellbeiträge. Die ausgelassenen nichtquadratischen Komponenten des lokalen Restes macht er nicht sichtbar.
- Für die unendliche Q-Reihe wäre zusätzlich der Reihenrest zu kontrollieren. Die endliche Identität selbst benötigt keine Konvergenzannahme.

Der sinnvolle nächste Einsatz wäre, die vorhandenen theoretischen Unterschiede zwischen zwei Abständen in diese vier Gruppen zu zerlegen und dadurch eine konkrete, vorab prüfbare Erwartung über ihren Ursprung zu formulieren. Eine tatsächliche numerische Auswertung dieses Filters wurde für diese Ansicht noch nicht durchgeführt.

## Faltung, Korrelation und Positivität sauber unterscheiden

Auf der logarithmischen Achse wird y/Q zur Verschiebung t-log(Q). Die vollständige Versuch-5-Überlagerung verändert allerdings zusätzlich den Charakter, dessen Führer und möglicherweise seine Parität. Sie lässt sich deshalb als Verschiebung mit Charakterverdrehung beschreiben; eine gewöhnliche skalare Faltung mit einem einzigen universellen Grundprofil folgt daraus nicht automatisch.

Eine aus Vektoren konstruierte Gram-Matrix ist positiv semidefinit. Das identifiziert sie noch nicht mit einer anderen vorgegebenen Form. Außerdem ist die nur am ersten Faktor gefensterte Paarzählung C(h)=sum_{A<n<=B} P(n)P(n+h) nicht automatisch eine positiv definite Autokorrelationsfolge: Im Fenster, das nur n=2 enthält, ist C(1)=1, aber C(-1)=0. Eine echte Autokorrelation einer beidseitig gefensterten Folge oder eine unmittelbar definierte Gram-Matrix hat die entsprechende Positivität.

Diese Präzisierung ändert weder die Definition der Paarzählung noch ihre Ergebnisse. Sie verhindert lediglich, dass aus einer Randkonvention eine nicht gerechtfertigte Positivitätsaussage abgeleitet wird.
