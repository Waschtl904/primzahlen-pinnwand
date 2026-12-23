#!/usr/bin/env python3
"""Zusatzgröße des Abstandstests: gemeinsamer Profilrest und gemeinsame Blockdiagnose."""
import argparse
import csv
import math
import sys
from pathlib import Path
from auswerten import BANDS, BLOCKS, SIDES, load, profile_pair


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bloecke", type=Path)
    parser.add_argument("vorhersage", type=Path)
    args = parser.parse_args()
    with args.bloecke.open() as stream:
        lower, _, counts, data = load(stream)
    with args.vorhersage.open() as stream:
        models = {}
        for r in csv.DictReader(stream):
            m12, m48 = float(r["M12"]), float(r["M48"])
            if int(r["untergrenze"]) != lower or m12 != m48:
                raise ValueError("Unpassende Vorhersage")
            models[float(r["log_y_klasse"]), r["seite"]] = m12
    scale = math.sqrt(lower * math.sqrt(2))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("log_y", "seite", "mittel_b12_b48", "modell", "gemeinsamer_rest", "JK40", "JK10"))
    for band in BANDS:
        def means(keep):
            pairs = profile_pair(band, keep, scale, counts, data)
            return [sum(t)/2 for t in pairs[:3]]
        full = means(BLOCKS)
        diagnostics = []
        for g in (40, 10):
            width = 40 // g
            deleted = [means([b for b in BLOCKS if not start <= b < start+width])
                       for start in range(1, 41, width)]
            diagnostics.append([math.sqrt((g-1)/g*sum((x-sum(z)/g)**2 for x in z))
                                for z in zip(*deleted)])
        m = [models[band, s] for s in SIDES]
        for i, (side, model) in enumerate(zip((*SIDES, "mittel"), (*m, sum(m)/2), strict=True)):
            writer.writerow((band, side, full[i], model, full[i]-model,
                             diagnostics[0][i], diagnostics[1][i]))


if __name__ == "__main__":
    main()
