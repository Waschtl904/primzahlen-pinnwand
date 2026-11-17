#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Versuch 3 der Primzahlen-Pinnwand: die Abstandsregel – Vergleich von Vorhersage und Messung
===========================================================================================

Liest ausgabe/abstandsregel/vorhersage.json (abstandsregel_vorhersage.py) und messung.json (abstandsregel_zaehlen.py)
und schreibt ergebnis.md. Gelesen wird so, wie es vorhersage.md vor der Messung festgelegt hat.
"""
import json
import math
import os

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "abstandsregel")
with open(os.path.join(AUS, "vorhersage.json"), encoding="utf-8") as f:
    V = json.load(f)
with open(os.path.join(AUS, "messung.json"), encoding="utf-8") as f:
    M = json.load(f)
assert V["abstaende"] == M["abstaende"] and V["grenzen"] == M["grenzen"]
with open(os.path.join(AUS, "bloecke.json"), encoding="utf-8") as f:
    B = json.load(f)                                     # Messwert und Vorhersage in 100 Blöcken (abstandsregel_bloecke.py)
ABSTAENDE = V["abstaende"]
SEITEN = ("gross", "klein")
NAME = {"gross": "größere", "klein": "kleinere"}
BEKANNT_GANZ = (2, 4, 6)                                 # vor der Messung vollständig bekannt
BEKANNT_BIS_1E8 = (12, 36)                               # vor der Messung bis 10^8 von außen bekannt


def de(wert, stellen=1):
    text = f"{abs(wert):,.{stellen}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if wert < 0 and float(f"{wert:.{stellen}f}") != 0 else "") + text


def bereich(h, seite, von, bis):
    """Messwert, Fehler und Vorhersage für die Paare mit von < p <= bis (F5.6: Zuwachs zwischen zwei Zählständen)."""
    m = {z["x"]: z for z in M["messung"][str(h)]}
    v = {z["x"]: z for z in V["vorhersage"][str(h)][seite]}
    b0, f0, v0, n0 = (m[von][f"{seite}_schaetzung"], m[von][f"{seite}_fehler"], v[von]["vorhersage"], m[von]["paare"]) if von else (0, 0, 0, 0)
    fehler = math.sqrt(m[bis][f"{seite}_fehler"] ** 2 - f0 ** 2)
    wert, soll = m[bis][f"{seite}_schaetzung"] - b0, v[bis]["vorhersage"] - v0
    return dict(von=von, bis=bis, h=h, seite=seite, null=V["vorhersage"][str(h)][f"null_{seite}"], paare=m[bis]["paare"] - n0, wert=wert, fehler=fehler,
                soll=soll, z=(wert - soll) / fehler, z0=wert / fehler)


def zusammenfassung(faelle):
    """Festgelegte Lesart: Nullseiten -> gewichtetes Mittel und Quadratsumme gegen null; übrige -> Steigung durch den Ursprung.

    Zwei Fehlerangaben: "fehler" setzt die Einzelfehler des Münzwurf-Modells ohne Kovarianzen zwischen den Seiten zusammen
    (so war es festgelegt). "blockfehler" kommt aus der Streuung der Zählblöcke: Jeder Block liefert für alle Seiten zugleich
    seinen Beitrag, also sind die Abhängigkeiten zwischen den Seiten darin enthalten. Vorausgesetzt ist nur, dass verschiedene
    Blöcke unabhängig sind.
    """
    null = [f for f in faelle if f["null"]]
    rest = [f for f in faelle if not f["null"]]
    b0, b1 = faelle[0]["von"] // B["block"], faelle[0]["bis"] // B["block"]
    nb = b1 - b0
    aus = dict(n_null=len(null), n_rest=len(rest), bloecke=nb)

    def bloecke(f, was):
        return B[was][f"{f['h']}_{f['seite']}"][b0:b1]

    if null:
        w = sum(1 / f["fehler"] ** 2 for f in null)
        mittel = sum(f["wert"] / f["fehler"] ** 2 for f in null) / w
        je_block = [sum(bloecke(f, "messwert")[b] / f["fehler"] ** 2 for f in null) / w for b in range(nb)]
        assert abs(sum(je_block) - mittel) < 1e-2
        aus.update(null_mittel=mittel, null_fehler=1 / math.sqrt(w),
                   null_blockfehler=math.sqrt(nb / (nb - 1) * sum((t - mittel / nb) ** 2 for t in je_block)),
                   null_q=sum(f["z0"] ** 2 for f in null), null_max=max(abs(f["z0"]) for f in null))
    if rest:
        w = sum(f["soll"] ** 2 / f["fehler"] ** 2 for f in rest)
        steigung = sum(f["wert"] * f["soll"] / f["fehler"] ** 2 for f in rest) / w
        rest_block = [sum(f["soll"] / f["fehler"] ** 2 * (bloecke(f, "messwert")[b] - steigung * bloecke(f, "vorhersage")[b]) for f in rest) / w
                      for b in range(nb)]
        assert abs(sum(rest_block)) < 1e-3
        aus.update(steigung=steigung, steigung_fehler=1 / math.sqrt(w),
                   steigung_blockfehler=math.sqrt(nb / (nb - 1) * sum(r * r for r in rest_block)),
                   rest_q=sum(f["z"] ** 2 for f in rest), rest_q0=sum(f["z0"] ** 2 for f in rest),
                   rest_negativ=sum(f["wert"] < 0 for f in rest), rest_schwaecher=sum(abs(f["wert"]) < abs(f["soll"]) for f in rest))
    return aus


def tabelle(faelle):
    t = ["| h | Zahl | Paare | Vorhersage | gemessen | Fehler | neben der Vorhersage | neben null |", "|---|---|---|---|---|---|---|---|"]
    for f in faelle:
        t.append(f"| {f['h']} | {NAME[f['seite']]} | {de(f['paare'], 0)} | {'0' if f['null'] else de(f['soll'])} | {de(f['wert'])} | "
                 f"{de(f['fehler'])} | {de(f['z'])} σ | {de(f['z0'])} σ |")
    return t


def lesart(titel, faelle):
    z = zusammenfassung(faelle)
    t = [f"**{titel}**", ""]
    if z["n_null"]:
        t.append(f"- Nullseiten ({z['n_null']}): Mittel {de(z['null_mittel'])}. Fehler ohne Kovarianzen zwischen den Seiten: "
                 f"{de(z['null_fehler'])}; aus der Streuung von {z['bloecke']} Zählblöcken: {de(z['null_blockfehler'])}. "
                 f"Quadratsumme gegen null {de(z['null_q'])} bei {z['n_null']} Werten; größte Abweichung {de(z['null_max'])} σ.")
    if z["n_rest"]:
        t.append(f"- Seiten mit Vorhersage ({z['n_rest']}): Steigung s = {de(z['steigung'], 3)}. Fehler ohne Kovarianzen zwischen den "
                 f"Seiten: {de(z['steigung_fehler'], 3)}; aus der Streuung von {z['bloecke']} Zählblöcken: {de(z['steigung_blockfehler'], 3)}. "
                 f"Quadratsumme gegen die Vorhersage {de(z['rest_q'])}, gegen null {de(z['rest_q0'])}; "
                 f"{z['rest_negativ']} von {z['n_rest']} Messwerten negativ.")
    return t + [""], z


NEU = [bereich(h, s, 10 ** 8, 10 ** 9) for h in ABSTAENDE for s in SEITEN]
BIS8 = [bereich(h, s, 0, 10 ** 8) for h in ABSTAENDE for s in SEITEN]
neu_frisch = [f for f in NEU if f["h"] not in BEKANNT_GANZ]
bis8_frisch = [f for f in BIS8 if f["h"] not in BEKANNT_GANZ + BEKANNT_BIS_1E8]
assert (sum(f["null"] for f in NEU), sum(f["null"] for f in neu_frisch)) == (13, 11)
assert (sum(not f["null"] for f in NEU), sum(not f["null"] for f in neu_frisch)) == (23, 19)

# Abgleich mit der Rechnung von außen (ChatGPT) für h = 12 und 36 bis 10^8, gerundet auf eine Stelle
AUSSEN = {(12, "klein"): (-93.5, 12.3), (12, "gross"): (-146.0, 13.2), (36, "klein"): (-70.9, 11.0), (36, "gross"): (-7.3, 8.7)}
abgleich = []
for f in BIS8:
    if (f["h"], f["seite"]) in AUSSEN:
        w, e = AUSSEN[f["h"], f["seite"]]
        abgleich.append(dict(f, aussen=w, aussen_fehler=e, gleich=round(f["wert"], 1) == w and round(f["fehler"], 1) == e))

text = ["# Versuch 3: die Abstandsregel – Ergebnis", "",
        "Hauptfamilie (6.222 Muster, Führer bis 10⁶), gewichteter Messwert F5.1, Fehler im Münzwurf-Modell (F5.2).",
        "Regel, Vorhersagen und Lesart: `vorhersage.md` (vor der Messung festgelegt). Erzeugt von `abstandsregel_auswerten.py`.", "",
        "## Neue Daten: Paare mit 10⁸ < p ≤ 10⁹", ""]
text += tabelle(NEU) + [""]
t, Z_NEU = lesart("Alle 18 Abstände", NEU)
text += t
t, Z_FRISCH = lesart("Nur die 15 Abstände, die in diesem Bereich vorher niemand angesehen hat (ohne h = 2, 4, 6)", neu_frisch)
text += t
text += ["## Bereich bis 10⁸", ""] + tabelle(BIS8) + [""]
t, Z_BIS8 = lesart("Nur die 13 Abstände, die hier vorher niemand angesehen hat (h = 8, 10, 14 bis 34)", bis8_frisch)
text += t
text += ["## Abgleich mit der Rechnung von außen (h = 12 und 36 bis 10⁸)", "",
         "| h | Zahl | von außen | hier | gleich auf eine Stelle |", "|---|---|---|---|---|"]
for a in abgleich:
    text.append(f"| {a['h']} | {NAME[a['seite']]} | {de(a['aussen'])} ± {de(a['aussen_fehler'])} | {de(a['wert'])} ± {de(a['fehler'])} | "
                f"{'ja' if a['gleich'] else 'nein'} |")
text += ["", f"Abgleich des Zählwegs mit Versuch 2: {M['abgleich_versuch_2']} Werte für h = 2, 4, 6 an vier Zählständen stimmen überein.", ""]
# ---------------------------------------------------------------- Nachträgliche Proben (nicht vorab festgelegt)
import random

text += ["## Nachträgliche Proben (nicht vorab festgelegt)", "",
         "**Teilbereiche.** Dieselbe Lesart für jeden Zählabschnitt einzeln, alle 18 Abstände:", "",
         "| Bereich | Blöcke | Steigung s | Fehler ohne Kovarianzen | Fehler aus Blöcken | Mittel der Nullseiten | Fehler ohne Kovarianzen | Fehler aus Blöcken |",
         "|---|---|---|---|---|---|---|---|"]
TEILE = {}
for von, bis, name in ((0, 10 ** 8, "bis 10⁸"), (10 ** 8, 2 * 10 ** 8, "10⁸ bis 2·10⁸"), (2 * 10 ** 8, 5 * 10 ** 8, "2·10⁸ bis 5·10⁸"),
                       (5 * 10 ** 8, 10 ** 9, "5·10⁸ bis 10⁹")):
    z = zusammenfassung([bereich(h, s, von, bis) for h in ABSTAENDE for s in SEITEN])
    TEILE[name] = z
    text.append(f"| {name} | {z['bloecke']} | {de(z['steigung'], 3)} | {de(z['steigung_fehler'], 3)} | {de(z['steigung_blockfehler'], 3)} | "
                f"{de(z['null_mittel'])} | {de(z['null_fehler'])} | {de(z['null_blockfehler'])} |")
rest = [f for f in NEU if not f["null"]]
w = sum(1 / f["fehler"] ** 2 for f in rest)
konstante = sum(f["wert"] / f["fehler"] ** 2 for f in rest) / w
q_konstant = sum(((f["wert"] - konstante) / f["fehler"]) ** 2 for f in rest)
random.seed(1)
vertauscht = sorted(sum(((f["wert"] - v) / f["fehler"]) ** 2 for f, v in zip(rest, random.sample([g["soll"] for g in rest], len(rest))))
                    for _ in range(2000))
text += ["",
         f"Bis 10⁸ liegt die Steigung bei {de(TEILE['bis 10⁸']['steigung'], 3)}: Bei {TEILE['bis 10⁸']['rest_schwaecher']} von "
         f"{TEILE['bis 10⁸']['n_rest']} Seiten ist der Messwert im Betrag kleiner als die Vorhersage. Wie sicher die Abweichung von 1 ist, "
         "hängt am Fehler: Der Wert ohne Kovarianzen unterschätzt ihn, der Wert aus Blöcken stützt sich bis 10⁸ auf nur 10 Blöcke "
         "und ist selbst auf etwa ein Viertel unsicher. Die Abschwächung passt zur Übergangskurve von Blatt Z2; das ist eine "
         "Erklärung im Nachhinein, kein Test (dazu Versuch 4).", "",
         "**Erklärt die Vorhersage auch die Unterschiede zwischen den Abständen?** Bereich 10⁸ bis 10⁹, 23 Seiten mit Vorhersage:", "",
         f"- Quadratsumme gegen die Vorhersage: {de(Z_NEU['rest_q'])}.",
         f"- Quadratsumme gegen eine gemeinsame Konstante ({de(konstante)} für alle Seiten): {de(q_konstant)}.",
         f"- Vorhersagen zufällig unter den 23 Seiten vertauscht (2.000 Mal): kleinste Quadratsumme {de(vertauscht[0])}, "
         f"mittlere {de(vertauscht[1000])}; keine erreicht {de(Z_NEU['rest_q'])}.",
         "- Das ist ein anschaulicher Vergleich, kein geeichter Signifikanztest: Die Seiten sind nicht austauschbar (verschiedene "
         "Paarzahlen und Fehler) und nicht unabhängig.", "",
         "## Berichtigungen nach Prüfung von außen (17.11.2026)", "",
         "`vorhersage.md` bleibt als Festlegung unverändert. Drei Stellen darin und im ersten Ergebnisstand waren falsch oder zu stark:", "",
         "1. Regel für h = a². Vorher: „K = 0, einzelne Ausnahmen mit q = a + 1 liegen unter 100.“ Das gilt nur für a < 50. "
         "Richtig: q² − a² ist nur für q = a + 1 prim, und nur wenn auch 2a + 1 prim ist; es gibt also höchstens ein Fast-Paar. "
         "Gegenbeispiel zur alten Fassung: h = 78² = 6.084, q = 79, Fast-Paar (157, 6.241). Die Abstände bis 36 sind nicht betroffen. "
         "`abstandsregel_vorhersage.py` zählt die Regel jetzt für alle geraden h bis 40.000 aus.",
         "2. Fehler der zusammengefassten Größen. Vorher: „s = 1,02 ± 0,03“ und „0,88 ± 0,02“, zusammengesetzt aus Einzelfehlern "
         "ohne Kovarianzen zwischen den Seiten. Jetzt stehen beide Fehler nebeneinander; belastbar für einen Vergleich mit 1 "
         "ist nur der Fehler aus den Zählblöcken, und auch er setzt unabhängige Blöcke voraus.",
         f"3. Vorher: „bis 10⁸ durchgehend kleiner“. Richtig: {TEILE['bis 10⁸']['rest_schwaecher']} von {TEILE['bis 10⁸']['n_rest']}; "
         "bei h = 30, größere Zahl, liegt der Betrag knapp über der Vorhersage (111,63 gegen 110,43).", ""]
with open(os.path.join(AUS, "ergebnis.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(text))
with open(os.path.join(AUS, "ergebnis.json"), "w", encoding="utf-8") as f:
    json.dump(dict(neu=NEU, bis_1e8=BIS8, lesart_neu=Z_NEU, lesart_neu_frisch=Z_FRISCH, lesart_bis_1e8_frisch=Z_BIS8, abgleich_aussen=abgleich,
                   teilbereiche=TEILE, konstante=konstante, q_konstant=q_konstant, q_vertauscht_kleinste=vertauscht[0]),
              f, indent=1)
print("\n".join(text))
