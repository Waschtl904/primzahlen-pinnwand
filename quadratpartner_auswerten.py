#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 2 der Primzahlen-Pinnwand: Schlagseite bei Primzahlpaaren ("Quadratpartner")
=====================================================================================

Liest die Fachzählungen von ./quadratpartner (siehe quadratpartner.c) und berechnet daraus mit
einer schnellen Walsh-Hadamard-Transformation für die Abstände h = 2 (Zwillinge), 4 (Cousins)
und 6 (Sechser-Paare) die Summen

    T_d(x) = Summe über alle Primzahlpaare (p, p+h) mit p <= x von  chi_d(p+h)   ("größere Zahl")
    U_d(x) = Summe über dieselben Paare von                         chi_d(p)     ("kleinere Zahl")

für alle 3 * 2^21 reellen Charaktere mit Führer 4m oder 8m, wobei m ein Produkt verschiedener
Primzahlen aus 5, 7, ..., 83 ist: chi(n) = psi(n) * Produkt der Legendre-Symbole (n/l) über l | m,
mit psi einem der drei Charaktere mod 8 (Diskriminante -4, 8, -8). Als Kronecker-Symbol (d/n)
geschrieben ist d = psi * Produkt der l*, l* = l für l = 1 mod 4 und l* = -l sonst.

Vermutung "Quadratpartner":
    Mittel von T_d  =  -1/2 * (Anzahl der Primzahlen q mit q^2 - h prim und q^2 - h <= x)
    Mittel von U_d  =  -1/2 * (Anzahl der Primzahlen q mit q^2 + h prim und q^2 <= x)
Daraus folgt eine scharfe Gegenprobe, denn manche dieser Anzahlen sind null:
    h = 2: q^2 + 2 ist durch 3 teilbar        ->  nur die größere Zahl zeigt Schlagseite
    h = 4: q^2 - 4 = (q - 2)(q + 2)           ->  nur die kleinere Zahl zeigt Schlagseite
    h = 6: beides kommt vor                   ->  beide Zahlen zeigen Schlagseite
Eichung:  Summe über alle Primzahlen 100 < p <= x von chi_d(p)  ->  -1/2 * (pi(sqrt(x)) - 4)
          (Tschebyschow-Schlagseite, unter der verallgemeinerten Riemannschen Vermutung bekannt;
          die 4 steht für die Quadrate von 2, 3, 5, 7, die unter 100 liegen).

Statistik: Die größere Zahl eines Paares kann den Rest h mod l nicht belegen (dann wäre p durch l
teilbar), die kleinere nicht den Rest -h. Deshalb sind die rohen Charaktersummen untereinander
korreliert. Das Skript rechnet sie in unkorrelierte Koeffizienten um (jedes Legendre-Symbol wird
um seinen Mittelwert verschoben und auf Streuung 1 gebracht). Unter der Nullannahme "Paare
verteilen sich wie Münzwürfe auf die erlaubten Restklassen" hat dann jeder Koeffizient Mittel 0
und Varianz N (Zahl der Paare); unter der Vermutung hat er das Mittel -K/2 * a_S mit bekanntem a_S.

Aufruf:  python3 quadratpartner_auswerten.py [ROHDATENORDNER [GRENZE_ABSTAND_4_UND_6 [AUSGABEORDNER]]]
Ergebnis: ausgabe/quadratpartner/daten/*.csv und ergebnis.json
Ohne das zweite und dritte Argument entsteht genau der Stand der Blätter (Cousins und Sechser-Paare bis 2·10^11).
Mit "5e11 ausgabe/quadratpartner/paare_bis_5e11" entsteht die Erweiterung, ohne die Daten der Blätter zu überschreiben.
"""
import json
import math
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
ROH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, "rohdaten")
AUS = os.path.join(HIER, "ausgabe", "quadratpartner")
DATEN = sys.argv[3] if len(sys.argv) > 3 else os.path.join(AUS, "daten")
os.makedirs(DATEN, exist_ok=True)

K = 21
L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
NS = 1 << K
# Reste 1, 3, 5, 7 mod 8 -> Werte der drei Charaktere mit geradem Führer
PSI = {"-4": np.array([1, -1, 1, -1]), "8": np.array([1, -1, -1, 1]), "-8": np.array([1, 1, -1, -1])}
PSI_FUEHRER = {"-4": 4, "8": 8, "-8": 8}

BEKANNT_PI = {10 ** 7: 664579, 10 ** 8: 5761455, 10 ** 9: 50847534, 10 ** 10: 455052511,
              10 ** 11: 4118054813, 10 ** 12: 37607912018}
BEKANNT_ZW = {10 ** 7: 58980, 10 ** 8: 440312, 10 ** 9: 3424506, 10 ** 10: 27412679,
              10 ** 11: 224376048, 2 * 10 ** 11: 424084653, 5 * 10 ** 11: 986222314,   # Zwischenwerte: Tabelle von T. R. Nicely
              10 ** 12: 1870585220}


def wht(v):
    """Schnelle Walsh-Hadamard-Transformation (Länge 2^K), ganzzahlig."""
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


# ---------------------------------------------------------------- Rohdaten
ABSTAENDE = (2, 4, 6)
FELD = {2: (0, 1), 4: (3, 4), 6: (5, 6)}                 # Lage von (größere Zahl, kleinere Zahl) in der Datei
FELD_PRIM = 2
NAME = {2: "Zwillinge", 4: "Cousins", 6: "Sechser-Paare"}
# bekannte Paarzahlen (p <= x) als Gegencheck; Zwillinge siehe BEKANNT_ZW
BEKANNT_PAARE = {4: {10 ** 6: 8144, 10 ** 7: 58622, 10 ** 8: 440258},
                 6: {10 ** 6: 16386, 10 ** 7: 117207, 10 ** 8: 879908}}

laeufe = []
for name in sorted(os.listdir(ROH)):
    if name.startswith("zaehlung_"):
        for zeile in open(os.path.join(ROH, name)):
            laeufe.append(tuple(map(int, zeile.split())))   # lo, hi, Primzahlen, Paare h=2 [, h=4, h=6]
laeufe.sort()
assert laeufe and laeufe[0][0] == 0, "Rohdaten fehlen oder beginnen nicht bei 0"
for i in range(1, len(laeufe)):                          # nur den lückenlosen Anfang verwenden
    if laeufe[i][0] != laeufe[i - 1][1]:
        laeufe = laeufe[:i]
        break
X_MAX = laeufe[-1][1]

wurzel = math.isqrt(X_MAX + 6) + 1
sieb = np.ones(wurzel + 1, dtype=bool)
sieb[:2] = False
for i in range(2, math.isqrt(wurzel) + 1):
    if sieb[i]:
        sieb[i * i::i] = False
KLEIN = np.nonzero(sieb)[0]
# Quadratpartner: Primzahlen q >= 11 (kleinere q gehören zu Paaren unter 100)
#   "gross": q^2 ist die größere Zahl des Fast-Paares (q^2 - h, q^2);  "klein": q^2 ist die kleinere, (q^2, q^2 + h)
PARTNER = {h: dict(gross=np.array([q for q in KLEIN if q >= 11 and ist_prim(int(q) * int(q) - h)], dtype=np.int64),
                   klein=np.array([q for q in KLEIN if q >= 11 and ist_prim(int(q) * int(q) + h)], dtype=np.int64))
           for h in ABSTAENDE}
assert [int(q) for q in PARTNER[2]["gross"][:6]] == [13, 19, 29, 37, 43, 47]
assert len(PARTNER[2]["klein"]) == 0 and len(PARTNER[4]["gross"]) == 0      # die beiden unmöglichen Fälle

# ---------------------------------------------------------------- Tabellen über alle Teilmengen S
# Bit j von S gesetzt  <=>  L[j] teilt m.  Führer des Charakters: 4m oder 8m.
LOGM = np.zeros(1, dtype=np.float64)
for l in L:
    LOGM = np.concatenate([LOGM, LOGM + math.log10(l)])


def legendre(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)


def mittelwerte(verboten):
    """Mittel des Legendre-Symbols über alle Reste außer 0 und `verboten`."""
    mu = [-legendre(verboten, l) / (l - 2) for l in L]
    for j, l in enumerate(L):
        erlaubt = [a for a in range(1, l) if (a - verboten) % l]
        assert abs(sum(legendre(a, l) for a in erlaubt) / len(erlaubt) - mu[j]) < 1e-12
    return mu


def gewichte(mu):
    """a_S: Wert der entkorrelierten Musterfunktion auf einer Quadratzahl (alle Symbole +1)."""
    a = np.ones(1, dtype=np.float64)
    for m in mu:
        a = np.concatenate([a, a * (1 - m) / math.sqrt(1 - m * m)])
    return np.concatenate([a] * 3)


# größere Zahl p+h meidet den Rest h, kleinere Zahl p meidet den Rest -h
MU = {h: dict(gross=mittelwerte(h), klein=mittelwerte(-h)) for h in ABSTAENDE}
GEWICHT = {h: {seite: gewichte(MU[h][seite]) for seite in ("gross", "klein")} for h in ABSTAENDE}


def entkorrelieren(t, mu):
    """Rohe Charaktersummen T_S -> unkorrelierte Koeffizienten C_S (Varianz N unter der Nullannahme)."""
    c = t.astype(np.float64)
    for j in range(K):
        h = 1 << j
        v = c.reshape(-1, 2, h)
        v[:, 1, :] = (v[:, 1, :] - mu[j] * v[:, 0, :]) / math.sqrt(1 - mu[j] ** 2)
    return c


FUEHRER_LOG = np.concatenate([math.log10(PSI_FUEHRER[k]) + LOGM for k in PSI])
DRITTEL = np.arange(3 * NS) // NS
KOPF = 6.0                       # vorab festgelegt: Hauptauswertung mit allen Führern bis 10^6
U_KANTEN = np.round(np.arange(0.15, 2.5001, 0.1), 2)     # Führer = x^u


def schaetzung(maske, c, a, n_paare):
    """Gewichtete Schätzung für "-K/2", ihr Fehler unter der Münzwurf-Annahme und die gemessene Streuung."""
    aa = a[maske]
    saa = float((aa * aa).sum())
    beta = float((aa * c[maske]).sum() / saa)
    streuung = float(((c[maske] - beta * aa) ** 2).sum() / ((int(maske.sum()) - 1) * n_paare))
    return beta, math.sqrt(n_paare / saa), streuung


def paarzeile(maske, koeff, h, n_paare, halb_k):
    z = dict(charaktere=int(maske.sum()))
    for seite in ("gross", "klein"):
        b, f, st = schaetzung(maske, koeff[seite], GEWICHT[h][seite], n_paare)
        z.update({f"{seite}_schaetzung": b, f"{seite}_fehler": f, f"{seite}_vorhersage": -halb_k[seite],
                  f"{seite}_streuung": st})
    return z


def primzeile(maske, t, halb_pq):
    w = t[maske]
    return dict(charaktere=int(maske.sum()), C_mittel=float(w.mean()), C_fehler=float(w.std(ddof=1) / math.sqrt(len(w))),
                C_vorhersage=-halb_pq, C_standardabweichung=float(w.std(ddof=1)))


# Veröffentlichte Werte des Wettlaufs mod 4 (Sahoo, arXiv:2111.09053, Tabelle 1): pi_2(x;4,3) - pi_2(x;4,1)
SAHOO = {10 ** 7: 16, 5 * 10 ** 7: -441, 10 ** 8: -526, 5 * 10 ** 8: -1786, 10 ** 9: -956, 5 * 10 ** 9: -600, 10 ** 10: -505}
mod4 = {}
PAARE = {h: dict(haupt=[], klassen=[], skala=[]) for h in ABSTAENDE}
EICHUNG = dict(haupt=[], klassen=[], skala=[])
einzel = {}
summe = np.zeros((7, NS, 4), dtype=np.int64)
gezaehlt = np.zeros(4, dtype=np.int64)                   # Primzahlen, Paare h = 2, 4, 6
pruefung = []
zw_geprueft = []                                         # Zählstände, an denen die Zahl der Zwillingspaare geprüft wurde
alle_felder = True                                       # bleibt wahr, solange jede Datei alle 7 Felder enthält
# Stand der Blätter: Cousins und Sechser-Paare sind bis 2·10^11 ausgewertet, Zwillinge bis zum letzten Zählstand.
# Der Abschnitt darüber wurde zuerst mit einer früheren Fassung des Zählwerks gezählt, die nur Zwillinge und Primzahlen
# sortierte. Die heutige Fassung zählt alle drei Abstände; ein höherer Wert hier wertet sie auch darüber aus.
GEGENPROBE_BIS = int(float(sys.argv[2])) if len(sys.argv) > 2 else 2 * 10 ** 11

for lauf in laeufe:
    lo, hi = lauf[:2]
    roh = np.fromfile(os.path.join(ROH, f"faecher_{hi}.bin"), dtype=np.uint32).reshape(-1, NS, 4)
    assert roh.shape[0] in (3, 7), f"faecher_{hi}.bin hat ein unbekanntes Format"
    alle_felder = alle_felder and roh.shape[0] == 7 and len(lauf) == 6
    summe[:roh.shape[0]] += roh
    gezaehlt[:len(lauf) - 2] += lauf[2:]
    aktiv = [h for h in ABSTAENDE if h == 2 or (alle_felder and hi <= GEGENPROBE_BIS)]
    if hi in BEKANNT_ZW:
        assert gezaehlt[1] == BEKANNT_ZW[hi], f"Zwillinge bis {hi}: {gezaehlt[1]}, bekannt {BEKANNT_ZW[hi]}"
        zw_geprueft.append(hi)
    if hi in BEKANNT_PI:
        assert gezaehlt[0] == BEKANNT_PI[hi], f"pi({hi}) = {gezaehlt[0]}, bekannt {BEKANNT_PI[hi]}"
        pruefung.append(dict(x=hi, primzahlen=int(gezaehlt[0]), zwillingspaare=int(gezaehlt[1]),
                             cousins=int(gezaehlt[2]) if alle_felder else None,
                             sechser=int(gezaehlt[3]) if alle_felder else None))
    for i, h in enumerate((4, 6)):
        if alle_felder and hi in BEKANNT_PAARE[h]:
            assert gezaehlt[2 + i] == BEKANNT_PAARE[h][hi], f"{NAME[h]} bis {hi}: {gezaehlt[2 + i]}"
    mod4[hi] = int(summe[0].sum(axis=0) @ PSI["-4"])     # (Paare mit p+2 = 1 mod 4) minus (p+2 = 3 mod 4)
    if hi in SAHOO:
        assert mod4[hi] == SAHOO[hi], f"Wettlauf mod 4 bei {hi}: {mod4[hi]}, veröffentlicht {SAHOO[hi]}"
    if hi < 10 ** 8:
        continue

    u = FUEHRER_LOG / math.log10(hi)                     # Führer = x^u
    masken_klassen = [(f"1e{a}", f"1e{a + 1}", (FUEHRER_LOG >= a) & (FUEHRER_LOG < a + 1)) for a in range(1, 31)]
    masken_klassen = [m for m in masken_klassen if m[2].sum() >= 30]
    masken_skala = [(float(u0), float(u1), (u >= u0) & (u < u1)) for u0, u1 in zip(U_KANTEN, U_KANTEN[1:])]
    masken_skala = [m for m in masken_skala if m[2].sum() >= 200]
    kopfmaske = FUEHRER_LOG <= KOPF

    # Eichung an allen Primzahlen
    n_pr = int(summe[FELD_PRIM].sum())
    halb_pq = 0.5 * (int(np.searchsorted(KLEIN, math.isqrt(hi), side="right")) - 4)
    roh_C = {psi: wht(summe[FELD_PRIM] @ werte) for psi, werte in PSI.items()}
    tC = np.concatenate([roh_C[psi] for psi in PSI]).astype(np.float64)
    EICHUNG["haupt"].append(dict(x=hi, primzahlen=n_pr, **primzeile(kopfmaske, tC, halb_pq)))
    for von, bis, m in masken_klassen:
        EICHUNG["klassen"].append(dict(x=hi, fuehrer_von=von, fuehrer_bis=bis, primzahlen=n_pr, **primzeile(m, tC, halb_pq)))
    for u0, u1, m in masken_skala:
        EICHUNG["skala"].append(dict(x=hi, u_von=u0, u_bis=u1, primzahlen=n_pr, **primzeile(m, tC, halb_pq)))

    for h in aktiv:
        ig, ik = FELD[h]
        n_paare = int(summe[ig].sum())                   # Paare mit p > 100
        assert n_paare == int(summe[ik].sum())
        halb_k = dict(gross=0.5 * int(np.searchsorted(PARTNER[h]["gross"], math.isqrt(hi + h), side="right")),
                      klein=0.5 * int(np.searchsorted(PARTNER[h]["klein"], math.isqrt(hi), side="right")))
        roh_T = {(seite, psi): wht(summe[feld] @ werte) for seite, feld in (("gross", ig), ("klein", ik))
                 for psi, werte in PSI.items()}
        koeff = {seite: np.concatenate([entkorrelieren(roh_T[seite, psi], MU[h][seite]) for psi in PSI])
                 for seite in ("gross", "klein")}
        basis = dict(x=hi, h=h, paare=n_paare, K_gross=int(2 * halb_k["gross"]), K_klein=int(2 * halb_k["klein"]))
        z = dict(basis, **paarzeile(kopfmaske, koeff, h, n_paare, halb_k))
        for seite in ("gross", "klein"):
            z[f"{seite}_sigma_gegen_null"] = z[f"{seite}_schaetzung"] / z[f"{seite}_fehler"]
            z[f"{seite}_sigma_gegen_vorhersage"] = (z[f"{seite}_schaetzung"] - z[f"{seite}_vorhersage"]) / z[f"{seite}_fehler"]
            for i, psi in enumerate(PSI):                # drei unabhängige Drittel der Charaktere
                b, f, _ = schaetzung(kopfmaske & (DRITTEL == i), koeff[seite], GEWICHT[h][seite], n_paare)
                z[f"{seite}_schaetzung_psi{psi}"], z[f"{seite}_fehler_psi{psi}"] = b, f
        if h == 2:
            z["wettlauf_mod4"] = mod4[hi]
            einzel[hi] = {psi: dict(gross=roh_T["gross", psi][:1 << 6].copy(), klein=roh_T["klein", psi][:1 << 6].copy(),
                                    prim=roh_C[psi][:1 << 6].copy()) for psi in PSI}
        PAARE[h]["haupt"].append(z)
        for von, bis, m in masken_klassen:
            PAARE[h]["klassen"].append(dict(basis, fuehrer_von=von, fuehrer_bis=bis, **paarzeile(m, koeff, h, n_paare, halb_k)))
        for u0, u1, m in masken_skala:
            PAARE[h]["skala"].append(dict(basis, u_von=u0, u_bis=u1, **paarzeile(m, koeff, h, n_paare, halb_k)))
        print(f"x = {hi:.0e}  {NAME[h]:13s}: größere Zahl {z['gross_schaetzung']:9.1f} ± {z['gross_fehler']:6.1f} "
              f"(Vorhersage {z['gross_vorhersage']:8.1f}) | kleinere Zahl {z['klein_schaetzung']:9.1f} ± {z['klein_fehler']:6.1f} "
              f"(Vorhersage {z['klein_vorhersage']:8.1f})", flush=True)
    e = EICHUNG["haupt"][-1]
    print(f"x = {hi:.0e}  Eichung      : Primzahlen {e['C_mittel']:9.1f} ± {e['C_fehler']:6.1f} (Vorhersage {e['C_vorhersage']:9.1f})",
          flush=True)


def schreibe(name, zeilen):
    spalten = list(zeilen[0].keys())
    with open(os.path.join(DATEN, name), "w", encoding="utf-8") as f:
        f.write(";".join(spalten) + "\n")
        for z in zeilen:
            f.write(";".join(f"{z[s]:.6g}" if isinstance(z[s], float) else str(z[s]) for s in spalten) + "\n")


for h in ABSTAENDE:
    if PAARE[h]["haupt"]:
        schreibe(f"hauptauswertung_h{h}.csv", PAARE[h]["haupt"])
        schreibe(f"fuehrerklassen_h{h}.csv", PAARE[h]["klassen"])
        schreibe(f"skalierung_h{h}.csv", PAARE[h]["skala"])
schreibe("eichung_primzahlen.csv", EICHUNG["haupt"])

# Einzelne kleine Charaktere beim größten Zählstand (rohe Summen der Zwillinge, zum Nachrechnen)
x = PAARE[2]["haupt"][-1]["x"]
zeilen = []
for psi in PSI:
    for s in range(1 << 6):
        m = 1                                            # Muster = psi(n) * Produkt der Legendre-Symbole (n/l)
        for j in range(6):                               # als Kronecker-Symbol (d/n): d = psi * Produkt der l*,
            if s >> j & 1:                               # l* = l für l = 1 mod 4, sonst -l
                m *= L[j] if L[j] % 4 == 1 else -L[j]    # (nachgerechnet in quadratpartner_gegencheck.py)
        d = int(psi) * m
        zeilen.append(dict(d=d, fuehrer=abs(d), zwillinge_groessere_zahl=int(einzel[x][psi]["gross"][s]),
                           zwillinge_kleinere_zahl=int(einzel[x][psi]["klein"][s]), primzahlen=int(einzel[x][psi]["prim"][s])))
zeilen.sort(key=lambda z: z["fuehrer"])
schreibe("einzelne_charaktere.csv", zeilen)
json.dump(dict(x_max=X_MAX, pruefung=pruefung, zwillinge_geprueft=zw_geprueft, paare={str(h): PAARE[h] for h in ABSTAENDE}, eichung=EICHUNG,
               wettlauf_mod4={str(k): v for k, v in mod4.items()}, sahoo_geprueft=sorted(k for k in SAHOO if k in mod4),
               erste_partner={str(h): {seite: [int(q) for q in PARTNER[h][seite][:8]] for seite in ("gross", "klein")}
                              for h in ABSTAENDE},
               kopf_fuehrer=10 ** int(KOPF)),
          open(os.path.join(DATEN, "ergebnis.json"), "w"), indent=1)
print("OK – Auswertung bis", X_MAX)
