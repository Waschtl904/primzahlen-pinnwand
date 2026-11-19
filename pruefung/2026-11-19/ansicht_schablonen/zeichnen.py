#!/usr/bin/env python3
"""Exact residue-class illustration; no prime counting or fitted quantities."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle
from matplotlib.cm import ScalarMappable

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'lokale_projektion' / 'stufe_a.json'
H = 12

def chi(a, ell):
    assert a % ell
    return 1 if pow(a % ell, (ell - 1)//2, ell) == 1 else -1

def local(a, ell):
    c = -F(chi(H, ell), ell-2)
    w = F(ell-1, ell-2) if a % ell != H % ell else F(0)
    q = 1 + c*chi(a, ell)
    return w, q, w-q

rows = {}
for a in range(35):
    if gcd(a, 35) != 1:
        continue
    w5, q5, r5 = local(a, 5)
    w7, q7, r7 = local(a, 7)
    rows[a] = (w5*w7, q5*q7, w5*w7-q5*q7)

reference = json.loads(SOURCE.read_text())
assert len(rows) == 24
for row in reference['rows']:
    assert rows[row['n']] == tuple(F(row[k]) for k in ['W','Q','R'])
for kind in range(4):
    moment = sum((values[2] * (chi(a, 5) if kind & 1 else 1)
                  * (chi(a, 7) if kind & 2 else 1)
                  for a, values in rows.items()), F(0))/24
    assert moment == 0
assert sum(v[2]**2 for v in rows.values())/24 == F(4,9)

plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':12,
                     'pdf.fonttype':42, 'svg.fonttype':'none'})
bg = '#f8f6ef'
ink = '#24313c'
cmap = LinearSegmentedColormap.from_list('signed', ['#a44d22', '#fffdf7', '#1c678b'])
norm = Normalize(-1.6, 1.6)
fig = plt.figure(figsize=(16.54, 11.69), facecolor=bg)
fig.text(.045,.952,'Was die Legendre-Schablone weglässt',fontsize=28,
         weight='bold',color=ink,va='top')
fig.text(.045,.906,'Abstand 12 · größere Zahl · exakte lokale Restklassenrechnung',
         fontsize=15,color=ink)
titles = ['Volle lokale Maske', 'Legendre-Projektion', 'Verbleibender Rest']
symbols = [r'$W$', r'$Q$', r'$R=W-Q$']
xs = [.045,.365,.685]

def fraction_text(v):
    if v.denominator == 1:
        return str(v.numerator)
    return r'$'+('-' if v < 0 else '')+r'\frac{'+str(abs(v.numerator))+r'}{'+str(v.denominator)+r'}$'

def draw_cell(ax, x, y, a, value):
    if value is None:
        ax.add_patch(Rectangle((x,y),1,1,facecolor='#e1e3e2',edgecolor=bg,linewidth=1.4))
        ax.text(x+.10,y+.20,str(a),fontsize=8.5,color='#707978',ha='left',va='center')
        ax.text(x+.55,y+.59,'–',fontsize=14,color='#87908f',ha='center',va='center')
        return
    rgba=cmap(norm(float(value)))
    lum=.2126*rgba[0]+.7152*rgba[1]+.0722*rgba[2]
    textcolor='white' if lum < .48 else ink
    ax.add_patch(Rectangle((x,y),1,1,facecolor=rgba,edgecolor=bg,linewidth=1.4))
    ax.text(x+.10,y+.20,str(a),fontsize=8.5,color=textcolor,ha='left',va='center')
    ax.text(x+.56,y+.59,fraction_text(value),fontsize=15,color=textcolor,ha='center',va='center')

for col, x in enumerate(xs):
    fig.text(x,.861,titles[col],fontsize=18,weight='bold',color=ink)
    fig.text(x+.276,.861,symbols[col],fontsize=21,color=ink,ha='right')
    fig.text(x,.829,'MODULO 5 · Einheiten 1, 2, 3, 4',fontsize=10.5,color='#5a656a')
    ax=fig.add_axes([x,.740,.276,.076]);ax.set_xlim(0,4);ax.set_ylim(1,0);ax.axis('off')
    for k,a in enumerate(range(1,5)):
        draw_cell(ax,k,0,a,local(a,5)[col])
    fig.text(x,.699,'MODULO 35 · vollständige Restklassen 0 bis 34',fontsize=10.5,color='#5a656a')
    ax=fig.add_axes([x,.287,.276,.395]);ax.set_xlim(0,5);ax.set_ylim(7,0);ax.axis('off')
    for a in range(35):
        draw_cell(ax,a%5,a//5,a,rows[a][col] if a in rows else None)

fig.text(.045,.255,'Zellenecke: Restklasse a   ·   Zellmitte: exakter Wert   ·   Grau: keine Einheit modulo 35',
         fontsize=11,color='#5a656a')
fig.text(.045,.206,'Für quadratische Muster hebt sich der Rest unter Gleichverteilung exakt auf.',
         fontsize=18,weight='bold',color=ink)
fig.text(.045,.168,r'Unter Gleichverteilung:  $\langle R,1\rangle=\langle R,\chi_5\rangle='
         r'\langle R,\chi_7\rangle=\langle R,\chi_5\chi_7\rangle=0$,   aber  $\langle R,R\rangle=4/9$.',
         fontsize=14,color=ink)
fig.text(.045,.132,'Offene Frage: Wie groß bleibt seine Kopplung an den Musterkern in den tatsächlichen Primzahldaten?',
         fontsize=13,color=ink)
cax=fig.add_axes([.045,.064,.35,.019])
cb=fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),cax=cax,orientation='horizontal',ticks=[-1.6,-.8,0,.8,1.6])
cb.ax.set_xticklabels(['−1,6','−0,8','0','0,8','1,6']);cb.ax.tick_params(labelsize=9,length=2)
cb.outline.set_visible(False)
fig.text(.418,.069,'Orange: negativ   ·   Hell: null   ·   Blau: positiv',fontsize=11,color='#5a656a')
fig.text(.955,.025,'Arbeitsansicht · 19.11.2026 · keine Primzahlzählung',ha='right',fontsize=9,color='#5a656a')
for ext in ['png','pdf']:
    fig.savefig(ROOT/f'Legendre_Schablone_und_Rest.{ext}',dpi=200,facecolor=bg)
plt.close(fig)
print('24 Restklassen und vier Orthogonalitäten exakt geprüft; PNG und PDF erzeugt.')
