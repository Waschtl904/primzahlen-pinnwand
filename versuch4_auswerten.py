#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 4 der Primzahlen-Pinnwand: Wann gilt −K/2? – Test des Modells am neuen Abschnitt
========================================================================================

Liest ausgabe/versuch4/modell.json (aus den alten Daten, versuch4_modell.py) und bloecke_1e9.json (neue Zählung,
versuch4_zaehlen.py) und wendet die in vorhersage.md festgelegten Kriterien an. Schreibt ergebnis.md und ergebnis.json.

Kriterium 1, Fernfeld (d <= x/25): Verhältnis Messwert / (−ΔK/2) für die drei Seiten mit Vorhersage, Mittel für die Nullseite.
    Fehler aus der Streuung der 40 Zählblöcke. Vereinbar: höchstens 2 Blockfehler neben dem Sollwert; dagegen: mehr als 3.
Kriterium 2, Übergang (8 Führerklassen von d ≈ x/8 bis d ≈ 400·x): je Seite die Quadratsumme gegen das Modell
    b = Rand − ½·k·Anteil. Vereinbar: höchstens 20,1 (8 Werte, Wahrscheinlichkeit 1 %); dagegen: über 26,1 (0,1 %).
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
    T = json.load(f)
assert (T["lo"], T["hi"], T["bloecke"]) == (10 ** 9, 2 * 10 ** 9, 40)
KANTEN = np.array(T["kanten"])
MITTE = (KANTEN[:-1] + KANTEN[1:]) / 2
LOG_X = math.log10(T["lo"] * math.sqrt(2))
LOG_Y = LOG_X - MITTE
FERN = LOG_Y >= MODELL["fern_ab"] - 1e-9
UEBERGANG = {round(m["log_y"], 2): m for m in MODELL["modell"] if m["log_y"] < MODELL["fern_ab"] - 1e-9}
assert len(UEBERGANG) == 8
NB = T["bloecke"]
SCHWELLE_OK, SCHWELLE_NEIN = 20.09, 26.12                # Chi-Quadrat mit 8 Freiheitsgraden: 1 % und 0,1 %
NAME = {"12_gross": "12, größere Zahl", "12_klein": "12, kleinere Zahl", "36_klein": "36, kleinere Zahl", "36_gross": "36, größere Zahl"}


def de(v, stellen=2):
    text = f"{abs(v):,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 and float(f"{v:.{stellen}f}") != 0 else "") + text


SEITE = {}
for name in NAME:
    s = T["seiten"][name]
    paare = np.array(T["paare"][name.split("_")[0]])
    n = int(paare.sum())
    einheit = n / math.sqrt(10 ** LOG_X)
    saa = np.array(s["summe_a2"])
    b_block = np.array(s["summe_ac"]) / saa / einheit    # Blöcke × Klassen: Beitrag jedes Blocks zu b
    SEITE[name] = dict(n=n, einheit=einheit, k=s["dK"] / einheit, dK=s["dK"], dK_block=np.array(s["dK_bloecke"]),
                       b_block=b_block, b=b_block.sum(axis=0), fehler=np.sqrt(n / saa) / einheit)
AKTIV = [n for n in NAME if SEITE[n]["dK"]]
NULL = [n for n in NAME if not SEITE[n]["dK"]]
assert AKTIV == ["12_gross", "12_klein", "36_klein"] and NULL == ["36_gross"]


def blockfehler(beitrag, anteil):
    """Fehler einer Summe aus der Streuung ihrer Blockbeiträge um den erwarteten Anteil jedes Blocks."""
    rest = beitrag - beitrag.sum() * anteil
    return math.sqrt(NB / (NB - 1) * float((rest ** 2).sum()))


def urteil(abstand):
    return "vereinbar" if abstand <= 2 else "dagegen" if abstand > 3 else "unentschieden"


# ---------------------------------------------------------------- Kriterium 1: Fernfeld
fern = {}
for name in NAME:
    s = SEITE[name]
    w = 1 / s["fehler"][FERN] ** 2
    mittel_block = (s["b_block"][:, FERN] * w).sum(axis=1) / w.sum()     # Blockbeiträge zum gewichteten Mittel von b
    if s["dK"]:
        wert_block = mittel_block / (-s["k"] / 2)
        fern[name] = dict(wert=float(wert_block.sum()), soll=1.0, fehler_modell=1 / math.sqrt(w.sum()) / (s["k"] / 2),
                          fehler_block=blockfehler(wert_block, s["dK_block"] / s["dK"]))
    else:
        fern[name] = dict(wert=float(mittel_block.sum()), soll=0.0, fehler_modell=1 / math.sqrt(w.sum()),
                          fehler_block=blockfehler(mittel_block, np.full(NB, 1 / NB)))
    fern[name]["abstand"] = abs(fern[name]["wert"] - fern[name]["soll"]) / fern[name]["fehler_block"]
    fern[name]["urteil"] = urteil(fern[name]["abstand"])
# alle drei Seiten mit Vorhersage zusammen: Steigung durch den Ursprung über alle Fernfeld-Klassen
zaehler_block, nenner, gewicht_block = np.zeros(NB), 0.0, np.zeros(NB)
for name in AKTIV:
    s = SEITE[name]
    w = 1 / s["fehler"][FERN] ** 2
    zaehler_block += (s["b_block"][:, FERN] * w).sum(axis=1) * (-s["k"] / 2)
    nenner += w.sum() * (s["k"] / 2) ** 2
    gewicht_block += w.sum() * (s["k"] / 2) ** 2 * s["dK_block"] / s["dK"]
gemeinsam = dict(wert=float(zaehler_block.sum() / nenner), soll=1.0, fehler_modell_ohne_kovarianz=1 / math.sqrt(nenner),
                 fehler_block=blockfehler(zaehler_block / nenner, gewicht_block / nenner))
gemeinsam["abstand"] = abs(gemeinsam["wert"] - 1) / gemeinsam["fehler_block"]
gemeinsam["urteil"] = urteil(gemeinsam["abstand"])

# ---------------------------------------------------------------- Kriterium 2: Übergang
uebergang = {}
for name in NAME:
    s = SEITE[name]
    zeilen, q, q_naiv, q_null = [], 0.0, 0.0, 0.0
    for j in range(len(MITTE)):
        m = UEBERGANG.get(round(float(LOG_Y[j]), 2))
        if m is None:
            continue
        soll = m["rand"] - s["k"] / 2 * m["anteil"]
        toleranz = math.sqrt(m["kov"][0][0] + (s["k"] / 2) ** 2 * m["kov"][1][1] - s["k"] * m["kov"][0][1])
        z = (s["b"][j] - soll) / math.sqrt(s["fehler"][j] ** 2 + toleranz ** 2)
        q += z * z
        q_naiv += ((s["b"][j] + s["k"] / 2) / s["fehler"][j]) ** 2
        q_null += (s["b"][j] / s["fehler"][j]) ** 2
        zeilen.append(dict(log_y=round(float(LOG_Y[j]), 2), soll=soll, toleranz=toleranz, wert=float(s["b"][j]), fehler=float(s["fehler"][j]), z=z))
    assert len(zeilen) == 8
    uebergang[name] = dict(zeilen=zeilen, q=q, q_ohne_abschwaechung=q_naiv, q_gegen_null=q_null,
                           urteil="vereinbar" if q <= SCHWELLE_OK else "dagegen" if q > SCHWELLE_NEIN else "unentschieden")

text = ["# Versuch 4: Wann gilt −K/2? – Ergebnis am neuen Abschnitt 10⁹ < p ≤ 2·10⁹", "",
        "Modell und Kriterien: `vorhersage.md` (vor der Zählung festgelegt). Erzeugt von `versuch4_auswerten.py`.",
        "Größen: y = x/d mit x = 10⁹·√2; Einheit E = N/√x; b = Messwert einer Führerklasse / E; k = ΔK/E.", "",
        "| Seite | Paare N | Fast-Paare ΔK | E | k |", "|---|---|---|---|---|"]
for name in NAME:
    s = SEITE[name]
    text.append(f"| {NAME[name]} | {de(s['n'], 0)} | {s['dK']} | {de(s['einheit'], 1)} | {de(s['k'])} |")
text += ["", "## Kriterium 1: Fernfeld (15 Führerklassen mit Mitte bis x/25: d < 10⁸, 42.654 Muster)", "",
         "| Seite | Größe | Sollwert | gemessen | Fehler im Münzwurf-Modell | Fehler aus 40 Blöcken | Abstand in Blockfehlern | Urteil |",
         "|---|---|---|---|---|---|---|---|"]
for name in NAME:
    f = fern[name]
    text.append(f"| {NAME[name]} | {'Messwert / (−ΔK/2)' if f['soll'] else 'Mittel von b'} | {de(f['soll'], 0)} | {de(f['wert'], 3)} | "
                f"{de(f['fehler_modell'], 3)} | {de(f['fehler_block'], 3)} | {de(f['abstand'], 1)} | {f['urteil']} |")
text.append(f"| drei Seiten mit Vorhersage zusammen | Steigung | 1 | {de(gemeinsam['wert'], 3)} | {de(gemeinsam['fehler_modell_ohne_kovarianz'], 3)} "
            f"(ohne Kovarianzen) | {de(gemeinsam['fehler_block'], 3)} | {de(gemeinsam['abstand'], 1)} | {gemeinsam['urteil']} |")
text += ["", "## Kriterium 2: Übergang (8 Führerklassen, d von 10⁸ bis 10¹², Mitten von x/8 bis 400·x)", "",
         "| Seite | Quadratsumme gegen das Modell (8 Werte) | Urteil | zum Vergleich: gegen −k/2 ohne Abschwächung | gegen null |", "|---|---|---|---|---|"]
for name in NAME:
    u = uebergang[name]
    text.append(f"| {NAME[name]} | {de(u['q'], 1)} | {u['urteil']} | {de(u['q_ohne_abschwaechung'], 1)} | {de(u['q_gegen_null'], 1)} |")
text += ["", "Einzelwerte: vorhergesagtes b ± Toleranz des Modells, darunter gemessenes b ± Fehler im Münzwurf-Modell.", "",
         "| log₁₀ y | " + " | ".join(NAME[n] for n in NAME) + " |", "|---|" + "---|" * len(NAME)]
for i in range(8):
    ly = uebergang["12_gross"]["zeilen"][i]["log_y"]
    text.append(f"| {de(ly)} Modell | " + " | ".join(f"{de(uebergang[n]['zeilen'][i]['soll'])} ± {de(uebergang[n]['zeilen'][i]['toleranz'])}" for n in NAME) + " |")
    text.append(f"| {de(ly)} gemessen | " + " | ".join(f"**{de(uebergang[n]['zeilen'][i]['wert'])}** ± {de(uebergang[n]['zeilen'][i]['fehler'])}" for n in NAME) + " |")
text.append("")
with open(os.path.join(AUS, "ergebnis.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text))
with open(os.path.join(AUS, "ergebnis.json"), "w", encoding="utf-8") as f:
    json.dump(dict(fernfeld=fern, fernfeld_gemeinsam=gemeinsam, uebergang=uebergang,
                   seiten={n: dict(n=SEITE[n]["n"], dK=SEITE[n]["dK"], einheit=SEITE[n]["einheit"], k=SEITE[n]["k"]) for n in NAME}), f, indent=1)
print("\n".join(text))
