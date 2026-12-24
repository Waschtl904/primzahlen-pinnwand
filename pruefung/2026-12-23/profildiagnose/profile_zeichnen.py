#!/usr/bin/env python3
"""Gespeicherte Residuen zeichnen. Aufruf: profile_zeichnen.py profile.csv ZIELORDNER."""
import argparse
import csv
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, MultipleLocator

SIDES = (("gross", "Größere Seite", "#176388", "o"),
         ("klein", "Kleinere Seite", "#B24C21", "^"),
         ("mittel", "Seitenmittel", "#252235", "D"))
INK = "#202835"
TEXT = "#475569"
GRID = "#DDE2E5"
MISSING = "#EDF0F1"
HIGHLIGHT = "#F5EDD7"
FOCUS = (-2.1, -1.6, -1.1)


def de(v, digits=1):
    return f"{v:.{digits}f}".replace(".", ",").replace("-", "−")


def signed(v, _):
    return "0" if abs(v) < 1e-8 else ("+" if v > 0 else "") + de(v, 2)


def compact(v):
    return de(v, 0 if v == int(v) else 1)


def load(path):
    groups = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for r in csv.DictReader(stream):
            h, L, side = int(r["h"]), int(r["L"]), r["seite"]
            lower, upper = float(r["logd_von"]), float(r["logd_bis"])
            x = float(r["log10_y"])
            if not math.isclose(x, math.log10(L * math.sqrt(2))-(lower+upper)/2, abs_tol=1e-12):
                raise ValueError(f"Widersprüchliche Klassenmitte bei {r}")
            if lower in groups.setdefault((h, L, side), {}):
                raise ValueError(f"Doppelte Klasse bei {r}")
            groups[h, L, side][lower] = (x, float(r["P_minus_M"]) if r["P_minus_M"] else None,
                                         float(r["S_minus_M"]) if r["S_minus_M"] else None)
    if not groups:
        raise ValueError("Leere Profil-CSV")
    return groups


def point_legend(fig, x=.094, y=.93):
    handles = [Line2D([], [], marker=m, lw=0, markersize=6.5,
                      markerfacecolor=c if side == "mittel" else "none",
                      markeredgecolor=c, label=name) for side, name, c, m in SIDES]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(x, y), frameon=False,
               ncol=3, borderaxespad=0, columnspacing=1.5, handlelength=1, handletextpad=.45,
               labelcolor=INK, fontsize=11)


def style_axis(ax, lim, major):
    ax.set_ylim(-lim, lim)
    ax.yaxis.set_major_locator(MultipleLocator(major))
    ax.yaxis.set_major_formatter(FuncFormatter(signed))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID, lw=.7)
    ax.axhline(0, color="#84939F", lw=1, zorder=1.5)
    ax.tick_params(axis="both", colors=TEXT, labelsize=9.4, length=3)
    ax.spines["left"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)


def series(ax, data, pos, color, marker, join):
    points = sorted((row[0], row[pos]) for row in data.values() if row[pos] is not None)
    if join:
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if math.isclose(x2-x1, .5, abs_tol=1e-8):
                ax.plot((x1, x2), (y1, y2), color=color, alpha=.68, lw=1.05, zorder=2)
    if points:
        # Verschachtelte Symbole halten auch übereinander liegende Seiten erkennbar.
        sizes = {"o": 52, "^": 38, "D": 16}
        ax.scatter(*zip(*points), marker=marker, s=sizes[marker], edgecolors=color,
                   facecolors=color if marker == "D" else "none", linewidths=1, zorder=3)


def top_axis(ax, pts, intervals):
    top = ax.secondary_xaxis("top")
    top.set_xticks([x for x, _ in pts], [(f"[{compact(lo)}; {compact(lo+.5)})"
                                         if intervals else compact(lo)) for _, lo in pts])
    top.spines["top"].set_visible(False)
    top.tick_params(labelsize=8.5, top=False, pad=0, colors=TEXT)


def limits(groups, field, focus=False):
    vals = [abs(row[field]) for table in groups.values() for row in table.values()
            if row[field] is not None and (not focus or round(row[0], 2) in FOCUS)]
    return max(vals, default=0)


def section_label(L):
    return "L = "+f"{L:,}".replace(",", ".")


def pair_page(groups, gap):
    sections = sorted({L for h, L, _ in groups if h == gap})
    lim = max(.1, math.ceil((limits(groups, 1) + .015)*20)/20)
    fig, axes = plt.subplots(len(sections), 1, figsize=(8.6, 12.4), squeeze=False)
    fig.subplots_adjust(left=.11, right=.97, top=.825, bottom=.072, hspace=1.36)
    fig.text(.073, .969, f"Paarprofil für Abstand {gap}", color=INK, weight="bold", fontsize=24)
    fig.text(.075, .941, "P − M   ·   Paarmessung minus Modell, in normierten Profileinheiten",
             color=TEXT, fontsize=11.4)
    point_legend(fig, .073, .927)
    fig.text(.075, .881, "Oben steht die Untergrenze der absoluten Halbdekade in log₁₀ d.",
             color=TEXT, fontsize=10)
    fig.text(.075, .865, "Gelb markiert die relative Klasse −1,60. Jeder Abschnitt umfasst (L, 2L].",
             color=TEXT, fontsize=10)
    # Der Klassenbereich bleibt in allen fünf Abschnitten identisch.
    tick_labels = sorted({round(row[0], 2) for (h, _, _), data in groups.items()
                          if h == gap for row in data.values() if row[1] is not None})
    for i, L in enumerate(sections):
        ax = axes[i, 0]
        anchor = groups[gap, L, "mittel"]
        pts = sorted((x, lo) for lo, (x, p, _) in anchor.items() if p is not None)
        xs = [x for x, _ in pts]
        center = next(x for x in xs if round(x, 2) == -1.6)
        ax.axvspan(center-.07, center+.07, color=HIGHLIGHT, zorder=0)
        style_axis(ax, lim, .15)
        ax.set_xlim(tick_labels[0]-.21, tick_labels[-1]+.21)
        # Exakte x-Koordinaten der Klassen; die aufgedruckten Labels sind gerundet.
        shift = center + 1.6
        ax.set_xticks([x+shift for x in tick_labels], [de(x, 2) for x in tick_labels])
        top_axis(ax, pts, False)
        ax.text(0, 1.30, section_label(L), transform=ax.transAxes,
                color=INK, weight="bold", fontsize=12, ha="left")
        if len(pts) < len(tick_labels):
            ax.text(1, 1.30, f"{len(pts)} gespeicherte Klassen", transform=ax.transAxes,
                    ha="right", fontsize=9.5, color=TEXT)
        for side, _, color, marker in SIDES:
            series(ax, groups[gap, L, side], 1, color, marker, True)
    fig.text(.54, .028, "Relative Klassenmitte log₁₀ y", ha="center", color=INK, fontsize=11)
    return fig


def focus_page(groups):
    sections = sorted({L for h, L, _ in groups if h == 12})
    fig, axes = plt.subplots(len(sections), 2, figsize=(8.6, 12.3), squeeze=False)
    fig.subplots_adjust(top=.785, bottom=.076, left=.10, right=.972, hspace=1.06, wspace=.23)
    fig.text(.068, .970, "Die Klasse −1,60 und ihre Nachbarn", color=INK,
             weight="bold", fontsize=22)
    fig.text(.070, .944, "Abstand 12   ·   Drei benachbarte Klassen desselben Abschnitts", color=TEXT, fontsize=11.3)
    point_legend(fig, .069, .927)
    fig.text(.070, .885, "Über den Punkten steht das absolute Führerband in log₁₀ d. Grau markiert die Lücken.",
             fontsize=10, color=TEXT)
    fig.text(.070, .867, "Ein gemeinsamer Maßstab gilt für beide Spalten und alle Abschnitte (L, 2L].",
             fontsize=10, color=TEXT)
    fig.text(.10, .835, "S − M   ·   Standardisierter Vergleich", weight="bold", color=INK, fontsize=10.4)
    fig.text(.59, .835, "P − M   ·   Paarmessung", weight="bold", color=INK, fontsize=10.4)
    gap_groups = {k: v for k, v in groups.items() if k[0] == 12}
    largest = max(limits(gap_groups, field, focus=True) for field in (1, 2))
    lim = max(.1, math.ceil((largest + .008) * 20) / 20)
    for i, L in enumerate(sections):
        anchors = groups[12, L, "mittel"]
        relevant = {lo: row for lo, row in anchors.items() if round(row[0], 2) in FOCUS}
        pts = sorted((r[0], lo) for lo, r in relevant.items())
        if len(pts) != 3:
            raise ValueError(f"Unvollständige Modellklassen: {L}")
        for j, field in enumerate((2, 1)):
            ax = axes[i, j]
            ax.set_xlim(pts[0][0]-.24, pts[-1][0]+.24)
            ax.set_xticks([x for x, _ in pts], [de(x, 2) for x, _ in pts])
            style_axis(ax, lim, .1)
            top_axis(ax, pts, True)
            if j == 0:
                absent = [x for x, lo in pts if relevant[lo][field] is None]
                for x in absent:
                    ax.axvspan(x-.241, x+.241, color=MISSING, zorder=0)
                if len(absent)==3:
                    ax.text(0.5, .62, "keine S-Werte", ha="center", color=TEXT,
                            transform=ax.transAxes, fontsize=9)
                else:
                    for x in absent:
                        ax.text(x, .62, "fehlt", transform=ax.get_xaxis_transform(),
                                ha="center", color=TEXT, fontsize=8.4)
                ax.text(0, 1.30, section_label(L), transform=ax.transAxes, fontsize=11,
                        ha="left", weight="bold", color=INK)
            for side, _, color, marker in SIDES:
                data = {lo: r for lo, r in groups[12, L, side].items() if round(r[0], 2) in FOCUS}
                series(ax, data, field, color, marker, False)
    fig.text(.54, .039, "Relative Klassenmitte log₁₀ y", ha="center", color=INK, fontsize=11)
    fig.text(.07, .018, "Außerhalb dieser drei Klassen und für Abstand 48 fehlen S-Werte im verglichenen Bestand.",
             color=TEXT, fontsize=8.6)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    args.ziel.mkdir(exist_ok=True, parents=True)
    groups = load(args.profile)
    plt.rcParams.update({"font.family":"DejaVu Sans", "axes.unicode_minus":True,
                         "figure.facecolor":"white", "axes.facecolor":"white",
                         "pdf.fonttype":42})
    charts = [(focus_page(groups), "vergleich_h12"),
              (pair_page(groups, 12), "paarprofil_h12"),
              (pair_page(groups, 48), "paarprofil_h48")]
    with PdfPages(args.ziel/"profilgrafiken.pdf",
                  metadata={"Title":"Primzahlen-Pinnwand · gespeicherte Profile",
                            "CreationDate":None, "ModDate":None}) as pdf:
        for fig, stem in charts:
            fig.savefig(args.ziel/(stem+".png"), dpi=150, facecolor="white")
            pdf.savefig(fig)
            plt.close(fig)


if __name__ == "__main__":
    main()
