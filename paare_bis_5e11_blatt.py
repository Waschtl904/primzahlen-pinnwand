#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Blatt Z7 der Primzahlen-Pinnwand: Cousins und Sechser-Paare bis 5·10^11
=======================================================================

Fortsetzung von Blatt Z3 (Stand bis 2·10^11, bleibt unverändert). Das Blatt trennt drei Dinge:
den bekannten Stand bis 2·10^11, den neuen Abschnitt von 2·10^11 bis 5·10^11 allein und den Gesamtstand bis 5·10^11.

Liest ausgabe/quadratpartner/paare_bis_5e11/ergebnis.json (quadratpartner_auswerten.py mit der Grenze 5e11)
und schreibt Z7_gegenprobe_bis_5e11.png und .pdf in denselben Ordner. Die Rohdaten werden nicht gebraucht.

Aufruf: python3 paare_bis_5e11_blatt.py
"""
import json
import math
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from zahlenformat import deutsche_achsen

HIER = os.path.dirname(os.path.abspath(__file__))
ORDNER = os.path.join(HIER, "ausgabe", "quadratpartner", "paare_bis_5e11")
with open(os.path.join(ORDNER, "ergebnis.json"), encoding="utf-8") as f:
    E = json.load(f)

PAPIER, TINTE, GRAU = "#f6f0e1", "#1f1d1a", "#8a8478"
ROT, BLAU, GOLD, GRUEN = "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
HELL, KARTE, RAND = "#e8dcc0", "#fbf7ec", "#b9ad8e"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "text.color": TINTE, "axes.labelcolor": TINTE,
    "xtick.color": TINTE, "ytick.color": TINTE, "axes.edgecolor": TINTE,
    "figure.facecolor": PAPIER, "axes.facecolor": PAPIER, "savefig.facecolor": PAPIER,
    "figure.dpi": 200,
})
A4_HOCH = (8.27, 11.69)
TEXT = dict(fontsize=8.5, va="top", linespacing=1.52)
ALT, NEU = 2 * 10 ** 11, 5 * 10 ** 11


def de(n):
    return f"{int(round(n)):,}".replace(",", ".")


def komma(v, stellen=1):
    text = f"{abs(v):,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 and float(f"{v:.{stellen}f}") != 0 else "") + text


def kopf(fig, titel, untertitel, status, farbe, notiz):
    fig.text(0.05, 0.965, titel, fontsize=20, weight="bold", va="top")
    fig.text(0.05, 0.928, untertitel, fontsize=11, va="top", color=GRAU)
    fig.text(0.95, 0.965, status, fontsize=10, weight="bold", va="top", ha="right", color=PAPIER,
             bbox=dict(boxstyle="round,pad=0.4", fc=farbe, ec="none"))
    renderer = fig.canvas.get_renderer()
    for breite in range(130, 60, -2):
        t = fig.text(0.05, 0.022, textwrap.fill(notiz, breite, break_long_words=False, break_on_hyphens=False), fontsize=8.5, va="bottom")
        if t.get_window_extent(renderer).x1 / fig.bbox.width <= 0.95:
            return
        t.remove()


def absatz(fig, y, text, stil=TEXT, rechts=0.93):
    renderer = fig.canvas.get_renderer()
    text = text.replace(" ± ", "\u00a0±\u00a0")
    for breite in range(124, 60, -2):
        zeilen = []
        for teil in text.split("\n"):
            zeilen += textwrap.wrap(teil, breite, break_long_words=False, break_on_hyphens=False) or [""]
        t = fig.text(0.07, y, "\n".join(zeilen), **stil)
        if t.get_window_extent(renderer).x1 / fig.bbox.width <= rechts:
            break
        t.remove()
    return len(zeilen) * stil["fontsize"] * stil["linespacing"] / (fig.get_figheight() * 72)


def kastentext(fig, y1, marke, farbe, text):
    y0 = y1 - 0.035 - absatz(fig, y1 - 0.035, text) - 0.009
    fig.patches.append(Rectangle((0.05, y0), 0.9, y1 - y0, transform=fig.transFigure, fc=KARTE, ec=RAND, lw=.8))
    fig.text(0.07, y1 - 0.012, marke, fontsize=8.5, weight="bold", color=PAPIER, va="top",
             bbox=dict(boxstyle="round,pad=0.3", fc=farbe, ec="none"))
    return y0


# ---------------------------------------------------------------- Zahlen
FAELLE = []
for h, name in (("4", "Cousins"), ("6", "Sechser-Paare")):
    haupt = {z["x"]: z for z in E["paare"][h]["haupt"]}
    reihe = E["paare"][h]["haupt"]
    for seite, wort in (("klein", "kleinere Zahl"), ("gross", "größere Zahl")):
        a, g = haupt[ALT], haupt[NEU]
        f = dict(name=name, wort=wort, K_alt=a[f"K_{seite}"], K=g[f"K_{seite}"])
        f["alt"] = (a[f"{seite}_schaetzung"], a[f"{seite}_fehler"], a[f"{seite}_vorhersage"])
        f["gesamt"] = (g[f"{seite}_schaetzung"], g[f"{seite}_fehler"], g[f"{seite}_vorhersage"])
        # neuer Abschnitt allein (F5.6): Zuwachs, Fehler aus der Differenz der Fehlerquadrate, Vorhersage für den Zuwachs
        f["neu"] = (f["gesamt"][0] - f["alt"][0], math.sqrt(f["gesamt"][1] ** 2 - f["alt"][1] ** 2), f["gesamt"][2] - f["alt"][2])
        zuwachs = [z[f"{seite}_schaetzung"] - (reihe[i - 1][f"{seite}_schaetzung"] if i else 0) for i, z in enumerate(reihe)]
        f["negativ"], f["abschnitte"] = sum(w < 0 for w in zuwachs), len(zuwachs)
        FAELLE.append(f)


def sigma(tripel, gegen_null=False):
    return (tripel[0] - (0 if gegen_null else tripel[2])) / tripel[1]


NULLFALL = next(f for f in FAELLE if f["K"] == 0)
REST = [f for f in FAELLE if f["K"]]
assert (NULLFALL["name"], NULLFALL["wort"]) == ("Cousins", "größere Zahl")
assert [f["K"] for f in FAELLE] == [5194, 0, 3728, 6026] and [f["K_alt"] for f in FAELLE] == [3547, 0, 2553, 4090]
assert abs(sigma(NULLFALL["gesamt"], True)) < 2 and abs(sigma(NULLFALL["neu"], True)) < 2      # festgelegte Lesart
assert all(f["negativ"] == f["abschnitte"] == 12 for f in REST)

# ---------------------------------------------------------------- Blatt
fig = plt.figure(figsize=A4_HOCH)
fig.canvas.draw()
y = kastentext(fig, 0.885, "VORHER FESTGELEGT  ·  was die Vermutung sagt", GRAU,
               "Musterfamilie, Messwert und die vier Vorhersagen −K/2 standen fest, bevor die Zeichensummen über 2·10¹¹ hinaus "
               "ausgewertet wurden (lokal festgehalten, kein Zeitstempel von außen). Zahl K der Fast-Paare bis 5·10¹¹, von außen "
               f"nachgezählt: {de(FAELLE[0]['K'])} und 0 bei den Cousins, {de(FAELLE[2]['K'])} und {de(FAELLE[3]['K'])} bei den "
               "Sechser-Paaren (kleinere, größere Zahl).\n"
               "Bewiesen ist bei den Cousins nur K = 0 für die größere Zahl: q² − 4 = (q − 2)(q + 2) ist für q > 3 nie prim "
               "(q = 3 gibt 5, das liegt unter 100). Vorhergesagt ist damit ein Mittel von null, kein Messwert von genau null.")

# Bild: je Fall drei Punkte – alter Stand, neuer Abschnitt allein, Gesamtstand
y -= 0.040
hoehe = 0.200
ax = fig.add_axes([0.125, y - hoehe, 0.825, hoehe])
ax.axhline(0, color=GRAU, lw=.8)
REIHEN = (("alt", GRAU, "bis 2·10¹¹ (Blatt Z3)"), ("neu", BLAU, "nur der neue Abschnitt 2·10¹¹ bis 5·10¹¹"), ("gesamt", ROT, "zusammen bis 5·10¹¹"))
for g, f in enumerate(FAELLE):
    for k, (schluessel, farbe, legende) in enumerate(REIHEN):
        wert, fehler, soll = f[schluessel]
        xpos = 4 * g + k
        ax.plot([xpos - 0.36, xpos + 0.36], [soll] * 2, color=GOLD, lw=3.2, solid_capstyle="butt", zorder=2,
                label="Vorhersage −K/2" if (g, k) == (0, 0) else None)
        ax.errorbar([xpos], [wert], yerr=[fehler], fmt="o", ms=5.5, color=farbe, lw=1.3, capsize=3, zorder=4,
                    label=legende if g == 0 else None)
    ax.text(4 * g + 1, 1.035, f"{f['name']}\n{f['wort']}", transform=ax.get_xaxis_transform(), ha="center", va="bottom",
            fontsize=9.3, weight="bold", linespacing=1.25)
    if g:
        ax.axvline(4 * g - 1, color=RAND, lw=.7, ls=(0, (2, 3)))
ax.set_xticks([])
ax.set_xlim(-1, 15)
ax.set_ylabel("Schlagseite\n(negativ: Minus liegt vorn)", fontsize=8.5)
ax.tick_params(labelsize=8)
for s in ("top", "right", "bottom"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.03), ncol=2, columnspacing=2.5, handletextpad=0.6)
y -= hoehe + 0.068

# Tabelle
hoehe_t = 0.105
axt = fig.add_axes([0.05, y - hoehe_t, 0.90, hoehe_t])
axt.axis("off")
zeilen = []
for f in FAELLE:
    def soll(t):
        return komma(t[2]) if f["K"] else "0"
    zeilen.append([f["name"], f["wort"], f"{komma(f['alt'][0])} ± {komma(f['alt'][1])}",
                   soll(f["neu"]), f"{komma(f['neu'][0])} ± {komma(f['neu'][1])}",
                   soll(f["gesamt"]), f"{komma(f['gesamt'][0])} ± {komma(f['gesamt'][1])}",
                   f"{komma(sigma(f['neu']))} / {komma(sigma(f['gesamt']))}"])
tab = axt.table(cellText=zeilen, cellLoc="center", loc="center",
                colLabels=["Paare", "Zeichen der", "bis 2·10¹¹\n(Blatt Z3)", "neu:\nVorhersage", "neuer Abschnitt:\ngemessen",
                           "bis 5·10¹¹:\nVorhersage", "bis 5·10¹¹:\ngemessen", "daneben in σ\nneu / bis 5·10¹¹"],
                colWidths=[0.12, 0.11, 0.155, 0.09, 0.15, 0.095, 0.16, 0.12])
tab.auto_set_font_size(False)
tab.set_fontsize(7.5)
tab.scale(1, 1.25)
for (r, c), zelle in tab.get_celld().items():
    zelle.set_edgecolor(RAND)
    zelle.set_facecolor(HELL if r == 0 else KARTE)
    if r == 0:
        zelle.set_height(zelle.get_height() * 1.75)
    elif c in (2, 4, 6):
        zelle.get_text().set_color(("#5f5a50", None, BLAU, None, ROT)[c - 2])
        zelle.get_text().set_weight("bold")
y -= hoehe_t + 0.016

s_null = sorted(abs(sigma(f["gesamt"], True)) for f in REST)
s_soll = max(abs(sigma(f["gesamt"])) for f in REST)
neu_null = {(f["name"], f["wort"]): abs(sigma(f["neu"], True)) for f in REST}
y = kastentext(fig, y, "WIE ZU LESEN", BLAU,
               f"Größere Cousin-Zahl: {komma(NULLFALL['gesamt'][0])} ± {komma(NULLFALL['gesamt'][1])} bis 5·10¹¹, im neuen Abschnitt "
               f"allein {komma(NULLFALL['neu'][0])} ± {komma(NULLFALL['neu'][1])}. Beides ist mit der vorhergesagten Null vereinbar "
               "(festgelegt war: weniger als 2 Standardabweichungen).\n"
               f"Die drei Fälle mit Vorhersage liegen bis 5·10¹¹ höchstens {komma(s_soll)} Standardabweichungen neben ihr und "
               f"{komma(s_null[0])} bis {komma(s_null[-1])} neben null. In allen 12 Zählabschnitten ist ihr Zuwachs negativ; bei der "
               f"größeren Cousin-Zahl in {NULLFALL['negativ']} von 12.\n"
               f"Der neue Abschnitt allein trennt nur die kleinere Cousin-Zahl deutlich von null ({komma(neu_null['Cousins', 'kleinere Zahl'])} "
               f"Standardabweichungen). Bei den Sechser-Paaren sind es {komma(neu_null['Sechser-Paare', 'größere Zahl'])} und "
               f"{komma(neu_null['Sechser-Paare', 'kleinere Zahl'])}: vereinbar mit der Vorhersage, für sich genommen wenig entscheidend.")
y = kastentext(fig, y - 0.010, "GEGENPROBE UND GRENZEN", ROT,
               "Ein zweites, eigenes Sieb hat den Abschnitt von 2·10¹¹ bis 5·10¹¹ vor dem Lesen der Ergebnisse neu gezählt: "
               "6\u00a0Paarzahlen und 396\u00a0Zeichensummen stimmen überein. Von außen ist das noch nicht nachvollzogen; die Dateien "
               "dazu liegen im Ordner paare_bis_5e11.\n"
               "Alle Fehler gelten im Münzwurf-Modell (Blatt Z6). Die vier Fälle sind untereinander und mit den Zwillingen nicht "
               "unabhängig. Neu ist nur der Abschnitt über 2·10¹¹. Ausgewertet ist nur die Hauptfamilie. Kein Beweis.")
assert y > 0.062, f"Blatt Z7 läuft unten über ({y:.3f})"
print(f"Z7 Unterkante {y:.3f}")
kopf(fig, "Die Gegenprobe, fortgesetzt", "Blatt Z7  ·  Cousins und Sechser-Paare bis 5·10¹¹, neuer Abschnitt getrennt", "BEOBACHTUNG", BLAU,
     "Blatt Z3 bleibt als geprüfter Stand bis 2·10¹¹ unverändert. Grau plus Blau ergibt Rot: Messwert und Vorhersage des neuen "
     "Abschnitts sind die Zuwächse zwischen den Zählständen (Formel F5.6). Stand: 17.11.2026.")
deutsche_achsen(fig)
fig.savefig(os.path.join(ORDNER, "Z7_gegenprobe_bis_5e11.png"), dpi=200)
fig.savefig(os.path.join(ORDNER, "Z7_gegenprobe_bis_5e11.pdf"), metadata={"CreationDate": None, "ModDate": None})
print("OK – Blatt Z7")
