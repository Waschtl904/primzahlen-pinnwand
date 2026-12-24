#!/usr/bin/env python3
"""Vergleicht C++-Kontrollzählung und sämtliche Zeilen der Profilmessung.

python -B paarzahlen_vergleichen.py paarzahlen.csv paarbloecke.csv
"""
import csv
import sys
from pathlib import Path


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def check(control, profiles):
    expected = {(b, h) for b in range(1, 41) for h in (12, 48)}
    counts = {}
    for row in rows(control):
        key = b, h = int(row["block"]), int(row["h"])
        if key in counts or key not in expected:
            raise ValueError(f"Unerwarteter Kontrollschlüssel {key}")
        left, right = (10**10 + j * 250_000_000 for j in (b-1, b))
        if (int(row["block_von_exklusiv"]), int(row["block_bis_inklusiv"])) != (left, right):
            raise ValueError(f"Falsche Kontrollgrenzen für Block {b}")
        counts[key] = int(row["paare"])
    if set(counts) != expected:
        raise ValueError("Kontrolltabelle unvollständig")

    profile_keys = set()
    for row in rows(profiles):
        b, h, side, band = int(row["block"]), int(row["h"]), row["seite"], float(row["log_y"])
        key = b, h, side, band
        if key in profile_keys:
            raise ValueError(f"Doppelte Profilzeile {key}")
        profile_keys.add(key)
        if (int(row["paare"]) != counts[b,h] or int(row["L"]) != 10**10
                or int(row["block_von_exklusiv"]) != 10**10 + (b-1) * 250_000_000
                or int(row["block_bis_inklusiv"]) != 10**10 + b * 250_000_000):
            raise ValueError(f"Abweichung in der Profilzeile {key}")
    expected_profiles = {(b, h, s, y) for b, h in expected for s in ("gross", "klein")
                         for y in (-1.1, -1.6, -2.1)}
    if profile_keys != expected_profiles:
        raise ValueError("Unvollständiges oder unerwartetes Profilraster")
    print(f"{len(counts)} Paarzahlen und Blockgrenzen stimmen für alle {len(profile_keys)} Profilzeilen überein.")
    for h in (12, 48):
        print(f"h={h}: {sum(v for (b, gap), v in counts.items() if gap == h)} Paare.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Aufruf: python -B paarzahlen_vergleichen.py paarzahlen.csv paarbloecke.csv")
    check(Path(sys.argv[1]), Path(sys.argv[2]))
