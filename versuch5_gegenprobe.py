#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: Gegenprobe der Testzählung auf einem zweiten Rechenweg
=========================================================================================

Geschrieben NACH der Testzählung (kein Teil der Festlegung). Prüft ausgabe/versuch5/test_1e9.npz, ohne Programmteile von
versuch5_zaehlen.py zu benutzen:

  1. Paare (p, p + h) je Block: eigenes Sieb nur über ungerade Zahlen, Paare durch Vergleich zweier Wahrheitsfelder
     (statt Suche in der Primzahlliste).
  2. Fast-Paare je Block: alle q mit q² im Bereich einzeln durchgegangen, Primzahltest durch Probedivision
     (statt Miller–Rabin).
  3. Zeichensummen der Führerklassen 10⁸ ≤ d < 10^8,5 und 10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,90 und 0,40) im ersten Zählblock:
     jedes Muster einzeln ausmultipliziert. Legendre-Symbole nach Euler (Potenz statt Quadrattafel), Mittelwerte μ aus der
     geschlossenen Formel −χ(v)/(l − 2) statt durch Abzählen, Führer als ganze Zahlen statt Logarithmen, keine Fächer und
     keine 128×128-Matrizen.

Aufruf:  python3 versuch5_gegenprobe.py        (einige Minuten)
Ausgabe: ausgabe/versuch5/gegenprobe.md
"""
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch5")
D = np.load(os.path.join(AUS, "test_1e9.npz"))
LO, HI = int(D["lo"]), int(D["hi"])
ABSTAENDE = [int(h) for h in D["abstaende"]]
N_BLOCK = D["paare"].shape[1]
BLOCK = (HI - LO) // N_BLOCK
KANTEN = D["kanten"]
L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
H_MAX = max(ABSTAENDE)


def de(x, n=3):
    return f"{x:,.{n}f}".replace(",", "§").replace(".", ",").replace("§", ".").replace("-", "−")


# ---------------------------------------------------------------- 1. Paare je Block, eigenes Sieb über ungerade Zahlen
grenze = math.isqrt(HI + H_MAX) + 1
ungerade_klein = [q for q in range(3, grenze + 1, 2) if all(q % t for t in range(3, math.isqrt(q) + 1, 2))]


def ungerade_primzahlen(a, b):
    """Wahrheitsfeld für die ungeraden Zahlen a, a + 2, …, < b (a ungerade, a > grenze)."""
    feld = np.ones((b - a + 1) // 2, dtype=bool)
    for q in ungerade_klein:
        if q * q >= b:
            break
        start = max(q * q, ((a + q - 1) // q) * q)
        if start % 2 == 0:
            start += q
        feld[(start - a) // 2::q] = False
    return feld


paare = np.zeros((len(ABSTAENDE), N_BLOCK), dtype=np.int64)
erste_paare = {}
for b in range(N_BLOCK):
    a = LO + b * BLOCK + 1                       # kleinere Zahl p mit a <= p <= a + BLOCK − 1 (alle ungerade Kandidaten)
    feld = ungerade_primzahlen(a, a + BLOCK + H_MAX)
    n = BLOCK // 2                               # ungerade Zahlen a, a + 2, …, a + BLOCK − 2
    for ih, h in enumerate(ABSTAENDE):
        beide = feld[:n] & feld[h // 2:h // 2 + n]
        paare[ih, b] = int(beide.sum())
        if b == 0:
            erste_paare[h] = a + 2 * np.nonzero(beide)[0].astype(np.int64)
assert LO % 2 == 0 and BLOCK % 2 == 0
paare_gleich = np.array_equal(paare, D["paare"])
print("1. Paare je Block:", "gleich" if paare_gleich else "VERSCHIEDEN", paare.sum(axis=1), flush=True)


# ---------------------------------------------------------------- 2. Fast-Paare je Block
def prim_probe(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % t for t in range(3, math.isqrt(n) + 1, 2))


dK = np.zeros((len(ABSTAENDE), 2, N_BLOCK), dtype=np.int64)
for q in range(math.isqrt(LO) - 2, math.isqrt(HI + H_MAX) + 3):
    if not prim_probe(q):
        continue
    for ih, h in enumerate(ABSTAENDE):
        if LO < q * q - h <= HI and prim_probe(q * q - h):         # größere Zahl ist das Quadrat
            dK[ih, 0, (q * q - h - 1 - LO) // BLOCK] += 1
        if LO < q * q <= HI and prim_probe(q * q + h):             # kleinere Zahl ist das Quadrat
            dK[ih, 1, (q * q - 1 - LO) // BLOCK] += 1
dK_gleich = np.array_equal(dK, D["dK"])
print("2. Fast-Paare je Block:", "gleich" if dK_gleich else "VERSCHIEDEN", dK.sum(axis=2).tolist(), flush=True)

# ---------------------------------------------------------------- 3. Zeichensummen zweier Führerklassen im ersten Block
KLASSEN = [(10 ** 16, 10 ** 17, "10⁸ ≤ d < 10^8,5 (log₁₀ y = 0,90)"), (10 ** 17, 10 ** 18, "10^8,5 ≤ d < 10⁹ (log₁₀ y = 0,40)")]   # Grenzen für d²
D_MAX = 10 ** 9
kante = {round(float(k), 2): i for i, k in enumerate(KANTEN)}
SPALTEN = [(kante[8.0], kante[8.5]), (kante[8.5], kante[9.0])]


def euler(n, l):
    """Legendre-Symbol (n/l) für ein Feld n nach Euler: n^((l−1)/2) mod l."""
    r = np.ones_like(n)
    basis, e = n % l, (l - 1) // 2
    while e:
        if e & 1:
            r = r * basis % l
        basis = basis * basis % l
        e >>= 1
    assert np.all((r == 1) | (r == l - 1))
    return np.where(r == 1, 1.0, -1.0)


def klassensummen_direkt(n, v):
    """n: die Zahlen einer Seite; v: verbotener Rest (h oder −h). Rückgabe: Summen je Klasse und Zahl der Muster."""
    faktor = []
    for l in L:
        chi_v = 0 if v % l == 0 else (1 if pow(v % l, (l - 1) // 2, l) == 1 else -1)
        mu = -chi_v / (l - 2)
        faktor.append((euler(n, l) - mu) / (1 + mu))             # a_l · (χ − μ)/√(1 − μ²) mit a_l = (1 − μ)/√(1 − μ²)
    r = n % 8
    psi4 = np.where(n % 4 == 1, 1.0, -1.0)
    psi8 = np.where((r == 1) | (r == 7), 1.0, -1.0) + np.where((r == 1) | (r == 3), 1.0, -1.0)    # χ_8 + χ_−8
    summe4 = [np.zeros(len(n)) for _ in KLASSEN]
    summe8 = [np.zeros(len(n)) for _ in KLASSEN]
    anzahl = [0 for _ in KLASSEN]

    def ab(j, produkt, wert):
        for i in range(j, len(L)):
            p = produkt * L[i]
            if 4 * p >= D_MAX:
                break
            w = wert * faktor[i]
            for c, (von, bis, _) in enumerate(KLASSEN):
                if von <= (4 * p) ** 2 < bis:
                    summe4[c] += w
                    anzahl[c] += 1
                if von <= (8 * p) ** 2 < bis:
                    summe8[c] += w
                    anzahl[c] += 2
            ab(i + 1, p, w)

    ab(0, 1, np.ones(len(n)))
    return [float(psi4 @ summe4[c] + psi8 @ summe8[c]) for c in range(len(KLASSEN))], anzahl


zeilen, groesste, alle_anzahl = [], 0.0, None
for ih, h in enumerate(ABSTAENDE):
    p = erste_paare[h]
    for i_s, (seite, n, v) in enumerate((("größere Zahl", p + h, h), ("kleinere Zahl", p, -h))):
        direkt, anzahl = klassensummen_direkt(n, v)
        alle_anzahl = anzahl
        for c, (sp_von, sp_bis) in enumerate(SPALTEN):
            gezaehlt = float(D["summe_ac"][ih, i_s, 0, :, sp_von:sp_bis].sum())
            abw = abs(direkt[c] - gezaehlt)
            groesste = max(groesste, abw)
            zeilen.append(f"| {h}, {seite} | {KLASSEN[c][2]} | {de(direkt[c], 6)} | {de(gezaehlt, 6)} | " + f"{abw:.1e}".replace("e-0", "·10^−").replace("e-", "·10^−").replace(".", ",") + " |")
        print(f"3. {h}, {seite}: direkt {direkt}, Muster {anzahl}", flush=True)
summen_gleich = groesste < 1e-6

text = ["# Versuch 5: Gegenprobe der Testzählung auf einem zweiten Rechenweg", "",
        "Erzeugt von `versuch5_gegenprobe.py`, geschrieben nach der Testzählung. Das Programm benutzt keine Teile von",
        "`versuch5_zaehlen.py`: eigenes Sieb, Paare aus Wahrheitsfeldern, Legendre-Symbole nach Euler, jedes Muster einzeln",
        "ausmultipliziert. Es ist vom selben Verfasser und auf demselben Rechner gelaufen – eine Prüfung von außen ersetzt es nicht.", "",
        f"## 1. Paare je Block ({N_BLOCK} Blöcke, Abschnitt {LO} < p ≤ {HI})".replace("2000000000", "2·10⁹").replace("1000000000", "10⁹"), "",
        "| Abstand | Paare, zweiter Rechenweg | Paare, Testzählung | alle 40 Blöcke gleich |", "|---|---|---|---|"]
for ih, h in enumerate(ABSTAENDE):
    text.append(f"| {h} | {de(int(paare[ih].sum()), 0)} | {de(int(D['paare'][ih].sum()), 0)} | {'ja' if np.array_equal(paare[ih], D['paare'][ih]) else 'NEIN'} |")
text += ["", "## 2. Fast-Paare je Block", "", "| Abstand | Seite | zweiter Rechenweg | Testzählung | alle 40 Blöcke gleich |", "|---|---|---|---|---|"]
for ih, h in enumerate(ABSTAENDE):
    for i_s, seite in enumerate(("größere Zahl", "kleinere Zahl")):
        text.append(f"| {h} | {seite} | {int(dK[ih, i_s].sum())} | {int(D['dK'][ih, i_s].sum())} | {'ja' if np.array_equal(dK[ih, i_s], D['dK'][ih, i_s]) else 'NEIN'} |")
text += ["", f"## 3. Zeichensummen im ersten Zählblock ({LO} < p ≤ {LO + BLOCK})".replace("1000000000", "10⁹").replace("1025000000", "1,025·10⁹"), "",
         f"Einzeln ausmultiplizierte Muster: {alle_anzahl[0]:,} und {alle_anzahl[1]:,} (drei Familien zusammen).".replace(",", "."), "",
         "| Seite | Führerklasse | Σ a_S·C_S, zweiter Rechenweg | Testzählung | Unterschied |", "|---|---|---|---|---|"] + zeilen
text += ["", "Größter Unterschied: " + f"{groesste:.1e}".replace("e-0", "·10^−").replace("e-", "·10^−").replace(".", ",") + " (Rundung der Gleitkommarechnung).", "",
         "## Ergebnis", "",
         f"- Paare: {'stimmen in allen Blöcken überein' if paare_gleich else 'WEICHEN AB'}.",
         f"- Fast-Paare: {'stimmen in allen Blöcken überein' if dK_gleich else 'WEICHEN AB'}.",
         f"- Zeichensummen (12 Werte): {'stimmen überein' if summen_gleich else 'WEICHEN AB'}.", "",
         "Nicht geprüft: die übrigen 39 Blöcke und die übrigen Führerklassen der Zeichensummen; die Rechnung `versuch5_theorie.py`."]
with open(os.path.join(AUS, "gegenprobe.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text) + "\n")
print("OK" if (paare_gleich and dK_gleich and summen_gleich) else "ABWEICHUNG", "– gegenprobe.md")
sys.exit(0 if (paare_gleich and dK_gleich and summen_gleich) else 1)
