#!/usr/bin/env python3
"""Explorative Nachrechnung zu PR 5. Liest einen Checkout, schreibt nur nach stdout.

git clone -b versuch-5-folgeprobe https://github.com/Waschtl904/primzahlen-pinnwand.git
git -C primzahlen-pinnwand checkout --detach 40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b
python -B pinnwand_160.py primzahlen-pinnwand --audit > befunde.json

Python 3.10+ und NumPy, für --audit zusätzlich SciPy. --schnell lässt den
Endpunkt- und Keimvergleich aus. Keine Netzabfragen und keine Neuzählung.
Die Vorhersage und die vorab festgelegten Kriterien werden nie überschrieben.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np

REV = "40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b"
TARGET = -1.6
SEC = ("1e8", "3e8", "1e9", "3e9")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_files(root, audit):
    """Input mit Git-Objekten vergleichen, auch in einem Checkout ohne .git."""
    hashes = {
        "ausgabe/versuch4/modell.json": "cf4bf059b05f9790b688d6115a3a7bb8b5cf2b6d",
        "ausgabe/versuch5/ergebnis.json": "a8b0c87bc086ee32f014c7e97fe25c6190d6fc3e",
        "ausgabe/versuch5/erkundung_1e8.npz": "48f658b8282ecc74a54de78db9577eb8a9af7418",
        "ausgabe/versuch5/erkundung_1e9.npz": "9207c30f4f4ccc8f427de669ea83ec05c878ce94",
        "ausgabe/versuch5/erkundung_3e8.npz": "8cd4e1245513897461eed67a15fb37d8db5305f7",
        "ausgabe/versuch5/erkundung_3e9.npz": "9697c3d1ccc885024786485f7e273a9d6f1b218f",
        "ausgabe/versuch5/test_1e9.npz": "c4a87d45b80e28adde1d81dfb67cac9d8bc9b74d",
        "ausgabe/versuch5/theorie_alt_1e10.json": "ff4c140e7e7b5078739e01b12a774b07ba3f77d4",
        "ausgabe/versuch5/theorie_alt_1e11.json": "ce242c4bfd5fe3c016bea777a3d31564cadc57b9",
        "ausgabe/versuch5/theorie_alt_1e8.json": "029c6581203cbb211d14e05b90b63bc949c31592",
        "ausgabe/versuch5/theorie_alt_1e9.json": "a309a5feb311a04e1f812f570842a215c445082f",
        "ausgabe/versuch5/theorie_erkundung_1e8.json": "b4ed191ea0701d129958a84d5ee5484f428bcca5",
        "ausgabe/versuch5/theorie_erkundung_1e9.json": "fc24e0c2a9e8a580cfe6d0c2a7fc509642273d27",
        "ausgabe/versuch5/theorie_erkundung_3e8.json": "b93867506868a30f232387bacfdec7e10ff60d2e",
        "ausgabe/versuch5/theorie_erkundung_3e9.json": "de9d39d6e7f1c8312a36f0b59d957af8068db473",
        "ausgabe/versuch5/vorhersage.json": "d5467303e8f88e8dd39bae62944ef3e20115342c",
        "pruefung/2026-11-19/versuch5/stats/check_stats.py": "b6384f3c289174bb1d989a8d4d03f006f424508b",
        "versuch5_lesen.py": "25ea87925943410f8e118d275d0dd38e723de4ee",
        "versuch5_theorie.py": "80c4421ab2634242957335a560417b98211a6b0b",
    }
    for name, expected in hashes.items():
        if not audit and ('check_stats' in name or 'versuch4/' in name):
            continue
        b = (root / name).read_bytes()
        # Git erwartet LF. Checkout mit automatischer CRLF-Wandlung mitprüfen.
        if name.endswith(('.py', '.json')):
            b = b.replace(b'\r\n', b'\n')
        if hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest() != expected:
            raise ValueError(f"Datei weicht von {REV} ab: {name}")


def old_audit(root):
    """Die bisherige Auswertung nur in einer temporären Kopie aufrufen."""
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "check_stats.py"
        shutil.copyfile(root / "pruefung/2026-11-19/versuch5/stats/check_stats.py", p)
        subprocess.run([sys.executable, "-B", str(p), str(root)], check=True,
                       cwd=tmp, stdout=subprocess.DEVNULL)
        a = read(p.with_name("stats_check.json"))
        if not a["all_pass"] or a["comparisons"] != 255:
            raise ValueError("Statistikabgleich fehlgeschlagen")
        return {k: a[k] for k in ("all_pass", "comparisons", "max_abs_error")}


def se(z, k=1):
    """Benachbarte Blöcke aller Seiten synchron bündeln. z ist bereits zentriert."""
    z = z.reshape(len(z)//k, k, *z.shape[1:]).sum(axis=1)
    return np.linalg.norm(z, axis=0) * np.sqrt(len(z)/(len(z)-1))


def corr(x, y):
    return np.corrcoef(x, y)[0, 1]


class Data:
    def __init__(self, names, b, p, v):
        self.names, self.b, self.p, self.v = names, b, p, v
        self.total = b.sum(0)
        self.d = self.total - v
        self.r = b - p * self.total
        self.m = self.r.mean(1)
        np.testing.assert_allclose(p.sum(0), 1, atol=1e-14, rtol=0)

    def subset(self, keep):
        ix = [i for i, n in enumerate(self.names) if keep(n)]
        return Data([self.names[i] for i in ix], self.b[:, ix], self.p[:, ix], self.v[ix])

    def stats(self):
        # Originalprogramm zentriert mit dem über Seiten gemittelten Paaranteil.
        orig = self.b.mean(1) - self.p.mean(1)*self.total.mean()
        # Diagnose des Einflusses eines Blocks bei festgehaltenem Gesamtmodell.
        loo = ((self.total - self.b)/(1-self.p) - self.v).mean(1)
        return dict(mittel=self.d.mean(), positiv=int(sum(self.d > 0)), seiten=len(self.d),
                    fehler_original=se(orig), fehler_seitenweise=se(self.m),
                    fehler_bei_fiktiver_unabhaengigkeit=np.linalg.norm(se(self.r))/len(self.d),
                    z_block=self.d.mean()/se(orig), z_mit_toleranz=self.d.mean()/np.hypot(se(orig), .02),
                    ohne_einen_block=[loo.min(), loo.max()],
                    fehler_je_gruppengroesse={k:se(self.m,k) for k in [1,2,4,5,10]},
                    lag1=corr(self.m[:-1],self.m[1:]))


def load(root, name):
    from versuch5_lesen import Abschnitt, SEITEN
    a = Abschnitt(name)
    f = "vorhersage" if name == "test_1e9" else "theorie_"+name
    t = read(root / "ausgabe/versuch5" / (f+".json"))
    names = [f"{h}_{s}" for h in a.abstaende for s in SEITEN]
    if a.nb != 40 or t["lo"] != a.lo or names != list(t["seiten"]):
        raise ValueError(name)
    with np.load(root / "ausgabe/versuch5" / (name+".npz")) as z:
        if int(z["hi"]) != 2*a.lo or a.lo % a.nb:
            raise ValueError(name)
    sides = [a.seite(h, s) for h in a.abstaende for s in SEITEN]
    p = np.column_stack([s["anteil_block"] for s in sides])
    out = {}
    for i, cls in enumerate(t["klassen"]):
        ly = cls["log_y"]
        j = a.klasse(ly)
        b = np.column_stack([s["b_block"][:, j] for s in sides])
        v = np.array([t["seiten"][n]["theorie"][i] for n in names])
        dat = Data(names, b, p, v)
        if f != "vorhersage":
            for attr, calc in [("b", dat.total), ("blockfehler", se(dat.r))]:
                np.testing.assert_allclose(calc, [t["seiten"][n][attr][i] for n in names],
                                           rtol=0, atol=2e-12)
        out[ly] = dat
    return a.lo, out


def contrast(a,b):
    return dict(differenz=a.d.mean()-b.d.mean(), fehler=se(a.m-b.m), r=corr(a.m,b.m))


def neighboring(frames):
    a, b, c = [frames[t] for t in (-1.1, TARGET, -2.1)]
    return [b.d.mean()-(a.d.mean()+c.d.mean())/2, se(b.m-(a.m+c.m)/2)]


def by_section(all_frames):
    out = {}
    for s, ly in zip(SEC, [-2.6,-2.1,-1.6,-1.1]):
        lo, frames = all_frames[s]
        dat = frames[TARGET]
        out[s] = dict(lo=lo, **dat.stats(),
                      positive_abstandsmittel=int(sum(dat.d.reshape(-1,2).mean(1)>0)),
                      nachbarkontrast=neighboring(frames),
                      festes_fuehrerband=[frames[ly].d.mean(),se(frames[ly].m)],
                      klassenmittel={y:[f.d.mean(),se(f.m)] for y,f in frames.items()})
    return out


def legacy(root):
    out = {}
    for s in ["1e8","1e9","1e10","1e11"]:
        t = read(root / "ausgabe/versuch5" / ("theorie_alt_"+s+".json"))
        k = [c["log_y"] for c in t["klassen"]].index(TARGET)
        vals = {n:x["b"][k]-x["theorie"][k] for n,x in t["seiten"].items()}
        out[s] = dict(mittel=np.mean(list(vals.values())), positiv=sum(v>0 for v in vals.values()),
                      nur_2_4=np.mean([v for n,v in vals.items() if n.startswith(("2_","4_"))]),
                      seiten=vals)
    return out


def profil(lo, bounds, names, nblock, seed=0):
    """Explorative Zerlegung der unveränderten Theorie in Endpunktdifferenzen.

    Die Normierung E bleibt die des ganzen Abschnitts. Kein Nachfitten.
    H hängt bei festem Q nur vom Muster und vom Endpunkt ab. Die gemeinsame
    Berechnung für alle Seiten spart die Wiederholung derselben H-Werte.
    """
    import versuch5_theorie as th
    k = th.Klasse(*bounds, keim=seed)
    grid = np.arange(nblock + 1) / nblock + 1.0
    f = np.zeros((len(grid), len(names)))
    qmap = {}
    weights = []
    for col, name in enumerate(names):
        h, s = name.split('_')
        a, den = k.gewichte(int(h), s)
        weights.append(a / den.sum())
        for q, c, mask, parity, phi, divs in th.schieflagen(int(h), s):
            if q not in qmap:
                qmap[q] = (mask, parity, phi, divs, np.zeros(len(names)))
            qmap[q][-1][col] = c
    weights = np.asarray(weights)
    for q, (mask, parity, phi, divs, c) in qmap.items():
        # Bei gleichem Q variiert nur das Vorzeichen von c oder es ist null.
        size = th.N_GROSS if max(abs(c)) >= th.C_GROSS else th.N_KLEIN
        n = min(k.anzahl, size)
        ix = k.reihenfolge[:n]
        ok = (k.maske[ix] & mask) == 0
        if not ok.any():
            continue
        z = lo / k.d[ix] / q
        even = k.gerade[ix] if parity == 1 else 1 - k.gerade[ix]
        fac = k.phi[ix] * phi
        mat = np.array([k.h_funktion(n, ok, t*z, even, fac, divs) for t in grid])
        w = weights[:, ix] * ok * c[:, None]
        f += (-2**0.25 * k.anzahl / n) * np.sqrt(grid[:, None]) * (mat @ w.T)
    return np.diff(f, axis=0)


def profile_check(joint):
    # Erst 22 Erkundungsseiten, dann 6 Testseiten.
    args = (10**9, (10.5, 11.), joint.names)
    inc = profil(*args, 40)
    np.testing.assert_allclose(inc.sum(0), joint.v, rtol=0, atol=1e-11)
    raw = joint.b - inc
    centered = raw - joint.p*joint.d
    out = {"max_endpunktfehler": np.max(abs(inc.sum(0)-joint.v))}
    for key, ix in [("test",slice(22,None)), ("erkundung",slice(None,22)), ("alle",slice(None))]:
        z = centered[:,ix].mean(1)
        r = raw[:,ix].mean(1)
        out[key] = dict(viertelbeitrag=r.reshape(4,10).sum(1), blockbeitraege=r, lag1=corr(z[:-1],z[1:]),
                        fehler_je_gruppengroesse={k:se(z,k) for k in [1,2,4,5,10]})
    x, y = centered[:,22:].mean(1), centered[:,:22].mean(1)
    out.update(r=corr(x,y), fehler_differenz=se(x-y))
    # Separate Sensitivitätsrechnung zum Einfluss der Musterstichprobe.
    # Die eingefrorenen Werte bleiben Referenz aller übrigen Rechnungen.
    out["keimkontrolle"] = {}
    for seed in range(1,6):
        diff = profil(*args, 1, seed=seed)[0] - joint.v
        out["keimkontrolle"][seed] = dict(test=diff[22:].mean(), erkundung=diff[:22].mean(),
                                            max_abs_einzelseite=np.max(abs(diff)))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo", type=Path, nargs="?", default=Path("."))
    p.add_argument("--schnell", action="store_true")
    p.add_argument("--audit", action="store_true")
    args = p.parse_args()
    root = args.repo.resolve()
    check_files(root, args.audit)
    sys.path.insert(0, str(root))
    result = dict(status="Explorativ, nach der Messung. Keine geeichten p-Werte.", stand=REV)
    if args.audit:
        result["vorpruefung"] = old_audit(root)
    all_frames = {s:load(root,"erkundung_"+s) for s in SEC}
    tl, tf = load(root, "test_1e9")
    el, ef = all_frames["1e9"]
    t, e = tf[TARGET], ef[TARGET]
    if tl!=el or set(e.names).intersection(t.names) or len(e.names)!=22 or len(t.names)!=6:
        raise ValueError("Blockzuordnung unklar")
    joint = Data(e.names+t.names, np.c_[e.b,t.b], np.c_[e.p,t.p], np.r_[e.v,t.v])
    result["test"] = t.stats()
    expected = read(root/"ausgabe/versuch5/ergebnis.json")["B_klasse"]["-1.6"]
    np.testing.assert_allclose([result["test"][k] for k in ["mittel","fehler_original","z_mit_toleranz"]],
                               expected, atol=1e-12, rtol=0)
    result["test_nachbarkontrast"] = neighboring(tf)
    result["test_seiten"] = {n:dict(vorhersage=t.v[i],messung=t.total[i],rest=t.d[i],
                                    fehler=se(t.r[:,i]),z_block=t.d[i]/se(t.r[:,i]),
                                    z_mit_toleranz=t.d[i]/np.hypot(se(t.r[:,i]),.02))
                             for i,n in enumerate(t.names)}
    result["test_seiten_kovarianz"] = (40/39)*(t.r.T@t.r)
    result["test_ohne_30_gross"] = t.subset(lambda n:n!="30_gross").stats()
    result["test_ohne_30"] = t.subset(lambda n:not n.startswith("30_")).stats()
    result["30_gross_minus_rest"] = contrast(t.subset(lambda n:n=="30_gross"),
                                              t.subset(lambda n:n!="30_gross"))
    result["test_minus_erkundung"] = contrast(t,e)
    result["gemeinsam"] = joint.stats()
    result["erkundung"] = by_section(all_frames)
    result["versuch4"] = legacy(root)
    others = [all_frames[s][1][TARGET] for s in SEC if s!="1e9"]
    delta = np.mean([x.d.mean() for x in others])
    err = np.linalg.norm([se(x.m) for x in others])/len(others)
    result["vergleich_unter_unkorrelierten_abschnitten"] = dict(
        andere=[delta,err], ziel_minus_andere=[e.d.mean()-delta,np.hypot(err,se(e.m))],
        vier_gleich_gewichtet=[(3*delta+e.d.mean())/4,np.hypot(3*err,se(e.m))/4])
    if not args.schnell:
        result["profil"] = profile_check(joint)
    print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False,
                     default=lambda x:x.tolist()))


if __name__ == "__main__":
    main()
