#!/usr/bin/env python3
"""Abstandsvorhersagen vor der Messung. Benötigt den Checkout und NumPy."""
import argparse
import csv
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo.resolve()))
    from versuch5_theorie import Klasse

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("untergrenze", "log_y_klasse", "logd_von", "logd_bis", "muster",
                     "seite", "M12", "M48", "vorhergesagtes_48_minus_12"))
    for lower, label in ((11, -1.10), (11.5, -1.60), (12, -2.10)):
        band = Klasse(lower, lower + 0.5, keim=0)
        for side in ("gross", "klein"):
            a, b = [band.vorhersage(10**10, h, side) for h in (12, 48)]
            if a != b:
                raise ValueError(f"Unerwartete Modelldifferenz in {lower=} {side=}")
            writer.writerow((10**10, label, lower, lower + 0.5, band.anzahl, side, a, b, b-a))


if __name__ == "__main__":
    main()
