#!/usr/bin/env python3
"""Unabhängige Prüfung mit archivierten Textdateien und 45-stelliger Dezimalrechnung.

python -B zellgegenprobe.py REPO ERGEBNISORDNER > zellgegenprobe.csv
Zellpopulationen, Gewichte und Partnerträger werden mit zellen.csv verglichen, die
vollständigen Kontraste mit kontraste.csv und dem veröffentlichten Profil.
"""
import argparse
import csv
import json
import math
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

import numpy as np


PR = Path("pruefung/2026-12-23")
BASE = PR / "projektionsrest_quadratfamilien"
TABS = BASE / "tabellen"
FLANKS = PR / "profildiagnose/flanken_h12"
BLOCKS = range(1, 41)
RES = range(35)
SIDES = ("gross", "klein")
NAMES = ("mitte_minus_links", "mitte_minus_rechts", "C")
FIELDS = ("basis_alle_minus_M", "maskeneffekt", "blockmix", "restmix",
          "haeufigkeit_nach_maske", "gesamt_S_minus_M")


def table(path):
    with path.open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def keyed(rows, columns):
    keyed_rows = {tuple(r[k] for k in columns): r for r in rows}
    if len(keyed_rows) != len(rows):
        raise ValueError(f"Wiederholter Schlüssel {columns}")
    return keyed_rows


def equal(a, b, tol=D("1e-12")):
    diff = abs(a-b)
    if diff > tol:
        raise ValueError(f"Werte weichen ab: {a} versus {b}")
    return diff


def strip_values(repo, lower, median_band):
    """Mittelkern an allen Randprimzahlen direkt aus seinen 92.358 Mustern."""
    sys.path[:0] = [str(repo / FLANKS), str(repo / "pruefung/2026-11-19/versuch5/counts")]
    import block17
    import pilot_v5 as pilot

    patterns = block17.pattern_list(pilot.L, int(2 * median_band["von"]))
    if len(patterns) != median_band["muster"]:
        raise ValueError("Unpassende Musterzahl")
    character, masks = np.array(patterns).T
    edges = []
    for i in range(41):
        z = lower + i*(lower//40)
        weight = {}
        for p in range(z+1, z+13):
            if all(p % q for q in range(2, math.isqrt(p)+1)):
                f = block17.direct(p, "gross", masks, character, pilot.L)
                weight[p % 35] = D(str(f))
        edges.append(weight)
    return edges


def read_edges(repo, name):
    kept = [r for r in table(repo/name) if r["abschnitt"] == "1e9"]
    if len(kept) != 2800:
        raise ValueError(f"{name}: Unvollständige Flankenzellen")
    return keyed(kept, ("seite", "block", "rest35"))


def contrasts(values):
    left, middle, right = values
    return (middle-left, middle-right, middle-(left+right)/2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ergebnisse", type=Path)
    args = parser.parse_args()
    getcontext().prec = 45
    repo = args.repo.resolve()
    data = args.ergebnisse
    joined = keyed(table(data/"zellen.csv"), ("seite", "block", "rest35"))
    if len(joined) != 2800:
        raise ValueError("Genau 2 × 40 × 35 Zellzeilen erwartet")
    ref = keyed(table(data/"kontraste.csv"), ("seite", "kontrast"))
    historical = {r["seite"]: r for r in table(repo/FLANKS/"dreierprofile.csv")
                  if r["abschnitt"] == "1e9"}
    theory = json.loads((repo/"ausgabe/versuch5/theorie_erkundung_1e9.json").read_bytes(),
                        parse_float=D)
    lower = int(theory["lo"])
    labels = [D("-2.10"), D("-1.60"), D("-1.10")]
    columns = [next(i for i, b in enumerate(theory["klassen"]) if b["log_y"] == y)
               for y in labels]
    scale = (D(2)*lower**2).sqrt().sqrt()
    edges = strip_values(repo, lower, theory["klassen"][columns[1]])
    raw_middle = keyed(table(repo/TABS/"einzelprimzahlen35.csv"), ("block", "rest35"))
    left = read_edges(repo, BASE/"abschnitt_und_kern/ergebnisse_kreuz/S_kreuz_zellen.csv")
    right = read_edges(repo, FLANKS/"S_flanke_zellen.csv")

    checks = {}
    results = {}
    raw_pairs = {}
    for side in SIDES:
        observed = [r for r in table(repo/TABS/f"paar35_g12_{side}.csv") if r["h"] == "12"]
        raw_pairs[side] = keyed(observed, ("block", "rest35"))
    for b in BLOCKS:
        for a in RES:
            if raw_pairs["klein"][str(b), str(a)]["c35"] != raw_pairs["gross"][str(b), str((a+12)%35)]["c35"]:
                raise ValueError("Partnerreste der beiden Seiten passen nicht zusammen")

    for side in SIDES:
        step = 12 if side == "klein" else -12
        admissible = {a for a in RES if math.gcd(a*(a+step), 35) == 1}
        if len(admissible) != 15:
            raise ValueError("Falscher Modulo-35-Träger")
        all_n, support_n, pairs = 0, 0, 0
        all_w = [D(0)]*3
        support_w = [D(0)]*3
        blockmix_sum = [D(0)]*3
        pair_sum = [D(0)]*3
        max_cell_error = D(0)
        for b in BLOCKS:
            block_n, block_k = 0, 0
            block_w = [D(0)]*3
            for a in RES:
                short, full = (str(b), str(a)), (side, str(b), str(a))
                old = raw_middle[short]
                n = int(old["primecount"])
                w = D(old["F12_"+side])
                if side == "gross":
                    n += int(a in edges[b]) - int(a in edges[b-1])
                    w += edges[b].get(a, D(0)) - edges[b-1].get(a, D(0))
                k = int(raw_pairs[side][short]["c35"])
                if (a in admissible) != (k > 0) or not 0 <= k <= n:
                    raise ValueError("Unzulässige oder unerwartet leere Paarzelle")
                for archived in (left[full], right[full]):
                    if int(archived["anzahl_einzel_passend"]) != n or int(archived["paarzahl"]) != k:
                        raise ValueError("Zellpopulation unvereinbar mit den archivierten Flanken")
                wr = (D(left[full]["gewichtssumme_einzel_passend"]), w,
                      D(right[full]["gewichtssumme_einzel_passend"]))
                product = joined[full]
                if (int(product["n_einzel"]), int(product["k_paare"]),
                    int(product["partner_zulaessig"])) != (n, k, int(a in admissible)):
                    raise ValueError("Unerwartete Zellpopulation oder Trägermaske")
                for i, name in enumerate(("w_links","w_mitte","w_rechts")):
                    max_cell_error = max(max_cell_error, equal(wr[i], D(product[name])))
                    if n == 0 and wr[i] != 0:
                        raise ValueError("Gewicht in leerer Einzelprimzahlzelle")
                    all_w[i] += wr[i]
                    if a in admissible:
                        block_w[i] += wr[i]
                        pair_sum[i] += D(k)*wr[i]/n
                all_n += n
                if a in admissible:
                    block_n += n
                    block_k += k
            support_n += block_n
            pairs += block_k
            for i in range(3):
                support_w[i] += block_w[i]
                blockmix_sum[i] += D(block_k)*block_w[i]/block_n
        if pairs != 5927939 or all_n != (47374753 if side == "klein" else 47374752):
            raise ValueError("Unerwartete Populationsgröße")
        model = [theory["seiten"]["12_"+side]["theorie"][i] for i in columns]
        residuals = [[scale*v/normalizer - m for v, m in zip(weights, model)]
                     for weights, normalizer in ((all_w, all_n), (support_w, support_n),
                                                 (blockmix_sum, pairs), (pair_sum, pairs))]
        max_previous = max(equal(v,D(historical[side][f])) for v, f in
                           zip(residuals[-1], ("R_links", "R_mitte", "R_rechts")))
        result = []
        for u, t, bval, s in zip(*(contrasts(r) for r in residuals)):
            terms = (u, t-u, bval-t, s-bval, s-t, s)
            equal(sum(terms[:4]), s, D("1e-40"))
            result.append(terms)
        results[side] = result
        checks[side] = (max_previous, max_cell_error)
    results["mittel"] = [[(g+k)/2 for g, k in zip(gr, kl)]
                         for gr, kl in zip(results["gross"], results["klein"])]
    checks["mittel"] = [max(pair) for pair in zip(checks["gross"], checks["klein"])]
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("seite", "kontrast", *FIELDS, "max_abs_abweichung_kontrast",
                  "max_abs_abweichung_altprofil", "max_abs_abweichung_zellgewicht"))
    for side, result in results.items():
        for name, terms in zip(NAMES, result):
            expected = ref[side, name]
            worst = max(equal(D(expected[f]), v) for f, v in zip(FIELDS, terms))
            out.writerow((side, name, *(f"{v:.14f}" for v in terms),
                          f"{worst:.3E}", *(f"{v:.3E}" if v else "0" for v in checks[side])))


if __name__ == "__main__":
    main()
