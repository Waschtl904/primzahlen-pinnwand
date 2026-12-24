#!/usr/bin/env python3
"""Seitenzuordnung und Kontrolle der Blockbeiträge bei log10(y) = −1,60.

Aufruf aus der Repository-Wurzel: python3 .../dezimalcheck.py . AUSGABEORDNER
"""
import argparse
import csv
import json
from decimal import Decimal as D, localcontext
from pathlib import Path

import numpy as np


SEITEN = ("gross", "klein")
KLASSE = D("-1.6")


def json_laden(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"), parse_float=D)


def summe(array):
    return sum(D.from_float(float(w)) for w in array.flat)


def schreibe_csv(pfad, zeilen):
    with pfad.open("w", encoding="utf-8", newline="") as datei:
        writer = csv.DictWriter(datei, fieldnames=zeilen[0], lineterminator="\n")
        writer.writeheader()
        for zeile in zeilen:
            writer.writerow({k: format(w, ".15f") if isinstance(w, D) else w for k, w in zeile.items()})


def pruefe(wert, referenz):
    if abs(wert - referenz) > D("1e-12"):
        raise ValueError(f"Werte widersprechen sich: {wert}, {referenz}")


def auswerten(repo, ausgabe, abgleich):
    ordner = repo / "ausgabe/versuch5"
    v5 = json_laden(ordner / "vorhersage.json")
    v4 = next(z for z in json_laden(repo / "ausgabe/versuch4/modell.json")["modell"]
              if round(z["log_y"], 2) == KLASSE)
    pos = next(i for i, z in enumerate(v5["klassen"]) if z["log_y"] == KLASSE)
    kl = v5["klassen"][pos]
    archiv = json_laden(ordner / "ergebnis.json")["seiten"]
    seiten, bloecke = [], []
    with np.load(ordner / "test_1e9.npz", allow_pickle=False) as datei:
        x = D(int(datei["lo"])) * D(2).sqrt()
        paare, dk = datei["paare"], datei["dK"]
        ac, a2 = datei["summe_ac"], datei["summe_a2"]
        kanten = list(datei["kanten"])
        j = kanten.index(float(kl["von"]))
        js = slice(j, j + 2)
        if kanten[j + 2] != float(kl["bis"]):
            raise ValueError("Fehlerhafte Klassengrenzen")
        for i, h in enumerate(map(int, datei["abstaende"])):
            n = [int(a) for a in paare[i]]
            w = [D(a) / sum(n) for a in n]
            e = D(sum(n)) / x.sqrt()
            beitraege, m4, m5 = [], [], []
            for s, name in enumerate(SEITEN):
                norm = summe(a2[i, s, :, js]) * e
                beitraege.append([summe(a[:, js]) / norm for a in ac[i, s]])
                k = sum(map(int, dk[i, s])) / e
                m4.append(v4["rand"] - k * v4["anteil"] / 2)
                m5.append(v5["seiten"][f"{h}_{name}"]["theorie"][pos])
                pruefe(sum(beitraege[s]), archiv[f"{h}_{name}"]["b"][str(KLASSE)])
            b = list(map(sum, beitraege))
            r = [[a - u * b[s] for a, u in zip(beitraege[s], w)] for s in range(2)]
            f = D(len(n)) / (len(n) - 1)
            vg, vk = [f * sum(t*t for t in s) for s in r]
            c = f * sum(a*z for a, z in zip(*r))
            det = vg*vk - c*c
            if vg <= 0 or vk <= 0 or det <= 0:
                raise ValueError("Die Kovarianz muss positiv definit sein")

            def q(a, z):
                return (vk*a*a - 2*c*a*z + vg*z*z) / det

            d4 = [a-v for a, v in zip(b, m4)]
            d5 = [a-v for a, v in zip(b, m5)]
            delta = q(*d5) - q(*d4)
            solo = [(a*a-z*z)/v for a, z, v in zip(d5, d4, (vg, vk))]
            shap = [(delta + solo[s] - solo[1-s])/2 for s in range(2)]

            # Doppelte inverse Kovarianz mal Richtung m4−m5, komponentenweise.
            g, k = [a-z for a,z in zip(m4, m5)]
            alpha = (2*(vk*g-c*k)/det, 2*(vg*k-c*g)/det)
            mitte = [(a+z)/2 for a, z in zip(m4, m5)]
            blockliste = []
            for j_block, u in enumerate(w):
                rest = [beitraege[s][j_block] - u*mitte[s] for s in range(2)]
                anteile = [alpha[s]*rest[s] for s in range(2)]
                halbkreuz = -c*(g*rest[1] + k*rest[0])/det
                blockliste.append(dict(h=h, block_ab_1=j_block+1,
                                       komponente_gross=anteile[0], komponente_klein=anteile[1],
                                       halbkreuz_gross=2*vk*g*rest[0]/det + halbkreuz,
                                       halbkreuz_klein=2*vg*k*rest[1]/det + halbkreuz,
                                       v4_vorsprung=sum(anteile)))
            koordinaten = [sum(z[f"komponente_{s}"] for z in blockliste) for s in SEITEN]
            pruefe(sum(shap), delta)
            pruefe(sum(koordinaten), delta)
            seiten.append(dict(h=h, q4=q(*d4), q5=q(*d5), v4_vorsprung=delta,
                               solo_gross=solo[0], solo_klein=solo[1],
                               shapley_gross=shap[0], shapley_klein=shap[1],
                               komponente_gross=koordinaten[0], komponente_klein=koordinaten[1]))
            bloecke.extend(blockliste)
    ausgabe.mkdir(parents=True, exist_ok=True)
    schreibe_csv(ausgabe / "dezimal_seiten.csv", seiten)
    schreibe_csv(ausgabe / "dezimal_bloecke.csv", bloecke)
    if abgleich:
        def einlesen(dateiname):
            with (abgleich / dateiname).open(newline="", encoding="utf-8") as datei:
                return list(csv.DictReader(datei))

        pb = {(int(z["h"]), int(z["block"])): z for z in einlesen("blockbeitraege.csv")}
        ps = {(int(z["h"]), z["seite"]): z for z in einlesen("seitenbeitraege.csv")}
        if set(pb) != {(z["h"], z["block_ab_1"]) for z in bloecke} or set(ps) != {
            (z["h"], s) for z in seiten for s in SEITEN
        }:
            raise ValueError("Block- oder Seitenmenge stimmt nicht überein")
        for z in bloecke:
            andere = pb[z["h"], z["block_ab_1"]]
            pruefe(z["v4_vorsprung"], D(andere["vorteil_v4"]))
            for s in SEITEN:
                pruefe(z[f"halbkreuz_{s}"], D(andere[f"anteil_{s}"]))
        for z in seiten:
            for s in SEITEN:
                andere = ps[z["h"], s]
                pruefe(z[f"shapley_{s}"], D(andere["anteil_shapley"]))
                pruefe(z["v4_vorsprung"], D(andere["vorteil_v4_paar"]))
        print(f"Dezimalabgleich bestanden: {len(bloecke)} Blockzeilen und {len(ps)} Seitenzeilen.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("ausgabe", type=Path)
    parser.add_argument("--abgleich", type=Path, help="Ordner mit den CSV-Dateien der Hauptrechnung")
    args = parser.parse_args()
    with localcontext() as ctx:
        ctx.prec = 50
        auswerten(args.repo, args.ausgabe, args.abgleich)
