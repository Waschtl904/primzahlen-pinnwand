#!/usr/bin/env python3
"""Exact rational local projection on (Z/35Z)^*. No prime-number sieve."""
from fractions import Fraction as F
from math import gcd, sqrt
from pathlib import Path
import json

ROOT=Path(__file__).parent
H=12

def chi(a,p):
    a%=p
    if not a:return 0
    k=pow(a,(p-1)//2,p)
    return 1 if k==1 else -1

def local(a,p):
    c=-F(chi(H,p),p-2)
    w=F(p-1,p-2) if a%p!=H%p else F(0)
    q=1+c*chi(a,p)
    return w,q,w-q

rows=[]
for n in range(1,35):
    if gcd(n,35)!=1:continue
    w5,q5,r5=local(n,5);w7,q7,r7=local(n,7)
    row=dict(n=n,a5=n%5,a7=n%7,chi5=chi(n,5),chi7=chi(n,7),
             w5=w5,q5=q5,r5=r5,w7=w7,q7=q7,r7=r7,
             W=w5*w7,Q=q5*q7,R=w5*w7-q5*q7,
             r5q7=r5*q7,q5r7=q5*r7,r5r7=r5*r7)
    assert row['R']==row['r5q7']+row['q5r7']+row['r5r7']
    rows.append(row)
assert len(rows)==24

def avg(values):return sum(values,F(0))/len(values)
names=['W','Q','R','r5q7','q5r7','r5r7']
stats={}
for name in names:
    z=[r[name] for r in rows]
    norm2=avg([x*x for x in z])
    stats[name]={'mean':avg(z),'L2_squared':norm2,'L2_float':sqrt(norm2),
                 'L1':avg([abs(x) for x in z]),'max_abs':max(abs(x) for x in z)}
moments={key:avg([r['R']*f(r) for r in rows]) for key,f in {
    '1':lambda r:1,'chi5':lambda r:r['chi5'],'chi7':lambda r:r['chi7'],
    'chi5chi7':lambda r:r['chi5']*r['chi7'],'Q':lambda r:r['Q'],
    'W':lambda r:r['W']}.items()}
assert all(moments[k]==0 for k in ['1','chi5','chi7','chi5chi7','Q'])
terms=['r5q7','q5r7','r5r7']
gram={a:{b:avg([r[a]*r[b] for r in rows]) for b in terms} for a in terms}
assert all(gram[a][b]==0 for a in terms for b in terms if a!=b)
assert stats['W']['L2_squared']==stats['Q']['L2_squared']+stats['R']['L2_squared']
projection_coeffs={name:{key:avg([r[name]*f(r) for r in rows]) for key,f in {
    '1':lambda r:1,'chi5':lambda r:r['chi5'],'chi7':lambda r:r['chi7'],
    'chi5chi7':lambda r:r['chi5']*r['chi7']}.items()} for name in ['W','Q']}
assert projection_coeffs['W']==projection_coeffs['Q']
relative={'L2_R_over_W_squared':stats['R']['L2_squared']/stats['W']['L2_squared'],
          'L2_R_over_W_float':sqrt(stats['R']['L2_squared']/stats['W']['L2_squared']),
          'L2_R_over_Q_squared':stats['R']['L2_squared']/stats['Q']['L2_squared'],
          'max_R_over_max_W':stats['R']['max_abs']/stats['W']['max_abs']}
result={'h':H,'side':'upper','modulus':35,'measure':'uniform on 24 units; all norms use normalized arithmetic mean',
        'rows':rows,'statistics':stats,'moments_of_R':moments,'component_gram':gram,
        'projection_coefficients':projection_coeffs,'relative':relative,
        'general_formula':{'assumption':'odd prime l does not divide h; uniform measure on nonzero residues',
         'E_r2':'(l-3)/(l-2)^2','E_abs_r':'2*(l-3)/((l-1)*(l-2))',
         'max_abs_r':'(l-3)/(l-2) for l>=5; zero for l=3',
         'E_w2':'(l-1)/(l-2)','E_q2':'1+1/(l-2)^2'}}
def convert(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {k:convert(v) for k,v in x.items()}
    if isinstance(x,list):return [convert(v) for v in x]
    return x
(ROOT/'stufe_a.json').write_text(json.dumps(convert(result),indent=2))

lines=['# Stufe A: exakte lokale Projektion für h=12, größere Seite','',
       'Gleichmäßiges Mittel über die 24 Einheiten modulo 35; alle Zahlen sind exakt rational.',
       '', '| n | n mod 5 | n mod 7 | χ₅ | χ₇ | W | Q | R=W−Q | r₅q₇ | q₅r₇ | r₅r₇ |',
       '|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:lines.append('| '+' | '.join(str(r[k]) for k in ['n','a5','a7','chi5','chi7','W','Q','R','r5q7','q5r7','r5r7'])+' |')
lines+=['','## Normen und Mittelwerte','','| Funktion | Mittel | L²-Norm² | L²-Norm ≈ | L¹-Norm | Maximum Betrag |','|---|---:|---:|---:|---:|---:|']
for name,s in stats.items():lines.append(f"| {name} | {s['mean']} | {s['L2_squared']} | {s['L2_float']:.10f} | {s['L1']} | {s['max_abs']} |")
lines+=['','## Orthogonalitäten','','| Testfunktion f | E(Rf) |','|---|---:|']
for k,v in moments.items():lines.append(f'| {k} | {v} |')
lines+=['','## Projektion und Grenzen','',
        'Q ist genau die orthogonale Projektion von W auf span{1, χ₅, χ₇, χ₅χ₇}. Ihre Koeffizienten sind 1, 1/3, 1/5, 1/15.',
        'Stärker formuliert: Q = E(W | χ₅, χ₇). Daher ist E(R f(χ₅,χ₇))=0 für jede Funktion der beiden Legendre-Vorzeichen, nicht nur für eines der drei nichtkonstanten Basisprodukte.',
        'Die drei Restterme sind paarweise orthogonal. Ihre quadrierten Normen addieren sich zu 4/9.',
        'Daher ||R||₂/||W||₂ = sqrt(5/18) ≈ 0,5270463; der ausgelassene Anteil der quadrierten Norm ist 5/18.',
        'Dieser nicht kleine Rest widerlegt das projizierte Modell nicht: Er koppelt exakt nicht an den genannten quadratischen Projektionsraum.',
        'Für einen beliebigen globalen Gewichtskern K gilt dagegen nur E(RK)=E(R(K−P K)) und |E(RK)|≤(2/3)||K−P K||₂.',
        'Beispielsweise E(RW)=4/9 zeigt, dass allgemeine Gewichtungen nicht automatisch ausgelöscht werden. Das ist ein algebraischer Kontrollfall, keine Aussage über den tatsächlichen Primzahlkern.',
        'Zur tatsächlichen Kopplung mit Primzahl- und Mustergewichten sind deren bedingte Restklassenmittel erforderlich. Diese werden hier nicht erzeugt oder vorausgesetzt.',
        '', '## Allgemeine lokale Restnorm','',
        'Für eine ungerade Primzahl ℓ∤h, Gleichverteilung auf den ℓ−1 Einheiten, c=−χℓ(h)/(ℓ−2), w=(ℓ−1)/(ℓ−2)·1(a≠h), q=1+cχ und r=w−q:',
        '', '- E(r)=E(rχ)=0.',
        '- E(w²)=(ℓ−1)/(ℓ−2), E(q²)=1+1/(ℓ−2)².',
        '- **E(r²)=(ℓ−3)/(ℓ−2)².**',
        '- E(|r|)=2(ℓ−3)/((ℓ−1)(ℓ−2)).',
        '- Für ℓ≥5: max|r|=(ℓ−3)/(ℓ−2); für ℓ=3 ist r identisch null.',
        '', 'Der Wert am ausgeschlossenen Rest h ist −(ℓ−3)/(ℓ−2). An den (ℓ−3)/2 übrigen Resten mit χ(a)=χ(h) ist er 2/(ℓ−2), an den Resten mit entgegengesetztem Symbol null.',
        'Falls ℓ|h, gibt es auf den Einheiten keinen zusätzlichen Ausschluss; dann ist die korrekt normierte lokale Dichte w=q=1 und r=0.',
        '', 'Reproduktion: `python stufe_a.py`. Ausschließlich Standardbibliothek; keine Primzahlsiebe oder Zufallssimulationen.']
(ROOT/'STUFE_A.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(convert({k:result[k] for k in ['statistics','moments_of_R','component_gram','projection_coefficients','relative']}),indent=2))
