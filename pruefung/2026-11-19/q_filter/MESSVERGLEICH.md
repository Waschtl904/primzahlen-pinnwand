# Vorhandene Messdaten: h=12 minus h=6, größere Seite

Nachträgliche Zerlegung des bereits ausgewerteten Erkundungsabschnitts 10⁹<p≤2·10⁹. Keine neue Zählung und kein unabhängiger Test.

Die Fehler berücksichtigen die gemeinsame Nutzung derselben Primzahlen: Jeder der 40 Blockbeiträge wird zunächst mit dem jeweiligen Paaranteil N(h,b)/N(h) zentriert. Danach werden die Residuen für h=12 und h=6 subtrahiert. Der Fehler der Differenz ist sqrt(40/39 · Summe der quadrierten Differenzresiduen).

| log₁₀ y | b₆ | b₁₂ | b₁₂−b₆ | gemeinsamer Blockfehler | Fehler bei angenommener Unabhängigkeit | Blockkorrelation | historische Modelldifferenz | Messung−Modell |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.900000000 | -0.504462892 | -0.981831129 | -0.477368237 | 0.198486243 | 0.212184669 | 0.129628474 | -0.250350702 | -0.227017535 |
| 1.400000000 | -0.206351011 | -0.578046276 | -0.371695265 | 0.174628815 | 0.193885903 | 0.190933868 | -0.299849249 | -0.071846016 |
| 0.900000000 | -0.661670936 | -0.656990673 | 0.004680263 | 0.148842250 | 0.151304293 | 0.032432744 | 0.123224783 | -0.118544520 |
| 0.400000000 | -0.212004605 | -0.993040054 | -0.781035448 | 0.126174355 | 0.152175474 | 0.322473840 | -0.802234116 | 0.021198668 |
| -0.100000000 | -1.161299378 | -0.770498870 | 0.390800508 | 0.114489627 | 0.139958119 | 0.348755097 | 0.221840359 | 0.168960148 |
| -0.600000000 | 0.264559118 | 0.429254766 | 0.164695647 | 0.083413039 | 0.154767637 | 0.735910102 | 0.055574734 | 0.109120914 |
| -1.100000000 | 0.342496845 | 0.528704772 | 0.186207927 | 0.076385939 | 0.092706583 | 0.323115262 | 0.201539018 | -0.015331091 |
| -1.600000000 | 0.406288916 | 0.364259379 | -0.042029536 | 0.079268029 | 0.078413938 | -0.022067197 | -0.000930227 | -0.041099310 |
| -2.100000000 | 0.115383617 | 0.224463634 | 0.109080017 | 0.060004521 | 0.067687632 | 0.216241341 | 0.095158354 | 0.013921663 |
| -2.600000000 | 0.135256078 | 0.116256108 | -0.018999970 | 0.052336001 | 0.066366703 | 0.388231233 | 0.027939867 | -0.046939837 |

## Auffällige Klasse

Für 10^8,5≤d<10⁹ (Index 3, log₁₀ y≈0,40) ist die gemessene Differenz **-0.781035448413 ± 0.126174354595**.
Die historische Modelldifferenz lautet -0.802234116193; Messung minus Modell ist 0.021198667779, entsprechend 0.168011 reinen Blockfehlern.

Die Rechnung enthält keine zusätzliche theoretische oder numerische Toleranz für die Modelldifferenz. Die Modellwerte stammen aus der historischen JSON-Datei; ihre Zerlegung wird gesondert geprüft.
Die 40 Blöcke liefern einen empirischen Fehler unter den bekannten Blockannahmen. Deterministischer Profilverlauf innerhalb des Intervalls und Abhängigkeit zwischen Blöcken sind dadurch nicht automatisch entfernt.

Reproduktion: `python measurement_contrast.py PFAD_ZUM_REPOSITORY`. Benötigt NumPy. Die Quelldateien werden nur gelesen.
