#!/usr/bin/env python3
"""Freeze one existing F5.1 kernel. Finite rational algebra only; no prime counts."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import csv, json, hashlib, math, ast

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'prepared'
OUT.mkdir(exist_ok=True)
L=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]
PSI=[('-4',4),('8',8),('-8',8)]
def chi(n,p):
    return 0 if n%p==0 else (1 if pow(n%p,(p-1)//2,p)==1 else -1)
mu={p:F(-chi(12,p),p-2) for p in L}
rho={p:(1-mu[p])/(1+mu[p]) for p in L}
payload=json.loads((ROOT/'source_payload.json').read_text())
bindings=[]
for src in payload['sources']:
    b=src['content'].encode('utf-8')
    blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert blob==src['sha'],src['path']
    bindings.append({'path':src['path'],'commit':payload['commit'],'git_blob':blob,
                     'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),
                     'url':'https://github.com/Waschtl904/primzahlen-pinnwand/blob/'+payload['commit']+'/'+src['path']})
def generate(start,product,mask,limit):
    yield mask,product
    for j in range(start,len(L)):
        new=product*L[j]
        if new>limit:break
        yield from generate(j+1,new,mask|(1<<j),limit)

rows=[]; raw_coeff={}; A=F(0); absolute_bound_numerator=F(0)
for psi,base in PSI:
    coeff=defaultdict(F)
    family=sorted(generate(0,1,0,10**6//base))
    for mask,product in family:
        a2=F(1);bound=F(1);poly={0:F(1)}
        for j,p in enumerate(L):
            if not (mask>>j)&1:continue
            a2*=rho[p];bound*=max(F(1),rho[p])
            nxt={}
            for t,c in poly.items():
                nxt[t]=c*(-mu[p])/(1+mu[p])
                nxt[t|(1<<j)]=c/(1+mu[p])
            poly=nxt
        for t,c in poly.items():coeff[t]+=c
        rows.append({'family':psi,'mask':mask,'odd_product':product,'conductor':base*product,
                     'a_squared_exact':str(a2)})
        A+=a2;absolute_bound_numerator+=bound
    raw_coeff[psi]=dict(coeff)
assert len(rows)==6222
counts={psi:sum(r['family']==psi for r in rows) for psi,_ in PSI}
assert counts=={'-4':2548,'8':1837,'-8':1837}
for row in rows:row['a_squared_over_A_exact']=str(F(row['a_squared_exact'])/A)
coeffs={psi:{mask:c/A for mask,c in d.items()} for psi,d in raw_coeff.items()}
local=[]
for a in range(1,35):
    if math.gcd(a,35)>1:continue
    W=F(8,5) if a%5!=2 and a%7!=5 else F(0)
    Q=(1+F(chi(a,5),3))*(1+F(chi(a,7),5))
    R=W-Q
    assert (15*R).denominator==1
    local.append({'a':a,'chi5':chi(a,5),'chi7':chi(a,7),'W':str(W),'Q':str(Q),'R':str(R),'15R':int(15*R)})
moments=[]
for t in range(4):
    moments.append(sum(F(r['R'])**2*(r['chi5'] if t&1 else 1)*(r['chi7'] if t&2 else 1) for r in local)/24)
assert moments[0]==F(4,9)
orthog=[sum(F(r['R'])*(r['chi5'] if t&1 else 1)*(r['chi7'] if t&2 else 1) for r in local)/24 for t in range(4)]
assert orthog==[0]*4
v=F(0)
for psi,d in coeffs.items():
    groups=defaultdict(lambda:[F(0)]*4)
    for mask,c in d.items():groups[mask&~3][mask&3]=c
    for z in groups.values():
        v+=sum(z[a]*z[b]*moments[a^b] for a in range(4) for b in range(4))
vF=sum(c*c for d in coeffs.values() for c in d.values())
c1=sum(abs(c) for d in coeffs.values() for c in d.values())
assert c1==1 and all(c>=0 for d in coeffs.values() for c in d.values())
# Independent finite algebra check at fixed sign inputs; not a prime sieve or model run.
checks=0;max_diff=F(0)
for mask_input in [0,1,2,3,0x155555,0x0aaaaa,(1<<21)-1]:
    for mod8 in [1,3,5,7]:
        psis={'-4':{1:1,3:-1,5:1,7:-1}[mod8],
              '8':{1:1,3:-1,5:-1,7:1}[mod8],
              '-8':{1:1,3:1,5:-1,7:-1}[mod8]}
        direct=F(0)
        for row in rows:
            val=F(psis[row['family']])
            for j,p in enumerate(L):
                if (row['mask']>>j)&1:
                    sign=-1 if (mask_input>>j)&1 else 1
                    val*=(sign-mu[p])/(1+mu[p])
            direct+=val/A
        expanded=sum(psis[psi]*c*(-1 if (mask_input&m).bit_count()%2 else 1) for psi,d in coeffs.items() for m,c in d.items())
        assert direct==expanded
        checks+=1
assert sum(sum(d.values()) for d in coeffs.values())==1

with (OUT/'KERNEL_6222.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (OUT/'KERNEL_WALSH.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['family','mask','coefficient_exact'])
    for psi,_ in PSI:
        for m,c in sorted(coeffs[psi].items()):w.writerow([psi,m,str(c)])
with (OUT/'LOCAL_35.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(local[0]));w.writeheader();w.writerows(local)
summary={'status':'TESTPLAN_BUDGET_OFFEN_NO_COUNT_AUTHORIZED','date':'2026-11-20',
 'source_commit':payload['commit'],'h':12,'side':'gross','primes':L,'psi_values_mod8':{'-4':[1,-1,1,-1],'8':[1,-1,-1,1],'-8':[1,1,-1,-1]},
 'conductor_max':10**6,'pattern_count':len(rows),'families':counts,'mu':{str(p):str(mu[p]) for p in L},
 'A_exact':str(A),'A_approx':float(A),'F_sup_norm_exact':'1',
 'crude_F_sup_bound_exact':str(absolute_bound_numerator/A),'crude_F_sup_bound_approx':float(absolute_bound_numerator/A),
 'walsh_L1_exact':str(c1),'walsh_L1_approx':float(c1),
 'uniform_second_moment_F_exact':str(vF),'uniform_second_moment_F_approx':float(vF),
 'uniform_second_moment_FR_exact':str(v),'uniform_second_moment_FR_approx':float(v),
 'uniform_second_moment_scope':'Exact under uniform CRT residue measure; not a variance certificate for primes.',
 'R_squared_local_walsh_moments':[str(x) for x in moments],
 'checks':{'pattern_counts':True,'local_orthogonality':True,'kernel_F_at_all_positive':1,'exact_evaluations_compared':checks,'max_exact_difference':str(max_diff)},
 'lookup_entries':4*(1<<21),'lookup_float64_bytes':4*(1<<21)*8,
 'missing_decisions':['Accuracy target and transport to intended prediction','Allocated projection tolerance','Exact interval and usage status','Arithmetic enclosure and resource budget'],
 'no_prime_count':True,'no_G_profile_run':True,'no_github_write':True}
(OUT/'KERNEL.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
(OUT/'SOURCE_BINDINGS.json').write_text(json.dumps({'repository':'Waschtl904/primzahlen-pinnwand','commit':payload['commit'],'sources':bindings},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:summary[k] for k in ['pattern_count','families','A_approx','F_sup_norm_exact','walsh_L1_approx','uniform_second_moment_F_approx','uniform_second_moment_FR_approx','lookup_entries','checks']},indent=2))
