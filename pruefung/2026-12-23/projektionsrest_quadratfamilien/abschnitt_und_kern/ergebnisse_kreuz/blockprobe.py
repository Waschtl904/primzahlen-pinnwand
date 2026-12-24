#!/usr/bin/env python3
"""Block 20 je Kreuzfeld mit dem älteren Paarzähler und anderem Teilblockraster prüfen."""
import argparse
import csv
import json
from pathlib import Path
import sys
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ergebnisse", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    prüfpfad = repo / "pruefung/2026-12-23/projektionsrest_quadratfamilien/kontrollabschnitte"
    sys.path[:0] = [str(repo), str(prüfpfad), str(repo / "pruefung/2026-11-19/versuch5/counts")]
    import kontrollzaehlung as counter
    import pilot_v5 as pilot
    from versuch5_lesen import Abschnitt

    with (args.ergebnisse / "S_kreuz_zellen.csv").open() as stream:
        source = list(csv.DictReader(stream))
    counter.CHUNK = 7_000_000
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "kern", "block", "seite", "max_abs_zellsumme", "abs_paarblockprofil"))
    for tag, kernel in (("1e9", "3e9"), ("3e9", "1e9")):
        old = Abschnitt(f"erkundung_{tag}")
        _, _, tables = counter.load_kernel(repo, kernel, pilot)
        width = old.lo // 40
        left = old.lo + 19 * width
        primes = counter.odd_base_primes(old.lo, pilot)
        unshifted = counter.count_block(left, left + width, primes, tables, pilot)
        shifted = counter.count_block(left + 12, left + width + 12, primes, tables, pilot)
        # Beide Endpunkte der echten Paare sind dem Intervall der kleineren Zahl zugeordnet.
        p = json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{kernel}.json").read_bytes())
        band, = [v for v in p["klassen"] if v["log_y"] == -1.6]
        column = old.klasse(old.log_x - 0.5 * (band["von"] + band["bis"]))
        for si, side in enumerate(("gross", "klein")):
            rows = sorted((r for r in source if r["abschnitt"] == tag and r["kernreferenz"] == kernel
                           and r["seite"] == side and r["block"] == "20"), key=lambda r: int(r["rest35"]))
            assert [int(r["rest35"]) for r in rows] == list(range(35))
            n, f = (shifted if si == 0 else unshifted)[:2]
            np.testing.assert_array_equal(n, [int(r["anzahl_einzel_passend"]) for r in rows])
            np.testing.assert_array_equal(unshifted[2][si], [int(r["paarzahl"]) for r in rows])
            cell_error = np.max(np.abs(f[si] - [float(r["gewichtssumme_einzel_passend"]) for r in rows]))
            archive = old.seite(12, side)
            pair_error = abs(unshifted[3][si].sum()/archive["einheit"] - archive["b_block"][19, column])
            assert cell_error < 2e-9 and pair_error < 2e-11
            writer.writerow((tag, kernel, 20, side, cell_error, pair_error))


if __name__ == "__main__":
    main()
