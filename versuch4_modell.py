#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 4 der Primzahlen-Pinnwand: Wann gilt −K/2? – Modell aus den alten Daten (Erkundung)
===========================================================================================

ERKUNDUNG, KEIN TEST. Liest ausgabe/versuch4/erkundung.json (versuch4_erkunden.py) und leitet daraus ein Modell für die
Abschwächung ab, das danach an neuen Daten geprüft wird (versuch4_zaehlen.py, versuch4_auswerten.py).

Größen:
    y = x / d        Zählgrenze durch Führer. Für einen Zählabschnitt (lo, 2·lo] wird x = lo·√2 gesetzt.
    E = N / √x       Einheit: Zahl der Paare des Abschnitts durch die Wurzel der Zählgrenze. K wächst wie diese Größe.
    b = Messwert F5.1 der Muster einer Führerklasse, geteilt durch E
    k = ΔK / E       Fast-Paare des Abschnitts in derselben Einheit

Modell (für Abstände, die durch 3 teilbar sind; angepasst an den Sechser-Paaren, größere und kleinere Zahl):
    b(y) = Rand(y) − ½ · k · Anteil(y)
Anteil(y) ist der Teil der Vorhersage −K/2, der bei diesem y ankommt (Zielwert 1). Rand(y) ist eine Struktur bei d ≈ x,
die nicht von K abhängt. Beide werden je Klasse von y aus den drei Abschnitten (10^8, 2·10^8], (10^10, 2·10^10], (10^11, 2·10^11] geschätzt;
sie haben dasselbe y-Raster wie der Testabschnitt (10^9, 2·10^9]. Der Abschnitt (10^9, 2·10^9] der Sechser-Paare bleibt
heraus, weil dort dieselben Primzahlen vorkommen wie im Test.

Ausgabe: ausgabe/versuch4/modell.json und erkundung.md
"""
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch4")
with open(os.path.join(AUS, "erkundung.json"), encoding="utf-8") as f:
    D = json.load(f)
KANTEN = np.array(D["kanten"])
MITTE = (KANTEN[:-1] + KANTEN[1:]) / 2
NK = len(MITTE)
RASTER = [a for a in D["abschnitte"] if a["hi"] == 2 * a["lo"] and str(a["lo"]).strip("0") == "1"]
assert [a["lo"] for a in RASTER] == [10 ** 8, 10 ** 9, 10 ** 10, 10 ** 11]
NAMEN = ["2_gross", "2_klein", "4_gross", "4_klein", "6_gross", "6_klein", "prim"]
FERN_AB = 1.4                                            # "Fernfeld": log10(y) >= 1,4, also d <= x/25
TESTABSCHNITT = 10 ** 9                                  # (10^9, 2·10^9]: bleibt aus der Anpassung des Modells heraus


def de(v, stellen=2):
    text = f"{abs(v):,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 and float(f"{v:.{stellen}f}") != 0 else "") + text


def profil(abschnitt, name):
    """Für jede Führerklasse: log10(y), b = Messwert/E, Fehler/E; dazu k = ΔK/E."""
    s = abschnitt["seiten"][name]
    log_x = math.log10(abschnitt["lo"] * math.sqrt(2))
    einheit = s["paare"] / math.sqrt(10 ** log_x)
    return log_x - MITTE, np.array(s["beta"]) / einheit, np.array(s["fehler"]) / einheit, s["dK"] / einheit


# ---------------------------------------------------------------- 1. Fällt das Profil in y zusammen?
# Für jede Seite und jede y-Klasse: Streuung der vier Abschnitte um ihr gewichtetes Mittel, in Einheiten des Fehlers.
log_y = profil(RASTER[0], "prim")[0]
versatz = [int(round(math.log10(a["lo"] / RASTER[0]["lo"]) / 0.5)) for a in RASTER]      # Verschiebung der Führerklassen: 0, 2, 4, 6
Y_KLASSEN = [j for j in range(NK) if -3.3 < log_y[j] < 4.2 and j + versatz[-1] < NK]
zusammenfall = {}
MITTEL = {}
for name in NAMEN:
    q, n, zeile = 0.0, 0, {}
    for j in Y_KLASSEN:
        werte = [(profil(a, name)[1][j + v], profil(a, name)[2][j + v]) for a, v in zip(RASTER, versatz)]
        w = sum(1 / e ** 2 for _, e in werte)
        m = sum(b / e ** 2 for b, e in werte) / w
        zeile[round(float(log_y[j]), 2)] = (m, 1 / math.sqrt(w))
        if log_y[j] < FERN_AB:                           # nur der Übergangsbereich; im Fernfeld ändert sich k von Abschnitt zu Abschnitt
            q += sum(((b - m) / e) ** 2 for b, e in werte)
            n += len(werte) - 1
    zusammenfall[name] = (q, n)
    MITTEL[name] = zeile

# ---------------------------------------------------------------- 2. Fernfeld: gilt dort −K/2?
fern = {}
for name in NAMEN:
    zaehler = nenner = q = 0.0
    n = 0
    for a in D["abschnitte"]:
        s = a["seiten"][name]
        x_mitte = math.sqrt(a["lo"] * a["hi"])              # hier alle 11 Abschnitte, auch die mit anderem y-Raster
        einheit = s["paare"] / math.sqrt(x_mitte)
        ly, b, e, k = math.log10(x_mitte) - MITTE, np.array(s["beta"]) / einheit, np.array(s["fehler"]) / einheit, s["dK"] / einheit
        for j in range(NK):
            if ly[j] >= FERN_AB and np.isfinite(e[j]) and e[j] > 0:
                if k:
                    zaehler += b[j] * (-k / 2) / e[j] ** 2
                    nenner += (k / 2) ** 2 / e[j] ** 2
                else:
                    zaehler += b[j] / e[j] ** 2
                    nenner += 1 / e[j] ** 2
                q += ((b[j] + k / 2) / e[j]) ** 2
                n += 1
    fern[name] = (zaehler / nenner, 1 / math.sqrt(nenner), q, n)

# ---------------------------------------------------------------- 3. Modell für 3 | h aus den Sechser-Paaren
# je y-Klasse: b = Rand − ½·k·Anteil, gewichtete Ausgleichsrechnung über 2 Seiten × 4 Abschnitte
modell = []
for j in Y_KLASSEN:
    zeilen = []
    for name in ("6_gross", "6_klein"):
        for a, v in zip(RASTER, versatz):
            if a["lo"] == TESTABSCHNITT:                 # dieselben Primzahlen wie im Test: nicht zur Anpassung verwenden
                continue
            ly, b, e, k = profil(a, name)
            zeilen.append((b[j + v], e[j + v], k))
    b, e, k = map(np.array, zip(*zeilen))
    X = np.stack([np.ones_like(k), -k / 2], axis=1) / e[:, None]
    kov = np.linalg.inv(X.T @ X)
    rand, anteil = kov @ X.T @ (b / e)
    q = float((((b - rand + anteil * k / 2) / e) ** 2).sum())
    modell.append(dict(log_y=round(float(log_y[j]), 4), rand=float(rand), anteil=float(anteil), kov=[[float(v) for v in z] for z in kov],
                       quadratsumme=q, freiheitsgrade=len(b) - 2))

# ---------------------------------------------------------------- 4. y = x/d oder u = log d / log x?
# Vergleich der Abschnitte (10^8, 2·10^8] und (10^11, 2·10^11] im Übergangsbereich. Lesart y: gleiche Klasse von y, gleiches b.
# Lesart u: gleiches u, also log y_8 = log y_11 · log x_8 / log x_11; b_8 wird dazu zwischen den Klassenmitten linear
# interpoliert (Näherung: die Klassen sind eine halbe Zehnerpotenz breit, der Unterschied der Lesarten ist höchstens 0,7).
def y_oder_u(name):
    a8, a11 = RASTER[0], RASTER[-1]
    ly8, b8, e8, _ = profil(a8, name)
    ly11, b11, e11, _ = profil(a11, name)
    lx8, lx11 = math.log10(a8["lo"] * math.sqrt(2)), math.log10(a11["lo"] * math.sqrt(2))
    q_y = q_u = 0.0
    n = 0
    for j in Y_KLASSEN:
        if log_y[j] >= FERN_AB:
            continue
        j8, j11 = j + versatz[0], j + versatz[-1]
        q_y += (b11[j11] - b8[j8]) ** 2 / (e11[j11] ** 2 + e8[j8] ** 2)
        ziel = ly11[j11] * lx8 / lx11                    # log y im unteren Abschnitt bei gleichem u
        i = int(np.searchsorted(-ly8, -ziel))            # ly8 fällt mit dem Index; ly8[i-1] >= ziel > ly8[i]
        t = (ly8[i - 1] - ziel) / (ly8[i - 1] - ly8[i])
        wert = (1 - t) * b8[i - 1] + t * b8[i]
        fehler2 = ((1 - t) * e8[i - 1]) ** 2 + (t * e8[i]) ** 2
        q_u += (b11[j11] - wert) ** 2 / (e11[j11] ** 2 + fehler2)
        n += 1
    return q_y, q_u, n


Y_ODER_U = {name: y_oder_u(name) for name in NAMEN}

with open(os.path.join(AUS, "modell.json"), "w", encoding="utf-8") as f:
    json.dump(dict(fern_ab=FERN_AB, modell=modell), f, indent=1)

text = ["# Versuch 4: Wann gilt −K/2? – Erkundung an den alten Daten", "",
        "Erkundung, kein Test: Alle Zählungen hier (Abstände 2, 4, 6 und alle Primzahlen bis 5·10¹¹) waren schon ausgewertet.",
        "Erzeugt von `versuch4_erkunden.py` und `versuch4_modell.py`.", "",
        "Größen: y = x/d (Zählgrenze durch Führer), Einheit E = N/√x (Paare des Abschnitts durch Wurzel der Zählgrenze), "
        "b = Messwert der Muster einer Führerklasse geteilt durch E, k = ΔK/E. Ohne Abschwächung wäre b = −k/2.", "",
        "## Profil b gegen y, gemittelt über die vier Abschnitte (10⁸, 2·10⁸], (10⁹, 2·10⁹], (10¹⁰, 2·10¹⁰], (10¹¹, 2·10¹¹]", "",
        "| log₁₀ y | " + " | ".join(n.replace("_gross", ", größere").replace("_klein", ", kleinere").replace("prim", "Primzahlen") for n in NAMEN) + " |",
        "|---|" + "---|" * len(NAMEN)]
for j in Y_KLASSEN:
    ly = round(float(log_y[j]), 2)
    text.append(f"| {de(ly)} | " + " | ".join(f"{de(MITTEL[n][ly][0])} ± {de(MITTEL[n][ly][1])}" for n in NAMEN) + " |")
text += ["", "Mittleres −k/2 der vier Abschnitte: " + ", ".join(
    f"{n}: {de(-np.mean([profil(a, n)[3] for a in RASTER]) / 2)}" for n in NAMEN) + ".", "",
         "## Fällt das Profil in y zusammen?", "",
         "Streuung der vier Abschnitte um ihr Mittel im Übergangsbereich (log₁₀ y unter 1,4), als Quadratsumme in Fehlereinheiten:", "",
         "| Seite | Quadratsumme | Freiheitsgrade |", "|---|---|---|"]
for n in NAMEN:
    text.append(f"| {n} | {de(zusammenfall[n][0], 1)} | {zusammenfall[n][1]} |")
text += ["", "## Fernfeld (d ≤ x/25): Verhältnis Messwert / (−ΔK/2), alle 11 Abschnitte über 10⁸", "",
         "| Seite | Verhältnis (Nullseiten: Mittel von b) | Fehler im Modell | Quadratsumme gegen −k/2 | Werte |", "|---|---|---|---|---|"]
for n in NAMEN:
    text.append(f"| {n} | {de(fern[n][0], 3)} | {de(fern[n][1], 3)} | {de(fern[n][2], 1)} | {fern[n][3]} |")
text += ["", "## Modell für durch 3 teilbare Abstände (aus den Sechser-Paaren): b = Rand − ½·k·Anteil", "",
         "| log₁₀ y | Rand | Anteil | Quadratsumme (4 Freiheitsgrade) |", "|---|---|---|---|"]
for m in modell:
    text.append(f"| {de(m['log_y'])} | {de(m['rand'])} ± {de(math.sqrt(m['kov'][0][0]))} | {de(m['anteil'])} ± {de(math.sqrt(m['kov'][1][1]))} | "
                f"{de(m['quadratsumme'], 1)} |")
text += ["", "## Ordnet y = x/d oder u = log d / log x?", "",
         "Vergleich der Abschnitte (10⁸, 2·10⁸] und (10¹¹, 2·10¹¹] im Übergangsbereich (log₁₀ y unter 1,4). Lesart y: gleiches b bei gleichem y. "
         "Lesart u: gleiches b bei gleichem u; dazu wird das Profil des unteren Abschnitts linear interpoliert (Näherung).", "",
         "| Seite | Quadratsumme Lesart y | Quadratsumme Lesart u | Werte |", "|---|---|---|---|"]
for n in NAMEN:
    text.append(f"| {n} | {de(Y_ODER_U[n][0], 1)} | {de(Y_ODER_U[n][1], 1)} | {Y_ODER_U[n][2]} |")
text.append("| Summe der sechs Paarseiten | " + " | ".join(de(sum(Y_ODER_U[n][i] for n in NAMEN if n != "prim"), 1) for i in (0, 1))
            + f" | {sum(Y_ODER_U[n][2] for n in NAMEN if n != 'prim')} |")
text.append("")
with open(os.path.join(AUS, "erkundung.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text))
print("\n".join(text))
