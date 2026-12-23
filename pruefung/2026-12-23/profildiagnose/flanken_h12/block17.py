#!/usr/bin/env python3
"""Stichprobe der neuen Einzelprimzahl-Gewichtssummen. Python 3.10+ und NumPy.

python -B block17.py REPO > block17.csv

Zählt je neuem Feld Block 17. Die größere Seite erhält unmittelbar das um
12 verschobene Intervall. Kernmuster und Primzahlen werden eigens aufgebaut.
Die Gewichtetabellen stammen aus pilot_v5.score_tables, vier Einzelgewichte
pro Abschnitt werden zusätzlich durch die direkte Musterformel kontrolliert.
"""
import argparse
import csv
import itertools
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np

SIDES = ("gross", "klein")
FIELDS = (("1e9", -1.1), ("3e9", -2.1))
BLOCK = 17
CHUNK = 4_000_000


def pattern_list(primes, e):
    """Liste über Teilmengengrößen und Führer statt rekursiver Baumsuche."""
    lo, hi = 10**e, 10**(e+1)
    rows = []
    for k in range(len(primes)+1):
        if (4 * math.prod(primes[:k]))**2 >= hi:
            break
        for indices in itertools.combinations(range(len(primes)), k):
            product = math.prod(primes[i] for i in indices)
            for chi, conductor in ((-4, 4), (8, 8), (-8, 8)):
                if lo <= (conductor*product)**2 < hi:
                    rows.append((chi, sum(1 << i for i in indices)))
    return rows


def dense_primes(lo, hi, base):
    """Alle ganzen Zahlen im halboffenen Fenster [lo,hi) im dichten Sieb."""
    flags = np.ones(hi-lo, dtype=bool)
    for p in base:
        flags[-lo % p :: p] = False
    return lo + np.flatnonzero(flags)


def base_primes(limit):
    table = np.ones(limit+1, dtype=bool)
    table[:2] = False
    for p in range(2, math.isqrt(limit)+1):
        if table[p]:
            table[p*p::p] = False
    return np.flatnonzero(table).tolist()


def direct(p, side, masks, character, primes):
    """a·Phi ist ein Produkt von (chi−mu)/(1+mu); a² von (1−mu)/(1+mu)."""
    basis = np.ones(len(masks))
    a2 = np.ones(len(masks))
    for j, ell in enumerate(primes):
        qr = {(i*i) % ell for i in range(1, ell)}
        delta = 12 if side == "gross" else -12
        mu = (-1 if delta % ell in qr else 1) / (ell-2)
        symbol = 1 if p % ell in qr else -1
        has = (masks & (1 << j)) != 0
        basis[has] *= (symbol-mu)/(1+mu)
        a2[has] *= (1-mu)/(1+mu)
    chi4 = 1 if p % 4 == 1 else -1
    chi8 = 1 if p % 8 in (1, 7) else -1
    coeff = np.select((character == -4, character == 8), (chi4, chi8), default=chi4*chi8)
    return math.fsum(coeff*basis)/math.fsum(a2)


def count_side(lo, hi, primes, pilot, pattern, side):
    table = pilot.score_tables(12, side, pattern)[0]
    residues = [np.array([v not in {(i*i) % ell for i in range(1, ell)}
                         for v in range(ell)], dtype=np.uint32) for ell in pilot.L]
    counts = np.zeros(35, dtype=np.int64)
    scores = np.zeros(35)
    character, masks = np.array(pattern).T
    max_direct = 0.
    for low in range(lo+1, hi+1, CHUNK):
        high = min(low+CHUNK, hi+1)
        xs = dense_primes(low, high, primes)
        bits = np.zeros(len(xs), dtype=np.uint32)
        for j, ell in enumerate(pilot.L):
            bits |= residues[j][xs % ell] << j
        r8 = xs % 8
        f = (table[-4][bits] * np.where(xs % 4 == 1, 1, -1) +
             table[8][bits] * (2*(r8 == 1) - 2*(r8 == 5)))
        r35 = xs % 35
        counts += np.bincount(r35, minlength=35)
        scores += np.bincount(r35, weights=f, minlength=35)
        for i, verify in ((0, low == lo+1), (-1, high == hi+1)):
            if verify:
                delta = abs(direct(int(xs[i]), side, masks, character, pilot.L) - f[i])
                max_direct = max(max_direct, delta)
    if max_direct > 1e-12:
        raise ValueError(f"Tabellenwert und direkte Musterformel weichen ab: {max_direct}")
    return counts, scores, max_direct


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    repo = parser.parse_args().repo.resolve()
    sys.path.insert(0, str(repo / "pruefung/2026-11-19/versuch5/counts"))
    import pilot_v5 as pilot
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "logy", "block", "seite", "rest35", "anzahl", "gewichtssumme",
                     "max_abs_direktformel_stichproben_seite"))
    for tag, y in FIELDS:
        data = json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{tag}.json").read_bytes())
        L = data["lo"]
        width, rem = divmod(L, 40)
        if rem:
            raise ValueError("Blockraster unpassend")
        band, = [b for b in data["klassen"] if b["log_y"] == y]
        pattern = pattern_list(pilot.L, int(2*band["von"]))
        if len(pattern) != band["muster"]:
            raise ValueError("Abweichende Musterzahl")
        base = base_primes(math.isqrt(L + BLOCK*width + 12))
        for side in SIDES:
            left = L + (BLOCK-1)*width + (12 if side == "gross" else 0)
            n, f, err = count_side(left, left+width, base, pilot, pattern, side)
            for r in range(35):
                writer.writerow((tag, y, BLOCK, side, r, n[r], f[r], err))


if __name__ == "__main__":
    main()
