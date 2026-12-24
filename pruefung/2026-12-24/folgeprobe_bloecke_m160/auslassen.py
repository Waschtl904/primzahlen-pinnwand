#!/usr/bin/env python3
"""Gemeinsame räumliche Auslassung für die drei Abstände bei log10 y = −1,60.

Aufruf aus der Repository-Wurzel: python3 auslassen.py --repo . --ausgabe ORDNER
Ausgabe: auslassungen.csv. Ein positiver Vorsprung (= Q5−Q4) begünstigt V4.
"""
import argparse
import csv
import json
from decimal import Decimal as D, localcontext
from pathlib import Path

import numpy as np


SEITEN = ("gross", "klein")
ABSTAENDE = (18, 24, 30)
KLASSE = D("-1.60")


def lesen(datei):
    return json.loads(datei.read_text(encoding="utf-8"), parse_float=D)


def summe(array):
    """Gespeicherte float64-Werte einzeln exakt nach Decimal übernehmen."""
    return sum(D.from_float(float(wert)) for wert in array.flat)


def daten_laden(repo):
    v4 = lesen(repo / "ausgabe/versuch4/modell.json")
    v5 = lesen(repo / "ausgabe/versuch5/vorhersage.json")
    koeff = next(klasse for klasse in v4["modell"] if round(klasse["log_y"], 2) == KLASSE)
    pos, klasse = next((i, k) for i, k in enumerate(v5["klassen"]) if k["log_y"] == KLASSE)
    messreihen = {}
    with np.load(repo / "ausgabe/versuch5/test_1e9.npz", allow_pickle=False) as dat:
        lo, hi = int(dat["lo"]), int(dat["hi"])
        paare = dat["paare"]
        if (lo, hi, tuple(dat["abstaende"]), paare.shape) != (10**9, 2 * 10**9, ABSTAENDE, (3, 40)):
            raise ValueError("Unerwartete Messdatei")
        kanten = list(dat["kanten"])
        links, rechts = kanten.index(float(klasse["von"])), kanten.index(float(klasse["bis"]))
        if rechts - links != 2:
            raise ValueError("Erwartet werden zwei archivierte Viertelklassen")
        spalten = slice(links, rechts)
        wurzel_x = (D(lo) * D(2).sqrt()).sqrt()
        sac, saa, d_k = dat["summe_ac"], dat["summe_a2"], dat["dK"]
        for ih, h in enumerate(ABSTAENDE):
            v5_paar = [v5["seiten"][f"{h}_{s}"]["theorie"][pos] for s in SEITEN]
            # Blocknumerator der Messung; der gemeinsame Paarzahlnennner folgt je Teildatensatz.
            zaehler = []
            for s in range(2):
                faktor = wurzel_x / summe(saa[ih, s, :, spalten])
                zaehler.append([summe(a[:, spalten]) * faktor for a in sac[ih, s]])
            messreihen[h] = (tuple(map(int, paare[ih])), zaehler, d_k[ih], v5_paar)
    return messreihen, koeff, wurzel_x, lo, hi


def gekoppelter_fehler(reihe, behalten, koeff, wurzel_x):
    paare, zaehler, d_k, v5 = reihe
    n = D(sum(paare[j] for j in behalten))
    m = len(behalten)
    zentriert, d4, d5 = [], [], []
    for s in range(2):
        b = sum(zaehler[s][j] for j in behalten) / n
        k = D(sum(int(d_k[s, j]) for j in behalten)) * wurzel_x / n
        v4 = koeff["rand"] - k * koeff["anteil"] / 2
        zentriert.append([(zaehler[s][j] - paare[j] * b) / n for j in behalten])
        d4.append(b - v4)
        d5.append(b - v5[s])
    g, k = zentriert
    skala = D(m) / (m - 1)
    vg = skala * sum(r * r for r in g)
    vk = skala * sum(r * r for r in k)
    kov = skala * sum(a * b for a, b in zip(g, k))
    det = vg * vk - kov * kov
    if min(vg, vk, det) <= 0:
        raise ValueError("Fehlermatrix nicht positiv definit")

    def quadrat(d):
        return (vk * d[0]**2 - 2 * kov * d[0] * d[1] + vg * d[1]**2) / det

    return quadrat(d4), quadrat(d5)


def auswerten(repo):
    messreihen, koeff, wurzel_x, lo, hi = daten_laden(repo)
    nb = len(messreihen[18][0])
    breite = (hi - lo) // nb
    daten = []
    voll = {}
    gruppen = [
        ("voll", 0, (0,)),
        ("Einzelblock", 1, range(nb)),
        ("Vierergruppe", 4, range(0, nb, 4)),
        ("Viertel", 10, range(0, nb, 10)),
        ("nach_Sichtung_Bloecke_11_bis_18", 8, (10,)),
    ]
    for typ, laenge, starts in gruppen:
        for i in starts:
            behalten = [j for j in range(nb) if not i <= j < i + laenge]
            row = dict(auslassung=typ, block_von=i+1 if laenge else "", block_bis=i+laenge if laenge else "",
                       grenze_links_offen=lo + breite * i if laenge else "",
                       grenze_rechts_geschlossen=lo + breite * (i + laenge) if laenge else "")
            gesamt = D(0)
            einfluss_summe = D(0)
            for h in ABSTAENDE:
                q4, q5 = gekoppelter_fehler(messreihen[h], behalten, koeff, wurzel_x)
                vorteil = q5 - q4
                if not laenge:
                    voll[h] = vorteil
                einfluss = voll[h] - vorteil
                for name, wert in (("q4", q4), ("q5", q5), ("v4_vorsprung", vorteil), ("einfluss", einfluss)):
                    row[f"{name}_h{h}"] = wert
                gesamt += vorteil
                einfluss_summe += einfluss
            row.update(v4_vorsprung_summe=gesamt, einfluss_summe=einfluss_summe)
            daten.append(row)
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--ausgabe", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    with localcontext() as kontext:
        kontext.prec = 50
        zeilen = auswerten(args.repo)
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    with (args.ausgabe / "auslassungen.csv").open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=zeilen[0], lineterminator="\n")
        writer.writeheader()
        for row in zeilen:
            writer.writerow({k: format(v, ".12f") if isinstance(v, D) else v for k, v in row.items()})


if __name__ == "__main__":
    main()
