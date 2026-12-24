#!/usr/bin/env python3
"""Vorfestgelegte Auswertung des Vorzeichentests für Abstand 12."""
import argparse
import csv
import math
from pathlib import Path

import numpy as np


L = 31_622_760
SIDES = ("gross", "klein")
LABELS = (-2.1, -1.6, -1.1)
EPS = 0.02


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def write(path, fields, records):
    with path.open("w", encoding="utf-8", newline="") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(fields.split())
        writer.writerows(records)


def block_sums(rows):
    n = np.zeros((2,40,35), dtype=np.int64)
    weights = np.zeros((2,40,35,3))
    seen = set()
    for r in rows:
        i, b, a = SIDES.index(r["seite"]), int(r["block"])-1, int(r["rest35"])
        key = i,b,a
        if not (0 <= b < 40 and 0 <= a < 35) or key in seen:
            raise ValueError(f"Unzulässige oder doppelte Zelle {key}")
        seen.add(key)
        n[key] = int(r["n_einzel"])
        weights[key] = [float(r["w_"+j]) for j in ("links","mitte","rechts")]
    if len(seen) != n.size or np.any(n<0) or not np.isfinite(weights).all() or np.any(weights[n==0]!=0):
        raise ValueError("Unvollständige oder widersprüchliche Zelltabelle")
    units = np.gcd(np.arange(35), 35)==1
    if np.any(n[:,:,~units]):
        raise ValueError("Primzahl mit durch 5 oder 7 teilbarem Rest")
    allowed = units & np.stack([np.gcd(np.arange(35)+s,35)==1 for s in (-12,12)])
    if not np.all(allowed.sum(axis=1)==15):
        raise ValueError("Unplausible Partnerreste")
    counts = np.stack((n.sum(axis=2), (n*allowed[:,None,:]).sum(axis=2)))
    sums = np.stack((weights.sum(axis=2), (weights*allowed[:,None,:,None]).sum(axis=2)))
    return counts, sums


def profiles(counts, sums, keep):
    n = counts[:,:,keep].sum(axis=2)
    if np.any(n<=0):
        raise ValueError("Leere Vergleichspopulation")
    return math.sqrt(L*math.sqrt(2))*sums[:,:,keep].sum(axis=2)/n[:,:,None]


def effect(p):
    gaps = p[1]-p[0]  # zulässige gegenüber allen Einzelprimzahlen
    return gaps[:,1]-(gaps[:,0]+gaps[:,2])/2


def location(row):
    left, middle, right = row
    if middle>max(left,right):
        return "Maximum"
    if middle<min(left,right):
        return "Minimum"
    if middle in (left,right):
        return "Gleichstand"
    return "zwischen_den_Nachbarn"


def side_decision(lo,hi):
    if lo>EPS:
        return "gestuetzt"
    if hi<EPS:
        return "gegen_die_festgelegte_Staerke"
    return "unentschieden"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for param in ("zellen", "modell", "ziel"):
        parser.add_argument(param, type=Path)
    args = parser.parse_args()
    counts,sums = block_sums(read(args.zellen))
    ids=np.arange(40)
    full=profiles(counts,sums,ids)
    delta=effect(full)
    group_jk, losses = {}, []
    for g in (40,10,4):
        width=40//g
        omitted=np.array([effect(profiles(counts,sums,ids//width!=k)) for k in range(g)])
        group_jk[g]=np.sqrt((g-1)/g)*np.linalg.norm(omitted-omitted.mean(axis=0),axis=0)
        losses.extend((g,k*width+1,(k+1)*width,*a) for k,a in enumerate(omitted))
    mrows=read(args.modell)
    m={(r["seite"],float(r["log_y_label"])): float(r["M"]) for r in mrows}
    if len(mrows)!=6 or len(m)!=6:
        raise ValueError("Sechs eindeutige Modellwerte erwartet")
    primary, secondary, states = [], [], []
    for i,side in enumerate(SIDES):
        sign = 1 if side=="gross" else -1
        value=sign*delta[i]
        radius=2*max(group_jk[10][i],group_jk[40][i])
        lo,hi=value-radius,value+radius
        state=side_decision(lo,hi)
        states.append(state)
        primary.append((side,delta[i],sign,value,group_jk[40][i],group_jk[10][i],
                        delta[i]-radius,delta[i]+radius,lo,hi,EPS,state))
        model=np.array([m[side,j] for j in LABELS])
        for j,kind in enumerate(("alle","zulaessig")):
            row=full[j,i]-model
            secondary.append((side,kind,*row,row[1]-row[0],row[1]-row[2],location(row)))
    if all(s=="gestuetzt" for s in states):
        joint="gestuetzt"
    elif "gegen_die_festgelegte_Staerke" in states:
        joint="gegen_die_festgelegte_Staerke"
    else:
        joint="unentschieden"
    args.ziel.mkdir(exist_ok=True,parents=True)
    write(args.ziel/"entscheidung.csv","seite delta_C erwartetes_vorzeichen orientiert JK40 JK10 band_roh_unten band_roh_oben band_orientiert_unten band_orientiert_oben relevanz urteil",primary)
    write(args.ziel/"restprofile.csv","seite gewichtung R_links R_mitte R_rechts mitte_minus_links mitte_minus_rechts lage_mitte",secondary)
    write(args.ziel/"auslassungen.csv","gruppen auslassung_ab_block auslassung_bis_block delta_C_gross delta_C_klein",losses)
    (args.ziel/"gesamturteil.txt").write_text(joint+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
