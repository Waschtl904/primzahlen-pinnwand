#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vergleicht die Ausgabe von ./gegencheck_paare (zweites Sieb, Kronecker-Symbol direkt) mit den Fächern von
./quadratpartner für denselben Abschnitt (Walsh-Hadamard-Transformation wie in quadratpartner_auswerten.py).
Verlangt ist Gleichheit Zahl für Zahl: Paarzahlen und alle Zeichensummen der größeren und der kleineren Zahl
für die Abstände 2, 4 und 6.

Aufruf:  python3 gegencheck_paare.py FAECHERDATEI ZAEHLZEILE AUSGABE_DES_SIEBS
  ZAEHLZEILE: die Zeile "lo hi Primzahlen Paare2 Paare4 Paare6" des Abschnitts (in Anführungszeichen)
"""
import sys

import numpy as np

K = 21
NS = 1 << K
L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
PSI = {-4: np.array([1, -1, 1, -1]), 8: np.array([1, -1, -1, 1]), -8: np.array([1, 1, -1, -1])}
FELD = {2: (0, 1), 4: (3, 4), 6: (5, 6)}                 # (größere Zahl, kleinere Zahl)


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


roh = np.fromfile(sys.argv[1], dtype=np.uint32).reshape(-1, NS, 4)
assert roh.shape[0] == 7, "braucht eine Datei mit allen sieben Feldern"
zaehlung = dict(zip((2, 4, 6), map(int, sys.argv[2].split()[3:6])))
summen = {}
geprueft = dict(paare=0, summen=0)
for zeile in open(sys.argv[3]):
    t = zeile.split()
    if t[0] == "N":
        h, n = int(t[1]), int(t[2])
        assert n == zaehlung[h], f"Paare h = {h}: zweites Sieb {n}, Zählwerk {zaehlung[h]}"
        assert n == int(roh[FELD[h][0]].sum()) == int(roh[FELD[h][1]].sum()), f"Paare h = {h}: Fächer zählen anders"
        geprueft["paare"] += 1
    elif t[0] == "S":
        h, psi, m, gross, klein = map(int, t[1:])
        s = sum(1 << j for j, l in enumerate(L) if m % l == 0)
        for seite, feld, wert in (("größere", FELD[h][0], gross), ("kleinere", FELD[h][1], klein)):
            if (feld, psi) not in summen:
                summen[feld, psi] = wht(roh[feld] @ PSI[psi])
            aus_faechern = int(summen[feld, psi][s])
            assert wert == aus_faechern, f"h = {h}, psi = {psi}, m = {m}, {seite} Zahl: Sieb {wert}, Fächer {aus_faechern}"
            geprueft["summen"] += 1
print(f"OK – {geprueft['paare']} Paarzahlen und {geprueft['summen']} Zeichensummen stimmen überein ({sys.argv[1].split('/')[-1]})")
