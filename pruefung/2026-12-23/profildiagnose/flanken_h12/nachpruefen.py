#!/usr/bin/env python3
"""S und M mit vierzig Dezimalstellen nachrechnen. Benötigt nur Python 3.10+.

python -B nachpruefen.py REPO ZELLORDNER BLOCK17_CSV > gegenrechnung.csv

ZELLORDNER enthält S_flanke.csv und S_flanke_zellen.csv. Vier Felder nutzen
die einzelnen Restklassenzellen, die beiden älteren Mittelfelder ihre
archivierten Blockzähler. Die Modelle werden stets im Theorie-JSON gelesen.
"""
import argparse
import csv
import json
import math
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

CROSS = Path("pruefung/2026-12-23/projektionsrest_quadratfamilien/abschnitt_und_kern/ergebnisse_kreuz")
SIDES = ("gross", "klein")


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def numerators(cells, tag, side, expected_n, pairs, selects, checks):
    subset = {(int(r["block"]), int(r["rest35"])): r for r in cells
              if r["abschnitt"] == tag and r["seite"] == side}
    if len(cells) != 5600 or set(subset) != set(expected_n):
        raise ValueError(f"Unvollständige Zelltafel {tag} {side}")
    result = [D(0)]*40
    for (b, a), n in expected_n.items():
        r = subset[b, a]
        w, k = D(r["gewichtssumme_einzel_passend"]), pairs[b, a]
        if (int(r["anzahl_einzel_passend"]) != n or int(r["paarzahl"]) != k or
                not w.is_finite() or not 0 <= k <= n or (not n and w != 0)):
            raise ValueError(f"Fehler in Einzelprimzahl-/Paarzelle {tag} {side} {b} {a}")
        if k:
            result[b-1] += w*k/n
        if selects and b == 17:
            probe = selects[tag, side, a]
            err = abs(w - D(probe["gewichtssumme"]))
            if int(probe["anzahl"]) != n or err > D("1e-10"):
                raise ValueError(f"Stichprobe Block 17 {tag} {side} {a}")
            checks[side] = max(checks[side], err)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("zellordner", type=Path)
    parser.add_argument("block17_csv", type=Path)
    args = parser.parse_args()
    getcontext().prec = 40
    repo = args.repo.resolve()
    cross = repo/CROSS
    sys.path.insert(0, str(cross))
    from gegenrechnung import references, interval_edge
    old_results = rows(cross / "vierfelder_werte.csv")
    old_blocks = rows(cross / "vierfelder_bloecke.csv")
    old_cells = rows(cross / "S_kreuz_zellen.csv")
    new_results = rows(args.zellordner / "S_flanke.csv")
    new_cells = rows(args.zellordner / "S_flanke_zellen.csv")
    control_data = rows(args.block17_csv)
    probes = {(r["abschnitt"], r["seite"], int(r["rest35"])): r for r in control_data}
    if len(probes) != 140 or len(control_data) != 140 or any(int(r["block"]) != 17 for r in control_data):
        raise ValueError("Blockprobe benötigt 2 × 2 × 35 Zeilen")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "logy", "seite", "quelle", "paare", "S", "M", "S_minus_M", "JK40",
                     "max_abs_aggregatfehler", "max_abs_gewichtssumme_probezellen_Block17"))
    for tag in ("1e9", "3e9"):
        theory = json.loads((repo/f"ausgabe/versuch5/theorie_erkundung_{tag}.json").read_bytes(),
                            parse_float=D)
        L = theory["lo"]
        counts, pairs = references(repo, tag)
        edges = [interval_edge(L + i*(L//40)) for i in range(41)]
        expected = {"klein": counts,
                    "gross": {(b, a): n+edges[b][a]-edges[b-1][a] for (b, a), n in counts.items()}}
        ns = [sum(pairs["klein"][b, a] for a in range(35)) for b in range(1, 41)]
        if ns != [sum(pairs["gross"][b, a] for a in range(35)) for b in range(1, 41)]:
            raise ValueError("Uneinheitliche Paarpopulation")
        N = sum(ns)
        scale = (D(2)*L*L).sqrt().sqrt()
        for y in map(D, ("-2.1", "-1.6", "-1.1")):
            i, = [j for j, band in enumerate(theory["klassen"]) if band["log_y"] == y]
            band = theory["klassen"][i]
            subset = [r for r in old_results + new_results if r["abschnitt"] == tag and D(r["logy"]) == y]
            if len(subset) != 3:
                raise ValueError("Drei alte oder neue Referenzen erforderlich")
            check_new = "block_jackknife" in subset[0]
            raw, model, checks = {}, {}, {s: D(0) for s in SIDES}
            for side in SIDES:
                model[side] = theory["seiten"]["12_"+side]["theorie"][i]
                if y == D("-1.6"):
                    source = "archivierte_Blockzaehler"
                    old = sorted((r for r in old_blocks if r["abschnitt"] == tag and
                                  D(r["logy"]) == y and r["seite"] == side), key=lambda r: int(r["block"]))
                    if ([int(r["block"]) for r in old] != list(range(1,41)) or
                            [int(r["paare_block"]) for r in old] != ns):
                        raise ValueError("Blockzahlen")
                    raw[side] = [D(r["S_zaehler_block"]) for r in old]
                else:
                    cells = new_cells if check_new else old_cells
                    source = "neue_Restklassenzellen" if check_new else "archivierte_Restklassenzellen"
                    raw[side] = numerators(cells, tag, side, expected[side], pairs[side],
                                           probes if check_new else {}, checks)
            raw["mittel"] = [(g+k)/2 for g,k in zip(raw["gross"],raw["klein"])]
            model["mittel"] = sum(model.values())/2
            for side in (*SIDES, "mittel"):
                ref, = [r for r in subset if r["seite"] == side]
                if (int(ref["paare"]) != N or int(ref["muster"]) != band["muster"] or
                        (D(ref["logd_von"]), D(ref["logd_bis"])) != (band["von"], band["bis"])):
                    raise ValueError("Falsches Feld")
                vals = raw[side]
                m, s = model[side], scale*sum(vals)/N
                resid = s-m
                omitted = [scale*sum(vals[:i]+vals[i+1:])/(N-n) for i,n in enumerate(ns)]
                average = sum(omitted)/40
                jk = (D(39)/40 * sum((x-average)**2 for x in omitted)).sqrt()
                err = max(abs(v-D(ref[name])) for v, name in (
                    (s, "S"), (m, "M"), (resid, "S_minus_M"),
                    (jk, "block_jackknife" if check_new else "JK40_S_minus_M")))
                if err > D("1e-12"):
                    raise ValueError(f"Aggregatfehler {tag} {y} {side}: {err}")
                check = f"{checks[side]:.3E}" if check_new and side in checks else ""
                writer.writerow((tag,y,side,source,N,f"{s:.12f}",f"{m:.12f}",f"{resid:.12f}",
                                 f"{jk:.12f}",f"{err:.3E}",check))


if __name__ == "__main__":
    main()
