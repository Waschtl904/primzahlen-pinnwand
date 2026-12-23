#!/usr/bin/env python3
"""Explorativer Vergleich zweier Musterkerne bei h=12 aus archivierten Paarblöcken.

python -B blockkontrast.py /pfad/zum/checkout > blockkontrast.csv

P ist die Paarmessung, M die zugehörige Modellvorhersage. Die Diagnose
beschreibt die räumliche Blockstreuung. Sie ist kein Konfidenzintervall.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np


TAGS = ("1e8", "3e8", "1e9", "3e9")
SIDES = ("gross", "klein")


def paired_profile(data, edges, sides, profile, index):
    band = profile["klassen"][index]
    matches = np.flatnonzero((edges[:-1:2] == band["von"]) & (edges[2::2] == band["bis"]))
    (column,) = matches
    if data.klasse(band["log_y"]) != column:
        raise ValueError("JSON-Klasse und NPZ-Führergrenzen stimmen nicht überein")
    contributions = []
    predictions = []
    for label, side in zip(SIDES, sides):
        stored = profile["seiten"][f"12_{label}"]
        blocks = side["b_block"][:, column]
        np.testing.assert_allclose(blocks.sum(), stored["b"][index], atol=1e-12, rtol=0)
        contributions.append(blocks)
        predictions.append(stored["theorie"][index])
    return np.mean(contributions, axis=0), np.mean(predictions)


def diagnose(blocks, model, pair_fraction):
    measurement = blocks.sum()
    centered = blocks - measurement * pair_fraction
    return measurement - model, math.sqrt(len(blocks) / (len(blocks)-1)) * np.linalg.norm(centered)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="Checkout des Branches versuch-5-folgeprobe")
    repo = parser.parse_args().repo.resolve()
    sys.path.insert(0, str(repo))
    from versuch5_lesen import Abschnitt

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "untergrenze", "log_y_fest", "muster_fest", "muster_relativ",
                     "P_minus_M_fest", "blockdiagnose_fest", "P_minus_M_relativ",
                     "blockdiagnose_relativ", "fest_minus_relativ", "blockdiagnose_kontrast"))
    archive = repo / "ausgabe" / "versuch5"
    for tag in TAGS:
        name = f"erkundung_{tag}"
        data = Abschnitt(name)
        with np.load(archive / f"{name}.npz") as pack:
            edges = pack["kanten"]
        profile = json.loads((archive / f"theorie_{name}.json").read_bytes())
        bands = profile["klassen"]
        (fixed,) = [i for i, b in enumerate(bands) if (b["von"], b["bis"]) == (10.5, 11)]
        (relative,) = [i for i, b in enumerate(bands) if b["log_y"] == -1.6]
        if bands[fixed]["muster"] != 92358 or data.lo != profile["lo"]:
            raise ValueError(f"{tag}: Kern oder Abschnitt unerwartet")
        sides = [data.seite(12, label) for label in SIDES]
        shares = sides[0]["anteil_block"]
        np.testing.assert_array_equal(shares, sides[1]["anteil_block"])
        if len(shares) != 40:
            raise ValueError(f"{tag}: erwartet werden 40 Blöcke")
        fixed_b, fixed_m = paired_profile(data, edges, sides, profile, fixed)
        relative_b, relative_m = paired_profile(data, edges, sides, profile, relative)
        # Derselbe Paaranteil gilt für beide Kerne und beide Seiten.
        contrast = diagnose(fixed_b-relative_b, fixed_m-relative_m, shares)
        writer.writerow((tag, data.lo, bands[fixed]["log_y"], bands[fixed]["muster"],
                         bands[relative]["muster"], *diagnose(fixed_b, fixed_m, shares),
                         *diagnose(relative_b, relative_m, shares), *contrast))


if __name__ == "__main__":
    main()
