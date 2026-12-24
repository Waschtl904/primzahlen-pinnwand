#!/usr/bin/env python3
"""Additive Block- und Seitenbeiträge zum Vorteil Q5−Q4 bei log10(y) = −1,60."""
import argparse
import csv
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np


SEITEN = ("gross", "klein")
KLASSE = -1.60
ABSTAENDE = (18, 24, 30)


def lade(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"))


def schreibe_csv(pfad, zeilen):
    with pfad.open("w", encoding="utf-8", newline="") as datei:
        writer = csv.DictWriter(datei, fieldnames=zeilen[0].keys(), lineterminator="\n")
        writer.writeheader()
        for zeile in zeilen:
            writer.writerow({k: format(v, ".15g") if isinstance(v, (float, np.floating)) else v
                             for k, v in zeile.items()})


def pruefe(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=2e-12)


def raenge(werte):
    """1 = größter Beitrag. Gemeinsame Ränge bei Bindungen."""
    _, inv, anz = np.unique(-np.asarray(werte), return_inverse=True, return_counts=True)
    return (np.cumsum(anz) - (anz - 1) / 2)[inv]


def richtungsgleich(a, b):
    return int(np.count_nonzero(a * b > 0))


def zelle(abschnitt, h, v4, v5, index5):
    """Zwei Seiten der gleichen 40 NPZ-Blöcke, gemeinsame Präzisionsmatrix je h."""
    seiten = [abschnitt.seite(h, s) for s in SEITEN]
    j = abschnitt.klasse(KLASSE)
    z = np.column_stack([s["b_block"][:, j] for s in seiten])
    b = z.sum(axis=0)
    ih = abschnitt.abstaende.index(h)
    n = abschnitt.paare[ih]
    w = n / n.sum()
    k = np.array([s["k"] for s in seiten])
    m4 = v4["rand"] - v4["anteil"] * k / 2
    m5 = np.array([v5["seiten"][f"{h}_{s}"]["theorie"][index5] for s in SEITEN])
    rest = z - w[:, None] * b
    kov = len(n) / (len(n) - 1) * (rest.T @ rest)
    l = np.linalg.cholesky(kov)
    praezision = np.linalg.solve(l.T, np.linalg.solve(l, np.eye(2)))
    richtung = m4 - m5
    zielmitte = (m4 + m5) / 2
    d_block = z - w[:, None] * zielmitte
    q4 = (b - m4) @ praezision @ (b - m4)
    q5 = (b - m5) @ praezision @ (b - m5)
    vorteil = q5 - q4
    paarkontrast = 2 * d_block @ praezision @ richtung

    # Alternative Zuordnung des datenabhängigen k-Anteils im Mittelpunkt.
    # Richtung und Präzision stammen weiter aus dem vollständigen Abschnitt.
    k_block = abschnitt.dK[ih].T / seiten[0]["einheit"]
    m4_block = w[:, None] * v4["rand"] - v4["anteil"] * k_block / 2
    pruefe(m4_block.sum(axis=0), m4)
    mit_lokalem_k = (2 * z - m4_block - w[:, None] * m5) @ praezision @ richtung
    pruefe(mit_lokalem_k.sum(), vorteil)

    # Quadratische Form in physikalischen Seitenkoordinaten, halber Kreuzterm je Seite.
    eigene_terme = 2 * d_block * np.diag(praezision) * richtung
    kreuz = 2 * praezision[0, 1] * (d_block[:, 0] * richtung[1] + d_block[:, 1] * richtung[0])
    seitenanteile = eigene_terme + kreuz[:, None] / 2
    marginal = 2 * d_block * richtung / np.diag(kov)
    # Zweite Konvention: mittlerer Gewinn beim Hinzufügen einer Seite in beiden Reihenfolgen.
    shapley = (marginal + paarkontrast[:, None] - marginal[:, ::-1]) / 2
    ueber = paarkontrast - w * vorteil
    rang = raenge(paarkontrast)
    rang_ueber = raenge(ueber)
    pruefe(paarkontrast, seitenanteile.sum(axis=1))
    pruefe(paarkontrast, shapley.sum(axis=1))
    pruefe(paarkontrast.sum(), vorteil)
    pruefe(ueber.sum(), 0)
    pruefe(marginal.sum(axis=0), ((b - m5)**2 - (b - m4)**2) / np.diag(kov))

    bloecke = []
    for i, block in enumerate(range(1, len(n) + 1)):
        bloecke.append(dict(h=h, block=block, paare=int(n[i]), paaranteil=w[i],
                            b_beitrag_gross=z[i, 0], b_beitrag_klein=z[i, 1],
                            eigener_term_gross=eigene_terme[i, 0], eigener_term_klein=eigene_terme[i, 1],
                            kreuzterm=kreuz[i], anteil_gross=seitenanteile[i, 0], anteil_klein=seitenanteile[i, 1],
                            vorteil_v4=paarkontrast[i], rang=rang[i], referenz_paaranteil=w[i] * vorteil,
                            ueber_paaranteil=ueber[i], rang_ueber_paaranteil=rang_ueber[i],
                            vorteil_v4_mit_lokalem_k=mit_lokalem_k[i]))
    quartale = []
    for viertel, gruppe in enumerate(np.array_split(np.arange(len(n)), 4), start=1):
        gross, klein = seitenanteile[gruppe].sum(axis=0)
        quartale.append(dict(h=h, viertel=viertel, erster_block=gruppe[0]+1, letzter_block=gruppe[-1]+1,
                             paaranteil=w[gruppe].sum(), anteil_gross=gross, anteil_klein=klein,
                             vorteil_v4=paarkontrast[gruppe].sum(), ueber_paaranteil=ueber[gruppe].sum(),
                             vorteil_v4_mit_lokalem_k=mit_lokalem_k[gruppe].sum()))
    gesamtergebnisse = []
    for s, name in enumerate(SEITEN):
        gesamtergebnisse.append(dict(h=h, seite=name, messwert=b[s], k=k[s], modell4=m4[s], modell5=m5[s],
                                     blockfehler=np.sqrt(kov[s, s]), kovarianz=kov[0, 1],
                                     korrelation=kov[0, 1] / np.sqrt(kov[0, 0] * kov[1, 1]),
                                     q4_paar=q4, q5_paar=q5, vorteil_v4_paar=vorteil,
                                     marginal_allein=marginal[:, s].sum(), eigener_term=eigene_terme[:, s].sum(),
                                     halber_kreuzterm=kreuz.sum()/2, anteil_gekop=seitenanteile[:, s].sum(),
                                     anteil_shapley=shapley[:, s].sum()))
    return bloecke, quartale, gesamtergebnisse


def gemeinsam(blockliste):
    zeilen = []
    for h1, h2 in combinations(ABSTAENDE, 2):
        a, b = [np.array([z["vorteil_v4"] for z in blockliste if z["h"] == h]) for h in (h1, h2)]
        ua, ub = [np.array([z["ueber_paaranteil"] for z in blockliste if z["h"] == h]) for h in (h1, h2)]
        ra, rb = raenge(a), raenge(b)
        top = np.flatnonzero((ra <= 5) & (rb <= 5)) + 1
        zeilen.append(dict(h1=h1, h2=h2, bloecke=len(a), beide_fuer_v4=int(np.sum((a > 0) & (b > 0))),
                           beide_fuer_v5=int(np.sum((a < 0) & (b < 0))), gleiches_vorzeichen=richtungsgleich(a, b),
                           pearson_beitraege=np.corrcoef(a, b)[0, 1], spearman_beitraege=np.corrcoef(ra, rb)[0, 1],
                           pearson_ueber_paaranteil=np.corrcoef(ua, ub)[0, 1],
                           schnitt_top5=len(top), blocknummern_schnitt_top5=" ".join(map(str, top))))
    return zeilen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Repository-Stamm")
    parser.add_argument("--ausgabe", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo))
    from versuch5_lesen import Abschnitt

    daten = repo / "ausgabe"
    v4 = next(m for m in lade(daten/"versuch4"/"modell.json")["modell"] if round(m["log_y"], 2) == KLASSE)
    v5 = lade(daten/"versuch5"/"vorhersage.json")
    index5 = [kl["log_y"] for kl in v5["klassen"]].index(KLASSE)
    abschnitt = Abschnitt("test_1e9")
    if (abschnitt.lo, abschnitt.nb, tuple(abschnitt.abstaende)) != (10**9, 40, ABSTAENDE):
        raise ValueError("Unerwartete Folgeprobe")
    bloecke, viertel, seiten = [], [], []
    for h in ABSTAENDE:
        einzel, gruppiert, summen = zelle(abschnitt, h, v4, v5, index5)
        bloecke.extend(einzel)
        viertel.extend(gruppiert)
        seiten.extend(summen)
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    for name, inhalt in (("blockbeitraege", bloecke), ("viertelbeitraege", viertel),
                         ("seitenbeitraege", seiten), ("blockueberlappung", gemeinsam(bloecke))):
        schreibe_csv(args.ausgabe / (name + ".csv"), inhalt)


if __name__ == "__main__":
    main()
