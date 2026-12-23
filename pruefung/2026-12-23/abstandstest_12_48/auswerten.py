#!/usr/bin/env python3
"""Gepaarter Profilvergleich h=48 minus h=12 aus 40 gleich breiten Blöcken.

python -B auswerten.py paarbloecke.csv > kontraste.csv

Primär sind die beiden Einzelseiten bei log_y = -1.60. Einheiten sind
normierte b-Profile. Entscheidungsbänder sind deskriptive Blockdiagnosen.
"""
import argparse
import csv
import itertools
import math
import sys


GAPS = (12, 48)
SIDES = ("gross", "klein")
BANDS = (-1.6, -1.1, -2.1)
BLOCKS = range(1, 41)
TOLERANCE = 0.05


def load(stream):
    data, kernels, counts = {}, {}, {}
    lower = None
    for row in csv.DictReader(stream):
        bound = int(row["L"])
        if lower is None:
            lower = bound
        if bound != lower or lower <= 0 or lower % 40:
            raise ValueError("Uneinheitlicher Abschnitt oder unpassende Blockgröße")
        band, h, side, block = float(row["log_y"]), int(row["h"]), row["seite"], int(row["block"])
        key = band, h, side, block
        if band not in BANDS or h not in GAPS or side not in SIDES or block not in BLOCKS or key in data:
            raise ValueError(f"Unzulässiger oder doppelter Index {key}")
        left, right = int(row["block_von_exklusiv"]), int(row["block_bis_inklusiv"])
        width = lower // 40
        if (left, right) != (lower + (block-1)*width, lower + block*width):
            raise ValueError(f"Falsche Blockgrenzen für Block {block}")
        low, high, size = float(row["logd_von"]), float(row["logd_bis_exklusiv"]), int(row["muster"])
        actual = math.log10(lower * math.sqrt(2)) - (low+high)/2
        if high-low != 0.5 or size <= 0 or not math.isclose(actual, band, rel_tol=0, abs_tol=0.01):
            raise ValueError(f"Führerklasse passt nicht zum Klassenetikett {band}")
        if kernels.setdefault(band, (low, high, size)) != (low, high, size):
            raise ValueError(f"Uneinheitliche Musterklasse {band}")
        n, value = int(row["paare"]), float(row["summe_F"])
        if n < 0 or not math.isfinite(value) or (n == 0 and value != 0):
            raise ValueError(f"Ungültige Paarzahl oder Gewichtssumme bei {key}")
        if counts.setdefault((h, block), n) != n:
            raise ValueError(f"Uneinheitliche Paarpopulation bei h={h}, Block {block}")
        data[key] = value
    if set(data) != set(itertools.product(BANDS, GAPS, SIDES, BLOCKS)):
        raise ValueError("Das vollständige Raster umfasst 480 Beobachtungen.")
    return lower, kernels, counts, data


def profile_pair(band, keep, scale, counts, data):
    profiles = []
    for h in GAPS:
        n = sum(counts[h, block] for block in keep)
        if n <= 0:
            raise ValueError("Leere verbleibende Paarpopulation")
        big, small = [scale * math.fsum(data[band, h, side, block] for block in keep) / n
                      for side in SIDES]
        profiles.append((big, small, (big+small)/2, big-small))
    return tuple(zip(*profiles, strict=True))


def jackknife(band, scale, counts, data, groups):
    values = []
    width = 40 // groups
    for start in range(1, 41, width):
        keep = [b for b in BLOCKS if not start <= b < start+width]
        values.append([b-a for a, b in profile_pair(band, keep, scale, counts, data)])
    result = []
    for omissions in zip(*values, strict=True):
        mean = math.fsum(omissions) / groups
        result.append(math.sqrt((groups-1) / groups * math.fsum((v-mean)**2 for v in omissions)))
    return result


def classify(low, high):
    if low > -TOLERANCE and high < TOLERANCE:
        return "hinreichend_nahe"
    if low > TOLERANCE or high < -TOLERANCE:
        return "relevante_Trennung"
    return "unentschieden"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bloecke", type=argparse.FileType("r", encoding="utf-8-sig"))
    args = parser.parse_args()
    with args.bloecke as stream:
        lower, kernels, counts, data = load(stream)
    scale = math.sqrt(lower * math.sqrt(2))
    rows = []
    for band in BANDS:
        full = profile_pair(band, BLOCKS, scale, counts, data)
        jk40 = jackknife(band, scale, counts, data, 40)
        jk10 = jackknife(band, scale, counts, data, 10)
        for i, side in enumerate((*SIDES, "mittel", "gross_minus_klein")):
            a, b = full[i]
            delta = b-a
            width = 2*max(jk40[i], jk10[i])
            low, high = delta-width, delta+width
            primary = band == -1.6 and side in SIDES
            local = classify(low, high) if primary else ""
            rows.append([lower, band, *kernels[band], side, a, b, delta, jk40[i], jk10[i],
                         low, high, int(primary), local])
    decisions = [r[-1] for r in rows if r[-2]]
    if "relevante_Trennung" in decisions:
        verdict = "relevante_Trennung"
    elif decisions == ["hinreichend_nahe", "hinreichend_nahe"]:
        verdict = "hinreichend_nahe"
    else:
        verdict = "unentschieden"
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("L", "log_y", "logd_von", "logd_bis_exklusiv", "muster", "kennzahl",
                     "b12", "b48", "delta_48_minus_12", "JK40", "JK10", "diagnose_unten",
                     "diagnose_oben", "primaer", "einzelurteil", "gesamturteil_primaer"))
    for row in rows:
        writer.writerow([*row, verdict if row[-2] else ""])


if __name__ == "__main__":
    main()
