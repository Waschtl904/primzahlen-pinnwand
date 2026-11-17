#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 4 der Primzahlen-Pinnwand: Bild zum Testergebnis (nur Zeichnung, keine neue Rechnung)
============================================================================================

Zeichnet für die vier Seiten des Tests (Abstände 12 und 36, 10⁹ < p ≤ 2·10⁹) den Messwert b je Führerklasse gegen
log10(y) = log10(x/d), dazu die Vorhersage −k/2 des Fernfelds und das vor dem Test eingefrorene Modell des Übergangs.
Liest bloecke_1e9.json und modell.json. Ausgabe: ausgabe/versuch4/profil.png
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from zahlenformat import deutsche_achsen

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch4")
PAPIER, TINTE, GRAU, ROT, BLAU, GOLD = "#f6f0e1", "#1f1d1a", "#8a8478", "#b8322a", "#2b5d8c", "#c9962b"
plt.rcParams.update({"font.family": "DejaVu Serif", "text.color": TINTE, "axes.labelcolor": TINTE, "axes.edgecolor": TINTE,
                     "xtick.color": TINTE, "ytick.color": TINTE, "figure.facecolor": PAPIER, "axes.facecolor": PAPIER,
                     "savefig.facecolor": PAPIER})
with open(os.path.join(AUS, "modell.json"), encoding="utf-8") as f:
    MODELL = json.load(f)
with open(os.path.join(AUS, "bloecke_1e9.json"), encoding="utf-8") as f:
    T = json.load(f)
with open(os.path.join(AUS, "ergebnis.json"), encoding="utf-8") as f:
    ERGEBNIS = json.load(f)
KANTEN = np.array(T["kanten"])
LOG_X = math.log10(T["lo"] * math.sqrt(2))
LOG_Y = LOG_X - (KANTEN[:-1] + KANTEN[1:]) / 2
SEITEN = [("12_gross", "Abstand 12, größere Zahl"), ("12_klein", "Abstand 12, kleinere Zahl"),
          ("36_klein", "Abstand 36, kleinere Zahl"), ("36_gross", "Abstand 36, größere Zahl (keine Fast-Paare)")]

fig, achsen = plt.subplots(2, 2, figsize=(11.69, 8.27), sharex=True, sharey=True)
fig.subplots_adjust(left=0.075, right=0.985, top=0.855, bottom=0.135, wspace=0.05, hspace=0.17)
for ax, (name, titel) in zip(achsen.flat, SEITEN):
    s = T["seiten"][name]
    n = sum(T["paare"][name.split("_")[0]])
    einheit = n / math.sqrt(10 ** LOG_X)
    saa = np.array(s["summe_a2"])
    b = np.array(s["summe_ac"]).sum(axis=0) / saa / einheit
    fehler = np.sqrt(n / saa) / einheit
    k = s["dK"] / einheit
    wahl = (LOG_Y < 5.2) & (LOG_Y > -2.9)
    ax.axvspan(1.15, 5.2, color=GOLD, alpha=0.10, lw=0)
    ax.axhline(0, color=GRAU, lw=0.8)
    ax.axvline(0, color=GRAU, lw=0.8, ls=":")
    ax.plot([5.2, 1.15], [-k / 2, -k / 2], color=BLAU, lw=1.6, label="Vorhersage −k/2 (Fernfeld)")
    mx = [m["log_y"] for m in MODELL["modell"] if m["log_y"] < MODELL["fern_ab"] - 1e-9]
    my = [m["rand"] - k / 2 * m["anteil"] for m in MODELL["modell"] if m["log_y"] < MODELL["fern_ab"] - 1e-9]
    mt = [math.sqrt(m["kov"][0][0] + (k / 2) ** 2 * m["kov"][1][1] - k * m["kov"][0][1]) for m in MODELL["modell"] if m["log_y"] < MODELL["fern_ab"] - 1e-9]
    ax.errorbar(mx, my, yerr=mt, fmt="s", ms=7, mfc="none", mec=BLAU, ecolor=BLAU, elinewidth=5, alpha=0.45, capsize=0,
                label="Modell des Übergangs mit Toleranz (vorab festgelegt)")
    ax.errorbar(LOG_Y[wahl], b[wahl], yerr=fehler[wahl], fmt="o", ms=4.5, color=ROT, ecolor=ROT, elinewidth=1.1, capsize=2,
                label="gemessen, Fehler im Münzwurf-Modell")
    q = ERGEBNIS["uebergang"][name]["q"]
    ax.set_title(titel, fontsize=11.5, loc="left", pad=5)
    ax.text(0.985, 0.045, f"Übergang: Quadratsumme {q:.1f}".replace(".", ",") + f" – {ERGEBNIS['uebergang'][name]['urteil']}",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=9.5, color=TINTE)
    ax.set_xlim(5.2, -2.95)
    ax.set_ylim(-1.75, 1.0)
    ax.grid(axis="y", color=GRAU, alpha=0.25, lw=0.6)
achsen[0, 0].text(3.2, 0.80, "Fernfeld", fontsize=10, color="#8a6a1c", ha="center")
achsen[0, 0].text(-0.08, 0.80, "d = x", fontsize=10, color=GRAU, ha="left")
for ax in achsen[1]:
    ax.set_xlabel("log₁₀ y  mit  y = x/d      (links grobe Muster, rechts feine)", fontsize=10.5)
for ax in achsen[:, 0]:
    ax.set_ylabel("b = Messwert der Führerklasse / E", fontsize=10.5)
griffe, namen = achsen[0, 0].get_legend_handles_labels()
fig.legend(griffe, namen, loc="lower center", ncol=3, frameon=False, fontsize=10, bbox_to_anchor=(0.53, 0.012))
fig.suptitle("Versuch 4: Wann gilt −K/2?", fontsize=17, x=0.075, ha="left", y=0.965)
fig.text(0.075, 0.905, "Test am ungesehenen Abschnitt 10⁹ < p ≤ 2·10⁹. Vorhersage und Modell stammen aus den alten Daten und lagen vor der Zählung fest.",
         fontsize=10.5, color=TINTE)
deutsche_achsen(fig)
fig.savefig(os.path.join(AUS, "profil.png"), dpi=200)
print("OK – profil.png")
