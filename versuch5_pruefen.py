#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5: Prüfung des neuen Zählprogramms gegen Versuch 4
==========================================================

1. Der neue Rechenschritt (Zeichensummen und Entkopplung als drei Matrizen) gegen den alten (42 Durchgänge), an Zufallszahlen.
2. erkundung_1e9.npz gegen die Zählblöcke von Versuch 4: Abstände 12 und 36 (bloecke_1e9.json) und Abstand 6
   (probe_h6/bloecke_1e9.json) – 40 Blöcke × 27 Klassen je Seite, dazu Paarzahlen und Fast-Paare je Block.
"""
import json
import math
import os
import sys

import numpy as np

sys.argv = [sys.argv[0], "1e9", "6", "pruefung"]         # versuch5_zaehlen liest Argumente beim Laden; hier wird nichts gezählt
import versuch5_zaehlen as z
from versuch5_lesen import Abschnitt, SEITEN

HIER = os.path.dirname(os.path.abspath(__file__))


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
    for j in range(z.K):
        h = 1 << j
        v = c.reshape(-1, 2, h)
        v[:, 1, :] = (v[:, 1, :] - mu[j] * v[:, 0, :]) / math.sqrt(1 - mu[j] ** 2)
    return c


rng = np.random.default_rng(1)
f = rng.integers(-5, 6, size=z.NS)
for verboten in (6, -12, 36, -30):
    mu = z.mittelwerte(verboten)
    alt, neu = entkorrelieren(wht(f), mu), z.entkoppelte_summen(f, z.matrizen(mu))
    assert np.abs(alt - neu).max() < 1e-9 * np.abs(alt).max()
print("1. neuer Rechenschritt = alter Rechenschritt (4 Fälle, relative Abweichung unter 10⁻⁹)")

A = Abschnitt("erkundung_1e9")
n = 0
for datei, abstaende in (("bloecke_1e9.json", (12, 36)), (os.path.join("probe_h6", "bloecke_1e9.json"), (6,))):
    with open(os.path.join(HIER, "ausgabe", "versuch4", datei), encoding="utf-8") as fh:
        alt = json.load(fh)
    for h in abstaende:
        ih = A.abstaende.index(h)
        assert list(A.paare[ih]) == alt["paare"][str(h)]
        for i_s, s in enumerate(SEITEN):
            seite = alt["seiten"][f"{h}_{s}"]
            assert list(A.dK[ih, i_s]) == seite["dK_bloecke"]
            neu_ac = A.sac[ih, i_s].sum(axis=1)          # Block, Klasse (Summe über die drei Familien)
            assert np.abs(neu_ac - np.array(seite["summe_ac"])).max() < 2e-6
            assert np.abs(A.saa[ih, i_s].sum(axis=0) - np.array(seite["summe_a2"])).max() < 1e-6 * max(seite["summe_a2"])
            n += neu_ac.size
print(f"2. erkundung_1e9.npz = Versuch 4: {n} Blocksummen (Abstände 6, 12, 36), Paarzahlen und Fast-Paare je Block stimmen")
