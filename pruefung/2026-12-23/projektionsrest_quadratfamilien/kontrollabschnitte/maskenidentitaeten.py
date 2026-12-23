#!/usr/bin/env python3
"""Exakte endliche Modulo-35-Kontrolle zu Versuch 5, ohne Primzahldaten.

python maskenidentitaeten.py > maskenidentitaeten.csv

Für eine lokale Primzahl l erhält jede auf der Einheitengruppe erlaubte
Klasse die Dichte (l−1)/(l−2). Der ausgeschlossene Rest ist shift mod l.
In der Zeichenzelle mit dem Vorzeichen des ausgeschlossenen Restes entfällt
genau eine von (l−1)/2 Klassen. Ihr normiertes Mittel lautet daher
1−χ_l(a)χ_l(shift)/(l−2). Der chinesische Restsatz liefert das Produkt
der beiden örtlichen Mittel. Alle Werte werden als Brüche berechnet.
"""
import csv
from fractions import Fraction
from math import gcd
import sys


MULTIPLIERS = (1, 2, 3, 4, 6, 8, 9, 12)
SQUARES = (1, 4, 9, 11, 16, 29)


def character(unit, prime):
    squares = {i * i % prime for i in range(1, prime)}
    return 1 if unit % prime in squares else -1


def residual(unit, shift):
    full = projected = Fraction(1)
    for prime in (5, 7):
        if unit % prime == 0 or shift % prime == 0:
            raise ValueError("Rest und Abstand müssen Einheiten modulo 35 sein.")
        permitted = int((unit - shift) % prime != 0)
        full *= Fraction(permitted * (prime - 1), prime - 2)
        projected *= 1 - Fraction(character(unit, prime) * character(shift, prime),
                                  prime - 2)
    return full - projected


def main():
    units = [a for a in range(35) if gcd(a, 35) == 1]
    classes = [m * m % 35 for m in MULTIPLIERS]
    if sorted(classes) != sorted((*SQUARES, 1, 4)):
        raise ValueError("Unerwartete Quadratklassen")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["grundabstand", "seite", "rest35",
                     *(f"R_klasse_{u}" for u in SQUARES),
                     "summe_sechs", "summe_acht", "R_1_plus_R_4", "differenz_acht"])
    for base in (6, 12, 18):
        for side, sign in (("gross", 1), ("klein", -1)):
            for a in units:
                values = {u: residual(a, sign * base * u) for u in SQUARES}
                six = sum(values.values())
                eight = sum(residual(a, sign * base * m * m) for m in MULTIPLIERS)
                repeated = values[1] + values[4]
                if six != 0 or eight != repeated:
                    raise ValueError(f"Identität verletzt bei {base}, {side}, {a}")
                writer.writerow([base, side, a, *(values[u] for u in SQUARES),
                                 six, eight, repeated, eight - repeated])


if __name__ == "__main__":
    main()
