#!/usr/bin/env python3
"""Zwei fehlende S-Zellen für Abstand 12. Ohne Unterbefehl wird nur Hilfe angezeigt."""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np

BASE = Path("pruefung/2026-12-23/projektionsrest_quadratfamilien")
CROSS = (("1e9", "3e9"), ("3e9", "1e9"))
SIDES = ("gross", "klein")


def prime_sums(left, right, base_primes, tables, pilot, chunk):
    """Unverschobener Block (left,right]. Addiert F je Rest für alle Einzelprimzahlen."""
    counts = np.zeros(35, dtype=np.int64)
    weights = np.zeros((2, 35))
    for boundary in range(left, right, chunk):
        first = boundary + 1 + boundary % 2
        end = min(boundary + chunk, right)
        flags = np.ones(1 + (end - first) // 2, dtype=bool)
        for p in base_primes:
            flags[(-first * ((p + 1) // 2)) % p::p] = False
        n = first + 2 * np.flatnonzero(flags)
        bits, r8, r35 = pilot.encode(n), n % 8, n % 35
        counts += np.bincount(r35, minlength=35)
        for side, z in enumerate(tables):
            scores = z[-4][bits] * pilot.PSI[-4][r8]
            scores += z[8][bits] * (pilot.PSI[8][r8] + pilot.PSI[-8][r8])
            weights[side] += np.bincount(r35, weights=scores, minlength=35)
    return counts, weights


def section(repo, tag, kernel, selftest, counter, standard, pilot):
    controls = repo / BASE / "kontrollabschnitte"
    archive = repo / BASE / "quadratfamilien"

    def profile(name):
        return json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{name}.json").read_bytes())

    band, = [b for b in profile(kernel)["klassen"] if b["log_y"] == -1.6]
    target = profile(tag)
    index, = [i for i, b in enumerate(target["klassen"])
              if (b["von"], b["bis"]) == (band["von"], band["bis"])]
    lo, y = int(target["lo"]), target["klassen"][index]["log_y"]
    _, patterns, tables = counter.load_kernel(repo, kernel, pilot)
    if patterns != target["klassen"][index]["muster"] or lo % 40:
        raise ValueError(f"{tag}/{kernel}: Musterzahl oder Blockraster abweichend")
    models = [target["seiten"]["12_" + s]["theorie"][index] for s in SIDES]
    n, diagonal, pn, _ = standard.load_cells(tag, archive, controls)
    weights = diagonal.copy() if selftest else np.zeros_like(diagonal)
    width = lo // 40
    primes = counter.odd_base_primes(lo, pilot)
    # Im Selbsttest stammt nur Block 1 aus einem erneuten Einzelprimzahllauf.
    # Alle übrigen Gewichte werden aus der bekannten Diagonale übernommen.
    for b in range(1 if selftest else 40):
        counts, raw = prime_sums(lo+b*width, lo+(b+1)*width, primes, tables, pilot, counter.CHUNK)
        np.testing.assert_array_equal(counts, n[0, b])
        if selftest:
            np.testing.assert_allclose(raw, diagonal[:, b], rtol=0, atol=1e-10)
        weights[:, b] = raw
    edge_n, edge_f = standard.edges(lo, tables[0], pilot)
    n[0] += np.diff(edge_n, axis=0)
    weights[0] += np.diff(edge_f, axis=0)
    raw_s = standard.matched_sums(n, weights, pn)
    pair_counts = pn.sum(axis=2)
    np.testing.assert_array_equal(pair_counts[0], pair_counts[1])
    total = pair_counts[0].sum()
    scale = math.sqrt(lo * math.sqrt(2))
    results = []
    for side, ix in (("gross", [0]), ("klein", [1]), ("mittel", [0, 1])):
        blocks = raw_s[ix].mean(axis=0)
        s = blocks.sum() * scale / total
        model = np.mean([models[i] for i in ix])
        omitted = (blocks.sum()-blocks)*scale/(total-pair_counts[0])
        results.append((tag, kernel, band["von"], band["bis"], y, patterns, side,
                        total, s, model, s-model, standard.jackknife(omitted)))
    if selftest:
        with (controls / "partnerstandardisierung.csv").open() as stream:
            old = {r["seite"]: float(r["b_std"]) for r in csv.DictReader(stream)
                   if r["abschnitt"] == tag}
        for row in results:
            np.testing.assert_allclose(row[8], old[row[6]], atol=1e-12, rtol=0)
    cells = [(tag, kernel, s, b+1, r, n[i, b, r], weights[i, b, r], pn[i, b, r])
             for i, s in enumerate(SIDES) for b in range(40) for r in range(35)]
    return results, cells


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    test = commands.add_parser("selbsttest", help="Nur bekannte Diagonalwerte und einen Block je Abschnitt prüfen.")
    run = commands.add_parser("berechnen", help="Beide offenen Kreuzwerte mit Einzelprimzahllauf bestimmen.")
    for command in (test, run):
        command.add_argument("repo", type=Path, help="Checkout des Pinnwand-PR mit den Kontrollabschnitten.")
    run.add_argument("ziel", type=Path, help="Zielordner für zusammengefasste Ergebnisse und Zelltabellen.")
    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo / BASE / "kontrollabschnitte"))
    sys.path.insert(0, str(repo / "pruefung/2026-11-19/versuch5/counts"))
    import kontrollzaehlung as counter
    import partnerstandardisierung as standard
    import pilot_v5 as pilot
    selftest = args.command == "selbsttest"
    all_results, all_cells = [], []
    for tag, other in CROSS:
        kernel = tag if selftest else other
        results, cells = section(repo, tag, kernel, selftest, counter, standard, pilot)
        all_results.extend(results)
        all_cells.extend(cells)
    if selftest:
        print("Beide bekannten Diagonalen bestätigt: je 1 Block, 35 Reste, 2 Seiten; 6 S-Werte.")
        return
    args.ziel.mkdir(exist_ok=True, parents=True)
    for name, head, data in (
        ("S_kreuz.csv", "abschnitt kernreferenz logd_von logd_bis logy muster seite paare S M S_minus_M block_jackknife", all_results),
        ("S_kreuz_zellen.csv", "abschnitt kernreferenz seite block rest35 anzahl_einzel_passend gewichtssumme_einzel_passend paarzahl", all_cells),
    ):
        dest = args.ziel / name
        with dest.with_suffix(".tmp").open("w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(head.split())
            writer.writerows(data)
        dest.with_suffix(".tmp").replace(dest)


if __name__ == "__main__":
    main()
