#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 3 der Primzahlen-Pinnwand: die Abstandsregel – Zählung und Messwerte
============================================================================

Zählt für alle geraden Abstände h = 2 ... 36 die Primzahlpaare (p, p + h) mit 100 < p <= 10^9 (dazwischen dürfen
Primzahlen liegen), sortiert größere und kleinere Zahl in dieselben 4 * 2^21 Fächer wie quadratpartner.c und bildet
daraus an den Zählständen 10^8, 2*10^8, 5*10^8 und 10^9 den gewichteten Messwert F5.1 der Hauptfamilie.

Eigener Zählweg: Sieb in numpy statt quadratpartner.c. Für h = 2, 4, 6 müssen Paarzahl, Messwert, Fehler und Streuung
an allen vier Zählständen mit ausgabe/quadratpartner/daten/ergebnis.json übereinstimmen; das wird hier verlangt.

Unterschied zur Auswertung von Versuch 2 nur dort, wo eine Primzahl l aus 5 ... 83 den Abstand h teilt: Dann ist für
p und p + h nur der Rest 0 verboten, und das Mittel des Legendre-Symbols ist 0.

Aufruf:  python3 abstandsregel_zaehlen.py          (etwa 5 Minuten, 3 GB Arbeitsspeicher)
Ausgabe: ausgabe/abstandsregel/messung.json und zeichensummen.npz (rohe Zeichensummen der 6.222 Muster)
"""
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "abstandsregel")

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
K = len(L)
NS = 1 << K
PSI = {"-4": np.array([1, -1, 1, -1]), "8": np.array([1, -1, -1, 1]), "-8": np.array([1, 1, -1, -1])}
PSI_FUEHRER = {"-4": 4, "8": 8, "-8": 8}
ABSTAENDE = list(range(2, 37, 2))
H_MAX = max(ABSTAENDE)
GRENZEN = [10 ** 8, 2 * 10 ** 8, 5 * 10 ** 8, 10 ** 9]
ABSCHNITT = 5 * 10 ** 7
SEITEN = ("gross", "klein")


def legendre(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)


def mittelwerte(verboten):
    mu = []
    for l in L:
        erlaubt = [a for a in range(1, l) if (a - verboten) % l]
        mu.append(sum(legendre(a, l) for a in erlaubt) / len(erlaubt))
    return mu


def gewichte(mu):
    a = np.ones(1)
    for m in mu:
        a = np.concatenate([a, a * (1 - m) / math.sqrt(1 - m * m)])
    return np.concatenate([a] * 3)


def wht(v):
    v = v.astype(np.int64).copy()
    h = 1
    while h < len(v):
        v = v.reshape(-1, 2, h)
        a, b = v[:, 0, :].copy(), v[:, 1, :].copy()
        v[:, 0, :], v[:, 1, :] = a + b, a - b
        v = v.reshape(-1)
        h *= 2
    return v


def entkorrelieren(t, mu):
    c = t.astype(np.float64)
    for j in range(K):
        h = 1 << j
        v = c.reshape(-1, 2, h)
        v[:, 1, :] = (v[:, 1, :] - mu[j] * v[:, 0, :]) / math.sqrt(1 - mu[j] ** 2)
    return c


LOGM = np.zeros(1)
for l in L:
    LOGM = np.concatenate([LOGM, LOGM + math.log10(l)])
HAUPT = {psi: math.log10(PSI_FUEHRER[psi]) + LOGM <= 6.0 for psi in PSI}
assert sum(int(m.sum()) for m in HAUPT.values()) == 6222

MU = {h: dict(gross=mittelwerte(h), klein=mittelwerte(-h)) for h in ABSTAENDE}
A = {h: {s: gewichte(MU[h][s]) for s in SEITEN} for h in ABSTAENDE}
HAUPT_ALLE = np.concatenate([HAUPT[psi] for psi in PSI])

# Tafeln: Bit j + 2 gesetzt, wenn der Rest kein Quadratrest mod L[j] ist (wie in quadratpartner.c)
TAFEL = []
for j, l in enumerate(L):
    t = np.full(l, 1 << (j + 2), dtype=np.uint32)
    t[[a * a % l for a in range(1, l)]] = 0
    TAFEL.append(t)


def muster(n):
    m = ((n & 7) >> 1).astype(np.uint32)
    for l, t in zip(L, TAFEL):
        m |= t[n % l]
    return m


wurzel = math.isqrt(GRENZEN[-1] + H_MAX) + 1
klein_sieb = np.ones(wurzel + 1, dtype=bool)
klein_sieb[:2] = False
for i in range(2, math.isqrt(wurzel) + 1):
    if klein_sieb[i]:
        klein_sieb[i * i::i] = False
SIEBPRIM = [int(p) for p in np.nonzero(klein_sieb)[0]]

faecher = {(h, s): np.zeros(4 * NS, dtype=np.int64) for h in ABSTAENDE for s in SEITEN}
paare = {h: 0 for h in ABSTAENDE}
messung = {str(h): [] for h in ABSTAENDE}
roh = {}

for lo in range(0, GRENZEN[-1], ABSCHNITT):
    hi = lo + ABSCHNITT
    # Feld für die Zahlen lo + 1 ... hi + H_MAX; Platz i gehört zur Zahl lo + 1 + i
    feld = np.ones(ABSCHNITT + H_MAX, dtype=bool)
    if lo == 0:
        feld[0] = False                                  # die 1
    oben = hi + H_MAX
    for p in SIEBPRIM:
        if p * p > oben:
            break
        start = max(p * p, (lo + p) // p * p)
        feld[start - lo - 1::p] = False
    prim = np.nonzero(feld)[0].astype(np.int64) + lo + 1
    m_prim = muster(prim)
    im_abschnitt = (prim > 100) & (prim <= hi)           # die kleinere Zahl des Paares liegt in (lo, hi] und über 100
    for h in ABSTAENDE:
        ort = np.searchsorted(prim, prim[im_abschnitt] + h)
        ort[ort == len(prim)] = 0
        treffer = prim[ort] == prim[im_abschnitt] + h
        paare[h] += int(treffer.sum())
        faecher[h, "gross"] += np.bincount(m_prim[ort[treffer]], minlength=4 * NS)
        faecher[h, "klein"] += np.bincount(m_prim[im_abschnitt][treffer], minlength=4 * NS)
    print(f"gesiebt bis {hi:.1e}", flush=True)
    if hi not in GRENZEN:
        continue
    for h in ABSTAENDE:
        z = dict(x=hi, paare=paare[h])
        for s in SEITEN:
            f = faecher[h, s].reshape(NS, 4)
            assert int(f.sum()) == paare[h]
            t = np.concatenate([wht(f @ werte) for werte in PSI.values()])
            c = entkorrelieren_alle = np.concatenate([entkorrelieren(t[i * NS:(i + 1) * NS], MU[h][s]) for i in range(3)])
            a, cm = A[h][s][HAUPT_ALLE], c[HAUPT_ALLE]
            saa = float((a * a).sum())
            beta = float((a * cm).sum() / saa)
            z[f"{s}_schaetzung"], z[f"{s}_fehler"] = beta, math.sqrt(paare[h] / saa)
            z[f"{s}_streuung"] = float(((cm - beta * a) ** 2).sum() / ((len(a) - 1) * paare[h]))
            roh[f"h{h}_{s}_{hi}"] = t[HAUPT_ALLE].astype(np.int32)
        messung[str(h)].append(z)

# Abgleich des Zählwegs mit Versuch 2 (C-Sieb, quadratpartner_auswerten.py)
with open(os.path.join(HIER, "ausgabe", "quadratpartner", "daten", "ergebnis.json"), encoding="utf-8") as f:
    ALT = json.load(f)
geprueft = 0
for h in ("2", "4", "6"):
    alt = {z["x"]: z for z in ALT["paare"][h]["haupt"]}
    for z in messung[h]:
        assert z["paare"] == alt[z["x"]]["paare"]
        for s in SEITEN:
            for k in ("schaetzung", "fehler", "streuung"):
                assert abs(z[f"{s}_{k}"] - alt[z["x"]][f"{s}_{k}"]) < 1e-7 * max(1.0, abs(z[f"{s}_{k}"])), (h, z["x"], s, k)
                geprueft += 1
print(f"Abgleich mit Versuch 2: {geprueft} Werte für h = 2, 4, 6 stimmen überein")

with open(os.path.join(AUS, "messung.json"), "w", encoding="utf-8") as f:
    json.dump(dict(abstaende=ABSTAENDE, grenzen=GRENZEN, abgleich_versuch_2=geprueft, messung=messung), f, indent=1)
np.savez_compressed(os.path.join(AUS, "zeichensummen.npz"), **roh)
print("OK – Messung bis", GRENZEN[-1])
