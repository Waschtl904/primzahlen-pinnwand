#!/usr/bin/env python3
"""Nachuntersuchung zu Experiment 1: Was zeigt das 360er-Raster, was das 30er-Raster nicht zeigt?

Geprüft werden drei Beobachtungen:
  A  Quadrate von Primzahlen > 5 landen in nur wenigen Spalten.
  B  Genau diese „Quadratspalten“ enthalten etwas weniger Primzahlen (Tschebyschow-Schlagseite).
  C  Der Spurversatz einer Primzahl p lässt sich an den Nachbarn der Spaltenzahl ablesen.
Ergebnis: Textausgabe und ausgabe/experiment_spaltenzahl/daten/quadratspalten.csv
"""
import csv
import math
import os
import random

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ausgabe", "experiment_spaltenzahl", "daten")
N_MAX = 100_000_000
RASTER = (30, 60, 360)

sieb = np.ones(N_MAX + 1, dtype=bool)
sieb[:2] = False
for i in range(2, int(N_MAX ** 0.5) + 1):
    if sieb[i]:
        sieb[i * i::i] = False
P = np.nonzero(sieb)[0]
del sieb
assert len(P) == 5_761_455, len(P)          # bekannter Wert von π(10^8)

zeilen = []
for w in RASTER:
    erlaubt = [r for r in range(w) if math.gcd(r, w) == 1]
    # A: Reste der Primzahlquadrate, einmal gemessen, einmal unabhängig über alle erlaubten Reste berechnet
    gemessen = sorted(set(int(x) for x in np.unique((P[P > 5][:200_000].astype(np.int64) ** 2) % w)))
    quadrate = sorted({r * r % w for r in erlaubt})
    assert gemessen == quadrate, (w, gemessen, quadrate)
    wurzeln = {q: sum(1 for r in erlaubt if r * r % w == q) for q in quadrate}
    assert len(set(wurzeln.values())) == 1
    k = next(iter(wurzeln.values()))
    print(f"\n=== {w} Spalten: {len(erlaubt)} helle Spalten, Quadratspalten {quadrate}, je {k} Wurzeln ===")
    # B: Primzahlen je Spalte bis x
    for x in (10 ** 6, 10 ** 7, 10 ** 8):
        px = P[P <= x]
        anz = np.bincount(px % w, minlength=w)
        q_mittel = float(np.mean([anz[r] for r in quadrate]))
        rest = [r for r in erlaubt if r not in quadrate]
        r_mittel = float(np.mean([anz[r] for r in rest]))
        # Vorhersage: Jedes Primzahlquadrat p² ≤ x „kostet“ seine Spalte eine halbe Primzahl
        wurzel_px = int(np.searchsorted(P, math.isqrt(x), side="right")) - sum(1 for p in (2, 3, 5) if w % p == 0)
        vorhersage = -0.5 * wurzel_px / len(quadrate)
        rang = sorted(erlaubt, key=lambda r: anz[r])
        plaetze = sorted(rang.index(r) + 1 for r in quadrate)
        # Gegencheck: Wie oft ist eine zufällige Auswahl gleich vieler Spalten mindestens so „leer“?
        rnd = random.Random(360)
        treffer = sum(np.mean([anz[r] for r in rnd.sample(erlaubt, len(quadrate))]) <= q_mittel for _ in range(20000))
        print(f"x=10^{round(math.log10(x))}: Quadratspalten {q_mittel:.1f}, übrige {r_mittel:.1f}, "
              f"Differenz {q_mittel - r_mittel:+.1f} (Vorhersage {vorhersage:+.1f}), "
              f"Plätze von unten {plaetze} von {len(erlaubt)}, Zufallsauswahl ebenso leer: {treffer / 200:.2f} %")
        zeilen.append([w, x, len(quadrate), round(q_mittel, 1), round(r_mittel, 1), round(q_mittel - r_mittel, 1),
                       round(vorhersage, 1), " ".join(map(str, plaetze)), round(treffer / 200, 2)])

# C: Spurversatz d von p im Raster mit w Spalten  <=>  p teilt w + d
print("\n=== Nachbarn von 360 ===")
def zerlege(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1
    return f + ([n] if n > 1 else [])
for d in range(-9, 10):
    if d:
        fakt = zerlege(360 + d)
        assert math.prod(fakt) == 360 + d
        print(f"{d:+d}: {360 + d} = {'·'.join(map(str, fakt))}")
for w in RASTER:
    for p in (7, 11, 13, 17, 19, 23, 29, 31):
        for d in range(-p // 2, p // 2 + 1):
            assert ((w + d) % p == 0) == all((n + w + d) % p == 0 for n in range(p, 40 * p, p))

with open(os.path.join(OUT, "quadratspalten.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh, delimiter=";")
    wr.writerow(["Spalten", "x", "Quadratspalten", "Mittel_Quadratspalten", "Mittel_uebrige", "Differenz",
                 "Vorhersage", "Plaetze_von_unten", "Zufallsauswahl_ebenso_leer_Prozent"])
    wr.writerows(zeilen)
print("\nOK – Gegenchecks bestanden.")
