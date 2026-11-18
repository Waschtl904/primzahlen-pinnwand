#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 4 der Primzahlen-Pinnwand: Nachlese zum Test (nachträglich, nicht vorab festgelegt)
==========================================================================================

Geschrieben NACH dem Test, als das Ergebnis schon bekannt war. Alles hier ist Erkundung und entscheidet nichts.
Liest bloecke_1e9.json (Test, Abstände 12 und 36), probe_h6/bloecke_1e9.json (Abstand 6, derselbe Abschnitt, alte Daten)
und modell.json. Schreibt ausgabe/versuch4/nachlese.md.

1. Wo liegt die Nullseite 36 (größere Zahl) neben dem Modell? Abweichung je Führerklasse.
2. Trägt der Fehler im Münzwurf-Modell im Übergang? Vergleich mit dem Fehler aus der Streuung der 40 Zählblöcke.
3. Hängt b im Übergang nur von y und k ab? Sechs Seiten desselben Abschnitts (h = 6, 12, 36), je Klasse eine Gerade in k.
"""
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch4")
with open(os.path.join(AUS, "modell.json"), encoding="utf-8") as f:
    MODELL = json.load(f)
with open(os.path.join(AUS, "bloecke_1e9.json"), encoding="utf-8") as f:
    TEST = json.load(f)
with open(os.path.join(AUS, "probe_h6", "bloecke_1e9.json"), encoding="utf-8") as f:
    PROBE = json.load(f)
KANTEN = np.array(TEST["kanten"])
LOG_X = math.log10(TEST["lo"] * math.sqrt(2))
LOG_Y = LOG_X - (KANTEN[:-1] + KANTEN[1:]) / 2
UEBERGANG = {round(m["log_y"], 2): m for m in MODELL["modell"] if m["log_y"] < MODELL["fern_ab"] - 1e-9}
KLASSEN = [j for j in range(len(LOG_Y)) if round(float(LOG_Y[j]), 2) in UEBERGANG]
NB = TEST["bloecke"]
NAME = {"6_klein": "6, kleinere", "6_gross": "6, größere", "36_gross": "36, größere", "36_klein": "36, kleinere",
        "12_klein": "12, kleinere", "12_gross": "12, größere"}


def de(v, stellen=2):
    text = f"{abs(v):,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 and float(f"{v:.{stellen}f}") != 0 else "") + text


def seite(daten, name):
    s = daten["seiten"][name]
    n = int(sum(daten["paare"][name.split("_")[0]]))
    einheit = n / math.sqrt(10 ** LOG_X)
    saa = np.array(s["summe_a2"])
    b_block = np.array(s["summe_ac"]) / saa / einheit
    b = b_block.sum(axis=0)
    rest = b_block - b / NB                              # Streuung der Blöcke um gleiche Anteile
    return dict(k=s["dK"] / einheit, b=b, fehler=np.sqrt(n / saa) / einheit,
                blockfehler=np.sqrt(NB / (NB - 1) * (rest ** 2).sum(axis=0)))


S = {name: seite(PROBE if name.startswith("6_") else TEST, name) for name in NAME}

text = ["# Versuch 4: Nachlese zum Test (nachträglich, nicht vorab festgelegt)", "",
        "Geschrieben nach dem Test. Alles hier ist Erkundung an schon gesehenen Daten und entscheidet nichts. "
        "Erzeugt von `versuch4_nachlese.py`.", "",
        "## 1. Wo liegt die Nullseite (Abstand 36, größere Zahl) neben dem Modell?", "",
        "| log₁₀ y | Modell (nur Rand, weil k = 0) | gemessen | Abweichung in Fehlereinheiten | Beitrag zur Quadratsumme |", "|---|---|---|---|---|"]
summe = summe_block = 0.0
for j in KLASSEN:
    m = UEBERGANG[round(float(LOG_Y[j]), 2)]
    s = S["36_gross"]
    z = (s["b"][j] - m["rand"]) / math.sqrt(s["fehler"][j] ** 2 + m["kov"][0][0])
    summe += z * z
    summe_block += (s["b"][j] - m["rand"]) ** 2 / (s["blockfehler"][j] ** 2 + m["kov"][0][0])
    if round(float(LOG_Y[j]), 2) == 0.40:
        beitrag_040 = z * z
    text.append(f"| {de(LOG_Y[j])} | {de(m['rand'])} ± {de(math.sqrt(m['kov'][0][0]))} | {de(s['b'][j])} ± {de(s['fehler'][j])} | {de(z, 1)} | {de(z * z, 1)} |")
text += [f"| Summe | | | | {de(summe, 1)} |", "",
         "## 2. Fehler im Übergang: Münzwurf-Modell gegen Streuung der 40 Zählblöcke", "",
         "Blockfehler von b je Führerklasse, geteilt durch den Fehler im Münzwurf-Modell. Ein Wert um 1 heißt: beide stimmen überein. "
         "Der Blockfehler ist selbst auf etwa ein Neuntel unsicher.", "",
         "| log₁₀ y | " + " | ".join(NAME.values()) + " |", "|---|" + "---|" * len(NAME)]
for j in KLASSEN:
    text.append(f"| {de(LOG_Y[j])} | " + " | ".join(de(S[n]["blockfehler"][j] / S[n]["fehler"][j]) for n in NAME) + " |")
alle = np.array([[S[n]["blockfehler"][j] / S[n]["fehler"][j] for n in NAME] for j in KLASSEN])
text += ["", f"Mittel aller 48 Verhältnisse: {de(float(alle.mean()))}; kleinstes {de(float(alle.min()))}, größtes {de(float(alle.max()))}.", "",
         "## 3. Hängt b im Übergang nur von y und k ab?", "",
         "Sechs Seiten desselben Abschnitts 10⁹ < p ≤ 2·10⁹, geordnet nach k. Je Klasse von y eine Gerade b = Rand − ½·k·Anteil durch alle "
         "sechs Werte (Fehler im Münzwurf-Modell; die Seiten sind nicht unabhängig). Wäre das Modell richtig, läge die Quadratsumme bei etwa 4.", "",
         "| log₁₀ y | " + " | ".join(f"{NAME[n]} (k = {de(S[n]['k'])})" for n in NAME) + " | Rand | Anteil | Quadratsumme (4 Freiheitsgrade) |",
         "|---|" + "---|" * (len(NAME) + 3)]
gesamt = 0.0
for j in KLASSEN:
    b = np.array([S[n]["b"][j] for n in NAME])
    e = np.array([S[n]["fehler"][j] for n in NAME])
    k = np.array([S[n]["k"] for n in NAME])
    X = np.stack([np.ones_like(k), -k / 2], axis=1) / e[:, None]
    kov = np.linalg.inv(X.T @ X)
    rand, anteil = kov @ X.T @ (b / e)
    q = float((((b - rand + anteil * k / 2) / e) ** 2).sum())
    gesamt += q
    if round(float(LOG_Y[j]), 2) == 0.40:
        q_040 = q
    if round(float(LOG_Y[j]), 2) == -0.10:
        rand_010, anteil_010 = float(rand), float(anteil)
    if round(float(LOG_Y[j]), 2) == -0.60:
        J_060 = j
    text.append(f"| {de(LOG_Y[j])} | " + " | ".join(f"{de(v)} ± {de(f)}" for v, f in zip(b, e))
                + f" | {de(rand)} ± {de(math.sqrt(kov[0][0]))} | {de(anteil)} ± {de(math.sqrt(kov[1][1]))} | {de(q, 1)} |")
text += [f"| Summe | | | | | | | | | {de(gesamt, 1)} (32 Freiheitsgrade) |", "",
         "## Lesart", "",
         f"- Die Abweichung der Nullseite sitzt fast ganz in einer Klasse: log₁₀ y = 0,40, also Führer zwischen 10^8,5 und 10⁹, knapp unter der "
         f"Zählgrenze. Dort trägt sie {de(beitrag_040, 1)} von {de(summe, 1)} bei. Ohne diese Klasse bliebe {de(summe - beitrag_040, 1)} bei 7 Werten.",
         f"- In derselben Klasse passt auch keine gemeinsame Gerade durch die sechs Seiten (Quadratsumme {de(q_040, 1)} bei 4 Freiheitsgraden). "
         "Die Werte der Abstände 6, 12 und 36 liegen dort auf verschiedenen Höhen: Zwischen k = 1,07 (Abstand 6) und k = 1,14 (Abstand 12) "
         "springt b um etwa 0,5. Die einfachste Lesart: b hängt in dieser Klasse nicht nur von y und k ab, sondern auch vom Abstand selbst. "
         "Woran, ist offen.",
         f"- Der Ausschlag bei d ≈ x (log₁₀ y = −0,10) ist bei allen sechs Seiten da; die gemeinsame Gerade hat dort Rand {de(rand_010)} und "
         f"Anteil {de(anteil_010)}. Er hängt also kaum von k ab.",
         f"- Der Fehler im Münzwurf-Modell ist im Übergang im Mittel um den Faktor {de(float(alle.mean()))} kleiner als der Blockfehler, "
         f"in der Klasse log₁₀ y = −0,60 um {de(float(alle[KLASSEN.index(J_060)].mean()))}. Die Quadratsummen von Kriterium 2 sind deshalb etwas zu groß. "
         f"Mit dem Blockfehler statt des Modellfehlers läge die Nullseite bei {de(summe_block, 1)} statt {de(summe, 1)}.", ""]
with open(os.path.join(AUS, "nachlese.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text))
print("\n".join(text))
