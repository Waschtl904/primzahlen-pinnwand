#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5: Erkundung – Zusammenfassung des Vergleichs Rechnung gegen bekannte Daten (ERKUNDUNG, KEIN TEST)
=========================================================================================================

Liest ausgabe/versuch5/theorie_<NAME>.json (versuch5_erkunden.py) und die Zähldateien erkundung_*.npz, schreibt erkundung.md.

Abweichung in Fehlereinheiten: z = (gemessen − Rechnung) / √(Fehler² + TOLERANZ²); Fehler aus den Zählblöcken, wo vorhanden.
Die Rechnung benutzt den Erwartungswert der Zahl der Fast-Paare (k_erwartet). Zum Vergleich wird auch die Lesart gerechnet,
in der die tatsächliche Zahl zählt:  b = Rechnung − λ·(k_tatsächlich − k_erwartet)/2  mit λ = 1.
"""
import json
import math
import os

import numpy as np

import versuch5_theorie as th
from versuch5_lesen import AUS, SEITEN, Abschnitt

TOLERANZ = 0.02                                          # Rechengenauigkeit der Vorhersage (Stichprobe der Muster, Abbruch der Reihen)
UEBERGANG = (0.90, 0.40, -0.10, -0.60, -1.10, -1.60, -2.10, -2.60)
RAND = (1.90, 1.40)
REIHENFOLGE = ["alt_1e8", "alt_1e9", "alt_1e10", "alt_1e11", "erkundung_1e8", "erkundung_3e8", "erkundung_1e9", "erkundung_3e9"]
TITEL = {"alt_1e8": "Versuch 4, (10⁸, 2·10⁸]", "alt_1e9": "Versuch 4, (10⁹, 2·10⁹]", "alt_1e10": "Versuch 4, (10¹⁰, 2·10¹⁰]",
         "alt_1e11": "Versuch 4, (10¹¹, 2·10¹¹]", "erkundung_1e8": "(10⁸, 2·10⁸]", "erkundung_3e8": "(10^8,5, 2·10^8,5]",
         "erkundung_1e9": "(10⁹, 2·10⁹]", "erkundung_3e9": "(10^9,5, 2·10^9,5]"}


def de(v, stellen=2):
    text = f"{abs(v):,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 and float(f"{v:.{stellen}f}") != 0 else "") + text


def seitenname(n):
    return "alle Primzahlen" if n == "prim" else n.replace("_gross", ", größere").replace("_klein", ", kleinere")


K_ERW = {}


def k_erwartet(h, seite):
    if (h, seite) not in K_ERW:
        K_ERW[h, seite] = th.erwartetes_k(h, seite)
    return K_ERW[h, seite]


def lade(name):
    with open(os.path.join(AUS, f"theorie_{name}.json"), encoding="utf-8") as f:
        d = json.load(f)
    log_y = [k["log_y"] for k in d["klassen"]]
    for n, s in d["seiten"].items():
        s["k_erwartet"] = k_erwartet(s["h"], s["seite"])
        s["sigma_fehler"] = [bf if bf is not None else f for bf, f in zip(s["blockfehler"], s["fehler"])]
    return d, log_y


def quadratsumme(s, log_y, klassen, soll=None, toleranz=TOLERANZ):
    """Quadratsumme der Abweichungen einer Seite über die genannten Klassen. soll(s, j): Vergleichswert; ohne Angabe die Rechnung."""
    q = 0.0
    for ly in klassen:
        j = log_y.index(ly)
        wert = s["theorie"][j] if soll is None else soll(s, j)
        q += (s["b"][j] - wert) ** 2 / (s["sigma_fehler"][j] ** 2 + toleranz ** 2)
    return q


def blockfehler(beitrag, anteil):
    nb = len(anteil)
    rest = beitrag - beitrag.sum() * anteil
    return math.sqrt(nb / (nb - 1) * float((rest ** 2).sum()))


if __name__ == "__main__":
    alle = {name: lade(name) for name in REIHENFOLGE if os.path.exists(os.path.join(AUS, f"theorie_{name}.json"))}
    mit_tatsaechlich = lambda s, j: s["theorie"][j] - (s["k"] - s["k_erwartet"]) / 2
    text = ["# Versuch 5: Erkundung – eine Rechnung ohne freie Parameter für den Übergang", "",
            "Erkundung, kein Test: Alle Zählungen hier lagen vor, als die Rechnung aufgestellt und geprüft wurde. Die Abstände 18, 24 und 30 "
            "kommen nicht vor. Erzeugt von `versuch5_erkunden.py` und `versuch5_erkundung_md.py`; die Rechnung steht in `versuch5_theorie.py`, "
            "ihre Herleitung in `herleitung.md`.", "",
            "Größen wie in Versuch 4: y = x/d, E = N/√x, b = Messwert einer Führerklasse / E, k = ΔK/E. "
            f"Abweichung z = (gemessen − Rechnung) / √(Fehler² + {de(TOLERANZ)}²); der Fehler stammt aus den Zählblöcken, bei den Daten aus Versuch 4 "
            "aus dem Münzwurf-Modell (dort liegen keine Blöcke vor; bei den Primzahlen ist es die Streuung über die Muster).", "",
            "## 1. Übergang: Quadratsummen über die 8 Klassen mit log₁₀ y von 0,90 bis −2,60", "",
            "| Daten | Seiten | Werte | gegen die Rechnung | Rechnung mit der tatsächlichen Zahl der Fast-Paare (λ = 1) | gegen „−k/2 überall“ | gegen „b = 0“ |",
            "|---|---|---|---|---|---|---|"]
    for name, (d, log_y) in alle.items():
        seiten = d["seiten"]
        text.append(f"| {TITEL[name]}{': Abstände 2, 4, 6, alle Primzahlen' if name.startswith('alt') else ', 11 Abstände'} | {len(seiten)} | {8 * len(seiten)} | "
                    f"**{de(sum(quadratsumme(s, log_y, UEBERGANG) for s in seiten.values()), 1)}** | "
                    f"{de(sum(quadratsumme(s, log_y, UEBERGANG, mit_tatsaechlich) for s in seiten.values()), 1)} | "
                    f"{de(sum(quadratsumme(s, log_y, UEBERGANG, lambda s, j: -s['k'] / 2, 0) for s in seiten.values()), 1)} | "
                    f"{de(sum(quadratsumme(s, log_y, UEBERGANG, lambda s, j: 0.0, 0) for s in seiten.values()), 1)} |")
    text += ["", "Die Seiten eines Abschnitts stammen aus denselben Primzahlen und sind nicht unabhängig; die Abschnitte (10⁸, 2·10⁸] und (10⁹, 2·10⁹] kommen "
             "für Abstand 6 doppelt vor. Die Quadratsummen sind deshalb Anhaltswerte, keine geeichten Prüfgrößen.", "",
             "## 2. Rand des Fernfelds: Klassen mit log₁₀ y = 1,90 und 1,40", "",
             "Hier sagt die Rechnung noch Abweichungen von −k/2 voraus (Schieflagen mit Q zwischen etwa 10 und 300).", "",
             "| Daten | Werte | Quadratsumme gegen die Rechnung | gegen −k_erwartet/2 | gegen −k_tatsächlich/2 |", "|---|---|---|---|---|"]
    for name, (d, log_y) in alle.items():
        seiten = d["seiten"]
        text.append(f"| {TITEL[name]} | {2 * len(seiten)} | **{de(sum(quadratsumme(s, log_y, RAND) for s in seiten.values()), 1)}** | "
                    f"{de(sum(quadratsumme(s, log_y, RAND, lambda s, j: -s['k_erwartet'] / 2, 0) for s in seiten.values()), 1)} | "
                    f"{de(sum(quadratsumme(s, log_y, RAND, lambda s, j: -s['k'] / 2, 0) for s in seiten.values()), 1)} |")
    # ------------------------------------------------------------ 3. Zählt die tatsächliche oder die erwartete Zahl der Fast-Paare?
    neu = {n: v for n, v in alle.items() if n.startswith("erkundung")}
    text += ["", "## 3. Zählt die tatsächliche oder die erwartete Zahl der Fast-Paare?", "",
             "Ansatz b = Rechnung − λ·(k_tatsächlich − k_erwartet)/2. λ = 1 hieße: Jedes tatsächlich vorhandene Fast-Paar zählt. λ = 0 hieße: "
             "Es zählt nur die Dichte der Fast-Paare (ihr Erwartungswert). Ausgleichsrechnung über die vier neuen Abschnitte, 21 Seiten mit Fast-Paaren je Abschnitt.", "",
             "| log₁₀ y | λ | Fehler |", "|---|---|---|"]
    for ly in RAND + UEBERGANG:
        zaehler = nenner = 0.0
        for d, log_y in neu.values():
            j = log_y.index(ly)
            for s in d["seiten"].values():
                if s["k_erwartet"] == 0:
                    continue
                w = 1 / (s["sigma_fehler"][j] ** 2 + TOLERANZ ** 2)
                hebel = -(s["k"] - s["k_erwartet"]) / 2
                zaehler += w * hebel * (s["b"][j] - s["theorie"][j])
                nenner += w * hebel ** 2
        text.append(f"| {de(ly)} | {de(zaehler / nenner)} | {de(1 / math.sqrt(nenner))} |")
    for grenze, titel in ((1.4, "Fernfeld wie in Versuch 4 (log₁₀ y ab 1,40; gegen −k/2, ohne die Rechnung)"), (2.4, "tiefes Fernfeld (log₁₀ y ab 2,40; gegen −k/2)")):
        zaehler = nenner = q_tat = q_erw = 0.0
        anzahl = 0
        for name in neu:
            A = Abschnitt(name)
            fern = A.log_y >= grenze - 1e-9
            for h in A.abstaende:
                for s in SEITEN:
                    m = A.seite(h, s)
                    ke = k_erwartet(h, s)
                    w = 1 / m["fehler"][fern] ** 2
                    block = (m["b_block"][:, fern] * w).sum(axis=1) / w.sum()
                    wert, fehler = float(block.sum()), blockfehler(block, m["anteil_block"])
                    q_tat += ((wert + m["k"] / 2) / fehler) ** 2
                    q_erw += ((wert + ke / 2) / fehler) ** 2
                    anzahl += 1
                    if ke:
                        hebel = -(m["k"] - ke) / 2
                        zaehler += hebel * (wert + ke / 2) / fehler ** 2
                        nenner += hebel ** 2 / fehler ** 2
        text.append(f"| {titel} | {de(zaehler / nenner)} | {de(1 / math.sqrt(nenner))} |")
        text.append(f"| … Quadratsumme der {anzahl} Seiten gegen −k_tatsächlich/2: {de(q_tat, 1)}; gegen −k_erwartet/2: {de(q_erw, 1)} | | |")
    text += ["", "## 4. Einzelwerte", ""]
    for name, (d, log_y) in alle.items():
        seiten = d["seiten"]
        text += [f"### {TITEL[name]}", "", "Je Seite: Quadratsumme über die 8 Klassen des Übergangs, dann Rechnung / **gemessen** ± Fehler je Klasse.", "",
                 "| Seite | k | k erwartet | Quadratsumme | " + " | ".join(f"log₁₀ y = {de(ly)}" for ly in log_y) + " |", "|---|---|---|---|" + "---|" * len(log_y)]
        for n, s in seiten.items():
            text.append(f"| {seitenname(n)} | {de(s['k'])} | {de(s['k_erwartet'])} | {de(quadratsumme(s, log_y, UEBERGANG), 1)} | "
                        + " | ".join(f"{de(s['theorie'][j])} / **{de(s['b'][j])}** ± {de(s['sigma_fehler'][j])}" for j in range(len(log_y))) + " |")
        text.append("")
    with open(os.path.join(AUS, "erkundung.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(text))
    print("\n".join(text[:text.index("## 4. Einzelwerte")]))
