#!/usr/bin/env python3
"""Zeichnet sechs Potenzbilder der zu 360 teilerfremden Restklassen."""
import argparse
from collections import Counter
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Circle


MODUL = 360
EXPONENTEN = (1, 2, 3, 4, 6, 12)
TINTE = "#172F3A"
PETROL = "#006C76"
KUPFER = "#BD491A"
TEXT = "#475C66"
RASTER = "#CAD6DA"


def punkt(rest, radius=1):
    winkel = math.tau * rest / MODUL
    return radius * math.cos(winkel), radius * math.sin(winkel)


def zeichne_rad(achse, k, treffer):
    achse.set_aspect("equal")
    achse.set(xlim=(-1.38, 1.38), ylim=(-1.24, 1.24))
    achse.set_axis_off()
    achse.add_patch(Circle((0, 0), 1, fill=False, lw=0.85, ec=RASTER, zorder=1))
    for r in range(0, MODUL, 30):
        x1, y1 = punkt(r, 1.02)
        x2, y2 = punkt(r, 1.067 if r % 90 == 0 else 1.045)
        achse.plot([x1, x2], [y1, y2], lw=0.9, color=RASTER, zorder=0)
        if r % 90 == 0:
            achse.text(*punkt(r, 1.16), str(r), color=TEXT, ha="center",
                       va="center", size=8.3)

    if k == 2:
        # Die beiden Bahnen sind jeweils um 120 Grad rotationssymmetrisch.
        for start, stil in ((1, "-"), (49, "--")):
            ecken = [(start + d) % MODUL for d in (0, 120, 240, 360)]
            if not set(ecken).issubset(treffer):
                raise ValueError("Unerwartete Quadratreste")
            xs, ys = zip(*(punkt(r) for r in ecken))
            achse.plot(xs, ys, color="#91ABB0", ls=stil, lw=0.8, zorder=0)

    groesse = 7 if len(treffer) > 40 else (11 if len(treffer) > 8 else 36)
    for r in sorted(treffer):
        farbe = KUPFER if r == 1 else PETROL
        achse.scatter(*punkt(r), s=groesse, color=farbe, linewidths=0, zorder=3)
        if len(treffer) <= 6:
            achse.text(*punkt(r, 0.76), str(r), color=farbe, ha="center", va="center",
                       size=10.4, weight="bold",
                       bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.3})
    achse.text(0, 0, f"k = {k}", color=TINTE, size=17.8, weight="bold",
               ha="center", va="center")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bild", type=Path)
    ziel = parser.parse_args().bild
    einheiten = [a for a in range(MODUL) if math.gcd(a, MODUL) == 1]
    fig = plt.figure(figsize=(7.1, 9.9), facecolor="white")
    fig.text(0.066, 0.953, "Potenzen auf dem 360er-Rad", color=TINTE, size=22,
             weight="bold")
    fig.text(0.069, 0.919, "Jeder Punkt zeigt einen erreichbaren Rest von aᵏ.",
             color=TEXT, size=11.2)
    fig.text(0.069, 0.893, "Die 96 Startreste sind teilerfremd zu 360. Rest 1 ist orange.",
             color=TEXT, size=10.3)

    for index, k in enumerate(EXPONENTEN):
        ziele = Counter(pow(a, k, MODUL) for a in einheiten)
        vielfachheiten = set(ziele.values())
        if len(vielfachheiten) != 1:
            raise ValueError(f"Unterschiedliche Belegungen bei k={k}")
        belegung, = vielfachheiten
        zeile, spalte = divmod(index, 2)
        links = 0.051 + spalte * 0.478
        unten = 0.66 - zeile * 0.281
        achse = fig.add_axes((links, unten, 0.42, 0.211))
        zeichne_rad(achse, k, ziele)
        punktwort = "Punkt" if len(ziele) == 1 else "Punkte"
        restwort = "Startrest" if belegung == 1 else "Startreste"
        fig.text(links+0.21, unten-0.017,
                 f"{len(ziele)} {punktwort} · je {belegung} {restwort}",
                 color=TINTE, size=10.2, ha="center", weight="bold")
    fig.text(0.5, 0.039, "Wie im Gradkreisblatt liegt 0 rechts. Die Reste wachsen gegen den Uhrzeigersinn.",
             fontsize=10, color=TEXT, ha="center")
    fig.text(0.5, 0.017, "Bei k = 2 verbinden die Linien die Ecken der beiden gleichseitigen Dreiecke.",
             fontsize=9.6, color=TEXT, ha="center")
    fig.savefig(ziel, dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
