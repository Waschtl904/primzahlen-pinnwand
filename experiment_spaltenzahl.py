#!/usr/bin/env python3
"""Experiment 1 der Primzahlen-Pinnwand: 30, 60 oder 360 Spalten?

Dieselben Zahlen werden in Rastern mit 30, 60 und 360 Spalten angeordnet.
Frage: Was ändert sich nur im Bild, was an der Mathematik?

Erzeugt 6 A4-Blätter (PNG + Sammel-PDF) und 3 CSV-Tabellen in
ausgabe/experiment_spaltenzahl/. Das Raster mit 210 Spalten wird nicht
gezeichnet; 210 erscheint nur als Kontrollzeile in der Auflösung.
Am Ende laufen Gegenchecks; schlägt einer fehl, bricht das Skript ab.
"""
import csv
import math
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

from zahlenformat import deutsche_achsen
from matplotlib.colors import ListedColormap, to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ausgabe", "experiment_spaltenzahl")
os.makedirs(os.path.join(OUT, "blaetter"), exist_ok=True)
os.makedirs(os.path.join(OUT, "daten"), exist_ok=True)

# ---------- Stil wie im Grundstock ----------
PAPIER, TINTE, GRAU = "#f6f0e1", "#1f1d1a", "#8a8478"
ROT, BLAU, GOLD, GRUEN = "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
HELL, KARTE, RAND = "#e8dcc0", "#fbf7ec", "#b9ad8e"
SPUR = {7: "#6a3d9a", 11: GRUEN, 13: GOLD, 17: "#1b7f86", 19: "#c0561f", 23: "#4a5568"}
plt.rcParams.update({
    "font.family": "DejaVu Serif", "text.color": TINTE, "axes.labelcolor": TINTE,
    "xtick.color": TINTE, "ytick.color": TINTE, "axes.edgecolor": TINTE,
    "figure.facecolor": PAPIER, "axes.facecolor": PAPIER, "savefig.facecolor": PAPIER,
})
A4_HOCH, A4_QUER = (8.27, 11.69), (11.69, 8.27)

# ---------- Rechnen ----------
N_MAX = 1_000_000
RASTER = (30, 60, 360)   # gezeichnet
KONTROLLE = 210          # nur als Vergleichszeile
SPUR_P = (7, 11, 13, 17, 19)


def sieb(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s


IST_PRIM = sieb(N_MAX)
PRIMZAHLEN = np.nonzero(IST_PRIM)[0]
ZAHLEN = np.arange(N_MAX + 1)

# kleinster Primfaktor: große Primzahlen zuerst eintragen, kleine überschreiben zuletzt
KPF = ZAHLEN.copy()
for p in PRIMZAHLEN[PRIMZAHLEN <= int(N_MAX ** 0.5)][::-1]:
    KPF[p * p::p] = p


def primfaktoren(w):
    return [int(p) for p in PRIMZAHLEN[:50] if w % p == 0]


def zerlegung(w):
    hoch = {2: "²", 3: "³"}
    teile = []
    for p in primfaktoren(w):
        e = 0
        while w % p ** (e + 1) == 0:
            e += 1
        teile.append(f"{p}{hoch.get(e, '')}")
    return "·".join(teile)


def erlaubte_reste(w):
    return [r for r in range(w) if math.gcd(r, w) == 1]


def spurversatz(w, p):
    """Ist n ein Vielfaches von p, dann auch die Zahl eine Zeile tiefer und d Spalten weiter."""
    d = (-w) % p
    return d if d <= p // 2 else d - p


def de(n):
    return f"{n:,}".replace(",", ".")


def komma(x, stellen=2):
    return f"{x:,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")


def vz(d):
    return "0" if d == 0 else (f"+{d}" if d > 0 else f"−{-d}")


AUSWERTUNG = {}
for w in RASTER + (KONTROLLE,):
    erl = erlaubte_reste(w)
    kandidat = np.gcd(ZAHLEN, w) == 1
    kandidat[0] = False
    je_spalte = np.bincount(PRIMZAHLEN % w, minlength=w)
    AUSWERTUNG[w] = dict(
        erlaubt=erl, phi=len(erl), anteil=len(erl) / w, kandidat=kandidat,
        kandidaten=int(kandidat[1:].sum()), prim=int((kandidat & IST_PRIM).sum()),
        je_spalte=je_spalte, versatz={p: spurversatz(w, p) for p in SPUR_P},
    )
    a = AUSWERTUNG[w]
    a["quote"] = a["prim"] / a["kandidaten"]
    a["min"], a["max"] = int(je_spalte[erl].min()), int(je_spalte[erl].max())

BLAETTER = []
STATUSFARBE = {"BEWIESEN": GRUEN, "BEOBACHTUNG": BLAU, "VERMUTUNG": ROT}


def kopf(fig, titel, untertitel, status, notiz):
    fig.text(0.05, 0.965, titel, fontsize=20, weight="bold", va="top")
    fig.text(0.05, 0.928, untertitel, fontsize=11, va="top", color=GRAU)
    fig.text(0.95, 0.965, status, fontsize=10, weight="bold", va="top", ha="right", color=PAPIER,
             bbox=dict(boxstyle="round,pad=0.4", fc=STATUSFARBE.get(status.split()[0], GRAU), ec="none"))
    fig.text(0.05, 0.022, notiz, fontsize=8.5, va="bottom")


def kasten(fig, y0, y1, marke, farbe=GRAU):
    fig.patches.append(Rectangle((0.05, y0), 0.9, y1 - y0, transform=fig.transFigure,
                                 fc=KARTE, ec=RAND, lw=.8))
    fig.text(0.07, y1 - 0.014, marke, fontsize=8.5, weight="bold", color=PAPIER, va="top",
             bbox=dict(boxstyle="round,pad=0.3", fc=farbe, ec="none"))


def schreiblinie(fig, x0, x1, y):
    fig.add_artist(Line2D([x0, x1], [y, y], color=GRAU, lw=.8))


def ankreuzfeld(fig, x, y, text):
    hoehe = 0.013
    fig.patches.append(Rectangle((x, y), hoehe * fig.get_figheight() / fig.get_figwidth(), hoehe,
                                 transform=fig.transFigure, fc="none", ec=TINTE, lw=.9))
    fig.text(x + 0.028, y + hoehe / 2, text, fontsize=10, va="center")


# ======================================================================
# E1 Versuchskarte – erst vermuten, dann nachsehen
# ======================================================================
fig = plt.figure(figsize=A4_HOCH)
kasten(fig, 0.795, 0.885, "FRAGE", BLAU)
fig.text(0.07, 0.848, "Dieselben Zahlen stehen einmal in 30, einmal in 60 und einmal in 360 Spalten.\n"
         "Was ändert sich nur im Bild – und was ändert sich an der Mathematik?",
         fontsize=11, va="top", linespacing=1.6)

kasten(fig, 0.655, 0.78, "DIE DREI RASTER")
teiler = {w: sum(1 for d in range(1, w + 1) if w % d == 0) for w in RASTER}
zusatz = {30: "", 60: "", 360: " · so viele Grad hat der Vollkreis"}
for i, w in enumerate(RASTER):
    fig.text(0.09, 0.738 - i * 0.026, f"{w} = {zerlegung(w)}", fontsize=12, va="top", weight="bold")
    fig.text(0.30, 0.738 - i * 0.026, f"{teiler[w]} Teiler{zusatz[w]}", fontsize=10.5, va="top", color=GRAU)

kasten(fig, 0.265, 0.64, "MEINE VERMUTUNG", ROT)
y = 0.598
fig.text(0.07, y, "1  In wie vielen Spalten können Primzahlen größer als 5 stehen?", fontsize=10.5, va="top")
for i, (w, vor) in enumerate(((30, "8"), (60, ""), (360, ""))):
    x = 0.10 + i * 0.27
    fig.text(x, y - 0.045, f"{w} Spalten:", fontsize=10, va="bottom")
    if vor:
        fig.text(x + 0.125, y - 0.045, vor, fontsize=12, va="bottom", weight="bold", color=ROT)
    schreiblinie(fig, x + 0.115, x + 0.20, y - 0.047)
y = 0.522
fig.text(0.07, y, "2  Welches Raster sortiert den größten Anteil aller Zahlen aus?", fontsize=10.5, va="top")
for i, t in enumerate(("30", "60", "360", "alle gleich")):
    ankreuzfeld(fig, 0.10 + i * 0.17, y - 0.047, t)
y = 0.446
fig.text(0.07, y, "3  Die Vielfachen von 7 bilden schräge Spuren. Laufen sie in allen drei Rastern\n"
         "    in dieselbe Richtung?", fontsize=10.5, va="top", linespacing=1.5)
ankreuzfeld(fig, 0.10, y - 0.068, "ja")
ankreuzfeld(fig, 0.21, y - 0.068, "nein, weil")
schreiblinie(fig, 0.37, 0.92, y - 0.068)
y = 0.348
fig.text(0.07, y, "4  Blatt E4 färbt drei Spuren ein (7, 13, 19). Eine läuft genau diagonal: ein Kästchen pro Zeile.\n"
         "    Welche der drei Primzahlen gehört dazu – und warum gerade sie?", fontsize=10.5, va="top", linespacing=1.5)
schreiblinie(fig, 0.10, 0.92, y - 0.063)

kasten(fig, 0.105, 0.25, "TEST")
fig.text(0.07, 0.213,
         "a)  Blatt E2 und E3: helle Spalten zählen und die Farbrahmen vergleichen.\n"
         "b)  Blatt E4: einer Farbe Zeile für Zeile folgen. Um wie viele Kästchen rückt sie weiter?\n"
         "c)  Blatt E5: Auf wie vielen Strahlen des Gradkreises liegen Primzahlen?\n"
         "d)  Ergebnis oben eintragen – erst danach Blatt E6 aufdecken.",
         fontsize=9.6, va="top", linespacing=1.75)
kopf(fig, "Experiment 1: 30, 60 oder 360?", "Versuchskarte · erst vermuten, dann nachsehen", "VERMUTUNG",
     "Regel für die Wand: Eine Vermutung darf falsch sein. Sie muss nur vor dem Test dastehen.\n"
     "Das Raster mit 210 Spalten wird nicht gezeichnet; 210 taucht nur als Kontrollzeile auf Blatt E6 auf.")
BLAETTER.append(("E1_versuchskarte", fig))


# ======================================================================
# E2 / E3 Zahlenraster mit 30 und 60 Spalten, jeweils 1 bis 720
# ======================================================================
def zahlenraster(ax, w, bis, schrift):
    zeilen = bis // w
    ax.set_xlim(0, w)
    ax.set_ylim(zeilen, -1.0 if w == 30 else -1.9)
    ax.axis("off")
    for c in range(w):
        rest = (c + 1) % w
        ok = math.gcd(rest, w) == 1
        if ok:
            ax.add_patch(Rectangle((c, 0), 1, zeilen, fc=HELL, ec="none", zorder=0))
        ax.text(c + .5, -0.45, str(rest), ha="center", va="center", fontsize=schrift,
                color=BLAU if ok else GRAU, weight="bold" if ok else "normal")
    for n in range(1, bis + 1):
        z, c = divmod(n - 1, w)
        ax.add_patch(Rectangle((c, z), 1, 1, fc="none", ec="#cbbf9f", lw=.35, zorder=1))
        farbe, fett = GRAU, "normal"
        if n in primfaktoren(w):
            ax.add_patch(Rectangle((c + .06, z + .06), .88, .88, fc=BLAU, ec="none", zorder=2))
            farbe, fett = PAPIER, "bold"
        elif IST_PRIM[n]:
            ax.add_patch(Rectangle((c + .06, z + .06), .88, .88, fc=ROT, ec="none", zorder=2))
            farbe, fett = PAPIER, "bold"
        elif n > 1 and math.gcd(n, w) == 1:
            ax.add_patch(Rectangle((c + .09, z + .09), .82, .82, fc="none", ec=SPUR[int(KPF[n])],
                                   lw=1.7, zorder=2))
            farbe = TINTE
        ax.text(c + .5, z + .5, str(n), ha="center", va="center", fontsize=schrift,
                color=farbe, weight=fett, zorder=3)
    if w > 30:
        for b in range(w // 30):
            ax.text(b * 30 + 15, -1.35, f"Block {b + 1}: Reste {b * 30 + 1} bis {(b + 1) * 30 % w or w}",
                    ha="center", va="center", fontsize=8.5, color=GRAU)
            if b:
                ax.plot([b * 30, b * 30], [-1.7, zeilen], color=TINTE, lw=1.1, ls=(0, (4, 3)), zorder=4)


def spurlegende(fig, y, x0=0.05, schritt=0.07):
    fig.text(x0, y, "Rahmenfarbe = kleinster Teiler:", fontsize=8.5, color=GRAU)
    for i, (p, farbe) in enumerate(SPUR.items()):
        fig.text(x0 + 0.30 + i * schritt, y, f"■ {p}", color=farbe, fontsize=9.5, weight="bold")


fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.04, 0.15, 0.92, 0.735])
zahlenraster(ax, 30, 720, 6.0)
spurlegende(fig, 0.118, schritt=0.09)
kopf(fig, "Raster mit 30 Spalten", "Zahlen 1 bis 720 · 30 = 2·3·5 · Spaltenkopf = Rest bei Division durch 30",
     "BEOBACHTUNG",
     "Rot = Primzahl, Blau = 2, 3, 5. Farbrahmen = zusammengesetzte Zahl in einer hellen Spalte.\n"
     "Zähle: Wie viele Spalten sind hell? Folge einer Rahmenfarbe von Zeile zu Zeile: Um wie viele Spalten rückt sie?\n"
     "Vergleiche danach mit Blatt E3 – dort stehen genau dieselben 720 Zahlen.")
BLAETTER.append(("E2_raster_30", fig))

fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.025, 0.19, 0.95, 0.69])
zahlenraster(ax, 60, 720, 4.7)
spurlegende(fig, 0.148, x0=0.05, schritt=0.07)
kopf(fig, "Raster mit 60 Spalten", "Zahlen 1 bis 720 · 60 = 2²·3·5 · Spaltenkopf = Rest bei Division durch 60",
     "BEOBACHTUNG",
     "Dieselben 720 Zahlen wie auf Blatt E2, nur doppelt so breit. Zähle die hellen Spalten in Block 1 und in Block 2.\n"
     "Liegt eine Zahl hier in einer hellen Spalte, dort aber nicht – oder umgekehrt? Suche ein Gegenbeispiel.\n"
     "Zum Drucken: Dieses Blatt ist klein beschriftet; in A3 lässt es sich deutlich besser lesen.")
BLAETTER.append(("E3_raster_60", fig))

# ======================================================================
# E4 Raster mit 360 Spalten: 1 bis 36 000, ein Kästchen pro Zahl
# ======================================================================
ZEILEN_360 = 100
BIS_360 = 360 * ZEILEN_360
n360 = np.arange(1, BIS_360 + 1).reshape(ZEILEN_360, 360)
klasse = np.zeros_like(n360)                       # 0 = durch 2, 3 oder 5 teilbar
klasse[np.gcd(n360, 360) == 1] = 1                 # 1 = Kandidat, kleinster Teiler ≥ 23
klasse[IST_PRIM[n360]] = 2                         # 2 = Primzahl
for nr, p in enumerate(SPUR_P):
    klasse[(np.gcd(n360, 360) == 1) & (KPF[n360] == p) & ~IST_PRIM[n360]] = 3 + nr
klasse[np.isin(n360, (2, 3, 5))] = 8
# unteres Feld: Spuren von 7, 13 und 19 – kräftig, wo p der kleinste Teiler ist, blass für alle übrigen Vielfachen
SPUR_360 = (7, 13, 19)


def blass(farbe, anteil=.30):
    return tuple(anteil * np.array(to_rgb(farbe)) + (1 - anteil) * np.array(to_rgb(PAPIER)))


spuren = np.zeros_like(n360)
spuren[klasse == 1] = 1                                # übrige zusammengesetzte Kandidaten
for nr, p in reversed(list(enumerate(SPUR_360))):      # kleinere Primzahl überschreibt größere
    spuren[n360 % p == 0] = 3 + 2 * nr
for nr, p in enumerate(SPUR_360):
    spuren[klasse == 3 + SPUR_P.index(p)] = 4 + 2 * nr
spuren[np.isin(klasse, [3 + SPUR_P.index(p) for p in SPUR_P if p not in SPUR_360])] = 1
spuren[IST_PRIM[n360]] = 2
farben_unten = [PAPIER, "#cfc5aa", "#ebe3cd"]
for p in SPUR_360:
    farben_unten += [blass(SPUR[p]), SPUR[p]]

fig = plt.figure(figsize=A4_QUER)
felder = (
    ([0.07, 0.555, 0.90, 0.30], "Oben: Wo stehen die Primzahlen?", klasse,
     [PAPIER, "#e4dac2", TINTE] + ["#e4dac2"] * 5 + [BLAU]),
    ([0.07, 0.205, 0.90, 0.30], "Unten: Wer streicht? Die Spuren der Vielfachen von 7, 13 und 19", spuren,
     farben_unten),
)
for nr, (lage, titel, daten, farben) in enumerate(felder):
    ax = fig.add_axes(lage)
    ax.imshow(daten, cmap=ListedColormap(farben), vmin=0, vmax=len(farben) - 1, interpolation="nearest",
              aspect="auto")
    for k in range(1, 12):
        ax.axvline(k * 30 - .5, color=RAND, lw=.5)
    ax.set_xticks([k * 30 - .5 for k in range(13)])
    ax.set_xticklabels([str(k * 30) for k in range(13)] if nr else [], fontsize=8)
    ax.set_yticks([0, 50, 99])
    ax.set_yticklabels([de(z * 360 + 1) for z in (0, 50, 99)], fontsize=7.5)
    ax.tick_params(length=3)
    for sp in ax.spines.values():
        sp.set_color(RAND)
    fig.text(lage[0], lage[1] + lage[3] + 0.008, titel, fontsize=9.5, weight="bold")
ax.set_xlabel("Rest bei Division durch 360 · Strich = Grenze zwischen zwei 30er-Blöcken · links: erste Zahl der Zeile",
              fontsize=8.5)
legende = [("■ Primzahl", TINTE, 0.07)] + \
          [(f"■ kleinster Teiler {p}", SPUR[p], 0.20 + i * 0.17) for i, p in enumerate(SPUR_360)] + \
          [("blass = übrige Vielfache derselben Zahl", GRAU, 0.71)]
for t, f, x in legende:
    fig.text(x, 0.118, t, color=f, fontsize=8.5, weight="bold")
kopf(fig, "Raster mit 360 Spalten", "Zahlen 1 bis 36.000 · 360 = 2³·3²·5 · jedes Kästchen ist eine Zahl, 100 Zeilen",
     "BEOBACHTUNG",
     "Oben: Leere Spalten enthalten nur Zahlen, die durch 2, 3 oder 5 teilbar sind. Ist das Spaltenmuster in allen 12 Blöcken gleich?\n"
     "Unten: Jede Farbe bildet ein eigenes Gitter aus schrägen Linien. Folge einer Farbe von Zeile zu Zeile.\n"
     "Eine der drei Farben läuft genau diagonal, ein Kästchen pro Zeile – welche?")
BLAETTER.append(("E4_raster_360", fig))

# ======================================================================
# E5 Gradkreis: das 360er-Raster aufgerollt
# ======================================================================
INNEN = 18
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.07, 0.125, 0.86, 0.74], projection="polar")
ax.set_facecolor(PAPIER)
flach = n360.ravel()
ring = INNEN + (flach - 1) // 360
winkel = 2 * np.pi * (flach % 360) / 360
ist_p = IST_PRIM[flach]
ax.scatter(winkel[ist_p], ring[ist_p], s=1.5, color=TINTE, linewidths=0)
alle19 = flach % 19 == 0
ax.scatter(winkel[alle19], ring[alle19], s=1.6, color=SPUR[19], alpha=.38, linewidths=0)
spur19 = (klasse.ravel() == 3 + SPUR_P.index(19))
ax.scatter(winkel[spur19], ring[spur19], s=6, color=SPUR[19], linewidths=0)
erl360 = np.array(AUSWERTUNG[360]["erlaubt"])
ax.scatter(2 * np.pi * erl360 / 360, np.full(len(erl360), INNEN - 4), s=5, color=BLAU, linewidths=0)
ax.set_ylim(0, INNEN + ZEILEN_360 + 1)
ax.set_yticklabels([])
ax.set_thetagrids(range(0, 360, 30), [f"{g}°" for g in range(0, 360, 30)], fontsize=9)
ax.grid(color="#d9cfb6", lw=.5)
ax.spines["polar"].set_color(RAND)
kopf(fig, "Der Gradkreis", "Das 360er-Raster aufgerollt · Winkel = Rest bei Division durch 360, jede Zeile ein Ring",
     "BEOBACHTUNG",
     "Schwarz = Primzahl (1 bis 36.000, innen die kleinen). Blauer Innenring = Winkel, die Primzahlen > 5 offenstehen.\n"
     "Orange = Vielfache von 19 (blass: alle, kräftig: die Kandidaten). Aus den Diagonalen von Blatt E4 werden Spiralarme.\n"
     "Zähle die blauen Punkte zwischen 0° und 30°. Wie viele sind es auf dem ganzen Kreis?")
BLAETTER.append(("E5_gradkreis_360", fig))


# ======================================================================
# E6 Auflösung
# ======================================================================
def tabelle(ax, kopfzeile, zeilen, breiten, schrift=8.6, hoehe=1.75):
    ax.axis("off")
    t = ax.table(cellText=zeilen, colLabels=kopfzeile, loc="upper center", cellLoc="center", colWidths=breiten)
    t.auto_set_font_size(False)
    t.set_fontsize(schrift)
    t.scale(1, hoehe)
    for (r, c), zelle in t.get_celld().items():
        zelle.set_edgecolor(RAND)
        zelle.set_facecolor(HELL if r == 0 else (PAPIER if r <= len(RASTER) else "#efe9da"))
        if r > len(RASTER):
            zelle.get_text().set_color(GRAU)
    return t


fig = plt.figure(figsize=A4_HOCH)
A = AUSWERTUNG
fig.text(0.05, 0.885, "Das bleibt gleich", fontsize=13, weight="bold", va="top")
fig.text(0.05, 0.862, "Kandidat = Zahl ohne gemeinsamen Teiler mit der Spaltenzahl. Gezählt bis 1.000.000.",
         fontsize=9, va="top", color=GRAU)
zeilen_a = [[("" if w in RASTER else "Kontrolle: ") + str(w), zerlegung(w),
             f"{A[w]['phi']} von {w}", komma(100 * A[w]["anteil"]) + " %", de(A[w]["kandidaten"]),
             de(A[w]["prim"]), komma(100 * A[w]["quote"]) + " %"] for w in RASTER + (KONTROLLE,)]
tabelle(fig.add_axes([0.05, 0.69, 0.9, 0.155]),
        ["Spalten", "Zerlegung", "helle Spalten", "Anteil", "Kandidaten", "davon prim", "Trefferquote"],
        zeilen_a, [.17, .13, .15, .12, .15, .14, .14])

fig.text(0.05, 0.672, "Das ändert sich", fontsize=13, weight="bold", va="top")
fig.text(0.05, 0.649, "Spurversatz: Steht ein Vielfaches von p in einem Kästchen, dann steht eine Zeile tiefer und so viele "
         "Spalten weiter\n(+ nach rechts, − nach links) wieder eines.", fontsize=9, va="top", color=GRAU, linespacing=1.45)
zeilen_b = [[("" if w in RASTER else "Kontrolle: ") + str(w), komma(A[w]["prim"] / A[w]["phi"], 1),
             f"{de(A[w]['min'])} bis {de(A[w]['max'])}"] + [vz(A[w]["versatz"][p]) for p in SPUR_P]
            for w in RASTER + (KONTROLLE,)]
tabelle(fig.add_axes([0.05, 0.455, 0.9, 0.155]),
        ["Spalten", "Primzahlen je\nheller Spalte", "kleinste bis\ngrößte Spalte"] + [f"Spur {p}" for p in SPUR_P],
        zeilen_b, [.17, .17, .21] + [.09] * 5, hoehe=1.75)

kasten(fig, 0.225, 0.425, "ANTWORTEN", GRUEN)
v = A[360]["versatz"]
fig.text(0.07, 0.388,
         f"1  30 Spalten: {A[30]['phi']} · 60 Spalten: {A[60]['phi']} · 360 Spalten: {A[360]['phi']} helle Spalten.\n"
         f"2  Alle gleich. Jedes der drei Raster sortiert 11 von 15 Zahlen aus und behält 4 von 15 ({komma(100 * A[30]['anteil'])} %).\n"
         f"3  Nein. Die Spur der 7 rückt pro Zeile um {vz(A[30]['versatz'][7])} (30 Spalten), {vz(A[60]['versatz'][7])} (60) "
         f"oder {vz(A[360]['versatz'][7])} (360).\n"
         "     Gestrichen werden trotzdem überall dieselben Zahlen.\n"
         f"4  Die 19. Eine Zeile tiefer und ein Kästchen weiter heißt + 361, und 361 = 19·19.",
         fontsize=9.7, va="top", linespacing=1.7)
fig.text(0.07, 0.278, "     Auch die 359 läuft im 360er-Raster diagonal, aber rückwärts (359 = 360 − 1); Blatt E4 färbt sie nicht ein.\n"
         "     Bei 30 Spalten leisten das die 29 (−1) und die 31 (+1), bei 60 Spalten die 59 und die 61.\n"
         "     Kontrollzeile: Versatz 0 heißt senkrecht – 7 teilt 210, die Vielfachen von 7 füllen dort ganze Spalten.",
         fontsize=8.8, va="top", color=GRAU, linespacing=1.55)

kasten(fig, 0.082, 0.21, "BEWEIS", GRUEN)
fig.text(0.07, 0.173,
         "Ob eine Zahl n einen gemeinsamen Teiler mit der Spaltenzahl hat, hängt nur von deren Primfaktoren ab.\n"
         "30, 60 und 360 haben dieselben: 2, 3 und 5. Also ist „Kandidat“ in allen drei Rastern dieselbe Eigenschaft.\n"
         "Anteil der Kandidaten = (1 − 1/2)·(1 − 1/3)·(1 − 1/5) = 4/15.\n"
         "Erst ein neuer Primfaktor ändert ihn: 210 = 2·3·5·7 ergibt 4/15 · 6/7 = 8/35.",
         fontsize=9.3, va="top", linespacing=1.7)
kopf(fig, "Auflösung zu Experiment 1", "Erst aufdecken, wenn die Vermutung auf Blatt E1 steht", "BEWIESEN",
     "Gezählt bis 1.000.000; der Beweis gilt für alle Zahlen. Die Trefferquote schwankt und geht auf lange Sicht gegen 0.\n"
     "Nächste Frage für die Wand: Was leistet das 360er-Raster, was das 30er-Raster nicht kann – außer schöner auszusehen?")
BLAETTER.append(("E6_aufloesung", fig))

# ======================================================================
# Speichern
# ======================================================================
with PdfPages(os.path.join(OUT, "Experiment-1_Spaltenzahl.pdf")) as pdf:
    for name, f in BLAETTER:
        deutsche_achsen(f)
        f.savefig(os.path.join(OUT, "blaetter", f"{name}.png"), dpi=200)
        pdf.savefig(f)
        plt.close(f)


def schreibe_csv(name, kopfzeile, zeilen):
    with open(os.path.join(OUT, "daten", name), "w", newline="", encoding="utf-8") as fh:
        w_ = csv.writer(fh, delimiter=";")
        w_.writerow(kopfzeile)
        w_.writerows(zeilen)


schreibe_csv("spaltenzahl_uebersicht.csv",
             ["Spalten", "Zerlegung", "helle_Spalten", "Anteil", "Kandidaten_bis_1e6", "davon_prim", "Trefferquote",
              "Primzahlen_je_Spalte_min", "Primzahlen_je_Spalte_max"] + [f"Spurversatz_{p}" for p in SPUR_P],
             [[w, zerlegung(w), A[w]["phi"], round(A[w]["anteil"], 6), A[w]["kandidaten"], A[w]["prim"],
               round(A[w]["quote"], 6), A[w]["min"], A[w]["max"]] + [A[w]["versatz"][p] for p in SPUR_P]
              for w in RASTER + (KONTROLLE,)])
for w in (60, 360):
    schreibe_csv(f"restklassen_mod{w}_bis_1e6.csv", ["Rest", "Rest_mod_30", "Primzahlen_bis_1e6"],
                 [[r, r % 30, int(A[w]["je_spalte"][r])] for r in A[w]["erlaubt"]])


# ======================================================================
# Gegenchecks
# ======================================================================
def probe_kpf(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d += 1
    return n


assert len(PRIMZAHLEN) == 78498
assert all(probe_kpf(n) == KPF[n] for n in range(2, BIS_360 + 1)), "kleinster Primfaktor"
for w in RASTER + (KONTROLLE,):
    a = A[w]
    pf = primfaktoren(w)
    # Eulersche Formel gegen direktes Abzählen
    assert a["phi"] == round(w * math.prod(1 - 1 / p for p in pf)), w
    # jede Primzahl, die w nicht teilt, steht in einer hellen Spalte
    assert set(int(r) for r in np.unique(PRIMZAHLEN[~np.isin(PRIMZAHLEN, pf)] % w)) <= set(a["erlaubt"]), w
    # keine helle Spalte bleibt leer, und die Spaltensummen ergeben alle Primzahlen
    assert a["min"] > 0 and int(a["je_spalte"][a["erlaubt"]].sum()) == len(PRIMZAHLEN) - len(pf) == a["prim"], w
    # Kandidaten unabhängig per Einschluss-Ausschluss nachgezählt
    zaehl = 0
    for maske in range(1 << len(pf)):
        teil = [p for i, p in enumerate(pf) if maske >> i & 1]
        zaehl += (-1) ** len(teil) * (N_MAX // math.prod(teil))
    assert zaehl == a["kandidaten"], (w, zaehl, a["kandidaten"])
    # Spurversatz: eine Zeile tiefer und d Spalten weiter bleibt ein Vielfaches von p
    assert all((w + d) % p == 0 and abs(d) <= p // 2 for p, d in a["versatz"].items()), w
# Kern des Experiments: dieselbe Kandidatenmenge bei 30, 60, 360 – eine andere bei 210
assert np.array_equal(A[30]["kandidat"], A[60]["kandidat"]) and np.array_equal(A[30]["kandidat"], A[360]["kandidat"])
assert not np.array_equal(A[30]["kandidat"], A[210]["kandidat"])
assert A[30]["anteil"] == A[60]["anteil"] == A[360]["anteil"] == 4 / 15
# die hellen Spalten von 60 und 360 sind die 8 hellen Spalten von 30, 2-mal bzw. 12-mal
for w in (60, 360):
    assert sorted(r % 30 for r in A[w]["erlaubt"]) == sorted(A[30]["erlaubt"] * (w // 30))
assert 361 == 19 * 19 and A[360]["versatz"][19] == 1
assert abs(A[210]["anteil"] - 8 / 35) < 1e-12 and abs(4 / 15 * 6 / 7 - 8 / 35) < 1e-12
assert teiler == {30: 8, 60: 12, 360: 24}
print(f"OK – {len(BLAETTER)} Blätter, Gegenchecks bestanden.")
for w in RASTER + (KONTROLLE,):
    a = A[w]
    print(w, zerlegung(w), a["phi"], a["kandidaten"], a["prim"], round(a["quote"], 5), a["min"], a["max"], a["versatz"])
