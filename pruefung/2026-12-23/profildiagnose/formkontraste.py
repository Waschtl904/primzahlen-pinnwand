#!/usr/bin/env python3
"""Explorative lokale Formdiagnose ohne Neuzählung. Benötigt NumPy.

python -B formkontraste.py REPO profile.csv > formkontraste.csv

C vergleicht den Rest der zentralen Klasse mit der Geraden durch die beiden
Nachbarn. Fehlende Stützwerte bleiben leer. Die Jackknife-Diagnosen für P−M
lassen dieselben Blöcke in allen drei Klassen, bei beiden Endpunktseiten
und im Paarzahlnenner weg. M bleibt die Modellvorhersage des ganzen Abschnitts.
"""
import argparse
import csv
import math
from pathlib import Path
import sys

import numpy as np


GAPS = (12, 48)
TAGS = ("1e8", "3e8", "1e9", "3e9", "1e10")
SIDES = ("gross", "klein", "mittel")
BANDS = (-2.1, -1.6, -1.1)
TEST = Path("pruefung/2026-12-23/abstandstest_12_48/ergebnisse/paarbloecke.csv")


def profile_rows(path):
    selected = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            true_x = float(row["log10_y"])
            nominal = round(true_x, 1)
            if nominal not in BANDS or abs(true_x-nominal) >= 0.01:
                continue
            key = int(row["L"]), int(row["h"]), row["seite"], nominal
            if key in selected:
                raise ValueError(f"Doppelte Profilzeile {key}")
            selected[key] = row
    return selected


def new_blocks(source, gap):
    """Globale Blockbeiträge in b-Einheiten, dieselbe Normierung wie im Leser."""
    with source.open(encoding="utf-8-sig", newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if int(r["h"]) == gap]
    sums = np.zeros((2, 3, 40))
    n = np.zeros(40, dtype=np.int64)
    seen = set()
    for r in rows:
        key = SIDES[:2].index(r["seite"]), BANDS.index(float(r["log_y"])), int(r["block"])-1
        i = key[-1]
        if not 0 <= i < len(n) or key in seen or int(r["L"]) != 10**10:
            raise ValueError("Unerwartetes oder doppeltes Feld im Abstandstest")
        count = int(r["paare"])
        if n[i] and count != n[i]:
            raise ValueError("Uneinheitliche Paarpopulation")
        seen.add(key)
        n[i] = count
        sums[key] = float(r["summe_F"])
    if len(seen) != sums.size or np.any(n <= 0):
        raise ValueError("Unvollständige Paarblocktabelle")
    return n, sums * math.sqrt(10**10 * math.sqrt(2)) / n.sum()


def jk(blocks, n, groups):
    raw = blocks.reshape(groups, -1).sum(axis=1)
    sizes = n.reshape(groups, -1).sum(axis=1)
    omitted = (blocks.sum() - raw) / (1 - sizes / n.sum())
    return float(np.linalg.norm(omitted - omitted.mean()) * math.sqrt((groups-1) / groups))


def measure(points, source_field, coefficients):
    values = [None if not r.get(source_field) else float(r[source_field]) for r in points]
    left, middle, right = values
    diff_left = middle-left if middle is not None and left is not None else None
    diff_right = middle-right if middle is not None and right is not None else None
    if None in values:
        return values, diff_left, diff_right, None, "unvollstaendig"
    if middle > max(left, right):
        shape = "lokales_Maximum"
    elif middle < min(left, right):
        shape = "lokales_Minimum"
    elif middle in (left, right):
        shape = "gleich_mit_Nachbar"
    else:
        shape = "zwischen_Nachbarn"
    return values, diff_left, diff_right, float(coefficients @ values), shape


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("profile", type=Path)
    parser.add_argument("--paarbloecke", type=Path, help="Alternativer Pfad zur Block-CSV bei 10^10")
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo.resolve()))
    from versuch5_lesen import Abschnitt

    selected = profile_rows(args.profile)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("L", "h", "seite", "profil", "log10_y_links", "log10_y_mitte", "log10_y_rechts",
                     "rest_links", "rest_mitte", "rest_rechts", "mitte_minus_links", "mitte_minus_rechts",
                     "formkontrast_C", "lage_der_mitte", "JK40_C", "JK10_C"))
    for tag in TAGS:
        section = None if tag == "1e10" else Abschnitt(f"erkundung_{tag}")
        lower = 10**10 if section is None else section.lo
        for h in GAPS:
            if section is None:
                n, blocks = new_blocks(args.paarbloecke or args.repo / TEST, h)
            else:
                columns = [section.klasse(x) for x in BANDS]
                n = section.paare[section.abstaende.index(h)]
                blocks = np.array([section.seite(h, s)["b_block"][:, columns].T for s in SIDES[:2]])
            for side, block_values in zip(SIDES, (*blocks, blocks.mean(axis=0)), strict=True):
                points = [selected[lower, h, side, band] for band in BANDS]
                x = [float(p["log10_y"]) for p in points]
                if not x[0] < x[1] < x[2]:
                    raise ValueError("Reihenfolge der Klassenmitten")
                alpha = (x[1]-x[0]) / (x[2]-x[0])
                coefficients = np.array([-(1-alpha), 1.0, -alpha])
                np.testing.assert_allclose(block_values.sum(axis=1), [float(r["P"]) for r in points],
                                           rtol=0, atol=1e-11)
                for field in ("P_minus_M", "S_minus_M"):
                    values, dl, dr, curvature, shape = measure(points, field, coefficients)
                    diag = (None, None)
                    if field == "P_minus_M" and curvature is not None:
                        weighted = coefficients @ block_values
                        m = coefficients @ [float(r["M"]) for r in points]
                        np.testing.assert_allclose(weighted.sum()-m, curvature, rtol=0, atol=1e-11)
                        diag = (jk(weighted, n, 40), jk(weighted, n, 10))
                    writer.writerow((lower, h, side, field, *x, *values, dl, dr, curvature, shape, *diag))


if __name__ == "__main__":
    main()
