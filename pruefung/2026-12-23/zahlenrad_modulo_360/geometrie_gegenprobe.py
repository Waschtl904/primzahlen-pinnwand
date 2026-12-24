#!/usr/bin/env python3
"""Exakte Gegenprobe des festen Zahlenrads 360. Aufruf: python geometrie_gegenprobe.py"""
import argparse
import csv
import math
import sys
from collections import Counter
from itertools import product
from pathlib import Path


def radposition(i, j, k, m):
    """Ein Punkt in Koordinaten modulo 8, 9 und 5, zurückgerechnet auf das Rad."""
    acht = (-1)**(i % 2) * 3**(j % 2) % 8
    neun = 2**(k % 6) % 9
    fuenf = 2**(m % 4) % 5
    return (225*acht + 280*neun + 216*fuenf) % 360


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bahnen", type=Path, help="CSV mit den zwölf Potenzen jedes einzelnen Startrests")
    args = parser.parse_args()
    umfang = (2, 2, 6, 4)
    koordinaten = list(product(*(range(n) for n in umfang)))
    start = {radposition(*t): t for t in koordinaten}
    if set(start) != {a for a in range(360) if math.gcd(a,360) == 1}:
        raise ValueError("Die Komponentendarstellung deckt die zulässigen Startreste nicht ab")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("exponent", "bildpunkte", "startreste_je_bildpunkt",
                     "erste_rueckkehr_zur_1", "rest_von_7_hoch_e", "kanten_geprueft"))
    gesehen = set()
    direkt = dict.fromkeys(start, 1)
    bahnen = {a: [] for a in start}
    for e in range(1,13):
        bild = Counter()
        neu = set()
        for a,t in start.items():
            direkt[a] = (direkt[a]*a) % 360
            ziel = radposition(*(e*z for z in t))
            if direkt[a] != ziel:
                raise ValueError(f"Widerspruch für Start {a} bei Exponent {e}")
            bahnen[a].append(ziel)
            bild[ziel] += 1
            if ziel == 1 and a not in gesehen:
                neu.add(a)
        gesehen.update(neu)
        faser = math.prod(math.gcd(n,e) for n in umfang)
        if set(bild.values()) != {faser} or len(bild)*faser != 96:
            raise ValueError(f"Unerwartete Belegung beim Exponenten {e}")
        writer.writerow((e, len(bild), faser, len(neu), direkt[7], len(start)))
    if len(gesehen) != 96:
        raise ValueError("Mindestens ein Startrest kehrt nicht zur 1 zurück")
    for a, bahn in bahnen.items():
        gegenueber = bahnen[(a+180) % 360]
        if any((v-u) % 360 != (180*k) % 360 for k, (u,v) in enumerate(zip(bahn,gegenueber), 1)):
            raise ValueError(f"Unpassender Gegenpunkt zu {a}")
    if args.bahnen:
        with args.bahnen.open("w", encoding="utf-8", newline="") as stream:
            tabelle = csv.writer(stream, lineterminator="\n")
            tabelle.writerow(("startrest", "erste_potenz_mit_rest_1", *(f"hoch_{k}" for k in range(1,13))))
            for a, bahn in sorted(bahnen.items()):
                tabelle.writerow((a, bahn.index(1)+1, *bahn))


if __name__ == "__main__":
    main()
