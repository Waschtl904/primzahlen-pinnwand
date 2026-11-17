#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 3 der Primzahlen-Pinnwand: die Abstandsregel – Vorhersagen ohne Zähldaten
=================================================================================

Frage: Bei welchem Abstand h zeigt welche Zahl eines Primzahlpaares (p, p + h) eine Schlagseite?

Die Vermutung "Quadratpartner" (F3.5) sagt für jedes gerade h:
    größere Zahl:  Mittel der Zeichensummen = -1/2 * K+_h(x),  K+_h(x) = #{q prim : q² - h prim, 100 < q² - h <= x}
    kleinere Zahl: Mittel der Zeichensummen = -1/2 * K-_h(x),  K-_h(x) = #{q prim : q² + h prim, 100 < q² <= x}

Regel (bewiesen, soweit sie "null" sagt; für Primzahlen q > 3 und Paare über 100):
    h = 1 mod 3        ->  3 teilt q² - h            ->  K+ = 0, größere Zahl ohne Schlagseite
    h = 2 mod 3        ->  3 teilt q² + h            ->  K- = 0, kleinere Zahl ohne Schlagseite
    h = a² (Quadrat)   ->  q² - h = (q - a)(q + a)   ->  K+ = 0, größere Zahl ohne Schlagseite
    sonst              ->  kein Hindernis; dass es dann unendlich viele Fast-Paare gibt, ist unbewiesen (Bateman–Horn)
Für gerades h heißt das: h = 2 mod 6 nur die größere Zahl, h = 4 mod 6 nur die kleinere, h = 0 mod 6 beide –
außer h ist eine Quadratzahl (36, 144, 324, ...), dann nur die kleinere.

Dieses Programm braucht keine Zählung von Primzahlpaaren. Es zählt nur die Fast-Paare (q² -+ h prim) und rechnet daraus
die Vorhersage für den gewichteten Messwert F5.1 in der Hauptfamilie (6.222 Muster, Führer bis 10^6), einschließlich der
Korrektur F5.7 für Partner q, die den Führer teilen.

Ausgabe: ausgabe/abstandsregel/vorhersage.json und vorhersage.md
"""
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "abstandsregel")
os.makedirs(AUS, exist_ok=True)

L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
K = len(L)
NS = 1 << K
PSI_FUEHRER = (4, 8, 8)                                  # psi = -4, 8, -8
ABSTAENDE = list(range(2, 37, 2))
GRENZEN = [10 ** 8, 2 * 10 ** 8, 5 * 10 ** 8, 10 ** 9]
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


def regel(h):
    """Welche Seite kann nach der Regel keine Schlagseite haben? Liefert (größere Zahl null?, kleinere Zahl null?, Grund)."""
    quadrat = math.isqrt(h) ** 2 == h
    gruende = []
    if h % 3 == 1:
        gruende.append("3 teilt q² − h")
    if quadrat:
        a = math.isqrt(h)
        gruende.append(f"q² − h = (q − {a})(q + {a})")
    if h % 3 == 2:
        gruende.append("3 teilt q² + h")
    return h % 3 == 1 or quadrat, h % 3 == 2, "; ".join(gruende)


def legendre(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)


def mittelwerte(verboten):
    """Mittel des Legendre-Symbols über alle Reste, die die Zahl annehmen kann (ohne 0 und ohne `verboten`)."""
    mu = []
    for l in L:
        erlaubt = [a for a in range(1, l) if (a - verboten) % l]
        mu.append(sum(legendre(a, l) for a in erlaubt) / len(erlaubt))
    return mu


def muster_auf(mu, q=None):
    """Wert jedes entkoppelten Musters g_S auf einer Quadratzahl q² (F4.3). q = None: alle Symbole +1, das ist a_S."""
    g = np.ones(1)
    for l, m in zip(L, mu):
        symbol = 0.0 if q == l else 1.0
        g = np.concatenate([g, g * (symbol - m) / math.sqrt(1 - m * m)])
    return np.concatenate([g] * 3)


LOGM = np.zeros(1)
for l in L:
    LOGM = np.concatenate([LOGM, LOGM + math.log10(l)])
HAUPT = np.concatenate([math.log10(f) + LOGM for f in PSI_FUEHRER]) <= 6.0
assert int(HAUPT.sum()) == 6222

sieb = np.ones(math.isqrt(GRENZEN[-1] + 36) + 2, dtype=bool)
sieb[:2] = False
for i in range(2, math.isqrt(len(sieb)) + 1):
    if sieb[i]:
        sieb[i * i::i] = False
Q = [int(q) for q in np.nonzero(sieb)[0]]

ergebnis = {}
for h in ABSTAENDE:
    null_gross, null_klein, grund = regel(h)
    # Fast-Paare (q² − h, q²) und (q², q² + h); die kleinere Zahl muss wie bei den Paaren über 100 liegen
    partner = dict(gross=[q for q in Q if q * q - h > 100 and ist_prim(q * q - h)],
                   klein=[q for q in Q if q * q > 100 and ist_prim(q * q + h)])
    assert (len(partner["gross"]) == 0) == null_gross and (len(partner["klein"]) == 0) == null_klein, f"Regel verletzt bei h = {h}"
    mu = dict(gross=mittelwerte(h), klein=mittelwerte(-h))   # größere Zahl meidet den Rest h, kleinere den Rest −h
    eintrag = dict(null_gross=null_gross, null_klein=null_klein, grund=grund)
    for seite in SEITEN:
        a = muster_auf(mu[seite])[HAUPT]
        saa = float((a * a).sum())
        # Beitrag eines Fast-Paares zum gewichteten Messwert: −1/2, außer q teilt manche Führer (F5.7)
        beitrag = {q: -0.5 * float((a * muster_auf(mu[seite], q)[HAUPT]).sum()) / saa for q in L if q in partner[seite]}
        zeile = []
        for x in GRENZEN:
            qs = [q for q in partner[seite] if (q * q - h if seite == "gross" else q * q) <= x]
            zeile.append(dict(x=x, K=len(qs), vorhersage=sum(beitrag.get(q, -0.5) for q in qs)))
        eintrag[seite] = zeile
        eintrag[f"erste_partner_{seite}"] = partner[seite][:6]
    ergebnis[str(h)] = eintrag

# Abgleich mit Bekanntem: K der Blätter (F3.3) und die Verschiebung F5.7 der Zwillinge bis 10^8 bleibt unter 0,58
assert [z["K"] for z in ergebnis["2"]["gross"]] == [255, 334, 495, 649]
assert [z["K"] for z in ergebnis["4"]["klein"]] == [180, 238, 330, 424]
assert [(a["K"], b["K"]) for a, b in zip(ergebnis["6"]["gross"], ergebnis["6"]["klein"])] == [(200, 124), (253, 155), (369, 226), (490, 286)]
assert abs(ergebnis["2"]["gross"][0]["vorhersage"] + 255 / 2 - 0.570275) < 1e-6

with open(os.path.join(AUS, "vorhersage.json"), "w", encoding="utf-8") as f:
    json.dump(dict(abstaende=ABSTAENDE, grenzen=GRENZEN, vorhersage=ergebnis), f, indent=1)


def de(wert, stellen=1):
    text = f"{wert:,.{stellen}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" + text[1:]) if text.startswith("-") and float(text[1:].replace(".", "").replace(",", ".")) else text.lstrip("-")


zeilen = ["| h | h mod 6 | größere Zahl bis 10⁸ | größere Zahl, 10⁸ bis 10⁹ | kleinere Zahl bis 10⁸ | kleinere Zahl, 10⁸ bis 10⁹ | Grund für die Null |",
          "|---|---|---|---|---|---|---|"]
for h in ABSTAENDE:
    e = ergebnis[str(h)]
    zellen = []
    for seite in SEITEN:
        v0, v1 = e[seite][0]["vorhersage"], e[seite][-1]["vorhersage"]
        null = e[f"null_{seite}"]
        zellen += ["0" if null else de(v0), "0" if null else de(v1 - v0)]
    zeilen.append(f"| {h} | {h % 6} | " + " | ".join(zellen) + f" | {e['grund'] or '–'} |")
with open(os.path.join(AUS, "tabelle_vorhersage.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(zeilen) + "\n")
print("\n".join(zeilen))
