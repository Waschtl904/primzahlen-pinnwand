#!/usr/bin/env python3
"""Erzeugt aus den beiden CSV-Tabellen die Blockansicht für GitHub."""
import argparse
import csv
from pathlib import Path


def lesen(pfad):
    with pfad.open(encoding="utf-8", newline="") as datei:
        return list(csv.DictReader(datei))


def zahl(x):
    return f"{x:+.3f}".replace(".", ",").replace("-", "−")


def zeichnen(pfad, bloecke):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patches import Rectangle

    farben = LinearSegmentedColormap.from_list("beitraege", ["#a14115", "#f7f5ef", "#006476"])
    fig, ax = plt.subplots(figsize=(11.5, 3.35), layout="constrained")
    werte = [[bloecke[i, h] for i in range(1, 41)] for h in (18, 24, 30)]
    bild = ax.imshow(werte, cmap=farben, interpolation="nearest", aspect="auto",
                     vmin=-1.3, vmax=1.3, extent=(0.5, 40.5, 3.5, 0.5))
    for x in (10.5, 20.5, 30.5):
        ax.axvline(x, color="#3e4950", linewidth=1)
    ax.add_patch(Rectangle((10.52, .52), 7.96, 2.96, edgecolor="#17282a", facecolor="none", lw=1.6))
    ax.set_yticks([1, 2, 3], ["h = 18", "h = 24", "h = 30"])
    ticks = [1, 5, 10, 15, 20, 25, 30, 35, 40]
    ax.set_xticks(ticks)
    ax.set_xlabel("Räumlicher Block (je 25 Mio. Zahlen)")
    ax.set_title("Beitrag zum gekoppelten Fehlerunterschied bei log₁₀ y = −1,60", loc="left")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0, pad=5)
    skala = fig.colorbar(bild, ax=ax, location="bottom", fraction=.16, pad=.24, shrink=.65,
                         ticks=[-1.2, -.6, 0, .6, 1.2], aspect=50)
    skala.set_ticklabels(["−1,2", "−0,6", "0", "+0,6", "+1,2"])
    skala.set_label("Negativ zugunsten von Versuch 5                    Positiv zugunsten von Versuch 4")
    skala.outline.set_visible(False)
    fig.savefig(pfad, dpi=135, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path, help="Ordner mit blockbeitraege.csv und auslassungen.csv")
    parser.add_argument("--grafik", action="store_true", help="Zusätzlich die PNG-Grafik erstellen (Matplotlib)")
    args = parser.parse_args()
    zeilen = lesen(args.ordner / "blockbeitraege.csv")
    bloecke = {(int(r["block"]), int(r["h"])): float(r["vorteil_v4"]) for r in zeilen}
    einzel = {int(r["block_von"]): r for r in lesen(args.ordner / "auslassungen.csv")
              if r["auslassung"] == "Einzelblock"}
    abstaende = (18, 24, 30)
    text = [
        "# Die 40 Blöcke bei log₁₀ y = −1,60",
        "",
        "Links steht der additive Beitrag des Blocks zum Fehlerunterschied im vollen Abschnitt. "
        "Rechts steht der gesamte verbleibende Vorsprung nach dem Entfernen dieses Blocks und einer Neuberechnung. "
        "In beiden Fällen spricht ein positives Vorzeichen für Versuch 4. "
        "Die Blockgrenzen beziehen sich auf die kleinere Primzahl. Die linke Grenze ist offen, die rechte geschlossen.",
        "",
        "| Block | Intervall (Mio.) | Beitrag h=18 | Beitrag h=24 | Beitrag h=30 | Ohne Block, h=18 | Ohne Block, h=24 | Ohne Block, h=30 |",
        "|---:|:---|---:|---:|---:|---:|---:|---:|",
    ]
    for i in range(1, 41):
        aus = einzel[i]
        lo = int(aus["grenze_links_offen"]) // 10**6
        hi = int(aus["grenze_rechts_geschlossen"]) // 10**6
        werte = [bloecke[i, h] for h in abstaende]
        werte.extend(float(aus[f"v4_vorsprung_h{h}"]) for h in abstaende)
        text.append(f"| {i} | ({lo}, {hi}] | " + " | ".join(map(zahl, werte)) + " |")
    (args.ordner / "blocktabelle.md").write_text("\n".join(text) + "\n", encoding="utf-8")
    if args.grafik:
        zeichnen(args.ordner / "blockbild.png", bloecke)


if __name__ == "__main__":
    main()
