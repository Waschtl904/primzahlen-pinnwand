#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 2 der Primzahlen-Pinnwand: Zeichensummen zum Nachrechnen ausgeben.

Die Fachzählungen des Siebs (quadratpartner.c) sind zu groß für das Repository (235 MB je Zählstand).
Dieses Skript schreibt deshalb das heraus, woraus sich jede gedruckte Zahl von Versuch 2 nachrechnen lässt:
für alle 42.654 Muster mit Führer bis 10^8 und für jeden Zählstand ab 10^8 die rohen, ganzzahligen Summen

    T_gross = Summe von chi(p+h) über alle Paare (p, p+h) mit 100 < p <= x
    T_klein = Summe von chi(p)   über dieselben Paare
    C_prim  = Summe von chi(p)   über alle Primzahlen 100 < p <= x

Ausgabe:
    ausgabe/quadratpartner/daten/zeichensummen.npz    (Felder siehe unten)
    ausgabe/quadratpartner/daten/musterfamilie.csv    (Liste aller 42.654 Muster)

Aufruf:  python3 quadratpartner_export.py [ROHDATENORDNER [GRENZE_ABSTAND_4_UND_6 [AUSGABEORDNER]]]   (ca. 5 Minuten, 2 GB)
Ohne das zweite und dritte Argument entsteht genau der Stand der Blätter. Mit "5e11 ausgabe/quadratpartner/paare_bis_5e11"
entstehen die Zeichensummen der Erweiterung (Blatt Z7) in einem eigenen Ordner; die Musterliste wird dann nicht neu geschrieben.
Nachrechnen ohne Rohdaten:  python3 formeln_pruefen.py
"""
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
ROH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, "rohdaten")
EIGENER_ORDNER = len(sys.argv) > 3
DATEN = sys.argv[3] if EIGENER_ORDNER else os.path.join(HIER, "ausgabe", "quadratpartner", "daten")

K = 21
L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
NS = 1 << K
PSI = {-4: np.array([1, -1, 1, -1]), 8: np.array([1, -1, -1, 1]), -8: np.array([1, 1, -1, -1])}   # Werte bei n = 1, 3, 5, 7 mod 8
PSI_FUEHRER = {-4: 4, 8: 8, -8: 8}
FELD = {2: (0, 1), 4: (3, 4), 6: (5, 6)}                 # (größere Zahl, kleinere Zahl) in der Fachdatei
FELD_PRIM = 2
GRENZE_LOG = 8.0                                         # Führer bis 10^8
GEGENPROBE_BIS = int(float(sys.argv[2])) if len(sys.argv) > 2 else 2 * 10 ** 11   # wie in quadratpartner_auswerten.py: Cousins, Sechser-Paare bis hier


def wht(v):
    """Walsh-Hadamard-Transformation: aus den Fachzählungen werden die Summen der Legendre-Produkte."""
    v = v.astype(np.int64).copy()
    h = 1
    while h < len(v):
        v = v.reshape(-1, 2, h)
        a, b = v[:, 0, :].copy(), v[:, 1, :].copy()
        v[:, 0, :] = a + b
        v[:, 1, :] = a - b
        v = v.reshape(-1)
        h *= 2
    return v


# ---------------------------------------------------------------- die Musterfamilie
logm = np.zeros(1)
for l in L:
    logm = np.concatenate([logm, logm + math.log10(l)])
masken, psis, fuehrer, diskr = [], [], [], []
auswahl = {}                                             # psi -> Indizes der Teilmengen S mit Führer <= 10^8
for psi in PSI:
    idx = np.nonzero(math.log10(PSI_FUEHRER[psi]) + logm <= GRENZE_LOG)[0]
    auswahl[psi] = idx
    for s in idx:
        m, d = 1, psi
        for j in range(K):
            if s >> j & 1:
                m *= L[j]
                d *= L[j] if L[j] % 4 == 1 else -L[j]    # Kronecker-Symbol (d/n) = psi(n) * Produkt der (n/l)
        masken.append(int(s)); psis.append(psi); fuehrer.append(PSI_FUEHRER[psi] * m); diskr.append(d)
masken, psis, fuehrer, diskr = map(np.array, (masken, psis, fuehrer, diskr))
assert int((fuehrer <= 10 ** 6).sum()) == 6222 and int((fuehrer > 10 ** 6).sum()) == 36432 and (np.abs(diskr) == fuehrer).all()

with open(os.devnull if EIGENER_ORDNER else os.path.join(DATEN, "musterfamilie.csv"), "w", encoding="utf-8") as f:
    f.write("nr;familie;psi;primfaktoren_von_m;fuehrer;d_kronecker\n")
    for i in range(len(masken)):
        teiler = "·".join(str(L[j]) for j in range(K) if masken[i] >> j & 1) or "1"
        f.write(f"{i};{'haupt' if fuehrer[i] <= 10 ** 6 else 'zweite'};{psis[i]};{teiler};{fuehrer[i]};{diskr[i]}\n")

# ---------------------------------------------------------------- Zählstände einlesen
laeufe = []
for name in sorted(os.listdir(ROH)):
    if name.startswith("zaehlung_"):
        for zeile in open(os.path.join(ROH, name)):
            laeufe.append(tuple(map(int, zeile.split())))
laeufe.sort()
assert laeufe and laeufe[0][0] == 0
for i in range(1, len(laeufe)):
    assert laeufe[i][0] == laeufe[i - 1][1], "Zählstände schließen nicht aneinander an"

summe = np.zeros((7, NS, 4), dtype=np.int64)
alle_felder = True
aus = {h: dict(x=[], paare=[], gross=[], klein=[]) for h in FELD}
prim = dict(x=[], primzahlen=[], C=[])
for lauf in laeufe:
    hi = lauf[1]
    roh = np.fromfile(os.path.join(ROH, f"faecher_{hi}.bin"), dtype=np.uint32).reshape(-1, NS, 4)
    alle_felder = alle_felder and roh.shape[0] == 7
    summe[:roh.shape[0]] += roh
    if hi < 10 ** 8:
        continue
    prim["x"].append(hi)
    prim["primzahlen"].append(int(summe[FELD_PRIM].sum()))
    prim["C"].append(np.concatenate([wht(summe[FELD_PRIM] @ PSI[psi])[auswahl[psi]] for psi in PSI]))
    for h, (ig, ik) in FELD.items():
        if h != 2 and not (alle_felder and hi <= GEGENPROBE_BIS):
            continue
        aus[h]["x"].append(hi)
        aus[h]["paare"].append(int(summe[ig].sum()))
        aus[h]["gross"].append(np.concatenate([wht(summe[ig] @ PSI[psi])[auswahl[psi]] for psi in PSI]))
        aus[h]["klein"].append(np.concatenate([wht(summe[ik] @ PSI[psi])[auswahl[psi]] for psi in PSI]))
    print(f"x = {hi:.0e} fertig", flush=True)

felder = dict(maske=masken.astype(np.int32), psi=psis.astype(np.int8), fuehrer=fuehrer.astype(np.int64), d=diskr.astype(np.int64),
              primzahlen_L=np.array(L, dtype=np.int16),
              prim_x=np.array(prim["x"], dtype=np.int64), prim_anzahl=np.array(prim["primzahlen"], dtype=np.int64),
              prim_C=np.array(prim["C"], dtype=np.int32))
for h in FELD:
    felder[f"h{h}_x"] = np.array(aus[h]["x"], dtype=np.int64)
    felder[f"h{h}_paare"] = np.array(aus[h]["paare"], dtype=np.int64)
    for seite in ("gross", "klein"):
        a = np.array(aus[h][seite])
        assert np.abs(a).max() < 2 ** 31
        felder[f"h{h}_T_{seite}"] = a.astype(np.int32)
np.savez_compressed(os.path.join(DATEN, "zeichensummen.npz"), **felder)
print("OK –", len(masken), "Muster,", {h: len(aus[h]["x"]) for h in FELD}, "Zählstände")
