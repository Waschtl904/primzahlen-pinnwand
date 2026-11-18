#!/usr/bin/env python3
"""Reproducible pilot: p,p+h, h=2 (validation), 12 and 36 (new tests).
Requires Python and numpy. No network or supplied prime/sign tables needed.
"""
import argparse, csv, hashlib, json, math, time
from pathlib import Path
import numpy as np

L = [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]
PSI = {-4: np.array([0,1,0,-1,0,1,0,-1]),
       8: np.array([0,1,0,-1,0,-1,0,1]),
       -8: np.array([0,1,0,1,0,-1,0,-1])}
ROOT = Path(__file__).resolve().parent

def leg(a,l):
    return 0 if a%l==0 else (1 if pow(int(a%l),(l-1)//2,l)==1 else -1)

def sieve(n):
    a=np.ones(n+1,dtype=bool);a[:2]=False
    for p in range(2,math.isqrt(n)+1):
        if a[p]:a[p*p::p]=False
    return a

def family():
    rows=[]
    def visit(start,m,mask):
        for psi,f in [(-4,4),(8,8),(-8,8)]:
            if f*m<=10**6: rows.append((psi,mask))
        for j in range(start,len(L)):
            if 4*m*L[j]<=10**6:visit(j+1,m*L[j],mask|(1<<j))
    visit(0,1,0)
    assert len(rows)==6222
    return rows

def walsh(a):
    h=1
    while h<len(a):
        v=a.reshape(-1,2,h)
        u=v[:,0,:].copy();w=v[:,1,:].copy()
        v[:,0,:]=u+w;v[:,1,:]=u-w
        h*=2
    return a

def score_tables(h,side,rows):
    v=h if side=='gross' else -h
    assert all(v%l for l in L), 'This pilot excludes gaps divisible by primes in L'
    mu=np.array([-leg(v,l)/(l-2) for l in L])
    a=np.ones(1)
    for m in mu:a=np.concatenate([a,a*math.sqrt((1-m)/(1+m))])
    selection={psi:np.array([m for p,m in rows if p==psi]) for psi in (-4,8,-8)}
    denom=sum(float(np.dot(a[s],a[s])) for s in selection.values())
    tables={}
    for psi in (-4,8):
        c=np.zeros(1<<len(L));s=selection[psi];c[s]=a[s]
        # Apply B^T: [w0,w1] -> [w0-mu*w1/sigma,w1/sigma].
        for j,m in enumerate(mu):
            pairs=c.reshape(-1,2,1<<j)
            high=pairs[:,1,:].copy()/math.sqrt(1-m*m)
            pairs[:,0,:]-=m*high;pairs[:,1,:]=high
        tables[psi]=walsh(c)/denom
    return tables,denom,mu,a,selection

def encode(n):
    bits=np.zeros(len(n),dtype=np.uint32)
    for j,l in enumerate(L):
        t=np.array([leg(a,l)==-1 for a in range(l)],dtype=np.uint32)
        bits|=t[n%l]<<j
    return bits

def direct(n,rows,mu,a,denom):
    total=0.
    for psi,mask in rows:
        val=float(PSI[psi][n%8])
        for j,l in enumerate(L):
            if mask>>j&1:val*=(leg(n,l)-mu[j])/math.sqrt(1-mu[j]**2)
        total+=a[mask]*val
    return total/denom

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--limit',type=int,default=10**8)
    ap.add_argument('--baseline-json',type=Path);args=ap.parse_args()
    x=args.limit;rows=family();start=time.monotonic()
    isp=sieve(x+36);primes=np.flatnonzero(isp[:x+1]);primes=primes[primes>100]
    small=np.flatnonzero(isp[:math.isqrt(x+36)+1]);small=small[small>=11]
    results=[]
    for h in [2,12,36]:
        p=primes[isp[primes+h]]
        for side in ['klein','gross']:
            n=p if side=='klein' else p+h
            tables,denom,mu,a,selection=score_tables(h,side,rows)
            bits=encode(n)
            scores=tables[-4][bits]*PSI[-4][n%8]+tables[8][bits]*(PSI[8][n%8]+PSI[-8][n%8])
            beta=float(scores.sum());sigma=math.sqrt(len(p)/denom)
            # Independent formula check at 3 input primes per case.
            for i in [0,len(n)//2,len(n)-1]:
                assert abs(float(scores[i])-direct(int(n[i]),rows,mu,a,denom))<1e-10
            sq=small*small
            partner=small[(sq-h<=x)&isp[sq-h]] if side=='gross' else small[(sq<=x)&isp[sq+h]]
            correction=0.
            for q in partner:
                if int(q) not in L:continue
                j=L.index(int(q));weight=sum(float(np.sum(a[s[(s>>j)&1==1]]**2)) for s in selection.values())
                correction+=.5*weight/denom/(1-mu[j])
            raw=-len(partner)/2;pred=raw+correction
            row=dict(h=h,side=side,x=x,pairs=len(p),characters=len(rows),K=len(partner),
                     prediction_raw=raw,conductor_correction=correction,prediction_corrected=pred,
                     estimate=beta,sigma_model=sigma,residual_model_sigma=(beta-pred)/sigma)
            if h==2 and args.baseline_json:
                orig=json.loads(args.baseline_json.read_text())
                ref=next(r for r in orig['paare']['2']['haupt'] if r['x']==x)
                assert len(p)==ref['paare']
                assert abs(beta-ref[side+'_schaetzung'])<1e-7
                assert abs(sigma-ref[side+'_fehler'])<1e-7
            results.append(row);print(json.dumps(row),flush=True)
    if x==10**8:assert next(r for r in results if r['h']==36 and r['side']=='gross')['K']==0
    provenance={'created':'2026-11-17','scope':'exploratory pilot, no novelty claim',
                'plan_sha256':hashlib.sha256((ROOT/'PLAN_VOR_RECHNUNG.md').read_bytes()).hexdigest(),
                'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                'elapsed_seconds':time.monotonic()-start,'results':results}
    (ROOT/'ergebnisse.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n')
    with (ROOT/'ergebnisse.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=results[0]);w.writeheader();w.writerows(results)
    print('ALL CHECKS PASSED',flush=True)

if __name__=='__main__':main()
