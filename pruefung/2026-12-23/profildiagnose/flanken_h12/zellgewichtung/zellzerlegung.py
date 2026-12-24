#!/usr/bin/env python3
"""Explorative Zerlegung für h=12 im Abschnitt 10⁹ < p ≤ 2·10⁹.

Aufruf: python -B zellzerlegung.py REPO ZIEL
Liest archivierte Zellwerte und ergänzt die 41 kurzen Randstreifen der
größeren Seite für die mittlere Klasse. Benötigt Python 3.10+ und NumPy.
"""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


PR = Path("pruefung/2026-12-23")
BASE = PR / "projektionsrest_quadratfamilien"
CROSS = BASE / "abschnitt_und_kern/ergebnisse_kreuz/S_kreuz_zellen.csv"
SINGLE = BASE / "tabellen/einzelprimzahlen35.csv"
NEW = PR / "profildiagnose/flanken_h12"
THEORY = Path("ausgabe/versuch5/theorie_erkundung_1e9.json")
SIDES = ("gross", "klein")
BANDS = (-2.10, -1.60, -1.10)
CONTRASTS = ("mitte_minus_links", "mitte_minus_rechts", "C")
COMPONENTS = ("basis_alle_minus_M", "maskeneffekt", "blockmix", "restmix",
              "haeufigkeit_nach_maske", "gesamt_S_minus_M")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def write(path, fields, records):
    with path.open("w", encoding="utf-8", newline="") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(records)


def cell_key(row):
    return int(row["block"]), int(row["rest35"])


def grid(records):
    cells = {cell_key(r): r for r in records}
    expected = {(b, a) for b in range(1, 41) for a in range(35)}
    if len(records) != len(expected) or cells.keys() != expected:
        raise ValueError("Unvollständiges oder mehrfach belegtes Zellraster")
    return cells


def endpoints(cells, side, kernel):
    return grid([r for r in cells if r["abschnitt"] == "1e9" and
                 r["seite"] == side and r["kernreferenz"] == kernel])


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=1e-12)


def source_data(repo):
    from kontrollzaehlung import load_kernel
    from partnerstandardisierung import edges
    import pilot_v5 as pilot

    theory = json.loads((repo / THEORY).read_bytes())
    # Die alten F12-Spalten sind auf (links,rechts] gespeichert. Am größeren
    # Endpunkt wird für n und w derselbe Rand von zwölf Zahlen verschoben.
    lower, patterns, tables = load_kernel(repo, "1e9", pilot)
    if lower != 10**9 or patterns != 92358 or theory["lo"] != lower:
        raise ValueError("Unerwarteter Abschnitt oder mittlerer Kern")
    edge_counts, edge_sums = edges(lower, tables[0], pilot)
    count_delta, weight_delta = np.diff(edge_counts, axis=0), np.diff(edge_sums, axis=0)
    middle = grid(read(repo / SINGLE))
    left = read(repo / CROSS)
    right = read(repo / NEW / "S_flanke_zellen.csv")
    model = {}
    for y in BANDS:
        i, = [j for j, r in enumerate(theory["klassen"]) if r["log_y"] == y]
        model[y] = {s: theory["seiten"][f"12_{s}"]["theorie"][i] for s in SIDES}

    rows = []
    for side in SIDES:
        left_side = endpoints(left, side, "3e9")
        right_side = endpoints(right, side, "10.0_10.5")
        for (b, r), center in sorted(middle.items()):
            n = int(center["primecount"])
            w = float(center[f"F12_{side}"])
            if side == "gross":
                n += int(count_delta[b-1, r])
                w += float(weight_delta[b-1, r])
            l, u = left_side[b, r], right_side[b, r]
            k = int(l["paarzahl"])
            if (n != int(l["anzahl_einzel_passend"]) or n != int(u["anzahl_einzel_passend"])
                    or k != int(u["paarzahl"]) or not 0 <= k <= n):
                raise ValueError(f"Widersprüchliche Zellpopulation: {side}/{b}/{r}")
            step = -12 if side == "gross" else 12
            possible = math.gcd(r, 35) == 1 and math.gcd(r + step, 35) == 1
            if (k and not possible) or (n and math.gcd(r, 35) != 1):
                raise ValueError(f"Unerwarteter belegter Rest: {side}/{r}")
            weights = (float(l["gewichtssumme_einzel_passend"]), w,
                       float(u["gewichtssumme_einzel_passend"]))
            if not all(math.isfinite(v) for v in weights) or (not n and any(weights)):
                raise ValueError(f"Ungültige Gewichtssumme: {side}/{b}/{r}")
            rows.append((side, b, r, int(possible), n, k, *weights))
    return lower, rows, model


def side_profile(rows, scale, model):
    # Achsen: Block, Rest, Klasse. Die Häufigkeiten sind in allen drei
    # Klassen gleich. Jede Stufe verwendet denselben Vektor von Zellmitteln.
    possible, n, k, *w = np.asarray([r[3:] for r in rows]).T.reshape(6, 40, 35)
    w = np.stack(w, axis=-1)
    means = np.divide(w, n[..., None], out=np.zeros_like(w), where=n[..., None] > 0)
    n_ok = n * possible
    if np.any(n_ok.sum(axis=1) == 0):
        raise ValueError("Block ohne zulässige Einzelprimzahlen")
    pair_share = k / k.sum()
    block_share = pair_share.sum(axis=1, keepdims=True)
    probability = np.stack([n / n.sum(), n_ok / n_ok.sum(),
                            block_share * n_ok / n_ok.sum(axis=1, keepdims=True), pair_share])
    close(probability.sum(axis=(1, 2)), 1.0)
    profiles = scale * np.einsum("sbr,brj->sj", probability, means)
    residuals = profiles - model
    all_r, mask_r, block_r, pair_r = residuals
    parts = np.array([all_r, mask_r-all_r, block_r-mask_r, pair_r-block_r,
                      pair_r-mask_r, pair_r])
    close(parts[:4].sum(axis=0), pair_r)
    close(parts[2:4].sum(axis=0), parts[4])
    return residuals, parts


def contrasts(values):
    left, right = values[..., 1] - values[..., 0], values[..., 1] - values[..., 2]
    return np.stack([left, right, (left+right)/2], axis=-1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    for path in (repo / BASE / "kontrollabschnitte", repo / "pruefung/2026-11-19/versuch5/counts"):
        sys.path.insert(0, str(path))

    lower, cells, models = source_data(repo)
    scale = math.sqrt(lower * math.sqrt(2))
    archived = [r for r in read(repo / NEW / "dreierprofile.csv") if r["abschnitt"] == "1e9"]
    profiles, decomposition = {}, {}
    for side in SIDES:
        side_cells = [r for r in cells if r[0] == side]
        m = np.array([models[y][side] for y in BANDS])
        profiles[side], decomposition[side] = side_profile(side_cells, scale, m)
    profiles["mittel"] = (profiles["gross"] + profiles["klein"])/2
    decomposition["mittel"] = (decomposition["gross"] + decomposition["klein"])/2
    levels, forms = [], []
    for side in (*SIDES, "mittel"):
        ref, = [r for r in archived if r["seite"] == side]
        close(profiles[side][-1], [float(ref[k]) for k in ("R_links", "R_mitte", "R_rechts")])
        form = contrasts(decomposition[side])
        for i, y in enumerate(BANDS):
            m = models[y][side] if side in SIDES else np.mean(list(models[y].values()))
            rest = profiles[side][:, i]
            levels.append((side, y, m, *(rest + m), *rest))
        for i, name in enumerate(CONTRASTS):
            forms.append((side, name, *form[:, i]))
    args.ziel.mkdir(exist_ok=True, parents=True)
    write(args.ziel/"zellen.csv", ("seite", "block", "rest35", "partner_zulaessig",
          "n_einzel", "k_paare", "w_links", "w_mitte", "w_rechts"), cells)
    write(args.ziel/"profile.csv", ("seite", "klasse_y", "M", "alle", "maske",
          "paarblockmix", "S", "alle_minus_M", "maske_minus_M",
          "paarblockmix_minus_M", "S_minus_M"), levels)
    write(args.ziel/"kontraste.csv", ("seite", "kontrast", *COMPONENTS), forms)


if __name__ == "__main__":
    main()
