#!/usr/bin/env python3
"""Kontrolliert die Primzahlhäufigkeiten je Startrest gegen das Radarchiv und beide Zählfenster."""
import argparse
import csv
from collections import Counter
from math import gcd, isqrt
from pathlib import Path


def ungerade_primzahlen(grenze):
    # Index i steht für die ungerade Zahl 2*i+1. Ausnahmen 2, 3 und 5 bleiben separat.
    frei = bytearray([1]) * ((grenze+1)//2)
    frei[0] = 0
    for p in range(3, isqrt(grenze)+1, 2):
        if frei[p//2]:
            start = (p*p)//2
            frei[start::p] = bytes(len(range(start,len(frei),p)))
    return (2*i+1 for i in range(3,len(frei)) if frei[i])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("start_csv", type=Path)
    args = parser.parse_args()
    quelle = args.repo/"ausgabe/experiment_spaltenzahl/daten/restklassen_mod360_bis_1e6.csv"
    with quelle.open(encoding="utf-8-sig", newline="") as src:
        archiv = list(csv.DictReader(src, delimiter=";"))
    with args.start_csv.open(encoding="utf-8-sig", newline="") as src:
        fenster = list(csv.DictReader(src))
    einheiten = {a for a in range(360) if gcd(a,360)==1}
    archive_counts = {int(r["Rest"]):int(r["Primzahlen_bis_1e6"]) for r in archiv}
    if len(archiv)!=96 or set(archive_counts)!=einheiten:
        raise ValueError("Unvollständige Archivtafel")
    counts = [Counter() for _ in range(3)]
    for p in ungerade_primzahlen(1_000_000):
        counts[2][p%360] += 1
        if p <= 720_000:
            counts[(p-1)//360_000][p%360] += 1
    if dict(counts[2]) != archive_counts:
        raise ValueError("Abweichung gegenüber dem Millionenarchiv")
    if len(fenster)!=192:
        raise ValueError("Unerwartete Größe der Fenstertabelle")
    for i, upper in enumerate((360_000,720_000)):
        rows = [r for r in fenster if int(r["bis_inklusiv"])==upper and int(r["von_exklusiv"])==upper-360_000]
        got = {int(r["startrest"]):int(r["primzahlen_ab_7"]) for r in rows}
        if len(rows)!=96 or dict(counts[i])!=got:
            raise ValueError(f"Ungleiche Zählungen im Fenster bis {upper}")
        print(f"({upper-360_000}, {upper}]: alle 96 Startrest-Anzahlen stimmen; {sum(got.values())} Primzahlen ab 7.")
    print(f"Archiv bis 1.000.000: alle 96 Startrest-Anzahlen stimmen; {sum(archive_counts.values())} Primzahlen ab 7.")


if __name__=="__main__":
    main()
