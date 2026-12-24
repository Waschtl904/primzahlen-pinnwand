#!/usr/bin/env python3
"""Drei relative Klassen je Abschnitt mit gemeinsamer Wertachse zeichnen."""
import argparse
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator


ABSCHNITTE = (
    ("1e9", "1 bis 2 Milliarden", (11.0, 10.5, 10.0), (114893, 92358, 72657)),
    ("3e9", "3,16 bis 6,32 Milliarden", (11.5, 11.0, 10.5), (140795, 114893, 92358)),
)
SEITEN = (
    ("gross", "Größerer Endpunkt", "#196F82", "o", "-"),
    ("klein", "Kleinerer Endpunkt", "#B3481D", "^", "-"),
    ("mittel", "Seitenmittel", "#38364B", "D", "--"),
)


def deutsch(wert):
    return f"{wert:.2f}".replace("-", "−").replace(".", ",")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("bild", type=Path)
    args = parser.parse_args()
    with args.profile.open(newline="", encoding="utf-8-sig") as src:
        rows = list(csv.DictReader(src))
    data = {(r["abschnitt"], r["seite"]): r for r in rows}
    if len(data) != 6 or len(rows) != 6:
        raise ValueError("Sechs verschiedene Abschnitts- und Seitenprofile erwartet")
    fig, axes = plt.subplots(2, 1, figsize=(7.1, 7.7), sharey=True)
    fig.subplots_adjust(left=.15, right=.95, top=.785, bottom=.125, hspace=1.0)
    fig.text(.075, .948, "Hat die Klasse −1,60 ein lokales Maximum?", size=18, weight="bold")
    fig.text(.077, .904, "Abstand 12  ·  Standardisierter Einzelprimzahlvergleich minus Modell (S − M)",
             size=10.4, color="#425464")
    fields = ("R_links", "R_mitte", "R_rechts")
    for ax, (tag, name, band_unten, anzahl) in zip(axes, ABSCHNITTE):
        lo = int(data[tag, "mittel"]["untergrenze"])
        xs = [math.log10(lo * math.sqrt(2)) - (k + .25) for k in band_unten]
        ax.axhline(0, color="#73828C", linewidth=1)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#E1E5E8")
        for side, label, color, mark, line in SEITEN:
            ax.plot(xs, [float(data[tag, side][f]) for f in fields],
                    color=color, label=label, marker=mark, linestyle=line,
                    markersize=6.5, linewidth=1.55)
        kernel = [f"{n:,}".replace(",", ".") for n in anzahl]
        ax.set_xticks(xs, [f"{deutsch(x)}\n{k} Muster" for x, k in zip(xs, kernel)])
        ax.margins(x=.11, y=.12)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: deutsch(y)))
        ax.set_ylabel("S − M")
        ax.set_title(name, loc="left", fontsize=13, weight="bold", pad=10)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#9EA9AF")
        ax.tick_params(length=0, pad=5, labelsize=10)
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, ncols=3, loc="upper left", bbox_to_anchor=(.063,.881),
               frameon=False, handlelength=2.2, columnspacing=1.2, fontsize=9.7)
    fig.text(.55, .023, "Relative Klassenmitte log₁₀ y und Zahl der Muster im absoluten Kern",
             ha="center", color="#425464", size=9.3)
    fig.savefig(args.bild, dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
