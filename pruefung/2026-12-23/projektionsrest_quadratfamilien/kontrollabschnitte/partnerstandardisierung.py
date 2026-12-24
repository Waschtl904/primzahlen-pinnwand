#!/usr/bin/env python3
"""Explorativ: Standardisierung auf die Paardichten je Block und Rest modulo 35.

python -B partnerstandardisierung.py REPO QUADRATFAMILIEN KONTROLLDATEN > ergebnis.csv

KONTROLLDATEN enthält die drei Dateien werte_h12_<tag>.csv und standardmäßig
kontrollzaehlung.py. Mit --zaehler lässt sich der Pfad des Zählers angeben.
"""
import argparse
import csv
import importlib.util
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


SIDES = ("gross", "klein")


def load_cells(tag, archive, controls):
    """Seite, Block, Rest. Beide unverschobenen Spenderpopulationen sind gleich."""
    if tag == "1e9":
        with np.load(archive / "radwerte.npz") as f:
            (i, j), = np.argwhere(f["h"] == 12)
            n = np.stack([f["primecount"]] * 2)
            return n, f["primes35"][i], f["c35"][i, j], f["s35"][i, j]
    with (controls / f"werte_h12_{tag}.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    expected = [(b, r) for b in range(1, 41) for r in range(35)]
    if [(int(r["block"]), int(r["rest35"])) for r in rows] != expected:
        raise ValueError(f"{tag}: unvollständiges Raster")

    def field(name, dtype):
        return np.array([r[name] for r in rows], dtype=dtype).reshape(40, 35)

    n = np.stack([field("primecount", np.int64)] * 2)
    weights = np.array([field(f"F12_{s}", float) for s in SIDES])
    pairs = np.array([field(f"paarzahl_{s}", np.int64) for s in SIDES])
    scores = np.array([field(f"paargewicht_{s}", float) for s in SIDES])
    return n, weights, pairs, scores


def edges(lo, gross_table, pilot):
    """Zahl und Gewicht der Primzahlen in (z,z+12] an allen 41 Blockgrenzen."""
    counts = np.zeros((41, 35), dtype=np.int64)
    weights = np.zeros((41, 35))
    primes = np.flatnonzero(pilot.sieve(math.isqrt(2 * lo + 12)))
    for b in range(41):
        z = lo + b * (lo // 40)
        candidates = np.arange(z + 1, z + 13, dtype=np.int64)
        # Alle Kandidaten sind größer als die hier verwendeten Siebprimzahlen.
        n = candidates[~np.any(candidates[:, None] % primes == 0, axis=1)]
        bits = pilot.encode(n)
        mod8 = n % 8
        f = gross_table[-4][bits] * pilot.PSI[-4][mod8]
        f += gross_table[8][bits] * (pilot.PSI[8][mod8] + pilot.PSI[-8][mod8])
        counts[b] = np.bincount(n % 35, minlength=35)
        weights[b] = np.bincount(n % 35, weights=f, minlength=35)
    return counts, weights


def matched_sums(count, weights, pair_count):
    if np.any(count < pair_count) or np.any((count == 0) & (weights != 0)):
        raise ValueError("Spenderpopulation passt nicht zu den Paar-Endpunkten.")
    mean = np.divide(weights, count, out=np.zeros_like(weights), where=count > 0)
    return (pair_count * mean).sum(axis=-1)


def jackknife(values):
    return math.sqrt(39/40) * np.linalg.norm(values - values.mean())


def section(tag, repo, archive, controls, counter, pilot):
    lo, _, tables = counter.load_kernel(repo, tag, pilot)
    n, weights, pair_n, pair_score = load_cells(tag, archive, controls)
    pre_shift = matched_sums(n, weights, pair_n)
    edge_n, edge_f = edges(lo, tables[0], pilot)
    n[0] += np.diff(edge_n, axis=0)
    weights[0] += np.diff(edge_f, axis=0)
    std_raw = matched_sums(n, weights, pair_n)
    observed_raw = pair_score.sum(axis=-1)
    counts = pair_n.sum(axis=-1)
    np.testing.assert_array_equal(counts[0], counts[1])
    per_block = counts[0]
    total = int(per_block.sum())
    scale = math.sqrt(lo * math.sqrt(2))
    theory = json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{tag}.json").read_bytes())
    ix, = [i for i, v in enumerate(theory["klassen"]) if v["log_y"] == -1.6]
    model = np.array([theory["seiten"][f"12_{s}"]["theorie"][ix] for s in SIDES])
    for which, side in (([0], "gross"), ([1], "klein"), ([0, 1], "mittel")):
        obs = observed_raw[which].mean(axis=0)
        std = std_raw[which].mean(axis=0)
        m = model[which].mean()
        observed, standardized = (a.sum() * scale / total for a in (obs, std))
        correction = (std-pre_shift[which].mean(axis=0)).sum() * scale / total
        # Gleicher ausgelassener Paarblock bei Messung, Standardisierung und
        # auf beiden Seiten. Die verbleibenden Zellen behalten ihre Spender.
        omitted_obs = (obs.sum() - obs) * scale / (total - per_block)
        omitted_std = (std.sum() - std) * scale / (total - per_block)
        pair_minus_std = observed - standardized
        std_minus_model = standardized - m
        np.testing.assert_allclose(pair_minus_std + std_minus_model, observed - m,
                                   atol=1e-14, rtol=0)
        yield (tag, lo, side, total, observed, standardized, m,
               pair_minus_std, std_minus_model, observed-m, correction,
               jackknife(omitted_obs-omitted_std), jackknife(omitted_std-m),
               jackknife(omitted_obs-m))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("repo", "quadratfamilien", "kontrolldaten"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--zaehler", type=Path)
    args = parser.parse_args()
    path = args.zaehler or args.kontrolldaten / "kontrollzaehlung.py"
    spec = importlib.util.spec_from_file_location("kontrollzaehlung", path)
    counter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(counter)
    sys.path.insert(0, str(args.repo.resolve() / "pruefung/2026-11-19/versuch5/counts"))
    import pilot_v5 as pilot
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "untergrenze", "seite", "paare", "b_paar", "b_std", "modell",
                     "paar_minus_std", "std_minus_modell", "paar_minus_modell",
                     "randkorrektur_b_std", "block_jk_paar_minus_std", "block_jk_std_minus_modell",
                     "block_jk_paar_minus_modell"))
    for tag in ("1e8", "3e8", "1e9", "3e9"):
        writer.writerows(section(tag, args.repo, args.quadratfamilien,
                                 args.kontrolldaten, counter, pilot))


if __name__ == "__main__":
    main()
