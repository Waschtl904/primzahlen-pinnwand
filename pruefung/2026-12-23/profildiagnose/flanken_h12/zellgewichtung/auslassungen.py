#!/usr/bin/env python3
"""Gekoppelte räumliche Sensitivität der Zellgewichtung bei Abstand 12.

python -B auslassungen.py REPO ZELLEN_CSV ZIELORDNER
Benötigt Python 3.10+ und NumPy. In allen Klassen entfallen dieselben
Blöcke beider Seiten. Sämtliche Häufigkeitsverteilungen werden aus den
verbleibenden Zellen neu normiert. Das Modell gilt für das ganze Intervall.
"""
import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np


SIDES = ("gross", "klein", "mittel")
CONTRASTS = ("mitte_minus_links", "mitte_minus_rechts", "C")
METHODS = ("alle", "maske", "blockmix", "paare")
COMPONENTS = ("basis_alle_minus_M", "maskeneffekt", "blockmix", "restmix",
              "haeufigkeit_nach_maske", "gesamt_S_minus_M",
              "gesamt_gewichtungswechsel", "rest_nach_maske_minus_M")


def load_cells(path):
    """Je Endpunkt die Blockdaten in der Reihenfolge links, Mitte, rechts."""
    n = np.zeros((2, 40, 35), dtype=int)
    k = np.zeros_like(n)
    w = np.zeros(n.shape + (3,))
    allowed = np.zeros_like(n, dtype=bool)
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for r in csv.DictReader(stream):
            i = SIDES[:2].index(r["seite"])
            b, rem = int(r["block"])-1, int(r["rest35"])
            key = i, b, rem
            if not (0 <= b < 40 and 0 <= rem < 35) or key in seen:
                raise ValueError(f"Unzulässige oder doppelte Koordinate {key}")
            seen.add(key)
            n[key], k[key] = int(r["n_einzel"]), int(r["k_paare"])
            w[key] = [float(r["w_" + band]) for band in ("links", "mitte", "rechts")]
            shift = -12 if i == 0 else 12
            allowed[key] = math.gcd(rem, 35) == 1 and math.gcd(rem + shift, 35) == 1
            if n[key] and int(r["partner_zulaessig"]) != int(allowed[key]):
                raise ValueError(f"Restmasken widersprechen einander bei {key}")
    if len(seen) != n.size or np.any(n < k) or np.any(k < 0):
        raise ValueError("Unvollständige oder unzulässige Zellhäufigkeiten")
    if not np.all(np.isfinite(w)) or np.any(w[n == 0] != 0) or np.any(k[~allowed]):
        raise ValueError("Unzulässige Zellgewichte oder beobachtete Paare außerhalb der Maske")
    np.testing.assert_array_equal(k[0].sum(axis=1), k[1].sum(axis=1))
    return n, k, w, allowed


def load_model(repo):
    with (repo/"ausgabe/versuch5/theorie_erkundung_1e9.json").open() as stream:
        profile = json.load(stream)
    lower = profile["lo"]
    if lower != 10**9:
        raise ValueError("Modell aus anderem Abschnitt")
    indices = []
    for band in (-2.1, -1.6, -1.1):
        index, = [j for j, r in enumerate(profile["klassen"]) if r["log_y"] == band]
        indices.append(index)
    model = np.array([[profile["seiten"]["12_" + s]["theorie"][j] for j in indices]
                      for s in SIDES[:2]])
    return math.sqrt(lower * math.sqrt(2)), model


def block_sums(n, k, w, allowed):
    n_all = n.sum(axis=2)
    n_ok = (n*allowed).sum(axis=2)
    nk = k.sum(axis=2)
    sum_all = w.sum(axis=2)
    sum_ok = (w*allowed[..., None]).sum(axis=2)
    cell_mean = np.divide(w, n[..., None], out=np.zeros_like(w), where=n[..., None]>0)
    sum_pairs = (cell_mean*k[..., None]).sum(axis=2)
    if np.any(n_ok <= 0):
        raise ValueError("Block ohne zulässige Vergleichspopulation")
    sum_mix = sum_ok * (nk/n_ok)[..., None]
    return np.array([sum_all, sum_ok, sum_mix, sum_pairs]), np.array([n_all, n_ok, nk, nk])


def balance(sums, counts, keep, scale, model):
    denom = counts[:, :, keep].sum(axis=2)
    profiles = scale * sums[:, :, keep].sum(axis=2) / denom[..., None] - model[None, ...]
    # Mittel gleich gewichteter Seiten erst nach ihrer jeweils eigenen Normierung.
    profiles = np.concatenate((profiles, profiles.mean(axis=1, keepdims=True)), axis=1)
    left = profiles[..., 1] - profiles[..., 0]
    right = profiles[..., 1] - profiles[..., 2]
    form = np.stack((left, right, (left+right)/2), axis=-1)
    a, ok, mix, obs = form
    terms = np.stack((a, ok-a, mix-ok, obs-mix, obs-ok, obs, obs-a, ok))
    np.testing.assert_allclose(terms[:4].sum(axis=0), obs, rtol=0, atol=1e-14)
    return terms, np.minimum(left, right) > 0


def save(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(rows)


def compare_observed(repo, full, diagnostic):
    source = repo / "pruefung/2026-12-23/profildiagnose/flanken_h12/formzerlegung.csv"
    with source.open(encoding="utf-8-sig", newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if r["abschnitt"] == "1e9"]
    keys = {(r["seite"], r["kontrast"]) for r in rows}
    if len(rows) != 9 or keys != {(s,c) for s in SIDES for c in CONTRASTS}:
        raise ValueError("Unvollständige archivierte Vergleichsdiagnosen")
    idx = COMPONENTS.index("gesamt_S_minus_M")
    for r in rows:
        s, c = SIDES.index(r["seite"]), CONTRASTS.index(r["kontrast"])
        reconstructed = [full[idx,s,c], diagnostic[40][idx,s,c], diagnostic[10][idx,s,c]]
        old = [float(r[col]) for col in ("S_minus_M", "JK40_S_minus_M", "JK10_S_minus_M")]
        np.testing.assert_allclose(reconstructed, old, rtol=0, atol=1e-12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("repo", "zellen", "ziel"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    scale, model = load_model(args.repo)
    sums, counts = block_sums(*load_cells(args.zellen))
    block_ids = np.arange(40)
    full, full_flags = balance(sums, counts, block_ids, scale, model)
    diagnostic, maxima = {}, {}
    for groups in (40, 10, 4):
        terms, flags = [], []
        width = 40 // groups
        for g in range(groups):
            keep = block_ids // width != g
            values, is_peak = balance(sums, counts, keep, scale, model)
            terms.append(values)
            flags.append(is_peak)
        omitted = np.stack(terms)
        if groups == 4:
            quarters = omitted
        else:
            diagnostic[groups] = np.linalg.norm(omitted - omitted.mean(axis=0), axis=0) * math.sqrt((groups-1)/groups)
        by_side = np.stack(flags)
        joint = np.all(by_side[:, :, :2], axis=2, keepdims=True)
        maxima[groups] = np.concatenate((by_side, joint), axis=2).sum(axis=0)

    compare_observed(args.repo, full, diagnostic)
    balances = []
    for t, name in enumerate(COMPONENTS):
        for s, side in enumerate(SIDES):
            for c, contrast in enumerate(CONTRASTS):
                balances.append((side, contrast, name, full[t,s,c], diagnostic[40][t,s,c],
                                 diagnostic[10][t,s,c], *quarters[:,t,s,c]))
    args.ziel.mkdir(exist_ok=True, parents=True)
    save(args.ziel/"blockdiagnosen.csv",
         "seite kontrast term vollwert JK40 JK10 ohne_viertel_1 ohne_viertel_2 ohne_viertel_3 ohne_viertel_4",
         balances)
    full_flags = np.column_stack((full_flags, np.all(full_flags[:, :2], axis=1)))
    peak_counts = [(method, side, int(full_flags[q,s]), *(maxima[g][q,s] for g in (40,10,4)))
                   for q, method in enumerate(METHODS)
                   for s, side in enumerate((*SIDES, "beide_endpunkte"))]
    save(args.ziel/"maxima_auslassungen.csv",
         "gewichtung seite striktes_maximum_voll aus_40 aus_10 aus_4", peak_counts)


if __name__ == "__main__":
    main()
