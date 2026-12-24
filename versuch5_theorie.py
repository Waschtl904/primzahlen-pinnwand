#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: eine Rechnung ohne freie Parameter für den Übergang (HEURISTIK, KEIN BEWEIS)
==============================================================================================================

Idee in vier Schritten (Herleitung in ausgabe/versuch5/herleitung.md):

1. Für einen primitiven reellen Charakter χ mit Führer D gilt Pólyas Formel (bewiesen):
       Σ_{n ≤ x} χ(n) = (√D/π) · Σ_{m ≥ 1} χ(m) · s(2π·m·x/D) / m,     s = sin (χ gerade)  oder  1 − cos (χ ungerade).
2. Primzahlen: Λ(n) = −Σ_{e | n} μ(e)·log e. Eingesetzt bleiben im Mittel über viele Charaktere nur die Glieder mit
   m·e = Quadratzahl stehen (dort ist χ = +1). Das ergibt für ψ(x, χ) = Σ Λ(n)χ(n) den mittleren Wert √x · G_D(x/D) mit
       G_D(y) = (D/φ(D)) / (π·√y) · Σ_{j ≥ 1, ggT(j, D) = 1} s(2π·j²·y) / j².
   Die Primzahlquadrate stecken in ψ mit +√x. Für die Primzahlen allein bleibt  −√x · H_D(y),  H = 1 − G.
   H → 1 für y → ∞ (das ist die bekannte Schlagseite), H → 0 für y → 0.
3. Paare: Die Dichte der Paarzahlen mod l hat eine Schieflage c_l = −χ_l(v)/(l − 2) in Richtung des Legendre-Symbols
   (v = h für die größere Zahl, v = −h für die kleinere; c_l = 0, wenn l den Abstand teilt). Für Primzahlen l im Muster
   beseitigt die Entkopplung diese Schieflage; für alle anderen multipliziert sie den Charakter mit (1 + c_l·χ_l).
   Ausmultipliziert: eine Summe über quadratfreie Q aus solchen Primzahlen, je mit Charakter χ_d·χ_Q vom Führer d·Q.
4. Ergebnis für das entkoppelte Muster S mit Führer d im Zählabschnitt (lo, 2·lo], x = lo·√2, y = x/d, in Einheiten E = N/√x:
       C_S / E = −2^(1/4) · s_S · Σ_Q c_Q · [ √2 · H_{dQ}(√2·y/Q) − H_{dQ}(y/(√2·Q)) ],     s_S = Π_{l ∈ S} √(1 − μ_l²).
   Im Fernfeld (alle H = 1) ist das −K/2 · a_S mit K/E = 2·(√2 − 1)·2^(1/4) · Π_l (1 + c_l).
   Dabei steht K für den Erwartungswert der Zahl der Fast-Paare. Die tatsächliche Zahl weicht davon zufällig ab;
   die Vorhersage für eine Zählung ist deshalb  b = (Wert dieser Rechnung) − (k_tatsächlich − k_erwartet)/2.

Nicht bewiesen sind die Schritte 2 bis 4: das Weglassen aller Glieder ohne festes Vorzeichen, der Umgang mit der
Dichte der Paare (Hardy–Littlewood) und das Vertauschen der Summen. Geprüft wird die Rechnung an Zählungen.

Aufruf als Programm: python3 versuch5_theorie.py   (Selbsttest: Grenzfälle der Funktion G)
"""
import math

import numpy as np

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
NS = 1 << len(L)
PSI = {"-4": (4, -1), "8": (8, 1), "-8": (8, -1)}        # Familie -> (Führer von ψ, ψ(−1))
ZETA2 = math.pi ** 2 / 6
M_TAFEL = 1 << 17                                        # Stützstellen der Tafeln auf [0, 1)
J_TAFEL = 1500                                           # Glieder der Reihen
E_MAX = 150                                              # Teiler e des Führers bis hierher (Bedingung ggT(j, D) = 1)
Y_MIN = 2e-5                                             # darunter wird H = 0 gesetzt (dort wären Teiler über E_MAX nötig)
C_MIN = 0.002                                            # kleinste berücksichtigte Schieflage |c_Q|
Q_MAX = 3000
N_GROSS, N_KLEIN, C_GROSS = 12000, 1500, 0.05            # Stichprobe der Muster je Klasse: für |c_Q| ≥ C_GROSS bzw. darunter


def _tafeln():
    """F_sin(y) = Σ sin(2π j² y)/j² und ζ(2) − F_cos(y) = Σ (1 − cos(2π j² y))/j² auf einem Gitter; beide haben Periode 1."""
    gitter = np.arange(M_TAFEL, dtype=np.int64)
    fs, fc = np.zeros(M_TAFEL), np.zeros(M_TAFEL)
    for j in range(1, J_TAFEL + 1):
        winkel = 2 * np.pi * ((j * j * gitter) % M_TAFEL) / M_TAFEL
        fs += np.sin(winkel) / j ** 2
        fc += np.cos(winkel) / j ** 2
    return np.stack([ZETA2 - fc, fs])                    # Zeile 0: ungerade Charaktere, Zeile 1: gerade


TAFEL = _tafeln()


def reihe(y, gerade):
    """Σ_{j ≥ 1} s(2π j² y)/j² für Felder y und gerade (0 oder 1), linear zwischen den Stützstellen."""
    u = (y % 1.0) * M_TAFEL
    i = np.floor(u).astype(np.int64)
    t = u - i
    i %= M_TAFEL
    return TAFEL[gerade, i] * (1 - t) + TAFEL[gerade, (i + 1) % M_TAFEL] * t


def legendre(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)


def primzahlen_bis(n):
    sieb = np.ones(n + 1, dtype=bool)
    sieb[:2] = False
    for i in range(2, math.isqrt(n) + 1):
        if sieb[i]:
            sieb[i * i::i] = False
    return [int(p) for p in np.nonzero(sieb)[0]]


def _teiler_des_musters():
    """Quadratfreie e ≤ E_MAX aus den Primzahlen 2 und L: (e, μ(e), Bitmaske der Primzahlen aus L)."""
    liste = []
    for e in range(1, E_MAX + 1):
        n, mu, maske, gut = e, 1, 0, True
        if n % 2 == 0:
            n //= 2
            mu = -mu
        for j, l in enumerate(L):
            if n % l == 0:
                n //= l
                mu = -mu
                maske |= 1 << j
        if n == 1 and gut:
            liste.append((e, mu, maske))
    return liste


TEILER = _teiler_des_musters()


def schieflagen(h, seite):
    """Alle quadratfreien Q aus ungeraden Primzahlen, die h nicht teilen, mit |c_Q| ≥ C_MIN und Q ≤ Q_MAX.
    seite: 'gross', 'klein' oder 'prim' (alle Primzahlen: keine Schieflage, nur Q = 1).
    Rückgabe: Liste (Q, c_Q, Bitmaske der Primzahlen aus L in Q, χ_Q(−1), Π l/(l−1), Teiler von Q als (e, μ(e)))."""
    if seite == "prim":
        return [(1, 1.0, 0, 1, 1.0, [(1, 1)])]
    v = h if seite == "gross" else -h
    kandidaten = [(l, -legendre(v, l) / (l - 2)) for l in primzahlen_bis(Q_MAX) if l > 2 and h % l]
    ergebnis = []

    def weiter(start, q, c, maske, vorzeichen, phi, teiler):
        ergebnis.append((q, c, maske, vorzeichen, phi, teiler))
        for i in range(start, len(kandidaten)):
            l, cl = kandidaten[i]
            if q * l > Q_MAX:
                break
            if abs(c * cl) < C_MIN:
                continue
            bit = (1 << L.index(l)) if l in L else 0
            weiter(i + 1, q * l, c * cl, maske | bit, vorzeichen * (1 if l % 4 == 1 else -1), phi * l / (l - 1),
                   teiler + [(e * l, -m) for e, m in teiler])

    weiter(0, 1, 1.0, 0, 1, 1.0, [(1, 1)])
    return ergebnis


class Klasse:
    """Die Muster einer Führerklasse [10^von, 10^bis) aller drei Familien, als Stichprobe mit festem Zufallskeim."""

    def __init__(self, von, bis, keim=0):
        logm, fuehrer, parit, phi = np.zeros(1), np.ones(1), np.ones(1, dtype=np.int64), np.ones(1)
        for l in L:
            logm = np.concatenate([logm, logm + math.log10(l)])
            fuehrer = np.concatenate([fuehrer, fuehrer * l])
            parit = np.concatenate([parit, parit * (1 if l % 4 == 1 else -1)])
            phi = np.concatenate([phi, phi * l / (l - 1)])
        teile = []
        for f, vorzeichen in PSI.values():
            wahl = np.nonzero((math.log10(f) + logm >= von) & (math.log10(f) + logm < bis))[0]
            teile.append((f * fuehrer[wahl], wahl, (parit[wahl] * vorzeichen == 1).astype(np.int64), 2 * phi[wahl]))
        self.d, self.maske, self.gerade, self.phi = (np.concatenate([t[i] for t in teile]) for i in range(4))
        self.anzahl = len(self.d)
        self.reihenfolge = np.random.default_rng(keim).permutation(self.anzahl)
        # Für die Stichprobe: alle Paare (Muster, Teiler e des Musters) hintereinander, nach Mustern geordnet
        probe = self.reihenfolge[:N_GROSS]
        ort, e_wert, mu_wert = [], [], []
        for e1, mu1, maske1 in TEILER:
            gut = np.nonzero((self.maske[probe] & maske1) == maske1)[0]
            ort.append(gut)
            e_wert.append(np.full(len(gut), float(e1)))
            mu_wert.append(np.full(len(gut), float(mu1)))
        ort = np.concatenate(ort)
        folge = np.argsort(ort, kind="stable")
        self.paar_ort, self.paar_e, self.paar_mu = ort[folge], np.concatenate(e_wert)[folge], np.concatenate(mu_wert)[folge]

    def gewichte(self, h, seite):
        """a_S·s_S = Π (1 − μ_l) und a_S² = Π (1 − μ_l)/(1 + μ_l) je Muster; für 'prim' beide 1."""
        zaehler, nenner = np.ones(self.anzahl), np.ones(self.anzahl)
        if seite != "prim":
            v = h if seite == "gross" else -h
            for j, l in enumerate(L):
                mu = -legendre(v, l) / (l - 2) if h % l else 0.0
                drin = (self.maske >> j) & 1 == 1
                zaehler[drin] *= 1 - mu
                nenner[drin] *= (1 - mu) / (1 + mu)
        return zaehler, nenner

    def h_funktion(self, n, gut, y, gerade, phi, teiler_q):
        """H_{dQ}(y) = 1 − G_{dQ}(y) für die ersten n Muster der Stichprobe (nur die mit gut = True werden gebraucht);
        y, gerade und phi sind Felder der Länge n und gehören schon zum Führer d·Q."""
        ende = int(np.searchsorted(self.paar_ort, n))
        ort, e1, mu1 = self.paar_ort[:ende], self.paar_e[:ende], self.paar_mu[:ende]
        wahl = gut[ort]
        ort, e1, mu1 = ort[wahl], e1[wahl], mu1[wahl]
        y_paar, gerade_paar = y[ort], gerade[ort]
        summe = np.zeros(n)
        for e2, mu2 in teiler_q:
            e = e1 * e2
            summe += np.bincount(ort, weights=mu1 * mu2 * reihe(e * e * y_paar, gerade_paar) / (e * e), minlength=n)
        g = phi * summe / (np.pi * np.sqrt(y))
        return np.where(y < Y_MIN, 0.0, 1 - g)

    def vorhersage(self, lo, h, seite, einzeln=False):
        """Vorhergesagtes b der Klasse im Abschnitt (lo, 2·lo]: −2^(1/4) · Σ_S a_S s_S Φ_S / Σ_S a_S².
        Die Zahl der Fast-Paare geht hier mit ihrem Erwartungswert ein (siehe erwartetes_k)."""
        x = lo * math.sqrt(2)
        zaehler, nenner = self.gewichte(h, seite)
        summe_a2 = nenner.sum()
        gesamt, teile = 0.0, []
        for q, c, maske_q, vorzeichen, phi_q, teiler_q in schieflagen(h, seite):
            n = min(self.anzahl, N_GROSS if abs(c) >= C_GROSS else N_KLEIN)
            idx = self.reihenfolge[:n]
            gut = (self.maske[idx] & maske_q) == 0
            if not gut.any():
                continue
            y = x / self.d[idx] / q
            gerade = self.gerade[idx] if vorzeichen == 1 else 1 - self.gerade[idx]
            phi = self.phi[idx] * phi_q
            klammer = math.sqrt(2) * self.h_funktion(n, gut, y * math.sqrt(2), gerade, phi, teiler_q) \
                - self.h_funktion(n, gut, y / math.sqrt(2), gerade, phi, teiler_q)
            beitrag = -2 ** 0.25 * c * (self.anzahl / n) * float((zaehler[idx] * klammer)[gut].sum()) / summe_a2
            gesamt += beitrag
            teile.append((q, c, beitrag))
        return (gesamt, teile) if einzeln else gesamt


def _quadratanteil(self, lo, h, seite):
    """R = Beitrag des Gliedes Q = 1, geteilt durch seinen Fernfeldwert. R gibt an, mit welchem Gewicht eine zufällige
    Abweichung der Zahl der Fast-Paare von ihrem Erwartungswert in dieser Klasse ankommt (Fernfeld: 1, sehr feine Muster: 0)."""
    x = lo * math.sqrt(2)
    zaehler, nenner = self.gewichte(h, seite)
    n = min(self.anzahl, N_GROSS)
    idx = self.reihenfolge[:n]
    gut = np.ones(n, dtype=bool)
    y = x / self.d[idx]
    klammer = math.sqrt(2) * self.h_funktion(n, gut, y * math.sqrt(2), self.gerade[idx], self.phi[idx], [(1, 1)]) \
        - self.h_funktion(n, gut, y / math.sqrt(2), self.gerade[idx], self.phi[idx], [(1, 1)])
    return float((zaehler[idx] * klammer).sum() / ((math.sqrt(2) - 1) * zaehler[idx].sum()))


Klasse.quadratanteil = _quadratanteil


def sigma(h, seite, bis=10 ** 6):
    """Π (1 + c_l) über ungerade Primzahlen l bis zur Grenze, die h nicht teilen."""
    v = h if seite == "gross" else -h
    p = 1.0
    for l in primzahlen_bis(bis):
        if l > 2 and h % l:
            p *= 1 - legendre(v, l) / (l - 2)
    return p


def erwartetes_k(h, seite):
    """Erwartungswert von k = ΔK/E im Abschnitt (lo, 2·lo]: 2·(√2 − 1)·2^(1/4)·σ. Für die Seiten, auf denen es nachweislich
    keine Fast-Paare gibt (Abstandsregel), ist er 0; für alle Primzahlen ist σ = 1."""
    if seite == "prim":
        return 2 * (math.sqrt(2) - 1) * 2 ** 0.25
    wurzel = math.isqrt(h)
    if (seite == "gross" and (h % 3 == 1 or wurzel * wurzel == h)) or (seite == "klein" and h % 3 == 2):
        return 0.0
    return 2 * (math.sqrt(2) - 1) * 2 ** 0.25 * sigma(h, seite)


if __name__ == "__main__":
    # Selbsttest: Grenzfälle
    y = np.array([1e-4, 1e-3, 1e-2])
    for gerade in (0, 1):
        g = reihe(y, np.full(3, gerade)) / (np.pi * np.sqrt(y))
        print("ohne Teilerbedingung,", "gerade  " if gerade else "ungerade", "G(y) für y = 1e-4, 1e-3, 1e-2:", np.round(g, 4), "(Grenzwert 1 für y → 0)")
    print("ζ(2) − F_cos(0) =", float(TAFEL[0, 0]), " F_sin(1/4) =", float(TAFEL[1, M_TAFEL // 4]), "(Soll: 0 und π²/8 =", math.pi ** 2 / 8, ")")
    for h, seite in ((2, "gross"), (4, "klein"), (6, "gross"), (6, "klein"), (12, "gross"), (36, "klein"), (36, "gross"), (4, "gross")):
        print(f"h = {h}, {seite}: σ bis 10⁶ = {sigma(h, seite):.4f},  erwartetes −k/2 im Fernfeld = {-erwartetes_k(h, seite) / 2:.4f}")
