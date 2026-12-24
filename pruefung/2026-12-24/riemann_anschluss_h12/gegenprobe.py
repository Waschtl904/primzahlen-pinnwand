#!/usr/bin/env python3
"""Vergleich der direkten rationalen Monomentwicklung mit einer einzelkern.csv.

Aufruf: python gegenprobe.py einzelkern.csv
Jedes Originalmuster wird getrennt als Produkt ausmultipliziert. Die Zahlen
der Einzelprimzahlen sind die archivierten Summen der beiden Seiten.
"""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from math import fsum, isclose, log, pi, prod, sqrt
from pathlib import Path


PRIMZAHLEN = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83)
SEITEN = {"gross": (12, 12, 47374752), "klein": (-12, 0, 47374753)}


def muster(grundfuehrer):
    def erweitern(start, stellen, fuehrer):
        if fuehrer**2 >= 10**21:
            yield stellen, fuehrer
        for j in range(start, len(PRIMZAHLEN)):
            neu = fuehrer * PRIMZAHLEN[j]
            if neu >= 10**11:
                break
            yield from erweitern(j + 1, stellen + (j,), neu)
    return list(erweitern(0, (), grundfuehrer))


def kontrolliere(zeile, gruppen):
    vorzeichen, verschiebung, n = SEITEN[zeile["seite"]]
    u = [p - 2 for p in PRIMZAHLEN]
    t = [-1 if pow(vorzeichen % p, (p - 1) // 2, p) == 1 else 1 for p in PRIMZAHLEN]
    gemeinsam = prod(a + b for a, b in zip(u, t))
    zsumme = betragssumme = 0
    logsummen = []
    for grundfuehrer, gruppe in gruppen.items():
        vielfach = 1 if grundfuehrer == 4 else 2
        koeffizient = defaultdict(int)
        for stellen, _ in gruppe:
            faktor = gemeinsam // prod(u[j] + t[j] for j in stellen)
            zsumme += vielfach * faktor * prod(u[j] - t[j] for j in stellen)
            # Ein Monom wird durch seinen resultierenden Führer identifiziert.
            monome = [(grundfuehrer, faktor)]
            for j in stellen:
                l = PRIMZAHLEN[j]
                monome = ([(d, -t[j] * v) for d, v in monome]
                          + [(d * l, u[j] * v) for d, v in monome])
            for fuehrer, wert in monome:
                koeffizient[fuehrer] += wert
        betragssumme += vielfach * sum(map(abs, koeffizient.values()))
        logsummen.append(vielfach * fsum(abs(v) * log(d) for d, v in koeffizient.items()))

    l1 = Fraction(betragssumme, zsumme)
    logmoment = fsum(logsummen) / zsumme
    skala = sqrt(10**9 * sqrt(2)) / n
    links, rechts = 10**9 + verschiebung, 2 * 10**9 + verschiebung

    def praefix(grenze):
        lg = log(grenze)
        return sqrt(grenze) * ((1 / (2 * pi) + 3 / lg) * logmoment
                               + 2 * (lg / (8 * pi) + 1 / (4 * pi) + 6 / lg) * float(l1))

    roh = [d for gruppe in gruppen.values() for _, d in gruppe]
    exakte_werte = {
        "n": n, "links_offen": links, "rechts_geschlossen": rechts,
        "muster": len(gruppen[4]) + 2 * len(gruppen[8]),
        "rohfuehrer_min": min(roh), "rohfuehrer_max": max(roh),
        # Beide Integer benutzen das gemeinsame Nennerprodukt aller 21 Faktoren.
        "l1_zaehler": betragssumme, "l1_nenner": zsumme,
    }
    for name, soll in exakte_werte.items():
        if int(zeile[name]) != soll:
            raise ValueError(f"{zeile['seite']}: Abweichung im exakten Feld {name}")
    reelle_werte = {"Z": float(Fraction(zsumme, gemeinsam)), "l1_norm": float(l1),
                    "l1_logfuehrer": logmoment, "skala": skala,
                    "deckel_betrag_T": skala * (praefix(links) + praefix(rechts))}
    for name, soll in reelle_werte.items():
        if not isclose(float(zeile[name]), soll, rel_tol=2e-13, abs_tol=0.0):
            raise ValueError(f"{zeile['seite']}: Abweichung im Feld {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("einzelkern", type=Path)
    args = parser.parse_args()
    with args.einzelkern.open(encoding="utf-8", newline="") as src:
        zeilen = list(csv.DictReader(src))
    if len(zeilen) != 2 or {z["seite"] for z in zeilen} != set(SEITEN):
        raise ValueError("Je eine Zeile für den größeren und den kleineren Endpunkt erwartet.")
    gruppen = {f: muster(f) for f in (4, 8)}
    for zeile in zeilen:
        kontrolliere(zeile, gruppen)
    print("Gegenprobe für beide Endpunkte bestanden.")


if __name__ == "__main__":
    main()
