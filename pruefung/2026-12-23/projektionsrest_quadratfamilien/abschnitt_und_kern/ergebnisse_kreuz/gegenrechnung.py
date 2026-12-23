#!/usr/bin/env python3
"""Kontrolle der beiden Kreuzfelder aus CSV, ohne Projektimporte. Python 3.10+.

python -B gegenrechnung.py REPO ZELLORDNER > gegenrechnung.csv

ZELLORDNER enthält S_kreuz_zellen.csv und S_kreuz.csv. Der Vergleich benutzt
archivierte Häufigkeiten, unabhängige Primzahltests an den Blockgrenzen und
40-stellige Dezimalarithmetik für die bereits gespeicherten Gewichtssummen.
"""
import argparse
import csv
import json
import math
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path


BASE = Path("pruefung/2026-12-23/projektionsrest_quadratfamilien")
SIDES = ("gross", "klein")
BLOCKS = range(1, 41)
RESIDUES = range(35)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def grid(records, field):
    data = {(int(r["block"]), int(r["rest35"])): int(r[field]) for r in records}
    if len(records) != 1400 or set(data) != {(b, a) for b in BLOCKS for a in RESIDUES}:
        raise ValueError(f"Unvollständiges oder doppeltes Raster für {field}")
    return data


def interval_edge(z):
    # Die zwölf ganzen Zahlen an einer Blockgrenze einzeln auf Primalität prüfen.
    counts = [0] * 35
    for n in range(z + 1, z + 13):
        if n % 2 and all(n % d for d in range(3, math.isqrt(n) + 1, 2)):
            counts[n % 35] += 1
    return counts


def references(repo, tag):
    if tag == "3e9":
        data = rows(repo / BASE / "kontrollabschnitte/werte_h12_3e9.csv")
        return grid(data, "primecount"), {s: grid(data, "paarzahl_" + s) for s in SIDES}
    path = repo / BASE / "tabellen"
    counts = grid(rows(path / "einzelprimzahlen35.csv"), "primecount")
    pairs = {}
    for s in SIDES:
        data = [r for r in rows(path / f"paar35_g12_{s}.csv") if r["h"] == "12"]
        pairs[s] = grid(data, "c35")
    return counts, pairs


def check_section(repo, tag, kernel, cells, results):
    def profile(name):
        path = repo / f"ausgabe/versuch5/theorie_erkundung_{name}.json"
        return json.loads(path.read_bytes(), parse_float=D)

    theory = profile(tag)
    lo = int(theory["lo"])
    band, = [k for k in profile(kernel)["klassen"] if k["log_y"] == D("-1.6")]
    index, = [i for i, k in enumerate(theory["klassen"])
              if (k["von"], k["bis"]) == (band["von"], band["bis"])]
    m = {s: theory["seiten"]["12_" + s]["theorie"][index] for s in SIDES}
    m["mittel"] = (m["gross"] + m["klein"]) / 2
    count, pairs = references(repo, tag)
    edges = [interval_edge(lo + b * (lo // 40)) for b in range(41)]
    sums = {}
    for side in SIDES:
        subset = [r for r in cells if r["abschnitt"] == tag and r["seite"] == side]
        grid(subset, "paarzahl")
        by_block = {b: D(0) for b in BLOCKS}
        for r in subset:
            b, a = int(r["block"]), int(r["rest35"])
            n = count[b, a] + (edges[b][a] - edges[b - 1][a] if side == "gross" else 0)
            p, w = pairs[side][b, a], D(r["gewichtssumme_einzel_passend"])
            if (r["kernreferenz"] != kernel or int(r["anzahl_einzel_passend"]) != n
                    or int(r["paarzahl"]) != p or not 0 <= p <= n or not w.is_finite()
                    or (not n and w) or (math.gcd(a - (12 if side == "gross" else -12), 35) > 1 and p)):
                raise ValueError(f"Abweichende Zelle {tag} {side} {b} {a}")
            if p:
                by_block[b] += p * w / n
        sums[side] = list(by_block.values())
    sums["mittel"] = [(g + k) / 2 for g, k in zip(sums["gross"], sums["klein"])]
    n = [sum(pairs["gross"][b, a] for a in RESIDUES) for b in BLOCKS]
    if n != [sum(pairs["klein"][b, a] for a in RESIDUES) for b in BLOCKS]:
        raise ValueError("Paarhäufigkeiten beider Seiten stimmen nicht überein")
    scale = (D(2) * lo * lo).sqrt().sqrt()
    for side in (*SIDES, "mittel"):
        row, = [r for r in results if r["abschnitt"] == tag and r["seite"] == side]
        if (row["kernreferenz"] != kernel or int(row["paare"]) != sum(n)
                or int(row["muster"]) != band["muster"] or D(row["logd_von"]) != band["von"]
                or D(row["logd_bis"]) != band["bis"] or D(row["logy"]) != theory["klassen"][index]["log_y"]):
            raise ValueError("Falscher Nenner oder falsche Klasse im Kreuzfeld")
        s = scale * sum(sums[side]) / sum(n)
        # Jeden Löschwert aus den verbleibenden 39 Blöcken direkt neu bilden.
        omit = [scale * sum(sums[side][:i] + sums[side][i + 1:]) / sum(n[:i] + n[i + 1:])
                for i in range(40)]
        mean = sum(omit) / len(omit)
        jk = (D(39) / 40 * sum((x - mean) ** 2 for x in omit)).sqrt()
        residual = s - m[side]
        errors = [abs(x - D(row[name])) for x, name in
                  [(s, "S"), (m[side], "M"), (residual, "S_minus_M"), (jk, "block_jackknife")]]
        if max(errors) > D("1e-12"):
            raise ValueError(f"Abweichender Vergleich in {tag}, {side}: {errors}")
        yield (tag, kernel, side, sum(n), f"{s:.12f}", f"{m[side]:.12f}",
               f"{residual:.12f}", f"{jk:.12f}", f"{max(errors):.3E}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("zellordner", type=Path)
    args = parser.parse_args()
    getcontext().prec = 40
    cells = rows(args.zellordner / "S_kreuz_zellen.csv")
    results = rows(args.zellordner / "S_kreuz.csv")
    if len(cells) != 5600 or len(results) != 6:
        raise ValueError("Unerwartete Größe der Kreuztafeln")
    output = [row for tag, kernel in (("1e9", "3e9"), ("3e9", "1e9"))
              for row in check_section(args.repo, tag, kernel, cells, results)]
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("abschnitt", "kernreferenz", "seite", "paare", "S", "M", "S_minus_M",
                     "block_jackknife", "max_abs_differenz"))
    writer.writerows(output)


if __name__ == "__main__":
    main()
