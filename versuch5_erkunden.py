#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: Erkundung – die Rechnung ohne freie Parameter an den schon bekannten Daten
============================================================================================================

ERKUNDUNG, KEIN TEST. Vergleicht versuch5_theorie.py mit Zählungen, die vor der Festlegung von Versuch 5 vorlagen:

  alt_<LO>          Abstände 2, 4, 6 und alle Primzahlen aus Versuch 4 (ausgabe/versuch4/erkundung.json),
                    Abschnitt (LO, 2·LO]; Fehler nur im Münzwurf-Modell (bei den Primzahlen: Streuung über die Muster)
  erkundung_<...>   Zähldateien von versuch5_zaehlen.py für die Abstände 6, 12, 36, 42, 48, 54, 60, 66, 72, 90, 96
                    (die Abstände 18, 24 und 30 fehlen mit Absicht: sie sind der Test)

Für jede Seite und jede Führerklasse mit −2,9 < log10(y) < 2,0: vorhergesagtes b, gemessenes b, Fehler im
Münzwurf-Modell, Fehler aus der Streuung der Zählblöcke (wo Blöcke vorliegen).

Aufruf:  python3 versuch5_erkunden.py NAME [NAME ...]      Ausgabe: ausgabe/versuch5/theorie_<NAME>.json
"""
import json
import math
import os
import sys

import numpy as np

import versuch5_theorie as th
from versuch5_lesen import AUS, SEITEN, Abschnitt

HIER = os.path.dirname(os.path.abspath(__file__))
BEREICH = (-2.9, 2.0)


def blockfehler(b_block, anteil):
    """Fehler von b = Σ Blöcke aus der Streuung der Blockbeiträge um den erwarteten Anteil jedes Blocks."""
    nb = len(anteil)
    rest = b_block - b_block.sum(axis=0) * anteil[:, None]
    return np.sqrt(nb / (nb - 1) * (rest ** 2).sum(axis=0))


def alte_daten(lo):
    with open(os.path.join(HIER, "ausgabe", "versuch4", "erkundung.json"), encoding="utf-8") as f:
        daten = json.load(f)
    kanten = np.array(daten["kanten"])
    a = [a for a in daten["abschnitte"] if a["lo"] == lo and a["hi"] == 2 * lo][0]
    log_x = math.log10(lo * math.sqrt(2))
    seiten = {}
    for name, s in a["seiten"].items():
        einheit = s["paare"] / math.sqrt(10 ** log_x)
        h, seite = (0, "prim") if name == "prim" else (int(name.split("_")[0]), name.split("_")[1])
        seiten[name] = dict(h=h, seite=seite, k=s["dK"] / einheit, b=np.array(s["beta"]) / einheit, fehler=np.array(s["fehler"]) / einheit, blockfehler=None)
    return kanten, log_x, seiten


def neue_daten(name):
    A = Abschnitt(name)
    kanten = np.load(os.path.join(AUS, name + ".npz"))["kanten"][::2]
    seiten = {}
    for h in A.abstaende:
        for s in SEITEN:
            m = A.seite(h, s)
            seiten[f"{h}_{s}"] = dict(h=h, seite=s, k=m["k"], b=m["b"], fehler=m["fehler"], blockfehler=blockfehler(m["b_block"], m["anteil_block"]))
    return kanten, A.log_x, seiten, A.lo


for name in sys.argv[1:]:
    if name.startswith("alt_"):
        lo = int(float(name[4:]))
        kanten, log_x, seiten = alte_daten(lo)
    else:
        kanten, log_x, seiten, lo = neue_daten(name)
    ergebnis = dict(name=name, lo=lo, log_x=log_x, klassen=[], seiten={n: dict(h=s["h"], seite=s["seite"], k=s["k"], theorie=[], b=[], fehler=[], blockfehler=[])
                                                                       for n, s in seiten.items()})
    for j in range(len(kanten) - 1):
        log_y = log_x - (kanten[j] + kanten[j + 1]) / 2
        if not BEREICH[0] < log_y < BEREICH[1]:
            continue
        klasse = th.Klasse(kanten[j], kanten[j + 1])
        ergebnis["klassen"].append(dict(log_y=round(float(log_y), 2), von=float(kanten[j]), bis=float(kanten[j + 1]), muster=klasse.anzahl))
        for n, s in seiten.items():
            e = ergebnis["seiten"][n]
            e["theorie"].append(klasse.vorhersage(lo, s["h"], s["seite"]))
            e["b"].append(float(s["b"][j]))
            e["fehler"].append(float(s["fehler"][j]))
            e["blockfehler"].append(None if s["blockfehler"] is None else float(s["blockfehler"][j]))
        print(name, f"log y = {log_y:5.2f} fertig", flush=True)
    with open(os.path.join(AUS, f"theorie_{name}.json"), "w", encoding="utf-8") as f:
        json.dump(ergebnis, f, indent=1)
    print("OK –", f"theorie_{name}.json", flush=True)
