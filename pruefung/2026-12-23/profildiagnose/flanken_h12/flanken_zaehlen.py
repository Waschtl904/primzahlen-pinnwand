#!/usr/bin/env python3
"""Explorativ: standardisierte Einzelprimzahl-Flanken für h=12.

python -B flanken_zaehlen.py REPO ZIEL
Liest die archivalischen Paarhäufigkeiten (Block × Rest modulo 35).
Berechnet nur die fehlenden Mustergewichtssummen aller Einzelprimzahlen.
"""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


PR = Path("pruefung/2026-12-23")
BASE = PR / "projektionsrest_quadratfamilien"
SIDES = ("gross", "klein")
FIELDS = (("1e9", -1.10, 20, 72_657), ("3e9", -2.10, 23, 140_795))
CELL_HEADER = ("abschnitt kernreferenz seite block rest35 anzahl_einzel_passend "
               "gewichtssumme_einzel_passend paarzahl").split()
SUMMARY_HEADER = ("abschnitt kernreferenz logd_von logd_bis logy muster seite "
                  "paare S M S_minus_M block_jackknife").split()


def measure(repo, tag, klasselabel, exponent, patterns, tables, counter, pilot, standard, cross):
    theory = json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{tag}.json").read_bytes())
    lo = int(theory["lo"])
    if lo % 40:
        raise ValueError(f"{tag}: Abschnitt nicht gleichmäßig in 40 Blöcke teilbar")
    ix, = [i for i, c in enumerate(theory["klassen"]) if c["log_y"] == klasselabel]
    band = theory["klassen"][ix]
    lower, upper = exponent / 2, (exponent + 1) / 2
    if (band["von"], band["bis"], band["muster"]) != (lower, upper, patterns):
        raise ValueError(f"{tag}: Musterkern und Modellklasse stimmen nicht überein")
    model = np.array([theory["seiten"]["12_" + s]["theorie"][ix] for s in SIDES])
    counts, _, pairs, _ = standard.load_cells(tag, repo / BASE / "quadratfamilien",
                                              repo / BASE / "kontrollabschnitte")
    weights = np.zeros_like(counts, dtype=float)
    np.testing.assert_array_equal(counts[0], counts[1])
    width = lo // 40
    primes = counter.odd_base_primes(lo, pilot)
    for i in range(40):
        left = lo + i * width
        n, weighted = cross.prime_sums(left, left + width, primes, tables, pilot, counter.CHUNK)
        np.testing.assert_array_equal(n, counts[1, i])
        weights[:, i] = weighted
        if (i + 1) % 10 == 0:
            print(f"{tag}: {i + 1}/40 Blöcke mit archivierten Einzelprimzahlen je Rest abgeglichen.",
                  flush=True)
    # Der kleinere Endpunkt bestimmt den Paarblock. Für größere Endpunkte
    # muss die Spenderpopulation daher im um 12 verschobenen Intervall liegen.
    edge_n, edge_f = standard.edges(lo, tables[0], pilot)
    counts[0] += np.diff(edge_n, axis=0)
    weights[0] += np.diff(edge_f, axis=0)
    raw = standard.matched_sums(counts, weights, pairs)
    n_pair = pairs.sum(axis=2)
    np.testing.assert_array_equal(n_pair[0], n_pair[1])
    per_block = n_pair[0]
    total = int(per_block.sum())
    scale = math.sqrt(lo * math.sqrt(2))
    kernel = f"{lower:.1f}_{upper:.1f}"
    cells = [(tag, kernel, side, i+1, r, counts[j, i, r], weights[j, i, r], pairs[j, i, r])
             for j, side in enumerate(SIDES) for i in range(40) for r in range(35)]
    summary = []
    for side, which in (("gross", [0]), ("klein", [1]), ("mittel", [0, 1])):
        block = raw[which].mean(axis=0)
        s, m = block.sum() * scale / total, model[which].mean()
        omitted = (block.sum() - block) * scale / (total - per_block)
        summary.append((tag, kernel, lower, upper, klasselabel, patterns, side, total, s, m,
                        s-m, standard.jackknife(omitted)))
    return summary, cells


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    for path in (repo / BASE / "abschnitt_und_kern", repo / BASE / "kontrollabschnitte",
                 repo / PR / "abstandstest_12_48", repo / "pruefung/2026-11-19/versuch5/counts"):
        sys.path.insert(0, str(path))
    import kreuzsummen as cross
    import kontrollzaehlung as counter
    import partnerstandardisierung as standard
    import pilot_v5 as pilot
    from zaehlen import build_tables

    summary, cells = [], []
    for tag, label, exponent, patterns in FIELDS:
        tables, = build_tables(pilot, [exponent])
        sums, detail = measure(repo, tag, label, exponent, patterns, tables,
                               counter, pilot, standard, cross)
        summary.extend(sums)
        cells.extend(detail)
    args.ziel.mkdir(exist_ok=True, parents=True)
    for name, header, rows in (("S_flanke.csv", SUMMARY_HEADER, summary),
                               ("S_flanke_zellen.csv", CELL_HEADER, cells)):
        dest = args.ziel / name
        tmp = dest.with_suffix(".tmp")
        with tmp.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(header)
            writer.writerows(rows)
        tmp.replace(dest)


if __name__ == "__main__":
    main()
