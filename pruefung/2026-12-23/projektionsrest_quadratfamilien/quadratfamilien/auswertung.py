#!/usr/bin/env python3
"""python -B auswertung.py /pfad/zum/checkout
Erzeugt Tabellen aus den mitgelieferten oder neu gezählten NPZ-Dateien.
"""
from radtest import *
from drilling import factor,hl
from collections import defaultdict
from itertools import combinations
from fractions import Fraction
from math import gcd

def write(name,rows):
    with open(name+'.csv','w',encoding='utf-8-sig',newline='') as out:
        w=csv.DictWriter(out,list(rows[0]),delimiter=';')
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.12g').replace('.',',') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

def data(tag):
    t='vorhersage' if tag=='test' else 'theorie_erkundung_'+tag
    return json.loads((ROOT/'ausgabe'/'versuch5'/(t+'.json')).read_text())

def signature(h):
    # Hier sind nur 2,3-glatte Multiplikatoren vorgesehen. Für den PR zusätzlich
    # sämtliche ungeraden Primzahlen der Theorie bis Q_MAX prüfen.
    return tuple(pilot.leg(h,int(l)) for l in primes)

primes=np.flatnonzero(pilot.sieve(3000))[1:]
target=data('1e9')
target['seiten'].update(data('test')['seiten'])
classes=defaultdict(list)
for h in sorted({v['h'] for v in target['seiten'].values()}):
    classes[signature(h)].append(h)
old=set(sum([v for v in classes.values() if len(v)>1],[]))
for group in classes.values():
    for a,b in combinations(group,2):
        for side in SEITEN:
            assert target['seiten'][str(a)+'_'+side]['theorie']==target['seiten'][str(b)+'_'+side]['theorie']
print('PR-Gruppen:',list(classes.values()))
assert len(classes)==9 and len(old)==8
for i in range(3):
    assert all(signature(int(h))==signature(BASE[i]) for h in H[i])

def se(r):
    return np.sqrt(40/39)*np.linalg.norm(r)

def summary(B,V,P,tag,which):
    D=B.sum(-1)-V
    R=B-B.sum(-1,keepdims=True)*P
    m=R.mean(0)
    return dict(Abschnitt=tag,Gruppe=which,Seiten=len(V),positiv=int((D>0).sum()),Mittel=D.mean(),
                Blockfehler=se(m),Fehler_10_Gruppen=np.sqrt(10/9)*np.linalg.norm(m.reshape(10,4).sum(1)))

verify()
f=np.load('radwerte.npz')
comp=list(map(tuple,f['compare']))
assert comp==COMPARE
checks=0
for row in list(csv.reader(open('kontrolle.csv')))[1:]:
    i,si,j,k,n=map(int,row)
    assert n==(f['cnt'][i,j].sum() if j==k else f['shared'][comp.index((i,j,k)),si].sum())
    checks+=1
assert checks==216
print('C++-Kontrollen:',checks)
triples=[];bands=defaultdict(list)
for r,(i,j,k) in enumerate(comp):
    a,b=map(int,H[i,[j,k]])
    ratio=factor(b-a)
    pf=[int(l) for l in primes if l>=5 and (b-a)%l==0]
    E=f['cnt'][i].sum(-1)/math.sqrt(LO*math.sqrt(2))
    for si,s in enumerate(SEITEN):
        n=int(f['shared'][r,si].sum())
        pred=hl(a,b,si)
        bands[ratio].append((n,pred,pf))
        score=f['shared_score'][r,si].sum()
        shared=score*(1/E[k]-1/E[j])
        w=f['s35'][i,k,si].sum(0)/E[k]-f['s35'][i,j,si].sum(0)/E[j]
        sign=1 if si==0 else -1
        valid=lambda h:np.array([gcd(t*(t-sign*h),35)==1 for t in range(35)])
        wa,wb=valid(a),valid(b)
        assert_allclose(w[~(wa|wb)],0,atol=1e-13)
        delta=w.sum()
        triples.append(dict(a=a,b=b,Seite=s,Differenz=b-a,Primteiler_ab_5=' '.join(map(str,pf)) or 'keine',
               Radfaktor='F='+str(ratio),gemeinsame_Endpunkte=n,HL=pred,relativ_prozent=100*(n/pred-1),
               Messdifferenz=delta,davon_gemeinsame_Endpunkte=shared,davon_exklusive_Endpunkte=delta-shared,
               Rad35_nur_a=w[wa&~wb].sum(),Rad35_nur_b=w[wb&~wa].sum(),Rad35_beide=w[wb&wa].sum()))
write('Endpunkte',triples)
rr=[]
for ratio,obs in sorted(bands.items()):
    nn=[x[0] for x in obs];hh=[x[1] for x in obs]
    z=dict(Primteiler_ab_5=' '.join(map(str,obs[0][2])) or 'keine',Faktor='F='+str(ratio),Zahl=len(nn),
           Minimum=min(nn),Mittel=np.mean(nn),Maximum=max(nn),HL_Mittel=np.mean(hh))
    if rr: assert rr[-1]['Maximum']<z['Minimum']
    rr.append(z);print(z)
write('Neun_Gruppen',rr)
assert len(rr)==9
print('Maximum %',max(abs(x['relativ_prozent']) for x in triples))
rows=[];means=[];details=[];contrasts=[]
for tag in ('1e8','3e8','1e9','3e9'):
    t=data(tag)
    if tag=='1e9':
        F=f
        s8=F['pair8'].sum(-1);s4=F['s8'].sum(-1)-s8
        vals=np.stack([s4,s8],-1)
    else:
        if not Path(f'werte_{tag}.npz').exists():
            raise FileNotFoundError(tag)
            continue
        F=np.load(f'werte_{tag}.npz');vals=F['vals']
    assert np.array_equal(F['h'],H)
    ix=next(i for i,v in enumerate(t['klassen']) if v['log_y']==-1.6)
    cnt=F['cnt'];tot=cnt.sum(2)
    E=tot/math.sqrt(t['lo']*math.sqrt(2))
    weights=cnt/tot[:,:,None]
    V=np.zeros((3,8,2))
    raw=vals/E[:,:,None,None,None]
    blocks=raw.sum(-1)
    for i,j,si in np.ndindex(V.shape):
        h=int(H[i,j]);s=SEITEN[si];ref=[6,12,72][i]
        v=t['seiten'][f'{ref}_{s}']['theorie'][ix]
        V[i,j,si]=v
        b=blocks[i,j,si];r=b-b.sum()*weights[i,j]
        w=raw[i,j,si].sum(0)
        rows.append(dict(Abschnitt=tag,Untergrenze=t['lo'],Familie=BASE[i],m=MULT[j],h=h,Seite=s,
                         im_PR_Ziel='ja' if h in old else 'nein',Paare=tot[i,j],Modell=v,b=b.sum(),
                         Rest=b.sum()-v,Blockfehler=se(r),Term_m4=w[0],Term_8_und_m8=w[1]))
        if tag=='1e9':
            for ib in range(40):
                details.append(dict(h=h,Seite=s,Block=ib+1,Paare=int(cnt[i,j,ib]),b_Block=b[ib],
                                    Term_m4=raw[i,j,si,ib,0],Term_8_und_m8=raw[i,j,si,ib,1]))
    P=np.broadcast_to(weights[:,:,None,:],blocks.shape)
    for select,which in [(np.isin(H,list(old)),'alte_8'),(~np.isin(H,list(old)),'neue_16'),(H>0,'alle_24')]:
        choose=np.broadcast_to(select[:,:,None],V.shape)
        z=summary(blocks[choose],V[choose],P[choose],tag,which)
        print(z);means.append(z)
    for i,j,k in comp:
        for si,s in enumerate(SEITEN):
            u=raw[i,k,si];v=raw[i,j,si];d=u-v
            r=(u-weights[i,k,:,None]*u.sum(0))-(v-weights[i,j,:,None]*v.sum(0))
            row=dict(Abschnitt=tag,a=H[i,j],b=H[i,k],Seite=s,Delta=d.sum(),Blockfehler=se(r.sum(1)),
                     Delta_m4=d[:,0].sum(),Fehler_m4=se(r[:,0]),Delta_8_und_m8=d[:,1].sum(),Fehler_8_und_m8=se(r[:,1]))
            for t0 in range(4):
                for ii,nm in enumerate(('m4','pm8')):
                    row[f'Viertel{t0+1}_{nm}']=d[t0*10:(t0+1)*10,ii].sum()
            contrasts.append(row)
write('Abstaende',rows);write('Abschnitte',means);write('Blockbeitraege',details);write('Kontraste',contrasts)
