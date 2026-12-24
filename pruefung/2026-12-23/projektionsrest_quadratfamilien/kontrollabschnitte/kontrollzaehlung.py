#!/usr/bin/env python3
"""Explorative Modulo-35-Zählung für Abstand 12 und log10(y) = −1,60.

python -B kontrollzaehlung.py REPO QUADRATFAMILIEN ZIEL

REPO enthält die Theorie-JSON und pilot_v5.py aus dem Versuch-5-Branch.
QUADRATFAMILIEN enthält die vier im Prüfmaterial gespeicherten NPZ-Dateien.
Alle Primzahlen im Intervall (L,2L] zählen als Einzelprimzahlen. Bei Paaren
entscheidet die kleinere Primzahl über das Intervall und den Block.
"""
import argparse
import csv
import json
import math
import os
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


H = 12
SIDES = ("gross", "klein")
CONTROLS = ("1e8", "3e8", "3e9")
CHUNK = 12_000_000
HEADER = ("block", "rest35", "primecount", "F12_gross", "F12_klein",
          "paarzahl_gross", "paargewicht_gross", "paarzahl_klein", "paargewicht_klein")


def load_kernel(repo, tag, pilot):
    profile = json.loads((repo / "ausgabe" / "versuch5" / f"theorie_erkundung_{tag}.json").read_bytes())
    band, = [x for x in profile["klassen"] if x["log_y"] == -1.6]
    lower = 10 ** int(2 * band["von"])
    upper = 10 ** int(2 * band["bis"])
    rows = []

    def visit(start, product, mask):
        for psi, conductor in ((-4, 4), (8, 8), (-8, 8)):
            if lower <= (conductor * product) ** 2 < upper:
                rows.append((psi, mask))
        for j in range(start, len(pilot.L)):
            new_product = product * pilot.L[j]
            if (4 * new_product) ** 2 >= upper:
                break
            visit(j + 1, new_product, mask | (1 << j))

    visit(0, 1, 0)
    if len(rows) != band["muster"]:
        raise ValueError(f"{tag}: falsche Zahl der Muster")
    tables = [pilot.score_tables(H, side, rows)[0] for side in SIDES]
    return int(profile["lo"]), len(rows), tables


def count_block(left, right, base_primes, tables, pilot):
    prime_count = np.zeros(35, dtype=np.int64)
    prime_weight = np.zeros((2, 35))
    pair_count = np.zeros((2, 35), dtype=np.int64)
    pair_weight = np.zeros((2, 35))
    component_sums = np.zeros((2, 2))
    for boundary in range(left, right, CHUNK):
        end = min(right, boundary + CHUNK)
        first = boundary + 1 + boundary % 2
        n_odd = (end - first) // 2 + 1
        # Der Rand enthält zusätzlich alle möglichen größeren Partner.
        flags = np.ones(n_odd + H // 2, dtype=bool)
        for prime in base_primes:
            flags[((-first * ((prime + 1) // 2)) % prime)::prime] = False
        indices = np.flatnonzero(flags)
        n = first + 2 * indices
        stop = indices.searchsorted(n_odd)
        inverse = np.empty(len(flags), dtype=np.int32)
        inverse[indices] = np.arange(len(indices), dtype=np.int32)
        candidate = indices[:stop] + H // 2
        small = np.flatnonzero(flags[candidate])
        large = inverse[candidate[small]]
        residues = n % 35
        bits = pilot.encode(n)
        mod8 = n % 8
        psi4 = pilot.PSI[-4][mod8]
        psi8 = pilot.PSI[8][mod8] + pilot.PSI[-8][mod8]
        prime_count += np.bincount(residues[:stop], minlength=35)
        for side, endpoints in enumerate((large, small)):
            part4 = tables[side][-4][bits] * psi4
            part8 = tables[side][8][bits] * psi8
            score = part4 + part8
            prime_weight[side] += np.bincount(residues[:stop], weights=score[:stop], minlength=35)
            pair_count[side] += np.bincount(residues[endpoints], minlength=35)
            pair_weight[side] += np.bincount(residues[endpoints], weights=score[endpoints], minlength=35)
            component_sums[side] += (part4[endpoints].sum(), part8[endpoints].sum())
    return prime_count, prime_weight, pair_count, pair_weight, component_sums


def odd_base_primes(lo, pilot):
    return np.flatnonzero(pilot.sieve(math.isqrt(2 * lo + H)))[1:].tolist()


def check_target(repo, archive, pilot):
    lo, _, tables = load_kernel(repo, "1e9", pilot)
    result = count_block(lo, lo + lo // 40, odd_base_primes(lo, pilot), tables, pilot)
    n, weights, pairs, pair_weights, _ = result
    with np.load(archive / "radwerte.npz") as data:
        (family, multiplier), = np.argwhere(data["h"] == H)
        np.testing.assert_array_equal(n, data["primecount"][0])
        np.testing.assert_array_equal(pairs, data["c35"][family, multiplier, :, 0])
        np.testing.assert_allclose(weights, data["primes35"][family, :, 0], rtol=0, atol=1e-10)
        np.testing.assert_allclose(pair_weights, data["s35"][family, multiplier, :, 0], rtol=0, atol=1e-10)
    print("Zielabschnitt: Einzelprim- und Paardaten modulo 35 für Block 1 abgeglichen.", flush=True)


def run_section(repo, archive, out, tag, pilot):
    lo, patterns, tables = load_kernel(repo, tag, pilot)
    if lo % 40:
        raise ValueError("Blockgrenzen stimmen nicht mit der gespeicherten Einteilung überein")
    width = lo // 40
    base_primes = odd_base_primes(lo, pilot)
    with np.load(archive / f"werte_{tag}.npz") as data:
        if int(data["lo"]) != lo:
            raise ValueError("Abweichende Intervallgrenzen")
        (row, column), = np.argwhere(data["h"] == H)
        old_count = data["cnt"][row, column]
        old_components = data["vals"][row, column]
    records = []
    max_error = 0.0
    for b in range(40):
        left = lo + b * width
        result = count_block(left, left + width, base_primes, tables, pilot)
        n, weights, pairs, pair_weights, components = result
        np.testing.assert_array_equal(pairs.sum(axis=1), [old_count[b], old_count[b]])
        np.testing.assert_allclose(components, old_components[:, b], rtol=0, atol=1e-10)
        np.testing.assert_allclose(pair_weights.sum(axis=1), old_components[:, b].sum(axis=1),
                                   rtol=0, atol=1e-10)
        max_error = max(max_error, float(np.max(np.abs(components - old_components[:, b]))))
        for a in range(35):
            records.append((b + 1, a, n[a], *weights[:, a], pairs[0, a], pair_weights[0, a],
                            pairs[1, a], pair_weights[1, a]))
        if (b + 1) % 10 == 0:
            print(f"{tag}: {b + 1}/40 Blöcke geprüft", flush=True)
    filename = out / f"werte_h12_{tag}.csv"
    temp = filename.with_suffix(".tmp")
    with temp.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(records)
    temp.replace(filename)
    print(f"{tag}: L={lo}, Muster={patterns}, größte Differenz der archivierten "
          f"unnormierten Paar-Komponentensummen={max_error:.12g}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", type=Path)
    parser.add_argument("archiv", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo.resolve() / "pruefung/2026-11-19/versuch5/counts"))
    import pilot_v5 as pilot
    args.ziel.mkdir(exist_ok=True, parents=True)
    check_target(args.repo, args.archiv, pilot)
    for tag in CONTROLS:
        run_section(args.repo, args.archiv, args.ziel, tag, pilot)


if __name__ == "__main__":
    main()
