#!/usr/bin/env python3
"""Rekonstruiert 30 Modellvergleiche direkt aus den archivierten Blockdaten.

Aufruf: python gegenrechnung.py /pfad/zur/primzahlen-pinnwand [vergleich.csv] > gegenrechnung.csv
NumPy dient ausschließlich zum Einlesen der NPZ-Datei. Alle Zwischenschritte
verwenden Decimal mit 50 Stellen. Diagnosen und Archivabgleiche gehen an stderr.
"""
import csv
import json
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

import numpy as np


def lade_json(datei):
    return json.loads(datei.read_text(encoding="utf-8"), parse_float=D)


def exakt(array):
    """Die gespeicherten Gleitkommazahlen ohne weitere Binärrundung übernehmen."""
    return sum(D.from_float(float(wert)) for wert in array.flat)


def pruefe(wert, referenz, name):
    if abs(wert - referenz) > D("1e-10"):
        raise ValueError(f"{name}: {wert} gegenüber {referenz}")


def seite(rohdaten, i, s, j, anzahl, einheit, modell4, modell5, archiv, klasse):
    spalten = slice(j, j + 2)
    norm = exakt(rohdaten["summe_a2"][i, s, :, spalten]) * einheit
    teile = [exakt(block[:, spalten]) / norm for block in rohdaten["summe_ac"][i, s]]
    b = sum(teile)
    k = D(int(rohdaten["dK"][i, s].sum())) / einheit
    m4 = modell4["rand"] - k * modell4["anteil"] / 2
    blockreste = [wert - b * n / sum(anzahl) for wert, n in zip(teile, anzahl)]
    pruefe(b, archiv["b"][klasse], "Messwert")
    pruefe(k, archiv["k"], "k")
    pruefe(modell5, archiv["vorhersage"][klasse], "eingefrorene V5-Vorhersage")
    return blockreste, (b - m4, b - modell5)


def verluste(rg, rk, vg, vk, kov):
    """Quadratische Abstände mit und ohne Nebendiagonale, in dieser Reihenfolge."""
    det = vg * vk - kov * kov
    if vg <= 0 or vk <= 0 or det <= 0:
        raise ValueError("Singuläre oder indefinite Fehlerkovarianz")
    gemeinsam = (vk * rg * rg - 2 * kov * rg * rk + vg * rk * rk) / det
    einzeln = rg * rg / vg + rk * rk / vk
    return gemeinsam, einzeln


def berechnen(wurzel):
    pfad = wurzel / "ausgabe" / "versuch5"
    v5 = lade_json(pfad / "vorhersage.json")
    archiv = lade_json(pfad / "ergebnis.json")
    v4 = {round(z["log_y"], 2): z for z in lade_json(wurzel / "ausgabe/versuch4/modell.json")["modell"]}
    stats = lade_json(wurzel / "pruefung/2026-11-19/versuch5/stats/stats_check.json")
    summen = {bereich: [D(0), D(0)] for bereich in ("A", "B", "C1")}
    daten = []
    with np.load(pfad / "test_1e9.npz", allow_pickle=False) as datei:
        roh = {k: datei[k] for k in ("summe_ac", "summe_a2", "dK", "paare", "kanten")}
        lo = int(datei["lo"])
        abstaende = list(map(int, datei["abstaende"]))
        if (lo, int(datei["hi"]), abstaende, roh["paare"].shape) != (10**9, 2 * 10**9, [18, 24, 30], (3, 40)):
            raise ValueError("Unerwartete Folgeprobe")
    kanten = [D.from_float(float(v)) for v in roh["kanten"]]
    wurzel_x = (D(lo) * D(2).sqrt()).sqrt()
    nb = roh["paare"].shape[1]
    skala = D(nb) / (nb - 1)
    for i, h in enumerate(abstaende):
        anzahl = [int(n) for n in roh["paare"][i]]
        einheit = D(sum(anzahl)) / wurzel_x
        for pos, kl in enumerate(v5["klassen"]):
            y = kl["log_y"]
            j = kanten.index(kl["von"])
            if kanten[j + 2] != kl["bis"]:
                raise ValueError("Klassengrenzen stimmen nicht mit der Zähldatei überein")
            gross, klein = (f"{h}_{s}" for s in ("gross", "klein"))
            seiten = [
                seite(roh, i, s, j, anzahl, einheit, v4[y], v5["seiten"][name]["theorie"][pos],
                      archiv["seiten"][name], str(y))
                for s, name in enumerate((gross, klein))
            ]
            (bg, rg), (bk, rk) = seiten
            vg = skala * sum(r * r for r in bg)
            vk = skala * sum(r * r for r in bk)
            kov = skala * sum(g * k for g, k in zip(bg, bk))
            pruefe(vg.sqrt(), archiv["seiten"][gross]["blockfehler"][str(y)], "Blockfehler groß")
            pruefe(vk.sqrt(), archiv["seiten"][klein]["blockfehler"][str(y)], "Blockfehler klein")
            q4, d4 = verluste(rg[0], rk[0], vg, vk, kov)
            q5, d5 = verluste(rg[1], rk[1], vg, vk, kov)
            bereich = "B" if y <= D("0.90") else "C1"
            for gruppe in ([bereich, "A"] if y == D("0.40") else [bereich]):
                summen[gruppe][0] += d4
                summen[gruppe][1] += d5
            zahlen = (q4, q5, q4 - q5, d4, d5, d4 - d5)
            daten.append([h, f"{y:.2f}", *(f"{v:.12f}" for v in zahlen)])
    if len(daten) != 30:
        raise ValueError("Erwartet werden zehn Klassen für jeden der drei Abstände")
    for gruppe in ("A", "B"):
        pruefe(summen[gruppe][0], archiv[f"{gruppe}_vergleich"]["modell4"], f"Archiv V4 {gruppe}")
    for gruppe, name in [("A", "A1"), ("B", "B1"), ("C1", "C1")]:
        pruefe(summen[gruppe][1], stats["diagnostics"]["no_tolerance"][name], f"Archiv V5 {gruppe}")
    return daten


if __name__ == "__main__":
    getcontext().prec = 50
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    zeilen = berechnen(Path(sys.argv[1]))
    if len(sys.argv) == 3:
        with Path(sys.argv[2]).open(encoding="utf-8", newline="") as datei:
            haupt = list(csv.DictReader(datei))
        felder = ("q4_paar", "q5_paar", "delta_paar", "q4_diag", "q5_diag", "delta_diag")
        nach_zelle = {(int(z["h"]), D(z["log_y"])): z for z in haupt}
        if len(haupt) != len(nach_zelle) or set(nach_zelle) != {(h, D(y)) for h, y, *_ in zeilen}:
            raise ValueError("Die verglichenen Zellen stimmen nicht überein")
        for h, y, *werte in zeilen:
            z = nach_zelle[h, D(y)]
            for name, wert in zip(felder, werte):
                pruefe(D(wert), D(z[name]), f"h={h}, y={y}, {name}")
        print(f"Tabellenabgleich bestanden: {len(zeilen)} Zellen × {len(felder)} Werte.", file=sys.stderr)
    aus = csv.writer(sys.stdout, lineterminator="\n")
    aus.writerow(["h", "log_y", "Q_paar_V4", "Q_paar_V5", "vorteil_paar_V5",
                  "Q_diagonal_V4", "Q_diagonal_V5", "vorteil_diagonal_V5"])
    aus.writerows(zeilen)
    print("Archivabgleiche bestanden. 30 Zellen rekonstruiert.", file=sys.stderr)
