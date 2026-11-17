#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nachprüfung zu Blatt E8: Warum passt die Schwerpunkt-Vorhersage bei großen Rädern nicht?

Auf Blatt E8 zeigte der Rest des Schwerpunkts bei den Rädern 504 und 840 hartnäckig nach unten
(Richtung 270°). Dieses Skript prüft, ob dahinter ein allgemeiner Effekt steckt. Es rechnet den
Rest unabhängig von den Daten der Nachlese für ALLE Radgrößen W von 3 bis 700 (und für 840) aus:

    Rest(W, x) = [ Summe über p <= x von e(p/W)  -  Hauptanteil  +  1/2 * Summe über q <= Wurzel(x) von e(q²/W) ] / π(Wurzel(x))

und mittelt ihn über 20 Zählstände von 10^6 bis 2,4 * 10^8 (gleichmäßig in log x).
Waagrechter Anteil = Realteil (gerade Muster), senkrechter Anteil = Imaginärteil (ungerade Muster).

Ergebnis (siehe Ausgabe): Die senkrechten Reste sind über die 698 Radgrößen symmetrisch um null
verteilt. 504 und 840 sind Ausreißer von etwa zwei Standardabweichungen, wie man sie unter 698 Rädern
dutzendfach erwartet, und es gibt ebenso starke Ausreißer nach oben. Auffällig ist nur: der
senkrechte Anteil streut durchweg stärker als der waagrechte. Kein neuer Effekt.

Aufruf: python3 erkundung_grosse_raeder.py      (etwa 2 Minuten, etwa 500 MB Arbeitsspeicher)
"""
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
N = 3 * 10 ** 8
RAEDER = list(range(3, 701)) + [840]


def rechne():
    sieb = np.ones(N // 2, dtype=bool)                    # Index i steht für 2i+1
    sieb[0] = False
    for i in range(1, math.isqrt(N) // 2 + 1):
        if sieb[i]:
            p = 2 * i + 1
            sieb[(p * p) // 2::p] = False
    prim = (2 * np.nonzero(sieb)[0] + 1).astype(np.int64)  # ungerade Primzahlen; die 2 fehlt mit Absicht (ein Summand)
    del sieb
    staende = [int(round(10 ** (6 + k / 8))) for k in range(int(8 * (math.log10(N) - 6)) + 1)]
    stelle = [int(np.searchsorted(prim, c, side="right")) for c in staende]
    klein = prim[prim <= math.isqrt(N)]
    rest = np.zeros((len(RAEDER), len(staende)), dtype=complex)
    for wi, w in enumerate(RAEDER):
        r = prim % w
        e = np.exp(2j * np.pi * np.arange(w) / w)
        einheit = np.array([math.gcd(a, w) == 1 for a in range(w)])
        anteil = e[einheit].sum().real / einheit.sum()    # = mu(W)/phi(W)
        zahl, vor = np.zeros(w), 0
        for ci, (c, ix) in enumerate(zip(staende, stelle)):
            zahl += np.bincount(r[vor:ix], minlength=w)
            vor = ix
            z = zahl * einheit
            q = klein[(klein <= math.isqrt(c)) & (np.gcd(klein, w) == 1)]
            rest[wi, ci] = ((z * e).sum() - z.sum() * anteil + 0.5 * e[(q * q) % w].sum() - 0.5 * len(q) * anteil) / len(q)
    return rest.mean(axis=1)


if __name__ == "__main__":
    m = rechne()
    w = np.array(RAEDER)
    ziel = os.path.join(HIER, "ausgabe", "erkundung", "daten", "grosse_raeder.csv")
    with open(ziel, "w", encoding="utf-8") as f:
        f.write("Rad;Rest_waagrecht;Rest_senkrecht\n")
        for wi, z in zip(w, m):
            f.write(f"{wi};{z.real:.3f};{z.imag:.3f}\n")
    print("Radgrößen   waagrecht: Mittel (Streuung)   senkrecht: Mittel (Streuung)   Anteil senkrecht < 0")
    for lo, hi in ((3, 100), (100, 300), (300, 500), (500, 701)):
        s = (w >= lo) & (w < hi)
        print(f"{lo:4d}–{hi - 1:3d}     {m.real[s].mean():+.2f} ({np.sqrt((m.real[s] ** 2).mean()):.2f})"
              f"                 {m.imag[s].mean():+.2f} ({np.sqrt((m.imag[s] ** 2).mean()):.2f})"
              f"                  {np.mean(m.imag[s] < 0):.2f}")
    streuung = np.sqrt((m.imag[w >= 300] ** 2).mean())
    for rad in (504, 840, 678):
        i = RAEDER.index(rad)
        print(f"Rad {rad}: senkrechter Rest {m.imag[i]:+.2f} = {m.imag[i] / streuung:+.1f} Streuungen")
    print(f"Räder mit senkrechtem Rest unter −0,9: {int((m.imag < -0.9).sum())}, über +0,9: {int((m.imag > 0.9).sum())}")
    assert abs(m.imag.mean()) < 0.1 and 0.35 < np.mean(m.imag < 0) < 0.65          # kein gemeinsamer Zug nach unten
    assert np.sqrt((m.imag ** 2).mean()) > 1.3 * np.sqrt((m.real ** 2).mean())    # senkrecht streut stärker
    print("OK – kein gemeinsamer Zug; der Versatz bei 504 und 840 ist Streuung.")
