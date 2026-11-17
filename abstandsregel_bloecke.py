#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 3 der Primzahlen-Pinnwand: die Abstandsregel – Messwerte in 100 getrennten Zählblöcken
==============================================================================================

Zweck: Die 36 Seiten (18 Abstände, größere und kleinere Zahl) sind nicht unabhängig, weil dieselben Primzahlen in Paaren
verschiedener Abstände vorkommen. Fehler für zusammengefasste Größen (Steigung, Mittel der Nullseiten) lassen sich deshalb
nicht aus den Einzelfehlern zusammensetzen. Dieses Programm zerlegt den Bereich bis 10^9 in 100 Blöcke von je 10^7 (nach
der kleineren Zahl p) und speichert für jede Seite den Beitrag jedes Blocks zum gewichteten Messwert F5.1 und zur Vorhersage.
Aus der Streuung der Blöcke lässt sich ein Fehler schätzen, der alle Abhängigkeiten zwischen den Seiten enthält.

Rechenweg: Der Messwert ist linear in den Zählungen. Für jede Seite gibt es deshalb eine Tafel G mit einem Wert je Fach,
so dass der Messwert die Summe von G über alle gezählten Zahlen ist (G = Rücktransformation der Gewichte a_S durch
Entkopplung und Walsh-Hadamard-Transformation). Verlangt wird: Die Blocksummen ergeben an den Zählständen 10^8, 2*10^8,
5*10^8 und 10^9 die Werte aus messung.json, die Vorhersagen die Werte aus vorhersage.json.

Aufruf:  python3 abstandsregel_bloecke.py       (etwa 6 Minuten, 3 GB Arbeitsspeicher)
Ausgabe: ausgabe/abstandsregel/bloecke.json
"""
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "abstandsregel")

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
K = len(L)
NS = 1 << K
PSI = {"-4": np.array([1, -1, 1, -1]), "8": np.array([1, -1, -1, 1]), "-8": np.array([1, 1, -1, -1])}
PSI_FUEHRER = {"-4": 4, "8": 8, "-8": 8}
ABSTAENDE = list(range(2, 37, 2))
H_MAX = max(ABSTAENDE)
X_MAX = 10 ** 9
ABSCHNITT = 5 * 10 ** 7                                  # Länge eines Siebabschnitts
BLOCK = 10 ** 7                                          # Länge eines Zählblocks
SEITEN = ("gross", "klein")


def ist_prim(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def legendre(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)


def mittelwerte(verboten):
    mu = []
    for l in L:
        erlaubt = [a for a in range(1, l) if (a - verboten) % l]
        mu.append(sum(legendre(a, l) for a in erlaubt) / len(erlaubt))
    return mu


def muster_auf(mu, q=None):
    """Wert jedes entkoppelten Musters auf einer Quadratzahl q² (F4.3). q = None: das Gewicht a_S."""
    g = np.ones(1)
    for l, m in zip(L, mu):
        g = np.concatenate([g, g * ((0.0 if q == l else 1.0) - m) / math.sqrt(1 - m * m)])
    return g


def wht(v):
    v = v.copy()
    h = 1
    while h < len(v):
        v = v.reshape(-1, 2, h)
        a, b = v[:, 0, :].copy(), v[:, 1, :].copy()
        v[:, 0, :], v[:, 1, :] = a + b, a - b
        v = v.reshape(-1)
        h *= 2
    return v


LOGM = np.zeros(1)
for l in L:
    LOGM = np.concatenate([LOGM, LOGM + math.log10(l)])
HAUPT = {psi: math.log10(PSI_FUEHRER[psi]) + LOGM <= 6.0 for psi in PSI}
assert sum(int(m.sum()) for m in HAUPT.values()) == 6222


def tafel(mu):
    """G[Fach]: Beitrag einer Zahl in diesem Fach zum gewichteten Messwert der Hauptfamilie. Dazu Summe der a_S²."""
    a = muster_auf(mu)
    saa = sum(float((a[HAUPT[psi]] ** 2).sum()) for psi in PSI)
    g = np.zeros((NS, 4))
    for psi, werte in PSI.items():
        y = np.where(HAUPT[psi], a, 0.0)                 # Gewichte a_S der Hauptfamilie ...
        for j in range(K):                               # ... durch die transponierte Entkopplung ...
            h = 1 << j
            v = y.reshape(-1, 2, h)
            s = math.sqrt(1 - mu[j] ** 2)
            v[:, 0, :] -= mu[j] / s * v[:, 1, :]
            v[:, 1, :] /= s
        g += np.outer(wht(y), werte)                     # ... und die Walsh-Hadamard-Transformation zurück auf die Fächer
    return (g / saa).astype(np.float32).reshape(-1), saa


MU = {h: dict(gross=mittelwerte(h), klein=mittelwerte(-h)) for h in ABSTAENDE}
G, SAA = {}, {}
for h in ABSTAENDE:
    for s in SEITEN:
        G[h, s], SAA[h, s] = tafel(MU[h][s])
print("Tafeln fertig", flush=True)

TAFEL = []
for j, l in enumerate(L):
    t = np.full(l, 1 << (j + 2), dtype=np.uint32)
    t[[a * a % l for a in range(1, l)]] = 0
    TAFEL.append(t)


def muster(n):
    m = ((n & 7) >> 1).astype(np.uint32)
    for l, t in zip(L, TAFEL):
        m |= t[n % l]
    return m


wurzel = math.isqrt(X_MAX + H_MAX) + 1
klein_sieb = np.ones(wurzel + 1, dtype=bool)
klein_sieb[:2] = False
for i in range(2, math.isqrt(wurzel) + 1):
    if klein_sieb[i]:
        klein_sieb[i * i::i] = False
SIEBPRIM = [int(p) for p in np.nonzero(klein_sieb)[0]]

N_BLOCK = X_MAX // BLOCK
JE_ABSCHNITT = ABSCHNITT // BLOCK
paare = {h: np.zeros(N_BLOCK, dtype=np.int64) for h in ABSTAENDE}
wert = {(h, s): np.zeros(N_BLOCK) for h in ABSTAENDE for s in SEITEN}
for lo in range(0, X_MAX, ABSCHNITT):
    hi = lo + ABSCHNITT
    feld = np.ones(ABSCHNITT + H_MAX, dtype=bool)        # Platz i gehört zur Zahl lo + 1 + i
    if lo == 0:
        feld[0] = False
    for p in SIEBPRIM:
        if p * p > hi + H_MAX:
            break
        feld[max(p * p, (lo + p) // p * p) - lo - 1::p] = False
    prim = np.nonzero(feld)[0].astype(np.int64) + lo + 1
    m_prim = muster(prim)
    im_abschnitt = (prim > 100) & (prim <= hi)
    kleinere = prim[im_abschnitt]
    block = (kleinere - 1 - lo) // BLOCK                 # Block der kleineren Zahl: (lo + k*BLOCK, lo + (k+1)*BLOCK]
    b0 = lo // BLOCK
    for h in ABSTAENDE:
        ort = np.searchsorted(prim, kleinere + h)
        ort[ort == len(prim)] = 0
        treffer = prim[ort] == kleinere + h
        bl = block[treffer]
        paare[h][b0:b0 + JE_ABSCHNITT] = np.bincount(bl, minlength=JE_ABSCHNITT)
        wert[h, "gross"][b0:b0 + JE_ABSCHNITT] = np.bincount(bl, weights=G[h, "gross"][m_prim[ort[treffer]]], minlength=JE_ABSCHNITT)
        wert[h, "klein"][b0:b0 + JE_ABSCHNITT] = np.bincount(bl, weights=G[h, "klein"][m_prim[im_abschnitt][treffer]], minlength=JE_ABSCHNITT)
    print(f"gesiebt bis {hi:.1e}", flush=True)

# Vorhersage je Block: Fast-Paare (q² − h, q²) und (q², q² + h), deren kleinere Zahl im Block liegt
Q = [q for q in SIEBPRIM if q * q > 100]
soll = {(h, s): np.zeros(N_BLOCK) for h in ABSTAENDE for s in SEITEN}
for h in ABSTAENDE:
    for s in SEITEN:
        a = muster_auf(MU[h][s])
        for q in Q:
            kleinere = q * q - h if s == "gross" else q * q
            if not (100 < kleinere <= X_MAX and ist_prim(q * q - h if s == "gross" else q * q + h)):
                continue
            beitrag = -0.5
            if q in L:                                   # q teilt manche Führer (F5.7)
                gq = muster_auf(MU[h][s], q)
                beitrag = -0.5 * sum(float((a[HAUPT[psi]] * gq[HAUPT[psi]]).sum()) for psi in PSI) / SAA[h, s]
            soll[h, s][(kleinere - 1) // BLOCK] += beitrag

# Abgleich mit messung.json und vorhersage.json an den vier Zählständen
with open(os.path.join(AUS, "messung.json"), encoding="utf-8") as f:
    M = json.load(f)["messung"]
with open(os.path.join(AUS, "vorhersage.json"), encoding="utf-8") as f:
    V = json.load(f)["vorhersage"]
geprueft = 0
for h in ABSTAENDE:
    for z in M[str(h)]:
        n = z["x"] // BLOCK
        assert int(paare[h][:n].sum()) == z["paare"]
        for s in SEITEN:
            assert abs(float(wert[h, s][:n].sum()) - z[f"{s}_schaetzung"]) < 2e-3, (h, s, z["x"])
            v = next(e for e in V[str(h)][s] if e["x"] == z["x"])
            assert abs(float(soll[h, s][:n].sum()) - v["vorhersage"]) < 1e-9, (h, s, z["x"])
            geprueft += 2
print(f"Abgleich: {geprueft} Blocksummen stimmen mit messung.json und vorhersage.json überein")

with open(os.path.join(AUS, "bloecke.json"), "w", encoding="utf-8") as f:
    json.dump(dict(block=BLOCK, bloecke=N_BLOCK, abstaende=ABSTAENDE, abgleich=geprueft,
                   paare={str(h): [int(v) for v in paare[h]] for h in ABSTAENDE},
                   summe_a2={f"{h}_{s}": SAA[h, s] for h in ABSTAENDE for s in SEITEN},
                   messwert={f"{h}_{s}": [round(float(v), 5) for v in wert[h, s]] for h in ABSTAENDE for s in SEITEN},
                   vorhersage={f"{h}_{s}": [round(float(v), 9) for v in soll[h, s]] for h in ABSTAENDE for s in SEITEN}), f)
print("OK – bloecke.json")
