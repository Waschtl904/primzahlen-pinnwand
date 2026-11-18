#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 4 der Primzahlen-Pinnwand: Wann gilt −K/2? – Erkundung an den schon bekannten Zählungen
===============================================================================================

ERKUNDUNG, KEIN TEST. Alle Daten hier (Zwillinge, Cousins, Sechser-Paare bis 5·10^11) sind schon ausgewertet worden.
Das Programm sucht darin die Form der Abschwächung, damit daraus eine Vorhersage für neue Daten festgelegt werden kann.

Für jeden der 11 Zählabschnitte über 10^8 und jede Seite wird der gewichtete Messwert F5.1 nicht für die Hauptfamilie,
sondern getrennt nach der Größe des Führers d gebildet (Klassen von einer halben Zehnerpotenz, alle 3 · 2^21 Muster).
Geteilt durch die Vorhersage −ΔK/2 des Abschnitts ergibt das ein Verhältnis R; der Zielwert ohne Abschwächung ist 1.
Geprüft wird, ob R besser als Funktion von y = x/d (Zählgrenze durch Führer) oder von u = log d / log x zusammenfällt.

Aufruf:  python3 versuch4_erkunden.py ROHDATENORDNER      (etwa 3 Minuten, 2 GB Arbeitsspeicher)
Ausgabe: ausgabe/versuch4/erkundung.json
"""
import json
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
ROH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, "rohdaten")
AUS = os.path.join(HIER, "ausgabe", "versuch4")
os.makedirs(AUS, exist_ok=True)

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
K = len(L)
NS = 1 << K
PSI = {"-4": np.array([1, -1, 1, -1]), "8": np.array([1, -1, -1, 1]), "-8": np.array([1, 1, -1, -1])}
PSI_FUEHRER = {"-4": 4, "8": 8, "-8": 8}
# Seite -> (Abstand, Feld in der Fachdatei, verbotener Rest)
SEITEN = {"2_gross": (2, 0, 2), "2_klein": (2, 1, -2), "4_gross": (4, 3, 4), "4_klein": (4, 4, -4), "6_gross": (6, 5, 6), "6_klein": (6, 6, -6)}
FELD_PRIM = 2
KANTEN = np.round(np.arange(0.5, 14.01, 0.5), 2)         # Klassen von log10(Führer)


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
KLASSE = np.digitize(FUEHRER_LOG, KANTEN) - 1            # -1: unter der ersten Kante, len(KANTEN) - 1: über der letzten
GUELTIG = (KLASSE >= 0) & (KLASSE < len(KANTEN) - 1)
NK = len(KANTEN) - 1
MU = {name: mittelwerte(verboten) for name, (h, feld, verboten) in SEITEN.items()}
A = {name: gewichte(MU[name]) for name in SEITEN}
SAA = {name: np.bincount(KLASSE[GUELTIG], weights=(A[name] ** 2)[GUELTIG], minlength=NK) for name in SEITEN}
ANZAHL = np.bincount(KLASSE[GUELTIG], minlength=NK)

laeufe = []
for name in sorted(os.listdir(ROH)):
    if name.startswith("zaehlung_"):
        with open(os.path.join(ROH, name)) as f:
            laeufe += [tuple(map(int, zeile.split())) for zeile in f]
laeufe.sort()
laeufe = [l for l in laeufe if l[0] >= 10 ** 8]
assert [l[0] for l in laeufe[1:]] == [l[1] for l in laeufe[:-1]] and len(laeufe) == 11

wurzel = math.isqrt(laeufe[-1][1] + 6) + 1
sieb = np.ones(wurzel + 1, dtype=bool)
sieb[:2] = False
for i in range(2, math.isqrt(wurzel) + 1):
    if sieb[i]:
        sieb[i * i::i] = False
Q = [int(q) for q in np.nonzero(sieb)[0] if q >= 11]
PARTNER = {}
for name, (h, feld, verboten) in SEITEN.items():
    if name.endswith("gross"):
        PARTNER[name] = np.array([q * q - h for q in Q if ist_prim(q * q - h)], dtype=np.int64)      # kleinere Zahl des Fast-Paares
    else:
        PARTNER[name] = np.array([q * q for q in Q if ist_prim(q * q + h)], dtype=np.int64)
QUADRATE = np.array([q * q for q in Q], dtype=np.int64)

abschnitte = []
for lauf in laeufe:
    lo, hi = lauf[:2]
    roh = np.fromfile(os.path.join(ROH, f"faecher_{hi}.bin"), dtype=np.uint32).reshape(7, NS, 4)
    eintrag = dict(lo=lo, hi=hi, seiten={})
    for name, (h, feld, verboten) in SEITEN.items():
        n_paare = int(roh[feld].sum())
        c = np.concatenate([entkorrelieren(wht(roh[feld] @ werte), MU[name]) for werte in PSI.values()])
        sac = np.bincount(KLASSE[GUELTIG], weights=(A[name] * c)[GUELTIG], minlength=NK)
        im = PARTNER[name][(PARTNER[name] > lo) & (PARTNER[name] <= hi)]
        eintrag["seiten"][name] = dict(paare=n_paare, dK=len(im), log_x=float(np.log10(im).mean()) if len(im) else None,
                                       beta=[float(v) for v in sac / SAA[name]], fehler=[float(math.sqrt(n_paare / v)) for v in SAA[name]])
    # Eichung an allen Primzahlen: einfaches Mittel der rohen Summen je Klasse
    t = np.concatenate([wht(roh[FELD_PRIM] @ werte) for werte in PSI.values()]).astype(np.float64)
    summe = np.bincount(KLASSE[GUELTIG], weights=t[GUELTIG], minlength=NK)
    quadratsumme = np.bincount(KLASSE[GUELTIG], weights=(t * t)[GUELTIG], minlength=NK)
    mittel = summe / ANZAHL
    streuung = np.sqrt(np.maximum(quadratsumme / ANZAHL - mittel ** 2, 0) / np.maximum(ANZAHL - 1, 1))
    im = QUADRATE[(QUADRATE > lo) & (QUADRATE <= hi)]
    eintrag["seiten"]["prim"] = dict(paare=int(roh[FELD_PRIM].sum()), dK=len(im), log_x=float(np.log10(im).mean()),
                                     beta=[float(v) for v in mittel], fehler=[float(v) for v in streuung])
    abschnitte.append(eintrag)
    print(f"Abschnitt bis {hi:.0e} fertig", flush=True)

with open(os.path.join(AUS, "erkundung.json"), "w", encoding="utf-8") as f:
    json.dump(dict(kanten=[float(k) for k in KANTEN], muster_je_klasse=[int(n) for n in ANZAHL], abschnitte=abschnitte), f)
print("OK – erkundung.json")
