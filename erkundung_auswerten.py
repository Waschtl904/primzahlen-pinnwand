#!/usr/bin/env python3
"""Nachlese zu Experiment 1: wertet den Erkundungslauf aus und erzeugt die Blätter E7 bis E9.

Voraussetzung: erkundung_rechnen.py ist gelaufen (ausgabe/erkundung/daten/zaehlung_bis_1e*.npz).
Vier Fragen:
  1  Zeilennachbarn: Wie oft sind n und n + W beide prim?            (Vorhersage: Hardy–Littlewood)
  2  Schwerpunkt: Wohin zieht es die Primzahlen auf dem Rad?          (Vorhersage: Tschebyschow-Schlagseite)
  3  Zwillingswettlauf: Bremst ein „Quadratpartner“ eine Zwillingsspalte?   (eigene Vermutung)
  4  Wiederholung: Wie oft landen zwei Primzahlen nacheinander in derselben 30er-Spalte?
"""
import cmath
import csv
import glob
import math
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

from zahlenformat import deutsche_achsen
from matplotlib.patches import Rectangle

BASIS = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASIS, "ausgabe", "erkundung")
os.makedirs(os.path.join(OUT, "blaetter"), exist_ok=True)

PAPIER, TINTE, GRAU = "#f6f0e1", "#1f1d1a", "#8a8478"
ROT, BLAU, GOLD, GRUEN = "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
HELL, KARTE, RAND = "#e8dcc0", "#fbf7ec", "#b9ad8e"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "text.color": TINTE, "axes.labelcolor": TINTE,
    "xtick.color": TINTE, "ytick.color": TINTE, "axes.edgecolor": TINTE,
    "figure.facecolor": PAPIER, "axes.facecolor": PAPIER, "savefig.facecolor": PAPIER,
})
A4_HOCH, A4_QUER = (8.27, 11.69), (11.69, 8.27)
STATUSFARBE = {"BEWIESEN": GRUEN, "BEOBACHTUNG": BLAU, "VERMUTUNG": ROT, "LABOR": GRAU}

# ---------- Daten laden ----------
datei = max(glob.glob(os.path.join(OUT, "daten", "zaehlung_bis_1e*.npz")),
            key=lambda f: int(f.split("1e")[-1].split(".")[0]))
D = np.load(datei)
X, REST, ZW, SENK, FOLGE = D["x"], D["rest2520"], D["zwilling"], D["senkrecht"], D["folge30"]
SENK_W = [int(w) for w in D["senkrecht_w"]]
X_MAX = int(X[-1])
HOCH = round(math.log10(X_MAX))
ZEHNER = [10 ** k for k in range(4, HOCH + 1)]
STELLE = {int(x): i for i, x in enumerate(X)}
R2520 = np.arange(2520)

wurzel = math.isqrt(X_MAX) + 10
s = np.ones(wurzel + 1, dtype=bool)
s[:2] = False
for i in range(2, int(wurzel ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = False
KLEIN = np.nonzero(s)[0].astype(np.int64)                    # Primzahlen bis √x_max
PI_WURZEL = np.array([np.searchsorted(KLEIN, math.isqrt(int(x)), side="right") for x in X])


def ist_prim(m):
    if m < 2:
        return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % a == 0:
            return m == a
    d, e = m - 1, 0
    while d % 2 == 0:
        d //= 2
        e += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):   # deterministisch weit über 10^11 hinaus
        y = pow(a, d, m)
        if y in (1, m - 1):
            continue
        for _ in range(e - 1):
            y = y * y % m
            if y == m - 1:
                break
        else:
            return False
    return True


def phi(w):
    return sum(1 for a in range(w) if math.gcd(a, w) == 1)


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


def de(n):
    return f"{int(n):,}".replace(",", ".")


def komma(v, stellen=2):
    return f"{v:,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")


def pm(v):
    return ("+" if v > 0 else "−" if v < 0 else "") + de(abs(round(v)))


def hoch10(x):
    return "10" + str(round(math.log10(x))).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


def spalten(w):
    """Primzahlen je Rest mod w an allen Zwischenständen (w teilt 2520)."""
    aus = np.zeros((len(X), w), dtype=np.int64)
    np.add.at(aus, (slice(None), R2520 % w), REST)
    return aus


# ======================================================================
# Frage 0 (Blatt E7): Quadratspalten im 360er-Raster
# ======================================================================
ERL360 = [a for a in range(360) if math.gcd(a, 360) == 1]
QUAD360 = sorted({a * a % 360 for a in ERL360})
UEBRIG360 = [a for a in ERL360 if a not in QUAD360]
S360 = spalten(360)
RENNEN = S360[:, QUAD360].mean(axis=1) - S360[:, UEBRIG360].mean(axis=1)
PI_WURZEL_OHNE235 = np.maximum(PI_WURZEL - 3, 0)
FAUSTREGEL = -0.5 * PI_WURZEL_OHNE235 / len(QUAD360)

# ======================================================================
# Frage 1: Zeilennachbarn
# ======================================================================
ZW_GESAMT = ZW.sum(axis=1)
def hl_faktor(w):
    f, d, m = 1.0, 3, w
    while m % 2 == 0:
        m //= 2
    while d <= m:
        if m % d == 0:
            f *= (d - 1) / (d - 2)
            while m % d == 0:
                m //= d
        d += 2
    return f
NACHBARN = {w: SENK[:, i] for i, w in enumerate(SENK_W)}

# ======================================================================
# Frage 2: Schwerpunkt der Primzahlen auf dem Rad mit W Speichen
# ======================================================================
AB = X >= 10 ** 6            # Mittelung über alle Zwischenstände ab 10^6 (gleichmäßig in log x)


def schwerpunkt(w):
    ok = np.gcd(R2520 % w, w) == 1
    richtung = np.exp(2j * np.pi * (R2520 % w) / w)
    anteil = moebius(w) / phi(w)
    abweichung = (REST[:, ok] * richtung[ok]).sum(axis=1) - REST[:, ok].sum(axis=1) * anteil
    q = KLEIN[np.gcd(KLEIN, w) == 1]
    summe = np.concatenate([[0], np.cumsum(np.exp(2j * np.pi * ((q * q) % w) / w))])
    nq = np.array([np.searchsorted(q, math.isqrt(int(x)), side="right") for x in X])
    vorhersage = -0.5 * summe[nq] + 0.5 * nq * anteil
    grenzwert = (moebius(w) - sum(cmath.exp(2j * math.pi * (b * b % w) / w)
                                  for b in range(w) if math.gcd(b, w) == 1)) / (2 * phi(w))
    with np.errstate(divide="ignore", invalid="ignore"):
        norm, vnorm = abweichung / PI_WURZEL, vorhersage / PI_WURZEL
    return dict(spur=norm, gemessen=complex(norm[AB].mean()), vorhergesagt=complex(vnorm[AB].mean()),
                grenzwert=grenzwert, streuung=float(np.std(norm[AB])))


TEILER = [w for w in range(3, 2521) if 2520 % w == 0]
SP = {w: schwerpunkt(w) for w in TEILER}
GOLDEN = (1 + 5 ** 0.5) / 2

# Gegenprobe: 31 Plus-Minus-Muster (reelle Charaktere mod 840). Erwartung: Σ χ(p) ≈ −π(√x)/2
def legendre(n, p):
    n %= p
    return 0 if n == 0 else (1 if pow(int(n), (p - 1) // 2, p) == 1 else -1)


EINS = np.ones(2520, dtype=np.int64)
CHI = {
    2: [EINS, np.array([0 if n % 2 == 0 else (1 if n % 4 == 1 else -1) for n in R2520]),
        np.array([0 if n % 2 == 0 else (1 if n % 8 in (1, 7) else -1) for n in R2520]),
        np.array([0 if n % 2 == 0 else (1 if n % 8 in (1, 3) else -1) for n in R2520])],
    3: [EINS, np.array([legendre(n, 3) for n in R2520])],
    5: [EINS, np.array([legendre(n, 5) for n in R2520])],
    7: [EINS, np.array([legendre(n, 7) for n in R2520])],
}
MUSTER = []
for a2 in CHI[2]:
    for a3 in CHI[3]:
        for a5 in CHI[5]:
            for a7 in CHI[7]:
                chi = a2 * a3 * a5 * a7
                if chi.min() < 0:                      # das Muster „alles plus“ auslassen
                    with np.errstate(divide="ignore", invalid="ignore"):
                        MUSTER.append(float(((REST * chi).sum(axis=1) / PI_WURZEL)[AB].mean()))
MUSTER = np.array(MUSTER)

# ======================================================================
# Frage 3: Zwillingswettlauf
# ======================================================================
QUADRATPARTNER = [(int(q), int(q) * int(q) - 2) for q in KLEIN if q > 3 and ist_prim(int(q) * int(q) - 2)]
R360 = np.arange(360)


def zwillingstest(x):
    z = ZW[STELLE[x]]
    partner = [m for _, m in QUADRATPARTNER if m <= x]
    aus = {}
    t1, t3 = int(z[R360 % 4 == 1].sum()), int(z[R360 % 4 == 3].sum())
    aus["mod4"] = (t3 - t1, -len(partner) / 2, math.sqrt(t1 + t3))
    t = {a: int(z[R360 % 30 == a].sum()) for a in (11, 17, 29)}
    for a in (17, 29):
        aus[f"mod30_{a}"] = (t[a] - t[11], -sum(1 for m in partner if m % 30 == a) / 2, math.sqrt(t[a] + t[11]))
    klassen = [a for a in range(360) if math.gcd(a, 360) == 1 and math.gcd(a + 2, 360) == 1]
    mit = sorted((q - 2) % 360 for q in QUAD360)
    ohne = [a for a in klassen if a not in mit]
    fehler = float(np.std(z[klassen])) * math.sqrt(1 / len(mit) + 1 / len(ohne))
    aus["mod360"] = (float(z[mit].mean() - z[ohne].mean()), -len(partner) / 2 / len(mit), fehler)
    return aus, len(klassen), mit


ZWT, N_ZWKLASSEN, ZW_MIT = zwillingstest(X_MAX)

# ======================================================================
# Frage 4: Wiederholung derselben 30er-Spalte
# ======================================================================
WIEDERHOLUNG = {x: float(np.trace(FOLGE[STELLE[x]].reshape(30, 30)) / FOLGE[STELLE[x]].sum()) for x in ZEHNER}

# ======================================================================
# Gegenchecks
# ======================================================================
PI_BEKANNT = {10 ** 6: 78498, 10 ** 7: 664579, 10 ** 8: 5761455, 10 ** 9: 50847534, 10 ** 10: 455052511,
              10 ** 11: 4118054813}
ZW_BEKANNT = {10 ** 6: 8169, 10 ** 7: 58980, 10 ** 8: 440312, 10 ** 9: 3424506, 10 ** 10: 27412679,
              10 ** 11: 224376048}
for x in ZEHNER:
    if x in PI_BEKANNT:
        assert int(REST[STELLE[x]].sum()) == PI_BEKANNT[x] and int(ZW_GESAMT[STELLE[x]]) == ZW_BEKANNT[x], x
# die Zwillingszahlen mod 4 müssen die veröffentlichte Tabelle (arXiv:2111.09053, Tabelle 1) treffen
VEROEFFENTLICHT = {10 ** 8: -526, 10 ** 9: -956, 10 ** 10: -505}
for x, soll in VEROEFFENTLICHT.items():
    if x in STELLE:
        z = ZW[STELLE[x]]
        assert int(z[R360 % 4 == 3].sum() - z[R360 % 4 == 1].sum()) == soll, x
# sechs Quadratstrahlen, Abstände abwechselnd 48 und 72, Summe der sechs Richtungen = 0
assert QUAD360 == [1, 49, 121, 169, 241, 289]
assert [b - a for a, b in zip(QUAD360, QUAD360[1:] + [361])] == [48, 72] * 3
assert abs(sum(cmath.exp(2j * math.pi * a / 360) for a in QUAD360)) < 1e-12
assert all(int(p) * int(p) % 360 in QUAD360 for p in KLEIN[3:])
# goldener Schnitt: die zwei Quadratrichtungen des 60er-Rads addieren sich zu einem Pfeil der Länge φ
assert abs(abs(cmath.exp(2j * math.pi / 60) + cmath.exp(2j * math.pi * 49 / 60)) - GOLDEN) < 1e-12
assert abs(abs(cmath.exp(2j * math.pi / 30) + cmath.exp(2j * math.pi * 19 / 30)) - 1 / GOLDEN) < 1e-12
assert abs(SP[60]["grenzwert"] - cmath.rect(GOLDEN / 4, math.radians(150))) < 1e-12
assert abs(SP[360]["grenzwert"]) < 1e-12
# Schwerpunkt-Hauptterm: Summe der Einheitsvektoren über alle erlaubten Reste = μ(W)
for w in TEILER:
    assert abs(sum(cmath.exp(2j * math.pi * a / w) for a in range(w) if math.gcd(a, w) == 1) - moebius(w)) < 1e-9, w
assert len(MUSTER) == 31 and abs(MUSTER.mean() + 0.5) < 0.05 and MUSTER.max() < 0
# Quadratpartner unabhängig per Probedivision nachgeprüft (kleiner Bereich)
assert [q for q, m in QUADRATPARTNER if q < 60] == [q for q in range(5, 60)
        if all(q % d for d in range(2, q)) and all((q * q - 2) % d for d in range(2, q))]

# ======================================================================
# Blätter
# ======================================================================
BLAETTER = []


def kopf(fig, titel, untertitel, status, notiz):
    fig.text(0.05, 0.965, titel, fontsize=20, weight="bold", va="top")
    fig.text(0.05, 0.928, untertitel, fontsize=11, va="top", color=GRAU)
    fig.text(0.95, 0.965, status, fontsize=10, weight="bold", va="top", ha="right", color=PAPIER,
             bbox=dict(boxstyle="round,pad=0.4", fc=STATUSFARBE.get(status.split()[0], GRAU), ec="none"))
    fig.text(0.05, 0.022, notiz, fontsize=8.5, va="bottom")


def kasten(fig, y0, y1, marke, farbe=GRAU):
    fig.patches.append(Rectangle((0.05, y0), 0.9, y1 - y0, transform=fig.transFigure, fc=KARTE, ec=RAND, lw=.8))
    fig.text(0.07, y1 - 0.013, marke, fontsize=8.5, weight="bold", color=PAPIER, va="top",
             bbox=dict(boxstyle="round,pad=0.3", fc=farbe, ec="none"))


# ---------- E7: Sechs Strahlen ----------
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.10, 0.39, 0.80, 0.495], projection="polar")
ax.set_facecolor(PAPIER)
p7 = KLEIN[(KLEIN > 5) & (KLEIN <= 3000)]
for a in QUAD360:
    ax.plot([2 * np.pi * a / 360] * 2, [0, 3080], color=GOLD, lw=1.6, alpha=.55, zorder=1)
ax.scatter(2 * np.pi * (p7 % 360) / 360, p7, s=2.2, color="#a79d86", linewidths=0, zorder=2)
ax.scatter(2 * np.pi * ((p7 * p7) % 360) / 360, p7, s=7, color=ROT, linewidths=0, zorder=3)
ax.set_ylim(0, 3080)
ax.set_yticklabels([])
ax.set_thetagrids(QUAD360, [f"{a}°" for a in QUAD360], fontsize=11, weight="bold", color=ROT)
ax.grid(color="#d9cfb6", lw=.4)
ax.spines["polar"].set_color(RAND)
ax2 = fig.add_axes([0.13, 0.15, 0.80, 0.18])
ax2.axhline(0, color=GRAU, lw=.7)
ax2.plot(X, RENNEN, color=TINTE, lw=1.1, label="gemessen: Quadratspalten minus übrige Spalten")
ax2.plot(X, FAUSTREGEL, color=GOLD, lw=1.6, ls="--", label="Faustregel: −(π(√x) − 3) / 12")
ax2.set_xscale("log")
ax2.set_yscale("symlog", linthresh=20)
ax2.set_xlim(10 ** 4, X_MAX)
ax2.set_ylim(top=15)
ax2.set_xlabel("gezählt bis x", fontsize=9)
ax2.set_ylabel("Primzahlen je Spalte\n(Unterschied)", fontsize=8.5)
ax2.tick_params(labelsize=8)
ax2.legend(frameon=False, fontsize=8, loc="lower left")
ax2.spines[["top", "right"]].set_visible(False)
ende = STELLE[X_MAX]
kopf(fig, "Sechs Strahlen", "Wohin fallen die Quadrate der Primzahlen auf dem Gradkreis?", "BEWIESEN + BEOBACHTUNG",
     "Oben: Grau = jede Primzahl p von 7 bis 3000 beim Winkel p mod 360. Rot = ihr Quadrat beim Winkel p² mod 360.\n"
     "Bewiesen: Für jede Primzahl p > 5 liegt p² auf einem von sechs Strahlen im Abstand 48° oder 72° (nicht für 2, 3, 5).\n"
     f"Unten (Beobachtung bis {hoch10(X_MAX)}): Eine Quadratspalte trägt im Schnitt {komma(-RENNEN[ende], 0)} Primzahlen weniger als eine übrige Spalte.\n"
     f"Die Faustregel „jedes Primzahlquadrat kostet seine Spalte eine halbe Primzahl“ sagt {komma(-FAUSTREGEL[ende], 0)} voraus.")
BLAETTER.append(("E7_sechs_strahlen", fig))

# ---------- E8: Schwerpunkt und goldener Schnitt ----------
fig = plt.figure(figsize=A4_QUER)
kreise = ((30, "30er-Rad: Pfeil der Länge 1/φ"), (60, "60er-Rad: Pfeil der Länge φ"), (360, "360er-Rad: Summe null"))
for nr, (w, titel) in enumerate(kreise):
    ax = fig.add_axes([0.045 + nr * 0.20, 0.515, 0.185, 0.185 * 11.69 / 8.27])
    ax.set_aspect("equal")
    ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=RAND, lw=.8)
    quad = sorted({b * b % w for b in range(w) if math.gcd(b, w) == 1})
    summe = 0
    for a in quad:
        v = cmath.exp(2j * math.pi * a / w)
        summe += v
        ax.annotate("", xy=(v.real, v.imag), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=1.6))
        ax.text(1.17 * v.real, 1.17 * v.imag, f"{a * 360 // w}°", ha="center", va="center", fontsize=7.5, color=GOLD)
    if abs(summe) > 1e-9:
        ax.annotate("", xy=(summe.real, summe.imag), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=ROT, lw=2.4))
    else:
        ax.plot([0], [0], "o", color=ROT, ms=6)
    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-1.45, 1.45)
    ax.set_title(titel, fontsize=9.5, pad=2)
# Spur des Schwerpunkts im 60er-Rad
ax = fig.add_axes([0.07, 0.19, 0.30, 0.285])
spur = SP[60]["spur"][AB]
ax.plot(spur.real, spur.imag, color="#a79d86", lw=.7)
for x in ZEHNER[2:]:
    v = SP[60]["spur"][STELLE[x]]
    ax.plot(v.real, v.imag, "o", color=BLAU, ms=3.5)
    dx, dy, ha = {10 ** 6: (-5, 5, "right"), 10 ** 7: (-6, 1, "right"), 10 ** 8: (7, -9, "left"),
                  10 ** 11: (-6, -7, "right")}.get(x, (5, 4, "left"))
    ax.annotate(hoch10(x), (v.real, v.imag), textcoords="offset points", xytext=(dx, dy), ha=ha, fontsize=7.5,
                color=BLAU, zorder=7, bbox=dict(boxstyle="round,pad=0.12", fc=PAPIER, ec="none", alpha=.85))
ziel = SP[60]["grenzwert"]
ax.plot([0], [0], "+", color=TINTE, ms=11, mew=1.4, label="kein Zug")
ax.plot(ziel.real, ziel.imag, "*", color=GOLD, ms=16, mec=TINTE, mew=.6, zorder=5, label="Vorhersage φ/4 bei 150°")
ax.plot(SP[60]["gemessen"].real, SP[60]["gemessen"].imag, "s", color=ROT, ms=6.5, mec=TINTE, mew=.6, zorder=6,
        label="Mittel der Messung")
ax.set_aspect("equal", adjustable="datalim")
ax.tick_params(labelsize=7.5)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=7.5, loc="upper left", bbox_to_anchor=(-0.08, -0.1), ncol=3,
          handletextpad=.2, columnspacing=1.0)
ax.set_title("60er-Rad: Rest der Pfeilsumme, geteilt durch π(√x)", fontsize=9, loc="left")
# Vorhersage gegen Messung für alle Teiler von 2520
ax = fig.add_axes([0.435, 0.19, 0.2015, 0.285])
gv = np.array([SP[w]["vorhergesagt"] for w in TEILER])
gm = np.array([SP[w]["gemessen"] for w in TEILER])
klein = np.array([w <= 60 for w in TEILER])
grenze = 1.1 * max(np.abs(gv.real).max(), np.abs(gv.imag).max(), np.abs(gm.real).max(), np.abs(gm.imag).max())
ax.plot([-grenze, grenze], [-grenze, grenze], color=GRAU, lw=.8, ls="--")
for teil, farbe, name in ((np.real, BLAU, "waagrecht"), (np.imag, ROT, "senkrecht")):
    ax.scatter(teil(gv)[~klein], teil(gm)[~klein], s=16, facecolors="none", edgecolors=farbe, linewidths=.8)
    ax.scatter(teil(gv)[klein], teil(gm)[klein], s=16, color=farbe, linewidths=0, label=name)
ax.set_xlim(-grenze, grenze)
ax.set_ylim(-grenze, grenze)
ax.set_xlabel("vorhergesagt", fontsize=8.5)
ax.set_ylabel("gemessen", fontsize=8.5)
ax.tick_params(labelsize=7.5)
ax.legend(frameon=False, fontsize=7.5, loc="upper left", handletextpad=.2)
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("Gegencheck: 46 Radgrößen", fontsize=9, loc="left")


def korrelation(maske):
    return float(np.corrcoef(np.concatenate([gv.real[maske], gv.imag[maske]]),
                             np.concatenate([gm.real[maske], gm.imag[maske]]))[0, 1])


korr_klein, korr_gross, korr = korrelation(klein), korrelation(~klein), korrelation(np.ones(len(TEILER), bool))
# Tabelle rechts
axt = fig.add_axes([0.685, 0.13, 0.285, 0.725])
axt.axis("off")
zeilen = []
# Bis zur Korrektur vom 17.11.2026 stand in der Spalte "Vorhersage" der Mittelwert der Rechnung mit den bis 10^11
# tatsächlich vorhandenen Primzahlquadraten (30er-Rad: 0,191 bei 134,7°), ohne dass das Blatt das sagte.
# Jetzt steht dort der Grenzwert, der sich von Hand nachrechnen lässt (30er-Rad: 0,193 bei 136,2°).
assert abs(abs(SP[30]["grenzwert"]) - 0.193484) < 1e-6 and abs(math.degrees(cmath.phase(SP[30]["grenzwert"])) - 136.245) < 1e-3
assert abs(SP[360]["grenzwert"]) < 1e-12 and abs(abs(SP[60]["grenzwert"]) - GOLDEN / 4) < 1e-12
ABSTAND_ENDLICH = max(abs(SP[w]["vorhergesagt"] - SP[w]["grenzwert"]) for w in (5, 30, 60, 210, 360))
for w in (5, 30, 60, 210, 360):
    g, v = SP[w]["gemessen"], SP[w]["grenzwert"]
    zeilen.append([str(w), f"{komma(abs(v))} bei {math.degrees(cmath.phase(v)) % 360:.0f}°" if abs(v) > 1e-9 else "0 (exakt)",
                   f"{komma(abs(g))} bei {math.degrees(cmath.phase(g)) % 360:.0f}°", komma(SP[w]["streuung"])])
tab = axt.table(cellText=zeilen, colLabels=["Rad", "Vorhersage", "Messung", "Streuung"], loc="upper center",
                cellLoc="center", colWidths=[.13, .325, .325, .22])
tab.auto_set_font_size(False)
tab.set_fontsize(8.3)
tab.scale(1, 1.75)
for (r_, c_), z in tab.get_celld().items():
    z.set_edgecolor(RAND)
    z.set_facecolor(HELL if r_ == 0 else PAPIER)
axt.text(0, 0.64,
         "So liest man das Blatt\n\n"
         "Jede Primzahl ist ein Pfeil der Länge 1 in\n"
         "Richtung ihres Restes. Zählt man alle Pfeile\n"
         "zusammen und zieht den gleichmäßigen\n"
         "Anteil ab, bleibt ein kleiner Rest. Er ist\n"
         "durch π(√x) geteilt und über alle Zählstände\n"
         f"von 10⁶ bis {hoch10(X_MAX)} gemittelt ({int(AB.sum())} Stück,\n"
         "gleichmäßig in log x verteilt).\n\n"
         "Vorhersage = Grenzwert der Rechnung. Mit\n"
         "den Primzahlquadraten, die es bis hierher\n"
         f"gibt, weicht sie um höchstens {komma(ABSTAND_ENDLICH, 3)} ab.\n\n"
         "Goldene Zahlen in der Vorhersage:\n"
         "5er-Rad √5/8 = 0,28 · 60er-Rad φ/4 = 0,40\n\n"
         "Gegencheck, ehrlich gelesen:\n"
         f"Räder bis 60 Speichen (gefüllt): Korrelation {komma(korr_klein)}.\n"
         f"Größere Räder (hohl): Korrelation {komma(korr_gross)}.\n"
         "Dort ist die Streuung größer als der Effekt,\n"
         "und der Zählbereich reicht nicht aus.",
         fontsize=8.5, va="top", linespacing=1.5)
kopf(fig, "Der goldene Schnitt im Primzahlrad", "Wohin zieht es den Schwerpunkt der Primzahlen auf dem Rad?",
     "BEOBACHTUNG",
     "Oben: Gold = Richtungen der Quadratspalten, Rot = ihre Summe. Zwei Pfeile im Abstand 72° ergeben einen Pfeil der Länge φ = 1,618…, im Abstand 216° einen der Länge 1/φ.\n"
     "Quadratspalten tragen etwas weniger Primzahlen. Das drückt den Schwerpunkt vom roten Pfeil weg: im 60er-Rad um φ/4 · π(√x) in Richtung 150°.\n"
     "Im 360er-Rad heben sich die sechs Richtungen genau auf: Der vorhergesagte Zug ist im Mittel null. Die Schwankung bleibt und überdeckt hier alles.\n"
     "Einordnung: Folgerung aus der bekannten Tschebyschow-Schlagseite (Rubinstein–Sarnak 1994; dort unter zwei unbewiesenen Annahmen). Kein neuer Satz.")
BLAETTER.append(("E8_schwerpunkt_goldener_schnitt", fig))

# ---------- E9: Laborprotokoll ----------
fig = plt.figure(figsize=A4_HOCH)
i_end = STELLE[X_MAX]
zw_end = int(ZW_GESAMT[i_end])
nb = {w: NACHBARN[w][i_end] / zw_end for w in SENK_W}


def winkel(z):
    return f"{math.degrees(cmath.phase(z)) % 360:.0f}°"


kasten(fig, 0.725, 0.885, "1  ZEILENNACHBARN  ·  passt zur Vermutung", BLAU)
fig.text(0.07, 0.848,
         "Frage: Wie oft stehen im Raster zwei Primzahlen direkt untereinander, also n und n + Spaltenzahl?\n"
         "Vorhersage (Hardy–Littlewood 1923, unbewiesen): Auf lange Sicht haben 30, 60 und 360 dasselbe Verhältnis\n"
         "zu den Zwillingspaaren, nämlich 8/3; bei 210 ist es 16/5. Die Anzahlen selbst sind verschieden.\n"
         f"Ergebnis bis {hoch10(X_MAX)}: Verhältnis zu den {de(zw_end)} Zwillingspaaren = "
         f"{komma(nb[30], 4)} (30), {komma(nb[60], 4)} (60),\n"
         f"{komma(nb[360], 4)} (360) und {komma(nb[210], 4)} (210). Vorhergesagt: {komma(8 / 3, 4)} und {komma(16 / 5, 4)}.\n"
         "Für die Wand: ein zweites „Das bleibt gleich“ – diesmal nur im Grenzwert und nur für das Verhältnis.",
         fontsize=8.9, va="top", linespacing=1.55)
kasten(fig, 0.52, 0.715, "2  SCHWERPUNKT  ·  Folgerung aus Bekanntem, siehe Blatt E8", BLAU)
g60, g5, g360 = SP[60], SP[5], SP[360]
fig.text(0.07, 0.678,
         "Frage: Jede Primzahl ist ein Pfeil in Richtung ihres Restes. Wohin zeigt die Summe aller Pfeile?\n"
         "Bewiesen: Der Hauptanteil ist −1/8 je Primzahl im 30er-Rad und 0 im 60er- und 360er-Rad. Hier unterscheiden\n"
         "sich 30 und 60 also doch, obwohl sie dieselben Kandidaten haben.\n"
         f"Beobachtung: Der Rest zieht im 60er-Rad im Mittel um {komma(abs(g60['gemessen']))} · π(√x) in Richtung {winkel(g60['gemessen'])}; "
         "vorhergesagt ist\n"
         f"φ/4 = {komma(GOLDEN / 4)} bei 150°. Im 5er-Rad: gemessen {komma(abs(g5['gemessen']))} bei {winkel(g5['gemessen'])}, "
         f"vorhergesagt √5/8 = {komma(5 ** 0.5 / 8)} bei 180°.\n"
         f"Gegenprobe: 31 Plus-Minus-Muster der Spalten (reelle Charaktere mod 840). Bei jedem liegt Minus vorn, im\n"
         f"Mittel um {komma(-MUSTER.mean())} · π(√x); erwartet ist 0,50. Spanne der 31 Muster: {komma(-MUSTER.max())} bis {komma(-MUSTER.min())}.\n"
         f"Offen: Im 360er-Rad ist „kein Zug“ vorhergesagt; gemessen sind {komma(abs(g360['gemessen']))} bei Streuung {komma(g360['streuung'])}.",
         fontsize=8.9, va="top", linespacing=1.55)
kasten(fig, 0.335, 0.51, "3  ZWILLINGSWETTLAUF  ·  eigene Vermutung, hier nicht entscheidbar (weiter: Blätter Z1 bis Z6)", ROT)
m4, m17, m29, m360 = ZWT["mod4"], ZWT["mod30_17"], ZWT["mod30_29"], ZWT["mod360"]
fig.text(0.07, 0.473,
         "Vermutung: Ein Zwillingspaar (p, p+2) hat einen „Quadratpartner“, wenn p+2 das Quadrat einer Primzahl sein\n"
         "könnte. Solche Spalten sollten etwas weniger Zwillinge tragen – je Fast-Zwilling (p, q²) ein halbes Paar.\n"
         f"Test bis {hoch10(X_MAX)} (Unterschied gemessen / vorhergesagt / natürliche Schwankung):\n"
         f"   Rest 3 gegen Rest 1 mod 4:   {pm(m4[0])} / {pm(m4[1])} / ±{de(m4[2])}\n"
         f"   Spalte 17 gegen 11 mod 30:   {pm(m17[0])} / {pm(m17[1])} / ±{de(m17[2])}     Spalte 29 gegen 11:   {pm(m29[0])} / {pm(m29[1])} / ±{de(m29[2])}\n"
         f"   6 Partnerspalten gegen die übrigen {N_ZWKLASSEN - 6} mod 360:   {pm(m360[0])} / {pm(m360[1])} / ±{de(m360[2])}\n"
         "Ergebnis: Der vorhergesagte Effekt ist viel kleiner als die Schwankung. Die Daten können ihn weder zeigen\n"
         "noch ausschließen. Die Zahlen mod 4 stimmen bis 10¹⁰ mit einer veröffentlichten Tabelle überein (Quelle c).",
         fontsize=8.9, va="top", linespacing=1.55)
kasten(fig, 0.225, 0.325, "4  WIEDERHOLUNG  ·  bekannt seit 2016", GRAU)
fig.text(0.07, 0.288,
         "Frage: Wie oft landen zwei aufeinanderfolgende Primzahlen in derselben Spalte des 30er-Rasters?\n"
         "Naive Erwartung bei 8 Spalten: 12,5 %. Gemessen: "
         + ", ".join(f"{komma(100 * WIEDERHOLUNG[x], 1)} % bis {hoch10(x)}" for x in ZEHNER[-5::2]) + ".\n"
         "Einordnung: Primzahlen meiden die Wiederholung, und der Wert steigt nur sehr langsam (Quelle d).",
         fontsize=8.9, va="top", linespacing=1.55)
kasten(fig, 0.085, 0.215, "QUELLEN", GRAU)
fig.text(0.07, 0.180,
         "a) Hardy–Littlewood-Vermutung, Darstellung in Quelle d, Abschnitt 2\n"
         "b) Rubinstein, Sarnak: Chebyshev's bias (1994) – collaborate.princeton.edu/en/publications/chebyshevs-bias/\n"
         "c) Zwillingsprimzahlen und Schlagseiten – arxiv.org/abs/2111.09053\n"
         "d) Lemke Oliver, Soundararajan: Unexpected biases … consecutive primes (2016) – arxiv.org/abs/1603.03720\n"
         "e) Granville, Martin: Prime Number Races – wstein.org/edu/2007/simuw07/misc/granville-prime_race.pdf",
         fontsize=8.1, va="top", linespacing=1.6)
kopf(fig, "Laborprotokoll", f"Vier Erkundungen im Raster · gezählt bis {hoch10(X_MAX)}", "LABOR",
     "Status ehrlich lesen: Nichts auf diesem Blatt ist ein neuer Satz.\n"
     "1 und 4 bestätigen Bekanntes, 2 ist eine Folgerung aus Bekanntem, 3 bleibt offen.")
BLAETTER.append(("E9_laborprotokoll", fig))

with PdfPages(os.path.join(OUT, "Experiment-1_Nachlese.pdf")) as pdf:
    for name, f in BLAETTER:
        deutsche_achsen(f)
        f.savefig(os.path.join(OUT, "blaetter", f"{name}.png"), dpi=200)
        pdf.savefig(f)
        plt.close(f)

# ---------- Tabellen ----------
def schreibe_csv(name, kopfzeile, zeilen):
    with open(os.path.join(OUT, "daten", name), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, delimiter=";")
        wr.writerow(kopfzeile)
        wr.writerows(zeilen)


schreibe_csv("zeilennachbarn.csv", ["x", "Zwillingspaare"] + [f"Paare_n_n+{w}" for w in SENK_W] +
             [f"Verhaeltnis_{w}" for w in SENK_W],
             [[x, int(ZW_GESAMT[STELLE[x]])] + [int(NACHBARN[w][STELLE[x]]) for w in SENK_W] +
              [round(NACHBARN[w][STELLE[x]] / ZW_GESAMT[STELLE[x]], 5) for w in SENK_W] for x in ZEHNER])
schreibe_csv("schwerpunkt.csv", ["Rad", "Vorhersage_Betrag", "Vorhersage_Winkel", "Messung_Betrag", "Messung_Winkel",
                                 "Streuung", "Grenzwert_Betrag"],
             [[w, round(abs(SP[w]["vorhergesagt"]), 4), round(math.degrees(cmath.phase(SP[w]["vorhergesagt"])) % 360, 1),
               round(abs(SP[w]["gemessen"]), 4), round(math.degrees(cmath.phase(SP[w]["gemessen"])) % 360, 1),
               round(SP[w]["streuung"], 4), round(abs(SP[w]["grenzwert"]), 4)] for w in TEILER])
schreibe_csv("quadratspalten_rennen.csv", ["x", "Unterschied_gemessen", "Faustregel"],
             [[int(x), round(float(a), 2), round(float(b), 2)] for x, a, b in zip(X, RENNEN, FAUSTREGEL)])

print(f"OK – {len(BLAETTER)} Blätter aus {os.path.basename(datei)}, Gegenchecks bestanden.")
print("Zeilennachbarn / Zwillinge:", {w: round(float(nb[w]), 5) for w in SENK_W})
for w in (30, 60, 360, 210):
    print(w, "gemessen", np.round(SP[w]["gemessen"], 3), "vorhergesagt", np.round(SP[w]["vorhergesagt"], 3),
          "Streuung", round(SP[w]["streuung"], 3))
print("Korrelation klein/groß/alle:", round(korr_klein, 3), round(korr_gross, 3), round(korr, 3), "| Quadratpartner:", len(QUADRATPARTNER))
print("Zwillingstest:", {k: tuple(round(v, 1) for v in val) for k, val in ZWT.items()}, "| Wiederholung:", WIEDERHOLUNG)
print("31 Muster: Mittel", round(float(MUSTER.mean()), 3), "Spanne", round(float(MUSTER.min()), 2), round(float(MUSTER.max()), 2))
print("Quadratspalten-Rennen am Ende:", round(float(RENNEN[ende]), 1), "Faustregel", round(float(FAUSTREGEL[ende]), 1))
