#!/usr/bin/env python3
"""Drei Gewichtungen je Endpunktseite aus profile.csv zeichnen."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter


def zahl(wert, _=None):
    return f"{wert:.2f}".replace(".", ",").replace("-", "−")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("bild", type=Path)
    args = parser.parse_args()
    with args.profile.open(encoding="utf-8-sig", newline="") as src:
        rows = list(csv.DictReader(src))
    fig, axes = plt.subplots(2, 1, figsize=(7.1, 7.2), sharey=True)
    fig.subplots_adjust(left=.15, right=.95, top=.78, bottom=.12, hspace=.65)
    fig.text(.087, .944, "Welche Zellgewichtung ergibt die Spitze?", fontsize=19, weight="bold")
    fig.text(.09, .904, "Abstand 12  ·  1 bis 2 Milliarden  ·  Zellmittel bei jeder Gewichtung festgehalten",
             fontsize=10.6, color="#485768")
    for ax, side, title in zip(axes, ("gross", "klein"), ("Größerer Endpunkt", "Kleinerer Endpunkt")):
        data = sorted((r for r in rows if r["seite"] == side), key=lambda r: float(r["klasse_y"]))
        xs = [float(r["klasse_y"]) for r in data]
        if xs != [-2.1, -1.6, -1.1]:
            raise ValueError(f"Unvollständige Klassen für {side}")
        ax.axhline(0, color="#9FA9AE", lw=1)
        ax.plot(xs, [float(r["alle_minus_M"]) for r in data], "--s", lw=1.7,
                markersize=5, color="#686880", label="Alle Einzelprimzahlen")
        ax.plot(xs, [float(r["maske_minus_M"]) for r in data], "-o", lw=2,
                markersize=9, markerfacecolor="white", markeredgewidth=1.4,
                color="#197472", label="Zulässige Partnerreste")
        ax.plot(xs, [float(r["S_minus_M"]) for r in data], "D", markersize=4.8,
                color="#AD541B", label="Paarhäufigkeiten")
        ax.set_xlim(-2.2,-1.0)
        ax.set_xticks(xs, [zahl(x) for x in xs])
        ax.set_title(title, fontsize=12, weight="bold", loc="left")
        ax.set_ylabel("Rest nach Modellabzug", color="#3F4A55", fontsize=9.4)
        ax.set_axisbelow(True)
        ax.set_ylim(-.052, .117)
        ax.yaxis.set_major_locator(FixedLocator([-.04, 0, .04, .08, .10]))
        ax.yaxis.set_major_formatter(FuncFormatter(zahl))
        ax.grid(axis="y", color="#E4E7EB")
        ax.spines[["left", "top", "right"]].set_visible(False)
        ax.spines["bottom"].set_color("#C6CED1")
        ax.tick_params(length=0, pad=5, labelsize=10)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper left", bbox_to_anchor=(.075,.883),
               ncols=3, frameon=False, handlelength=1.8, columnspacing=1.2, fontsize=9.2)
    fig.text(.55, .045, "Relative Klassenmitte log₁₀ y (gerundet)", ha="center", fontsize=10)
    fig.savefig(args.bild, dpi=145, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
