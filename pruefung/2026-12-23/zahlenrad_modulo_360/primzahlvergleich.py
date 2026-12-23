#!/usr/bin/env python3
"""Primzahlen ab 7 auf dem 360er-Rad. Zwei Abschnitte mit je 1.000 vollen Umläufen.

python -B primzahlvergleich.py AUSGABEORDNER
Die Zieltabelle enthält für jeden Exponenten alle erreichbaren Zielreste,
einschließlich etwaiger Nullbeobachtungen. Nicht erreichbare Reste haben
sowohl im Raster als auch bei den betrachteten Primzahlen Häufigkeit null.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path


MODUL = 360
GRENZEN = (0, 360_000, 720_000)
STARTRESTE = tuple(a for a in range(MODUL) if gcd(a, MODUL) == 1)


def sieb(bis):
    flags = bytearray(b"\x01") * (bis + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(bis) + 1):
        if flags[p]:
            start = p*p
            flags[start::p] = bytes(1 + (bis-start)//p)
    return [p for p, flag in enumerate(flags) if flag]


def abschnitt(links, rechts, primzahlen, starttabelle, zieltabelle):
    alle = [p for p in primzahlen if links < p <= rechts]
    beobachtet = [p for p in alle if p > 5]
    ausnahmen = [p for p in alle if p <= 5]
    if ausnahmen != [p for p in (2, 3, 5) if links < p <= rechts]:
        raise ValueError("Unerwartete Ausnahmeprimzahlen")
    start = Counter(p % MODUL for p in beobachtet)
    if any(a not in STARTRESTE for a in start) or len(STARTRESTE) != 96:
        raise ValueError("Ungültige Einheitenklasse")
    if (rechts-links) % MODUL or links % MODUL:
        raise ValueError("Abschnitt muss ganze Radumdrehungen enthalten")
    umlaeufe = (rechts-links)//MODUL
    anzahl = len(beobachtet)
    einzelreferenz = Fraction(anzahl, len(STARTRESTE))
    for a in STARTRESTE:
        starttabelle.writerow((links, rechts, a, umlaeufe, anzahl, start[a],
                               einzelreferenz, start[a]-einzelreferenz))

    for exponent in range(1, 13):
        fasern = Counter()
        erwartet_aus_start = Counter()
        for a in STARTRESTE:
            ziel = pow(a, exponent, MODUL)
            fasern[ziel] += 1
            erwartet_aus_start[ziel] += start[a]
        direkt = Counter(pow(p, exponent, MODUL) for p in beobachtet)
        if direkt != erwartet_aus_start or sum(direkt.values()) != anzahl:
            raise ValueError(f"Widerspruch zwischen Direktzählung und Startresten bei {exponent}")
        if sum(fasern.values()) != 96 or len(set(fasern.values())) != 1:
            raise ValueError("Die erreichbaren Zielreste haben unterschiedliche Fasergrößen")
        for ziel, urbild in sorted(fasern.items()):
            raster = einzelreferenz*urbild
            zieltabelle.writerow((links, rechts, exponent, ziel, urbild, umlaeufe*urbild,
                                  anzahl, direkt[ziel], raster, direkt[ziel]-raster))
    return len(alle), len(ausnahmen), len(start)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ausgabe", type=Path)
    out = parser.parse_args().ausgabe
    out.mkdir(parents=True, exist_ok=True)
    primzahlen = sieb(GRENZEN[-1])
    with ((out/"primzahlen_start.csv").open("w", encoding="utf-8", newline="") as s,
          (out/"primzahlen_ziele.csv").open("w", encoding="utf-8", newline="") as z):
        start = csv.writer(s, lineterminator="\n")
        ziel = csv.writer(z, lineterminator="\n")
        start.writerow(("von_exklusiv", "bis_inklusiv", "startrest", "rasterzahlen",
                        "primzahlen_ab_7_gesamt", "primzahlen_ab_7", "rasterreferenz",
                        "anzahl_minus_referenz"))
        ziel.writerow(("von_exklusiv", "bis_inklusiv", "exponent", "zielrest",
                       "startreste_im_urbild", "rasterzahlen", "primzahlen_ab_7_gesamt",
                       "primzahlen_ab_7", "rasterreferenz", "anzahl_minus_referenz"))
        for links, rechts in zip(GRENZEN, GRENZEN[1:]):
            n, ausnahmen, belegt = abschnitt(links, rechts, primzahlen, start, ziel)
            print(f"({links}, {rechts}]: {n} Primzahlen, davon {n-ausnahmen} ab 7; "
                  f"{belegt} von 96 Startresten belegt.")


if __name__ == "__main__":
    main()
