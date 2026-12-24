#!/usr/bin/env python3
"""Exportiert und prüft die vier archivierten NPZ-Dateien als lesbare CSV."""
import argparse
import csv
import struct
from pathlib import Path

import numpy as np


FAMILIES = (6, 12, 18)
MULTIPLIERS = (1, 2, 3, 4, 6, 8, 9, 12)
SIDES = ("gross", "klein")
BLOCKS = range(40)
SECTIONS = ("1e8", "3e8", "1e9", "3e9")


def write_checked(path, columns, rows):
    """Liest die CSV erneut. Prüft jede Zelle, binary64-Werte bitgenau."""
    header = columns.split()
    rows = [tuple(x.item() if isinstance(x, np.generic) else x for x in row) for row in rows]
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        if next(reader) != header:
            raise ValueError(f"{path}: Kopfzeile")
        for line, (actual, expected) in enumerate(zip(reader, rows, strict=True), 2):
            if len(expected) != len(header):
                raise ValueError(f"{path}:{line}: Spaltenzahl")
            for value, reference in zip(actual, expected, strict=True):
                if isinstance(reference, float):
                    same = struct.pack(">d", float(value)) == struct.pack(">d", reference)
                else:
                    same = type(reference)(value) == reference
                if not same:
                    raise ValueError(f"{path}:{line}: {value!r} / {reference!r}")


def load(source):
    with np.load(source, allow_pickle=False) as data:
        return {key: data[key] for key in data.files}


def check_schema(data, shapes):
    if data.keys() != shapes.keys():
        raise ValueError(f"Unerwartete Tabellen: {data.keys() ^ shapes.keys()}")
    for key, shape in shapes.items():
        if data[key].shape != shape:
            raise ValueError(f"{key}: {data[key].shape} statt {shape}")


def write_family(out, data, i):
    g = FAMILIES[i]
    common = "familie m h seite block"
    # Modulo 35 nach Seite teilen, damit alle Einzeldateien gut lesbar bleiben.
    for s, side in enumerate(SIDES):
        write_checked(out / f"paar35_g{g}_{side}.csv", common + " rest35 c35 s35", (
            (g, m, data["h"][i, j], side, b + 1, r,
             data["c35"][i, j, s, b, r], data["s35"][i, j, s, b, r])
            for j, m in enumerate(MULTIPLIERS) for b in BLOCKS for r in range(35)))
    write_checked(out / f"paar8_g{g}.csv", common + " rest8 c8 s8 pair8", (
        (g, m, data["h"][i, j], side, b + 1, 2*r + 1, data["c8"][i, j, s, b, r],
         data["s8"][i, j, s, b, r], data["pair8"][i, j, s, b, r])
        for j, m in enumerate(MULTIPLIERS) for s, side in enumerate(SIDES)
        for b in BLOCKS for r in range(4)))
    write_checked(out / f"zeichen_g{g}.csv", common + " anzahl_negativer_zeichen pop", (
        (g, m, data["h"][i, j], side, b + 1, k, data["pop"][i, j, s, b, k])
        for j, m in enumerate(MULTIPLIERS) for s, side in enumerate(SIDES)
        for b in BLOCKS for k in range(22)))
    write_checked(out / f"schnittmengen_g{g}.csv",
                  "vergleich_index familie h_a h_b seite block shared shared_score", (
        (t, g, data["h"][i, j], data["h"][i, k], side, b+1,
         data["shared"][t, s, b], data["shared_score"][t, s, b])
        for t, (fi, j, k) in enumerate(data["compare"]) if fi == i
        for s, side in enumerate(SIDES) for b in BLOCKS))


def export(source, out):
    out.mkdir(parents=True, exist_ok=True)
    d = load(source / "radwerte.npz")
    base = (3, 8, 2, 40)
    check_schema(d, {"h": (3, 8), "compare": (84, 3), "cnt": (3, 8, 40),
                     "s35": base + (35,), "c35": base + (35,), "s8": base + (4,),
                     "c8": base + (4,), "pair8": base + (4,), "pop": base + (22,),
                     "shared": (84, 2, 40), "shared_score": (84, 2, 40),
                     "primecount": (40, 35), "primes35": (3, 2, 40, 35)})
    h = d["h"]
    np.testing.assert_array_equal(h, [[g*m*m for m in MULTIPLIERS] for g in FAMILIES])
    np.testing.assert_array_equal(d["compare"], [(i, j, k) for i in range(3)
                                  for j in range(8) for k in range(j+1, 8)])
    write_checked(out / "abstandsachse.csv", "familie_index m_index familie m h", (
        (i, j, g, m, h[i, j]) for i, g in enumerate(FAMILIES) for j, m in enumerate(MULTIPLIERS)))
    write_checked(out / "vergleichsachse.csv",
                  "vergleich_index familie_index m_a_index m_b_index familie h_a h_b", (
        (t, i, j, k, FAMILIES[i], h[i, j], h[i, k]) for t, (i, j, k) in enumerate(d["compare"])))
    write_checked(out / "einzelprimzahlen35.csv",
                  "block rest35 primecount F6_gross F6_klein F12_gross F12_klein F18_gross F18_klein", (
        (b+1, r, d["primecount"][b, r], *d["primes35"][:, :, b, r].flat)
        for b in BLOCKS for r in range(35)))
    for i in range(3):
        write_family(out, d, i)

    intervals = []
    for tag in SECTIONS:
        columns = "familie m h block cnt"
        filename = f"werte_{tag}.npz"
        if tag == "1e9":
            intervals.append((tag, "radwerte.npz", 10**9))
            write_checked(out / f"paare_{tag}.csv", columns, (
                (g, m, h[i, j], b+1, d["cnt"][i, j, b]) for i, g in enumerate(FAMILIES)
                for j, m in enumerate(MULTIPLIERS) for b in BLOCKS))
        else:
            other = load(source / filename)
            check_schema(other, {"h": (3, 8), "lo": (), "cnt": (3, 8, 40), "vals": base + (2,)})
            np.testing.assert_array_equal(h, other["h"])
            intervals.append((tag, filename, int(other["lo"])))
            write_checked(out / f"paare_{tag}.csv",
                          columns + " gross_m4 gross_pm8 klein_m4 klein_pm8", (
                (g, m, h[i, j], b+1, other["cnt"][i, j, b], *other["vals"][i, j, :, b, :].flat)
                for i, g in enumerate(FAMILIES) for j, m in enumerate(MULTIPLIERS) for b in BLOCKS))
    write_checked(out / "abschnittsachse.csv", "abschnitt quelle untergrenze_L", intervals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("quelle", type=Path, help="Ordner mit den vier NPZ-Dateien")
    parser.add_argument("ziel", type=Path, help="Zielordner für CSV-Dateien")
    args = parser.parse_args()
    export(args.quelle, args.ziel)
    print("Alle exportierten CSV-Zellen sind mit den Ausgangswerten abgeglichen.")
