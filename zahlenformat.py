#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Deutsche Zahlenschreibweise für alle Blätter der Primzahlen-Pinnwand.

    1.234,5   Tausenderpunkt und Dezimalkomma, im Fließtext, in Tabellen und an den Achsen

deutsche_achsen(fig) stellt die Achsenbeschriftung eines fertigen Blatts um. Die Funktion wird unmittelbar vor dem
Speichern aufgerufen; danach dürfen sich die Achsen nicht mehr ändern.
"""
import re

from matplotlib.ticker import FuncFormatter, ScalarFormatter

_ZAHL = re.compile(r"^([−-]?)(\d+)(?:\.(\d+))?$")


def deutsch(text):
    """'-1234.50' -> '−1.234,50'. Alles, was keine einfache Dezimalzahl ist, bleibt unverändert."""
    m = _ZAHL.match(text.strip())
    if not m:
        return text
    vz, ganz, nach = m.groups()
    ganz = f"{int(ganz):,}".replace(",", ".")
    return ("−" if vz else "") + ganz + ("," + nach if nach else "")


def deutsche_achsen(fig):
    fig.canvas.draw()                                    # legt die Beschriftung fest, die matplotlib selbst wählen würde
    for ax in fig.axes:
        if ax.name != "rectilinear":
            continue
        for achse in (ax.xaxis, ax.yaxis):
            alt = achse.get_major_formatter()
            if not isinstance(alt, ScalarFormatter) or achse.get_scale() != "linear":
                continue
            assert not alt.get_offset(), "Achse mit Versatz- oder Zehnerpotenz-Angabe: bitte von Hand beschriften"
            achse.set_major_formatter(FuncFormatter(lambda wert, pos, f=alt: deutsch(f(wert, pos))))


if __name__ == "__main__":
    assert deutsch("1.5") == "1,5" and deutsch("-0.25") == "−0,25" and deutsch("−3000") == "−3.000"
    assert deutsch("1000000") == "1.000.000" and deutsch("0") == "0" and deutsch("10⁴") == "10⁴" and deutsch("17.5") == "17,5"
    print("OK")
