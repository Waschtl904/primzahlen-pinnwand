#!/usr/bin/env python3
"""Explorative Nachzählung zu PR 5, Stand 40d905b. Python >=3.10 mit NumPy.
Aufruf: python -B radtest.py /pfad/zum/checkout
Ausgaben im aktuellen Verzeichnis. Liest das Projekt, schreibt dort nichts.
Die zwei Endpunkte je Paar werden dem Block der kleineren Zahl zugerechnet.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, time, json, math, csv
from pathlib import Path
import numpy as np
ROOT=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'pruefung/2026-11-19/versuch5/counts'))
import pilot_v5 as pilot
from versuch5_lesen import Abschnitt, SEITEN
from numpy.testing import assert_allclose
BASE=[6,12,18]
MULT=[1,2,3,4,6,8,9,12]
H=np.array([[base*m*m for m in MULT] for base in BASE],dtype=np.int64)
# Je Familie Indizes (kleinerer, größerer Abstand) für gemeinsame Endpunkte.
COMPARE=[(i,j,k) for i in range(len(BASE)) for j in range(len(MULT))
         for k in range(j+1,len(MULT))]
LO=10**9
WIDTH=LO//40
def patterns():
    """10^10.5 <= d < 10^11, exakter Vergleich mit d²."""
    rows=[]
    def rec(i,u,mask):
        for psi,f in [(-4,4),(8,8),(-8,8)]:
            if 10**21<=(f*u)**2<10**22:
                rows.append((psi,mask))
        for j in range(i,len(pilot.L)):
            v=u*pilot.L[j]
            if 4*v>=10**11:break
            rec(j+1,v,mask|(1<<j))
    rec(0,1,0)
    assert len(rows)==92358
    return rows

def run():
    start=time.monotonic()
    rows=patterns()
    tab={}
    for g in BASE:
        for side in SEITEN:
            z,den,*_=pilot.score_tables(g,side,rows)
            tab[g,side]=z
    # Dimensionen: Familie, Faktorindex, Seite, Block, Restklasse.
    shape=(len(BASE),len(MULT),2,40)
    cnt=np.zeros((len(BASE),len(MULT),40),dtype=np.int64)
    s8=np.zeros(shape+(4,)); c8=np.zeros(shape+(4,),dtype=np.int64)
    s35=np.zeros(shape+(35,)); c35=np.zeros(shape+(35,),dtype=np.int64)
    pair8=np.zeros(shape+(4,))
    pop=np.zeros(shape+(22,))
    primes35=np.zeros((len(BASE),2,40,35))
    primecount=np.zeros((40,35),dtype=np.int64)
    bitcount=np.array([x.bit_count() for x in range(1<<len(pilot.L))],dtype=np.uint8)
    rootprimes=np.flatnonzero(pilot.sieve(math.isqrt(2*LO+int(H.max()))+1))
    # Schnitt am identischen Primzahl-Endpunkt. Für große Endpunkte kann
    # der Partner des längeren Abstands im vorherigen Block liegen.
    halo=int(H.max())//2
    prev=np.zeros(halo,dtype=bool)
    shared=np.zeros((len(COMPARE),2,40),dtype=np.int64)
    shared_score=np.zeros((len(COMPARE),2,40))
    for b in range(40):
        left=LO+b*WIDTH
        # Nur ungerade Zahlen darstellen. Der rechte Rand umfasst auch p+h.
        length=(WIDTH+int(H.max()))//2
        sieve=np.ones(length,dtype=bool)
        for pp in rootprimes[1:]:
            p=int(pp)
            sieve[((-left-1)*((p+1)//2))%p::p]=False
        near=np.concatenate([prev,sieve])
        prev=sieve[WIDTH//2-halo:WIDTH//2].copy()
        ix=np.flatnonzero(sieve)
        n=(left+1+2*ix).astype(np.int64)
        n0=np.searchsorted(ix,WIDTH//2)
        inv=np.zeros(length,dtype=np.int32)
        inv[ix]=np.arange(len(ix),dtype=np.int32)
        bits=pilot.encode(n)
        residues=(n%8).astype(np.int8)
        r35=(n%35).astype(np.int8)
        primecount[b]=np.bincount(r35[:n0],minlength=35)
        neg=bitcount[bits]
        psi4=pilot.PSI[-4][residues]
        psi8=pilot.PSI[8][residues]+pilot.PSI[-8][residues]
        for i,g in enumerate(BASE):
            scores=[]
            for si,side in enumerate(SEITEN):
                z=tab[g,side]
                v8=z[8][bits]*psi8
                score=z[-4][bits]*psi4+v8
                scores.append((score,v8))
                primes35[i,si,b]=np.bincount(r35[:n0],weights=score[:n0],minlength=35)
            for j,h in enumerate(H[i]):
                m=ix[:n0]+h//2
                small=np.flatnonzero(sieve[m])
                big=inv[m[small]]
                cnt[i,j,b]=len(small)
                for si,t in enumerate((big,small)):
                    a=(i,j,si,b)
                    v=scores[si][0][t]
                    rr=residues[t]//2
                    s8[a]=np.bincount(rr,weights=v,minlength=4)
                    c8[a]=np.bincount(rr,minlength=4)
                    pair8[a]=np.bincount(rr,weights=scores[si][1][t],minlength=4)
                    s35[a]=np.bincount(r35[t],weights=v,minlength=35)
                    c35[a]=np.bincount(r35[t],minlength=35)
                    pop[a]=np.bincount(neg[t],weights=v,minlength=22)
                for k,(ii,jj,other) in enumerate(COMPARE):
                    if (i,j)!=(ii,jj):continue
                    h2=H[i,other]
                    for si,t in enumerate((big,small)):
                        seek=ix[t]+halo+(-h2//2 if si==0 else h2//2)
                        ok=near[seek]
                        shared[k,si,b]=int(ok.sum())
                        shared_score[k,si,b]=scores[si][0][t[ok]].sum()
        if (b+1)%5==0:
            print('Block',b+1,'Zeit',round(time.monotonic()-start,2),flush=True)
    assert_allclose(s8.sum(-1),s35.sum(-1),atol=1e-10)
    assert_allclose(pop.sum(-1),s35.sum(-1),atol=1e-10)
    assert np.all(pair8[...,1::2]==0)
    assert np.all(c8.sum(axis=-1)==cnt[:,:,None,:])
    np.savez_compressed('radwerte.npz',h=H,cnt=cnt,s8=s8,c8=c8,s35=s35,c35=c35,
                        pair8=pair8,pop=pop,shared=shared,shared_score=shared_score,compare=np.array(COMPARE),primes35=primes35,primecount=primecount)
    print('Gesamtzeit',round(time.monotonic()-start,1))

def verify():
    f=np.load('radwerte.npz')
    assert np.array_equal(f['h'],H)
    mx=0.; sides=0
    for name in ['erkundung_1e9','test_1e9']:
        a=Abschnitt(name)
        for i,j in np.ndindex(H.shape):
            h=int(H[i,j])
            if h not in a.abstaende:continue
            for si,side in enumerate(SEITEN):
                s=a.seite(h,side)
                assert np.array_equal(f['cnt'][i,j],a.paare[a.abstaende.index(h)])
                m=f['s8'][i,j,si].sum(-1)/s['einheit']
                old=s['b_block'][:,a.klasse(-1.6)]
                mx=max(mx,float(np.max(abs(m-old))))
                assert_allclose(m,old,atol=1e-11,rtol=0)
                sides+=1
    print('Abgleich Seiten, Blöcke, maximale Differenz:',sides,sides*40,mx)
    assert sides==16

if __name__=='__main__':
    if '--nur-pruefen' not in sys.argv:run()
    verify()
