#!/usr/bin/env python3
"""Own V5 recount from disclosed data, using the independent V4 pilot method."""
import math,time,json,hashlib
from pathlib import Path
import numpy as np
from sympy import primerange,isprime
import pilot_v5 as p
ROOT=Path(__file__).resolve().parent
SRC=ROOT.parent/'repo'/'ausgabe'/'versuch5'/'test_1e9.npz'
D=np.load(SRC);lo,hi=int(D['lo']),int(D['hi']);B=25_000_000
gaps=[18,24,30];assert list(D['abstaende'])==gaps
start=time.monotonic();base=np.flatnonzero(p.sieve(math.isqrt(hi+30)+2))
rows=p.family();tables={};denom={};mainrefs={}
mask=D['kanten'][1:]<=6
for ih,h in enumerate(gaps):
 for si,side in enumerate(['gross','klein']):
  tab,den,mu,a,sel=p.score_tables(h,side,rows);tables[h,side]=tab;denom[h,side]=den
  stored_den=float(D['summe_a2'][ih,si,:,mask].sum());assert abs(den-stored_den)<1e-7
  mainrefs[h,side]=D['summe_ac'][ih,si][:,:,mask].sum(axis=(1,2))/den
K=np.zeros((3,2,40),dtype=np.int64)
for q in primerange(math.isqrt(lo)-1,math.isqrt(hi+30)+2):
 for ih,h in enumerate(gaps):
  for si in range(2):
   lower=q*q-h if si==0 else q*q
   other=q*q-h if si==0 else q*q+h
   if lo<lower<=hi and isprime(other):K[ih,si,(lower-1-lo)//B]+=1
assert np.array_equal(K,D['dK'])
pair=np.zeros((3,40),dtype=np.int64);beta=np.zeros((3,2,40));first={}
for ib,low in enumerate(range(lo,hi,B)):
 flag=np.ones(B+30,dtype=bool)
 for q in base:
  q=int(q);a=max(q*q,((low+1+q-1)//q)*q);flag[a-low-1::q]=False
 offsets=np.flatnonzero(flag[:B]);primes=low+1+offsets
 for ih,h in enumerate(gaps):
  lower=primes[flag[offsets+h]];pair[ih,ib]=len(lower)
  assert len(lower)==int(D['paare'][ih,ib])
  for si,side in enumerate(['gross','klein']):
   n=lower+h if si==0 else lower;bits=p.encode(n);tab=tables[h,side]
   vals=tab[-4][bits]*p.PSI[-4][n%8]+tab[8][bits]*(p.PSI[8][n%8]+p.PSI[-8][n%8])
   beta[ih,si,ib]=vals.sum();assert abs(beta[ih,si,ib]-mainrefs[h,side][ib])<1e-8
   if ib==0:first[h,side]=(n,bits)
 if (ib+1)%10==0:print('Counted blocks',ib+1,flush=True)
result={'source_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-start,'pair_counts':pair.tolist(),'pair_totals':pair.sum(axis=1).tolist(),'fast_counts':K.tolist(),'fast_totals':K.sum(axis=2).tolist(),'main_family_beta_blocks':beta.tolist(),'max_main_error':max(float(np.max(abs(beta[ih,si]-mainrefs[h,side]))) for ih,h in enumerate(gaps) for si,side in enumerate(['gross','klein'])),'checks':{'pair_blocks':120,'fast_blocks':240,'main_family_blocks':240},'fine_checks':[]}
(ROOT/'recount.json').write_text(json.dumps(result,indent=2)+'\n')
print('Main done',result['elapsed_seconds'],'seconds',flush=True)
# Independently generate two fine conductor classes by exact integer boundaries.
fine=[[],[]]
def visit(j,prod,mask):
 for psi,f in [(-4,4),(8,8),(-8,8)]:
  d=f*prod
  for c,(lower2,upper2) in enumerate([(10**16,10**17),(10**17,10**18)]):
   if lower2<=d*d<upper2:fine[c].append((psi,mask))
 for i in range(j,len(p.L)):
  if 4*prod*p.L[i]>=10**9:break
  visit(i+1,prod*p.L[i],mask|(1<<i))
visit(0,1,0)
assert [len(r) for r in fine]==[21694,30717]
for ih,h in enumerate(gaps):
 for si,side in enumerate(['gross','klein']):
  n,bits=first[h,side]
  for c,ff in enumerate(fine):
   tab,den,*_=p.score_tables(h,side,ff)
   vals=tab[-4][bits]*p.PSI[-4][n%8]+tab[8][bits]*(p.PSI[8][n%8]+p.PSI[-8][n%8])
   measured=float(vals.sum()*den)
   idx=(D['kanten'][:-1]>=8+c*.5)&(D['kanten'][1:]<=8.5+c*.5)
   reference=float(D['summe_ac'][ih,si,0][:,idx].sum());err=abs(measured-reference)
   assert err<1e-6,(h,side,c,err)
   result['fine_checks'].append({'h':h,'side':side,'class':c,'patterns':len(ff),'own':measured,'stored':reference,'absolute_difference':err})
  print('Fine classes checked',h,side,flush=True)
result['elapsed_seconds']=time.monotonic()-start
(ROOT/'recount.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'elapsed_seconds':result['elapsed_seconds'],'pairs':result['pair_totals'],'K':result['fast_totals'],'max_main_error':result['max_main_error'],'max_fine_error':max(v['absolute_difference'] for v in result['fine_checks'])}),flush=True)
