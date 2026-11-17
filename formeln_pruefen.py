#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rechnet die Formeln F1.1 bis F5.9 der Formelblätter (FORMELN.md) nach.

Das Skript benutzt keine Auswertung der anderen Programme. Es liest nur
    ausgabe/quadratpartner/daten/zeichensummen.npz   (rohe, ganzzahlige Zeichensummen, von quadratpartner_export.py)
    ausgabe/erkundung/daten/zaehlung_bis_1e11.npz    (Primzahlen je Rest mod 2520, von erkundung_rechnen.py)
und vergleicht am Ende mit den gedruckten Zahlen aus
    ausgabe/quadratpartner/daten/ergebnis.json       (von quadratpartner_auswerten.py)
    ausgabe/erkundung/daten/schwerpunkt.csv          (von erkundung_auswerten.py).
Die Entkopplung wird hier auf einem zweiten Weg gerechnet (Summe über Teilmengen statt Transformation im Fachraum).

Jede Prüfung trägt die Nummer der Formel, die sie prüft. Aufruf:  python3 formeln_pruefen.py     (ca. 1 Minute)

Was das Skript NICHT prüft: die Fachzählungen des Siebs über 10^8 hinaus (dafür: quadratpartner.c neu laufen lassen)
und die Frage, ob das Münzwurf-Modell die Wirklichkeit trifft. Geprüft wird, ob Formeln, Programm und gedruckte Zahlen
zueinander passen.
"""
import cmath
import json
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
DATEN = os.path.join(HIER, "ausgabe", "quadratpartner", "daten")
L = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]
PROTOKOLL = []


def ok(nummer, text):
    PROTOKOLL.append((nummer, text))
    print(f"OK  {nummer:5s} {text}")


def de(n):
    """Ganze Zahl mit Tausenderpunkten."""
    return f"{n:,}".replace(",", ".")


def nahe(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def ist_prim(n):
    """Miller-Rabin mit festen Basen, deterministisch weit über 10^12 hinaus."""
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


def sieb(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, math.isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = False
    return s


def legendre(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)


def psi_wert(psi, n):
    """Die drei Charaktere mit geradem Führer: (-4/n), (8/n), (-8/n) für ungerades n."""
    r = n % 8
    return {-4: {1: 1, 3: -1, 5: 1, 7: -1}, 8: {1: 1, 3: -1, 5: -1, 7: 1}, -8: {1: 1, 3: 1, 5: -1, 7: -1}}[psi][r]


SIEB6 = sieb(10 ** 6 + 400)
P6 = np.nonzero(SIEB6[:10 ** 6 + 1])[0]

# ====================================================================== F1: Zählen und Nähern
assert len(P6) == 78498
ok("F1.1", "π(10⁶) = 78.498")


def ei(u):
    summe, glied, k = 0.0, 1.0, 0
    while True:
        k += 1
        glied *= u / k
        summe += glied / k
        if glied / k < 1e-17 * summe:
            return 0.5772156649015329 + math.log(u) + summe


def li(x):
    return ei(math.log(x)) - ei(math.log(2))


def li_integral(x, n=4_000_000):
    """Zweiter Weg: mit t = e^u wird das Integral zu ∫ e^u/u du; Simpson-Regel mit n Streifen."""
    u = np.linspace(math.log(2), math.log(x), n + 1)
    f = np.exp(u) / u
    return float((u[1] - u[0]) / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum()))


for x, soll in ((10 ** 5, 9628.7638), (10 ** 6, 78626.5040)):
    assert abs(li(x) - soll) < 1e-4 and abs(li_integral(x) - soll) < 1e-4, (x, li(x), li_integral(x))
ok("F1.3", "Li(10⁵) = 9.628,7638 und Li(10⁶) = 78.626,5040 auf zwei Wegen (Reihe, Integral)")

for m, soll in ((30, (4, 15)), (60, (4, 15)), (360, (4, 15)), (210, (8, 35))):
    hell = sum(1 for a in range(m) if math.gcd(a, m) == 1)
    produkt = 1.0
    for p in (2, 3, 5, 7):
        if m % p == 0:
            produkt *= 1 - 1 / p
    assert hell * soll[1] == soll[0] * m and nahe(produkt, soll[0] / soll[1])
ok("F1.4", "Anteil heller Spalten: 4/15 für 30, 60, 360 und 8/35 für 210")

VERSATZ = {30: {7: -2, 11: 3, 13: -4, 17: 4, 19: 8}, 60: {7: 3, 11: -5, 13: 5, 17: 8, 19: -3},
           360: {7: -3, 11: 3, 13: 4, 17: -3, 19: 1}, 210: {7: 0, 11: -1, 13: -2, 17: -6, 19: -1}}
for m, zeile in VERSATZ.items():
    for p, s in zeile.items():
        assert (m + s) % p == 0 and abs(s) <= p / 2
        # von Hand: steht ein Vielfaches von p in Zeile z, Spalte c, dann auch in Zeile z+1, Spalte c+s
        assert all(((z + 1) * m + c + s) % p == 0 for z in range(3) for c in range(m) if (z * m + c) % p == 0)
ok("F1.5", "Spurversatz: alle 20 Einträge der Tabelle auf Blatt E6")

kandidaten = sum(1 for n in range(1, 10 ** 6 + 1) if math.gcd(n, 30) == 1)
assert kandidaten == 266666 and len(P6) - 3 == 78495 and round(100 * 78495 / 266666, 2) == 29.44
assert all(sum(1 for n in range(1, 10 ** 6 + 1) if math.gcd(n, m) == 1) == kandidaten for m in (60, 360))
ok("F1.6", "Trefferquote bis 10⁶: 78.495 Primzahlen unter 266.666 Kandidaten = 29,44 % für 30, 60 und 360")
# Der Zähler ist allgemein die Zahl der Primzahlen bis x, die m nicht teilen. π(x) − ω(m) stimmt erst, wenn x alle
# Primfaktoren von m erreicht hat (Hinweis der dritten Prüfrunde).
for m in (30, 60, 360, 210):
    teiler = [int(q) for q in P6[:10] if m % q == 0]
    for x in range(1, 60):
        zaehler = sum(1 for q in P6[:20] if q <= x and m % q)
        pi_x = sum(1 for q in P6[:20] if q <= x)
        assert zaehler == pi_x - sum(1 for q in teiler if q <= x)
        assert (zaehler == pi_x - len(teiler)) == (x >= max(teiler))
ok("F1.6", "Zähler der Trefferquote: π(x) − ω(m) gilt genau dann, wenn x ≥ größter Primfaktor von m (geprüft für x < 60)")

# ====================================================================== F2: Nachlese
# Zählung bis 10^11 aus erkundung_rechnen.py: Primzahlen je Rest mod 2520 an 321 Zählständen
N11 = np.load(os.path.join(HIER, "ausgabe", "erkundung", "daten", "zaehlung_bis_1e11.npz"))
X11, REST11 = N11["x"], N11["rest2520"]
assert int(X11[-1]) == 10 ** 11 and int(REST11[-1].sum()) == 4118054813          # π(10¹¹), bekannter Wert
KLEIN11 = np.nonzero(sieb(math.isqrt(10 ** 11) + 10))[0]
PI_WURZEL11 = np.array([np.searchsorted(KLEIN11, math.isqrt(int(x)), side="right") for x in X11])


def je_rest(w):
    """Primzahlen je Rest mod w an allen Zählständen (w teilt 2520)."""
    aus = np.zeros((len(X11), w), dtype=np.int64)
    np.add.at(aus, (slice(None), np.arange(2520) % w), REST11)
    return aus


quadrate = sorted({a * a % 360 for a in range(360) if math.gcd(a, 360) == 1})
assert quadrate == [1, 49, 121, 169, 241, 289] and all(int(p) ** 2 % 360 in quadrate for p in P6[3:2000])
assert [b - a for a, b in zip(quadrate, quadrate[1:] + [361])] == [48, 72] * 3
ok("F2.1", "Primzahlquadrate mod 360: sechs Reste, Abstände 48° und 72°")

s360 = je_rest(360)[-1]
helle = [a for a in range(360) if math.gcd(a, 360) == 1]
uebrige = [a for a in helle if a not in quadrate]
gezaehlt = s360[quadrate].mean() - s360[uebrige].mean()
assert len(uebrige) == 90 and int(PI_WURZEL11[-1]) == 27293
assert round(gezaehlt, 1) == -3353.7 and round(-(27293 - 3) / 12, 1) == -2274.2
ok("F2.3", "Quadratspalten bis 10¹¹: Faustregel −(27.293 − 3)/12 = −2.274,2; gezählt −3.353,7")


def moebius(w):
    m, d = 1, 2
    while d * d <= w:
        if w % d == 0:
            w //= d
            if w % d == 0:
                return 0
            m = -m
        d += 1
    return -m if w > 1 else m


def grenzwert(w):
    erlaubt = [b for b in range(w) if math.gcd(b, w) == 1]
    return (moebius(w) - sum(cmath.exp(2j * math.pi * (b * b % w) / w) for b in erlaubt)) / (2 * len(erlaubt))


for w, betrag, winkel in ((5, 0.279508, 180.0), (30, 0.193484, 136.245), (60, 0.404508, 150.0), (210, 0.197449, 48.365)):
    a = grenzwert(w)
    assert abs(abs(a) - betrag) < 1e-6 and abs(math.degrees(cmath.phase(a)) % 360 - winkel) < 1e-3, (w, a)
assert abs(grenzwert(360)) < 1e-12
phi = (1 + 5 ** 0.5) / 2
assert nahe(abs(grenzwert(60)), phi / 4) and nahe(abs(grenzwert(5)), 5 ** 0.5 / 8)
assert nahe(abs(1 + cmath.exp(2j * math.pi * 72 / 360)), phi) and nahe(abs(1 + cmath.exp(2j * math.pi * 216 / 360)), 1 / phi)
# die Ramanujan-Summe: Mittel von e(a/w) über die teilerfremden Reste ist μ(w)/φ(w)
for w in (5, 30, 60, 210, 360):
    erlaubt = [b for b in range(w) if math.gcd(b, w) == 1]
    assert abs(sum(cmath.exp(2j * math.pi * b / w) for b in erlaubt) / len(erlaubt) - moebius(w) / len(erlaubt)) < 1e-12
ok("F2.5", "Schwerpunkt-Grenzwert: 0,279508/180°, 0,193484/136,245°, 0,404508/150°, 0,197449/48,365°, 360er-Rad exakt 0")


# Messgröße F2.4: Mittel über die 201 Zählstände von 10⁶ bis 10¹¹
def schwerpunkt_gemessen(w):
    zahl = je_rest(w)
    erlaubt = [b for b in range(w) if math.gcd(b, w) == 1]
    pfeile = np.array([cmath.exp(2j * math.pi * b / w) for b in erlaubt])
    m_w = (zahl[:, erlaubt] @ pfeile - moebius(w) / len(erlaubt) * zahl[:, erlaubt].sum(axis=1)) / np.maximum(PI_WURZEL11, 1)
    ab = X11 >= 10 ** 6
    assert int(ab.sum()) == 201
    return complex(m_w[ab].mean())


with open(os.path.join(HIER, "ausgabe", "erkundung", "daten", "schwerpunkt.csv"), encoding="utf-8") as f:
    GEDRUCKT_SP = {int(z.split(";")[0]): z.strip().split(";") for z in f.read().splitlines()[1:]}
for w in (5, 30, 60, 210, 360):
    m_w = schwerpunkt_gemessen(w)
    assert abs(abs(m_w) - float(GEDRUCKT_SP[w][3])) < 6e-5, (w, m_w)
    assert abs(m_w) < 0.02 or abs((math.degrees(cmath.phase(m_w)) - float(GEDRUCKT_SP[w][4]) + 180) % 360 - 180) < 0.06, (w, m_w)
m60, m30 = schwerpunkt_gemessen(60), schwerpunkt_gemessen(30)
SP_TEXT = (f"{abs(m30):.4f} bei {math.degrees(cmath.phase(m30)) % 360:.1f}° (30er-Rad), "
           f"{abs(m60):.4f} bei {math.degrees(cmath.phase(m60)) % 360:.1f}° (60er-Rad)").replace(".", ",")
ok("F2.4", "Schwerpunkt, Mittel über 201 Zählstände von 10⁶ bis 10¹¹, neu gerechnet = schwerpunkt.csv: " + SP_TEXT)


def hl_faktor(w):
    f, p = 1.0, 3
    while p <= w:
        if w % p == 0 and all(p % t for t in range(2, p)):
            f *= (p - 1) / (p - 2)
        p += 2
    return f


assert nahe(hl_faktor(30), 8 / 3) and nahe(hl_faktor(60), 8 / 3) and nahe(hl_faktor(360), 8 / 3) and nahe(hl_faktor(210), 16 / 5)
paare6 = {d: int(SIEB6[P6 + d].sum()) for d in (2, 30, 60, 360, 210)}
assert paare6 == {2: 8169, 30: 21990, 60: 21830, 360: 21843, 210: 26178}
ok("F2.6", "Hardy–Littlewood-Faktoren 8/3 und 16/5; Paarzahlen bis 10⁶: 21.990, 21.830, 21.843, 26.178 bei 8.169 Zwillingen")

senk = dict(zip(N11["senkrecht_w"].tolist(), N11["senkrecht"][-1].tolist()))
zw11 = int(N11["zwilling"][-1].sum())
assert zw11 == 224376048                                 # bekannte Zahl der Zwillingspaare bis 10¹¹
assert [f"{senk[w] / zw11:.4f}" for w in (30, 60, 360, 210)] == ["2.6665", "2.6666", "2.6666", "3.1999"]
ok("F2.6", "Zeilennachbarn bis 10¹¹, geteilt durch 224.376.048 Zwillingspaare: 2,6665 (30), 2,6666 (60), 2,6666 (360), 3,1999 (210)")

folge = N11["folge30"]
anteil = {k: float(np.trace(folge[X11.tolist().index(10 ** k)].reshape(30, 30)) / folge[X11.tolist().index(10 ** k)].sum())
          for k in (7, 9, 11)}
assert [round(100 * anteil[k], 2) for k in (7, 9, 11)] == [3.57, 5.15, 6.27]
assert int(folge[X11.tolist().index(10 ** 7)].sum()) == 664579          # Nenner von F2.7 ist π(x)
ok("F2.7", "Wiederholung derselben 30er-Spalte: 3,57 % bis 10⁷, 5,15 % bis 10⁹, 6,27 % bis 10¹¹ (bei Gleichverteilung 12,5 %)")

# ====================================================================== F3: die Vermutung
WURZEL = math.isqrt(5 * 10 ** 11 + 6) + 1
KLEIN = [int(q) for q in np.nonzero(sieb(WURZEL))[0]]


def K(h, seite, x, ab=11):
    """Zahl der Primzahlen q >= ab, für die q² das Quadrat eines Fast-Paares bis x ist."""
    if seite == "gross":                                 # (q² − h, q²): die größere Zahl ist das Quadrat
        return sum(1 for q in KLEIN if q >= ab and q * q - h <= x and ist_prim(q * q - h))
    return sum(1 for q in KLEIN if q >= ab and q * q <= x and ist_prim(q * q + h))   # (q², q² + h)


assert [K(2, "gross", x) for x in (10 ** 8, 10 ** 9, 10 ** 10, 10 ** 11, 5 * 10 ** 11)] == [255, 649, 1591, 4076, 7900]
assert K(2, "gross", 5 * 10 ** 11, ab=2) == 7904
assert [q * q - 2 for q in KLEIN[:4] if ist_prim(q * q - 2)] == [2, 7, 23, 47]
ok("F3.3", "K(x) für Zwillinge: 255, 649, 1.591, 4.076, 7.900; ohne Untergrenze 7.904")
x2 = 2 * 10 ** 11
assert (K(2, "klein", x2), K(2, "gross", x2), K(4, "klein", x2), K(4, "gross", x2), K(6, "klein", x2), K(6, "gross", x2)) \
    == (0, 5416, 3547, 0, 2553, 4090)
assert all((q * q + 2) % 3 == 0 for q in KLEIN if q > 3) and all((q * q - 4) == (q - 2) * (q + 2) for q in KLEIN[:50])
ok("F3.5", "Gegenprobe bis 2·10¹¹: K = 0 / 5.416 (Zwillinge), 3.547 / 0 (Cousins), 2.553 / 4.090 (Sechser-Paare)")

# ====================================================================== F4: Musterfamilie und Nullmodell
Z = np.load(os.path.join(DATEN, "zeichensummen.npz"))
MASKE, PSI, FUEHRER, DISKR = Z["maske"], Z["psi"], Z["fuehrer"], Z["d"]
N_MUSTER = len(MASKE)
HAUPT = FUEHRER <= 10 ** 6
ZWEITE = ~HAUPT

# eigene Aufzählung der Familie: alle quadratfreien m aus den 21 Primzahlen, Führer 4m (psi = -4) oder 8m (psi = ±8)
eigene = set()


def aufzaehlen(start, m, maske):
    for psi, f in ((-4, 4), (8, 8), (-8, 8)):
        if f * m <= 10 ** 8:
            eigene.add((psi, maske))
    for j in range(start, len(L)):
        if 4 * m * L[j] <= 10 ** 8:
            aufzaehlen(j + 1, m * L[j], maske | 1 << j)


aufzaehlen(0, 1, 0)
assert eigene == set(zip(PSI.tolist(), MASKE.tolist())) and int(HAUPT.sum()) == 6222 and int(ZWEITE.sum()) == 36432
ok("F3.1", "Musterfamilie: 6.222 Muster mit Führer bis 10⁶, weitere 36.432 bis 10⁸ (eigene Aufzählung = Liste)")


def mu(l, verboten):
    """Mittel des Legendre-Symbols über alle Reste außer 0 und dem verbotenen Rest."""
    return -legendre(verboten, l) / (l - 2)


# Nullmodell exakt durchgezählt für die Primzahlen 5, 7, 11 und den Rest mod 8: alle erlaubten Restkombinationen gleich wahrscheinlich
for h, seite in ((2, "gross"), (2, "klein"), (4, "gross"), (4, "klein"), (6, "gross"), (6, "klein")):
    v = h if seite == "gross" else -h
    drei = L[:3]
    for l in L:
        erlaubt = [a for a in range(1, l) if (a - v) % l]
        assert nahe(sum(legendre(a, l) for a in erlaubt) / len(erlaubt), mu(l, v))
    faelle = [(r8, a, b, c) for r8 in (1, 3, 5, 7) for a in range(1, 5) for b in range(1, 7) for c in range(1, 11)
              if (a - v) % 5 and (b - v) % 7 and (c - v) % 11]
    muster = []
    for psi in (-4, 8, -8):
        for s in range(8):
            werte = []
            for r8, a, b, c in faelle:
                g = psi_wert(psi, r8)
                for j, rest in enumerate((a, b, c)):
                    if s >> j & 1:
                        m_ = mu(drei[j], v)
                        g *= (legendre(rest, drei[j]) - m_) / math.sqrt(1 - m_ * m_)
                werte.append(g)
            muster.append(werte)
    gram = np.array(muster) @ np.array(muster).T / len(faelle)
    assert np.abs(gram - np.eye(24)).max() < 1e-12 and np.abs(np.array(muster).mean(axis=1)).max() < 1e-12
ok("F4.2", "Mittel des Legendre-Symbols −(v/l)/(l − 2): für alle 21 Primzahlen und alle sechs Fälle durchgezählt")
ok("F4.3", "Nullmodell: 24 entkoppelte Muster (mod 8, 5, 7, 11) haben Mittel 0, Streuung 1 und sind paarweise unkorreliert")


def gewicht(maske, h, seite):
    v, a = (h if seite == "gross" else -h), 1.0
    for j, l in enumerate(L):
        if maske >> j & 1:
            m_ = mu(l, v)
            a *= math.sqrt((1 - m_) / (1 + m_))
    return a


for q in (89, 97, 101):                                  # q teilt keinen Führer: jedes Legendre-Symbol von q² ist +1
    for maske in (0b1, 0b101, 0b1110):
        g = 1.0
        for j, l in enumerate(L):
            if maske >> j & 1:
                m_ = mu(l, 2)
                g *= (legendre(q * q, l) - m_) / math.sqrt(1 - m_ * m_)
        assert nahe(g * psi_wert(-4, q * q), gewicht(maske, 2, "gross"))
ok("F4.4", "Gewicht a_S = Wert des entkoppelten Musters auf einem Primzahlquadrat")

# ====================================================================== F5: Schätzung aus den Zeichensummen
ZEILE = {(int(p), int(m)): i for i, (p, m) in enumerate(zip(PSI, MASKE))}


def entkoppeln(T, h, seite):
    """C_S aus den rohen Summen T_S' aller Teilmengen S' von S (Formel F4.3 ausmultipliziert)."""
    v = h if seite == "gross" else -h
    mus = [mu(l, v) for l in L]
    C = np.empty(T.shape, dtype=np.float64)
    for i in range(N_MUSTER):
        maske, psi = int(MASKE[i]), int(PSI[i])
        bits = [j for j in range(len(L)) if maske >> j & 1]
        norm = 1.0
        for j in bits:
            norm /= math.sqrt(1 - mus[j] ** 2)
        spalten, faktoren, teil = [], [], maske
        while True:                                      # alle Teilmengen von maske
            f = 1.0
            for j in bits:
                if not teil >> j & 1:
                    f *= -mus[j]
            spalten.append(ZEILE[psi, teil])
            faktoren.append(f)
            if teil == 0:
                break
            teil = (teil - 1) & maske
        C[:, i] = norm * (T[:, spalten] @ np.array(faktoren))
    return C


def schaetzung(C, a, auswahl, n_paare):
    aa = a[auswahl]
    saa = float((aa * aa).sum())
    beta = (C[:, auswahl] @ aa) / saa
    fehler = np.sqrt(n_paare / saa)
    rest = C[:, auswahl] - np.outer(beta, aa)
    streuung = (rest ** 2).sum(axis=1) / ((int(auswahl.sum()) - 1) * n_paare)
    return beta, fehler, streuung


with open(os.path.join(DATEN, "ergebnis.json"), encoding="utf-8") as f:
    E = json.load(f)
ERG = {}
for h in (2, 4, 6):
    xs, paare = Z[f"h{h}_x"], Z[f"h{h}_paare"].astype(np.float64)
    gedruckt = E["paare"][str(h)]["haupt"]
    assert [z["x"] for z in gedruckt] == xs.tolist() and [z["paare"] for z in gedruckt] == Z[f"h{h}_paare"].tolist()
    for seite in ("gross", "klein"):
        C = entkoppeln(Z[f"h{h}_T_{seite}"].astype(np.float64), h, seite)
        a = np.array([gewicht(int(m), h, seite) for m in MASKE])
        beta, fehler, streuung = schaetzung(C, a, HAUPT, paare)
        k = np.array([K(h, seite, int(x)) for x in xs])
        for i, z in enumerate(gedruckt):
            assert nahe(beta[i], z[f"{seite}_schaetzung"], 1e-9) and nahe(fehler[i], z[f"{seite}_fehler"], 1e-9)
            assert nahe(streuung[i], z[f"{seite}_streuung"], 1e-9) and z[f"{seite}_vorhersage"] == -k[i] / 2
        ERG[h, seite] = dict(x=xs, beta=beta, fehler=fehler, K=k, C=C, a=a, paare=paare, streuung=streuung)
ok("F5.1", "Schätzung, Fehler und Streuung an allen 34 Zählständen (Zwillinge, Cousins, Sechser-Paare; beide Zahlen): "
           "aus den Zeichensummen neu gerechnet = ergebnis.json")

g, kl = ERG[2, "gross"], ERG[2, "klein"]
assert (round(g["beta"][-1], 1), round(g["fehler"][-1], 1), int(g["K"][-1])) == (-4351.9, 421.8, 7900)
assert (round(kl["beta"][-1], 1), round(kl["fehler"][-1], 1)) == (-943.7, 447.4)
assert round(abs(g["beta"][-1] / g["fehler"][-1]), 1) == 10.3 and int(g["paare"][-1]) == 986222306
ok("F5.2", "Fehlerangabe: N = 986.222.306 Paare, σ = 421,8, Messwert / σ = 10,3")
ok("F5.1", "Zwillinge bis 5·10¹¹: −4.351,9 ± 421,8 bei Vorhersage −3.950 (10,3 σ im Modell); Kontrolle −943,7 ± 447,4")

gedruckt_z3 = {(2, "klein"): (-654.5, 293.4), (2, "gross"): (-2828.4, 276.6), (4, "klein"): (-2065.8, 240.4),
               (4, "gross"): (5.5, 190.4), (6, "klein"): (-1414.8, 307.7), (6, "gross"): (-1958.1, 349.7)}
for (h, seite), (b, f) in gedruckt_z3.items():
    i = ERG[h, seite]["x"].tolist().index(2 * 10 ** 11)
    assert (round(ERG[h, seite]["beta"][i], 1), round(ERG[h, seite]["fehler"][i], 1)) == (b, f), (h, seite)
ok("F5.1", "Blatt Z3: alle sechs Messwerte bei 2·10¹¹")

b2, f2, _ = schaetzung(g["C"], g["a"], ZWEITE, g["paare"])
b2k, f2k, _ = schaetzung(kl["C"], kl["a"], ZWEITE, kl["paare"])
assert (round(b2[-1]), round(f2[-1]), round(b2k[-1]), round(f2k[-1])) == (-3648, 176, 50, 190)
assert round(abs(b2[-1] / f2[-1]), 1) == 20.7 and round(abs((b2[-1] + 3950) / f2[-1]), 1) == 1.7
ok("F5.1", "Zweite Familie (36.432 Muster): −3.648 ± 176, Kontrolle 50 ± 190; 20,7 σ neben null, 1,7 σ neben der Vorhersage")

teile = []
for psi in (-4, 8, -8):
    b, f, _ = schaetzung(g["C"], g["a"], HAUPT & (PSI == psi), g["paare"])
    teile.append((int((HAUPT & (PSI == psi)).sum()), round(b[-1]), round(f[-1])))
assert [t[1:] for t in teile] == [(-4783, 660), (-4218, 775), (-3891, 775)] and sum(t[0] for t in teile) == 6222
ok("F5.1", f"Drei Teilfamilien nach dem Muster mod 8 ({de(teile[0][0])}, {de(teile[1][0])}, {de(teile[2][0])} Muster): "
           "−4.783 ± 660, −4.218 ± 775, −3.891 ± 775")

# Eichung an allen Primzahlen: einfaches Mittel der rohen Summen, Fehler aus der Streuung über die Muster
Cp = Z["prim_C"].astype(np.float64)[:, HAUPT]
pi_wurzel = int(np.searchsorted(KLEIN, math.isqrt(5 * 10 ** 11), side="right"))
assert pi_wurzel == 57084
assert (round(Cp[-1].mean()), round(Cp[-1].std(ddof=1) / math.sqrt(Cp.shape[1])), -(pi_wurzel - 4) / 2) == (-28336, 1029, -28540.0)
ok("F5.4", "Eichung: −28.336 ± 1.029 bei Vorhersage −(π(√x) − 4)/2 = −28.540 mit π(√x) = 57.084")

assert round(g["streuung"][-1], 3) == 0.746 and round(g["streuung"][0], 3) == 0.860
ok("F5.3", "Streuung der Muster um den Mittelwert, geteilt durch die Münzwurf-Varianz: 0,860 (10⁸) bis 0,746 (5·10¹¹)")

# Normierte Kurven von Blatt Z2: alle drei geteilt durch die Vorhersage der roten Reihe
assert round(kl["beta"][-1] / (-g["K"][-1] / 2), 3) == 0.239 and round(g["beta"][-1] / (-g["K"][-1] / 2), 3) == 1.102
ok("F5.5", "Blatt Z2, letzter Punkt: Rot 1,102, Blau +0,239 (beide geteilt durch −K/2 = −3.950)")


# Zuwächse in getrennten Zählabschnitten (Blatt Z6)
def abschnitte(e):
    b = np.diff(np.concatenate([[0.0], e["beta"]]))
    f = np.sqrt(np.diff(np.concatenate([[0.0], e["fehler"] ** 2])))
    v = np.diff(np.concatenate([[0.0], -e["K"] / 2]))
    return b, f, v


b, f, v = abschnitte(g)
assert (b < 0).all() and len(b) == 12
assert round(float((((b - v) / f) ** 2).sum()), 3) == 11.774 and round(float(((b / f) ** 2).sum()), 1) == 386.3
bk, fk, vk = abschnitte(kl)
assert round(float(((bk / fk) ** 2).sum()), 3) == 8.996 and int((bk < 0).sum()) == 9 and (bk[-6:] < 0).all() and bk[-7] > 0
# im Modell ist der Fehler eines Zuwachses dasselbe wie der Fehler der Paare des Abschnitts allein
assert np.allclose(f, np.sqrt(np.diff(np.concatenate([[0.0], g["paare"]])) / float((g["a"][HAUPT] ** 2).sum())))
alle = []
for schluessel in ((2, "gross"), (2, "klein"), (4, "klein"), (4, "gross"), (6, "klein"), (6, "gross")):
    bb, ff, vv = abschnitte(ERG[schluessel])
    alle += ((bb - vv) / ff).tolist()
assert len(alle) == 68 and round(sum(z * z for z in alle), 1) == 42.8
ok("F5.6", "Blatt Z6: 12 von 12 Zuwächsen negativ; Quadratsummen 11,774 (gegen Vorhersage), 386,3 (gegen null), "
           "8,996 (Kontrolle); alle sechs Fälle 42,8 bei 68 Werten")

# Teilt q den Führer, ist χ(q²) = 0 statt +1. Betroffen sind nur Partner-Primzahlen q <= 83.
partner = [q for q in L if q >= 11 and ist_prim(q * q - 2)]
assert partner == [13, 19, 29, 37, 43, 47, 61, 71]
verschiebung = []
for familie in (HAUPT, ZWEITE):
    verschiebung.append(sum(0.5 * float(((MASKE[familie] >> L.index(q)) & 1).mean()) for q in partner))
assert [round(s, 3) for s in verschiebung] == [0.575, 0.840]
ok("F5.7", "Führer-Teiler, einfaches Mittel (F3.4): Die Vorhersage −K/2 verschiebt sich um 0,575 (Hauptfamilie) und "
           "0,840 (zweite Familie)")


# Dasselbe für den gewichteten Messwert F5.1 (Hinweis der dritten Prüfrunde). Direkt aus der Definition F4.3:
# g_S(q²) mit dem Legendre-Symbol (q²/l) = 0 für l = q, sonst +1; ψ(q²) = +1.
def g_auf_quadrat(maske, q):
    g = 1.0
    for j, l in enumerate(L):
        if maske >> j & 1:
            m_ = mu(l, 2)
            g *= (legendre(q * q, l) - m_) / math.sqrt(1 - m_ * m_)
    return g


a_gross = g["a"]
verschiebung_gewichtet, verschiebung_formel = [], []
for familie in (HAUPT, ZWEITE):
    nummern = np.nonzero(familie)[0]
    saa = float((a_gross[nummern] ** 2).sum())
    direkt = sum(0.5 * float(a_gross[i]) * (float(a_gross[i]) - g_auf_quadrat(int(MASKE[i]), q))
                 for i in nummern for q in partner if int(MASKE[i]) >> L.index(q) & 1) / saa
    formel = sum(0.5 / (1 - mu(q, 2)) * float((a_gross[nummern][(MASKE[nummern] >> L.index(q)) & 1 == 1] ** 2).sum()) / saa
                 for q in partner)
    verschiebung_gewichtet.append(direkt)
    verschiebung_formel.append(formel)
assert all(nahe(d, f) for d, f in zip(verschiebung_gewichtet, verschiebung_formel))
assert [round(v, 6) for v in verschiebung_gewichtet] == [0.570275, 0.837477]
for q in partner:                                        # g_S(q²) = −μ_q/(1 − μ_q) · a_S, wenn q in S liegt
    maske = 1 << L.index(q) | 0b1
    assert nahe(g_auf_quadrat(maske, q), -mu(q, 2) / (1 - mu(q, 2)) * gewicht(maske, 2, "gross"))
ok("F5.7", "Führer-Teiler, gewichteter Messwert (F5.1): Verschiebung 0,570275 (Hauptfamilie) und 0,837477 (zweite Familie), "
           "direkt aus F4.3 und über die Formel")

assert 2 ** 12 == 4096
ok("F5.8", "Vorzeichentest: 2⁻¹² = 1/4.096 – gilt nur für unabhängige Vorzeichen mit gleicher Wahrscheinlichkeit")

# Ein einzelnes Muster: Wettlauf mod 4 und seine natürliche Schwankung
mod4 = Z["h2_T_gross"][:, ZEILE[-4, 0]]
assert mod4.tolist()[:1] == [-526] and mod4[-1] == 6476 and mod4[Z["h2_x"].tolist().index(10 ** 11)] == -17222
assert round(math.sqrt(986222306)) == 31404
ok("F3.2", "Muster „Rest mod 4“: −526 (10⁸), −17.222 (10¹¹), +6.476 (5·10¹¹); Schwankung im Modell ±31.404")

# Das einfache Mittel der rohen Summen (erste Auswertung, bevor Entkopplung und Gewichte eingeführt wurden)
roh = Z["h2_T_gross"].astype(np.float64)[:, HAUPT].mean(axis=1)
roh_k = Z["h2_T_klein"].astype(np.float64)[:, HAUPT].mean(axis=1)
assert round(roh[0], 1) == -120.4
EINFACH = dict(gross=roh, klein=roh_k)
assert (round(roh[-1], 1), round(roh_k[-1], 1), round(g["beta"][0], 1)) == (-4328.3, -936.8, -117.0)
ok("F3.4", "Einfaches Mittel der rohen Zeichensummen (erste Auswertung): −120,4 bei 10⁸ und −4.328,3 bei 5·10¹¹ "
           "(Kontrolle −936,8); zum Vergleich entkoppelt und gewichtet: −117,0 und −4.351,9")

# ====================================================================== Ende-zu-Ende-Probe ohne das C-Programm
# Zwillinge bis 10^8 mit einem eigenen Sieb, Zeichensummen von 300 Mustern direkt aus den Legendre-Symbolen
s8 = sieb(10 ** 8 + 2)
p = np.nonzero(s8[:10 ** 8 + 1] & np.roll(s8, -2)[:10 ** 8 + 1])[0]
p = p[p > 100]
assert len(p) == int(Z["h2_paare"][0]) == 440304
tafeln = {l: np.array([legendre(a, l) for a in range(l)], dtype=np.int8) for l in L}
psi_tafel = {psi: np.array([0 if r % 2 == 0 else psi_wert(psi, r) for r in range(8)], dtype=np.int8) for psi in (-4, 8, -8)}
rng = np.random.default_rng(20261117)
probe = sorted(set(rng.choice(N_MUSTER, 300, replace=False).tolist()) | {ZEILE[-4, 0], ZEILE[8, 0], ZEILE[-8, 0]})
for i in probe:
    for seite, n in (("gross", p + 2), ("klein", p)):
        chi = psi_tafel[int(PSI[i])][n % 8].astype(np.int64)
        for j, l in enumerate(L):
            if int(MASKE[i]) >> j & 1:
                chi = chi * tafeln[l][n % l]
        assert int(chi.sum()) == int(Z[f"h2_T_{seite}"][0, i]), (i, seite)
ok("F3.2", f"{len(probe)} Muster × 2 Zeichensummen der Zwillinge bis 10⁸ mit eigenem Sieb nachgezählt: Zahl für Zahl gleich")

with open(os.path.join(DATEN, "formeln_geprueft.txt"), "w", encoding="utf-8") as f:
    f.write("Protokoll von formeln_pruefen.py – jede Zeile ist eine bestandene Prüfung\n")
    for nummer, text in sorted(PROTOKOLL, key=lambda z: z[0]):
        f.write(f"{nummer}\t{text}\n")
print(f"\nAlle {len(PROTOKOLL)} Prüfungen bestanden.")
