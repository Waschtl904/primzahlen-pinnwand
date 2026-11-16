#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unabhängiger Gegencheck zu Versuch 2 ("Quadratpartner")
=======================================================

Rechnet für 192 Muster (Führer 4m und 8m, m aus den Primzahlen 5 ... 19) die Zeichensummen bis 10^8
auf zwei getrennten Wegen und verlangt Gleichheit Zahl für Zahl:

  Weg 1: Fächer von ./quadratpartner  ->  Walsh-Hadamard-Transformation (wie quadratpartner_auswerten.py)
  Weg 2: eigenes Sieb in numpy, jede Primzahl und jedes Paar einzeln mit dem Kronecker-Symbol (d/n) bewertet

Geprüft werden alle Primzahlen sowie größere und kleinere Zahl der Paare mit Abstand 2, 4 und 6.
Damit sind das C-Programm, die Transformation und die Benennung der Muster (d) gemeinsam geprüft.

Aufruf:  python3 quadratpartner_gegencheck.py [ROHDATENORDNER]
"""
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
ROH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, "rohdaten")
X = 10 ** 8
K = 21
NS = 1 << K
L = [5, 7, 11, 13, 17, 19]


def kronecker(d, n):
    """Kronecker-Symbol (d/n) für ungerades n > 0, über das Jacobi-Symbol."""
    a, ergebnis = d % n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                ergebnis = -ergebnis
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            ergebnis = -ergebnis
        a %= n
    return ergebnis if n == 1 else 0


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


# ---------------------------------------------------------------- Weg 1: Fächer
grenzen = [10 ** 7, 2 * 10 ** 7, 5 * 10 ** 7, 10 ** 8]
summe = np.zeros((7, NS, 4), dtype=np.int64)
for g in grenzen:
    roh = np.fromfile(os.path.join(ROH, f"faecher_{g}.bin"), dtype=np.uint32).reshape(-1, NS, 4)
    assert roh.shape[0] == 7, "Der Gegencheck braucht Dateien mit allen sieben Feldern"
    summe += roh
PSI = {-4: np.array([1, -1, 1, -1]), 8: np.array([1, -1, -1, 1]), -8: np.array([1, 1, -1, -1])}
FELDER = {"Primzahlen": 2, "Zwillinge größere Zahl": 0, "Zwillinge kleinere Zahl": 1, "Cousins größere Zahl": 3,
          "Cousins kleinere Zahl": 4, "Sechser-Paare größere Zahl": 5, "Sechser-Paare kleinere Zahl": 6}
weg1 = {(name, psi): wht(summe[feld] @ werte)[:64] for name, feld in FELDER.items() for psi, werte in PSI.items()}

# ---------------------------------------------------------------- Weg 2: eigenes Sieb, Kronecker-Symbol
sieb = np.ones(X + 8, dtype=bool)
sieb[:2] = False
for i in range(2, math.isqrt(X + 8) + 1):
    if sieb[i]:
        sieb[i * i::i] = False
p = np.nonzero(sieb[:X + 1])[0]
p = p[p > 100]
mengen = {"Primzahlen": p}
for h, name in ((2, "Zwillinge"), (4, "Cousins"), (6, "Sechser-Paare")):
    klein = p[sieb[p + h]]
    mengen[f"{name} größere Zahl"], mengen[f"{name} kleinere Zahl"] = klein + h, klein

geprueft = 0
for psi in PSI:
    for s in range(64):
        m = math.prod(L[j] for j in range(6) if s >> j & 1)
        # Das Fach-Muster ist psi(n) mal Produkt der Legendre-Symbole (n/l). Als Kronecker-Symbol (d/n) geschrieben
        # gehört dazu d = psi * m*, wobei m* = Produkt von l* und l* = l für l = 1 mod 4, sonst -l.
        d = psi * math.prod((l if l % 4 == 1 else -l) for l in L if m % l == 0)
        periode = 8 * m
        tafel = np.array([kronecker(d, r) if r % 2 else 0 for r in range(periode)], dtype=np.int64)
        for name, zahlen in mengen.items():
            direkt = int(tafel[zahlen % periode].sum())
            assert direkt == int(weg1[name, psi][s]), f"{name}, d = {d}: direkt {direkt}, aus Fächern {int(weg1[name, psi][s])}"
            geprueft += 1
print(f"OK – {geprueft} Zeichensummen bis {X:.0e} stimmen auf beiden Wegen überein "
      f"({len(mengen['Zwillinge kleinere Zahl'])} Zwillingspaare, {len(mengen['Cousins kleinere Zahl'])} Cousins, "
      f"{len(mengen['Sechser-Paare kleinere Zahl'])} Sechser-Paare über 100)")
