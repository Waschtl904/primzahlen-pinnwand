#!/usr/bin/env python3
"""Explorativer Vergleich der beiden Seiten bei h=12 und log10(y)=-1,60.

python auswerten.py <Kontrollordner> <Ordner projektionsrest_quadratfamilien>

Liest ausschließlich CSV-Dateien und schreibt das Ergebnis nach stdout.
Alle Angaben in Profil-Einheiten verwenden die globale Normierung des
betreffenden Abschnitts. In jedem Auslassungsschritt entfallen auf beiden
Seiten derselbe Block und die zugehörigen Primzahl- bzw. Paarhäufigkeiten.
"""
import argparse
import csv
import math
import sys
from pathlib import Path

import numpy as np


SIDES = ("gross", "klein")
TAGS = ("1e8", "3e8", "1e9", "3e9")
UNITS = [a for a in range(35) if math.gcd(a, 35) == 1]


def rows(path, delimiter=","):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream, delimiter=delimiter)


def indexed(records, keys, shape, fields, integer=False):
    """Liest das vollständige Raster, verwirft doppelte und fehlende Indizes."""
    data = np.zeros((*shape, len(fields)), dtype=np.int64 if integer else float)
    seen = np.zeros(shape, dtype=bool)
    for row in records:
        index = tuple(int(row[key]) - int(key == "block") for key in keys)
        if any(i < 0 or i >= n for i, n in zip(index, shape)) or seen[index]:
            raise ValueError(f"Unerwarteter oder doppelter Index {index}")
        data[index] = [row[field] for field in fields]
        seen[index] = True
    if not seen.all() or not np.isfinite(data).all():
        raise ValueError("Unvollständiges Raster oder nichtendlicher Messwert")
    return data


def masks():
    """W und Q auf Einheiten. Q ist das Mittel von W je Legendre-Zeichenzelle."""
    cells = [(pow(a, 2, 5), pow(a, 3, 7)) for a in UNITS]
    allowed = np.array([[math.gcd(a - shift, 35) == 1 for a in UNITS]
                        for shift in (12, -12)])
    w = allowed * (8 / 5)
    q = np.empty_like(w)
    for cell in set(cells):
        indices = [i for i, name in enumerate(cells) if name == cell]
        q[:, indices] = w[:, indices].mean(axis=1, keepdims=True)
    return w, q


def archive_pairs(table_dir, tag):
    def h12(path):
        return (r for r in rows(path) if int(r["h"]) == 12)

    block_path = table_dir / f"paare_{tag}.csv"
    n = indexed(h12(block_path), ["block"], (40,), ["cnt"], integer=True)[:, 0]
    if tag == "1e9":
        weights = []
        for side in SIDES:
            path = table_dir / f"paar35_g12_{side}.csv"
            cells = indexed(h12(path), ["block", "rest35"], (40, 35), ["s35"])
            weights.append(cells[:, :, 0].sum(axis=1))
        return n, np.array(weights)
    fields = [f"{side}_{term}" for side in SIDES for term in ("m4", "pm8")]
    terms = indexed(h12(block_path), ["block"], (40,), fields)
    return n, terms.reshape(40, 2, 2).sum(axis=2).T


def jackknife(raw, counts, scale):
    leave = (raw.sum() - raw) * scale / (counts.sum() - counts)
    return math.sqrt(39/40) * np.linalg.norm(leave - leave.mean())


def compare(tag, controls, package):
    table_dir = package / "tabellen"
    models = [r for r in rows(package / "quadratfamilien" / "Abstaende.csv", ";")
              if r["Abschnitt"] == tag and r["h"] == "12"]
    if len(models) != 2 or {r["Seite"] for r in models} != set(SIDES):
        raise ValueError(f"Fehlender oder doppelter Modellwert in {tag}")
    lower = int(models[0]["Untergrenze"])
    if int(models[1]["Untergrenze"]) != lower:
        raise ValueError(f"Abweichende Abschnittsgrenzen in {tag}")
    by_side = {r["Seite"]: r for r in models}
    pred = np.array([float(by_side[s]["Modell"].replace(",", ".")) for s in SIDES])
    scale = math.sqrt(lower * math.sqrt(2))
    path = (table_dir / "einzelprimzahlen35.csv" if tag == "1e9"
            else controls / f"werte_h12_{tag}.csv")
    records = list(rows(path))
    def grid(*fields, integer=False):
        return indexed(records, ["block", "rest35"], (40, 35), fields, integer)
    single_n = grid("primecount", integer=True)[:, :, 0]
    single_f = grid("F12_gross", "F12_klein").transpose(2, 0, 1)
    if (single_n < 0).any() or np.any(single_f[:, single_n == 0] != 0):
        raise ValueError(f"Ungültige Einzelprimzahlzelle in {tag}")
    if single_n.sum() != single_n[:, UNITS].sum():
        raise ValueError(f"Unerwartete Primzahlen außerhalb der Einheiten in {tag}")
    n = single_n.sum(axis=1)
    pair_n, pair_f = archive_pairs(table_dir, tag)
    if (n <= 0).any() or (pair_n <= 0).any():
        raise ValueError(f"Leerer Block in {tag}")
    if tag != "1e9":
        for side, name in enumerate(SIDES):
            pn = grid(f"paarzahl_{name}", integer=True).sum(axis=1)[:, 0]
            pf = grid(f"paargewicht_{name}").sum(axis=1)[:, 0]
            np.testing.assert_array_equal(pn, pair_n)
            # Rundungsunterschiede zwischen Zellsummen und Summen je Charakterterm.
            np.testing.assert_allclose(pf, pair_f[side], atol=2e-9, rtol=0)
    w, q = masks()
    sums = single_f[:, :, UNITS]
    wf = np.einsum("sba,sa->sb", sums, w)
    qf = np.einsum("sba,sa->sb", sums, q)
    rf = np.einsum("sba,sa->sb", sums, w-q)
    for label, selection in (("gross", [0]), ("klein", [1]), ("mittel", [0, 1])):
        # Beide Endpunkte desselben h haben dieselbe Anzahl Paare in jedem Block.
        rp = rf[selection].mean(axis=0)
        pp = pair_f[selection].mean(axis=0)
        b = pp.sum() * scale / pair_n.sum()
        model = pred[selection].mean()
        centered = (pp * scale - b * pair_n) / pair_n.sum()
        bw = wf[selection].mean(axis=0).sum() * scale / n.sum()
        bq = qf[selection].mean(axis=0).sum() * scale / n.sum()
        delta = rp.sum() * scale / n.sum()
        pair_diag = math.sqrt(40/39) * np.linalg.norm(centered)
        if label in SIDES:
            row = by_side[label]
            np.testing.assert_array_equal(pair_n.sum(), int(row["Paare"]))
            np.testing.assert_allclose([b, b-model, pair_diag],
                                       [float(row[k].replace(",", "."))
                                        for k in ("b", "Rest", "Blockfehler")],
                                       atol=2e-11, rtol=0)
        np.testing.assert_allclose(delta, bw-bq, atol=1e-13, rtol=0)
        yield [tag, lower, label, n.sum(), pair_n.sum(), bw, bq, delta,
               jackknife(rp, n, scale), b, model, b-model, pair_diag,
               jackknife(pp, pair_n, scale)]


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("kontrollen", type=Path)
    parser.add_argument("paket", type=Path)
    parser.add_argument("--abschnitt", choices=TAGS)
    args = parser.parse_args()
    tags = (args.abschnitt,) if args.abschnitt else TAGS
    result = [row for tag in tags for row in compare(tag, args.kontrollen, args.paket)]
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "untergrenze", "seite", "einzelprimzahlen", "paare",
                     "einzel_W", "einzel_Q", "einzel_W_minus_Q", "einzel_rest_jackknife",
                     "paar_messung", "paar_modell", "paarrest", "paar_blockdiagnose",
                     "paar_jackknife"))
    writer.writerows(result)


if __name__ == "__main__":
    main()
