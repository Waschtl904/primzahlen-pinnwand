#!/usr/bin/env python3
"""Explorative Zerlegung der drei lokalen Kontraste für Abstand 12.

python -B formzerlegung.py REPO FLANKENDATEN > formzerlegung.csv
Die Eingaben und die S-Auswertung entsprechen dreierprofile.py.
"""
import argparse
import csv
import math
from pathlib import Path
import sys

import numpy as np

import dreierprofile as dreier


TERMS = ("P_minus_M", "S_minus_M", "P_minus_S")
CONTRASTS = ("mitte_minus_links", "mitte_minus_rechts", "C")
COEFFICIENTS = np.array([[-1, 1, 0], [0, 1, -1], [-0.5, 1, -0.5]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("flankendaten", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    for path in (repo, repo / dreier.CROSS, repo / dreier.BASE / "kontrollabschnitte"):
        sys.path.insert(0, str(path))
    from versuch5_lesen import Abschnitt

    old_blocks = dreier.read(repo / dreier.CROSS / "vierfelder_bloecke.csv")
    values = (dreier.read(repo / dreier.CROSS / "vierfelder_werte.csv")
              + dreier.read(args.flankendaten / "S_flanke.csv"))
    cells = dreier.read(args.flankendaten / "S_flanke_zellen.csv")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["abschnitt", "untergrenze", "seite", "kontrast", *TERMS,
                     *(f"JK{groups}_{term}" for groups in (40, 10) for term in TERMS)])
    for tag in dreier.SECTIONS:
        lower, scale, n, s_raw, m = dreier.section(repo, tag, old_blocks, cells, values)
        archive = Abschnitt(f"erkundung_{tag}")
        if archive.lo != lower:
            raise ValueError(f"{tag}: Abschnittsgrenzen weichen ab")
        np.testing.assert_array_equal(archive.paare[archive.abstaende.index(12)], n)
        bands = [archive.klasse(label) for label in dreier.BANDS]
        dreier.close(np.diff(archive.log_y[bands]), [0.5, 0.5])
        p_sides = np.stack([archive.seite(12, side)["b_block"][:, bands].T for side in dreier.SIDES[:2]])
        p = np.concatenate((p_sides, p_sides.mean(axis=0, keepdims=True)))
        # Jedes Array enthält additive Beiträge zum Profil des ganzen
        # Abschnitts. Die anteilige Modellzuweisung bewirkt, dass M für
        # jede Auslassung nach Division durch den Restanteil fest bleibt.
        pair_share = n/n.sum()
        s = s_raw * (scale/n.sum())
        model = m[..., None] * pair_share
        terms = np.stack((p-model, s-model, p-s))
        dreier.close(terms[0], terms[1]+terms[2])
        # Komponenten × Endpunktseite × Kontrast × Block
        blocks = np.einsum("qsbk,cb->qsck", terms, COEFFICIENTS)
        dreier.close(blocks[0], blocks[1]+blocks[2])
        point = blocks.sum(axis=-1)
        dreier.close(point[:, :, 2], (point[:, :, 0] + point[:, :, 1]) / 2)
        diagnostics = {}
        for groups in (40, 10):
            omitted = blocks.reshape(3, 3, 3, groups, -1).sum(axis=-1)
            remaining_share = 1 - pair_share.reshape(groups, -1).sum(axis=1)
            leave = (point[..., None] - omitted) / remaining_share
            dreier.close(leave[0], leave[1]+leave[2])
            jk = np.linalg.norm(leave-leave.mean(axis=-1, keepdims=True), axis=-1)
            diagnostics[groups] = jk * math.sqrt((groups-1)/groups)
        for i, side in enumerate(dreier.SIDES):
            for j, contrast in enumerate(CONTRASTS):
                writer.writerow((tag, lower, side, contrast, *point[:, i, j],
                                 *diagnostics[40][:, i, j], *diagnostics[10][:, i, j]))


if __name__ == "__main__":
    main()
