#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 5 der Primzahlen-Pinnwand: Folgeprobe zum Übergang – Auswertung des Tests
=================================================================================

Liest ausgabe/versuch5/vorhersage.json (vor der Zählung erzeugt), test_1e9.npz (Zählung der Abstände 18, 24, 30 im
Abschnitt (10⁹, 2·10⁹] in 40 Blöcken) und ausgabe/versuch4/modell.json (das in Versuch 4 verworfene Modell, zum Vergleich)
und wendet die in vorhersage.md festgelegten Kriterien an. Schreibt ergebnis.md und ergebnis.json.

Aufruf:  python3 versuch5_auswerten.py                              (der Test)
         python3 versuch5_auswerten.py ZÄHLDATEI VORHERSAGE AUSGABE   (Probe an bekannten Daten, z. B. erkundung_1e9 probe_vorhersage probe_ergebnis)

Vorhersage je Seite und Klasse: der Wert der Rechnung (versuch5_theorie.py). Sie benutzt den Erwartungswert der Zahl der
Fast-Paare, nicht die tatsächliche Zahl im Abschnitt. Fehler: aus der Streuung der 40 Zählblöcke.
Abweichung z = (gemessen − vorhergesagt) / √(Blockfehler² + 0,02²).

Kriterium A – die auffällige Klasse (log10 y = 0,40; Führer von 10^8,5 bis 10⁹), sechs Seiten:
    A1  Quadratsumme der sechs z:            vereinbar bis 16,81;  dagegen über 22,46
    A2  gemeinsame Abweichung (Mittel der sechs Abweichungen, Blockfehler des Mittels):  vereinbar bis 2;  dagegen über 3
Kriterium B – der ganze Übergang (8 Klassen, log10 y von 0,90 bis −2,60), sechs Seiten:
    B1  Quadratsumme aller 48 z:             vereinbar bis 73,68;  dagegen über 84,04
    B2  je Klasse das Mittel der sechs Abweichungen mit seinem Blockfehler; Quadratsumme der 8 z:  vereinbar bis 20,09;  dagegen über 26,12
    B3  je Seite die Quadratsumme der 8 z:   dagegen, wenn eine Seite über 26,12 liegt
Kriterium C – Fernfeld:
    C1  Rand (log10 y = 1,90 und 1,40), Quadratsumme der zwölf z gegen die Rechnung:  vereinbar bis 26,22;  dagegen über 32,91
    C2  tiefes Fernfeld (13 Klassen, d < 10⁷): Verhältnis Messwert / (−k_erwartet/2), sechs Seiten gemeinsam:
        vereinbar bis 2 Blockfehler neben 1;  dagegen über 3
"""
import json
import math
import os
import sys

import numpy as np

from versuch5_lesen import AUS, SEITEN, Abschnitt

HIER = os.path.dirname(os.path.abspath(__file__))
TOLERANZ = 0.02
AUFFAELLIG = 0.40
UEBERGANG = (0.90, 0.40, -0.10, -0.60, -1.10, -1.60, -2.10, -2.60)
RAND = (1.90, 1.40)
TIEF_AB = 2.4
SCHWELLEN = dict(A1=(16.81, 22.46), A2=(2.0, 3.0), B1=(73.68, 84.04), B2=(20.09, 26.12), B3=(20.09, 26.12), C1=(26.22, 32.91), C2=(2.0, 3.0))

ZAEHLDATEI, VORHERSAGE, AUSGABE = sys.argv[1:4] if len(sys.argv) > 3 else ("test_1e9", "vorhersage", "ergebnis")
with open(os.path.join(AUS, VORHERSAGE + ".json"), encoding="utf-8") as f:
    V = json.load(f)
with open(os.path.join(HIER, "ausgabe", "versuch4", "modell.json"), encoding="utf-8") as f:
    MODELL4 = {round(m["log_y"], 2): m for m in json.load(f)["modell"]}
T = Abschnitt(ZAEHLDATEI)
assert T.lo == V["lo"] == 10 ** 9 and T.nb == 40
LOG_Y_V = [k["log_y"] for k in V["klassen"]]
NAMEN = list(V["seiten"])
assert len(NAMEN) == 6 and (ZAEHLDATEI != "test_1e9" or (T.abstaende == [18, 24, 30] and NAMEN == [f"{h}_{s}" for h in T.abstaende for s in SEITEN]))
ABSTAENDE_TEXT = ", ".join(str(h) for h in sorted({V["seiten"][n]["h"] for n in NAMEN}))


def de(v, stellen=2):
    text = f"{abs(v):,.{stellen}f}".replace(",", "#").replace(".", ",").replace("#", ".")
    return ("−" if v < 0 and float(f"{v:.{stellen}f}") != 0 else "") + text


def titel(name):
    return name.replace("_gross", ", größere Zahl").replace("_klein", ", kleinere Zahl")


def urteil(wert, schwelle):
    return "vereinbar" if wert <= schwelle[0] else "dagegen" if wert > schwelle[1] else "unentschieden"


def blockfehler(beitrag, anteil):
    """Fehler einer Summe von Blockbeiträgen aus ihrer Streuung um den erwarteten Anteil jedes Blocks."""
    nb = len(anteil)
    rest = beitrag - beitrag.sum(axis=0) * (anteil[:, None] if beitrag.ndim == 2 else anteil)
    return np.sqrt(nb / (nb - 1) * (rest ** 2).sum(axis=0))


S = {}
for name in NAMEN:
    h, s = int(name.split("_")[0]), name.split("_")[1]
    m = T.seite(h, s)
    v = V["seiten"][name]
    assert m["dK"] == v["dK"], f"{name}: Fast-Paare der Zählung ({m['dK']}) ungleich Vorhersage ({v['dK']})"
    m.update(k_erwartet=v["k_erwartet"], blockfehler=blockfehler(m["b_block"], m["anteil_block"]),
             vorhersage=dict(zip(LOG_Y_V, v["theorie"])),
             dK_block=T.dK[T.abstaende.index(h), SEITEN.index(s)])
    S[name] = m
ANTEIL = np.mean([S[n]["anteil_block"] for n in NAMEN], axis=0)


def z_wert(name, ly):
    m, j = S[name], T.klasse(ly)
    return (m["b"][j] - m["vorhersage"][ly]) / math.sqrt(m["blockfehler"][j] ** 2 + TOLERANZ ** 2)


def gemeinsam(ly):
    """Mittel der sechs Abweichungen einer Klasse und sein Fehler aus den Blöcken (enthält die Abhängigkeit der Seiten)."""
    j = T.klasse(ly)
    mittel = float(np.mean([S[n]["b"][j] - S[n]["vorhersage"][ly] for n in NAMEN]))
    fehler = float(blockfehler(np.mean([S[n]["b_block"][:, j] for n in NAMEN], axis=0), ANTEIL))
    return mittel, fehler, mittel / math.sqrt(fehler ** 2 + TOLERANZ ** 2)


def vergleich(name, ly, art):
    """Quadratbeitrag gegen eine einfachere Lesart, mit Blockfehler (ohne Toleranz)."""
    m, j = S[name], T.klasse(ly)
    soll = dict(modell4=lambda: MODELL4[ly]["rand"] - m["k"] / 2 * MODELL4[ly]["anteil"], naiv=lambda: -m["k"] / 2, null=lambda: 0.0)[art]()
    return ((m["b"][j] - soll) / m["blockfehler"][j]) ** 2, soll


# ---------------------------------------------------------------- Kriterium A
A1 = sum(z_wert(n, AUFFAELLIG) ** 2 for n in NAMEN)
A2 = gemeinsam(AUFFAELLIG)
A_vergleich = {art: sum(vergleich(n, AUFFAELLIG, art)[0] for n in NAMEN) for art in ("modell4", "naiv", "null")}
A_rechnung_ohne_toleranz = sum(((S[n]["b"][T.klasse(AUFFAELLIG)] - S[n]["vorhersage"][AUFFAELLIG]) / S[n]["blockfehler"][T.klasse(AUFFAELLIG)]) ** 2 for n in NAMEN)
# ---------------------------------------------------------------- Kriterium B
B_seite = {n: sum(z_wert(n, ly) ** 2 for ly in UEBERGANG) for n in NAMEN}
B1 = sum(B_seite.values())
B_klasse = {ly: gemeinsam(ly) for ly in UEBERGANG}
B2 = sum(g[2] ** 2 for g in B_klasse.values())
B3 = max(B_seite.values())
B_vergleich = {art: sum(vergleich(n, ly, art)[0] for n in NAMEN for ly in UEBERGANG) for art in ("modell4", "naiv", "null")}
# ---------------------------------------------------------------- Kriterium C
C1 = sum(z_wert(n, ly) ** 2 for n in NAMEN for ly in RAND)
C1_vergleich = dict(erwartet=sum(((S[n]["b"][T.klasse(ly)] + S[n]["k_erwartet"] / 2) / S[n]["blockfehler"][T.klasse(ly)]) ** 2 for n in NAMEN for ly in RAND),
                    tatsaechlich=sum(((S[n]["b"][T.klasse(ly)] + S[n]["k"] / 2) / S[n]["blockfehler"][T.klasse(ly)]) ** 2 for n in NAMEN for ly in RAND))


def fernfeld(ab, welches_k):
    """Verhältnis Messwert / (−k/2) über die Klassen mit log10 y ab der Grenze: je Seite und gemeinsam (Steigung durch den Ursprung)."""
    fern = T.log_y >= ab - 1e-9
    einzeln = {}
    zaehler_block, nenner = np.zeros(T.nb), 0.0
    for n in NAMEN:
        m = S[n]
        k = m[welches_k]
        w = 1 / m["fehler"][fern] ** 2
        wert_block = (m["b_block"][:, fern] * w).sum(axis=1) / w.sum() / (-k / 2)
        einzeln[n] = dict(wert=float(wert_block.sum()), fehler=float(blockfehler(wert_block, m["anteil_block"])))
        zaehler_block += (m["b_block"][:, fern] * w).sum(axis=1) * (-k / 2)
        nenner += w.sum() * (k / 2) ** 2
    wert, fehler = float(zaehler_block.sum() / nenner), float(blockfehler(zaehler_block / nenner, ANTEIL))
    return dict(klassen=int(fern.sum()), einzeln=einzeln, wert=wert, fehler=fehler, abstand=abs(wert - 1) / fehler)


C2 = fernfeld(TIEF_AB, "k_erwartet")
assert C2["klassen"] == 13
C2_tatsaechlich = fernfeld(TIEF_AB, "k")
C_wie_versuch4 = fernfeld(1.4, "k")

urteile = dict(A1=urteil(A1, SCHWELLEN["A1"]), A2=urteil(abs(A2[2]), SCHWELLEN["A2"]), B1=urteil(B1, SCHWELLEN["B1"]),
               B2=urteil(B2, SCHWELLEN["B2"]), B3=urteil(B3, SCHWELLEN["B3"]), C1=urteil(C1, SCHWELLEN["C1"]), C2=urteil(C2["abstand"], SCHWELLEN["C2"]))
gesamt = "dagegen" if "dagegen" in [urteile[k] for k in ("A1", "A2", "B1", "B2", "B3")] else \
    "vereinbar" if all(urteile[k] == "vereinbar" for k in ("A1", "A2", "B1", "B2")) else "unentschieden"

text = [f"# Versuch 5: Folgeprobe zum Übergang – Ergebnis für die Abstände {ABSTAENDE_TEXT} im Abschnitt 10⁹ < p ≤ 2·10⁹", "",
        f"Vorhersage und Kriterien: `vorhersage.md` und `{VORHERSAGE}.json` (vor der Zählung festgelegt). Erzeugt von `versuch5_auswerten.py`.",
        "Größen: y = x/d mit x = 10⁹·√2; E = N/√x; b = Messwert einer Führerklasse / E; k = ΔK/E. Fehler aus der Streuung der 40 Zählblöcke.", "",
        "| Seite | Paare N | Fast-Paare ΔK | E | k tatsächlich | k erwartet (in der Rechnung benutzt) |", "|---|---|---|---|---|---|"]
for n in NAMEN:
    m = S[n]
    text.append(f"| {titel(n)} | {de(m['n'], 0)} | {m['dK']} | {de(m['einheit'], 1)} | {de(m['k'])} | {de(m['k_erwartet'])} |")
text += ["", f"**Gesamturteil zur Rechnung im Übergang (Kriterien A und B): {gesamt}.**", "",
         "## Kriterium A: die auffällige Klasse (log₁₀ y = 0,40; Führer von 10^8,5 bis 10⁹)", "",
         "| Seite | vorhergesagt | gemessen | Blockfehler | z | zum Vergleich: Modell aus Versuch 4 | −k/2 |", "|---|---|---|---|---|---|---|"]
j = T.klasse(AUFFAELLIG)
for n in NAMEN:
    m = S[n]
    text.append(f"| {titel(n)} | {de(m['vorhersage'][AUFFAELLIG])} | **{de(m['b'][j])}** | {de(m['blockfehler'][j])} | {de(z_wert(n, AUFFAELLIG), 1)} | "
                f"{de(vergleich(n, AUFFAELLIG, 'modell4')[1])} | {de(-m['k'] / 2)} |")
text += ["", f"- A1, Quadratsumme der sechs z: **{de(A1, 1)}** (vereinbar bis 16,81; dagegen über 22,46): **{urteile['A1']}**.",
         f"- A2, gemeinsame Abweichung: {de(A2[0], 3)} ± {de(A2[1], 3)}, das sind **{de(abs(A2[2]), 1)}** Fehler (vereinbar bis 2; dagegen über 3): **{urteile['A2']}**.",
         f"- Zum Vergleich, Quadratsummen der sechs Werte mit Blockfehlern ohne Toleranz: Rechnung {de(A_rechnung_ohne_toleranz, 1)}; "
         f"Modell aus Versuch 4 {de(A_vergleich['modell4'], 1)}; „−k/2 überall“ {de(A_vergleich['naiv'], 1)}; „b = 0“ {de(A_vergleich['null'], 1)}.", "",
         "## Kriterium B: der ganze Übergang (8 Klassen, d von 10⁸ bis 10¹²)", "",
         f"- B1, Quadratsumme aller 48 z: **{de(B1, 1)}** (vereinbar bis 73,68; dagegen über 84,04): **{urteile['B1']}**.",
         f"- B2, je Klasse das Mittel der sechs Abweichungen; Quadratsumme der 8 z: **{de(B2, 1)}** (vereinbar bis 20,09; dagegen über 26,12): **{urteile['B2']}**.",
         f"- B3, größte Quadratsumme einer Seite: **{de(B3, 1)}** (dagegen über 26,12): **{urteile['B3']}**.",
         f"- Zum Vergleich, Quadratsummen der 48 Werte mit Blockfehlern ohne Toleranz: Modell aus Versuch 4 {de(B_vergleich['modell4'], 1)}; "
         f"„−k/2 überall“ {de(B_vergleich['naiv'], 1)}; „b = 0“ {de(B_vergleich['null'], 1)}.", "",
         "| Seite | Quadratsumme (8 Werte) | " + " | ".join(f"log₁₀ y = {de(ly)}" for ly in UEBERGANG) + " |", "|---|---|" + "---|" * len(UEBERGANG)]
for n in NAMEN:
    m = S[n]
    text.append(f"| {titel(n)} | {de(B_seite[n], 1)} | " + " | ".join(
        f"{de(m['vorhersage'][ly])} / **{de(m['b'][T.klasse(ly)])}** ± {de(m['blockfehler'][T.klasse(ly)])}" for ly in UEBERGANG) + " |")
text.append("| Mittel der sechs Abweichungen ± Blockfehler (z) | " + de(B2, 1) + " | " + " | ".join(
    f"{de(B_klasse[ly][0], 3)} ± {de(B_klasse[ly][1], 3)} ({de(B_klasse[ly][2], 1)})" for ly in UEBERGANG) + " |")
text += ["", "In den Zellen: vorhergesagt / **gemessen** ± Blockfehler.", "",
         "## Kriterium C1: Rand des Fernfelds (log₁₀ y = 1,90 und 1,40; d von 10⁷ bis 10⁸)", "",
         "| Seite | log₁₀ y = 1,90: vorhergesagt / gemessen ± Blockfehler | log₁₀ y = 1,40 | −k_erwartet/2 |", "|---|---|---|---|"]
for n in NAMEN:
    m = S[n]
    text.append(f"| {titel(n)} | " + " | ".join(f"{de(m['vorhersage'][ly])} / **{de(m['b'][T.klasse(ly)])}** ± {de(m['blockfehler'][T.klasse(ly)])}" for ly in RAND)
                + f" | {de(-m['k_erwartet'] / 2)} |")
text += ["", f"- C1, Quadratsumme der zwölf z: **{de(C1, 1)}** (vereinbar bis 26,22; dagegen über 32,91): **{urteile['C1']}**.",
         f"- Zum Vergleich, mit Blockfehlern ohne Toleranz: gegen −k_erwartet/2 {de(C1_vergleich['erwartet'], 1)}; gegen −k_tatsächlich/2 {de(C1_vergleich['tatsaechlich'], 1)}.", "",
         "## Kriterium C2: tiefes Fernfeld (13 Führerklassen, d < 10⁷, 17.249 Muster)", "",
         "| Seite | Messwert / (−k_erwartet/2) | Fehler aus 40 Blöcken | zum Vergleich: Messwert / (−k_tatsächlich/2) |", "|---|---|---|---|"]
for n in NAMEN:
    text.append(f"| {titel(n)} | {de(C2['einzeln'][n]['wert'], 3)} | {de(C2['einzeln'][n]['fehler'], 3)} | {de(C2_tatsaechlich['einzeln'][n]['wert'], 3)} |")
text += [f"| sechs Seiten zusammen (Steigung) | **{de(C2['wert'], 3)}** | {de(C2['fehler'], 3)} | {de(C2_tatsaechlich['wert'], 3)} ± {de(C2_tatsaechlich['fehler'], 3)} |", "",
         f"- C2: {de(C2['abstand'], 1)} Blockfehler neben 1 (vereinbar bis 2; dagegen über 3): **{urteile['C2']}**.",
         f"- Zum Vergleich, Fernfeld wie in Versuch 4 (15 Klassen, d < 10⁸, gegen −k_tatsächlich/2): {de(C_wie_versuch4['wert'], 3)} ± {de(C_wie_versuch4['fehler'], 3)}.", ""]
with open(os.path.join(AUS, AUSGABE + ".md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text))
with open(os.path.join(AUS, AUSGABE + ".json"), "w", encoding="utf-8") as f:
    json.dump(dict(gesamt=gesamt, urteile=urteile, A1=A1, A2=A2, A_vergleich=A_vergleich, B1=B1, B2=B2, B3=B3, B_seite=B_seite,
                   B_klasse={str(k): v for k, v in B_klasse.items()}, B_vergleich=B_vergleich, C1=C1, C1_vergleich=C1_vergleich, C2=C2,
                   C2_tatsaechlich=C2_tatsaechlich, C_wie_versuch4=C_wie_versuch4,
                   seiten={n: dict(n=S[n]["n"], dK=S[n]["dK"], k=S[n]["k"], k_erwartet=S[n]["k_erwartet"],
                                   b={str(ly): float(S[n]["b"][T.klasse(ly)]) for ly in LOG_Y_V},
                                   blockfehler={str(ly): float(S[n]["blockfehler"][T.klasse(ly)]) for ly in LOG_Y_V},
                                   vorhersage={str(ly): S[n]["vorhersage"][ly] for ly in LOG_Y_V}) for n in NAMEN}), f, indent=1)
print("\n".join(text))
