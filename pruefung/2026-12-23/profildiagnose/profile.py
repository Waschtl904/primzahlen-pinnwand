#!/usr/bin/env python3
"""Explorative Profilübersicht h=12,48 aus dem vorhandenen PR-5-Datenstand.

python profile.py /pfad/zum/checkout > profile.csv
Benötigt Python 3 und NumPy. Schreibt ausschließlich die Ergebnistabelle auf stdout.
"""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


SEITEN = ("gross", "klein")
TAGS = ("1e8", "3e8", "1e9", "3e9")
ARCHIV = "ausgabe/versuch5"
DATEN = "pruefung/2026-12-23/projektionsrest_quadratfamilien"
NEU = "pruefung/2026-12-23/abstandstest_12_48"
SPALTEN = ("L h seite logd_von logd_bis muster log10_y klasse_y paare "
           "P M S P_minus_M S_minus_M JK40_P JK40_S quelle_P quelle_M quelle_S").split()


def gleich(a, b):
    if not math.isclose(float(a), float(b), abs_tol=2e-11, rel_tol=2e-11):
        raise ValueError(f"Widersprüchliche Zahlen: {a} versus {b}")


def tabelle(repo, pfad, trenner=","):
    with (repo / pfad).open(encoding="utf-8-sig", newline="") as datei:
        return list(csv.DictReader(datei, delimiter=trenner))


def profil(zeilen, L, h, von, bis, muster, klasse, anzahl, anteile, beitraege, modelle, pdatei, mdatei):
    """Beiträge beider Endpunkte sind auf die gemeinsame volle Paarzahl normiert."""
    logy = math.log10(L * math.sqrt(2)) - (von + bis) / 2
    gleich(klasse, round(logy, 2))
    if len(anteile) != 40 or not np.all((0 <= anteile) & (anteile < 1)):
        raise ValueError("Erwartet werden vierzig auslassbare Blöcke")
    gleich(anteile.sum(), 1)
    for seite in (*SEITEN, "mittel"):
        block = (beitraege[seite] if seite in SEITEN else
                 (beitraege["gross"] + beitraege["klein"]) / 2)
        modell = modelle[seite] if seite in SEITEN else (modelle["gross"] + modelle["klein"]) / 2
        paar = float(block.sum())
        ohne = (paar - block) / (1 - anteile)
        jk = math.sqrt(39/40 * sum((ohne - ohne.mean())**2))
        key = (L, h, klasse, seite)
        if key in zeilen:
            raise ValueError(f"Doppelte Klasse: {key}")
        zeilen[key] = dict(L=L, h=h, seite=seite, logd_von=von, logd_bis=bis, muster=muster,
                           log10_y=logy, klasse_y=klasse, paare=anzahl, P=paar, M=modell,
                           P_minus_M=paar-modell, JK40_P=jk, quelle_P=pdatei, quelle_M=mdatei)


def archivprofile(repo, zeilen):
    sys.path.insert(0, str(repo))
    from versuch5_lesen import Abschnitt

    for tag in TAGS:
        name = f"erkundung_{tag}"
        npz = f"{ARCHIV}/{name}.npz"
        mdatei = f"{ARCHIV}/theorie_{name}.json"
        abschnitt = Abschnitt(name)
        theorie = json.loads((repo / mdatei).read_text(encoding="utf-8"))
        gleich(abschnitt.lo, theorie["lo"])
        with np.load(repo / npz) as daten:
            kanten = daten["kanten"][::2]
        for h in (12, 48):
            seiten = {s: abschnitt.seite(h, s) for s in SEITEN}
            for i, kern in enumerate(theorie["klassen"]):
                j = abschnitt.klasse(kern["log_y"])
                gleich(kanten[j], kern["von"])
                gleich(kanten[j+1], kern["bis"])
                modell, block = {}, {}
                for s in SEITEN:
                    publiziert = theorie["seiten"][f"{h}_{s}"]
                    gleich(publiziert["b"][i], seiten[s]["b"][j])
                    modell[s] = publiziert["theorie"][i]
                    block[s] = seiten[s]["b_block"][:, j]
                profil(zeilen, abschnitt.lo, h, kern["von"], kern["bis"], kern["muster"],
                       kern["log_y"], seiten["gross"]["n"], seiten["gross"]["anteil_block"],
                       block, modell, npz, mdatei)


def testprofile(repo, zeilen):
    pdatei = f"{NEU}/ergebnisse/paarbloecke.csv"
    mdatei = f"{NEU}/vorhersage.csv"
    modelle = {}
    for r in tabelle(repo, mdatei):
        for h in (12, 48):
            key = (int(r["untergrenze"]), h, float(r["log_y_klasse"]), r["seite"])
            if key in modelle:
                raise ValueError(f"Doppelte Vorhersage: {key}")
            modelle[key] = (float(r["logd_von"]), float(r["logd_bis"]), int(r["muster"]), float(r[f"M{h}"]))
    bloecke = defaultdict(dict)
    for r in tabelle(repo, pdatei):
        L, h, klasse = int(r["L"]), int(r["h"]), float(r["log_y"])
        seite, b = r["seite"], int(r["block"])
        von, bis, muster, _ = modelle[L, h, klasse, seite]
        gleich(von, r["logd_von"])
        gleich(bis, r["logd_bis_exklusiv"])
        gleich(muster, r["muster"])
        gruppe = bloecke[L, h, klasse]
        if (seite, b) in gruppe:
            raise ValueError("Doppelter Block")
        gruppe[seite, b] = int(r["paare"]), float(r["summe_F"])
    for (L, h, klasse), gruppe in bloecke.items():
        ids = range(1, 41)
        if set(gruppe) != {(s, b) for s in SEITEN for b in ids}:
            raise ValueError("Unvollständige Paarblockgruppe")
        n = np.array([gruppe["gross", b][0] for b in ids])
        if n.tolist() != [gruppe["klein", b][0] for b in ids]:
            raise ValueError("Unterschiedliche Paarpopulationen zwischen Seiten")
        block, modell = {}, {}
        geo = modelle[L, h, klasse, "gross"][:3]
        for s in SEITEN:
            if modelle[L, h, klasse, s][:3] != geo:
                raise ValueError("Unterschiedliche Kernkanten oder Musterzahlen zwischen Seiten")
            modell[s] = modelle[L, h, klasse, s][3]
            block[s] = np.array([gruppe[s, b][1] for b in ids]) * math.sqrt(L * math.sqrt(2)) / n.sum()
        profil(zeilen, L, h, *geo, klasse, int(n.sum()), n/n.sum(), block, modell, pdatei, mdatei)
    for r in tabelle(repo, f"{NEU}/ergebnisse/kontraste.csv"):
        if r["kennzahl"] in (*SEITEN, "mittel"):
            for h in (12, 48):
                gleich(zeilen[int(r["L"]), h, float(r["log_y"]), r["kennzahl"]]["P"], r[f"b{h}"])


def ergaenzen(repo, zeilen):
    # Die Quadratfamilien wiederholen diese Klassen. Darum gegenprüfen, nicht anhängen.
    for r in tabelle(repo, f"{DATEN}/quadratfamilien/Abstaende.csv", ";"):
        h = int(r["h"])
        if h in (12, 48):
            z = zeilen[int(r["Untergrenze"]), h, -1.60, r["Seite"]]
            for a, b in (("P", "b"), ("M", "Modell"), ("paare", "Paare"), ("P_minus_M", "Rest")):
                gleich(z[a], r[b].replace(",", "."))
    standard = f"{DATEN}/kontrollabschnitte/partnerstandardisierung.csv"
    kreuz = f"{DATEN}/abschnitt_und_kern/ergebnisse_kreuz/vierfelder_werte.csv"
    for pfad in (standard, kreuz):
        for r in tabelle(repo, pfad):
            klasse = -1.60 if pfad == standard else float(r["logy"])
            z = zeilen[int(r["untergrenze"]), 12, klasse, r["seite"]]
            gleich(z["paare"], r["paare"])
            if pfad == standard:
                p, m, s, rest, jk = ("b_paar", "modell", "b_std", "std_minus_modell", "block_jk_std_minus_modell")
                gleich(z["JK40_P"], r["block_jk_paar_minus_modell"])
            else:
                p, m, s, rest, jk = ("P", "M", "S", "S_minus_M", "JK40_S_minus_M")
                for name in ("logd_von", "logd_bis", "muster"):
                    gleich(z[name], r[name])
            gleich(z["P"], r[p])
            gleich(z["M"], r[m])
            gleich(float(r[s]) - z["M"], r[rest])
            if "S" in z:
                gleich(z["S"], r[s])
                gleich(z["JK40_S"], r[jk])
                z["quelle_S"] += "|" + pfad
            else:
                z.update(S=float(r[s]), S_minus_M=float(r[s]) - z["M"], JK40_S=float(r[jk]), quelle_S=pfad)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="Wurzel des ausgecheckten PR-5-Repositorys")
    repo = parser.parse_args().repo.resolve()
    zeilen = {}
    archivprofile(repo, zeilen)
    testprofile(repo, zeilen)
    ergaenzen(repo, zeilen)
    if len(zeilen) != 258 or sum("S" in z for z in zeilen.values()) != 18:
        raise ValueError("Unerwartete Profilbelegung für den dokumentierten Datenstand")
    for (L, h, klasse, s), z in zeilen.items():
        if h == 12:
            gleich(z["M"], zeilen[L, 48, klasse, s]["M"])
        if s == "mittel":
            for name in ("P", "M", "S"):
                if name in z:
                    gleich(z[name], sum(zeilen[L, h, klasse, seite][name] for seite in SEITEN)/2)
    writer = csv.DictWriter(sys.stdout, SPALTEN, lineterminator="\n")
    writer.writeheader()
    writer.writerows(sorted(zeilen.values(), key=lambda z: (
        z["L"], z["h"], z["log10_y"], (*SEITEN, "mittel").index(z["seite"]))))


if __name__ == "__main__":
    main()
