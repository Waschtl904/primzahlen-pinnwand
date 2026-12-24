#!/usr/bin/env python3
"""Prüft die Einzelprimzahl-Norm des archivierten h=12-Kerns bei log10(y)=-1,60.

Aufruf aus der Repository-Wurzel: python3 .../einzelkern.py --repo . > einzelkern.csv
Nur archivierte Musterparameter und Zellaggregate. Die Koeffizienten sind rational.
"""
import argparse
import csv
from decimal import Decimal as D, localcontext
import json
from math import isqrt, prod
from pathlib import Path
import sys


ZELLEN = "pruefung/2026-12-23/profildiagnose/flanken_h12/zellgewichtung/zellen.csv"
PI = D("3.1415926535897932384626433832795028841971693993751")


def teilprodukte(primzahlen, grenze):
    """Alle Teilmasken bis zur größten benötigten ungeraden Führerkomponente."""
    produkte = {}

    def ergaenze(start, maske, wert):
        produkte[maske] = wert
        for j in range(start, len(primzahlen)):
            produkt = wert * primzahlen[j]
            if produkt > grenze:
                break
            ergaenze(j + 1, maske | (1 << j), produkt)

    ergaenze(0, 0, 1)
    return produkte


def bitstellen(maske):
    while maske:
        bit = maske & -maske
        yield bit.bit_length() - 1
        maske ^= bit


def koeffizienten(primzahlen, produkte, vier_acht, unten, oben, vorzeichen):
    # µ_j = vorzeichen[j]/(l_j-2). Der gemeinsame Nenner H hebt alle Brüche auf.
    nenner = [l - 2 + e for l, e in zip(primzahlen, vorzeichen)]
    H = prod(nenner)
    kern = {maske: vier_acht * d for maske, d in produkte.items()
            if unten <= (vier_acht*d)**2 < oben}
    z = 0
    koeff = {}
    for maske in kern:
        js = list(bitstellen(maske))
        faktor = H // prod(nenner[j] for j in js)
        koeff[maske] = faktor
        z += faktor * prod(primzahlen[j] - 2 - vorzeichen[j] for j in js)
    # Der lokale Faktor für jede im Rohmuster vorkommende Primzahl ist
    # ((l_j-2) χ_j - vorzeichen[j]) / (l_j-2+vorzeichen[j]).
    for j, l in enumerate(primzahlen):
        bit = 1 << j
        for maske in list(koeff):
            if maske & bit:
                hoch = koeff[maske]
                tief = maske ^ bit
                koeff[tief] = koeff.get(tief, 0) - vorzeichen[j] * hoch
                koeff[maske] = (l-2) * hoch
    # Auswertung an den beiden Zeichentupeln (+1,...,+1) und (-1,...,-1).
    if sum(koeff.values()) != z or sum((-1)**m.bit_count()*a for m, a in koeff.items()) != H*sum((-1)**m.bit_count() for m in kern):
        raise ValueError("Fehler in der Charakterentwicklung")
    return H, z, kern, koeff


def schrankensumme(t, norm, logmoment):
    """Summe |cχ| B_D(t). B_D ist affin in log(|D|), die Norm ist in cχ enthalten."""
    u = D(t).ln()
    return D(t).sqrt() * ((1/(2*PI) + 3/u)*logmoment + 2*(u/(8*PI) + 1/(4*PI) + 6/u)*norm)


def rechnung(repo, zelldatei):
    sys.path.insert(0, str(repo / "pruefung/2026-11-19/versuch5/counts"))
    from pilot_v5 import L, leg
    profil = json.loads((repo / "ausgabe/versuch5/theorie_erkundung_1e9.json").read_text())
    band, = [z for z in profil["klassen"] if z["log_y"] == -1.6]
    unten, oben = (10**int(2*band[k]) for k in ("von", "bis"))
    lo = int(profil["lo"])
    produkte = teilprodukte(L, isqrt(oben - 1)//4)
    with zelldatei.open(encoding="utf-8", newline="") as datei:
        zellen = list(csv.DictReader(datei))
    resultate = []
    for seite, richtung, verschiebung in (("gross", 12, 12), ("klein", -12, 0)):
        e = [-leg(richtung, l) for l in L]
        teil = [r for r in zellen if r["seite"] == seite]
        schluessel = {(int(r["block"]), int(r["rest35"])) for r in teil}
        if len(teil) != 1400 or schluessel != {(b, a) for b in range(1, 41) for a in range(35)}:
            raise ValueError(f"Unvollständige oder abweichende Zellpopulation für {seite}")
        n = sum(int(r["n_einzel"]) for r in teil)
        roh = sum(D(r["w_mitte"]) for r in teil)
        zsum = 0
        normzaehler = 0
        logzaehler = D(0)
        rohanzahl = 0
        grenzen = []
        # ψ8 und ψ−8 haben verschiedene Charaktere, aber dieselben Beträge und Führer.
        for f, mehrfach in ((4, 1), (8, 2)):
            H, z, kern, c = koeffizienten(L, produkte, f, unten, oben, e)
            rohanzahl += mehrfach * len(kern)
            grenzen.extend([min(kern.values()), max(kern.values())])
            zsum += mehrfach * z
            gewicht = sum(map(abs, c.values()))
            normzaehler += mehrfach * gewicht
            # log(f·Produkt l_j) in eine Summe von nur 22 Logarithmen auflösen.
            massen = [0] * len(L)
            for maske, wert in c.items():
                for j in bitstellen(maske):
                    massen[j] += abs(wert)
            logzaehler += mehrfach*(gewicht*D(f).ln() + sum(v*D(l).ln() for v, l in zip(massen, L)))
        if rohanzahl != band["muster"]:
            raise ValueError("Abweichende Zahl der Eingangsmuster")
        norm = D(normzaehler)/zsum
        logmoment = logzaehler/zsum
        a, b = lo + verschiebung, 2*lo + verschiebung
        skala = (D(lo)*D(2).sqrt()).sqrt()/n
        deckel = skala*(schrankensumme(a, norm, logmoment) + schrankensumme(b, norm, logmoment))
        resultate.append(dict(seite=seite, links_offen=a, rechts_geschlossen=b, n=n,
                              muster=rohanzahl, rohfuehrer_min=min(grenzen), rohfuehrer_max=max(grenzen),
                              Z=D(zsum)/H, l1_zaehler=normzaehler, l1_nenner=zsum,
                              l1_norm=norm, l1_logfuehrer=logmoment, skala=skala,
                              T_alle=skala*roh, deckel_betrag_T=deckel))
    return resultate


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--zellen", type=Path, help="Alternativer Ort der archivierten zellen.csv")
    args = parser.parse_args()
    repo = args.repo.resolve()
    with localcontext() as kontext:
        kontext.prec = 48
        ergebnis = rechnung(repo, args.zellen or repo / ZELLEN)
    out = csv.DictWriter(sys.stdout, fieldnames=ergebnis[0], lineterminator="\n")
    out.writeheader()
    for r in ergebnis:
        out.writerow({k: format(v, ".15g") if isinstance(v, D) else v for k, v in r.items()})
