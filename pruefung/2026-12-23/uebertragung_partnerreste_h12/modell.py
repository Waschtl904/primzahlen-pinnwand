#!/usr/bin/env python3
"""Vorab berechnete Modellwerte des neuen Abschnitts für die sekundären Profile."""
import argparse
import csv
import math
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    repo = parser.parse_args().repo.resolve()
    sys.path.insert(0, str(repo))
    from versuch5_theorie import Klasse

    lower = 31_622_760
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(("log_y_label", "log_y_mitte", "logd_von", "logd_bis", "muster", "seite", "M"))
    for label, start, count in ((-2.10,9.5,55433), (-1.60,9.0,41532), (-1.10,8.5,30717)):
        band = Klasse(start, start + .5, keim=0)
        if band.anzahl != count:
            raise ValueError(f"Unerwartete Musterzahl bei {label}")
        x = math.log10(lower * math.sqrt(2)) - start - .25
        if round(x, 2) != label:
            raise ValueError("Relative Klassenlage")
        for side in ("gross", "klein"):
            w.writerow((label, x, start, start+.5, count, side, band.vorhersage(lower, 12, side)))


if __name__ == "__main__":
    main()
