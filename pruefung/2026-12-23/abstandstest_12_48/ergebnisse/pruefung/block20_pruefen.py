#!/usr/bin/env python3
"""Kontrolle von Block 20, h=12/48, Hauptklasse 11,5 ≤ log10(d) < 12.

python -B block20_pruefen.py zaehlen REPO > block20_summen.csv
python -B block20_pruefen.py vergleichen block20_summen.csv paarbloecke.csv

Zählt alle ganzzahligen Positionen je Segment und schneidet verschobene
Primzahllisten. Die Zusammenfassung der Gewichte erfolgt getrennt nach
Charakterfamilie und Rest modulo 8, danach mit math.fsum über Teilbeiträge.
Der mathematische F-Kern und pilot_v5.score_tables sind die des Hauptlaufs.
"""
import argparse
import csv
import itertools
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


SIDES = ("gross", "klein")
GAPS = (12, 48)
LOWER, BLOCK = 10**10, 20
CHUNK = 6_250_003


def kernel(pilot):
    rows = []
    primes = tuple(pilot.L)
    for k in range(len(primes) + 1):
        if 4 * math.prod(primes[:k]) >= 10**12:
            break
        for indices in itertools.combinations(range(len(primes)), k):
            product = math.prod(primes[j] for j in indices)
            for chi, conductor in ((-4, 4), (8, 8), (-8, 8)):
                if 10**23 <= (product * conductor)**2 < 10**24:
                    rows.append((chi, sum(1 << j for j in indices)))
    if len(rows) != 140795:
        raise ValueError(f"Unerwartete Musterzahl: {len(rows)}")
    # Beide Abstände hier unabhängig parametrisieren.
    return {(h, side): pilot.score_tables(h, side, rows)[0] for h in GAPS for side in SIDES}


def block_totals(repo):
    sys.path.insert(0, str(repo.resolve() / "pruefung/2026-11-19/versuch5/counts"))
    import pilot_v5 as pilot

    tables = kernel(pilot)
    width = LOWER // 40
    left = LOWER + (BLOCK-1)*width
    right = left + width
    base = np.flatnonzero(pilot.sieve(math.isqrt(right + max(GAPS)))).tolist()
    counts = dict.fromkeys(GAPS, 0)
    pieces = {key: [] for key in tables}
    for first in range(left + 1, right + 1, CHUNK):
        end = min(first + CHUNK - 1, right)
        flags = np.ones(end - first + 1 + max(GAPS), dtype=bool)
        for prime in base:
            flags[(-first) % prime::prime] = False
        primes = first + np.flatnonzero(flags)
        small_candidates = primes[primes <= end]
        for h in GAPS:
            small = np.intersect1d(small_candidates, primes - h, assume_unique=True)
            counts[h] += len(small)
            for side, n in zip(SIDES, (small+h, small)):
                tables_side = tables[h, side]
                bits, residues = pilot.encode(n), n % 8
                for r in (1, 3, 5, 7):
                    by_residue = bits[residues == r]
                    f4 = tables_side[-4][by_residue].sum()
                    f8 = tables_side[8][by_residue].sum()
                    pieces[h, side].extend((pilot.PSI[-4][r] * f4,
                                            (pilot.PSI[8][r] + pilot.PSI[-8][r]) * f8))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("L", "block", "block_von_exklusiv", "block_bis_inklusiv", "h", "seite",
                     "logd_von", "logd_bis_exklusiv", "muster", "paare", "summe_F"))
    for (h, side), values in pieces.items():
        writer.writerow((LOWER, BLOCK, left, right, h, side, 11.5, 12.0, 140795,
                         counts[h], math.fsum(values)))


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = [r for r in csv.DictReader(stream)
                if int(r["L"]) == LOWER and int(r["block"]) == BLOCK and float(r["logd_von"]) == 11.5]
    keyed = {(int(r["h"]), r["seite"]): r for r in rows}
    if len(rows) != 4 or set(keyed) != set(itertools.product(GAPS, SIDES)):
        raise ValueError(f"{path}: erwartete vier Einträge für Block 20")
    return keyed


def compare(audit_path, main_path):
    audit, main = read(audit_path), read(main_path)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("h", "seite", "paare", "summe_F_kontrolle", "summe_F_hauptlauf", "differenz"))
    for key in audit:
        a, b = audit[key], main[key]
        for field in ("block_von_exklusiv", "block_bis_inklusiv", "logd_bis_exklusiv", "muster", "paare"):
            if a[field] != b[field]:
                raise ValueError(f"{key}: {field} stimmt nicht überein")
        x, y = float(a["summe_F"]), float(b["summe_F"])
        if not math.isclose(x, y, rel_tol=0.0, abs_tol=1e-10):
            raise ValueError(f"{key}: abweichende Gewichtssumme ({x} / {y})")
        writer.writerow((*key, a["paare"], x, y, x-y))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cmd = parser.add_subparsers(dest="action", required=True)
    cmd.add_parser("zaehlen").add_argument("repo", type=Path)
    check = cmd.add_parser("vergleichen")
    check.add_argument("kontrolle", type=Path)
    check.add_argument("hauptlauf", type=Path)
    args = parser.parse_args()
    if args.action == "zaehlen":
        block_totals(args.repo)
    else:
        compare(args.kontrolle, args.hauptlauf)


if __name__ == "__main__":
    main()
