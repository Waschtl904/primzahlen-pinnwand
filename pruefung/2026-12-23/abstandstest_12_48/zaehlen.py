#!/usr/bin/env python3
"""Paarprofile für Abstand 12 und 48, 40 Blöcke und drei Halbdekaden.

python -B zaehlen.py altcheck REPO
python -B zaehlen.py messen REPO ZIELORDNER

altcheck prüft nur Block 1 des archivierten Abschnitts bei 10^9. messen
zählt im Abschnitt (10^10, 2·10^10]. Die kleinere Primzahl legt den Block
fest. Die größere darf bis zu h über dessen obere Grenze hinausreichen.
Die CSV enthält die Summe des intern pro Klasse normierten Pilot-Kerns
F(p). Für einen Profilwert ist die Summe aller Blöcke durch E=N/√x zu
teilen, wobei x=L·√2 und N die Paarzahl des jeweiligen Abstands bezeichnet.
"""
import argparse
import csv
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


GAPS = (12, 48)
SIDES = ("gross", "klein")
LABELS = (-1.10, -1.60, -2.10)
CHUNK = 10_000_000
PATTERN_COUNTS = {20: 72657, 21: 92358, 22: 114893, 23: 140795, 24: 168348}
HEADER = ("L", "block", "block_von_exklusiv", "block_bis_inklusiv", "h", "seite",
          "logd_von", "logd_bis_exklusiv", "log_y", "muster", "paare", "summe_F")


def build_tables(pilot, exponents):
    """Ein Exponent e bezeichnet das exakte Band 10^e ≤ d² < 10^(e+1)."""
    bands = {e: [] for e in exponents}
    bounds = [(10**e, 10**(e+1), bands[e]) for e in exponents]
    upper = bounds[-1][1]

    def visit(start, product, mask):
        for psi, conductor in ((-4, 4), (8, 8), (-8, 8)):
            square = (product * conductor)**2
            for lo, hi, rows in bounds:
                if lo <= square < hi:
                    rows.append((psi, mask))
                    break
        for j in range(start, len(pilot.L)):
            new_product = product * pilot.L[j]
            if (4 * new_product)**2 >= upper:
                break
            visit(j+1, new_product, mask | (1 << j))

    visit(0, 1, 0)
    for sign in (1, -1):
        for ell in pilot.L:
            if pilot.leg(sign * GAPS[0], ell) != pilot.leg(sign * GAPS[1], ell):
                raise ValueError("Lokale Eingangsdaten für die beiden Abstände unterscheiden sich.")
    tables = []
    for e, rows in bands.items():
        if len(rows) != PATTERN_COUNTS[e]:
            raise ValueError(f"Unpassende Klassengrenzen oder Musterzahl in Band {e}")
        # score_tables verwendet h nur für die oben geprüften Zeichen.
        tables.append([pilot.score_tables(GAPS[0], side, rows)[0] for side in SIDES])
    return tables


def odd_flags(first, length, base_primes):
    flags = np.ones(length, dtype=bool)
    for p, inv2 in base_primes:
        flags[(-first * inv2) % p::p] = False
    return flags


def count_block(left, right, base_primes, tables, pilot):
    counts = np.zeros(2, dtype=np.int64)
    sums = np.zeros((2, 2, len(tables)))
    for start in range(left, right, CHUNK):
        stop = min(start + CHUNK, right)
        first = start + 1 + start % 2
        size = (stop - first) // 2 + 1
        flags = odd_flags(first, size + max(GAPS)//2, base_primes)
        small = [np.flatnonzero(flags[:size] & flags[h//2:h//2+size]) for h in GAPS]
        # Endpunkte verschiedener Paare können gleich sein. Bitmuster nur für
        # tatsächlich benötigte Primzahlen und pro Chunk genau einmal bilden.
        endpoints = [p for h, ix in zip(GAPS, small) for p in (ix+h//2, ix)]
        unique, inverse = np.unique(np.concatenate(endpoints), return_inverse=True)
        indices = np.split(inverse, np.cumsum([len(x) for x in endpoints[:-1]]))
        n = first + 2 * unique
        bits, r8 = pilot.encode(n), n % 8
        chi4 = pilot.PSI[-4][r8]
        chi8 = pilot.PSI[8][r8] + pilot.PSI[-8][r8]
        for gap, ix in enumerate(small):
            counts[gap] += len(ix)
            for side in range(2):
                where = indices[2 * gap + side]
                b, c4, c8 = bits[where], chi4[where], chi8[where]
                for k, table in enumerate(tables):
                    z = table[side]
                    sums[gap, side, k] += np.sum(z[-4][b] * c4 + z[8][b] * c8)
    return counts, sums


def archived_check(repo, first_exponent, counts, sums):
    sys.path.insert(0, str(repo))
    from versuch5_lesen import Abschnitt

    old = Abschnitt("erkundung_1e9")
    largest = 0.0
    for i, h in enumerate(GAPS):
        if counts[i] != old.paare[old.abstaende.index(h), 0]:
            raise ValueError(f"Paarzahl im Archiv abweichend: h={h}")
        for side, name in enumerate(SIDES):
            data = old.seite(h, name)
            for k, label in enumerate(LABELS):
                col = old.klasse(label)
                log_y = old.log_x - ((first_exponent + k)/2 + 0.25)
                np.testing.assert_allclose(old.log_y[col], log_y, rtol=0, atol=1e-12)
                ref = data["b_block"][0, col] * data["einheit"]
                diff = abs(sums[i, side, k] - ref)
                np.testing.assert_allclose(sums[i, side, k], ref, rtol=0, atol=1e-10)
                largest = max(largest, diff)
    print("Archivprobe L=1000000000, Block 1: h=12 und 48, je zwei Seiten und drei Bänder.")
    print(f"Paarzahlen exakt: h=12 {counts[0]}, h=48 {counts[1]}.")
    print(f"Größte absolute Differenz der 12 unnormierten Gewichtssummen: {largest:.12g}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modes = parser.add_subparsers(dest="mode")
    check = modes.add_parser("altcheck", help="Nur ersten alten Block mit dem NPZ-Archiv vergleichen.")
    check.add_argument("repo", type=Path)
    measure = modes.add_parser("messen", help="Den vorab festgelegten Abschnitt vollständig zählen.")
    measure.add_argument("repo", type=Path)
    measure.add_argument("ziel", type=Path)
    args = parser.parse_args()
    if not args.mode:
        parser.print_help()
        return
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo / "pruefung/2026-11-19/versuch5/counts"))
    import pilot_v5 as pilot

    historical = args.mode == "altcheck"
    lo, e0 = (10**9, 20) if historical else (10**10, 22)
    width = lo // 40
    primes = np.flatnonzero(pilot.sieve(math.isqrt(2*lo + max(GAPS))))[1:].tolist()
    base_primes = [(p, (p+1)//2) for p in primes]
    exponents = range(e0, e0+3)
    tables = build_tables(pilot, exponents)
    rows = []
    for b in range(1 if historical else 40):
        left, right = lo + b * width, lo + (b+1) * width
        counts, sums = count_block(left, right, base_primes, tables, pilot)
        if historical:
            archived_check(repo, e0, counts, sums)
            return
        for i, h in enumerate(GAPS):
            for side, name in enumerate(SIDES):
                for k, e in enumerate(exponents):
                    rows.append((lo, b+1, left, right, h, name, e/2, (e+1)/2,
                                 LABELS[k], PATTERN_COUNTS[e], counts[i], sums[i, side, k]))
        print(f"Block {b+1}/40 gezählt", file=sys.stderr, flush=True)
    args.ziel.mkdir(exist_ok=True, parents=True)
    dest = args.ziel / "paarbloecke.csv"
    with dest.with_suffix(".tmp").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)
    dest.with_suffix(".tmp").replace(dest)


if __name__ == "__main__":
    main()
