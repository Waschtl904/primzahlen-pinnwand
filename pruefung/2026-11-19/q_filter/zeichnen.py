#!/usr/bin/env python3
"""Plot saved Q contributions and a saved paired-block measurement contrast.

No prime counting, model fitting, or prediction recomputation is performed.
Run next to beitraege.json and measurement_contrast.json, or pass their paths.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np


ROOT = Path(__file__).resolve().parent
GROUPS = ("00", "10", "01", "11")
LABELS = {
    "00": "5 ∤ Q; 7 ∤ Q",
    "10": "5 | Q; 7 ∤ Q",
    "01": "5 ∤ Q; 7 | Q",
    "11": "5 | Q; 7 | Q",
}
COLORS = {"00": "#637B93", "10": "#B36A3B", "01": "#287F7A", "11": "#91628C"}
MARKERS = {"00": "o", "10": "s", "01": "^", "11": "D"}
PAPER, PANEL, INK, GRID = "#F5F0E4", "#FBF8F0", "#292B2D", "#D6D1C6"
MEASURED, FOCUS = "#B53632", "#EAD8A3"


def decimal(value: float, places: int = 3, signed: bool = False) -> str:
    text = f"{value:+.{places}f}" if signed else f"{value:.{places}f}"
    return text.replace("-", "−").replace(".", ",")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contributions", type=Path, default=ROOT / "beitraege.json")
    parser.add_argument("--measurements", type=Path, default=ROOT / "measurement_contrast.json")
    parser.add_argument("--output", type=Path, default=ROOT)
    args = parser.parse_args()
    data = json.loads(args.contributions.read_text(encoding="utf-8"))
    measured = json.loads(args.measurements.read_text(encoding="utf-8"))
    classes = data["classes"]
    assert len(classes) == 10, "The historical plot contains exactly ten classes."
    assert data["lo"] == measured["lo"] == 1_000_000_000
    assert data["hi"] == measured["hi"] == 2_000_000_000
    assert data["contrast"] == "h12 minus h6"
    assert measured["blocks"] == 40

    x = np.array([c["log_y_exact"] for c in classes])
    components = {g: np.array([c["difference"]["groups"][g] for c in classes]) for g in GROUPS}
    total = np.array([c["difference"]["total"] for c in classes])
    assert np.allclose(sum(components.values()), total, atol=2e-14, rtol=0)
    focus_index = next(i for i, c in enumerate(classes) if c["von"] == 8.5 and c["bis"] == 9.0)
    focus = classes[focus_index]
    row = next(r for r in measured["rows"] if r["d_exponent_low"] == 8.5 and r["d_exponent_high"] == 9.0)
    assert abs(row["historical_model_difference"] - total[focus_index]) < 2e-14
    observed, se = row["difference_12_minus_6"], row["difference_block_se"]

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 12,
        "axes.edgecolor": INK, "axes.labelcolor": INK,
        "text.color": INK, "xtick.color": INK, "ytick.color": INK,
        "axes.linewidth": 0.9, "mathtext.fontset": "dejavusans",
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.facecolor": PAPER,
    })
    # A3 landscape; all plotted objects remain vectors in the PDF.
    fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4), facecolor=PAPER)
    left = fig.add_axes([0.075, 0.310, 0.490, 0.450], facecolor=PANEL)
    right = fig.add_axes([0.715, 0.310, 0.240, 0.450], facecolor=PANEL)

    fig.text(0.075, 0.947, "PRIMZAHLEN-PINNWAND  ·  ANALYSE 19.11.2026", fontsize=11, color="#706A5D")
    fig.text(0.075, 0.898, "Profildifferenz: Abstand 12 minus Abstand 6", fontsize=27,
             fontfamily="DejaVu Serif")
    fig.text(0.075, 0.855, "Größere Zahl  ·  10⁹ < p ≤ 2·10⁹  ·  bestehende Erkundungsdaten", fontsize=15)

    left.set_title("A  ·  Zehn Führerklassen", loc="left", pad=17, fontsize=17, fontweight="semibold")
    right.set_title("B  ·  Auffällige Klasse", loc="left", pad=17, fontsize=17, fontweight="semibold")
    left.axvspan(x[focus_index] - 0.25, x[focus_index] + 0.25, color=FOCUS, alpha=0.64, zorder=0)
    left.axhline(0, color="#8D8A83", linewidth=1.0, zorder=1)
    left.axvline(0, color="#8D8A83", linewidth=0.9, linestyle=(0, (2, 3)), zorder=1)
    left.text(0.04, 0.555, "d = x", fontsize=11, color="#777367", ha="left", va="top")
    left.text(x[focus_index], 0.555, "Fokus", ha="center", va="top", fontsize=11, color="#8A6823")
    handles = []
    for g in GROUPS:
        line, = left.plot(x, components[g], color=COLORS[g], marker=MARKERS[g], markersize=5.2,
                          linewidth=1.8, label=LABELS[g], zorder=3)
        handles.append(line)
    line, = left.plot(x, total, color=INK, marker="o", markersize=5.7,
                      linewidth=2.55, label="Summe aller Q-Gruppen", zorder=4)
    handles.append(line)
    left.scatter([x[focus_index]], [total[focus_index]], s=88, facecolor=PANEL,
                 edgecolor=INK, linewidth=1.8, zorder=5)
    left.annotate(decimal(total[focus_index]), (x[focus_index], total[focus_index]),
                  xytext=(0, -24), textcoords="offset points", fontsize=12,
                  fontweight="semibold", ha="center", va="top")
    left.set_xlim(2.15, -2.85)
    left.set_ylim(-1.01, 0.62)
    left.set_xticks([2, 1, 0, -1, -2])
    left.yaxis.set_major_locator(MultipleLocator(0.25))
    left.yaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(v, 2)))
    left.xaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(v, 0)))
    left.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    left.set_xlabel("log₁₀ y mit y = x/d\nlinks gröbere, rechts feinere Muster", labelpad=13, fontsize=12)
    left.set_ylabel("Δb = b₁₂ − b₆", labelpad=11, fontsize=15)
    left.spines[["top", "right"]].set_visible(False)

    ypos = [5.0, 4.0, 3.0, 2.0]
    for g, y in zip(GROUPS, ypos):
        value = components[g][focus_index]
        right.barh(y, value, height=0.51, color=COLORS[g], zorder=3)
        right.text(0.335, y, decimal(value, signed=True), ha="right", va="center", fontsize=12)
    right.axhline(1.25, color=GRID, linewidth=1.0)
    right.axvline(0, color="#8D8A83", linewidth=1.0)
    right.scatter([total[focus_index]], [0.45], marker="D", color=INK, s=65, zorder=4)
    right.text(0.335, 0.45, decimal(total[focus_index]), ha="right", va="center", fontsize=12, fontweight="semibold")
    right.errorbar([observed], [-0.65], xerr=[se], fmt="o", color=MEASURED,
                   markersize=7.0, linewidth=1.6, capsize=5, zorder=4)
    right.text(0.335, -0.65, decimal(observed), ha="right", va="center", fontsize=12, color=MEASURED, fontweight="semibold")
    right.text(0.335, -1.06, "± " + decimal(se), ha="right", va="center", fontsize=11, color=MEASURED)
    right.set_yticks(ypos + [0.45, -0.65], [LABELS[g] for g in GROUPS] + ["Gesamtmodell", "Messdifferenz"])
    right.tick_params(axis="y", length=0, pad=10, labelsize=12)
    right.set_xlim(-1.04, 0.36)
    right.set_ylim(-1.65, 6.03)
    right.set_xticks([-1, -0.5, 0])
    right.xaxis.set_major_formatter(FuncFormatter(lambda v, _: decimal(v, 1)))
    right.set_xlabel("Δb", labelpad=13, fontsize=15)
    right.text(0.01, 0.985, "$10^{8{,}5} \\leq d < 10^9$\nlog₁₀ y ≈ 0,40", transform=right.transAxes,
               ha="left", va="top", fontsize=12, color="#706A5D")
    right.spines[["top", "right", "left"]].set_visible(False)
    right.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)

    fig.legend(handles=handles, labels=[h.get_label() for h in handles],
               loc="upper left", bbox_to_anchor=(0.069, 0.232), ncol=3,
               frameon=False, fontsize=12, columnspacing=2.2, handlelength=2.6,
               borderaxespad=0.0, labelspacing=1.1)
    fig.text(0.075, 0.128,
             "Q-Gruppen bezeichnen die Teilbarkeit der Überlagerungsterme; zusammengesetzte Q sind eingeschlossen.",
             fontsize=11, color="#625E55")
    fig.text(0.075, 0.098,
             "Nachträgliche Zerlegung des eingefrorenen Modells. Keine neue Zählung und kein neuer Vorhersagetest.",
             fontsize=11, color="#625E55")
    fig.text(0.075, 0.068,
             "Messfehler: gemeinsamer Standardfehler aus 40 Blöcken; numerische Modellunsicherheit nicht eingezeichnet.",
             fontsize=11, color="#625E55")
    fig.text(0.075, 0.032,
             "Quellen: beitraege.json · measurement_contrast.json · Modellstand 2666c8a", fontsize=9, color="#827C70")

    args.output.mkdir(parents=True, exist_ok=True)
    prefix = args.output / "Q_Filter_12_minus_6"
    fig.savefig(prefix.with_suffix(".png"), dpi=200)
    fig.savefig(prefix.with_suffix(".pdf"), metadata={
        "Title": "Profildifferenz: Abstand 12 minus Abstand 6",
        "Subject": "Nachträgliche Zerlegung der bestehenden Versuch-5-Vorhersage nach Q-Teilbarkeit",
        "Author": "Primzahlen-Pinnwand / ChatGPT-Codex Gegenprüfung",
        "Keywords": "Primzahlen, Q-Filter, Modellzerlegung, gemeinsame Blockfehler",
    })
    plt.close(fig)
    print(json.dumps({
        "png": str(prefix.with_suffix(".png")),
        "pdf": str(prefix.with_suffix(".pdf")),
        "classes": len(classes),
        "focus_model": float(total[focus_index]),
        "focus_observed": observed,
        "focus_block_se": se,
        "reconstruction_max_abs": float(np.max(np.abs(sum(components.values()) - total))),
    }, indent=2))


if __name__ == "__main__":
    main()
