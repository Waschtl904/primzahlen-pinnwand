#!/usr/bin/env python3
"""Grundstock für die Primzahlen-Pinnwand „Die Ordnung im Primzahlmuster“.

Erzeugt druckfertige A4-Blätter (PNG + Sammel-PDF) und Datentabellen (CSV + XLSX).
Alle Zahlen werden hier selbst berechnet; am Ende laufen Gegenchecks gegen
unabhängige Probedivision und bekannte Referenzwerte.
"""
import csv
import math
import os
from collections import Counter

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Arc, Polygon

from zahlenformat import deutsche_achsen

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ausgabe")
os.makedirs(os.path.join(OUT, "blaetter"), exist_ok=True)
os.makedirs(os.path.join(OUT, "daten"), exist_ok=True)

# ---------- Stil: Papier, Tinte, wenige Akzente ----------
PAPIER = "#f6f0e1"
TINTE = "#1f1d1a"
GRAU = "#8a8478"
ROT = "#b8322a"      # Primzahlen
BLAU = "#2b5d8c"     # 2, 3, 5 / Hilfslinien
GOLD = "#c9962b"
GRUEN = "#4f7a3a"
plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "text.color": TINTE, "axes.labelcolor": TINTE,
    "xtick.color": TINTE, "ytick.color": TINTE,
    "axes.edgecolor": TINTE, "figure.facecolor": PAPIER, "axes.facecolor": PAPIER,
    "savefig.facecolor": PAPIER,
})
A4_HOCH = (8.27, 11.69)
A4_QUER = (11.69, 8.27)

# ---------- Rechnen ----------
N_MAX = 1_000_000


def sieb(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s


IST_PRIM = sieb(N_MAX)
PRIMZAHLEN = np.nonzero(IST_PRIM)[0]


def kleinster_teiler(n):
    if n < 2:
        return None
    for p in PRIMZAHLEN:
        if p * p > n:
            return n
        if n % p == 0:
            return int(p)
    return n


def faktorisierung(n):
    f, m = [], n
    for p in PRIMZAHLEN:
        p = int(p)
        if p * p > m:
            break
        while m % p == 0:
            f.append(p)
            m //= p
    if m > 1:
        f.append(m)
    return f


BLAETTER = []  # (dateiname, figure)


def karte(fig, titel, untertitel, status, notiz):
    """Einheitlicher Kopf und Fuß für jedes Blatt."""
    fig.text(0.05, 0.965, titel, fontsize=20, weight="bold", va="top")
    fig.text(0.05, 0.928, untertitel, fontsize=11, va="top", color=GRAU)
    farbe = {"BEWIESEN": GRUEN, "BEOBACHTUNG": BLAU, "OFFEN": ROT,
             "WERKZEUG": GRAU}.get(status.split()[0], GRAU)
    fig.text(0.95, 0.965, status, fontsize=10, weight="bold", va="top", ha="right",
             color=PAPIER, bbox=dict(boxstyle="round,pad=0.4", fc=farbe, ec="none"))
    fig.text(0.05, 0.022, notiz, fontsize=8.5, va="bottom", color=TINTE, wrap=True)


def ablegen(name, fig):
    BLAETTER.append((name, fig))


# ======================================================================
# 01 Das 30er-Raster
# ======================================================================
ERLAUBT = [1, 7, 11, 13, 17, 19, 23, 29]


def raster_achse(ax, bis=300, spalten=30):
    zeilen = bis // spalten
    ax.set_xlim(0, spalten)
    ax.set_ylim(zeilen, -0.9)
    ax.axis("off")
    for c in range(spalten):
        rest = (c + 1) % spalten
        if rest in ERLAUBT:
            ax.add_patch(Rectangle((c, 0), 1, zeilen, fc="#e8dcc0", ec="none", zorder=0))
        ax.text(c + 0.5, -0.45, f"{rest}", ha="center", va="center", fontsize=6.5,
                color=BLAU if rest in ERLAUBT else GRAU)
    for z in range(zeilen):
        for c in range(spalten):
            n = z * spalten + c + 1
            ax.add_patch(Rectangle((c, z), 1, 1, fc="none", ec="#cbbf9f", lw=0.4, zorder=1))
            if n in (2, 3, 5):
                ax.add_patch(Rectangle((c + .06, z + .06), .88, .88, fc=BLAU, ec="none", zorder=2))
                col, w = PAPIER, "bold"
            elif IST_PRIM[n]:
                ax.add_patch(Rectangle((c + .06, z + .06), .88, .88, fc=ROT, ec="none", zorder=2))
                col, w = PAPIER, "bold"
            else:
                col, w = TINTE if (n % spalten) in ERLAUBT else GRAU, "normal"
            ax.text(c + .5, z + .5, str(n), ha="center", va="center", fontsize=6.3,
                    color=col, weight=w, zorder=3)
    return zeilen


fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.04, 0.17, 0.92, 0.70])
raster_achse(ax)
falsche = [n for n in range(7, 301) if n % 30 in ERLAUBT and not IST_PRIM[n] and n > 1]
karte(fig, "Das 30er-Raster: 1 bis 300",
      "30 = 2·3·5 · Jede Primzahl > 5 liegt in einer der 8 hellen Spalten (Rest 1, 7, 11, 13, 17, 19, 23, 29)",
      "BEWIESEN",
      "Rot = Primzahl, Blau = 2, 3, 5. Die Spaltenköpfe zeigen den Rest bei Division durch 30.\n"
      f"Warnung: Helle Spalte ≠ Primzahl. Bis 300 stehen {len(falsche)} zusammengesetzte Zahlen in hellen Spalten, "
      f"z. B. {', '.join(f'{n}={chr(183).join(map(str, faktorisierung(n)))}' for n in falsche[:6])} …\n"
      "Beweisidee: Hat n mit 30 einen gemeinsamen Teiler, so ist n durch 2, 3 oder 5 teilbar – also für n > 5 nicht prim.")
ablegen("01_raster30_1-300", fig)

# ======================================================================
# 02 Teilerspuren: wer streicht die Kandidaten?
# ======================================================================
fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.04, 0.17, 0.92, 0.70])
raster_achse(ax)
spur_farben = {7: "#6a3d9a", 11: GRUEN, 13: GOLD, 17: "#1b7f86"}
for p, col in spur_farben.items():
    for n in range(p * p, 301, p):
        if n % 30 in ERLAUBT:
            z, c = (n - 1) // 30, (n - 1) % 30
            ax.add_patch(Rectangle((c + .1, z + .1), .8, .8, fc="none", ec=col, lw=2.2, zorder=4))
            ax.text(c + .84, z + .3, f"÷{p}", fontsize=5.5, color=col, ha="right", va="center",
                    weight="bold", zorder=5)
for i, (p, col) in enumerate(spur_farben.items()):
    fig.text(0.05 + i * 0.13, 0.135, f"■ Vielfache von {p}", color=col, fontsize=10, weight="bold")
karte(fig, "Teilerspuren: Wer streicht die Kandidaten?",
      "Die 30er-Spalten entfernen 2, 3, 5. Alle übrigen Lücken stammen von 7, 11, 13, 17 …",
      "BEOBACHTUNG → ERKLÄRT",
      "Jede umrandete Zahl liegt in einer hellen Spalte, ist aber zusammengesetzt; die kleine Zahl nennt den Teiler.\n"
      "Bis 300 genügen die Teiler 7, 11, 13, 17, denn 19² = 361 > 300. Markiert ist jeweils der kleinste Teiler.\n"
      "Frage für die Wand: Warum wiederholt sich die Spur von p erst nach p Zeilen in derselben Spalte?")
ablegen("02_teilerspuren", fig)

# ======================================================================
# 03 Sieb des Eratosthenes 1..100 nach kleinstem Primfaktor
# ======================================================================
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.08, 0.2, 0.84, 0.66])
ax.set_xlim(0, 10); ax.set_ylim(10, 0); ax.axis("off")
sieb_farben = {2: "#d9cfb6", 3: "#b7c9d9", 5: "#c9dbb4", 7: "#e2c0a0"}
for n in range(1, 101):
    z, c = (n - 1) // 10, (n - 1) % 10
    kt = kleinster_teiler(n)
    if n == 1:
        fc, txt = PAPIER, GRAU
    elif kt == n:
        fc, txt = ROT, PAPIER
    else:
        fc, txt = sieb_farben[kt], TINTE
    ax.add_patch(Rectangle((c + .04, z + .04), .92, .92, fc=fc, ec="#b9ad8e", lw=.6))
    ax.text(c + .5, z + .45, str(n), ha="center", va="center", fontsize=14,
            color=txt, weight="bold" if kt == n else "normal")
    if kt and kt != n:
        ax.text(c + .5, z + .82, f"÷{kt}", ha="center", va="center", fontsize=7, color=GRAU)
for i, (p, col) in enumerate(sieb_farben.items()):
    fig.text(0.08 + (i % 2) * 0.42, 0.172 - (i // 2) * 0.03, f"zuerst gestrichen von {p}", color=TINTE, fontsize=9,
             bbox=dict(fc=col, ec="none", pad=3))
fig.text(0.08, 0.112, "Primzahl (nie gestrichen)", color=PAPIER, fontsize=9,
         bbox=dict(fc=ROT, ec="none", pad=2))
karte(fig, "Sieb des Eratosthenes",
      "1 bis 100, gefärbt nach dem kleinsten Primfaktor",
      "WERKZEUG",
      "Man streicht nacheinander die Vielfachen von 2, 3, 5, 7. Mehr ist bis 100 nicht nötig, weil 11² = 121 > 100.\n"
      "Bis 100 gibt es 25 Primzahlen. Jede gestrichene Zahl zeigt „÷p“ = der Teiler, der sie zuerst getroffen hat.")
ablegen("03_sieb_eratosthenes", fig)

# ======================================================================
# 04 Primzahllücken: Streifen und Balken
# ======================================================================
erste = [int(p) for p in PRIMZAHLEN[:101]]
luecken = [b - a for a, b in zip(erste, erste[1:])]
fig = plt.figure(figsize=A4_QUER)
ax0 = fig.add_axes([0.05, 0.70, 0.90, 0.14]); ax0.axis("off")
ax0.set_xlim(-0.5, 20.5); ax0.set_ylim(-1.2, 1.2)
for i in range(21):
    ax0.text(i, 0.55, str(erste[i]), ha="center", fontsize=12, color=ROT, weight="bold")
    if i < 20:
        ax0.text(i + .5, -0.55, str(luecken[i]), ha="center", fontsize=11, color=BLAU)
        ax0.annotate("", xy=(i + .85, 0.15), xytext=(i + .15, 0.15),
                     arrowprops=dict(arrowstyle="-", color=GRAU, ls="--"))
ax0.text(-0.5, 1.15, "Primzahlen", fontsize=9, color=ROT)
ax0.text(-0.5, -1.15, "Abstände", fontsize=9, color=BLAU)
ax = fig.add_axes([0.08, 0.16, 0.88, 0.47])
farb = [GOLD if g == max(luecken[:i + 1]) and (i == 0 or g > max(luecken[:i])) else BLAU for i, g in enumerate(luecken)]
ax.bar(range(1, 101), luecken, color=farb, width=.8)
ax.set_xlabel("n  (Abstand zwischen der n-ten und der (n+1)-ten Primzahl)")
ax.set_ylabel("Abstand")
ax.set_yticks(range(0, 20, 2))                           # Abstände sind ganze Zahlen
ax.set_xlim(0, 101)
ax.spines[["top", "right"]].set_visible(False)
for i, g in enumerate(luecken):
    if farb[i] == GOLD:
        ax.text(i + 1, g + .3, f"{erste[i]}→{erste[i+1]}", ha="center", fontsize=7, color=GOLD, rotation=90, va="bottom")
karte(fig, "Primzahllücken",
      "Abstände der ersten 101 Primzahlen · Gold = neuer Rekordabstand",
      "BEOBACHTUNG",
      "Außer 2→3 ist jeder Abstand gerade (alle Primzahlen > 2 sind ungerade). Abstände 2 heißen Zwillinge.\n"
      "Bewiesen: Lücken werden beliebig groß – N!+2, N!+3, …, N!+N sind N−1 zusammengesetzte Zahlen hintereinander.")
ablegen("04_primzahlluecken", fig)

# ======================================================================
# 05 Lückenhäufigkeit bis 10^6 + Rekordlücken
# ======================================================================
alle_luecken = np.diff(PRIMZAHLEN)
zaehl = Counter(int(g) for g in alle_luecken)
rekorde = []
mx = 0
for a, g in zip(PRIMZAHLEN[:-1], alle_luecken):
    if g > mx:
        mx = int(g)
        rekorde.append((int(a), int(a + g), mx))
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.12, 0.52, 0.80, 0.36])
gs = sorted(zaehl)
ax.bar(gs, [zaehl[g] for g in gs], color=[GOLD if g % 6 == 0 else BLAU for g in gs], width=1.6)
ax.set_yscale("log")
ax.set_xlabel("Abstand g")
ax.set_ylabel("Anzahl (logarithmisch)")
ax.spines[["top", "right"]].set_visible(False)
ax.set_xlim(0, 120)
axt = fig.add_axes([0.08, 0.08, 0.84, 0.36]); axt.axis("off")
zeilen = [["Abstand", "von", "bis"]] + [[str(g), f"{a:,}".replace(",", "."), f"{b:,}".replace(",", ".")] for a, b, g in rekorde]
tab = axt.table(cellText=zeilen[1:], colLabels=zeilen[0], loc="upper center", cellLoc="center",
                colWidths=[.2, .3, .3])
tab.auto_set_font_size(False); tab.set_fontsize(8)
for (r, c), cell in tab.get_celld().items():
    cell.set_facecolor(PAPIER if r else "#e8dcc0"); cell.set_edgecolor("#b9ad8e")
axt.set_title("Rekordlücken unter 1.000.000", fontsize=11, loc="left")
karte(fig, "Wie oft kommt welche Lücke vor?",
      f"Alle {len(alle_luecken):,} Abstände zwischen Primzahlen unter 10⁶".replace(",", "."),
      "BEOBACHTUNG",
      f"Häufigster Abstand: {max(zaehl, key=zaehl.get)} ({zaehl[max(zaehl, key=zaehl.get)]:,}×). Gold = Vielfache von 6 – sie ragen auffällig heraus.\n".replace(",", ".") +
      "Erklärungsidee: Ist g nicht durch 3 teilbar, ist p+g für etwa jede zweite Primzahl p durch 3 teilbar. Bei g = 6, 12, 18 … nie.")
ablegen("05_lueckenhaeufigkeit", fig)

# ======================================================================
# 06 Ulam-Spirale
# ======================================================================
def ulam(gr):
    m = np.zeros((gr, gr), dtype=int)
    x = y = gr // 2
    n, schritt, dx, dy = 1, 1, 1, 0
    m[y, x] = n
    while True:
        for _ in range(2):
            for _ in range(schritt):
                x += dx; y += dy; n += 1
                if not (0 <= x < gr and 0 <= y < gr):
                    return m
                m[y, x] = n
            dx, dy = -dy, dx  # Linksdrehung (gegen Uhrzeiger im Bild: y nach unten)
        schritt += 1


U = ulam(301)
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.06, 0.10, 0.88, 0.63])
ax.imshow(IST_PRIM[U], cmap=matplotlib.colors.ListedColormap([PAPIER, TINTE]), interpolation="nearest")
ax.axis("off")
# kleine Zahlenschnecke als Einschub
axs = fig.add_axes([0.6, 0.745, 0.32, 0.15]); axs.axis("off")
k = ulam(7)
for (r, c), v in np.ndenumerate(k):
    axs.text(c, r, str(v), ha="center", va="center", fontsize=7,
             color=ROT if IST_PRIM[v] else GRAU, weight="bold" if IST_PRIM[v] else "normal")
axs.set_xlim(-.5, 6.5); axs.set_ylim(6.5, -.5)
karte(fig, "Ulam-Spirale",
      "Zahlen 1 bis 90.601 als quadratische Schnecke · Schwarz = Primzahl",
      "BEOBACHTUNG",
      "Rechts oben: der Anfang der Schnecke (1 in der Mitte). Sichtbar werden Diagonalen – das sind Werte quadratischer\n"
      "Polynome wie 4n²+bn+c. Manche dieser Polynome treffen viel öfter Primzahlen als andere. Teilweise erklärt, teils offen\n"
      "(Hardy–Littlewood-Vermutung F).")
ablegen("06_ulam_spirale", fig)

# ======================================================================
# 07 Sacks-Spirale
# ======================================================================
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.05, 0.13, 0.9, 0.72])
n = np.arange(1, 40001)
r = np.sqrt(n); th = 2 * np.pi * r
ax.scatter(r * np.cos(th), r * np.sin(th), s=.15, color="#d6ccb3")
p = PRIMZAHLEN[PRIMZAHLEN <= 40000]
rp = np.sqrt(p); tp = 2 * np.pi * rp
ax.scatter(rp * np.cos(tp), rp * np.sin(tp), s=1.6, color=TINTE)
q = np.arange(1, 201) ** 2
ax.scatter(np.sqrt(q), np.zeros_like(q), s=4, color=GOLD, zorder=3)
ax.set_aspect("equal"); ax.axis("off")
karte(fig, "Sacks-Spirale",
      "Zahl n bei Radius √n und Winkel 2π√n · eine Umdrehung pro Quadratzahl",
      "BEOBACHTUNG",
      "Gold: die Quadratzahlen 1, 4, 9, … liegen alle auf einer waagrechten Linie rechts.\n"
      "Primzahlen (schwarz) bilden gebogene Kurven – Spuren von Polynomen wie n² + n + 41 (Euler).")
ablegen("07_sacks_spirale", fig)

# ======================================================================
# 08 Fibonacci-Spirale (Viertelkreise in Fibonacci-Quadraten)
# ======================================================================
FIB = [1, 1]
while len(FIB) < 90:
    FIB.append(FIB[-1] + FIB[-2])


def ist_prim_gross(m):
    if m < 2:
        return False
    if m <= N_MAX:
        return bool(IST_PRIM[m])
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % a == 0:
            return m == a
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # deterministisch bis 3,3·10^24
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.03, 0.13, 0.56, 0.75])
# Quadrate nach dem klassischen Schema anlegen
x0, y0, x1, y1 = 0, 0, 1, 1
quad = [(0, 0, 1)]
richt = 0  # 0: rechts, 1: oben, 2: links, 3: unten
for i in range(1, 10):
    s = FIB[i]
    if richt == 0:
        q = (x1, y0, s); x1 += s
    elif richt == 1:
        q = (x0, y1, s); y1 += s
    elif richt == 2:
        q = (x0 - s, y0, s); x0 -= s
    else:
        q = (x0, y0 - s, s); y0 -= s
    quad.append(q); richt = (richt + 1) % 4
# Viertelbögen: Pfad per Suche bestimmen, damit jeder Bogen am Ende des vorigen ansetzt
def ecken(q):
    qx, qy, s = q
    return [(qx, qy), (qx + s, qy), (qx, qy + s), (qx + s, qy + s)]


def boegen(i, P):
    if i == len(quad):
        return []
    qx, qy, s = quad[i]
    if i:
        bx0 = min(q[0] for q in quad[:i]); by0 = min(q[1] for q in quad[:i])
        bx1 = max(q[0] + q[2] for q in quad[:i]); by1 = max(q[1] + q[2] for q in quad[:i])
    for C in ecken(quad[i]):
        if i and not (bx0 <= C[0] <= bx1 and by0 <= C[1] <= by1):
            continue  # Mittelpunkt muss an der Seite zum bisherigen Rechteck liegen
        dx = s if C[0] == qx else -s
        dy = s if C[1] == qy else -s
        E1, E2 = (C[0] + dx, C[1]), (C[0], C[1] + dy)
        for A, B in ((E1, E2), (E2, E1)):
            if P is not None and A != P:
                continue
            if i + 1 < len(quad) and B not in ecken(quad[i + 1]):
                continue
            rest = boegen(i + 1, B)
            if rest is not None:
                return [(C, A, B, s)] + rest
    return None


pfad = boegen(0, None)
assert pfad is not None
for C, A, B, s in pfad:
    a1 = math.atan2(A[1] - C[1], A[0] - C[0]); a2 = math.atan2(B[1] - C[1], B[0] - C[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    t = np.linspace(a1, a1 + d, 60)
    ax.plot(C[0] + s * np.cos(t), C[1] + s * np.sin(t), color=GOLD, lw=2.5, zorder=4)
for i, (qx, qy, s) in enumerate(quad):
    prim = ist_prim_gross(s)
    ax.add_patch(Rectangle((qx, qy), s, s, fc="#f1e2bb" if prim else "none", ec=TINTE, lw=1))
    if s >= 2:
        ax.text(qx + s / 2, qy + s / 2, str(s), ha="center", va="center",
                fontsize=min(5 + s * 0.9, 34), color=ROT if prim else GRAU, weight="bold" if prim else "normal", zorder=5)
ax.set_xlim(x0 - 1, x1 + 1); ax.set_ylim(y0 - 1, y1 + 1)
ax.set_aspect("equal"); ax.axis("off")
axt = fig.add_axes([0.62, 0.13, 0.35, 0.75]); axt.axis("off")
phi = (1 + 5 ** .5) / 2
zeilen = [[str(i + 1), str(FIB[i]), ("prim" if ist_prim_gross(FIB[i]) else ""),
           f"{FIB[i+1]/FIB[i]:.6f}".replace(".", ",")] for i in range(20)]
tab = axt.table(cellText=zeilen, colLabels=["n", "Fₙ", "", "Fₙ₊₁/Fₙ"], loc="upper center", cellLoc="center",
                colWidths=[.12, .25, .18, .33])
tab.auto_set_font_size(False); tab.set_fontsize(8.5)
for (r_, c), cell in tab.get_celld().items():
    cell.set_facecolor("#e8dcc0" if r_ == 0 else ("#f1e2bb" if r_ and zeilen[r_-1][2] else PAPIER))
    cell.set_edgecolor("#b9ad8e")
    if r_ and c == 2 and zeilen[r_-1][2]:
        cell.get_text().set_color(ROT)
fp = [(i + 1, FIB[i]) for i in range(len(FIB)) if ist_prim_gross(FIB[i])]
karte(fig, "Fibonacci-Spirale und Fibonacci-Zahlen",
      f"Viertelkreise in Quadraten mit Seitenlängen 1, 1, 2, 3, 5, 8, … · Verhältnis → φ = {phi:.9f}".replace(".", ","),
      "BEWIESEN + OFFEN",
      "Hervorgehoben: Fibonacci-Primzahlen. Bewiesen: Ist Fₙ prim (n > 4), dann ist n prim – denn Fₐ teilt Fₐ·ᵦ.\n"
      f"Die Umkehrung gilt nicht: F₁₉ = 4181 = 37·113. Offen: Gibt es unendlich viele Fibonacci-Primzahlen?\n"
      f"Hier geprüft bis F₉₀: Indizes n = {', '.join(str(i) for i, _ in fp)}.\n"
      "Die gezeichnete Kurve nähert die goldene (logarithmische) Spirale nur an: Sie besteht aus Kreisbögen.")
ablegen("08_fibonacci_spirale", fig)

# ======================================================================
# 09 Wurzelschnecke (Spirale des Theodorus)
# ======================================================================
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.05, 0.14, 0.9, 0.72])
punkte = [(1.0, 0.0)]
winkel = 0.0
for k in range(1, 61):
    rr = math.sqrt(k)
    winkel_neu = winkel + math.atan(1 / rr)
    p_alt = (rr * math.cos(winkel), rr * math.sin(winkel))
    rn = math.sqrt(k + 1)
    p_neu = (rn * math.cos(winkel_neu), rn * math.sin(winkel_neu))
    prim = IST_PRIM[k + 1]
    quadrat = int(math.isqrt(k + 1)) ** 2 == k + 1
    fc = "#f0cfc6" if prim else ("#f1e2bb" if quadrat else "#ece4d0")
    ax.add_patch(Polygon([(0, 0), p_alt, p_neu], closed=True, fc=fc, ec=TINTE, lw=.6))
    if k + 1 <= 30 or prim or quadrat:
        ax.text(p_neu[0] * 1.04, p_neu[1] * 1.04, f"√{k+1}", fontsize=6.5 if k > 20 else 8,
                ha="center", va="center", color=ROT if prim else (GOLD if quadrat else GRAU))
    winkel = winkel_neu
ax.set_xlim(-8.6, 8.6); ax.set_ylim(-8.6, 8.6)
ax.set_aspect("equal"); ax.axis("off")
karte(fig, "Wurzelschnecke",
      "Spirale des Theodorus · Dreiecke mit Kathete 1 · Speichenlängen √1, √2, √3, …",
      "WERKZEUG",
      "Rot: Hypotenuse √p mit p prim. Gold: √n ganzzahlig (n Quadratzahl). Bewiesen: √p ist für jede Primzahl p irrational.\n"
      "Beweisidee: Aus √p = a/b (gekürzt) folgt a² = p·b², also p | a, dann p | b – Widerspruch zur Kürzung.")
ablegen("09_wurzelschnecke", fig)

# ======================================================================
# 10 Primzahlrad mod 30 (polare Darstellung)
# ======================================================================
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.05, 0.13, 0.9, 0.72], projection="polar")
ax.set_facecolor(PAPIER)
nn = np.arange(2, 3001)
ax.scatter(2 * np.pi * (nn % 30) / 30, nn, s=1, color="#d6ccb3")
pp = PRIMZAHLEN[PRIMZAHLEN <= 3000]
ax.scatter(2 * np.pi * (pp % 30) / 30, pp, s=5, color=ROT)
ax.set_xticks([2 * np.pi * k / 30 for k in range(30)])
ax.set_xticklabels([str(k) for k in range(30)], fontsize=8)
for t in ax.get_xticklabels():
    if int(t.get_text()) in ERLAUBT:
        t.set_color(BLAU); t.set_weight("bold")
ax.set_yticklabels([]); ax.grid(color="#d9cfb6", lw=.5)
karte(fig, "Das Primzahlrad mod 30",
      "Zahl n bei Winkel (n mod 30)·12° und Abstand n vom Zentrum · 2 bis 3000",
      "BEWIESEN",
      "Rot = Primzahl. Außer 2, 3, 5 liegen alle auf den 8 blau beschrifteten Speichen.\n"
      "Das ist dieselbe Tatsache wie im 30er-Raster – nur aufgerollt. Gleiche Mathematik, andere Optik.")
ablegen("10_primzahlrad_mod30", fig)

# ======================================================================
# 11 Restklassen mod 30 bis 10^6 (Wettlauf)
# ======================================================================
p_gross = PRIMZAHLEN[PRIMZAHLEN > 5]
rest_zaehl = {r_: int(np.sum(p_gross % 30 == r_)) for r_ in ERLAUBT}
fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.07, 0.17, 0.40, 0.66])
ax.bar([str(r_) for r_ in ERLAUBT], [rest_zaehl[r_] for r_ in ERLAUBT], color=BLAU)
mittel = len(p_gross) / 8
ax.axhline(mittel, color=ROT, ls="--", lw=1)
ax.set_ylim(min(rest_zaehl.values()) * 0.995, max(rest_zaehl.values()) * 1.004)
ax.set_xlabel("Rest bei Division durch 30"); ax.set_ylabel("Anzahl Primzahlen < 10⁶")
ax.spines[["top", "right"]].set_visible(False)
for i, r_ in enumerate(ERLAUBT):
    ax.text(i, rest_zaehl[r_] + 0.4, f"{rest_zaehl[r_]:,}".replace(",", "."), ha="center", va="bottom", fontsize=8,
            bbox=dict(fc=PAPIER, ec="none", pad=0.6))
ax2 = fig.add_axes([0.56, 0.17, 0.40, 0.66])
# Wettlauf Rest 1 vs. Rest 29 (quadratischer Rest vs. Nichtrest mod 6 ähnlich) -> nimm mod 4: 3 vs 1
p4 = PRIMZAHLEN[PRIMZAHLEN > 2]
diff = np.cumsum(np.where(p4 % 4 == 3, 1, -1))
ax2.plot(p4, diff, color=TINTE, lw=.7)
ax2.axhline(0, color=ROT, lw=.8)
ax2.set_xscale("log")
ax2.set_xlabel("x (logarithmisch)"); ax2.set_ylabel("#(p ≡ 3 mod 4) − #(p ≡ 1 mod 4)")
ax2.spines[["top", "right"]].set_visible(False)
erstes_neg = int(p4[np.argmax(diff < 0)]) if np.any(diff < 0) else None
erstes_neg_text = f"{erstes_neg:,}".replace(",", ".")
karte(fig, "Gleichverteilung – mit kleiner Schlagseite",
      "Links: Primzahlen < 10⁶ je 30er-Spalte (rote Linie = Durchschnitt). Rechts: Wettlauf mod 4.",
      "BEWIESEN + BEOBACHTUNG",
      "Bewiesen (Primzahlsatz in Restklassen, 1896): Auf lange Sicht bekommt jede der 8 Spalten 1/8 aller Primzahlen.\n"
      f"Beobachtung (Tschebyschow-Schlagseite): Rest 3 mod 4 führt meistens, aber nicht immer. Erste Führung von Rest 1 bei p = {erstes_neg_text}.\n"
      "Unter zwei unbewiesenen Annahmen führt Rest 3 in 99,59 % aller x, wenn man logarithmisch misst (Rubinstein, Sarnak 1994).\n"
      "Achtung: Die y-Achse links beginnt nicht bei 0 – die Unterschiede sind in Wahrheit klein (unter 1 %).")
ablegen("11_restklassen_wettlauf", fig)

# ======================================================================
# 12 π(x) im Vergleich mit x/ln x und Li(x)
# ======================================================================
def ei(u):
    # Integralexponentialfunktion Ei(u) = γ + ln u + Σ uᵏ/(k·k!) für u > 0 (alle Summanden positiv)
    summe, glied, k = 0.0, 1.0, 0
    while True:
        k += 1
        glied *= u / k
        summe += glied / k
        if glied / k < 1e-17 * summe:
            return 0.5772156649015329 + math.log(u) + summe


def li(x):
    # Logarithmisches Integral Li(x) = ∫_2^x dt/ln t = Ei(ln x) − Ei(ln 2)
    return ei(math.log(x)) - ei(math.log(2))


# Gegencheck gegen die bekannten Werte (bis zur Korrektur vom 17.11.2026 stand hier eine Simpson-Regel mit 4000 gleich breiten
# Streifen; sie war bei 10^5 um 6 und bei 10^6 um 93 zu groß, weil 1/ln t nahe t = 2 zu grob abgetastet wurde)
for _x, _soll in ((10, 5.120436), (10 ** 3, 176.564494), (10 ** 5, 9628.763837), (10 ** 6, 78626.503996)):
    assert abs(li(_x) - _soll) < 1e-5, f"Li({_x}) = {li(_x)}, erwartet {_soll}"
_t = np.linspace(2, 10 ** 4, 2_000_001)                  # unabhängige Probe: Trapezregel mit 2 Millionen Streifen
assert abs(float(((1 / np.log(_t[1:]) + 1 / np.log(_t[:-1])) / 2 * np.diff(_t)).sum()) - li(10 ** 4)) < 1e-3


xs = np.unique(np.logspace(1, 6, 300).astype(int))
pi_x = np.searchsorted(PRIMZAHLEN, xs, side="right")
fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.07, 0.17, 0.40, 0.66])
ax.plot(xs, pi_x, color=ROT, lw=2, label="π(x) gezählt")
ax.plot(xs, xs / np.log(xs), color=BLAU, ls="--", label="x / ln x")
ax.plot(xs, [li(x) for x in xs], color=GOLD, ls=":", lw=2, label="Li(x)")
ax.set_xscale("log"); ax.set_yscale("log"); ax.legend(frameon=False)
ax.set_xlabel("x"); ax.set_ylabel("Anzahl Primzahlen ≤ x")
ax.spines[["top", "right"]].set_visible(False)
axt = fig.add_axes([0.55, 0.17, 0.42, 0.66]); axt.axis("off")
PI_ZEILEN = []
for e in range(1, 7):
    x = 10 ** e
    pv = int(np.searchsorted(PRIMZAHLEN, x, side="right"))
    PI_ZEILEN.append([f"10^{e}", pv, round(x / math.log(x), 1), round(li(x), 1), round(pv / (x / math.log(x)), 4)])
# ganzzahlig gerundet wird aus dem ungerundeten Wert (78.626,504 → 78.627), nicht aus dem schon gerundeten 78.626,5
LI_GANZ = [math.floor(li(10 ** e) + 0.5) for e in range(1, 7)]
assert LI_GANZ[4:] == [9629, 78627]
tab = axt.table(cellText=[["10" + "⁰¹²³⁴⁵⁶⁷⁸⁹"[i + 1], f"{b:,}".replace(",", "."), f"{c:,.0f}".replace(",", "."), f"{LI_GANZ[i]:,}".replace(",", "."), f"{e_:.4f}".replace(".", ",")]
                          for i, (a, b, c, d, e_) in enumerate(PI_ZEILEN)],
                colLabels=["x", "π(x)", "x/ln x", "Li(x)", "π(x)·ln x / x"], loc="center", cellLoc="center")
tab.auto_set_font_size(False); tab.set_fontsize(9.5); tab.scale(1, 1.8)
for (r_, c), cell in tab.get_celld().items():
    cell.set_facecolor("#e8dcc0" if r_ == 0 else PAPIER); cell.set_edgecolor("#b9ad8e")
karte(fig, "Wie viele Primzahlen gibt es bis x?",
      "π(x) gezählt, verglichen mit zwei Näherungen",
      "BEWIESEN",
      "Primzahlsatz (bewiesen 1896, Hadamard und de la Vallée Poussin): π(x)·ln x / x → 1. Die letzte Spalte nähert sich 1 – langsam.\n"
      "Li(x) = ∫₂ˣ dt/ln t (hier ab 2) ist deutlich genauer. Wie gut genau, hängt an der Riemannschen Vermutung (offen).\n"
      "Korrigiert am 17.11.2026: Li(10⁵) = 9.629 (vorher 9.635) und Li(10⁶) = 78.627 (vorher 78.719).")
ablegen("12_primzahlfunktion", fig)

# ======================================================================
# 13 Zwillingsprimzahlen
# ======================================================================
zw = PRIMZAHLEN[:-1][np.diff(PRIMZAHLEN) == 2]
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.12, 0.55, 0.80, 0.33])
ax.plot(zw, np.arange(1, len(zw) + 1), color=ROT, lw=1.5)
ax.set_xlabel("x"); ax.set_ylabel("Zwillingspaare (p, p+2) mit p ≤ x")
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{int(v):,}".replace(",", ".")))
ax.spines[["top", "right"]].set_visible(False)
axt = fig.add_axes([0.08, 0.1, 0.84, 0.36]); axt.axis("off")
erste_zw = [f"({a}, {a+2})" for a in zw[:40]]
txt = "\n".join("   ".join(erste_zw[i:i + 5]) for i in range(0, 40, 5))
axt.text(0.0, 1.0, "Die ersten 40 Zwillingspaare", fontsize=11, weight="bold", va="top")
axt.text(0.0, 0.9, txt, fontsize=9.5, va="top", family="DejaVu Sans Mono", linespacing=1.8)
mod30_zw = Counter(int(a % 30) for a in zw if a > 5)
axt.text(0.0, 0.15, "Kleinerer Zwilling > 5 mod 30: " +
         ", ".join(f"Rest {k}: {v:,}×".replace(",", ".") for k, v in sorted(mod30_zw.items())), fontsize=9, va="top", color=BLAU)
karte(fig, "Zwillingsprimzahlen",
      f"{len(zw):,} Paare unter 10⁶".replace(",", "."),
      "OFFEN",
      "Zwillingsprimzahlvermutung: Es gibt unendlich viele Paare (p, p+2). Unbewiesen.\n"
      "Bewiesen (Zhang 2013, Maynard, Polymath8b): Unendlich oft liegen zwei Nachbar-Primzahlen höchstens 246 auseinander.\n"
      "Preprints ohne Begutachtung (Stand 17.11.2026): Schranke 240 (Stadlmann, 31.8.2026) und 212 (Charton u. a., 3.9.2026).\n"
      "Im 30er-Raster gibt es für p > 5 nur 3 mögliche Spaltenpaare: (11,13), (17,19), (29,1). Ausnahmen: (3, 5) und (5, 7).")
ablegen("13_zwillingsprimzahlen", fig)

# ======================================================================
# 14 Goldbach-Komet
# ======================================================================
GB_MAX = 10000
pset = PRIMZAHLEN[PRIMZAHLEN <= GB_MAX]
gb = {}
for m in range(4, GB_MAX + 1, 2):
    kl = pset[pset <= m // 2]
    gb[m] = int(np.sum(IST_PRIM[m - kl]))
fig = plt.figure(figsize=A4_QUER)
ax = fig.add_axes([0.07, 0.15, 0.88, 0.70])
ms = np.array(list(gb)); ws = np.array(list(gb.values()))
farbe = np.where(ms % 3 == 0, ROT, np.where(ms % 5 == 0, GOLD, BLAU))
ax.scatter(ms, ws, s=1.2, c=farbe)
ax.set_xlabel("gerade Zahl m"); ax.set_ylabel("Anzahl Zerlegungen m = p + q (p ≤ q)")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.6, 0.8, "■ m durch 3 teilbar", color=ROT, fontsize=10)
fig.text(0.6, 0.77, "■ m durch 5, nicht durch 3", color=GOLD, fontsize=10)
fig.text(0.6, 0.74, "■ sonst", color=BLAU, fontsize=10)
min_gb = min(gb.values())
karte(fig, "Goldbach-Komet",
      f"Für jede gerade Zahl 4 bis {GB_MAX:,}".replace(",", ".") + ": Wie viele Arten gibt es, sie als Summe zweier Primzahlen zu schreiben?",
      "OFFEN",
      "Goldbach-Vermutung: Jede gerade Zahl > 2 ist Summe zweier Primzahlen. Hier geprüft bis " + f"{GB_MAX:,}".replace(",", ".") + f": minimale Anzahl = {min_gb}, also kein Gegenbeispiel.\n" +
      "Auffällig: Der Komet hat Bänder. Vielfache von 3 (rot) haben mehr Zerlegungen – wieder wirken die kleinen Teiler.")
ablegen("14_goldbach_komet", fig)

# ======================================================================
# 15 Beweiskarten
# ======================================================================
fig = plt.figure(figsize=A4_HOCH)
karten = [
    ("BEWIESEN", GRUEN, "Es gibt unendlich viele Primzahlen (Euklid)",
     "Angenommen, p₁, …, pₖ wären alle. Dann hat N = p₁·…·pₖ + 1\n"
     "einen Primteiler q. Kein pᵢ teilt N (Rest 1), also ist q neu.\n"
     "Beispiel: 2·3·5·7·11·13 + 1 = 30.031 = 59·509 – nicht prim,\n"
     "aber seine Teiler 59 und 509 fehlen in der Liste."),
    ("BEWIESEN", GRUEN, "Beliebig lange Lücken",
     "Für N ≥ 2 ist N! + k durch k teilbar (2 ≤ k ≤ N) und größer als k.\n"
     "Beispiel N = 10: 10! = 3.628.800.\n"
     "3.628.802 bis 3.628.810 sind 9 zusammengesetzte Zahlen in Folge.\n"
     f"(Gegencheck: kleinster Teiler von 3.628.801 ist {kleinster_teiler(3628801)}.)"),
    ("BEWIESEN", GRUEN, "Jede Primzahl > 3 hat die Form 6k ± 1",
     "Reste mod 6: 0, 2, 4 → durch 2 teilbar; 3 → durch 3 teilbar.\n"
     "Es bleiben nur die Reste 1 und 5 (= −1). Das 30er-Raster ist\n"
     "dieselbe Idee mit dem zusätzlichen Teiler 5: 8 von 30 statt 2 von 6."),
    ("WIDERLEGT", ROT, "„n² + n + 41 ist immer prim“",
     "Für n = 0 bis 39 stimmt es (Euler). Gegenbeispiel n = 40:\n"
     "40² + 40 + 41 = 1681 = 41². Muster sind Hinweise, keine Beweise."),
    ("BEWIESEN", GRUEN, "Unsere Wandfrage – beantwortet in Experiment 1",
     "Was ändert sich mit der Spaltenzahl? Der Anteil der hellen Spalten hängt nur\n"
     "an den Primfaktoren: 30, 60 und 360 behalten 4 von 15 Zahlen, erst 210 = 2·3·5·7\n"
     "behält 8 von 35. Die Teilerspuren laufen je nach Spaltenzahl anders: Die Spur der 7\n"
     "rückt je Zeile um −2, +3 oder −3 Kästchen (30, 60, 360 Spalten). Beweis: Blatt E6."),
]
y = 0.88
for status, col, titel, text in karten:
    fig.patches.append(Rectangle((0.05, y - 0.150), 0.9, 0.150, transform=fig.transFigure,
                                 fc="#fbf7ec", ec="#b9ad8e", lw=.8))
    fig.text(0.07, y - 0.015, status, fontsize=8, weight="bold", color=PAPIER, va="top",
             bbox=dict(boxstyle="round,pad=0.3", fc=col, ec="none"))
    fig.text(0.22, y - 0.015, titel, fontsize=12, weight="bold", va="top")
    fig.text(0.07, y - 0.05, text, fontsize=9.5, va="top", linespacing=1.5)
    y -= 0.168
karte(fig, "Beweiskarten", "Zum Ausschneiden · Jede Karte trägt ihren Status", "WERKZEUG",
      "Statusfarben: Grün = bewiesen, Blau = offen / Beobachtung, Rot = widerlegt oder offene Vermutung, Grau = Werkzeug.")
ablegen("15_beweiskarten", fig)

# ======================================================================
# Speichern
# ======================================================================
with PdfPages(os.path.join(OUT, "Primzahlen-Pinnwand_Grundstock.pdf")) as pdf:
    for name, f in BLAETTER:
        deutsche_achsen(f)
        f.savefig(os.path.join(OUT, "blaetter", f"{name}.png"), dpi=200)
        pdf.savefig(f)
        plt.close(f)

# ---------- Daten ----------
def schreibe_csv(name, kopf, zeilen):
    with open(os.path.join(OUT, "daten", name), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(kopf); w.writerows(zeilen)


p100k = [int(p) for p in PRIMZAHLEN if p <= 100_000]
prim_zeilen = []
for i, p in enumerate(p100k):
    nxt = int(PRIMZAHLEN[i + 1])
    prim_zeilen.append([i + 1, p, nxt - p, p % 6, p % 30, "ja" if IST_PRIM[p + 2] else "", ])
schreibe_csv("primzahlen_bis_100000.csv",
             ["Nr", "Primzahl", "Abstand_zur_naechsten", "mod_6", "mod_30", "Zwilling_p+2"], prim_zeilen)
raster = [[z * 30 + c + 1 for c in range(30)] for z in range(34)]
schreibe_csv("raster30_1-1020.csv", [f"Spalte_{(c+1)%30}" for c in range(30)], raster)
schreibe_csv("lueckenhaeufigkeit_bis_1e6.csv", ["Abstand", "Anzahl"], [[g, zaehl[g]] for g in sorted(zaehl)])
schreibe_csv("rekordluecken_bis_1e6.csv", ["von", "bis", "Abstand"], rekorde)
schreibe_csv("restklassen_mod30_bis_1e6.csv", ["Rest", "Anzahl"], [[r_, rest_zaehl[r_]] for r_ in ERLAUBT])
schreibe_csv("primzahlfunktion.csv", ["x", "pi_x", "x_durch_ln_x", "Li_x", "Verhaeltnis"], PI_ZEILEN)
schreibe_csv("goldbach_bis_10000.csv", ["m", "Zerlegungen"], list(gb.items()))
schreibe_csv("fibonacci_bis_F90.csv", ["n", "F_n", "prim"],
             [[i + 1, FIB[i], "ja" if ist_prim_gross(FIB[i]) else ""] for i in range(90)])


def faktorisierungszeile(n):
    faktoren = faktorisierung(n)  # Aufsteigend und für n >= 2 nicht leer.
    return [n, "·".join(map(str, faktoren)), faktoren[0], "ja" if IST_PRIM[n] else ""]


schreibe_csv("faktorisierung_2-1000.csv", ["n", "Faktorisierung", "kleinster_Teiler", "prim"],
             [faktorisierungszeile(n_) for n_ in range(2, 1001)])

# XLSX mit allen Tabellen als Blätter
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font
wb = Workbook(); wb.remove(wb.active)
rot = PatternFill("solid", fgColor="F0CFC6")
for datei in sorted(os.listdir(os.path.join(OUT, "daten"))):
    if not datei.endswith(".csv"):
        continue
    ws = wb.create_sheet(datei[:-4][:31])
    with open(os.path.join(OUT, "daten", datei), encoding="utf-8") as fh:
        for r_i, zeile in enumerate(csv.reader(fh, delimiter=";")):
            werte = [int(v) if v.lstrip("-").isdigit() else (float(v) if v.replace(".", "", 1).isdigit() else v) for v in zeile]
            ws.append(werte)
            if r_i == 0:
                for c in ws[1]:
                    c.font = Font(bold=True)
    if datei.startswith("raster30"):
        for row in ws.iter_rows(min_row=2):
            for c in row:
                if isinstance(c.value, int) and IST_PRIM[c.value]:
                    c.fill = rot
    ws.freeze_panes = "A2"
wb.save(os.path.join(OUT, "Primzahlen-Pinnwand_Daten.xlsx"))

# ======================================================================
# Gegenchecks (destruktiv: unabhängige Methode + Referenzwerte)
# ======================================================================
def probe(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


fehler = [n for n in range(0, 20001) if probe(n) != bool(IST_PRIM[n])]
assert not fehler, fehler
assert len(PRIMZAHLEN) == 78498, "π(10^6) muss 78498 sein"
assert int(np.searchsorted(PRIMZAHLEN, 100000, side="right")) == 9592
assert len(zw) == 8169, f"Zwillingspaare < 10^6: {len(zw)}"
assert rekorde[-1] == (492113, 492227, 114), rekorde[-1]
assert all(math.prod(faktorisierung(n_)) == n_ for n_ in range(2, 5001))
assert all(FIB[i] + FIB[i + 1] == FIB[i + 2] for i in range(88))
assert all(probe(FIB[i]) == ist_prim_gross(FIB[i]) for i in range(40))
assert ist_prim_gross(FIB[82]) and FIB[82] == 99194853094755497  # F83 ist prim
assert U[150, 150] == 1 and sorted(U.flatten().tolist()) == list(range(1, 301 * 301 + 1))
assert all(not ist_prim_gross(3628800 + k) for k in range(2, 11))
assert 1681 == 41 * 41 and all(probe(n_ * n_ + n_ + 41) for n_ in range(40))
assert 30031 == 59 * 509
assert min_gb >= 1
assert all((p % 30) in ERLAUBT for p in PRIMZAHLEN if p > 5)
print(f"OK – {len(BLAETTER)} Blätter, Gegenchecks bestanden. Fibonacci-Primindizes bis F90: {[i for i, _ in fp]}")
print("Rekordlücke:", rekorde[-1], "| Zwillinge:", len(zw), "| Rest-Zählung:", rest_zaehl, "| erste Führung mod4:", erstes_neg)
