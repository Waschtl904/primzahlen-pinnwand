#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: Vorhersage für den Test (vor der Zählung)
===========================================================================

Rechnet mit versuch5_theorie.py das vorhergesagte b für die Abstände 18, 24 und 30 im Abschnitt (10⁹, 2·10⁹], für die
zehn Führerklassen mit log10(y) von 1,90 bis −2,60, und zählt die Fast-Paare je Seite (ohne Primzahlpaare zu zählen).
Ausgabe: ausgabe/versuch5/vorhersage.json. Dieses Programm zählt keine Primzahlpaare.

Aufruf:  python3 versuch5_vorhersage.py                    (der Test: Abstände 18, 24, 30)
         python3 versuch5_vorhersage.py 42,48,66 NAME      (Probe an bekannten Daten: andere Abstände, Ausgabe NAME.json)
"""
import json
import math
import os
import sys

import numpy as np

import versuch5_theorie as th
from versuch5_lesen import AUS

LO = 10 ** 9
ABSTAENDE = tuple(int(h) for h in sys.argv[1].split(",")) if len(sys.argv) > 2 else (18, 24, 30)
AUSGABE = sys.argv[2] if len(sys.argv) > 2 else "vorhersage"
SEITEN = ("gross", "klein")
KANTEN = np.round(np.arange(0.5, 14.01, 0.5), 2)
LOG_X = math.log10(LO * math.sqrt(2))


def ist_prim(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def fast_paare(h, seite):
    n = 0
    for q in th.primzahlen_bis(math.isqrt(2 * LO + h) + 1):
        kleinere = q * q - h if seite == "gross" else q * q
        if LO < kleinere <= 2 * LO and ist_prim(q * q - h if seite == "gross" else q * q + h):
            n += 1
    return n


ergebnis = dict(lo=LO, klassen=[], seiten={f"{h}_{s}": dict(h=h, seite=s, dK=fast_paare(h, s), k_erwartet=th.erwartetes_k(h, s), theorie=[])
                                           for h in ABSTAENDE for s in SEITEN},
                einstellungen=dict(M_TAFEL=th.M_TAFEL, J_TAFEL=th.J_TAFEL, E_MAX=th.E_MAX, Y_MIN=th.Y_MIN, C_MIN=th.C_MIN, Q_MAX=th.Q_MAX,
                                   N_GROSS=th.N_GROSS, N_KLEIN=th.N_KLEIN, C_GROSS=th.C_GROSS))
for j in range(len(KANTEN) - 1):
    log_y = LOG_X - (KANTEN[j] + KANTEN[j + 1]) / 2
    if not -2.9 < log_y < 2.0:
        continue
    klasse = th.Klasse(KANTEN[j], KANTEN[j + 1])
    ergebnis["klassen"].append(dict(log_y=round(float(log_y), 2), von=float(KANTEN[j]), bis=float(KANTEN[j + 1]), muster=klasse.anzahl))
    for name, s in ergebnis["seiten"].items():
        s["theorie"].append(klasse.vorhersage(LO, s["h"], s["seite"]))
    print(f"log y = {log_y:5.2f} fertig", flush=True)
with open(os.path.join(AUS, AUSGABE + ".json"), "w", encoding="utf-8") as f:
    json.dump(ergebnis, f, indent=1)
for name, s in ergebnis["seiten"].items():
    print(name, "ΔK =", s["dK"], " erwartetes k =", round(s["k_erwartet"], 3), " Rechnung:", " ".join(f"{v:6.2f}" for v in s["theorie"]))
