#!/usr/bin/env python3
"""Explorative Nachrechnung für log10(y) = −1,60. Benötigt Python 3 und NumPy.

python Pinnwand-Projektionsrest.py
python Pinnwand-Projektionsrest.py /pfad/zum/entpackten/paket
python Pinnwand-Projektionsrest.py Pinnwand-Quadratfamilien-Pruefpaket.zip

Liest die vorhandenen Daten aus dem Ordner quadratfamilien neben dem Skript
oder aus dem angegebenen Ordner bzw. ZIP-Archiv. Der Kern hat
92.358 Muster. Der gesonderte Testentwurf mit 6.222 Mustern ist eine andere
Fragestellung. Die Blockdiagnosen beschreiben die Variation innerhalb eines
Abschnitts. Sie sind keine kalibrierten Konfidenzintervalle.
"""
import argparse
import csv
import hashlib
import io
import math
from pathlib import Path
import zipfile

import numpy as np


UNITS = [a for a in range(35) if math.gcd(a, 35) == 1]
SQUARES = sorted({a * a % 35 for a in UNITS})
SIDES = ("gross", "klein")


def masks15(shift):
    """Ganzzahlige Tabellen 15W und 15Q. Q mittelt W in jeder Zeichenzelle."""
    w = np.array([24 * int(math.gcd(a - shift, 35) == 1) for a in UNITS])
    cells = [(pow(a, 2, 5), pow(a, 3, 7)) for a in UNITS]
    q = np.empty_like(w)
    for cell in set(cells):
        indices = [i for i, label in enumerate(cells) if label == cell]
        mean, remainder = divmod(int(w[indices].sum()), len(indices))
        assert remainder == 0
        q[indices] = mean
    return w, q


def project(f, new_gaps):
    counts = f["primecount"].sum(axis=1)
    prime_scores = f["primes35"][..., UNITS]
    scale = (2 * 10**18) ** 0.25
    unit = counts.sum() / scale
    print(f"Einzelprimzahlen: {counts.sum()} | Blöcke: {len(counts)}")

    def report(label, raw):
        # Bei jedem Auslassen eines Blocks denselben Block aus allen Seiten
        # und aus der Zahl der Einzelprimzahlen entfernen.
        omit = (raw.sum() - raw) * scale / (counts.sum() - counts)
        se = math.sqrt((len(omit) - 1) / len(omit)) * np.linalg.norm(omit - omit.mean())
        print(f"{label}: {raw.sum()/unit:+.9f}  Block-Jackknife {se:.9f}")

    all_blocks, new_blocks, h12_blocks = [], [], []
    for i, gaps in enumerate(f["h"]):
        family = int(gaps[0])
        for side, sign in enumerate((1, -1)):
            scores = prime_scores[i, side]
            residuals = []
            for gap in gaps:
                w, q = masks15(sign * int(gap))
                r = w - q
                residuals.append(r)
                raw = scores @ r / 15
                all_blocks.append(raw)
                if int(gap) in new_gaps:
                    new_blocks.append(raw)
                if gap == 12:
                    h12_blocks.append(raw)
                    print(f"h=12 {SIDES[side]}: W={scores.sum(0) @ w/(15*unit):.9f}"
                          f"  Q={scores.sum(0) @ q/(15*unit):.9f}")
                    report("  W minus Q", raw)
                    print("  Viertel (additive Beiträge):",
                          " ".join(f"{z:+.8f}" for z in raw.reshape(4, 10).sum(1)/unit))
            # Punktweise Identität mit ganzzahligen Masken, unabhängig von F.
            classes = {}
            for gap, r in zip(gaps, residuals):
                u = int(gap) // family % 35
                if u in classes:
                    np.testing.assert_array_equal(classes[u], r)
                classes[u] = r
            assert sorted(classes) == SQUARES
            np.testing.assert_array_equal(sum(classes.values()), np.zeros(len(UNITS), int))
            np.testing.assert_array_equal(sum(residuals), classes[1] + classes[4])
    report("h=12, Mittel beider Seiten", np.mean(h12_blocks, axis=0))
    report("Alle 24 Abstände, beide Seiten", np.mean(all_blocks, axis=0))
    report("Zusätzliche 16 Abstände, beide Seiten", np.mean(new_blocks, axis=0))


def check_counts(source, f):
    expected = {(i, side, j, j): int(f["cnt"][i, j].sum())
                for i, j in np.ndindex(f["h"].shape) for side in range(2)}
    for comp, (i, j, k) in enumerate(f["compare"]):
        for side in range(2):
            expected[i, side, j, k] = int(f["shared"][comp, side].sum())
    rows = csv.reader((source / "kontrolle.csv").read_bytes().decode("utf-8-sig").splitlines())
    next(rows)
    for row in rows:
        i, side, j, k, value = map(int, row)
        assert expected.pop((i, side, j, k)) == value
    assert not expected
    print("168 Schnittmengen und 48 Seiten-Paarzahlen mit C++-Tabelle abgeglichen.")


def pairs(source, f, models):
    """Paarrest und gemeinsame 40-Block-Diagnose gemäß auswertung.py."""
    for tag in ("1e8", "3e8", "1e9", "3e9"):
        if tag == "1e9":
            h, counts, scores = f["h"], f["cnt"], f["s35"].sum(axis=-1)
        else:
            with np.load(io.BytesIO((source / f"werte_{tag}.npz").read_bytes())) as other:
                h, counts, scores = other["h"], other["cnt"], other["vals"].sum(axis=-1)
        residuals, centered = [], []
        for i, j in np.ndindex(h.shape):
            for s, side in enumerate(SIDES):
                row = models[tag, int(h[i, j]), side]
                count = counts[i, j]
                scale = math.sqrt(int(row["Untergrenze"]) * math.sqrt(2))
                blocks = scores[i, j, s] * scale / count.sum()
                residual = blocks.sum() - float(row["Modell"].replace(",", "."))
                if tag == "1e9" and h[i, j] == 12:
                    print(f"h=12 {side}: Paarrest {residual:+.9f}")
                if row["im_PR_Ziel"] == "ja":
                    continue
                residuals.append(residual)
                centered.append(blocks - blocks.sum() * count / count.sum())
        assert len(residuals) == 32
        joint = np.mean(centered, axis=0)
        print(f"{tag}: {np.mean(residuals):+.9f}  Blockdiagnose"
              f" {math.sqrt(40/39)*np.linalg.norm(joint):.9f}"
              f"  positiv {np.count_nonzero(np.array(residuals)>0)}/32")


def run(source):
    manifest = (source / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    for line in manifest:
        digest, name = line.split(maxsplit=1)
        if Path(name).name != name or name in (".", ".."):
            raise ValueError(f"Unerwarteter Dateiname im Manifest: {name}")
        if hashlib.sha256((source / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Abweichende Prüfsumme: {name}")
    print(f"{len(manifest)} Archiv-Prüfsummen bestätigt.")
    rows = csv.DictReader((source / "Abstaende.csv").read_text(encoding="utf-8-sig").splitlines(),
                          delimiter=";")
    models = {(r["Abschnitt"], int(r["h"]), r["Seite"]): r for r in rows}
    new_gaps = {h for (tag, h, side), r in models.items()
                if tag == "1e9" and r["im_PR_Ziel"] == "nein"}
    assert len(new_gaps) == 16
    with np.load(io.BytesIO((source / "radwerte.npz").read_bytes())) as f:
        check_counts(source, f)
        project(f, new_gaps)
        pairs(source, f, models)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("quelle", type=Path, nargs="?", default=Path(__file__).resolve().with_name("quadratfamilien"),
                        help="Entpackter Datenordner oder ZIP-Datei (Standard: quadratfamilien neben dem Skript)")
    source = parser.parse_args().quelle
    if source.is_dir():
        run(source)
    else:
        with zipfile.ZipFile(source) as archive:
            run(zipfile.Path(archive))


if __name__ == "__main__":
    main()
