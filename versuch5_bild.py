#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: Bild zum Testergebnis (nur Zeichnung, keine neue Rechnung)
============================================================================================

Zeichnet für die sechs Seiten des Tests (Abstände 18, 24, 30; 10⁹ < p ≤ 2·10⁹) den Messwert b je Führerklasse gegen
log10(y), dazu die vorab festgelegte Rechnung, das in Versuch 4 verworfene Modell und −k_erwartet/2.
Liest ergebnis.json und ausgabe/versuch4/modell.json. Ausgabe: ausgabe/versuch5/profil.png
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from zahlenformat import deutsche_achsen

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch5")
PAPIER, TINTE, GRAU, ROT, BLAU, GOLD, GRUEN = "#f6f0e1", "#1f1d1a", "#8a8478", "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
plt.rcParams.update({"font.family": "DejaVu Serif", "text.color": TINTE, "axes.labelcolor": TINTE, "axes.edgecolor": TINTE,
                     "xtick.color": TINTE, "ytick.color": TINTE, "figure.facecolor": PAPIER, "axes.facecolor": PAPIER,
                     "savefig.facecolor": PAPIER})
with open(os.path.join(AUS, "ergebnis.json"), encoding="utf-8") as f:
    E = json.load(f)
with open(os.path.join(HIER, "ausgabe", "versuch4", "modell.json"), encoding="utf-8") as f:
    MODELL4 = {round(m["log_y"], 2): m for m in json.load(f)["modell"]}
SEITEN = [("18_gross", "Abstand 18, größere Zahl"), ("24_gross", "Abstand 24, größere Zahl"), ("30_gross", "Abstand 30, größere Zahl"),
          ("18_klein", "Abstand 18, kleinere Zahl"), ("24_klein", "Abstand 24, kleinere Zahl"), ("30_klein", "Abstand 30, kleinere Zahl")]
UEBERGANG = [0.9, 0.4, -0.1, -0.6, -1.1, -1.6, -2.1, -2.6]

fig, achsen = plt.subplots(2, 3, figsize=(11.69, 8.27), sharex=True, sharey=True)
fig.subplots_adjust(left=0.07, right=0.985, top=0.855, bottom=0.14, wspace=0.05, hspace=0.17)
for ax, (name, titel) in zip(achsen.flat, SEITEN):
    s = E["seiten"][name]
    x = sorted((float(k) for k in s["b"]), reverse=True)
    key = {float(k): k for k in s["b"]}
    b = [s["b"][key[v]] for v in x]
    f = [s["blockfehler"][key[v]] for v in x]
    r = [s["vorhersage"][key[v]] for v in x]
    ax.axvspan(0.65, 0.15, color=GOLD, alpha=0.16, lw=0)
    ax.axhline(0, color=GRAU, lw=0.8)
    ax.axvline(0, color=GRAU, lw=0.8, ls=":")
    ax.plot([2.2, 1.15], [-s["k_erwartet"] / 2] * 2, color=GRUEN, lw=1.5, ls="--", label="−k/2 mit der erwarteten Zahl der Fast-Paare")
    mx = [v for v in UEBERGANG if v in MODELL4]
    ax.plot(mx, [MODELL4[v]["rand"] - s["k"] / 2 * MODELL4[v]["anteil"] for v in mx], "D", ms=5.5, mfc="none", mec=GRAU, mew=1.2,
            label="Modell aus Versuch 4 (dort verworfen)")
    ax.plot(x, r, "-s", color=BLAU, lw=1.0, ms=7.5, mfc="none", mew=1.4, label="Rechnung ohne angepasste Zahlen (vorab festgelegt)")
    ax.errorbar(x, b, yerr=f, fmt="o", ms=4.5, color=ROT, ecolor=ROT, elinewidth=1.1, capsize=2, label="gemessen, Fehler aus 40 Blöcken")
    ax.set_title(titel, fontsize=11.5, loc="left", pad=5)
    ax.text(0.97, 0.045, f"Übergang: Quadratsumme {E['B_seite'][name]:.1f}".replace(".", ",") + " (8 Werte)", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=9.5)
    ax.set_xlim(2.2, -2.95)
    ax.set_ylim(-1.65, 0.85)
    ax.grid(axis="y", color=GRAU, alpha=0.25, lw=0.6)
achsen[0, 0].text(0.72, 0.70, "auffällige\nKlasse", fontsize=9, color="#8a6a1c", ha="right", va="center", linespacing=1.1)
achsen[0, 0].text(-0.08, 0.72, "d = x", fontsize=9.5, color=GRAU, ha="left", va="center")
for ax in achsen[1]:
    ax.set_xlabel("log₁₀ y  mit  y = x/d   (rechts feinere Muster)", fontsize=10)
for ax in achsen[:, 0]:
    ax.set_ylabel("b = Messwert der Führerklasse / E", fontsize=10.5)
griffe, namen = achsen[0, 0].get_legend_handles_labels()
fig.legend(griffe, namen, loc="lower center", ncol=2, frameon=False, fontsize=10, bbox_to_anchor=(0.53, 0.005))
fig.suptitle("Versuch 5: Folgeprobe zum Übergang", fontsize=17, x=0.07, ha="left", y=0.965)
fig.text(0.07, 0.905, "Abstände 18, 24, 30 im Abschnitt 10⁹ < p ≤ 2·10⁹. Die Rechnung lag vor der Zählung fest (Commit 3dbd65e). "
         "Überschlagsrechnung, kein Beweis.", fontsize=10)
deutsche_achsen(fig)
fig.savefig(os.path.join(AUS, "profil.png"), dpi=200)
print("OK – profil.png")
