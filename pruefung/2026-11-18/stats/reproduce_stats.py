#!/usr/bin/env python3
"""Read-only independent recomputation of Versuch 3/4 statistics.
No supplied program is imported; no prime-pair sieve or new holdout is run.
"""
import argparse, bisect, json, math
from pathlib import Path
import numpy as np
from sympy import isprime, primerange

L=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]
NAMES=['12_gross','12_klein','36_klein','36_gross']

def main():
    ap=argparse.ArgumentParser();ap.add_argument('package',type=Path);ap.add_argument('--out',type=Path,default=Path(__file__).parent);a=ap.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    def read(relative):return json.loads((a.package/relative).read_text())
    T=read('ausgabe/versuch4/bloecke_1e9.json');M=read('ausgabe/versuch4/modell.json')
    E=read('ausgabe/versuch4/erkundung.json');R=read('ausgabe/versuch4/ergebnis.json')
    summary={};checks=[]
    def check(label,actual,expected,atol=1e-9,rtol=1e-10):
        av,ev=np.asarray(actual,dtype=float),np.asarray(expected,dtype=float)
        assert av.shape==ev.shape,(label,av.shape,ev.shape)
        delta=float(np.max(np.abs(av-ev))) if av.size else 0.0
        assert np.allclose(av,ev,atol=atol,rtol=rtol),(label,delta)
        checks.append(dict(label=label,count=int(av.size),max_abs_delta=delta))
    # Integer enumeration of d < 10^14, using exact d^2 bin boundaries.
    square_edges=[10**i for i in range(1,29)]
    counts=[0]*27;saa=np.zeros((4,27))
    multipliers=[]
    for ell in L:
        row=[]
        for name in NAMES:
            h=int(name.split('_')[0]);v=h if name.endswith('gross') else -h
            leg=0 if v%ell==0 else (1 if pow(v%ell,(ell-1)//2,ell)==1 else -1)
            mu=0 if v%ell==0 else -leg/(ell-2)
            row.append((1-mu)/(1+mu))
        multipliers.append(row)
    def visit(start,product,weights):
        for conductor_factor,multiplicity in [(4,1),(8,2)]:
            d=conductor_factor*product
            if d>=10**14:continue
            j=bisect.bisect_right(square_edges,d*d)-1
            counts[j]+=multiplicity
            for k in range(4):saa[k,j]+=multiplicity*weights[k]
        for j in range(start,len(L)):
            if 4*product*L[j]<10**14:
                visit(j+1,product*L[j],tuple(weights[k]*multipliers[j][k] for k in range(4)))
    visit(0,1,(1.,1.,1.,1.))
    check('27 exact family counts',counts,E['muster_je_klasse'],atol=0,rtol=0)
    for k,name in enumerate(NAMES):check('normalizers '+name,saa[k],T['seiten'][name]['summe_a2'],atol=1e-6,rtol=1e-10)
    summary['family']={'counts':counts,'included':sum(counts),'entire_family':3*2**21,'far_field':sum(counts[:15]),'maximal_conductor':8*math.prod(L)}
    # Independently reproduce model via scalar weighted normal equations.
    centers=(np.array(E['kanten'][:-1])+np.array(E['kanten'][1:]))/2
    training=[d for d in E['abschnitte'] if d['lo'] in [10**8,10**10,10**11] and d['hi']==2*d['lo']]
    assert len(training)==3
    for m in M['modell']:
        values=[]
        for d in training:
            lx=math.log10(d['lo']*math.sqrt(2));j=int(np.argmin(abs(lx-centers-m['log_y'])))
            assert abs(lx-centers[j]-m['log_y'])<1e-4
            for name in ['6_gross','6_klein']:
                s=d['seiten'][name];unit=s['paare']/math.sqrt(10**lx)
                values.append((s['beta'][j]/unit,s['fehler'][j]/unit,-s['dK']/unit/2))
        y,se,z=map(np.array,zip(*values));w=se**-2
        s0=w.sum();s1=(w*z).sum();s2=(w*z*z).sum();b0=(w*y).sum();b1=(w*z*y).sum();det=s0*s2-s1*s1
        coeff=np.array([(s2*b0-s1*b1)/det,(s0*b1-s1*b0)/det]);cov=np.array([[s2,-s1],[-s1,s0]])/det
        check('model coefficients '+str(m['log_y']),coeff,[m['rand'],m['anteil']])
        check('model parameter covariance '+str(m['log_y']),cov,m['kov'])
        check('model fit Q '+str(m['log_y']),np.sum(w*(y-coeff[0]-coeff[1]*z)**2),m['quadratsumme'])
    summary['training_intervals']=[(d['lo'],d['hi']) for d in training]
    # Independently count each already-open h12/h36 test interval square partner.
    for name in NAMES:
        h=int(name.split('_')[0]);blocks=[0]*40
        for q in primerange(math.isqrt(T['lo'])-1,math.isqrt(T['hi']+36)+2):
            p=q*q-h if name.endswith('gross') else q*q
            other=q*q-h if name.endswith('gross') else q*q+h
            if T['lo']<p<=T['hi'] and isprime(other):blocks[(p-1-T['lo'])//25000000]+=1
        check('40 square partner counts '+name,blocks,T['seiten'][name]['dK_bloecke'],atol=0,rtol=0)
        check('square partner total '+name,sum(blocks),T['seiten'][name]['dK'],atol=0,rtol=0)
    lx=math.log10(T['lo']*math.sqrt(2));ly=lx-centers;far=ly>=M['fern_ab']-1e-9;nb=40
    assert far.sum()==15
    sides={};combined_contributions=np.zeros(nb);combined_weights=np.zeros(nb);den=0
    for name in NAMES:
        s=T['seiten'][name];N=sum(T['paare'][name.split('_')[0]]);unit=N/math.sqrt(10**lx);k=s['dK']/unit
        D=np.array(s['summe_a2']);bb=np.array(s['summe_ac'])/D/unit;b=bb.sum(axis=0);se=np.sqrt(N/D)/unit
        weights=1/se[far]**2;parts=bb[:,far]@weights/weights.sum()
        if s['dK']:
            parts/=(-k/2);expected_parts=np.array(s['dK_bloecke'])/s['dK'];target=1.;sem=1/math.sqrt(weights.sum())/(k/2)
            combined_contributions+=(bb[:,far]@weights)*(-k/2)
            den+=weights.sum()*(k/2)**2
            combined_weights+=weights.sum()*(k/2)**2*expected_parts
        else:expected_parts=np.ones(nb)/nb;target=0.;sem=1/math.sqrt(weights.sum())
        estimate=parts.sum();seb=math.sqrt(nb/(nb-1)*np.sum((parts-estimate*expected_parts)**2))
        check('far field '+name,[estimate,sem,seb], [R['fernfeld'][name][v] for v in ['wert','fehler_modell','fehler_block']])
        Q=Q0=Qplain=0.
        for m in M['modell']:
            if m['log_y']>=M['fern_ab']-1e-9:continue
            j=int(np.argmin(abs(ly-m['log_y'])));z=np.array([1.,-k/2]);pred=z@np.array([m['rand'],m['anteil']]);tv=z@np.array(m['kov'])@z
            Q+=(b[j]-pred)**2/(se[j]**2+tv);Q0+=b[j]**2/se[j]**2;Qplain+=(b[j]+k/2)**2/se[j]**2
        check('transition Q '+name,[Q,Qplain,Q0],[R['uebergang'][name][v] for v in ['q','q_ohne_abschwaechung','q_gegen_null']])
        sides[name]=dict(N=N,K=s['dK'],far_estimate=estimate,far_block_error=seb,transition_Q=Q)
    combined_contributions/=den;combined_weights/=den
    est=combined_contributions.sum();se=math.sqrt(nb/(nb-1)*np.sum((combined_contributions-est*combined_weights)**2))
    check('combined far field',[est,se,den**-.5],[R['fernfeld_gemeinsam'][v] for v in ['wert','fehler_block','fehler_modell_ohne_kovarianz']])
    summary['versuch4']=dict(sides=sides,combined_estimate=est,combined_block_error=se)
    # Versuch 3 cluster/block estimates, no individual-row remeasurement.
    B=read('ausgabe/abstandsregel/bloecke.json');V3=read('ausgabe/abstandsregel/ergebnis.json')
    v3results={}
    def aggregate(rows):
        nb=(rows[0]['bis']-rows[0]['von'])//B['block'];sl=slice(rows[0]['von']//B['block'],rows[0]['bis']//B['block'])
        out={}
        for isnull in [True,False]:
            f=[d for d in rows if d['null']==isnull];w=np.array([d['fehler']**-2 for d in f]);y=np.array([d['wert'] for d in f]);p=np.array([d['soll'] for d in f])
            Y=np.array([B['messwert'][str(d['h'])+'_'+d['seite']][sl] for d in f]);P=np.array([B['vorhersage'][str(d['h'])+'_'+d['seite']][sl] for d in f])
            if isnull:
                est=(w@y)/w.sum();parts=w@Y/w.sum();res=parts-est/nb;key='null'
            else:
                est=np.sum(w*p*y)/np.sum(w*p*p);res=(w*p)@(Y-est*P)/np.sum(w*p*p);key='steigung'
            out[key]=dict(estimate=float(est),block_error=math.sqrt(nb/(nb-1)*float(res@res)),blocks=nb)
        return out
    groups={'lesart_neu':V3['neu'],'lesart_neu_frisch':[d for d in V3['neu'] if d['h'] not in [2,4,6]],'lesart_bis_1e8_frisch':[d for d in V3['bis_1e8'] if d['h'] not in [2,4,6,12,36]]}
    for name,rows in groups.items():
        values=aggregate(rows);v3results[name]=values
        for prefix in ['null','steigung']:
            estimatekey='null_mittel' if prefix=='null' else 'steigung'
            check(name+' '+prefix,[values[prefix]['estimate'],values[prefix]['block_error']],[V3[name][estimatekey],V3[name][prefix+'_blockfehler']])
    summary['versuch3']=v3results;summary['checks']=checks;summary['status']='PASS'
    (a.out/'stats_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='checks'},ensure_ascii=False,indent=2))
    print('Checked numeric values:',sum(c['count'] for c in checks))

if __name__=='__main__':main()
