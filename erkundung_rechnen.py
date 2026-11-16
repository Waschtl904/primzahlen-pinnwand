#!/usr/bin/env python3
"""Erkundungslauf: zählt bis 10^10 und speichert Zwischenstände für spätere Auswertungen.

Gespeichert wird an logarithmisch verteilten Stellen x (40 pro Zehnerpotenz):
  rest2520   Primzahlen ≤ x je Rest mod 2520 (daraus folgen 30, 60, 210, 360)
  zwilling   Zwillingspaare (p, p+2) mit p ≤ x je Rest von p mod 360
  senkrecht  Paare (n, n+W) beide prim, n ≤ x, für W = 30, 60, 210, 360
  folge30    aufeinanderfolgende Primzahlen (p, p') mit p ≤ x je Restepaar mod 30
Laufzeit: einige Minuten. Ergebnis: ausgabe/erkundung/daten/zaehlung_bis_1e10.npz
"""
import os
import sys
import time

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ausgabe", "erkundung", "daten")
os.makedirs(OUT, exist_ok=True)
X_MAX = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10 ** 10
BLOCK = 20_000_000          # Zahlen je Block (nur ungerade werden gespeichert)
UEBER = 600                 # Überlappung, damit Paare über die Blockgrenze stimmen (größte Lücke < 10^11: 464)
SENKRECHT = (30, 60, 210, 360)

wurzel = int((X_MAX + BLOCK + UEBER) ** 0.5) + 2
s = np.ones(wurzel + 1, dtype=bool)
s[:2] = False
for i in range(2, int(wurzel ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = False
BASIS = [int(p) for p in np.nonzero(s)[0][1:]]     # ungerade Primzahlen

stellen = sorted({int(round(10 ** (k / 40))) for k in range(120, 40 * round(np.log10(X_MAX)) + 1)})
stellen = [x for x in stellen if x <= X_MAX]

rest = np.zeros(2520, dtype=np.int64); rest[2] = 1            # die 2 gleich mitzählen
zw = np.zeros(360, dtype=np.int64)
senk = np.zeros(len(SENKRECHT), dtype=np.int64)
folge = np.zeros(900, dtype=np.int64); folge[2 * 30 + 3] = 1  # Übergang 2 → 3
erg = {k: [] for k in ("x", "rest2520", "zwilling", "senkrecht", "folge30")}
groesste_luecke = 0
start = time.time()
zeiger = 0
m = BLOCK // 2
for lo in range(0, X_MAX, BLOCK):
    hi = lo + BLOCK + UEBER
    f = np.ones((BLOCK + UEBER) // 2, dtype=bool)            # f[i] steht für n = lo + 1 + 2i
    for p in BASIS:
        if p * p >= hi:
            break
        a = max(p * p, -(-(lo + 1) // p) * p)
        if a % 2 == 0:
            a += p
        f[(a - lo - 1) // 2::p] = False
    if lo == 0:
        f[0] = False
    alle = lo + 1 + 2 * np.nonzero(f)[0]                      # Primzahlen im Block samt Überlappung
    n_innen = int(np.searchsorted(alle, lo + BLOCK, side="right"))
    assert n_innen < len(alle), "Überlappung enthält keine Primzahl"
    prim, nachf = alle[:n_innen], alle[1:n_innen + 1]
    groesste_luecke = max(groesste_luecke, int((nachf - prim).max()))
    zwill = lo + 1 + 2 * np.nonzero(f[:m] & f[1:m + 1])[0]
    senkr = [lo + 1 + 2 * np.nonzero(f[:m] & f[w // 2:m + w // 2])[0] for w in SENKRECHT]
    grenzen = [x for x in stellen[zeiger:] if x <= lo + BLOCK] + [None]
    i0 = j0 = 0
    k0 = [0] * len(SENKRECHT)
    for x in grenzen:
        i1 = len(prim) if x is None else int(np.searchsorted(prim, x, side="right"))
        j1 = len(zwill) if x is None else int(np.searchsorted(zwill, x, side="right"))
        rest += np.bincount(prim[i0:i1] % 2520, minlength=2520)
        zw += np.bincount(zwill[j0:j1] % 360, minlength=360)
        folge += np.bincount((prim[i0:i1] % 30) * 30 + nachf[i0:i1] % 30, minlength=900)
        for nr, arr in enumerate(senkr):
            k1 = len(arr) if x is None else int(np.searchsorted(arr, x, side="right"))
            senk[nr] += k1 - k0[nr]
            k0[nr] = k1
        i0, j0 = i1, j1
        if x is not None:
            erg["x"].append(x); erg["rest2520"].append(rest.copy()); erg["zwilling"].append(zw.copy())
            erg["senkrecht"].append(senk.copy()); erg["folge30"].append(folge.copy())
            zeiger += 1
    if (lo // BLOCK) % 250 == 0:
        print(f"{lo + BLOCK:>14,} fertig nach {time.time() - start:6.1f} s", flush=True)

# Gegenchecks gegen bekannte Werte
PI = {10 ** 6: 78498, 10 ** 7: 664579, 10 ** 8: 5761455, 10 ** 9: 50847534, 10 ** 10: 455052511,
      10 ** 11: 4118054813}
ZW = {10 ** 6: 8169, 10 ** 7: 58980, 10 ** 8: 440312, 10 ** 9: 3424506, 10 ** 10: 27412679,
      10 ** 11: 224376048}
for x, r, z in zip(erg["x"], erg["rest2520"], erg["zwilling"]):
    if x in PI:
        assert int(r.sum()) == PI[x], (x, int(r.sum()))
        assert int(z.sum()) == ZW[x], (x, int(z.sum()))
        print(f"π({x:.0e}) = {int(r.sum())}, Zwillingspaare = {int(z.sum())} – stimmt mit den bekannten Werten überein")
np.savez_compressed(os.path.join(OUT, f"zaehlung_bis_1e{round(np.log10(X_MAX))}.npz"),
                    x=np.array(erg["x"]), rest2520=np.array(erg["rest2520"]), zwilling=np.array(erg["zwilling"]),
                    senkrecht=np.array(erg["senkrecht"]), folge30=np.array(erg["folge30"]),
                    senkrecht_w=np.array(SENKRECHT), groesste_luecke=groesste_luecke)
print(f"OK – {len(erg['x'])} Zwischenstände, größte Lücke {groesste_luecke}, {time.time() - start:.0f} s")
