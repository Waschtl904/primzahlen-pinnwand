#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 4 der Primzahlen-Pinnwand: Wann gilt −K/2? – Zählung eines Abschnitts in getrennten Blöcken
===================================================================================================

Zählt die Primzahlpaare (p, p + h) mit LO < p <= 2·LO für die angegebenen Abstände, in 40 Blöcken gleicher Länge.
Für jeden Block, jede Seite (größere, kleinere Zahl) und jede Führerklasse (halbe Zehnerpotenzen von 10^0,5 bis 10^14,
alle 3 · 2^21 Muster) wird die Summe Σ a_S · C_S der entkoppelten Zeichensummen gespeichert. Der gewichtete Messwert F5.1
einer Klasse ist diese Summe, über die Blöcke addiert und durch Σ a_S² geteilt. Weil jeder Block alle Seiten zugleich
liefert, lassen sich aus der Streuung der Blöcke Fehler schätzen, die die Abhängigkeiten zwischen den Seiten enthalten.

Zählweg: numpy-Sieb wie in abstandsregel_zaehlen.py. Mit einem Rohdatenordner von quadratpartner.c als drittem Argument
werden zusätzlich die Abstände 2, 4, 6 gezählt und Fach für Fach mit der Datei faecher_<2·LO>.bin verglichen.

Aufruf:  python3 versuch4_zaehlen.py [LO [ABSTÄNDE [ROHDATENORDNER]]]     Standard: 1e9  12,36
Ausgabe: ausgabe/versuch4/bloecke_<LO>.json und hauptfamilie_<LO>.npz (rohe Zeichensummen der 6.222 Muster je Block)
"""
import json
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch4")
LO = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10 ** 9
ABSTAENDE = [int(h) for h in sys.argv[2].split(",")] if len(sys.argv) > 2 else [12, 36]
ROH = sys.argv[3] if len(sys.argv) > 3 else None
HI = 2 * LO
N_BLOCK = 40
BLOCK = (HI - LO) // N_BLOCK
ABSCHNITT = 2 * BLOCK
ABGLEICH = {2: (0, 1), 4: (3, 4), 6: (5, 6)} if ROH else {}      # Abstand -> Felder (größere, kleinere Zahl) in der Fachdatei
H_MAX = max(ABSTAENDE + list(ABGLEICH))

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
K = len(L)
NS = 1 << K
PSI = {"-4": np.array([1, -1, 1, -1]), "8": np.array([1, -1, -1, 1]), "-8": np.array([1, 1, -1, -1])}
PSI_FUEHRER = {"-4": 4, "8": 8, "-8": 8}
KANTEN = np.round(np.arange(0.5, 14.01, 0.5), 2)         # Klassen von log10(Führer), wie in versuch4_erkunden.py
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


def gewichte(mu):
    a = np.ones(1)
    for m in mu:
        a = np.concatenate([a, a * (1 - m) / math.sqrt(1 - m * m)])
    return np.concatenate([a] * 3)


def wht(v):
    v = v.astype(np.int64).copy()
    h = 1
    while h < len(v):
        v = v.reshape(-1, 2, h)
        a, b = v[:, 0, :].copy(), v[:, 1, :].copy()
        v[:, 0, :], v[:, 1, :] = a + b, a - b
        v = v.reshape(-1)
        h *= 2
    return v


def entkorrelieren(t, mu):
    c = t.astype(np.float64)
    for j in range(K):
        h = 1 << j
        v = c.reshape(-1, 2, h)
        v[:, 1, :] = (v[:, 1, :] - mu[j] * v[:, 0, :]) / math.sqrt(1 - mu[j] ** 2)
    return c


LOGM = np.zeros(1)
for l in L:
    LOGM = np.concatenate([LOGM, LOGM + math.log10(l)])
FUEHRER_LOG = np.concatenate([math.log10(PSI_FUEHRER[psi]) + LOGM for psi in PSI])
KLASSE = np.digitize(FUEHRER_LOG, KANTEN) - 1
GUELTIG = (KLASSE >= 0) & (KLASSE < len(KANTEN) - 1)
NK = len(KANTEN) - 1
HAUPT = FUEHRER_LOG <= 6.0
assert int(HAUPT.sum()) == 6222
MU = {(h, s): mittelwerte(h if s == "gross" else -h) for h in ABSTAENDE for s in SEITEN}
A = {k: gewichte(m) for k, m in MU.items()}
SAA = {k: np.bincount(KLASSE[GUELTIG], weights=(a ** 2)[GUELTIG], minlength=NK) for k, a in A.items()}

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


wurzel = math.isqrt(HI + H_MAX) + 1
klein_sieb = np.ones(wurzel + 1, dtype=bool)
klein_sieb[:2] = False
for i in range(2, math.isqrt(wurzel) + 1):
    if klein_sieb[i]:
        klein_sieb[i * i::i] = False
SIEBPRIM = [int(p) for p in np.nonzero(klein_sieb)[0]]

paare = {h: [] for h in ABSTAENDE}
sac = {k: [] for k in MU}
haupt_roh = {k: [] for k in MU}
abgleich = {(h, s): np.zeros(4 * NS, dtype=np.int64) for h in ABGLEICH for s in SEITEN}
for lo in range(LO, HI, ABSCHNITT):
    hi = lo + ABSCHNITT
    feld = np.ones(ABSCHNITT + H_MAX, dtype=bool)        # Platz i gehört zur Zahl lo + 1 + i
    for p in SIEBPRIM:
        if p * p > hi + H_MAX:
            break
        feld[max(p * p, (lo + p) // p * p) - lo - 1::p] = False
    prim = np.nonzero(feld)[0].astype(np.int64) + lo + 1
    m_prim = muster(prim)
    im_abschnitt = prim <= hi
    kleinere = prim[im_abschnitt]
    block = (kleinere - 1 - lo) // BLOCK                 # 0 oder 1
    for h in sorted(set(ABSTAENDE) | set(ABGLEICH)):     # jeder Abstand nur einmal, auch wenn er gemessen und abgeglichen wird
        ort = np.searchsorted(prim, kleinere + h)
        ort[ort == len(prim)] = 0
        treffer = prim[ort] == kleinere + h
        m_seite = dict(gross=m_prim[ort[treffer]], klein=m_prim[im_abschnitt][treffer])
        if h in ABGLEICH:
            for s in SEITEN:
                abgleich[h, s] += np.bincount(m_seite[s], minlength=4 * NS)
        if h not in ABSTAENDE:
            continue
        for b in range(2):
            wahl = block[treffer] == b
            paare[h].append(int(wahl.sum()))
            for s in SEITEN:
                f = np.bincount(m_seite[s][wahl], minlength=4 * NS).reshape(NS, 4)
                t = np.concatenate([wht(f @ werte) for werte in PSI.values()])
                c = np.concatenate([entkorrelieren(t[i * NS:(i + 1) * NS], MU[h, s]) for i in range(3)])
                sac[h, s].append(np.bincount(KLASSE[GUELTIG], weights=(A[h, s] * c)[GUELTIG], minlength=NK))
                haupt_roh[h, s].append(t[HAUPT].astype(np.int32))
    print(f"gezählt bis {hi:.3e}", flush=True)

geprueft = 0
if ROH:
    roh = np.fromfile(os.path.join(ROH, f"faecher_{HI}.bin"), dtype=np.uint32).reshape(7, -1)
    for h, felder in ABGLEICH.items():
        for s, feld in zip(SEITEN, felder):
            assert np.array_equal(abgleich[h, s], roh[feld]), f"Abstand {h}, {s}: Fächer weichen von quadratpartner.c ab"
            geprueft += 1
    print(f"Abgleich: {geprueft} Fachfelder (je {4 * NS} Fächer) für h = 2, 4, 6 stimmen mit quadratpartner.c überein")

# Fast-Paare, deren kleinere Zahl im Abschnitt liegt, je Block
dK = {}
for h in ABSTAENDE:
    for s in SEITEN:
        dK[h, s] = [0] * N_BLOCK
        for q in SIEBPRIM:
            kleinere = q * q - h if s == "gross" else q * q
            if LO < kleinere <= HI and ist_prim(q * q - h if s == "gross" else q * q + h):
                dK[h, s][(kleinere - 1 - LO) // BLOCK] += 1

name = f"{LO:.0e}".replace("+", "").replace("e0", "e")
with open(os.path.join(AUS, f"bloecke_{name}.json"), "w", encoding="utf-8") as f:
    json.dump(dict(lo=LO, hi=HI, bloecke=N_BLOCK, kanten=[float(k) for k in KANTEN], abgleich_fachfelder=geprueft,
                   paare={str(h): paare[h] for h in ABSTAENDE},
                   seiten={f"{h}_{s}": dict(dK=sum(dK[h, s]), dK_bloecke=dK[h, s], summe_a2=[float(v) for v in SAA[h, s]],
                                            summe_ac=[[round(float(v), 6) for v in zeile] for zeile in sac[h, s]])
                           for h in ABSTAENDE for s in SEITEN}), f)
np.savez_compressed(os.path.join(AUS, f"hauptfamilie_{name}.npz"), **{f"h{h}_{s}": np.array(haupt_roh[h, s]) for h in ABSTAENDE for s in SEITEN})
print("OK –", f"bloecke_{name}.json")
