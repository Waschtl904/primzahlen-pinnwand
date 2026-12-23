#!/usr/bin/env python3
"""Explorativer V4/V5-Vergleich aus den Zählblöcken der archivierten Folgeprobe."""
import argparse
import csv
import json
from pathlib import Path
import sys

import numpy as np


SEITEN = ("gross", "klein")
KLASSEN = {
    "B": (0.90, 0.40, -0.10, -0.60, -1.10, -1.60, -2.10, -2.60),
    "C1": (1.90, 1.40),
}
Q_SPALTEN = ("q4_diag", "q5_diag", "q4_paar", "q5_paar")


def lade_json(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"))


def auswertung(abschnitt, v4, v5, behalten):
    """Alle Größen eines Teildatensatzes unter der ursprünglichen x- und Klassenkonvention."""
    m = int(behalten.sum())
    zeilen = []
    klassen_v5 = [k["log_y"] for k in v5["klassen"]]
    for ih, h in enumerate(abschnitt.abstaende):
        seiten = [abschnitt.seite(h, s) for s in SEITEN]
        n_block = abschnitt.paare[ih, behalten]
        n = int(n_block.sum())
        anteil = n_block / n
        faktor = seiten[0]["n"] / n
        einheit = seiten[0]["einheit"] / faktor
        k = abschnitt.dK[ih][:, behalten].sum(axis=1) / einheit
        for bereich, klassen in KLASSEN.items():
            for y in klassen:
                j = abschnitt.klasse(y)
                b_block = np.column_stack([s["b_block"][behalten, j] for s in seiten]) * faktor
                b = b_block.sum(axis=0)
                rest = b_block - anteil[:, None] * b
                kov = (m / (m - 1)) * (rest.T @ rest)
                sigma = np.sqrt(np.diag(kov))
                modell4 = v4[y]["rand"] - k / 2 * v4[y]["anteil"]
                pos = klassen_v5.index(y)
                modell5 = np.array([v5["seiten"][f"{h}_{s}"]["theorie"][pos] for s in SEITEN])
                fehler4, fehler5 = b - modell4, b - modell5
                q4_seite, q5_seite = (fehler4 / sigma) ** 2, (fehler5 / sigma) ** 2
                # Singularität wäre ein Abbruchgrund. Keine Ersatzinverse oder Regularisierung.
                L = np.linalg.cholesky(kov)
                z4, z5 = np.linalg.solve(L, fehler4), np.linalg.solve(L, fehler5)
                zelle = dict(bereich=bereich, h=h, log_y=y, paare=n)
                for i, s in enumerate(SEITEN):
                    for name, werte in (("k", k), ("messung", b), ("sigma", sigma),
                                        ("v4", modell4), ("v5", modell5), ("q4", q4_seite),
                                        ("q5", q5_seite), ("delta", q4_seite - q5_seite)):
                        zelle[f"{name}_{s}"] = float(werte[i])
                zelle.update(kov_gross_klein=kov[0, 1], rho=kov[0, 1] / np.prod(sigma),
                             q4_diag=q4_seite.sum(), q5_diag=q5_seite.sum(),
                             q4_paar=z4 @ z4, q5_paar=z5 @ z5)
                for art in ("diag", "paar"):
                    delta = zelle[f"q4_{art}"] - zelle[f"q5_{art}"]
                    zelle[f"delta_{art}"] = delta
                    zelle[f"gewinner_{art}"] = "V5" if delta > 0 else "V4" if delta < 0 else "gleich"
                zeilen.append(zelle)
    return zeilen


def gruppen(zeilen):
    """Stets erst zellweise werten. Summen sind keine gemeinsame Inversion über 48 Komponenten."""
    summen = {}
    for z in zeilen:
        r, h, y = z["bereich"], z["h"], z["log_y"]
        for art, g_h, g_y in (("Zelle", h, y), ("Abstand", h, ""), ("Klasse", "", y), ("Gesamt", "", "")):
            key = (r, art, g_h, g_y)
            if key not in summen:
                summen[key] = dict(bereich=r, gruppe=art, h=g_h, log_y=g_y, zellen=0,
                                   **dict.fromkeys(Q_SPALTEN, 0.0))
            g = summen[key]
            g["zellen"] += 1
            for name in Q_SPALTEN:
                g[name] += z[name]
    for g in summen.values():
        for art in ("diag", "paar"):
            g[f"delta_{art}"] = g[f"q4_{art}"] - g[f"q5_{art}"]
    return summen


def auslassungen(abschnitt, v4, v5):
    """Gleiche räumliche Blöcke über beide Seiten, Modelle, Klassen und Abstände entfernen."""
    resultate = []
    for anzahl in (40, 10, 4):
        teilwerte = {}
        for indices in np.array_split(np.arange(abschnitt.nb), anzahl):
            behalten = np.ones(abschnitt.nb, dtype=bool)
            behalten[indices] = False
            for key, werte in gruppen(auswertung(abschnitt, v4, v5, behalten)).items():
                teilwerte.setdefault(key, []).append(werte)
        for (r, gruppe, h, y), teile in teilwerte.items():
            z = dict(bereich=r, gruppe=gruppe, h=h, log_y=y, auslassungen=anzahl,
                     entfernte_bloecke=abschnitt.nb // anzahl)
            for art in ("diag", "paar"):
                d = np.array([t[f"delta_{art}"] for t in teile])
                z.update({f"delta_{art}_min": d.min(), f"delta_{art}_max": d.max(),
                          f"v5_besser_{art}": int((d > 0).sum()),
                          f"v4_besser_{art}": int((d < 0).sum())})
            resultate.append(z)
    return resultate


def pruefe_archiv(repo, zeilen, summen):
    archiv = lade_json(repo / "ausgabe/versuch5/ergebnis.json")
    kontrolle = lade_json(repo / "pruefung/2026-11-19/versuch5/stats/stats_check.json")
    def gleich(a, b):
        np.testing.assert_allclose(a, b, rtol=2e-12, atol=1e-12)
    for z in zeilen:
        for s in SEITEN:
            m = archiv["seiten"][f"{z['h']}_{s}"]
            y = str(z["log_y"])
            gleich(z[f"k_{s}"], m["k"])
            gleich(z[f"messung_{s}"], m["b"][y])
            gleich(z[f"sigma_{s}"], m["blockfehler"][y])
            gleich(z[f"v5_{s}"], m["vorhersage"][y])
    ohne = kontrolle["diagnostics"]["no_tolerance"]
    for key, q4, q5 in [(("B", "Gesamt", "", ""), archiv["B_vergleich"]["modell4"], ohne["B1"]),
                        (("B", "Klasse", "", 0.4), archiv["A_vergleich"]["modell4"], ohne["A1"]),
                        (("C1", "Gesamt", "", ""), None, ohne["C1"])]:
        if q4 is not None:
            gleich(summen[key]["q4_diag"], q4)
        gleich(summen[key]["q5_diag"], q5)


def csv_schreiben(pfad, zeilen):
    def csv_wert(x):
        return format(x, ".14g") if isinstance(x, (float, np.floating)) else x
    with pfad.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(zeilen[0]), lineterminator="\n")
        writer.writeheader()
        for z in zeilen:
            writer.writerow({k: csv_wert(v) for k, v in z.items()})


def tabelle_schreiben(pfad, zeilen):
    def zahl(wert, vorzeichen=False):
        return format(wert, "+.2f" if vorzeichen else ".2f").replace("-", "−").replace(".", ",")
    text = ["# Modellvergleich je Abstand und Klasse", "",
            "Archivierte Folgeprobe, 1 bis 2 Milliarden. Δ = Q₄ − Q₅. "
            "Ein positives Δ bezeichnet einen kleineren Fehler für die eingefrorene Formel aus Versuch 5. "
            "Die Spalten „Δ größer“ und „Δ kleiner“ zerlegen den Diagonalvergleich. Q(Paar) bezieht auch "
            "die gemessene Kovarianz der beiden Seiten ein. Alle Rechnungen verwenden die reinen Blockfehler.", ""]
    for r, titel in (("B", "Übergang B"), ("C1", "Fernfeldrand C1")):
        text.extend([f"## {titel}", ""])
        if r == "C1":
            text.extend(["Hier wird ebenfalls die gespeicherte Klassenformel aus Versuch 4 ausgewertet. Das Archiv führte an dieser Stelle einen eigenen Vergleich gegen −k(ist)/2.", ""])
        text.extend(["| h | log₁₀ y | Δ größer | Δ kleiner | Δ diagonal | Q₄ (Paar) | Q₅ (Paar) | Δ Paar | Gewinner (Paar) |",
                     "|---:|---:|---:|---:|---:|---:|---:|---:|:---|"])
        for z in zeilen:
            if z["bereich"] == r:
                werte = [str(z["h"]), zahl(z["log_y"]), zahl(z["delta_gross"], True), zahl(z["delta_klein"], True),
                         zahl(z["delta_diag"], True), zahl(z["q4_paar"]), zahl(z["q5_paar"]),
                         zahl(z["delta_paar"], True), z["gewinner_paar"]]
                text.append("| " + " | ".join(werte) + " |")
        text.append("")
    pfad.write_text("\n".join(text), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Wurzel des Pinnwand-Repositories")
    parser.add_argument("--ausgabe", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    repo = args.repo.resolve()
    sys.path.insert(0, str(repo))
    from versuch5_lesen import Abschnitt

    abschnitt = Abschnitt("test_1e9")
    v5 = lade_json(repo / "ausgabe/versuch5/vorhersage.json")
    v4 = {round(m["log_y"], 2): m for m in lade_json(repo / "ausgabe/versuch4/modell.json")["modell"]}
    if not (abschnitt.lo == v5["lo"] == 10**9 and abschnitt.abstaende == [18, 24, 30] and abschnitt.nb == 40):
        raise ValueError("Die Eingaben entsprechen nicht der archivierten Folgeprobe.")
    zeilen = auswertung(abschnitt, v4, v5, np.ones(abschnitt.nb, dtype=bool))
    summen = gruppen(zeilen)
    pruefe_archiv(repo, zeilen, summen)
    sensibilitaet = auslassungen(abschnitt, v4, v5)
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    csv_schreiben(args.ausgabe / "vergleich.csv", zeilen)
    gruppenzeilen = [g for g in summen.values() if g["gruppe"] != "Zelle"]
    reihenfolge = {"Abstand": 0, "Klasse": 1, "Gesamt": 2}
    gruppenzeilen.sort(key=lambda g: (g["bereich"], reihenfolge[g["gruppe"]], g["h"] or 0,
                                     -(g["log_y"] or 0)))
    csv_schreiben(args.ausgabe / "summen.csv", gruppenzeilen)
    csv_schreiben(args.ausgabe / "auslassungen.csv", sensibilitaet)
    tabelle_schreiben(args.ausgabe / "tabelle.md", zeilen)


if __name__ == "__main__":
    main()
