#!/usr/bin/env python3
"""Explorativer 2×2-Vergleich für h=12 aus den archivierten Zellen.

python -B vierfelder.py REPO ERGEBNISVERZEICHNIS [--ausgabe ZIEL]

Das Ergebnisverzeichnis enthält S_kreuz.csv und S_kreuz_zellen.csv. Für die
bekannten Diagonalen werden nur die 41 kurzen Randstreifen der größeren
Seite nachgerechnet. Kein kompletter Einzelprimzahl- oder Paarzähllauf.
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


BASE = Path("pruefung/2026-12-23/projektionsrest_quadratfamilien")
TAGS = ("1e9", "3e9")
SIDES = ("gross", "klein")
# Koeffizienten in der Reihenfolge (Abschnitt, Kern) = AA, AB, BA, BB.
DEFINITIONS = {
    "Feld_AA": (1, 0, 0, 0),
    "Feld_AB": (0, 1, 0, 0),
    "Feld_BA": (0, 0, 1, 0),
    "Feld_BB": (0, 0, 0, 1),
    "Kern_B_minus_A_in_Abschnitt_A": (-1, 1, 0, 0),
    "Kern_B_minus_A_in_Abschnitt_B": (0, 0, -1, 1),
    "Abschnitt_B_minus_A_bei_Kern_A": (-1, 0, 1, 0),
    "Abschnitt_B_minus_A_bei_Kern_B": (0, -1, 0, 1),
    "Abschnitt_B_minus_A_balanciert": (-0.5, -0.5, 0.5, 0.5),
    "Kern_B_minus_A_balanciert": (-0.5, 0.5, -0.5, 0.5),
    "Interaktion_Differenz_der_Kernkontraste_B_minus_A": (1, -1, -1, 1),
}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def save(path, columns, rows):
    with path.with_suffix(".tmp").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(rows)
    path.with_suffix(".tmp").replace(path)


def cross_cells(records, tag, kernel):
    n = np.zeros((2, 40, 35), dtype=np.int64)
    w = np.zeros_like(n, dtype=float)
    p = np.zeros_like(n)
    seen = np.zeros_like(n, dtype=bool)
    for row in records:
        if (row["abschnitt"], row["kernreferenz"]) != (tag, kernel):
            continue
        idx = SIDES.index(row["seite"]), int(row["block"])-1, int(row["rest35"])
        if not (0 <= idx[1] < 40 and 0 <= idx[2] < 35) or seen[idx]:
            raise ValueError(f"{tag}/{kernel}: ungültiger oder wiederholter Zellindex {idx}")
        n[idx] = int(row["anzahl_einzel_passend"])
        w[idx] = float(row["gewichtssumme_einzel_passend"])
        p[idx] = int(row["paarzahl"])
        seen[idx] = True
    if not seen.all() or not np.isfinite(w).all() or np.any(p < 0):
        raise ValueError(f"{tag}/{kernel}: unvollständiges oder ungültiges Raster")
    return n, w, p


def block_diagnostics(raw, n, scale, groups):
    # Erst Abschnitte getrennt auswerten. Vor der Auslassung sind innerhalb
    # eines Abschnitts alle Kerne und Seiten mit ihren Koeffizienten gekoppelt.
    block = raw.reshape(groups, -1).sum(axis=1)
    size = n.reshape(groups, -1).sum(axis=1)
    leave = (raw.sum() - block) * scale / (n.sum() - size)
    return math.sqrt((groups - 1) / groups) * np.linalg.norm(leave - leave.mean())


def analyze(repo, data, out):
    controls = repo / BASE / "kontrollabschnitte"
    sys.path.insert(0, str(controls))
    sys.path.insert(0, str(repo / "pruefung/2026-11-19/versuch5/counts"))
    import kontrollzaehlung as counter
    import partnerstandardisierung as standard
    import pilot_v5 as pilot

    cross = read_csv(data / "S_kreuz_zellen.csv")
    old = {(r["abschnitt"], r["seite"]): r
           for r in read_csv(controls / "partnerstandardisierung.csv")}
    new = {(r["abschnitt"], r["kernreferenz"], r["seite"]): r
           for r in read_csv(data / "S_kreuz.csv")}
    if len(cross) != 5600 or len(new) != 6:
        raise ValueError("Unerwartete Größe der Kreuzdateien")
    fields, block_rows, result_rows, value_rows = [], [], [], []
    counts, scales = [], []
    for tag in TAGS:
        theory = json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{tag}.json").read_bytes())
        lo, _, tables = counter.load_kernel(repo, tag, pilot)
        scale = math.sqrt(lo * math.sqrt(2))
        scales.append(scale)
        n, w, pn, _ = standard.load_cells(tag, repo / BASE / "quadratfamilien", controls)
        edge_n, edge_w = standard.edges(lo, tables[0], pilot)
        n[0] += np.diff(edge_n, axis=0)
        w[0] += np.diff(edge_w, axis=0)
        sizes = pn.sum(axis=2)
        np.testing.assert_array_equal(sizes[0], sizes[1])
        counts.append(sizes[0])
        for kernel, lower in zip(TAGS, (10.5, 11.0)):
            (idx,) = [i for i, b in enumerate(theory["klassen"])
                      if (b["von"], b["bis"]) == (lower, lower + 0.5)]
            band = theory["klassen"][idx]
            model = np.array([theory["seiten"][f"12_{s}"]["theorie"][idx] for s in SIDES])
            observed = np.array([theory["seiten"][f"12_{s}"]["b"][idx] for s in SIDES])
            if kernel == tag:
                weights = w
            else:
                checked_n, weights, checked_pn = cross_cells(cross, tag, kernel)
                np.testing.assert_array_equal(checked_n, n)
                np.testing.assert_array_equal(checked_pn, pn)
            raw = standard.matched_sums(n, weights, pn)
            side_data = []
            for label, ix in (("gross", [0]), ("klein", [1]), ("mittel", [0, 1])):
                block = raw[ix].mean(axis=0)
                m = model[ix].mean()
                s = block.sum() * scale / sizes[0].sum()
                jk = block_diagnostics(block, sizes[0], scale, 40)
                if kernel == tag:
                    ref = old[tag, label]
                    names = ("b_std", "modell", "std_minus_modell", "block_jk_std_minus_modell")
                else:
                    ref = new[tag, kernel, label]
                    names = ("S", "M", "S_minus_M", "block_jackknife")
                np.testing.assert_allclose([s, m, s-m, jk], [float(ref[k]) for k in names],
                                           rtol=0, atol=1e-12)
                p = observed[ix].mean()
                np.testing.assert_allclose((s-m) + (p-s), p-m, rtol=0, atol=1e-14)
                value_rows.append((tag, lo, kernel, lower, lower + 0.5, band["log_y"],
                                   band["muster"], label, sizes[0].sum(), s, m, s-m,
                                   jk, p, p-m, p-s))
                side_data.append((s-m, block))
                for b in range(40):
                    block_rows.append((tag, lo, kernel, lower, lower + 0.5, band["log_y"],
                                       label, b+1, sizes[0, b], scale, block[b], m))
            fields.append(side_data)

    for label, terms in DEFINITIONS.items():
        c = np.array(terms).reshape(2, 2)
        for si, side in enumerate((*SIDES, "mittel")):
            point = sum(wt * datum[si][0] for wt, datum in zip(terms, fields))
            diagnostics = []
            for groups in (40, 10):
                for section in range(2):
                    if not np.any(c[section]):
                        diagnostics.append("")
                        continue
                    joint = sum(c[section, k] * fields[2*section+k][si][1] for k in range(2))
                    diagnostics.append(block_diagnostics(joint, counts[section], scales[section], groups))
            result_rows.append((label, side, *terms, point, *diagnostics))
    out.mkdir(exist_ok=True, parents=True)
    save(out / "vierfelder_werte.csv",
         "abschnitt untergrenze kernreferenz logd_von logd_bis logy muster seite paare "
         "S M S_minus_M JK40_S_minus_M P P_minus_M P_minus_S", value_rows)
    save(out / "vierfelder_bloecke.csv",
         "abschnitt untergrenze kernreferenz logd_von logd_bis logy seite block paare_block "
         "wurzel_x S_zaehler_block M", block_rows)
    save(out / "vierfelder_kontraste.csv",
         "groesse seite koeff_AA koeff_AB koeff_BA koeff_BB R_linearkombination "
         "JK40_Abschnitt_A JK40_Abschnitt_B JK10_Abschnitt_A JK10_Abschnitt_B", result_rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ergebnisverzeichnis", type=Path)
    parser.add_argument("--ausgabe", type=Path)
    args = parser.parse_args()
    analyze(args.repo.resolve(), args.ergebnisverzeichnis, args.ausgabe or args.ergebnisverzeichnis)


if __name__ == "__main__":
    main()
