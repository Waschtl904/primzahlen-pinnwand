#!/usr/bin/env python3
"""Exploratives Inventar für h=12. Nur archivierte Zahlen, keine Neuzählung.

python -B inventar.py REPO > inventar.csv

P stammt aus den archivierten Blockbeiträgen und wird mit dem jeweiligen
Theorie-JSON gegengeprüft, sofern dort ebenfalls ein Messwert steht. M ist
der Modellwert im JSON, S die bereits veröffentlichte Partnerstandardisierung.
Eine leere Zelle bezeichnet einen in diesen Quellen fehlenden Wert.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import sys

import numpy as np


TAGS = ("1e8", "3e8", "1e9", "3e9")
KERNELS = (9.5, 10.0, 10.5, 11.0)
STANDARD = Path("pruefung/2026-12-23/projektionsrest_quadratfamilien/"
                "kontrollabschnitte/partnerstandardisierung.csv")


def inventory(repo, reference):
    sys.path.insert(0, str(repo.resolve()))
    from versuch5_lesen import Abschnitt, SEITEN

    directory = repo / "ausgabe/versuch5"
    profiles = {tag: json.loads((directory / f"theorie_erkundung_{tag}.json").read_bytes())
                for tag in TAGS}
    sizes = {}
    for profile in profiles.values():
        for band in profile["klassen"]:
            key = (band["von"], band["bis"])
            if sizes.setdefault(key, band["muster"]) != band["muster"]:
                raise ValueError(f"Widersprüchliche Musterzahl für {key}")
    with reference.open(encoding="utf-8-sig", newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if r["seite"] in SEITEN]
        standard = {(r["abschnitt"], r["seite"]): r for r in rows}
    if len(standard) != len(rows) or set(standard) != {(t, s) for t in TAGS for s in SEITEN}:
        raise ValueError("Unvollständige oder doppelte S-Referenz")

    for tag in TAGS:
        name = f"erkundung_{tag}"
        profile = profiles[tag]
        section = Abschnitt(name)
        if section.lo != profile["lo"]:
            raise ValueError(f"Inkonsistente Abschnittsgrenzen für {tag}")
        values = {s: section.seite(12, s) for s in SEITEN}
        bands = {(r["von"], r["bis"]): (i, r["log_y"])
                 for i, r in enumerate(profile["klassen"])}
        with np.load(directory / (name + ".npz"), allow_pickle=False) as data:
            edges = data["kanten"]
        for lower in KERNELS:
            upper = lower + 0.5
            edge_indices = np.flatnonzero(edges == lower)
            if (len(edge_indices) != 1 or edge_indices[0] % 2
                    or edges[edge_indices[0]+2] != upper):
                raise ValueError(f"Halbdekade fehlt in den Messdaten: {name}, {lower}")
            j = int(edge_indices[0] // 2)
            log_y = section.log_x - (lower + upper) / 2
            if not math.isclose(section.log_y[j], log_y, rel_tol=0, abs_tol=1e-12):
                raise ValueError(f"Falscher Klassenindex für {name}, {lower}")
            i, label = bands.get((lower, upper), (None, None))
            if i is not None and abs(label - log_y) >= 0.02:
                raise ValueError("Das JSON-Klassenetikett passt nicht zur Halbdekade")
            for side, result in values.items():
                pair = float(result["b"][j])
                model = standardized = None
                if i is not None:
                    summary = profile["seiten"][f"12_{side}"]
                    model = summary["theorie"][i]
                    np.testing.assert_allclose(pair, summary["b"][i], rtol=0, atol=1e-11)
                if label == -1.60:
                    ref = standard[tag, side]
                    if int(ref["untergrenze"]) != section.lo or int(ref["paare"]) != result["n"]:
                        raise ValueError("Die Referenzpopulation stimmt nicht überein")
                    np.testing.assert_allclose([pair, model], [float(ref["b_paar"]), float(ref["modell"])],
                                               rtol=0, atol=1e-11)
                    standardized = float(ref["b_std"])
                yield [tag, section.lo, 12, side, lower, upper, sizes[lower, upper],
                       log_y, 10**log_y, label, result["n"], pair, model, standardized,
                       pair-model if model is not None else None,
                       standardized-model if standardized is not None else None,
                       "ja" if i is not None else "nein",
                       "vorhanden" if standardized is not None else "fehlt_im_Restklassenpaket"]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", type=Path)
    parser.add_argument("--standardisierung", type=Path, help="Alternativer Pfad zur archivierten S-Tabelle")
    args = parser.parse_args()
    rows = list(inventory(args.repo, args.standardisierung or args.repo / STANDARD))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "L", "h", "seite", "log10_d_von", "log10_d_bis_exklusiv",
                     "muster", "log10_y_mitte", "y_mitte", "log10_y_json", "paare", "P", "M", "S",
                     "P_minus_M", "S_minus_M", "P_auch_im_Theorie_JSON", "S_status"))
    writer.writerows(rows)


if __name__ == "__main__":
    main()
