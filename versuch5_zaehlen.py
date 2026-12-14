#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: Folgeprobe zum Übergang – Zählung eines Abschnitts in Blöcken
================================================================================================

Zählt die Primzahlpaare (p, p + h) mit LO < p <= 2·LO für die angegebenen Abstände in Blöcken gleicher Länge. Für jeden
Block, jede Seite (größere, kleinere Zahl), jede der drei Familien (ψ = −4, 8, −8) und jede Führerklasse wird die Summe
Σ a_S · C_S der entkoppelten Zeichensummen gespeichert.

Unterschiede zu versuch4_zaehlen.py (das unverändert bleibt):
  - Führerklassen in Viertel-Zehnerpotenzen von 10^0,5 bis 10^14 (54 Klassen); je zwei ergeben eine Klasse von Versuch 4.
    Ausgewertet werden damit dieselben 1.459.725 der 6.291.456 erzeugten Muster wie dort.
  - Die drei Familien ψ = −4, 8, −8 bleiben getrennt.
  - Zeichensummen und Entkopplung in einem Schritt (drei Matrizen 128 × 128 statt 42 Durchgängen); geprüft gegen den
    alten Rechenweg in versuch5_pruefen.py.
  - Zahl der Blöcke und Ausgabename wählbar.

Aufruf:  python3 versuch5_zaehlen.py LO ABSTÄNDE NAME [BLÖCKE [ROHDATENORDNER]]
         Beispiel: python3 versuch5_zaehlen.py 1e9 18,24,30 test_1e9 40 /pfad/zu/rohdaten
Mit Rohdatenordner (quadratpartner.c) werden die Abstände 2, 4, 6 mitgezählt und Fach für Fach verglichen.
Ausgabe: ausgabe/versuch5/<NAME>.npz
"""
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch5")
LO = int(float(sys.argv[1]))
ABSTAENDE = [int(h) for h in sys.argv[2].split(",")]
NAME = sys.argv[3]
N_BLOCK = int(sys.argv[4]) if len(sys.argv) > 4 else 40
ROH = sys.argv[5] if len(sys.argv) > 5 else None
HI = 2 * LO
assert (HI - LO) % N_BLOCK == 0 and N_BLOCK % 2 == 0
BLOCK = (HI - LO) // N_BLOCK
ABSCHNITT = 2 * BLOCK
ABGLEICH = {2: (0, 1), 4: (3, 4), 6: (5, 6)} if ROH else {}      # Abstand -> Felder (größere, kleinere Zahl) in der Fachdatei
H_MAX = max(ABSTAENDE + list(ABGLEICH))

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
K = len(L)
NS = 1 << K
PSI = {"-4": np.array([1, -1, 1, -1]), "8": np.array([1, -1, -1, 1]), "-8": np.array([1, 1, -1, -1])}
PSI_FUEHRER = {"-4": 4, "8": 8, "-8": 8}
KANTEN = np.round(np.arange(0.5, 14.01, 0.25), 2)        # Viertel-Zehnerpotenzen von log10(Führer)
NK = len(KANTEN) - 1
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
    """Mittel des Legendre-Symbols mod l über die für eine Paarzahl erlaubten Reste (alle außer 0 und dem verbotenen)."""
    mu = []
    for l in L:
        erlaubt = [a for a in range(1, l) if (a - verboten) % l]
        mu.append(sum(legendre(a, l) for a in erlaubt) / len(erlaubt))
    return mu


def gewichte(mu):
    a = np.ones(1)
    for m in mu:
        a = np.concatenate([a, a * (1 - m) / math.sqrt(1 - m * m)])
    return a


def matrizen(mu):
    """Zeichensumme und Entkopplung zusammen: je Primzahl l die 2×2-Matrix [[1, 1], [(1 − μ)/s, (−1 − μ)/s]] mit
    s = √(1 − μ²); je sieben Primzahlen zu einer Matrix 128 × 128 zusammengefasst (Kronecker-Produkt)."""
    liste = []
    for g in range(3):
        m = np.ones((1, 1))
        for j in range(7 * g, 7 * g + 7):
            s = math.sqrt(1 - mu[j] ** 2)
            m = np.kron(np.array([[1.0, 1.0], [(1 - mu[j]) / s, (-1 - mu[j]) / s]]), m)
        liste.append(m)
    return liste


def entkoppelte_summen(fach, mat):
    """fach: Zählungen je Muster der 21 Legendre-Symbole (Länge 2^21, Bit j gesetzt = Symbol −1 bei L[j]),
    schon mit ψ-Werten gewichtet. Rückgabe: entkoppelte Zeichensummen C_S für alle 2^21 Teilmengen S."""
    v = fach.astype(np.float64).reshape(128, 128, 128)   # Achsen: Bits 14–20, 7–13, 0–6
    v = v @ mat[0].T
    v = (v.transpose(0, 2, 1) @ mat[1].T).transpose(0, 2, 1)
    v = (v.transpose(2, 1, 0) @ mat[2].T).transpose(2, 1, 0)
    return v.reshape(-1)


LOGM = np.zeros(1)
for l in L:
    LOGM = np.concatenate([LOGM, LOGM + math.log10(l)])
KLASSE = {psi: np.digitize(math.log10(PSI_FUEHRER[psi]) + LOGM, KANTEN) - 1 for psi in PSI}
GUELTIG = {psi: (KLASSE[psi] >= 0) & (KLASSE[psi] < NK) for psi in PSI}
assert sum(int(g.sum()) for g in GUELTIG.values()) == 1459725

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


def klassensummen(mu):
    a = gewichte(mu)
    return np.array([np.bincount(KLASSE[psi][GUELTIG[psi]], weights=(a ** 2)[GUELTIG[psi]], minlength=NK) for psi in PSI])


if __name__ == "__main__":
    os.makedirs(AUS, exist_ok=True)
    MU = {(h, s): mittelwerte(h if s == "gross" else -h) for h in ABSTAENDE for s in SEITEN}
    A = {k: gewichte(m) for k, m in MU.items()}
    MAT = {k: matrizen(m) for k, m in MU.items()}

    wurzel = math.isqrt(HI + H_MAX) + 1
    klein_sieb = np.ones(wurzel + 1, dtype=bool)
    klein_sieb[:2] = False
    for i in range(2, math.isqrt(wurzel) + 1):
        if klein_sieb[i]:
            klein_sieb[i * i::i] = False
    SIEBPRIM = [int(p) for p in np.nonzero(klein_sieb)[0]]

    paare = np.zeros((len(ABSTAENDE), N_BLOCK), dtype=np.int64)
    sac = np.zeros((len(ABSTAENDE), 2, N_BLOCK, 3, NK))  # Abstand, Seite, Block, Familie, Klasse
    abgleich = {(h, s): np.zeros(4 * NS, dtype=np.int64) for h in ABGLEICH for s in SEITEN}
    for nr, lo in enumerate(range(LO, HI, ABSCHNITT)):
        hi = lo + ABSCHNITT
        feld = np.ones(ABSCHNITT + H_MAX, dtype=bool)    # Platz i gehört zur Zahl lo + 1 + i
        for p in SIEBPRIM:
            if p * p > hi + H_MAX:
                break
            feld[max(p * p, (lo + p) // p * p) - lo - 1::p] = False
        prim = np.nonzero(feld)[0].astype(np.int64) + lo + 1
        m_prim = muster(prim)
        im_abschnitt = prim <= hi
        kleinere = prim[im_abschnitt]
        block = (kleinere - 1 - lo) // BLOCK             # 0 oder 1
        for h in sorted(set(ABSTAENDE) | set(ABGLEICH)):
            ort = np.searchsorted(prim, kleinere + h)
            ort[ort == len(prim)] = 0
            treffer = prim[ort] == kleinere + h
            m_seite = dict(gross=m_prim[ort[treffer]], klein=m_prim[im_abschnitt][treffer])
            if h in ABGLEICH:
                for s in SEITEN:
                    abgleich[h, s] += np.bincount(m_seite[s], minlength=4 * NS)
            if h not in ABSTAENDE:
                continue
            ih = ABSTAENDE.index(h)
            for b in range(2):
                wahl = block[treffer] == b
                paare[ih, 2 * nr + b] = int(wahl.sum())
                for i_s, s in enumerate(SEITEN):
                    f = np.bincount(m_seite[s][wahl], minlength=4 * NS).reshape(NS, 4)
                    for i_p, psi in enumerate(PSI):
                        c = entkoppelte_summen(f @ PSI[psi], MAT[h, s])
                        sac[ih, i_s, 2 * nr + b, i_p] = np.bincount(KLASSE[psi][GUELTIG[psi]], weights=(A[h, s] * c)[GUELTIG[psi]], minlength=NK)
        print(f"gezählt bis {hi:.4e}", flush=True)

    geprueft = 0
    if ROH:
        roh = np.fromfile(os.path.join(ROH, f"faecher_{HI}.bin"), dtype=np.uint32).reshape(7, -1)
        for h, felder in ABGLEICH.items():
            for s, feld in zip(SEITEN, felder):
                assert np.array_equal(abgleich[h, s], roh[feld]), f"Abstand {h}, {s}: Fächer weichen von quadratpartner.c ab"
                geprueft += 1
        print(f"Abgleich: {geprueft} Fachfelder (je {4 * NS} Fächer) für h = 2, 4, 6 stimmen mit quadratpartner.c überein")

    # Fast-Paare, deren kleinere Zahl im Abschnitt liegt, je Block
    dK = np.zeros((len(ABSTAENDE), 2, N_BLOCK), dtype=np.int64)
    for ih, h in enumerate(ABSTAENDE):
        for i_s, s in enumerate(SEITEN):
            for q in SIEBPRIM:
                kleinere = q * q - h if s == "gross" else q * q
                if LO < kleinere <= HI and ist_prim(q * q - h if s == "gross" else q * q + h):
                    dK[ih, i_s, (kleinere - 1 - LO) // BLOCK] += 1

    saa = np.array([[klassensummen(MU[h, s]) for s in SEITEN] for h in ABSTAENDE])       # Abstand, Seite, Familie, Klasse
    np.savez_compressed(os.path.join(AUS, NAME + ".npz"), lo=LO, hi=HI, abstaende=np.array(ABSTAENDE), kanten=KANTEN,
                        paare=paare, dK=dK, summe_ac=sac, summe_a2=saa, abgleich_fachfelder=geprueft)
    print("OK –", NAME + ".npz")
