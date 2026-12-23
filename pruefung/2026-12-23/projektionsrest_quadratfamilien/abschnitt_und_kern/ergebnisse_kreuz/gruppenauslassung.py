#!/usr/bin/env python3
"""Explorative Sensitivität: je Abschnitt eine zusammenhängende Gruppe auslassen.

Die Modelle bleiben die des vollständigen Abschnitts. Die Extremwerte sind
deskriptive Löschdiagnosen, keine Intervalle für neue Abschnitte. Wenn zwei
Abschnitte beteiligt sind, werden alle Kombinationen der Auslassungen gebildet.
"""
import argparse
import csv
import itertools
import math
import sys


SECTIONS = ("1e9", "3e9")
SIDES = ("gross", "klein", "mittel")
# Reihenfolge der Felder: Abschnitt A mit Kern A/B, Abschnitt B mit Kern A/B.
EFFECTS = {
    "Kern_B_minus_A_in_A": (-1, 1, 0, 0),
    "Kern_B_minus_A_in_B": (0, 0, -1, 1),
    "Abschnitt_B_minus_A_bei_Kern_A": (-1, 0, 1, 0),
    "Abschnitt_B_minus_A_bei_Kern_B": (0, -1, 0, 1),
    "Kern_B_minus_A_gemittelt": (-0.5, 0.5, -0.5, 0.5),
    "Abschnitt_B_minus_A_gemittelt": (-0.5, -0.5, 0.5, 0.5),
    "Interaktion": (1, -1, -1, 1),
}


def residual(blocks, model, scale, excluded):
    remaining = [row for b, row in enumerate(blocks) if b not in excluded]
    return scale * math.fsum(val for count, val in remaining) / sum(count for count, val in remaining) - model


def assess(fields, side, groups):
    width = 40 // groups
    omissions = [range(i, i + width) for i in range(0, 40, width)]
    matrix = {}
    for section in SECTIONS:
        for kernel in SECTIONS:
            blocks, model, scale = fields[section, kernel, side]
            matrix[section, kernel] = [residual(blocks, model, scale, omitted)
                                       for omitted in [(), *omissions]]
    for name, coeff in EFFECTS.items():
        terms = []
        for i, section in enumerate(SECTIONS):
            c, d = coeff[2*i:2*i+2]
            all_terms = [c*a + d*b for a, b in zip(matrix[section, SECTIONS[0]],
                                                    matrix[section, SECTIONS[1]], strict=True)]
            terms.append(all_terms if c or d else [0.0, 0.0])
        a, b = terms
        variations = [x+y for x, y in itertools.product(a[1:], b[1:])]
        yield (side, groups, width, name, a[0]+b[0], min(variations), max(variations),
               len(variations), sum(v > 0 for v in variations))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bloecke", type=argparse.FileType("r", encoding="utf-8-sig"),
                        help="vierfelder_bloecke.csv")
    args = parser.parse_args()
    grids = {}
    with args.bloecke as stream:
        for row in csv.DictReader(stream):
            key = row["abschnitt"], row["kernreferenz"], row["seite"]
            if key not in itertools.product(SECTIONS, SECTIONS, SIDES):
                raise ValueError(f"Unbekannter Feldschlüssel: {key}")
            block, model, scale = int(row["block"]), float(row["M"]), float(row["wurzel_x"])
            cells, expected_model, expected_scale = grids.setdefault(key, ({}, model, scale))
            if block in cells or (model, scale) != (expected_model, expected_scale):
                raise ValueError(f"Uneinheitlicher oder doppelter Eintrag: {key}, {block}")
            cells[block] = (int(row["paare_block"]), float(row["S_zaehler_block"]))
    fields = {}
    for key in itertools.product(SECTIONS, SECTIONS, SIDES):
        cells, model, scale = grids[key]
        if set(cells) != set(range(1, 41)) or any(n <= 0 for n, value in cells.values()):
            raise ValueError(f"Unvollständiges Raster: {key}")
        fields[key] = [cells[b] for b in range(1, 41)], model, scale
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("seite", "anzahl_gruppen_je_abschnitt", "blockzahl_pro_auslassung",
                     "kontrast", "vollstaendig", "minimum", "maximum",
                     "auslassungskombinationen", "positive_kombinationen"))
    for side in SIDES:
        for groups in (10, 4):
            writer.writerows(assess(fields, side, groups))


if __name__ == "__main__":
    main()
