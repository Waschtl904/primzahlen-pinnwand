#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versuch 5: gemeinsame Lesefunktionen für die Zähldateien von versuch5_zaehlen.py (keine eigene Rechnung)."""
import math
import os

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
AUS = os.path.join(HIER, "ausgabe", "versuch5")
FAMILIEN = ("-4", "8", "-8")
SEITEN = ("gross", "klein")


class Abschnitt:
    """Eine Zähldatei. Größen wie in Versuch 4: x = lo·√2, E = N/√x, b = Messwert einer Führerklasse / E, k = ΔK/E.
    Klassen hier in halben Zehnerpotenzen (je zwei Viertelklassen der Datei), benannt nach log10(y) ihrer Mitte."""

    def __init__(self, name):
        d = np.load(os.path.join(AUS, name + ".npz"))
        self.name = name
        self.lo = int(d["lo"])
        self.abstaende = [int(h) for h in d["abstaende"]]
        self.log_x = math.log10(self.lo * math.sqrt(2))
        self.paare = d["paare"]                          # Abstand, Block
        self.dK = d["dK"]                                # Abstand, Seite, Block
        self.sac4 = d["summe_ac"]                        # Abstand, Seite, Block, Familie, Viertelklasse
        self.saa4 = d["summe_a2"]                        # Abstand, Seite, Familie, Viertelklasse
        self.nb = self.paare.shape[1]
        kanten = d["kanten"]
        self.log_y4 = self.log_x - (kanten[:-1] + kanten[1:]) / 2
        self.sac = self.sac4.reshape(*self.sac4.shape[:4], -1, 2).sum(axis=-1)
        self.saa = self.saa4.reshape(*self.saa4.shape[:3], -1, 2).sum(axis=-1)
        self.log_y = self.log_x - (kanten[:-1:2] + kanten[2::2]) / 2

    def seite(self, h, s, familien=(0, 1, 2), viertel=False):
        """b je Klasse (Summe über die gewählten Familien), Fehler im Münzwurf-Modell, Blockbeiträge zu b, k, N, E."""
        ih, i_s = self.abstaende.index(h), SEITEN.index(s)
        n = int(self.paare[ih].sum())
        einheit = n / math.sqrt(10 ** self.log_x)
        sac, saa = (self.sac4, self.saa4) if viertel else (self.sac, self.saa)
        f = list(familien)
        nenner = saa[ih, i_s][f].sum(axis=0)
        b_block = sac[ih, i_s][:, f].sum(axis=1) / nenner / einheit      # Block, Klasse
        return dict(b=b_block.sum(axis=0), fehler=np.sqrt(n / nenner) / einheit, b_block=b_block,
                    k=float(self.dK[ih, i_s].sum()) / einheit, dK=int(self.dK[ih, i_s].sum()), n=n, einheit=einheit,
                    anteil_block=self.paare[ih] / n)

    def klasse(self, log_y, viertel=False):
        ly = self.log_y4 if viertel else self.log_y
        j = int(np.argmin(np.abs(ly - log_y)))
        assert abs(ly[j] - log_y) < 0.02, (self.name, log_y, ly[j])
        return j
