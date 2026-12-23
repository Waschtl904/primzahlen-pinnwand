#!/usr/bin/env python3
"""Die 24 Abstände bei gleicher relativer Klasse in drei anderen Abschnitten.
python -B abschnitte.py /pfad/zum/checkout
"""
from radtest import *
from pathlib import Path

def other(tag):
    t=Abschnitt('erkundung_'+tag)
    lo=t.lo
    a=json.loads((ROOT/f'ausgabe/versuch5/theorie_erkundung_{tag}.json').read_text())
    v=next(x for x in a['klassen'] if x['log_y']==-1.6)
    e=int(2*v['von'])
    rows=[]
    def visit(i,u,m):
        for psi,d in [(-4,4),(8,8),(-8,8)]:
            if 10**e <=(u*d)**2 <10**(e+1):rows.append((psi,m))
        for j in range(i,len(pilot.L)):
            nxt=u*pilot.L[j]
            if (nxt*4)**2>=10**(e+1):break
            visit(j+1,nxt,m|(1<<j))
    visit(0,1,0)
    assert len(rows)==v['muster']
    tab={(g,s):pilot.score_tables(g,s,rows)[0] for g in BASE for s in SEITEN}
    primes=np.flatnonzero(pilot.sieve(math.isqrt(2*lo+int(H.max()))+1))
    cnt=np.zeros((*H.shape,40),dtype=np.int64)
    vals=np.zeros((*H.shape,2,40,2))
    width=lo//40
    for ib in range(40):
        # Grenzen im Tag 3e9 ohne große Speicherblöcke verarbeiten
        for left in range(lo+ib*width,lo+(ib+1)*width,20_000_000):
            size=min(20_000_000,lo+(ib+1)*width-left)
            first=left+1+(left%2)  # erste ungerade Zahl oberhalb der Blockgrenze
            n_odd=(size+1-left%2)//2
            flags=np.ones(n_odd+int(H.max())//2,dtype=bool)
            for p in primes[1:]:
                p=int(p)
                flags[((-first)*((p+1)//2))%p::p]=False
            ix=np.flatnonzero(flags)
            n=first+2*ix
            inv=np.zeros(len(flags),dtype=np.int32)
            inv[ix]=np.arange(len(ix),dtype=np.int32)
            small=ix[ix<n_odd]
            bits=pilot.encode(n)
            mod=n%8
            p4=pilot.PSI[-4][mod]
            p8=pilot.PSI[8][mod]+pilot.PSI[-8][mod]
            for i,g in enumerate(BASE):
                zz=[(tab[g,s][-4][bits]*p4,tab[g,s][8][bits]*p8) for s in SEITEN]
                for j,h in enumerate(H[i]):
                    m=small+h//2
                    hit=np.flatnonzero(flags[m])
                    cnt[i,j,ib]+=len(hit)
                    for si,idx in enumerate((inv[m[hit]],hit)):
                        vals[i,j,si,ib,0]+=zz[si][0][idx].sum()
                        vals[i,j,si,ib,1]+=zz[si][1][idx].sum()
    mx=0.
    for i,j in np.ndindex(H.shape):
        h=H[i,j]
        if h not in t.abstaende:continue
        assert np.array_equal(cnt[i,j],t.paare[t.abstaende.index(h)])
        for si,s in enumerate(SEITEN):
            m=t.seite(h,s)
            err=vals[i,j,si].sum(-1)/m['einheit']-m['b_block'][:,t.klasse(-1.6)]
            mx=max(mx,float(abs(err).max()))
    assert mx<1e-11
    np.savez_compressed(f'werte_{tag}.npz',cnt=cnt,vals=vals,lo=lo,h=H)
    print(tag,lo,'max. Abweichung',mx,flush=True)

if __name__=='__main__':
    for tag in (sys.argv[2:] or ('1e8','3e8','3e9')):other(tag)
