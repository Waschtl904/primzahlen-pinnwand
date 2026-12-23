#!/usr/bin/env python3
"""Explorative Nachrechnung von S−M, Abstand 12. Python 3.10+ und NumPy.

python -B dreierprofile.py REPO FLANKENDATEN AUSGABE
FLANKENDATEN enthält S_flanke.csv und S_flanke_zellen.csv. Vier ältere
Felder werden aus den archivierten 40 Blockzählern der Vierfelderrechnung
übernommen. Die Auslassungen koppeln beide Seiten und alle drei Klassen.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np


BASE = Path("pruefung/2026-12-23/projektionsrest_quadratfamilien")
CROSS = BASE / "abschnitt_und_kern/ergebnisse_kreuz"
SECTIONS = {"1e9": (-1.1, "10.0_10.5"), "3e9": (-2.1, "11.5_12.0")}
BANDS = (-2.1, -1.6, -1.1)
SIDES = ("gross", "klein", "mittel")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(rows)


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)


def section(repo, tag, old_blocks, new_cells, reference):
    from partnerstandardisierung import matched_sums
    from vierfelder import cross_cells

    missing, kernel = SECTIONS[tag]
    theory = json.loads((repo / f"ausgabe/versuch5/theorie_erkundung_{tag}.json").read_bytes())
    lower = int(theory["lo"])
    scale = math.sqrt(lower * math.sqrt(2))
    donor_n, donor_w, pairs = cross_cells(new_cells, tag, kernel)
    if np.any(donor_n < 0):
        raise ValueError(f"{tag}: negative Population")
    new = matched_sums(donor_n, donor_w, pairs)
    block_counts = pairs.sum(axis=2)
    np.testing.assert_array_equal(block_counts[0], block_counts[1])
    n = block_counts[0]
    if np.any(n <= 0):
        raise ValueError(f"{tag}: leere Paarpopulation")
    raw = np.empty((3, 3, 40))  # Seite, relative Klasse, Block
    model = np.empty((3, 3))
    for k, band in enumerate(BANDS):
        index, = [i for i, b in enumerate(theory["klassen"]) if b["log_y"] == band]
        for i, side in enumerate(SIDES):
            if side == "mittel":
                model[i, k] = model[:2, k].mean()
            else:
                model[i, k] = theory["seiten"][f"12_{side}"]["theorie"][index]
            if band == missing:
                raw[i, k] = new[i] if i < 2 else new.mean(axis=0)
            else:
                rows = sorted((r for r in old_blocks if r["abschnitt"] == tag
                               and float(r["logy"]) == band and r["seite"] == side),
                              key=lambda r: int(r["block"]))
                np.testing.assert_array_equal([int(r["block"]) for r in rows], range(1, 41))
                np.testing.assert_array_equal([int(r["paare_block"]) for r in rows], n)
                close([float(r["wurzel_x"]) for r in rows], scale)
                close([float(r["M"]) for r in rows], model[i, k])
                raw[i, k] = [float(r["S_zaehler_block"]) for r in rows]
            ref, = (r for r in reference if r["abschnitt"] == tag
                    and float(r["logy"]) == band and r["seite"] == side)
            np.testing.assert_equal(int(ref["paare"]), n.sum())
            s = scale * raw[i, k].sum() / n.sum()
            close([s, model[i, k], s-model[i, k]], [float(ref[name]) for name in ("S", "M", "S_minus_M")])
    close(raw[2], raw[:2].mean(axis=0))
    return lower, scale, n, raw, model


def contrasts(res):
    # Das letzte Achsenpaar entspricht Mitte minus links und Mitte minus rechts.
    return res[..., 1, None] - res[..., [0, 2]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("repo", "flankendaten", "ausgabe"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo / BASE / "kontrollabschnitte"))
    sys.path.insert(0, str(repo / CROSS))
    old_blocks = read(repo / CROSS / "vierfelder_bloecke.csv")
    old_values = read(repo / CROSS / "vierfelder_werte.csv")
    old_contrasts = read(repo / CROSS / "vierfelder_kontraste.csv")
    cells = read(args.flankendaten / "S_flanke_zellen.csv")
    values = read(args.flankendaten / "S_flanke.csv")
    if (len(old_blocks), len(old_values), len(cells), len(values)) != (480, 12, 5600, 6):
        raise ValueError("Unerwartete Größe der Eingabetabellen")
    full_rows, omit_rows = [], []
    for tag in SECTIONS:
        lower, scale, n, raw, model = section(repo, tag, old_blocks, cells, old_values + values)
        total = n.sum()
        residual = scale * raw.sum(axis=-1) / total - model
        diff = contrasts(residual)
        maximum = diff.min(axis=-1) > 0
        diagnoses, counts = {}, {}
        for groups in (40, 10, 4):
            width = 40 // groups
            omitted = []
            for g in range(groups):
                first, stop = g*width, (g+1)*width
                keep = np.ones(40, dtype=bool)
                keep[first:stop] = False
                residual_without = scale * raw[..., keep].sum(axis=-1) / n[keep].sum() - model
                differences = contrasts(residual_without)
                flags = differences.min(axis=-1) > 0
                for i, side in enumerate(SIDES):
                    omit_rows.append((tag, lower, side, groups, first+1, stop, n[keep].sum(),
                                      *residual_without[i], *differences[i], int(flags[i])))
                omitted.append(differences)
            omitted = np.array(omitted)  # Auslassung, Seite, Kontraste
            diagnoses[groups] = np.linalg.norm(omitted - omitted.mean(axis=0), axis=0) * math.sqrt((groups-1)/groups)
            counts[groups] = (omitted.min(axis=-1) > 0).sum(axis=0)
        for i, side in enumerate(SIDES):
            # Die schon untersuchte Flanke muss einschließlich beider
            # gekoppelter Blockdiagnosen die Vierfelderrechnung reproduzieren.
            if tag == "1e9":
                which, sign, section_label = 0, -1, "A"
            else:
                which, sign, section_label = 1, 1, "B"
            old, = (r for r in old_contrasts if r["seite"] == side
                    and r["groesse"] == f"Kern_B_minus_A_in_Abschnitt_{section_label}")
            close(diff[i, which], sign*float(old["R_linearkombination"]))
            for groups in (40, 10):
                close(diagnoses[groups][i, which], float(old[f"JK{groups}_Abschnitt_{section_label}"]))
            full_rows.append((tag, lower, side, total, *residual[i], *diff[i], int(maximum[i]),
                              *diagnoses[40][i], *diagnoses[10][i], counts[40][i], counts[10][i], counts[4][i]))
    args.ausgabe.mkdir(exist_ok=True, parents=True)
    write(args.ausgabe / "dreierprofile.csv",
          "abschnitt untergrenze seite paare R_links R_mitte R_rechts mitte_minus_links mitte_minus_rechts "
          "striktes_maximum JK40_links JK40_rechts JK10_links JK10_rechts "
          "maxima_von_40_einzelauslassungen maxima_von_10_zehntelauslassungen maxima_von_4_viertelauslassungen",
          full_rows)
    write(args.ausgabe / "auslassungen.csv",
          "abschnitt untergrenze seite anzahl_gruppen erster_ausgelassener_block letzter_ausgelassener_block "
          "paare_verbleibend R_links R_mitte R_rechts mitte_minus_links mitte_minus_rechts striktes_maximum",
          omit_rows)


if __name__ == "__main__":
    main()
