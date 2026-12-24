#!/usr/bin/env python3
"""Audit der gespeicherten Zellen und unabhängige Neurechnung von Block 17.

python -B gegenpruefung.py kontraste zellen.csv > dezimalprobe.csv
python -B gegenpruefung.py block REPO zellen.csv > block17.csv

Für den ursprünglichen Befund:
python -B gegenpruefung.py altprobe ALTE_ZELLEN > altprobe.csv
"""
import argparse
import csv
import itertools
import math
import sys
from decimal import Decimal as D, localcontext
from pathlib import Path

import numpy as np


LOWER = 31_622_760
SIDES = ("gross", "klein")
FIELDS = ("w_links", "w_mitte", "w_rechts")
EXPONENTS = (19, 18, 17)
BLOCK = 17


def cells(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        rows = list(csv.DictReader(src))
    result = {(r["seite"], int(r["block"]), int(r["rest35"])): r for r in rows}
    expected = {(s, b, a) for s in SIDES for b in range(1, 41) for a in range(35)}
    if len(rows) != len(expected) or result.keys() != expected:
        raise ValueError("Unvollständiges oder doppeltes Zellraster")
    return result


def admissible(side):
    units = {r for r in range(35) if r % 5 and r % 7}
    small = {r for r in units if (r + 12) % 35 in units}
    large = {(r + 12) % 35 for r in small}
    if len(small) != 15 or len(large) != 15:
        raise ValueError("Restklassenzahl unpassend")
    return large if side == "gross" else small


def decimal_probe(rows, lower, old):
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(("seite", "delta_C", "JK40", "JK10", "ohne_viertel_1", "ohne_viertel_2",
                     "ohne_viertel_3", "ohne_viertel_4"))
    with localcontext() as ctx:
        ctx.prec = 45
        scale = (D(lower) * D(2).sqrt()).sqrt()
        for side in SIDES:
            mask = admissible(side)
            # Pro Block die Zellzähler und die bereits vor Normierung gebildete
            # lineare Kombination der Gewichtssummen, mit und ohne Partnerrest.
            blocks = []
            for b in range(1, 41):
                counts = [0, 0]
                sums = [D(0), D(0)]
                for a in range(35):
                    r = rows[side, b, a]
                    n = int(r["n_einzel"])
                    left, center, right = (D(r[k]) for k in FIELDS)
                    if n < 0 or (n == 0 and any((left, center, right))) or (n and math.gcd(a, 35) != 1):
                        raise ValueError("Ungültige Zellwerte")
                    weight = center - (left + right) / 2
                    counts[0] += n
                    sums[0] += weight
                    if a in mask:
                        counts[1] += n
                        sums[1] += weight
                blocks.append((counts, sums))

            def effect(keep):
                n = [sum(blocks[b][0][i] for b in keep) for i in range(2)]
                w = [sum(blocks[b][1][i] for b in keep) for i in range(2)]
                return scale * (w[1] / n[1] - w[0] / n[0])

            point = effect(range(40))
            if old:
                target = D("0.12791398243955027" if side == "gross" else "-0.04311299475612908")
                if abs(point - target) > D("1e-12"):
                    raise ValueError("Historischer Maskenkontrast nicht reproduziert")
            diag = []
            for g in (40, 10, 4):
                width = 40 // g
                leave = [effect([b for b in range(40) if b//width != j]) for j in range(g)]
                if g == 4:
                    diag.extend(leave)
                else:
                    mid = sum(leave) / g
                    diag.append((D(g-1)/g * sum((v-mid)**2 for v in leave)).sqrt())
            output.writerow((side, *(f"{v:.15f}" for v in [point, *diag])))


def band_rows(primes, e):
    # Indices nach Anzahl von Primteilern gruppieren, dann Führerband exakt prüfen.
    low, high = 10**e, 10**(e+1)
    rows = {4: [], 8: []}
    for k in range(len(primes)+1):
        if (4 * math.prod(primes[:k]))**2 >= high:
            break
        for ix in itertools.combinations(range(len(primes)), k):
            part = math.prod(primes[j] for j in ix)
            for conductor in (4, 8):
                if low <= (conductor*part)**2 < high:
                    rows[conductor].append(sum(1 << j for j in ix))
    return rows


def score_table(rows, ratios, denominator):
    """Wertet die multilineare Mustersumme an allen Quadratcharakteren aus."""
    values = np.zeros(1 << len(ratios))
    values[rows] = 1.0
    for j, ratio in enumerate(ratios):
        pair = values.reshape(-1, 2, 1 << j)
        const, coeff = pair[:, 0, :].copy(), pair[:, 1, :].copy()
        # (chi - mu)/(1 + mu) ergibt ratio bei chi=+1 und -1 bei chi=-1.
        pair[:, 0, :] = const + ratio*coeff
        pair[:, 1, :] = const - coeff
    return values / denominator


def prime_interval(lo, hi):
    # Eigenes dichtes Sieb direkt für (lo, hi]; benutzt auch auf der größeren
    # Seite die tatsächlichen Intervallgrenzen.
    flags = np.ones(hi-lo, dtype=bool)
    first = lo+1
    for p in range(2, math.isqrt(hi)+1):
        if all(p % q for q in range(2, math.isqrt(p)+1)):
            flags[(-first) % p::p] = False
    return first+np.flatnonzero(flags)


def audit_block(repo, reference):
    sys.path.insert(0, str(repo / "pruefung/2026-11-19/versuch5/counts"))
    from pilot_v5 import L as primes
    width = LOWER // 40
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("seite", "block", "band", "muster", "primzahlen", "restklassen",
                  "max_anzahldifferenz", "max_abs_gewichtssummendifferenz"))
    bands = [band_rows(primes, e) for e in EXPONENTS]
    squares = [{i*i % p for i in range(1,p)} for p in primes]
    for side in SIDES:
        # Die Paarzuordnung läuft immer über den kleineren Endpunkt.
        left = LOWER + (BLOCK-1)*width + (12 if side == "gross" else 0)
        xs = prime_interval(left, left+width)
        rem = xs % 35
        n = np.bincount(rem, minlength=35)
        expected = np.array([int(reference[side,BLOCK,a]["n_einzel"]) for a in range(35)])
        np.testing.assert_array_equal(n, expected)
        bits = np.zeros(len(xs), dtype=np.int64)
        ratios = []
        denominator_parts = np.array([1.0])
        delta = 12 if side == "gross" else -12
        for j, (ell, sq) in enumerate(zip(primes, squares)):
            neg = np.array([a not in sq for a in range(ell)], dtype=np.int64)
            bits |= neg[xs % ell] << j
            mu = (-1 if delta % ell in sq else 1)/(ell-2)
            ratio = (1-mu)/(1+mu)
            ratios.append(ratio)
            denominator_parts = np.concatenate((denominator_parts, ratio*denominator_parts))
        chi4 = np.where(xs % 4 == 1, 1, -1)
        chi8sum = np.where(xs % 8 == 1, 2, np.where(xs % 8 == 5, -2, 0))
        for rows, field in zip(bands, FIELDS):
            denom = math.fsum(denominator_parts[rows[4]]) + 2*math.fsum(denominator_parts[rows[8]])
            f = score_table(rows[4], ratios, denom)[bits] * chi4
            f += score_table(rows[8], ratios, denom)[bits] * chi8sum
            actual = np.bincount(rem, weights=f, minlength=35)
            stored = np.array([float(reference[side,BLOCK,a][field]) for a in range(35)])
            maxerr = np.max(np.abs(actual - stored))
            if maxerr > 1e-10:
                raise ValueError(f"{side}, {field}: Abweichung {maxerr:.3g}")
            out.writerow((side, BLOCK, field, len(rows[4])+2*len(rows[8]), len(xs), 35, 0,
                          f"{maxerr:.4e}"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    for mode in ("kontraste", "altprobe", "block"):
        command = sub.add_parser(mode)
        if mode == "block":
            command.add_argument("repo", type=Path)
        command.add_argument("zellen", type=Path)
    args = parser.parse_args()
    data = cells(args.zellen)
    if args.mode == "block":
        audit_block(args.repo.resolve(), data)
    else:
        old = args.mode == "altprobe"
        decimal_probe(data, 10**9 if old else LOWER, old)


if __name__ == "__main__":
    main()
