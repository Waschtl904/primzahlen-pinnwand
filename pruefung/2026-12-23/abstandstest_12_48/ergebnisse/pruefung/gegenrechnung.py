#!/usr/bin/env python3
"""Unabhängige Dezimal-Nachrechnung des festgelegten Profiltests aus den CSVs.

python -B gegenrechnung.py DATENORDNER VORHERSAGE_CSV

Der Ordner enthält paarbloecke.csv, kontraste.csv und gemeinsames_profil.csv.
Keine Zählung und keine Importe aus dem Projekt. Toleranz 1e-12 zur binary64-Ausgabe.
"""
import argparse
import csv
from decimal import Decimal as D, getcontext
from pathlib import Path


getcontext().prec = 50
BANDS = (D("-1.6"), D("-1.1"), D("-2.1"))
GAPS = (12, 48)
SIDES = ("gross", "klein")
COMPONENTS = (*SIDES, "mittel", "gross_minus_klein")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def index(rows, columns):
    result = {}
    for row in rows:
        key = tuple(conv(row[field]) for field, conv in columns)
        if key in result:
            raise ValueError(f"Doppelter Index {key}")
        result[key] = row
    return result


def classify(low, high):
    tol = D("0.05")
    if min(low, high) > tol or max(low, high) < -tol:
        return "relevante_Trennung"
    if max(abs(low), abs(high)) < tol:
        return "hinreichend_nahe"
    return "unentschieden"


def scatter(values):
    n = len(values)
    center = sum(values) / n
    return ((n-1) * sum((x-center)**2 for x in values) / n).sqrt()


def verify(data, prediction):
    inp = index(read(data/"paarbloecke.csv"),
                (("log_y", D), ("seite", str), ("h", int), ("block", int)))
    compare = index(read(data/"kontraste.csv"), (("log_y", D), ("kennzahl", str)))
    common = index(read(data/"gemeinsames_profil.csv"), (("log_y", D), ("seite", str)))
    model = index(read(prediction), (("log_y_klasse", D), ("seite", str)))
    if tuple(map(len, (inp, compare, common, model))) != (480, 12, 9, 6):
        raise ValueError("Unvollständige Raster")
    lower, = {int(row["L"]) for row in inp.values()}
    if {int(row["untergrenze"]) for row in model.values()} != {lower}:
        raise ValueError("L passt nicht zu Vorhersage")
    scale = D(2*lower**2).sqrt().sqrt()
    errors = []
    status = []
    expected_population = {}

    def check(row, **expected):
        for field, value in expected.items():
            diff = abs(D(row[field]) - value)
            if diff > D("1e-12"):
                raise ValueError(f"Abweichung bei {field}: {diff}")
            errors.append(diff)

    for band in BANDS:
        # Erst je Einzelprofil Summen bilden. Jede Replik ist Gesamt minus
        # ausgelassene Gruppe, jeweils mit eigenem Nenner für h=12 und h=48.
        prof = {}
        for j, side in enumerate(SIDES):
            for h in GAPS:
                blocks = [inp[band, side, h, k] for k in range(1, 41)]
                n = [int(row["paare"]) for row in blocks]
                w = [D(row["summe_F"]) for row in blocks]
                if expected_population.setdefault(h, n) != n:
                    raise ValueError(f"Paarzahlen wechseln mit Seite oder Kern, h={h}")
                total_n, total_w = sum(n), sum(w)
                prof[h, j, 1] = [scale * total_w / total_n]
                for groups in (10, 40):
                    size = 40 // groups
                    prof[h, j, groups] = [
                        scale * (total_w-sum(w[k:k+size])) / (total_n-sum(n[k:k+size]))
                        for k in range(0, 40, size)]
        for h in GAPS:
            for groups in (1, 10, 40):
                p = list(zip(prof[h, 0, groups], prof[h, 1, groups], strict=True))
                prof[h, 2, groups] = [(a+b)/2 for a, b in p]
                prof[h, 3, groups] = [a-b for a, b in p]
        for j, name in enumerate(COMPONENTS):
            differences, averaged = {}, {}
            for groups in (1, 10, 40):
                pairs = list(zip(prof[12, j, groups], prof[48, j, groups], strict=True))
                differences[groups] = [b-a for a, b in pairs]
                averaged[groups] = [(a+b)/2 for a, b in pairs]
            row = compare[band, name]
            delta, = differences[1]
            diag10, diag40 = scatter(differences[10]), scatter(differences[40])
            width = 2*max(diag10, diag40)
            check(row, b12=prof[12,j,1][0], b48=prof[48,j,1][0],
                  delta_48_minus_12=delta, JK10=diag10, JK40=diag40,
                  diagnose_unten=delta-width, diagnose_oben=delta+width)
            primary = band == D("-1.6") and name in SIDES
            expected_local = classify(delta-width, delta+width) if primary else ""
            if row["einzelurteil"] != expected_local or int(row["primaer"]) != int(primary):
                raise ValueError("Falsches Seitenurteil")
            if primary:
                status.append(expected_local)
            elif row["gesamturteil_primaer"]:
                raise ValueError("Zusatzgröße erhielt primäres Urteil")
            if j < 3:
                preds = []
                for s in (SIDES if name == "mittel" else (name,)):
                    x = model[band, s]
                    if D(x["M12"]) != D(x["M48"]):
                        raise ValueError("Modellwerte der Abstände verschieden")
                    preds.append(D(x["M12"]))
                m = sum(preds)/len(preds)
                measured, = averaged[1]
                check(common[band, name], mittel_b12_b48=measured, modell=m,
                      gemeinsamer_rest=measured-m, JK10=scatter(averaged[10]),
                      JK40=scatter(averaged[40]))
    decision = ("relevante_Trennung" if "relevante_Trennung" in status else
                "hinreichend_nahe" if set(status) == {"hinreichend_nahe"} else "unentschieden")
    if {compare[D("-1.6"), s]["gesamturteil_primaer"] for s in SIDES} != {decision}:
        raise ValueError("Abweichendes Gesamturteil")
    print(f"480 Eingabezeilen; 12 Kontrast- und 9 gemeinsame Profilzeilen bestätigt.")
    print(f"{len(errors)} Zahlenvergleiche; maximale absolute Abweichung {max(errors):.5E}.")
    print(f"Primäres Gesamturteil bestätigt: {decision}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("daten", type=Path)
    parser.add_argument("vorhersage", type=Path)
    args = parser.parse_args()
    verify(args.daten, args.vorhersage)
