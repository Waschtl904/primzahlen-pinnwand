#!/usr/bin/env python3
"""Independent recount of the already-disclosed Versuch4 interval, gaps12 and36 only."""
import argparse,hashlib,json,math,time
from pathlib import Path
import numpy as np
from sympy import isprime,primerange
import pilot

ROOT=Path(__file__).resolve().parent
LOW,HIGH,BLOCK=10**9,2*10**9,25_000_000
GAPS=(12,36)

def segment(lo,hi,base):
    start=lo+1;flag=np.ones(hi-lo+36,dtype=bool)
    for p in base:
        p=int(p)
        if p*p>hi+36:break
        m=max(p*p,((start+p-1)//p)*p)
        flag[m-start::p]=False
    return flag

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--package-path',type=Path,required=True);args=ap.parse_args()
    source=args.package_path/'ausgabe'/'versuch4'
    given=json.loads((source/'bloecke_1e9.json').read_text());raw=np.load(source/'hauptfamilie_1e9.npz')
    assert (given['lo'],given['hi'],given['bloecke'])==(LOW,HIGH,40)
    start=time.monotonic()
    rows=pilot.family();psi_order={-4:0,8:1,-8:2}
    source_rows=sorted(rows,key=lambda r:(psi_order[r[0]],r[1]))
    index={row:i for i,row in enumerate(source_rows)}
    # Full-family projection of the supplied raw signs, using the subset recursion.
    projected={};denoms={};tables={};arrays={}
    for h in GAPS:
        for side in ['gross','klein']:
            tab,D,mu,a,selection=pilot.score_tables(h,side,rows)
            denoms[h,side]=D;tables[h,side]=tab
            C=raw[f'h{h}_{side}'].astype(float);assert C.shape==(40,6222)
            for j,m in enumerate(mu):
                high=np.array([i for i,(psi,mask) in enumerate(source_rows) if mask>>j&1])
                low=np.array([index[psi,mask^(1<<j)] for psi,mask in [source_rows[i] for i in high]])
                C[:,high]=(C[:,high]-m*C[:,low])/math.sqrt(1-m*m)
            aw=np.array([a[mask] for psi,mask in source_rows])
            projected[h,side]=(C@aw)/D
            arrays[h,side]=raw[f'h{h}_{side}']
    # 33 prespecified small patterns, separate from the full-family weighted score.
    chars=[(p,m) for m in [1,35,4301,6557] for p in [-4,8,-8]]+[((-4,8,-8)[j%3],l) for j,l in enumerate(pilot.L)]
    chosen=[]
    for psi,m in chars:
        mask=sum(1<<j for j,l in enumerate(pilot.L) if m%l==0)
        chosen.append((psi,mask,index[psi,mask]))
    base=np.flatnonzero(pilot.sieve(math.isqrt(HIGH+36)+1))
    # All square-partner decisions below are independently made with SymPy.
    ks={(h,s):[0]*40 for h in GAPS for s in ['gross','klein']}
    for q in primerange(math.isqrt(LOW)-1,math.isqrt(HIGH+36)+2):
        for h in GAPS:
            for side in ['gross','klein']:
                smaller=q*q-h if side=='gross' else q*q
                partner=q*q-h if side=='gross' else q*q+h
                if LOW<smaller<=HIGH and isprime(partner):ks[h,side][(smaller-1-LOW)//BLOCK]+=1
    blocks=[];max_beta_diff=0.;checks={'pair_counts':0,'K_blocks':0,'main_family_block_estimates':0,'raw_sign_sums':0}
    for b,lo in enumerate(range(LOW,HIGH,BLOCK)):
        hi=lo+BLOCK;flag=segment(lo,hi,base)
        offsets=np.flatnonzero(flag[:BLOCK]);primes=lo+1+offsets
        br={'lo':lo,'hi':hi,'cases':[]}
        for h in GAPS:
            p=primes[flag[offsets+h]];N=len(p)
            assert N==given['paare'][str(h)][b],(h,b,N,given['paare'][str(h)][b]);checks['pair_counts']+=1
            for side in ['gross','klein']:
                n=p+h if side=='gross' else p;bits=pilot.encode(n);tab=tables[h,side]
                score=tab[-4][bits]*pilot.PSI[-4][n%8]+tab[8][bits]*(pilot.PSI[8][n%8]+pilot.PSI[-8][n%8])
                beta=float(score.sum());diff=abs(beta-float(projected[h,side][b]));max_beta_diff=max(max_beta_diff,diff)
                assert diff<1e-8,(h,side,b,diff);checks['main_family_block_estimates']+=1
                assert ks[h,side][b]==given['seiten'][f'{h}_{side}']['dK_bloecke'][b];checks['K_blocks']+=1
                for psi,mask,i in chosen:
                    signs=pilot.PSI[psi][n%8].copy()
                    for j in range(len(pilot.L)):
                        if mask>>j&1:signs*=1-2*((bits>>j)&1).astype(np.int64)
                    val=int(signs.sum());assert val==int(arrays[h,side][b,i]),(h,side,b,psi,mask,val,int(arrays[h,side][b,i]))
                    checks['raw_sign_sums']+=1
                br['cases'].append({'h':h,'side':side,'pairs':N,'K':ks[h,side][b],'beta':beta,'beta_from_supplied_npz':float(projected[h,side][b]),'sigma_coin_model':math.sqrt(N/denoms[h,side])})
        blocks.append(br)
        if (b+1)%5==0:print('COMPLETED',b+1,'OF40 BLOCKS',flush=True)
    totals=[]
    for h in GAPS:
        for side in ['gross','klein']:
            rr=[next(c for c in b['cases'] if c['h']==h and c['side']==side) for b in blocks]
            N=sum(c['pairs'] for c in rr);K=sum(c['K'] for c in rr);beta=sum(c['beta'] for c in rr)
            assert K==given['seiten'][f'{h}_{side}']['dK']
            totals.append({'h':h,'side':side,'pairs':N,'K':K,'prediction':-K/2,'beta':beta,'sigma_coin_model':math.sqrt(N/denoms[h,side])})
    result={'scope':'1e9 < p <= 2e9; h12 and36 only; no model fitting','elapsed_seconds':time.monotonic()-start,'checks':checks,'max_beta_difference':max_beta_diff,'totals':totals,'blocks':blocks,
            'source_files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [source/'bloecke_1e9.json',source/'hauptfamilie_1e9.npz']}}
    (ROOT/'independent_recount.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='blocks'},indent=2),flush=True)

if __name__=='__main__':main()
