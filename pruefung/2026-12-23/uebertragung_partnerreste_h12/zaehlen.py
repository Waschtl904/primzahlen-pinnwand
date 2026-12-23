#!/usr/bin/env python3
"""Einzelprimzahl-Gewichtssummen für den vorab festgelegten Maskentest, h=12.

python -B zaehlen.py REPO ZIELORDNER
Benötigt Python 3.10+ und NumPy. In zellen.csv stehen die Anzahlen der
Einzelprimzahlen und die drei unnormierten Gewichtssummen jeder Zelle.
"""
import argparse
import csv
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


LOWER = 31_622_760
GAP = 12
NBLOCKS = 40
# Spaltenname, relatives Klassenetikett, Exponent e für
# 10**e <= d**2 < 10**(e+1), Musteranzahl laut archivierter Bandmetadaten.
BANDS = (("links", -2.10, 19, 55_433),
         ("mitte", -1.60, 18, 41_532),
         ("rechts", -1.10, 17, 30_717))
SIDES = ("gross", "klein")


def pattern_bands(primes):
    """Alle drei Halbdekaden mit exakter ganzzahliger Führerprüfung."""
    groups = [[] for _ in BANDS]
    bounds = [(10**e, 10**(e+1)) for _, _, e, _ in BANDS]
    largest = max(hi for _, hi in bounds)

    def visit(start, product, mask):
        for character, factor in ((-4, 4), (8, 8), (-8, 8)):
            conductor_squared = (factor*product)**2
            for i, (low, high) in enumerate(bounds):
                if low <= conductor_squared < high:
                    groups[i].append((character, mask))
                    break
        for j in range(start, len(primes)):
            new_product = product*primes[j]
            if (4*new_product)**2 >= largest:
                break
            visit(j+1, new_product, mask | (1 << j))

    visit(0, 1, 0)
    if [len(group) for group in groups] != [count for _, _, _, count in BANDS]:
        raise ValueError("Musterzahlen stimmen nicht mit den festgelegten Bändern überein")
    return groups


def count_side(side, flags, patterns, pilot):
    tables = [pilot.score_tables(GAP, side, band)[0] for band in patterns]
    shift = GAP if side == "gross" else 0
    width, remainder = divmod(LOWER, NBLOCKS)
    if remainder:
        raise ValueError("Abschnitt ist nicht in gleich große Blöcke teilbar")
    counted = 0
    rows = []
    for b in range(NBLOCKS):
        left = LOWER + b*width + shift
        right = left + width
        p = left + 1 + np.flatnonzero(flags[left+1:right+1])
        residues = p % 35
        counts = np.bincount(residues, minlength=35)
        counted += int(counts.sum())
        bits = pilot.encode(p)
        r8 = p % 8
        psi4 = pilot.PSI[-4][r8]
        psi8 = pilot.PSI[8][r8] + pilot.PSI[-8][r8]
        weights = []
        for table in tables:
            scores = table[-4][bits]*psi4 + table[8][bits]*psi8
            weights.append(np.bincount(residues, weights=scores, minlength=35))
        for r in range(35):
            rows.append((side, b+1, r, int(counts[r]), *(w[r] for w in weights)))
    if counted != np.count_nonzero(flags[LOWER+shift+1:2*LOWER+shift+1]):
        raise ValueError("Blockzählungen decken das Endpunktintervall unvollständig ab")
    return rows


def write(path, header, rows):
    with path.with_suffix(".tmp").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    path.with_suffix(".tmp").replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo.resolve() / "pruefung/2026-11-19/versuch5/counts"))
    import pilot_v5 as pilot

    patterns = pattern_bands(pilot.L)
    metadata = []
    for name, label, e, count in BANDS:
        center = math.log10(LOWER*math.sqrt(2)) - (e/2+0.25)
        if round(center, 2) != label:
            raise ValueError(f"{name}: unpassende relative Klassenlage")
        metadata.append((name, label, center, e/2, (e+1)/2, count))
    flags = pilot.sieve(2*LOWER + GAP)
    rows = []
    for side in SIDES:
        rows.extend(count_side(side, flags, patterns, pilot))
    args.ziel.mkdir(exist_ok=True, parents=True)
    write(args.ziel/"zellen.csv", ("seite", "block", "rest35", "n_einzel",
          "w_links", "w_mitte", "w_rechts"), rows)
    write(args.ziel/"baender.csv", ("band", "klasse_y", "log10_y", "logd_von",
          "logd_bis_exklusiv", "muster"), metadata)


if __name__ == "__main__":
    main()
