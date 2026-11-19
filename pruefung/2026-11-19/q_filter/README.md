# Welche Q-Gruppen erklären den Profilunterschied?

**Abstand 12 minus Abstand 6, größere Zahl, bestehende Erkundung von Versuch 5.**

Die auffällige Klasse wird im beibehaltenen Modell hauptsächlich von Beiträgen mit **5 | Q und 7 ∤ Q** unterschieden. Ihr Beitrag zur Differenz beträgt −0,600694 bei insgesamt −0,802234. Die beiden Gruppen mit Faktor 7 kompensieren sich nahezu. Das Ergebnis ist eine nachträgliche Erklärung vorhandener Modellwerte, kein neuer Vorhersagetest.

![Vier Q-Gruppen und der bestehende Messvergleich](Q_Filter_12_minus_6.png)

[Druckfassung als Vektor-PDF](Q_Filter_12_minus_6.pdf) · [vollständige Gruppentabelle](gruppen.csv) · [alle Einzelbeiträge](einzelbeitraege.csv)

## Ergebnis in der auffälligen Klasse

Untersucht wird der vorhandene Abschnitt **10⁹ < p ≤ 2·10⁹**, Seite `gross`, Klasse $10^{8{,}5} \le D < 10^9$ mit **30.717 Mustern**. Die ursprüngliche Lagekoordinate ist log₁₀ y ≈ 0,40; genauer 0,40051499783199, mit x = √(10⁹ · 2·10⁹) und dem geometrischen Klassenmittel für D. Alle Angaben haben dieselbe Normierung b wie das bestehende Profil.

| Explizite Q-Teilbarkeit | Modell h = 6 | Modell h = 12 | Differenz h = 12 − h = 6 |
|---|---:|---:|---:|
| 5 ∤ Q, 7 ∤ Q | −0,358620 | −0,559172 | **−0,200552** |
| 5 ∣ Q, 7 ∤ Q | +0,235769 | −0,364926 | **−0,600694** |
| 5 ∤ Q, 7 ∣ Q | −0,077464 | −0,104503 | **−0,027039** |
| 35 ∣ Q | −0,010530 | +0,015521 | **+0,026051** |
| Gesamt | −0,210845 | −1,013079 | **−0,802234** |

Die letzten beiden Gruppen ergeben gemeinsam −0,000988. Das ist eine Kompensation, keine Aussage, dass ihre Einzelbeiträge fehlen. Auch die erste Gruppe trägt mit −0,200552 erheblich zum Unterschied bei.

Zur früheren Vermutung über Q = 5: Dieser einzelne Term liefert −0,609462. Die übrigen 39 Q der Gruppe „5 ∣ Q, 7 ∤ Q“ liefern zusammen +0,008767. Damit dominiert Q = 5 hier tatsächlich, **nach vollständiger Einbeziehung der zusammengesetzten Terme**. Diese Beobachtung gilt für die gewählte Klasse und Modelldifferenz; sie ist keine allgemeine Dominanzaussage.

## Vergleich mit den vorhandenen Messwerten

Aus den bestehenden 40 Zählblöcken folgt

$$
\Delta b_{\mathrm{Messung}}=-0{,}781035\pm0{,}126174,
\qquad
\Delta b_{\mathrm{Modell}}=-0{,}802234.
$$

Messung minus Modell beträgt +0,021199, entsprechend 0,168 gemeinsamen Blockfehlern. Die positive Blockkorrelation von 0,32247 wird berücksichtigt. Eine unzulässige Annahme unabhängiger Seiten ergäbe stattdessen einen Fehler von 0,152175.

Hier wird nur die **gesamte** Messdifferenz verglichen. Die vier Gruppen sind Modellbeiträge, keine separat gemessenen Kurven. Der Blockfehler ist eine empirische Streuungsschätzung unter den Blockannahmen, keine bewiesene Fehlerschranke; eine zusätzliche Modellunsicherheit ist darin nicht enthalten. Einzelheiten und alle zehn Klassen stehen in [MESSVERGLEICH.md](MESSVERGLEICH.md).

## Unveränderte Rechnung und vollständige Auswahl

Datengrundlage ist Commit `2666c8afaa382ddcf1ce82d65b511cb6fece1f47`. Die Funktion `Klasse.vorhersage(..., einzeln=True)` konnte Einzelbeiträge bereits ausgeben. **Der ursprüngliche Modellcode wurde nicht geändert.** Nur diese vorhandene Ausgabe wurde neu genutzt, anschließend nach Q gruppiert.

Die 20 ursprünglichen Modellwerte — zehn Klassen für jeweils h = 6 und h = 12 — werden bitgleich reproduziert. Alle Klassen des historischen Modellprofils sind enthalten; die auffällige Klasse wurde nicht allein exportiert. Der neue Export lief hier etwa 25 Sekunden. Es fand keine Primzahlzählung statt.

Unverändert bleiben `M_TAFEL=131072`, `J_TAFEL=1500`, `E_MAX=150`, `Y_MIN=2e-5`, `C_MIN=0.002`, `Q_MAX=3000`, `N_GROSS=12000`, `N_KLEIN=1500`, `C_GROSS=0.05` und Zufallsstartwert 0. Auch die abstandsabhängigen Mustergewichte und Normierungen bleiben jeweils erhalten.

Beide Abstände wählen dieselben **191 quadratfreien Q**: 119 in Gruppe 00, 40 in Gruppe 10, 24 in Gruppe 01 und 8 in Gruppe 11. Die vollständigen Auswahlen und ihre Vereinigung stehen in [beitraege.json](beitraege.json). `selected` bezeichnet die Koeffizientenauswahl, `emitted` einen tatsächlich ausgegebenen Einzelbeitrag; nicht ausgegebene Beiträge stehen mit null in der gemeinsamen Tabelle. Die Abbruchregel wurde nicht verändert.

Für diese Abstände wurde zusätzlich exakt rational geprüft:

$$
c_Q(12)=\chi_Q(2)c_Q(6).
$$

Diese Beziehung gilt für die Koeffizienten. Für die vollständigen Beiträge b_Q gilt sie wegen der ebenfalls abstandsabhängigen Gewichte und Normierungen nicht automatisch.

## Drei Gegenchecks

1. **Rekonstruktion:** Die vier Gruppen ergeben für jede Seite und Klasse das ursprüngliche Modellprofil. Größte Differenz durch neue Summationsreihenfolge: 8,88·10⁻¹⁶.
2. **Zweiter Weg:** Die vier künstlichen Vorzeichensummen werden direkt aus den Einzelbeiträgen gebildet und mit der Walsh-Matrix zurücktransformiert. Größte Differenz zur direkten Gruppierung: 5,55·10⁻¹⁷.
3. **Auswahlkontrolle:** Ein getrennt geschriebenes Prüfprogramm rekonstruiert die 191 Q und ihre Koeffizienten mit rationaler Arithmetik. Auswahl, Koeffizientenidentität und Gruppen stimmen. Seine direkte Neusummation aller Einzelbeiträge weicht höchstens 1,11·10⁻¹⁵ vom historischen Gesamtwert ab.

Die zusätzlichen Prüfwege kontrollieren Auswahl und Weiterverarbeitung unabhängig. Sie sind **keine zweite Implementierung der ursprünglichen Theorie-Numerik**. Die kleinen Rekonstruktionsdifferenzen sind keine Fehlerschranken für Reihenabbrüche, Interpolation oder Musterstichproben. Siehe [GRUPPEN_AUDIT.md](GRUPPEN_AUDIT.md) und [groups_audit.json](groups_audit.json).

## Reproduktion

Aus der Repository-Wurzel, mit Python und NumPy für die ursprüngliche Theorie sowie Matplotlib für die Grafik:

```sh
python3 pruefung/2026-11-19/q_filter/zerlegen.py --repo .
python3 pruefung/2026-11-19/q_filter/audit_groups.py pruefung/2026-11-19/q_filter/beitraege.json .
python3 pruefung/2026-11-19/q_filter/measurement_contrast.py .
python3 pruefung/2026-11-19/q_filter/zeichnen.py
```

Der erste Aufruf wiederholt nur die bestehende Modellrechnung. Die beiden nächsten prüfen vorhandene Dateien; sie zählen keine Primzahlen. Das Gruppenprüfprogramm benötigt ausschließlich die Python-Standardbibliothek. Alle Ausgaben werden im Prüfunterordner geschrieben. Der Export prüft vor dem Import die SHA-256-Werte von Modellcode und Referenzprofil.

| Originaldatei im Repository | SHA-256 |
|---|---|
| `versuch5_theorie.py` | `2db8f6a29a78ce40542aa8cebab7894989d8abb1539768f348d40e3e7f850ba6` |
| `ausgabe/versuch5/theorie_erkundung_1e9.json` | `99b54cec9cbb648adbb2984c0f6c87a534b62a2e7af94771e1fd21a4d0665d27` |
| `ausgabe/versuch5/erkundung_1e9.npz` | `0c814c808b7b490d8964c0c1b2be6e1b870428c24eb3c3bf0a60b46d7a9bff15` |

## Was daraus folgt — und was offen bleibt

Die Erklärung durch die Q-Beiträge trägt für diese vorhandene Modelldifferenz quantitativ: Die Gruppe mit 5 ∣ Q und 7 ∤ Q liefert den Hauptbeitrag, während sich die beiden Gruppen mit Faktor 7 fast aufheben. Das ist eine nachvollziehbare mechanistische Erklärung **innerhalb des beibehaltenen Modells**.

Die Benennung „5-Effekt“ wäre weiterhin zu weitgehend: Andere Faktoren können auch bei 5 ∤ Q von h modulo 5 abhängen. Die Rechnung isoliert explizite Q-Teilbarkeit und hält alle anderen ursprünglichen Rechenregeln fest.

Als nächster abgegrenzter Schritt bietet sich eine Zerlegung des dominanten Q = 5-Beitrags in die bereits vorhandenen Charakterfamilien und die Verschiebungs-, Gewichts- und Normierungsfaktoren an. Auch das wäre zunächst eine nachträgliche Modellanalyse. Eine neue Vorhersage müsste daraus erst abgeleitet und vor dem Blick auf passende neue Daten festgelegt werden.

Der nichtquadratische Projektionsrest bleibt separat offen. Die vorliegende Zerlegung kontrolliert ihn nicht und erzeugt keinen zulässigen Objekt-X-Operator. Objekt X wurde nicht verändert; PR #5 wird durch diese Ergänzung nicht gemergt.
