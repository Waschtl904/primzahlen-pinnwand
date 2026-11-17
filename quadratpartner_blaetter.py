#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 2 der Primzahlen-Pinnwand: Blätter Z1 bis Z6 zur Zwillings-Schlagseite.

Liest ausgabe/quadratpartner/daten/ergebnis.json (erzeugt von quadratpartner_auswerten.py)
und zeichnet sechs A4-Blätter sowie ein Sammel-PDF. Die Rohdaten werden dafür nicht gebraucht.

Aufruf: python3 quadratpartner_blaetter.py
"""
import json
import math
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

from zahlenformat import deutsche_achsen
from matplotlib.patches import Rectangle

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "quadratpartner")
os.makedirs(os.path.join(AUS, "blaetter"), exist_ok=True)
E = json.load(open(os.path.join(AUS, "daten", "ergebnis.json")))

PAPIER, TINTE, GRAU = "#f6f0e1", "#1f1d1a", "#8a8478"
ROT, BLAU, GOLD, GRUEN = "#b8322a", "#2b5d8c", "#c9962b", "#4f7a3a"
HELL, KARTE, RAND = "#e8dcc0", "#fbf7ec", "#b9ad8e"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "text.color": TINTE, "axes.labelcolor": TINTE,
    "xtick.color": TINTE, "ytick.color": TINTE, "axes.edgecolor": TINTE,
    "figure.facecolor": PAPIER, "axes.facecolor": PAPIER, "savefig.facecolor": PAPIER,
    "figure.dpi": 200,           # Textbreiten werden in dieser Auflösung gemessen, damit der Umbruch zum Bild passt
})
A4_HOCH = (8.27, 11.69)
STATUSFARBE = {"BEWIESEN": GRUEN, "BEOBACHTUNG": BLAU, "VERMUTUNG": ROT, "LABOR": GRAU}
HOCHZIFFERN = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def de(n):
    return f"{int(round(n)):,}".replace(",", ".")


def komma(v, stellen=2):
    return f"{v:,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".").replace("-", "−")


def pm(v):
    return ("+" if v > 0 else "−" if v < 0 else "") + de(abs(v))


def hoch10(x):
    k = round(math.log10(x))
    if abs(x - 10 ** k) < 1e-6 * x:
        return "10" + str(k).translate(HOCHZIFFERN)
    k = math.floor(math.log10(x))
    return f"{round(x / 10 ** k)}·10" + str(k).translate(HOCHZIFFERN)


def pm1(v):
    """Zahl mit Vorzeichen und einer Nachkommastelle."""
    return ("+" if v > 0 else "−" if v < 0 else "") + komma(abs(v), 1)


def kopf(fig, titel, untertitel, status, notiz):
    fig.text(0.05, 0.965, titel, fontsize=20, weight="bold", va="top")
    fig.text(0.05, 0.928, untertitel, fontsize=11, va="top", color=GRAU)
    fig.text(0.95, 0.965, status, fontsize=10, weight="bold", va="top", ha="right", color=PAPIER,
             bbox=dict(boxstyle="round,pad=0.4", fc=STATUSFARBE.get(status.split()[0], GRAU), ec="none"))
    if "\n" not in notiz:                                # Fußnote ohne eigene Zeilenwechsel: selbst umbrechen
        renderer = fig.canvas.get_renderer()
        for breite in range(130, 60, -2):
            t = fig.text(0.05, 0.022, textwrap.fill(notiz, breite, break_long_words=False, break_on_hyphens=False),
                         fontsize=8.5, va="bottom")
            if t.get_window_extent(renderer).x1 / fig.bbox.width <= 0.95:
                return
            t.remove()
    fig.text(0.05, 0.022, notiz, fontsize=8.5, va="bottom")


TEXT = dict(fontsize=8.9, va="top", linespacing=1.55)
QUELLTEXT = dict(fontsize=8.1, va="top", linespacing=1.55)
TEXT_ENG = dict(fontsize=8.5, va="top", linespacing=1.52)       # für das dicht beschriebene Laborprotokoll


def absatz(fig, y, text, stil=TEXT, rechts=0.93):
    """Schreibt Absätze (durch Zeilenwechsel getrennt), bricht sie um und gibt die Höhe zurück.

    Die Zeilenlänge wird so lange verkürzt, bis der gesetzte Text wirklich in den Kasten passt.
    """
    renderer = fig.canvas.get_renderer()
    for a, n in ((" ± ", "\u00a0±\u00a0"), ("(p, q²)", "(p,\u00a0q²)"), ("(p, p+2)", "(p,\u00a0p+2)")):   # hier nicht umbrechen
        text = text.replace(a, n)
    for breite in range(120, 60, -2):
        zeilen = []
        for teil in text.split("\n"):
            einzug = " " * (len(teil) - len(teil.lstrip(" ")))
            zeilen += textwrap.wrap(teil, breite, initial_indent=einzug, subsequent_indent=einzug,
                                    break_long_words=False, break_on_hyphens=False) or [""]
        t = fig.text(0.07, y, "\n".join(zeilen), **stil)
        if t.get_window_extent(renderer).x1 / fig.bbox.width <= rechts:
            break
        t.remove()
    return len(zeilen) * stil["fontsize"] * stil["linespacing"] / (fig.get_figheight() * 72)


def kastentext(fig, y1, marke, farbe, text, stil=TEXT):
    """Kasten mit Überschrift und Text, dessen Höhe sich nach dem Text richtet. Gibt die Unterkante zurück."""
    y0 = y1 - 0.037 - absatz(fig, y1 - 0.037, text, stil) - 0.010
    kasten(fig, y0, y1, marke, farbe)
    return y0


def kasten(fig, y0, y1, marke, farbe=GRAU):
    fig.patches.append(Rectangle((0.05, y0), 0.9, y1 - y0, transform=fig.transFigure, fc=KARTE, ec=RAND, lw=.8))
    fig.text(0.07, y1 - 0.013, marke, fontsize=8.5, weight="bold", color=PAPIER, va="top",
             bbox=dict(boxstyle="round,pad=0.3", fc=farbe, ec="none"))


def mit_eichung(zeilen, eichung, schluessel):
    """Hängt an jede Zeile der Zwillinge die passende Zeile der Primzahl-Eichung an."""
    tafel = {tuple(e[k] for k in schluessel): e for e in eichung}
    return [dict(tafel[tuple(z[k] for k in schluessel)], **z) for z in zeilen]


ZW = E["paare"]["2"]
HAUPT = mit_eichung(ZW["haupt"], E["eichung"]["haupt"], ("x",))
KLASSEN = mit_eichung(ZW["klassen"], E["eichung"]["klassen"], ("x", "fuehrer_von"))
SKALA = mit_eichung(ZW["skala"], E["eichung"]["skala"], ("x", "u_von"))
ENDE = HAUPT[-1]
X_MAX = ENDE["x"]
ZEHNER = [h for h in HAUPT if abs(math.log10(h["x"]) - round(math.log10(h["x"]))) < 1e-9]
if ENDE not in ZEHNER:                                   # der letzte Zählstand gehört immer in Tabelle und Kurven
    ZEHNER.append(ENDE)
N_CHAR = ENDE["charaktere"]
SIGMA0 = ENDE["gross_schaetzung"] / ENDE["gross_fehler"]
BLAETTER = []

# ---------------------------------------------------------------- Z1: die Vermutung
fig = plt.figure(figsize=A4_HOCH)
y = kastentext(fig, 0.885, "1  BEKANNT  ·  die Schlagseite der Primzahlen", GRUEN,
               "Das Quadrat einer ungeraden Primzahl hat immer Rest 1 mod 4: 9, 25, 49, 121, 169 … Ab 7² gibt es im "
               "360er-Raster nur sechs mögliche Reste (Blatt E7).\n"
               "Zählt man jede Primzahlpotenz mit ihrem natürlichen Gewicht, sind alle Spalten im Mittel ausgeglichen "
               "(unter unbewiesenen Standardannahmen). Die Quadrate belegen dabei Plätze; den echten Primzahlen fehlt dort "
               "im Mittel je Primzahlquadrat eine halbe Primzahl. Das ist die Tschebyschow-Schlagseite (1853).")
y -= 0.024
fig.text(0.05, y, "Fast-Zwillinge: links eine Primzahl, rechts das Quadrat einer Primzahl", fontsize=10.5, weight="bold", va="top")
ax = fig.add_axes([0.05, y - 0.102, 0.90, 0.082])
ax.set_xlim(0, 6)
ax.set_ylim(0, 1)
ax.axis("off")
for i, q in enumerate([3, 5, 7, 13, 19, 29]):
    x0 = i + 0.08
    ax.add_patch(Rectangle((x0, 0.30), 0.40, 0.62, fc=ROT, ec=TINTE, lw=.8))
    ax.add_patch(Rectangle((x0 + 0.40, 0.30), 0.40, 0.62, fc=GOLD, ec=TINTE, lw=.8))
    ax.text(x0 + 0.20, 0.61, str(q * q - 2), ha="center", va="center", fontsize=12, weight="bold", color=PAPIER)
    ax.text(x0 + 0.60, 0.61, str(q * q), ha="center", va="center", fontsize=12, weight="bold", color=TINTE)
    ax.text(x0 + 0.20, 0.12, "prim", ha="center", va="center", fontsize=8, color=ROT)
    ax.text(x0 + 0.60, 0.12, f"{q}²", ha="center", va="center", fontsize=8.5, color=TINTE)
fig.text(0.05, y - 0.108, "361 = 19² kennen wir schon: Es ist die Zahl, die im 360er-Raster die Diagonale erzeugt (Blatt E6).\n"
         "Die ersten drei Beispiele dienen der Anschauung. Gezählt und ausgewertet werden nur Paare über 100, also ab (167, 169).",
         fontsize=8.5, color=GRAU, va="top", linespacing=1.45)
y -= 0.150

oben = y
y -= 0.037
y -= absatz(fig, y,
            "Bei Zwillingspaaren (p, p+2) sollte dasselbe geschehen: Fast-Zwillinge (p, q²) belegen Plätze in den Spalten, "
            "in denen p+2 ein Quadrat sein kann.\n"
            "Genauer: Man nimmt ein Plus-Minus-Muster χ der Spalten aus der Familie von Blatt Z4 (reeller Charakter mit "
            "geradem Führer; Quadrate ohne gemeinsamen Teiler mit dem Führer bekommen ein Plus) und zählt für jedes "
            "Zwillingspaar über 100 das Zeichen von p+2.")
fig.text(0.5, y - 0.018, "Summe der Zeichen χ(p+2) über alle Zwillingspaare bis x   ≈   −½ · K(x)",
         ha="center", va="center", fontsize=12.5, weight="bold", color=ROT)
y -= 0.038
y -= absatz(fig, y,
            "K(x) = Anzahl der Primzahlen q ≥ 11, für die q² − 2 eine Primzahl ≤ x ist (Fast-Zwillinge über 100).\n"
            "Das „≈“ gilt im Mittel über viele Muster, solange das Muster grob ist im Vergleich zu x (Blatt Z2) – und nur "
            "für diese Familie: „Rest mod 3“ etwa gibt jedem Zwillingspaar über 3 ein Plus, weil p+2 dort immer Rest 1 hat.")
y -= 0.010
kasten(fig, y, oben, "2  DIE VERMUTUNG  ·  Quadratpartner", ROT)

y = kastentext(fig, y - 0.008, "3  WARUM EIN HALBES PAAR?", GRAU,
               "Das natürliche Gewicht einer Primzahl p ist log p. Ein Zwillingspaar (p, p+2) wiegt log p · log(p+2). "
               "Die Potenz q² zählt nur mit log q, genau der Hälfte von log(q²). Ein Fast-Zwilling (p, q²) wiegt deshalb halb "
               "so viel wie ein echtes Paar an derselben Stelle. Sind die Spalten nach Gewicht ausgeglichen, fehlt den "
               "echten Paaren dort im Mittel ein halbes Paar je Fast-Zwilling.\n"
               "Das ist eine Überschlagsrechnung, kein Beweis: Weder der Ausgleich nach Gewicht noch der Schritt vom Gewicht "
               "zur bloßen Anzahl ist für Paare bewiesen. Ob sie trägt, prüft der Test.")
y = kastentext(fig, y - 0.008, "4  EIN BEISPIEL ZUM NACHRECHNEN", BLAU,
               f"Muster „Rest mod 4“ bis {hoch10(X_MAX)}: {de(ENDE['paare'])} Zwillingspaare über 100, K = {de(ENDE['K_gross'])}. "
               f"Vorhersage: Minus liegt um {de(ENDE['K_gross'] / 2)} vorn. "
               f"Gezählt: {'Minus' if ENDE['wettlauf_mod4'] < 0 else 'Plus'} liegt um {de(abs(ENDE['wettlauf_mod4']))} vorn. "
               f"Das entscheidet nichts: Ein einzelnes Muster schwankt von selbst um etwa ±{de(math.sqrt(ENDE['paare']))} "
               f"(Wurzel aus der Zahl der Paare, Münzwurf-Modell). Erst der Mittelwert über {de(N_CHAR)} Muster drückt die "
               f"Schwankung weit genug, um {de(ENDE['K_gross'] / 2)} zu sehen.")
print(f"Z1 Unterkante {y:.3f}")
assert y > 0.06, f"Blatt Z1 läuft unten über ({y:.3f})"
kopf(fig, "Die Zwillings-Schlagseite", "Meiden Zwillingspaare die Spalten, in denen ein Quadrat ihr Partner sein könnte?",
     "VERMUTUNG",
     "Status: eigene Vermutung, entstanden aus Erkundung 3 der Nachlese (Blatt E9). Kein Beweis – nicht einmal,\n"
     "dass es unendlich viele Zwillingspaare gibt, ist bewiesen. Test: Blatt Z2. Gegenprobe: Blatt Z3. Einordnung: Blatt Z5.")
BLAETTER.append(("Z1_zwillings_schlagseite", fig))

# ---------------------------------------------------------------- Z2: der Test
fig = plt.figure(figsize=A4_HOCH)
ax = fig.add_axes([0.125, 0.655, 0.825, 0.22])
xs = [h["x"] for h in HAUPT]
# Korrektur vom 17.11.2026: Die Kontrolle war durch +K/2 geteilt, die rote Reihe durch −K/2. Ein Überschuss an Minus
# stand deshalb bei Rot über und bei Blau unter der Nulllinie. Jetzt teilen beide Reihen durch dieselbe Zahl −K/2.
ax.axhline(1, color=GOLD, lw=1.6, ls="--", zorder=1)
ax.axhline(0, color=GRAU, lw=.8, zorder=1)
ax.errorbar([x * 0.9 for x in xs], [h["C_mittel"] / h["C_vorhersage"] for h in HAUPT],
            yerr=[h["C_fehler"] / abs(h["C_vorhersage"]) for h in HAUPT], fmt="D", ms=4, color=GRAU, lw=.9, capsize=2,
            label="Eichung: alle Primzahlen (bekannte Schlagseite)")
ax.errorbar(xs, [h["gross_schaetzung"] / h["gross_vorhersage"] for h in HAUPT],
            yerr=[h["gross_fehler"] / abs(h["gross_vorhersage"]) for h in HAUPT], fmt="o", ms=5.5, color=ROT, lw=1.2, capsize=2.5,
            label="Zwillingspaare, Zeichen der größeren Zahl p+2", zorder=4)
ax.errorbar([x * 1.11 for x in xs], [h["klein_schaetzung"] / h["gross_vorhersage"] for h in HAUPT],
            yerr=[h["klein_fehler"] / abs(h["gross_vorhersage"]) for h in HAUPT], fmt="s", ms=4, color=BLAU, lw=.9, capsize=2,
            label="Kontrolle: Zeichen der kleineren Zahl p (Soll: 0)")
ax.set_xscale("log")
ax.set_ylim(-0.45, 1.75)
ax.set_xlabel("gezählt bis x", fontsize=9)
ax.set_ylabel("Messwert, geteilt durch −K/2\n(grau: durch −(π(√x) − 4)/2)", fontsize=8.5)
ax.tick_params(labelsize=8)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.012, 1.04, "Vorhersage", transform=ax.get_yaxis_transform(), fontsize=8, color=GOLD, va="bottom")
ax.legend(fontsize=7.8, frameon=False, loc="upper right", ncol=1)
ax.set_title(f"Mittel über {de(N_CHAR)} Muster mit Führer bis {hoch10(E['kopf_fuehrer'])}", fontsize=10, loc="left", pad=6)

# Tabelle
axt = fig.add_axes([0.06, 0.478, 0.88, 0.125])
axt.axis("off")
zeilen = [[hoch10(h["x"]), de(h["paare"]), de(h["K_gross"]), komma(h["gross_vorhersage"], 1),
           f"{komma(h['gross_schaetzung'], 1)} ± {komma(h['gross_fehler'], 1)}", komma(abs(h["gross_schaetzung"] / h["gross_fehler"]), 1),
           f"{komma(h['klein_schaetzung'], 1)} ± {komma(h['klein_fehler'], 1)}"] for h in ZEHNER]
tab = axt.table(cellText=zeilen, cellLoc="center", loc="center",
                colLabels=["x", "Zwillingspaare", "K(x)", "Vorhersage −K/2", "gemessen", "Abstand von 0 in σ", "Kontrolle"],
                colWidths=[0.07, 0.16, 0.08, 0.15, 0.20, 0.16, 0.18])
tab.auto_set_font_size(False)
tab.set_fontsize(8.3)
tab.scale(1, 1.42)
for (r, c), zelle in tab.get_celld().items():
    zelle.set_edgecolor(RAND)
    zelle.set_facecolor(HELL if r == 0 else KARTE)
    if r > 0 and c == 4:
        zelle.get_text().set_color(ROT)
        zelle.get_text().set_weight("bold")

# Skalierung
ax = fig.add_axes([0.125, 0.185, 0.825, 0.235])
ax.axhline(1, color=GOLD, lw=1.2, ls="--", zorder=1)
ax.axhline(0, color=GRAU, lw=.8, zorder=1)
ax.axvline(1, color=GRAU, lw=.8, ls=":", zorder=1)
for i, h in enumerate(ZEHNER):
    sk = [s for s in SKALA if s["x"] == h["x"] and s["u_bis"] <= 2.01]
    u = [(s["u_von"] + s["u_bis"]) / 2 for s in sk]
    letzte = i == len(ZEHNER) - 1
    ax.plot(u, [s["C_mittel"] / s["C_vorhersage"] for s in sk], color=GRAU, lw=1.6 if letzte else .7,
            alpha=1 if letzte else .45, marker="D" if letzte else None, ms=3,
            label="alle Primzahlen" if letzte else None)
    ax.plot(u, [s["klein_schaetzung"] / s["gross_vorhersage"] for s in sk], color=BLAU, lw=1.3 if letzte else .6,
            alpha=1 if letzte else .4, marker="s" if letzte else None, ms=3,
            label="Kontrolle (kleinere Zahl)" if letzte else None)
    ax.plot(u, [s["gross_schaetzung"] / s["gross_vorhersage"] for s in sk], color=ROT, lw=2.0 if letzte else .8,
            alpha=1 if letzte else .5, marker="o" if letzte else None, ms=4, zorder=4,
            label=f"Zwillingspaare bis {hoch10(h['x'])}" if letzte else None)
    if letzte:
        ax.fill_between(u, [(s["gross_schaetzung"] - s["gross_fehler"]) / s["gross_vorhersage"] for s in sk],
                        [(s["gross_schaetzung"] + s["gross_fehler"]) / s["gross_vorhersage"] for s in sk], color=ROT, alpha=.15, lw=0)
ax.set_xlim(0.15, 2.0)
ax.set_ylim(-0.75, 1.6)
ax.set_xlabel("Feinheit des Musters: Führer = x hoch u", fontsize=9)
ax.set_ylabel("Messwert, geteilt durch −K/2\n(grau: durch −(π(√x) − 4)/2)", fontsize=8.5)
ax.tick_params(labelsize=8)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=7.8, frameon=False, loc="upper right")
ax.text(0.20, -0.62, "grobe Muster: volle Schlagseite", fontsize=8, color=GRAU)
ax.text(1.32, -0.62, "sehr feine Muster: keine Schlagseite", fontsize=8, color=GRAU)
ax.set_title("Wie fein darf das Muster sein? (dünne Linien: frühere Zählstände)", fontsize=10, loc="left", pad=6)
kopf(fig, "Der Test", f"Zwillings-Schlagseite, gezählt bis {hoch10(X_MAX)}", "BEOBACHTUNG",
     "Oben: Rot und Blau sind durch dieselbe Zahl −K/2 geteilt. Rot liegt bei 1, wenn die Vermutung stimmt, und bei 0 ohne "
     "Schlagseite. Blau muss bei 0 liegen, Grau bei 1. Fehlerbalken Rot und Blau: eine Standardabweichung im Münzwurf-Modell "
     "(Blatt Z6); Grau: Streuung über die Muster. "
     + (f"Blau liegt zuletzt bei {komma(ENDE['klein_schaetzung'] / ENDE['gross_vorhersage'])}: Die Kontrolle neigt sich um "
        f"{komma(abs(ENDE['klein_schaetzung'] / ENDE['klein_fehler']), 1)} Standardabweichungen in die Richtung des Effekts "
        "(Blatt Z4, Punkt 4f). " if abs(ENDE["klein_schaetzung"] / ENDE["klein_fehler"]) > 1.5 else "")
     + "Unten: Der Führer misst, wie fein ein Muster ist (Rest mod 4 hat Führer 4). Grobe Muster zeigen die volle "
     "Schlagseite, bei Führer ≈ x kippt die Kurve, darüber verschwindet der Effekt. "
     "Korrigiert am 17.11.2026: Blau war durch +K/2 geteilt und stand deshalb mit falschem Vorzeichen im Bild.")
BLAETTER.append(("Z2_der_test", fig))

# ---------------------------------------------------------------- Z3: die Gegenprobe
CO, SE = E["paare"]["4"]["haupt"], E["paare"]["6"]["haupt"]
if CO and SE:
    fig = plt.figure(figsize=A4_HOCH)
    xg = CO[-1]["x"]                                     # größter Zählstand mit Cousins und Sechser-Paaren
    zw_g = next(h for h in HAUPT if h["x"] == xg)
    y = kastentext(fig, 0.885, "DIE IDEE  ·  eine Vorhersage, die schiefgehen kann", GRAU,
                   "Wenn wirklich die Quadrate die Plätze belegen, muss die Schlagseite davon abhängen, welche der beiden "
                   "Zahlen eines Paares überhaupt ein Primzahlquadrat sein kann. Das lässt sich im Kopf prüfen – und es fällt "
                   "für Zwillinge, Cousins (Abstand 4) und Sechser-Paare (Abstand 6) verschieden aus.\n"
                   "Die Regeln gelten für q > 3. Die einzigen Ausnahmen, (9, 11) und (5, 9), liegen unter 100 und werden nicht gezählt.")
    y -= 0.010
    ax = fig.add_axes([0.05, y - 0.185, 0.90, 0.185])
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis("off")

    def paar(ax, x0, y0, links, rechts, quadrat):
        for k, (zahl, ist_q) in enumerate(((links, quadrat == "l"), (rechts, quadrat == "r"))):
            ax.add_patch(Rectangle((x0 + 0.62 * k, y0), 0.62, 0.62, fc=GOLD if ist_q else ROT, ec=TINTE, lw=.8))
            ax.text(x0 + 0.62 * k + 0.31, y0 + 0.31, str(zahl), ha="center", va="center", fontsize=11, weight="bold",
                    color=TINTE if ist_q else PAPIER)

    zeilen = [("Zwillinge (p, p+2)", [(23, 25, "r")], "Nur die größere Zahl kann ein Quadrat sein.",
               "Die kleinere nicht: q² + 2 ist für q > 3 durch 3 teilbar."),
              ("Cousins (p, p+4)", [(25, 29, "l")], "Nur die kleinere Zahl kann ein Quadrat sein.",
               "Die größere nicht: q² − 4 = (q − 2) · (q + 2) zerfällt."),
              ("Sechser-Paare (p, p+6)", [(19, 25, "r"), (25, 31, "l")], "Beide Zahlen können ein Quadrat sein.",
               "Beispiele: 19 und 5², 5² und 31.")]
    for r, (name, paare, satz, grund) in enumerate(zeilen):
        y0 = 2.15 - r
        ax.text(0.0, y0 + 0.31, name, fontsize=10, weight="bold", va="center")
        for k, (l, rr, q) in enumerate(paare):
            paar(ax, 2.55 + 1.45 * k, y0, l, rr, q)
        ax.text(5.55, y0 + 0.47, satz, fontsize=9, va="center", weight="bold")
        ax.text(5.55, y0 + 0.13, grund, fontsize=8.5, va="center", color=GRAU)
    y -= 0.185 + 0.045

    # Messung beim größten gemeinsamen Zählstand
    ax = fig.add_axes([0.125, y - 0.215, 0.825, 0.215])
    gruppen = [("Zwillinge", zw_g), ("Cousins", CO[-1]), ("Sechser-Paare", SE[-1])]
    ax.axhline(0, color=GRAU, lw=.8)
    for g, (name, z) in enumerate(gruppen):
        for k, seite in enumerate(("klein", "gross")):
            xpos = 3 * g + k
            ax.plot([xpos - 0.33, xpos + 0.33], [z[f"{seite}_vorhersage"]] * 2, color=GOLD, lw=3.2, solid_capstyle="butt",
                    label="Vorhersage" if (g, k) == (0, 0) else None, zorder=2)
            ax.errorbar([xpos], [z[f"{seite}_schaetzung"]], yerr=[z[f"{seite}_fehler"]], fmt="o", ms=6, color=ROT, lw=1.3,
                        capsize=3, label="gemessen (± eine Standardabweichung)" if (g, k) == (0, 0) else None, zorder=4)
        ax.text(3 * g + 0.5, 1.03, name, transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=10, weight="bold")
    ax.set_xticks([3 * g + k for g in range(3) for k in range(2)])
    ax.set_xticklabels(["kleinere\nZahl", "größere\nZahl"] * 3, fontsize=8.5)
    ax.set_xlim(-0.8, 7.8)
    ax.set_ylabel("Schlagseite\n(negativ: Minus liegt vorn)", fontsize=8.5)
    ax.tick_params(labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2)
    y -= 0.215 + 0.085

    # Tabelle
    axt = fig.add_axes([0.06, y - 0.15, 0.88, 0.15])
    axt.axis("off")
    tz = []
    for name, z in gruppen:
        for seite, wort in (("klein", "kleinere Zahl"), ("gross", "größere Zahl")):
            k = z[f"K_{seite}"]
            tz.append([name, wort, de(z["paare"]), de(k), komma(z[f"{seite}_vorhersage"], 1) if k else "0",
                       f"{komma(z[f'{seite}_schaetzung'], 1)} ± {komma(z[f'{seite}_fehler'], 1)}",
                       komma(abs(z[f"{seite}_schaetzung"] / z[f"{seite}_fehler"]), 1)])
    tab = axt.table(cellText=tz, cellLoc="center", loc="center",
                    colLabels=["Paare", "Zeichen der", f"Anzahl bis {hoch10(xg)}", "Fast-Paare K", "Vorhersage −K/2", "gemessen", "Abstand von 0 in σ"],
                    colWidths=[0.14, 0.13, 0.15, 0.12, 0.15, 0.17, 0.16])
    tab.auto_set_font_size(False)
    tab.set_fontsize(8.3)
    tab.scale(1, 1.3)
    for (r, c), zelle in tab.get_celld().items():
        zelle.set_edgecolor(RAND)
        zelle.set_facecolor(HELL if r == 0 else KARTE)
        if r > 0 and c == 5:
            zelle.get_text().set_color(ROT)
            zelle.get_text().set_weight("bold")
    treffer = [abs(z[f"{s}_sigma_gegen_vorhersage"]) for _, z in gruppen for s in ("klein", "gross")]
    treffer.sort()
    if treffer[-1] > 1.5 >= treffer[-2]:
        urteil = (f"Fünf Messwerte liegen höchstens {komma(treffer[-2], 1)} Standardabweichungen (Münzwurf-Modell, Blatt Z6) neben ihrer Vorhersage, einer liegt "
                  f"{komma(treffer[-1], 1)} daneben (Blatt Z4, Punkt 4f). ")
    else:
        urteil = f"Die sechs Messwerte liegen höchstens {komma(treffer[-1], 1)} Standardabweichungen (Münzwurf-Modell, Blatt Z6) neben ihrer Vorhersage. "
    kopf(fig, "Die Gegenprobe", "Cousins und Sechser-Paare: Wer kann das Quadrat sein?", "BEOBACHTUNG",
         "Sechs Vorhersagen, zwei davon lauten „nichts“. " + urteil
         + f"Gezählt bis {hoch10(xg)}, Mittel über dieselben {de(N_CHAR)} Muster wie auf Blatt Z2, "
         "gleiche Auswertung. Sechser-Paare zählen auch dann, wenn zwischen p und p+6 noch eine Primzahl liegt.")
    BLAETTER.append(("Z3_die_gegenprobe", fig))

# ---------------------------------------------------------------- Z4: Laborprotokoll
fig = plt.figure(figsize=A4_HOCH)
drittel = ", ".join(f"{komma(ENDE[f'gross_schaetzung_psi{p}'], 0)} ± {komma(ENDE[f'gross_fehler_psi{p}'], 0)}" for p in ("-4", "8", "-8"))
pruef = E["pruefung"][-1]
gegenprobe = ""
if CO and SE:
    gegenprobe = f"Gegenprobe mit Cousins und Sechser-Paaren bis {hoch10(CO[-1]['x'])}: Blatt Z3."
kl = [k for k in KLASSEN if k["x"] == X_MAX]
streu_klein = min(kl, key=lambda k: int(k["fuehrer_von"][2:]))["gross_streuung"]
fein = [k for k in kl if k["fuehrer_von"] in ("1e6", "1e7")]         # Führer 10^6..10^7 und 10^7..10^8
u95 = next(s for s in SKALA if s["x"] == X_MAX and abs(s["u_von"] - 0.95) < 1e-6)


def vereint(zeilen, seite):
    """Fasst die Schätzungen getrennter Musterklassen zusammen (Gewicht 1/Fehler², das ist hier exakt)."""
    g = [1 / z[f"{seite}_fehler"] ** 2 for z in zeilen]
    return sum(w * z[f"{seite}_schaetzung"] for w, z in zip(g, zeilen)) / sum(g), 1 / math.sqrt(sum(g))


fein_gross, fein_klein = vereint(fein, "gross"), vereint(fein, "klein")
n_fein = sum(k["charaktere"] for k in fein)
sigma_kontrolle = ENDE["klein_schaetzung"] / ENDE["klein_fehler"]


def abschnitte(haupt, seite):
    """Zerlegt die aufsummierten Schätzungen in die Zuwächse der getrennten Zählabschnitte.

    Die Schätzung ist linear in den Zählungen und ihre Gewichte hängen nicht von x ab; deshalb ist der Zuwachs
    zwischen zwei Zählständen genau die Schätzung aus den Paaren dazwischen. Der Fehler des Zuwachses wird als
    Wurzel aus der Differenz der Fehlerquadrate angesetzt; das setzt unkorrelierte Abschnitte voraus (Münzwurf-Modell).
    """
    liste, lo, b0, f0, v0 = [], 0, 0.0, 0.0, 0.0
    for z in haupt:
        b, f, v = z[f"{seite}_schaetzung"], z[f"{seite}_fehler"], z[f"{seite}_vorhersage"]
        fehler = math.sqrt(f * f - f0 * f0)
        liste.append(dict(lo=lo, hi=z["x"], zuwachs=b - b0, fehler=fehler, vorhersage=v - v0,
                          z=(b - b0 - (v - v0)) / fehler, z0=(b - b0) / fehler))
        lo, b0, f0, v0 = z["x"], b, f, v
    return liste


AB_GROSS, AB_KLEIN = abschnitte(ZW["haupt"], "gross"), abschnitte(ZW["haupt"], "klein")
KONTROLLE_SERIE = 0                                      # so viele letzte Abschnitte hintereinander mit negativem Zuwachs
for a in reversed(AB_KLEIN):
    if a["zuwachs"] >= 0:
        break
    KONTROLLE_SERIE += 1

y = kastentext(fig, 0.885, "1  SO WURDE GEZÄHLT", GRAU,
               f"Ein C-Programm siebt bis {hoch10(X_MAX)} und sortiert jedes Zwillingspaar in eines von 8,4 Millionen Fächern: "
               "nach dem Rest von p+2 mod 8 und danach, ob p+2 Quadratrest ist mod 5, 7, 11, … , 83 (21 Primzahlen). "
               "Daraus liefert eine Walsh-Hadamard-Transformation 6,3 Millionen Zeichensummen auf einmal, "
               "eine je Muster mit Führer 4m oder 8m (m = Produkt verschiedener Primzahlen aus 5 … 83). Jedes dieser Muster "
               "wechselt schon mod 8 das Zeichen; ohne Quadrate sollten sich Plus und Minus deshalb ausgleichen "
               "(Hardy–Littlewood). Muster mit ungeradem Führer gehören nicht dazu.\n"
               f"Hauptauswertung: alle {de(N_CHAR)} Muster mit Führer bis {hoch10(E['kopf_fuehrer'])}. Diese Auswahl stand vor der ersten "
               "Auswertung fest; ein Zeitstempel von außen fehlt. Die Schätzformel (Entkopplung und Gewichte, Formeln F4.3 und F5.1) "
               "ersetzte nach einer ersten Auswertung bis 10¹¹ ein einfaches Mittel; die Zählstände 2·10¹¹ und 5·10¹¹ kamen danach.\n"
               "Dieselbe Maschine zählt die kleinere Zahl p, alle Primzahlen (Eichung) und die Paare mit Abstand 4 und 6.",
               stil=TEXT_ENG)

y = kastentext(fig, y - 0.005, "2  ERGEBNIS  ·  passt zur Vermutung" + (", eine Kontrolle auffällig" if abs(sigma_kontrolle) > 1.5 else ""), BLAU,
               f"Bis {hoch10(X_MAX)}: gemessen {komma(ENDE['gross_schaetzung'], 0)} ± {komma(ENDE['gross_fehler'], 0)}, vorhergesagt "
               f"−K/2 = {komma(ENDE['gross_vorhersage'], 0)}. Abstand von null: {komma(abs(SIGMA0), 1)} Standardabweichungen "
               "im Münzwurf-Modell; wie weit das trägt, steht auf Blatt Z6.\n"
               f"An allen {len(HAUPT)} Zählständen von {hoch10(HAUPT[0]['x'])} bis {hoch10(X_MAX)} liegt der Messwert höchstens "
               f"{komma(max(abs(h['gross_sigma_gegen_vorhersage']) for h in HAUPT), 1)} Standardabweichungen "
               "neben der Vorhersage (Zählstände nicht unabhängig; getrennte Abschnitte: Blatt Z6).\n"
               f"Drei getrennte Teilfamilien nach dem Muster mod 8 (dieselben Paare, also keine unabhängigen Versuche): {drittel}.\n"
               f"Kontrolle (kleinere Zahl): {komma(ENDE['klein_schaetzung'], 0)} ± {komma(ENDE['klein_fehler'], 0)}; erwartet ist 0. "
               f"Das sind {komma(abs(sigma_kontrolle), 1)} Standardabweichungen neben null (siehe\u00a04f).\n"
               f"Zweite Familie, nicht vorab festgelegt: die {de(n_fein)} feineren Muster mit Führer 10⁶ bis 10⁸. Größere Zahl "
               f"{komma(fein_gross[0], 0)} ± {komma(fein_gross[1], 0)}: {komma(abs(fein_gross[0] / fein_gross[1]), 1)} "
               f"Standardabweichungen neben null, {komma(abs((fein_gross[0] - ENDE['gross_vorhersage']) / fein_gross[1]), 1)} neben der "
               f"Vorhersage; Kontrolle {komma(fein_klein[0], 0)} ± {komma(fein_klein[1], 0)}.\n"
               f"Eichung (alle Primzahlen über 100): {komma(ENDE['C_mittel'], 0)} ± {komma(ENDE['C_fehler'], 0)}; erwartet ist "
               f"−(π(√x) − 4)/2 = {komma(ENDE['C_vorhersage'], 0)}.\n"
               + gegenprobe,
               stil=TEXT_ENG)

y = kastentext(fig, y - 0.005, "3  GEGENCHECKS", GRUEN,
               f"π({hoch10(pruef['x'])}) = {de(pruef['primzahlen'])} und {de(pruef['zwillingspaare'])} Zwillingspaare stimmen mit den "
               "bekannten Werten überein, ebenso alle Zehnerpotenzen davor"
               + (f" und die Zwillingszahl bei {hoch10(E['zwillinge_geprueft'][-1])} (Tabelle von Nicely, Quelle e)" if E["zwillinge_geprueft"][-1] > pruef["x"] else "")
               + ". "
               f"Der Wettlauf mod 4 stimmt an {len(E['sahoo_geprueft'])} Stellen mit der Tabelle von Sahoo überein (Blatt Z5, Quelle a).\n"
               "Die Zeichensummen hängen zusammen, weil p+2 nie den Rest 2 mod r hat (r prim); gerechnet wird deshalb mit "
               "entkoppelten Mustern. Bei den gröbsten Mustern (Führer unter 1000) "
               f"streuen Zwillinge nur etwa {komma(streu_klein, 1)}-mal so stark wie Münzwürfe (Varianz). Das spricht dagegen, dass "
               "die Fehler der einzelnen Muster zu klein angesetzt sind. Ob die Muster gemeinsam schwanken, misst es nicht.",
               stil=TEXT_ENG)

y = kastentext(fig, y - 0.005, "4  WAS OFFEN IST", ROT,
               "a) Kein Beweis und kein Fachurteil. Die Herleitung auf Blatt Z1 ist ein Plausibilitätsargument.\n"
               "b) Bei Führer ≈ x kippt die Kurve (Blatt Z2). Für Primzahlen ist ein solcher Übergang bekannt (Blatt Z5, eigene "
               "Lesart). Für Zwillinge gibt es keine Theorie: Ihre Kurve steht bei Führer ≈ x hoch 0,95 … 1,05 bei "
               f"{komma(u95['gross_schaetzung'] / u95['gross_vorhersage'])} statt {komma(u95['C_mittel'] / u95['C_vorhersage'])}, "
               "und auch die Kontrolle schlägt dort aus.\n"
               "c) Warum streuen Zwillinge bei groben Mustern weniger als Münzwürfe, und nach welchem Gesetz?\n"
               "d) Gilt dasselbe für größere Abstände, für Drillinge und für Paare wie (p, 2p+1)?\n"
               "e) Bei einem einzelnen Muster ist der vorhergesagte Effekt bisher viel kleiner als die Schwankung (Blatt Z1).\n"
               + (f"f) Die Kontrolle der Hauptauswertung liegt {komma(abs(sigma_kontrolle), 1)} Standardabweichungen unter null; "
                  f"in den letzten {KONTROLLE_SERIE} getrennten Zählabschnitten war ihr Zuwachs jedes Mal negativ (Blatt Z6). Die zweite, "
                  "größere Familie zeigt es nicht. Zufall ist die naheliegende Erklärung, sicher ist sie nicht.\n"
                  if abs(sigma_kontrolle) > 1.5 else
                  "f) Die Kontrolle der Hauptauswertung liegt innerhalb der erwarteten Schwankung um null.\n")
               + "g) Die Auswertung gibt jedem Quadrat ein Plus; teilt q den Führer, wäre null richtig. Das betrifft nur q ≤ 83 "
               "und verschiebt die Vorhersage um weniger als 1.",
               stil=TEXT_ENG)
print(f"Z4 Unterkante {y:.3f}")
assert y > 0.058, f"Blatt Z4 läuft unten über ({y:.3f})"
kopf(fig, "Laborprotokoll 2", f"Zwillings-Schlagseite · gezählt bis {hoch10(X_MAX)}", "LABOR",
     "Status ehrlich lesen: starke Zahlen für eine eigene Vermutung, mehr nicht.\n"
     "Nächster sinnvoller Schritt wäre ein Urteil von jemandem aus der analytischen Zahlentheorie.")
BLAETTER.append(("Z4_laborprotokoll_2", fig))

# ---------------------------------------------------------------- Z5: Einordnung und Quellen
fig = plt.figure(figsize=A4_HOCH)
y = kastentext(fig, 0.885, "1  WAS BEKANNT IST", GRUEN,
               "Die Schlagseite der Primzahlen und ihre Erklärung durch Primzahlquadrate: beobachtet von Tschebyschow 1853, "
               "Theorie unter Annahmen bei Rubinstein und Sarnak (Quelle c). Darauf beruht die Eichung.\n"
               "Quadrate korrigieren auch Zählungen von Primzahl-Paaren: Granville zieht bei Goldbach-Summen p + q = 2N die "
               "Lösungen von p + q² = 2N ab (Quelle d). Das ist derselbe Grundgedanke wie auf Blatt Z1, aber für Summen statt "
               "für Paare mit festem Abstand, und ohne Spalten.\n"
               "Zwillinge mod 4: Sahoo meldet die Schlagseite bis 10¹⁰, ohne Erklärung und ohne Formel (Quelle a). Lemann stellt "
               "die Frage für mod 8 bis 10⁷ und nennt das Ergebnis nicht schlüssig (Quelle b).\n"
               "Der Übergang bei Führer ≈ x: Für Primzahlen kennt die Fachliteratur einen Phasenübergang bei den Nullstellen "
               "quadratischer L-Funktionen (Quellen f und g). Dass er unserer Kurve auf Blatt Z2 entspricht, ist eine eigene "
               "Lesart und nicht von jemandem vom Fach geprüft.")
y = kastentext(fig, y - 0.007, "2  WAS DREI SUCHRUNDEN NICHT GEFUNDEN HABEN", ROT,
               "a) die Formel „Summe der Zeichen ≈ −K/2“ für Paare (p, p+h) mit K = Zahl der Quadratpartner\n"
               "b) den Rollentausch zwischen Zwillingen, Cousins und Sechser-Paaren als Test (Blatt Z3)\n"
               "c) eine Übergangskurve für Paare (Blatt Z2 unten)\n"
               "Nicht gefunden heißt nicht neu. Die Suche lief über frei zugängliche Quellen und kann Arbeiten übersehen haben. "
               "Wer in der analytischen Zahlentheorie arbeitet, könnte die Formel für eine naheliegende Folgerung halten.",
               stil=TEXT_ENG)
y = kastentext(fig, y - 0.007, "3  WOMIT ES WEITERGEHEN KANN", BLAU,
               "a) Fachurteil einholen: die Vermutung mit den Zahlen von Blatt Z2, Z3 und Z6 jemandem vom Fach vorlegen.\n"
               "b) Die Übergangskurve fein vermessen. Für einzelne Primzahlen heißen solche Kurven „Murmurationen“ und sind "
               "ein junges Forschungsthema (Quelle h, 2023). Für Primzahlpaare gibt es keine L-Funktion, die eine Kurve "
               "vorhersagt – dort zählt jede saubere Messung.\n"
               "c) Weitere Muster prüfen: Drillinge, größere Abstände, Paare wie (p, 2p+1).",
               stil=TEXT_ENG)
y = kastentext(fig, y - 0.007, "QUELLEN", GRAU,
               "a) Sahoo: On twin prime distribution and associated biases (2021) – arxiv.org/abs/2111.09053\n"
               "b) Lemann: Counting Twin Primes in Residue Classes (2006) – cs.earlham.edu/~lemanal/papers/twinp-paper.pdf\n"
               "c) Rubinstein, Sarnak: Chebyshev's bias (1994) – Experimental Mathematics 3 –\n"
               "     projecteuclid.org/journals/experimental-mathematics/volume-3/issue-3/Chebyshevs-bias/em/1048515870.full\n"
               "d) Granville: Refinements of Goldbach's conjecture, and the generalized Riemann hypothesis (2007) –\n"
               "     doi.org/10.7169/facm/1229618748\n"
               "e) Nicely: Enumeration to 1e14 of the twin primes and Brun's constant – oeis.org/A001359/a001359.pdf\n"
               "f) Özlük, Snyder: On the distribution of the nontrivial zeros of quadratic L-functions close to the real axis (1999) –\n"
               "     doi.org/10.4064/aa-91-3-209-228\n"
               "g) Fiorilli, Parks, Södergren: Low-lying zeros of quadratic Dirichlet L-functions (2016) – arxiv.org/abs/1601.06833\n"
               "h) Lee, Oliver, Pozdnyakov: Murmurations of Dirichlet characters (2023) – arxiv.org/abs/2307.00256",
               QUELLTEXT)
y = kastentext(fig, y - 0.008, "4  STAND DER PRÜFUNG VON AUSSEN", GRUEN,
               "Ein Prüfbericht vom 17.11.2026 (ChatGPT, nur anhand der PDFs) nennt als unabhängig nachgezählt: die Fast-Paar-Zahlen K "
               "auf Blatt Z2 und Z3, die Familiengrößen 6.222 und 36.432 und den Wettlauf mod 4 bis 10⁸. Nicht nachgerechnet sind dort "
               "der Sieblauf über 10⁸ hinaus und die Fehlerrechnung (dazu Blatt Z6). Einstufung: Hypothese mit berichteter Messung, "
               "von außen erst teilweise nachvollzogen.",
               stil=TEXT_ENG)
print(f"Z5 Unterkante {y:.3f}")
assert y > 0.058, f"Blatt Z5 läuft unten über ({y:.3f})"
kopf(fig, "Einordnung und Quellen", "Was bekannt ist, was wir nicht gefunden haben, wie es weitergehen kann", "LABOR",
     "Gelesen: a, b und d an den zitierten Stellen, e als Tabelle, von c, g und h die Zusammenfassung.\n"
     "Quelle f ist nur über ihre Wiedergabe in späteren Arbeiten (unter anderem g) belegt, nicht über den Aufsatz selbst.")
BLAETTER.append(("Z5_einordnung_und_quellen", fig))

# ---------------------------------------------------------------- Z6: die Fehlerrechnung auf dem Prüfstand
fig = plt.figure(figsize=A4_HOCH)
faelle = [("Zwillinge", "2", "gross", "größere"), ("Zwillinge", "2", "klein", "kleinere"),
          ("Cousins", "4", "klein", "kleinere"), ("Cousins", "4", "gross", "größere"),
          ("Sechser-Paare", "6", "klein", "kleinere"), ("Sechser-Paare", "6", "gross", "größere")]
faelle = [(name, seite, wort, abschnitte(E["paare"][h]["haupt"], seite)) for name, h, seite, wort in faelle if E["paare"][h]["haupt"]]
alle_z = [a["z"] for _, _, _, ab in faelle for a in ab]
chi_gross = sum(a["z"] ** 2 for a in AB_GROSS)
negativ_gross = sum(1 for a in AB_GROSS if a["zuwachs"] < 0)
negativ_klein = sum(1 for a in AB_KLEIN if a["zuwachs"] < 0)
y = kastentext(fig, 0.885, "1  WORAUF DIE FEHLERANGABE BERUHT", GRAU,
               f"Die Angabe „{komma(abs(SIGMA0), 1)} Standardabweichungen“ ist der Quotient {komma(abs(ENDE['gross_schaetzung']), 0)} / "
               f"{komma(ENDE['gross_fehler'], 0)}. Die {komma(ENDE['gross_fehler'], 0)} sind nicht gemessen, sondern folgen aus einer "
               "Annahme: Ohne Schlagseite fällt jedes Paar wie ein Münzwurf in eine der erlaubten Spalten, unabhängig von allen "
               "anderen. Dann schwankt jedes entkoppelte Muster um die Wurzel aus der Zahl der Paare. Entkoppelt heißt hier "
               "unkorreliert, nicht unabhängig. Schwanken alle Muster gemeinsam, ist die Angabe zu klein. Die Probe unten prüft das nur zum Teil.")
y -= 0.012
fig.text(0.05, y, f"Probe: {len(AB_GROSS)} getrennte Zählabschnitte, Zwillingspaare, Mittel über {de(N_CHAR)} Muster",
         fontsize=10.5, weight="bold", va="top")
hoehe = 0.0150 * (len(AB_GROSS) + 1)
axt = fig.add_axes([0.05, y - 0.024 - hoehe, 0.90, hoehe])
axt.axis("off")
tz = [[("0" if a["lo"] == 0 else hoch10(a["lo"])) + " bis " + hoch10(a["hi"]),
       f"{komma(a['zuwachs'], 1)} ± {komma(a['fehler'], 1)}", komma(a["vorhersage"], 1), pm1(a["z"]),
       f"{komma(k['zuwachs'], 1)} ± {komma(k['fehler'], 1)}", pm1(k["z"])] for a, k in zip(AB_GROSS, AB_KLEIN)]
tab = axt.table(cellText=tz, cellLoc="center", bbox=[0, 0, 1, 1],
                colLabels=["Zählabschnitt", "größere Zahl: Zuwachs", "Vorhersage", "Abweichung in σ", "Kontrolle: Zuwachs", "Abweichung in σ"],
                colWidths=[0.19, 0.20, 0.13, 0.14, 0.20, 0.14])
tab.auto_set_font_size(False)
tab.set_fontsize(8.1)
for (r, c), zelle in tab.get_celld().items():
    zelle.set_edgecolor(RAND)
    zelle.set_facecolor(HELL if r == 0 else KARTE)
    if r > 0 and c == 1:
        zelle.get_text().set_color(ROT)
y -= 0.024 + hoehe + 0.015
fig.text(0.05, y, "Alle sechs Fälle von Blatt Z3", fontsize=10.5, weight="bold", va="top")
hoehe = 0.0150 * (len(faelle) + 1.7)
axt = fig.add_axes([0.05, y - 0.024 - hoehe, 0.90, hoehe])
axt.axis("off")
tz = [[name, wort + " Zahl", str(len(ab)), f"{sum(1 for a in ab if a['zuwachs'] < 0)} von {len(ab)}",
       komma(sum(a["z"] ** 2 for a in ab), 1), komma(sum(a["z0"] ** 2 for a in ab), 1),
       "Schlagseite" if any(a["vorhersage"] != 0 for a in ab) else "null"] for name, seite, wort, ab in faelle]
tab = axt.table(cellText=tz, cellLoc="center", bbox=[0, 0, 1, 1],
                colLabels=["Paare", "Zeichen der", "Abschnitte", "Zuwachs negativ", "Quadratsumme\ngegen Vorhersage",
                           "Quadratsumme\ngegen null", "vorhergesagt"],
                colWidths=[0.15, 0.15, 0.11, 0.15, 0.16, 0.14, 0.14])
tab.auto_set_font_size(False)
tab.set_fontsize(8.1)
for (r, c), zelle in tab.get_celld().items():
    zelle.set_edgecolor(RAND)
    zelle.set_facecolor(HELL if r == 0 else KARTE)
    if r == 0:
        zelle.set_height(zelle.get_height() * 1.7)
y -= 0.024 + hoehe + 0.015
y = kastentext(fig, y, "2  WAS DIE PROBE ZEIGT – UND WAS NICHT", BLAU,
               f"Vorzeichen: Bei der größeren Zwillingszahl ist der Zuwachs in {negativ_gross} von {len(AB_GROSS)} Abschnitten negativ. "
               + (f"Wären die {len(AB_GROSS)} Vorzeichen unabhängig und Plus und Minus ohne Effekt gleich wahrscheinlich, käme das in "
                  f"1 von {de(2 ** len(AB_GROSS))} Fällen vor. " if negativ_gross == len(AB_GROSS) else "")
               + "Beides ist angenommen, nicht nachgewiesen: Getrennte Abschnitte garantieren keine Unabhängigkeit. "
               "Die Probe braucht kein Modell der Fehlergrößen, wohl aber dieses Modell der Vorzeichen.\n"
               "Quadratsumme: „Abweichung in σ“ ist (Zuwachs − Vorhersage) / Fehler. Passen die angenommenen Fehlergrößen, liegt die "
               f"Summe der Quadrate nahe der Zahl der Abschnitte. Gemessen: {komma(chi_gross, 1)} bei {len(AB_GROSS)} Abschnitten. "
               f"Das passt zusammen, mehr folgt daraus nicht. Über alle sechs Fälle: {komma(sum(z * z for z in alle_z), 1)} bei "
               f"{len(alle_z)} Werten. Weil die Fälle zusammenhängen, sagt diese Zahl nicht, ob die Fehler zu groß oder zu klein "
               "angesetzt sind.\n"
               f"Kontrolle: {negativ_klein} von {len(AB_KLEIN)} Zuwächsen negativ, die letzten {KONTROLLE_SERIE} alle. Jeder einzelne ist "
               f"unauffällig (höchstens {komma(max(abs(a['z']) for a in AB_KLEIN), 1)} σ); zusammen ergeben sie die "
               f"{komma(sigma_kontrolle, 1)} σ von Blatt Z4.\n"
               "Grenzen: Es sind wenige Abschnitte, und sie sind sehr verschieden groß. Ihre Fehler stammen aus demselben "
               "Münzwurf-Modell wie die Gesamtangabe. Die Abschnittsprüfung liefert einen zusätzlichen Konsistenzcheck für die "
               "angenommenen Fehlergrößen. Sie ersetzt keine unabhängige Prüfung des Zufallsmodells, der Gewichte und der "
               f"Kovarianzen. Die Angabe von {komma(abs(SIGMA0), 1)} Standardabweichungen bleibt modellabhängig. Ein anderer Grund "
               "für dieselbe Schlagseite wäre so ebenfalls nicht zu erkennen.",
               stil=TEXT_ENG)
print(f"Z6 Unterkante {y:.3f}")
assert y > 0.068, f"Blatt Z6 läuft unten über ({y:.3f})"
kopf(fig, "Die Fehlerrechnung auf dem Prüfstand", "Was sind „10,3 Standardabweichungen“ wert?", "LABOR",
     "Zuwachs = Messwert aus den Paaren eines Zählabschnitts allein, gerechnet als Differenz zweier Zählstände. Sein Fehler ist "
     "die Wurzel aus der Differenz der Fehlerquadrate. Das gilt nur, wenn getrennte Abschnitte unkorreliert schwanken (im "
     "Münzwurf-Modell erfüllt); sonst kämen Kovarianzen hinzu.")
BLAETTER.append(("Z6_fehlerrechnung_auf_dem_pruefstand", fig))

with PdfPages(os.path.join(AUS, "Versuch-2_Zwillings-Schlagseite.pdf")) as pdf:
    for name, f in BLAETTER:
        deutsche_achsen(f)
        f.savefig(os.path.join(AUS, "blaetter", f"{name}.png"), dpi=200)
        pdf.savefig(f)
        plt.close(f)
print(f"OK – {len(BLAETTER)} Blätter bis {X_MAX:.0e}")
