#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cousins und Sechser-Paare bis 5·10^11: Tabellen aus der erweiterten Auswertung
==============================================================================

Liest ausgabe/quadratpartner/paare_bis_5e11/ergebnis.json (erzeugt von
"python3 quadratpartner_auswerten.py ROHDATENORDNER 5e11 ausgabe/quadratpartner/paare_bis_5e11")
und schreibt ergebnis.md und abschnitte.csv in denselben Ordner.

Festlegungen stehen in vorhersage.md im selben Ordner (vor der Auswertung geschrieben). Geprüft wird hier, dass
  - die Zwillinge und alle Werte bis 2·10^11 mit dem Stand der Blätter (daten/ergebnis.json) übereinstimmen,
  - die Vorhersagen -K/2 mit vorhersage.md übereinstimmen.
"""
import json
import math
import os

from zahlenformat import deutsch


def komma(wert, stellen):
    """1234.56 -> '1.234,6' (Tabellen: Tausenderpunkt immer)."""
    text = f"{wert:.{stellen}f}"
    return deutsch(text.lstrip("-") if float(text) == 0 else text)   # kein "−0,0"


def zahl(n):
    return deutsch(str(n))

HIER = os.path.dirname(os.path.abspath(__file__))
ORDNER = os.path.join(HIER, "ausgabe", "quadratpartner", "paare_bis_5e11")
with open(os.path.join(ORDNER, "ergebnis.json"), encoding="utf-8") as f:
    NEU = json.load(f)
with open(os.path.join(HIER, "ausgabe", "quadratpartner", "daten", "ergebnis.json"), encoding="utf-8") as f:
    ALT = json.load(f)

# Der Stand der Blätter muss unverändert herauskommen: Zwillinge ganz, Cousins und Sechser-Paare bis 2·10^11.
for h in "246":
    alt, neu = ALT["paare"][h]["haupt"], NEU["paare"][h]["haupt"]
    assert neu[:len(alt)] == alt, f"h = {h}: die erweiterte Auswertung weicht vom Stand der Blätter ab"
    assert len(neu) == 12 and neu[-1]["x"] == 5 * 10 ** 11
assert NEU["eichung"] == ALT["eichung"]

K_FEST = {("4", "gross"): (0, 0), ("4", "klein"): (3547, 5194), ("6", "gross"): (4090, 6026), ("6", "klein"): (2553, 3728)}
NAME = {"2": "Zwillinge", "4": "Cousins", "6": "Sechser-Paare"}
SEITE = {"gross": "größere Zahl", "klein": "kleinere Zahl"}


def abschnitte(haupt, seite):
    """Zuwächse der getrennten Zählabschnitte wie in F5.6 (quadratpartner_blaetter.py, Funktion abschnitte)."""
    liste, lo, b0, f0, v0 = [], 0, 0.0, 0.0, 0.0
    for z in haupt:
        b, f, v = z[f"{seite}_schaetzung"], z[f"{seite}_fehler"], z[f"{seite}_vorhersage"]
        fehler = math.sqrt(f * f - f0 * f0)
        liste.append(dict(lo=lo, hi=z["x"], zuwachs=b - b0, fehler=fehler, vorhersage=v - v0,
                          z=(b - b0 - (v - v0)) / fehler, z0=(b - b0) / fehler))
        lo, b0, f0, v0 = z["x"], b, f, v
    return liste


zeilen, csv = [], ["h;seite;von;bis;zuwachs;fehler;vorhersage;z_gegen_vorhersage;z_gegen_null"]
for h in "46":
    haupt = NEU["paare"][h]["haupt"]
    letzte, vorletzte = haupt[-1], haupt[-2]
    assert vorletzte["x"] == 2 * 10 ** 11
    for seite in ("gross", "klein"):
        assert (vorletzte[f"K_{seite}"], letzte[f"K_{seite}"]) == K_FEST[h, seite], "K weicht von vorhersage.md ab"
        ab = abschnitte(haupt, seite)
        for a in ab:
            csv.append(";".join([h, seite, str(a["lo"]), str(a["hi"])] + [f"{a[k]:.6g}" for k in ("zuwachs", "fehler", "vorhersage", "z", "z0")]))
        zeilen.append(dict(h=h, seite=seite, letzte=letzte, neu=ab[-1], ab=ab,
                           q=sum(a["z"] ** 2 for a in ab), q0=sum(a["z0"] ** 2 for a in ab),
                           negativ=sum(a["zuwachs"] < 0 for a in ab)))

text = ["# Cousins und Sechser-Paare bis 5·10¹¹: Ergebnis", "",
        "Hauptfamilie (Führer bis 10⁶, 6.222 Muster), gewichteter Messwert F5.1, Fehler im Münzwurf-Modell (F5.2).",
        "Festlegungen: `vorhersage.md`. Erzeugt von `paare_bis_5e11.py` aus `ergebnis.json` in diesem Ordner.", "",
        "## Stand bis 5·10¹¹", "",
        "| Fall | Paare über 100 | K | Vorhersage −K/2 | gemessen | Fehler | neben der Vorhersage | neben null | Streuung |",
        "|---|---|---|---|---|---|---|---|---|"]
for z in zeilen:
    l, s = z["letzte"], z["seite"]
    text.append(f"| {NAME[z['h']]}, {SEITE[s]} | {zahl(l['paare'])} | {zahl(l[f'K_{s}'])} | {komma(l[f'{s}_vorhersage'], 1)} | "
                f"{komma(l[f'{s}_schaetzung'], 1)} | {komma(l[f'{s}_fehler'], 1)} | {komma(l[f'{s}_sigma_gegen_vorhersage'], 1)} σ | "
                f"{komma(l[f'{s}_sigma_gegen_null'], 1)} σ | {komma(l[f'{s}_streuung'], 3)} |")
text += ["", "## Nur der neue Abschnitt von 2·10¹¹ bis 5·10¹¹", "",
         "| Fall | Vorhersage für den Zuwachs | gemessener Zuwachs | Fehler | neben der Vorhersage | neben null |", "|---|---|---|---|---|---|"]
for z in zeilen:
    a = z["neu"]
    text.append(f"| {NAME[z['h']]}, {SEITE[z['seite']]} | {komma(a['vorhersage'], 1)} | {komma(a['zuwachs'], 1)} | {komma(a['fehler'], 1)} | "
                f"{komma(a['z'], 1)} σ | {komma(a['z0'], 1)} σ |")
text += ["", "## Alle 12 Zählabschnitte", "",
         "| Fall | negative Zuwächse | Quadratsumme gegen die Vorhersage | Quadratsumme gegen null |", "|---|---|---|---|"]
for z in zeilen:
    text.append(f"| {NAME[z['h']]}, {SEITE[z['seite']]} | {z['negativ']} von {len(z['ab'])} | {komma(z['q'], 1)} | {komma(z['q0'], 1)} |")
text += ["", "## Die drei Teilfamilien bis 5·10¹¹ (nach dem Muster mod 8)", "",
         "| Fall | ψ = −4 | ψ = 8 | ψ = −8 |", "|---|---|---|---|"]
for z in zeilen:
    l, s = z["letzte"], z["seite"]
    text.append(f"| {NAME[z['h']]}, {SEITE[s]} | " + " | ".join(
        f"{komma(l[f'{s}_schaetzung_psi{p}'], 0)} ± {komma(l[f'{s}_fehler_psi{p}'], 0)}" for p in ("-4", "8", "-8")) + " |")
# ---------------------------------------------------------------- Gegenprobe aus den beigelegten Dateien
# Ausgaben des zweiten Siebs (zwei Abschnitte) gegen die Zeichensummen aus den Fächern: Für jedes der 33 Muster muss
# Abschnitt a + Abschnitt b = Zeichensumme bis 5·10^11 minus Zeichensumme bis 2·10^11 sein, für beide Zahlen des Paares.
import numpy as np

Z = np.load(os.path.join(ORDNER, "zeichensummen.npz"))
L21 = [int(l) for l in Z["primzahlen_L"]]
platz = {(int(p), int(m)): i for i, (p, m) in enumerate(zip(Z["psi"], Z["maske"]))}
sieb = {}
for datei in ("gegencheck_2e11_bis_3.5e11.txt", "gegencheck_3.5e11_bis_5e11.txt"):
    with open(os.path.join(ORDNER, datei), encoding="utf-8") as f:
        for zeile in f:
            t = zeile.split()
            if t[0] == "S":
                h, psi, m, gross, klein = map(int, t[1:])
                alt = sieb.get((h, psi, m), (0, 0))
                sieb[h, psi, m] = (alt[0] + gross, alt[1] + klein)
verglichen = 0
for (h, psi, m), (gross, klein) in sieb.items():
    i = platz[psi, sum(1 << j for j, l in enumerate(L21) if m % l == 0)]
    x = [int(v) for v in Z[f"h{h}_x"]]
    a, b = x.index(2 * 10 ** 11), x.index(5 * 10 ** 11)
    for seite, wert in (("gross", gross), ("klein", klein)):
        T = Z[f"h{h}_T_{seite}"]
        assert int(T[b, i]) - int(T[a, i]) == wert, f"h = {h}, psi = {psi}, m = {m}, {seite}: Fächer und zweites Sieb verschieden"
        verglichen += 1
assert verglichen == 198
# Die Zeichensummen der Hauptfamilie müssen außerdem die Messwerte oben ergeben; das prüft formeln_pruefen.py für die Zwillinge,
# hier genügt der Vergleich der Paarzahlen mit ergebnis.json.
for h in "46":
    assert [int(v) for v in Z[f"h{h}_paare"]] == [z["paare"] for z in NEU["paare"][h]["haupt"]]

gross4, klein4 = zeilen[0], zeilen[1]
assert abs(gross4["letzte"]["gross_sigma_gegen_null"]) < 2 and abs(gross4["neu"]["z0"]) < 2      # Lesart aus vorhersage.md
text += ["", "## Lesart", "",
         "- Größere Cousin-Zahl: bleibt bei null (weniger als 2 Standardabweichungen im Münzwurf-Modell, bis 5·10¹¹ und im "
         "neuen Abschnitt allein). Bewiesen ist nur K = 0: q² − 4 = (q − 2)(q + 2) ist für q > 3 nie prim (q = 3 gibt 5, "
         "das liegt unter 100). Vorhergesagt ist damit ein Mittel von null, kein Messwert von genau null.",
         "- Die drei übrigen Fälle liegen bis 5·10¹¹ jeweils weniger als 1,2 Standardabweichungen neben der Vorhersage.",
         "- Der neue Abschnitt allein trennt nur die kleinere Cousin-Zahl deutlich von null. Bei den Sechser-Paaren ist er "
         "mit der Vorhersage vereinbar, entscheidet aber für sich genommen wenig.",
         "- Alle Angaben in Standardabweichungen gelten im Münzwurf-Modell (F4.1). Die vier Fälle sind untereinander und mit "
         "den Zwillingen nicht unabhängig: Es sind dieselben Primzahlen.",
         "- Kein Beweis. Die Werte bis 2·10¹¹ waren vorher bekannt; neu ist nur der Abschnitt darüber.",
         "", "## Gegenprobe der Zähldaten", "",
         "Vor dem Lesen der Ergebnisse hat `gegencheck_paare.c` (zweites Sieb, Kronecker-Symbol direkt aus einer Tafel) die "
         "Abschnitte von 2·10¹¹ bis 3,5·10¹¹ und von 3,5·10¹¹ bis 5·10¹¹ neu gezählt. `gegencheck_paare.py` vergleicht mit den "
         "Fächern von `quadratpartner.c`: 6 Paarzahlen und 396 Zeichensummen (je Abschnitt 33 Muster, drei Abstände, größere "
         "und kleinere Zahl) stimmen Zahl für Zahl überein. Die Ausgaben des zweiten Siebs liegen in diesem Ordner.",
         f"Aus den beigelegten Dateien nachrechenbar (dieses Programm tut es): Für alle 33 Muster und alle drei Abstände ist die Summe "
         f"der beiden Sieb-Ausgaben gleich dem Zuwachs der Zeichensummen in `zeichensummen.npz` zwischen 2·10¹¹ und 5·10¹¹ "
         f"({verglichen} Vergleiche). Das zeigt, dass die Dateien zueinander passen. Unabhängig bestätigt wird die Zählung erst, wenn "
         "jemand `gegencheck_paare.c` selbst laufen lässt (etwa 10 Minuten je Abschnitt).",
         "Die erweiterte Auswertung gibt die Zwillinge und alle Werte bis 2·10¹¹ unverändert wieder (hier geprüft).", ""]
with open(os.path.join(ORDNER, "ergebnis.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text))
with open(os.path.join(ORDNER, "abschnitte.csv"), "w", encoding="utf-8") as f:
    f.write("\n".join(csv) + "\n")
print("\n".join(text))
