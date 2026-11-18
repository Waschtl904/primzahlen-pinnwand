#!/usr/bin/env python3
"""Read-only independent arithmetic verification of Versuch 4.

No prime-pair sieve is run. Raw sums support the first 11 conductor bins only;
higher-bin numerators are checked from the supplied block aggregates.
Dependencies: numpy, sympy. Input paths are explicit command-line arguments.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from sympy import isprime, primerange

L=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]
SIDES=['12_gross','12_klein','36_klein','36_gross']


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p):return json.loads(p.read_text())


def leg(a,p):return 0 if a%p==0 else (1 if pow(a%p,(p-1)//2,p)==1 else -1)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--package',type=Path,required=True)
    ap.add_argument('--previous-package',type=Path,required=True)
    ap.add_argument('--output',type=Path,default=Path(__file__).parent/'verification.json')
    args=ap.parse_args();root=args.package;old=args.previous_package
    base=root/'ausgabe/versuch4'
    T=read(base/'bloecke_1e9.json');M=read(base/'modell.json');E=read(base/'ergebnis.json');OLD=read(base/'erkundung.json')
    with np.load(base/'hauptfamilie_1e9.npz') as z:raw={k:z[k] for k in z}
    assert (T['lo'],T['hi'],T['bloecke'])==(10**9,2*10**9,40)
    edges=np.array(T['kanten']);assert np.array_equal(edges,np.arange(.5,14.01,.5))
    # Exact integer conductor classification: floor(log10(d**2))-1.
    # Recursively enumerate squarefree products below the largest needed cutoff.
    products=[]
    def grow(start,m,mask):
        products.append((m,mask))
        for j in range(start,len(L)):
            if m*L[j]*4<10**14:grow(j+1,m*L[j],mask|(1<<j))
    grow(0,1,0)
    products.sort(key=lambda x:x[1])
    ms=np.array([m for m,_ in products],dtype=np.int64)
    masks=np.array([mask for _,mask in products],dtype=np.int64)
    cls4=np.array([len(str((4*int(m))**2))-2 for m in ms])
    use8=ms*8<10**14
    cls8=np.array([len(str((8*int(m))**2))-2 for m in ms[use8]])
    counts=np.bincount(cls4,minlength=27)+2*np.bincount(cls8,minlength=27)
    assert counts.tolist()==OLD['muster_je_klasse']
    assert int(counts.sum())==1459725 and int(counts[:15].sum())==42654
    # The raw archive uses psi blocks -4,8,-8, and ascending bitmask order.
    family=[]
    for psi,factor in [(-4,4),(8,8),(-8,8)]:
        family.extend((psi,int(mask),factor*int(m)) for m,mask in products if factor*m<=10**6)
    assert len(family)==6222
    lookup={(psi,mask):i for i,(psi,mask,_) in enumerate(family)}
    main_masks=np.array([m for _,m,_ in family]);main_cls=np.array([len(str(d*d))-2 for _,_,d in family])
    transforms=[]
    for j in range(len(L)):
        hi=np.flatnonzero((main_masks>>j)&1)
        lo=np.array([lookup[family[i][0],int(main_masks[i]^(1<<j))] for i in hi])
        transforms.append((hi,lo))
    assert int(counts[:11].sum())==6222
    report={'status':'PASS','source_package':str(root),'raw_sum_scope':'first 11 bins, conductors d<=1e6 only',
            'class_counts':counts.tolist(),'classified_patterns':int(counts.sum()),'full_cube_patterns':3*2**21,
            'source_sha256':{n:sha(base/n) for n in ['bloecke_1e9.json','hauptfamilie_1e9.npz','modell.json','ergebnis.json']},
            'normalization_checks':{},'raw_sum_checks':{},'square_partner_checks':{},'recomputed':{},'model_fit_checks':{}}
    side_data={}
    x=T['lo']*math.sqrt(2);logx=math.log10(x);centres=(edges[:-1]+edges[1:])/2;logy=logx-centres
    far=logy>=M['fern_ab']-1e-9
    assert int(far.sum())==15
    # Independent prime-square partner counts, including all 40 individual blocks.
    qs=list(primerange(2,math.isqrt(T['hi']+36)+1));block_length=(T['hi']-T['lo'])//T['bloecke']
    for name in SIDES:
        h=int(name.split('_')[0]);side=name.split('_')[1];v=h if side=='gross' else -h
        mu=np.array([-leg(v,p)/(p-2) if v%p else 0.0 for p in L])
        a2=np.ones(len(products));a=np.ones(len(family))
        for j in range(len(L)):
            ratio=(1-mu[j])/(1+mu[j]);a2[((masks>>j)&1).astype(bool)]*=ratio
            a[((main_masks>>j)&1).astype(bool)]*=math.sqrt(ratio)
        denom=np.bincount(cls4,weights=a2,minlength=27)+2*np.bincount(cls8,weights=a2[use8],minlength=27)
        supplied_denom=np.array(T['seiten'][name]['summe_a2'])
        norm_relative=float(np.max(np.abs(denom-supplied_denom)/denom))
        assert norm_relative<1e-10,(name,norm_relative)
        report['normalization_checks'][name]={'bins':27,'max_relative_difference':norm_relative}
        C=raw['h'+name].astype(float)
        assert C.shape==(40,6222)
        for j,(hi,lo) in enumerate(transforms):C[:,hi]=(C[:,hi]-mu[j]*C[:,lo])/math.sqrt(1-mu[j]**2)
        numerator=np.column_stack([np.sum(C[:,main_cls==j]*a[main_cls==j],axis=1) for j in range(11)])
        ac=np.array(T['seiten'][name]['summe_ac'])
        raw_error=float(np.max(np.abs(numerator-ac[:,:11])))
        assert raw_error<5.1e-7,(name,raw_error)
        beta_main=float((C@a).sum()/(a@a))
        report['raw_sum_checks'][name]={'block_bin_comparisons':440,'max_absolute_difference':raw_error,'main_family_beta':beta_main}
        kblocks=[0]*40
        for q in qs:
            lower=q*q-h if side=='gross' else q*q
            test=q*q-h if side=='gross' else q*q+h
            if T['lo']<lower<=T['hi'] and isprime(test):kblocks[(lower-1-T['lo'])//block_length]+=1
        assert kblocks==T['seiten'][name]['dK_bloecke']
        assert sum(kblocks)==T['seiten'][name]['dK']
        report['square_partner_checks'][name]={'total':sum(kblocks),'blocks':kblocks}
        # Remaining numerators are supplied aggregates, not independently recovered raw sums.
        n=sum(T['paare'][str(h)]);unit=n/math.sqrt(x);k=sum(kblocks)/unit
        bblocks=ac/denom/unit;b=bblocks.sum(axis=0);errors=np.sqrt(n/denom)/unit
        assert n==E['seiten'][name]['n'] and sum(kblocks)==E['seiten'][name]['dK']
        side_data[name]={'n':n,'unit':unit,'k':k,'kb':np.array(kblocks),'ac':ac,'D':denom,'bb':bblocks,'b':b,'e':errors}
    def uncertainty(contributions,allocation):
        residual=contributions-contributions.sum()*allocation
        return math.sqrt(40/39*float(residual@residual))
    # Compute the far field directly as weighted totals over all selected characters.
    common_numerator=np.zeros(40);common_information=0.0;common_allocation=np.zeros(40)
    for name in SIDES:
        s=side_data[name];sumD=s['D'][far].sum();betab=s['ac'][:,far].sum(axis=1)/sumD
        if s['kb'].sum():
            prediction=-s['kb'].sum()/2
            contributions=betab/prediction;allocation=s['kb']/s['kb'].sum()
            model_error=math.sqrt(s['n']/sumD)/abs(prediction)
            information=prediction**2*sumD/s['n']
            common_numerator+=information*contributions
            common_information+=information;common_allocation+=information*allocation
            target=1.0
        else:
            contributions=betab/s['unit'];allocation=np.ones(40)/40
            model_error=math.sqrt(s['n']/sumD)/s['unit'];target=0.0
        result={'wert':float(contributions.sum()),'fehler_block':uncertainty(contributions,allocation),'fehler_modell':model_error,'soll':target}
        expected=E['fernfeld'][name]
        for key,value in result.items():assert abs(value-expected[key])<1e-10,(name,key,value,expected[key])
        report['recomputed'][name]=result
    combined={'wert':float(common_numerator.sum()/common_information),
              'fehler_block':uncertainty(common_numerator/common_information,common_allocation/common_information),
              'fehler_modell_ohne_kovarianz':1/math.sqrt(common_information)}
    for key,value in combined.items():assert abs(value-E['fernfeld_gemeinsam'][key])<1e-10,(key,value)
    report['recomputed']['combined_far']=combined
    # Refit frozen coefficients from the old profiles by a separate normal-equation calculation.
    # This verifies the fit algebra, not the raw origin of those older class profiles.
    for model in M['modell']:
        observations=[]
        for interval in OLD['abschnitte']:
            if interval['lo'] not in [10**8,10**10,10**11] or interval['hi']!=2*interval['lo']:continue
            local_x=interval['lo']*math.sqrt(2);ly=math.log10(local_x)-centres
            col=int(np.argmin(np.abs(ly-model['log_y'])));assert abs(ly[col]-model['log_y'])<1e-4
            for side in ['6_gross','6_klein']:
                s=interval['seiten'][side];unit=s['paare']/math.sqrt(local_x)
                observations.append((s['beta'][col]/unit,s['fehler'][col]/unit,s['dK']/unit))
        assert len(observations)==6
        arr=np.array(observations);design=np.column_stack([np.ones(6),-arr[:,2]/2]);invvar=1/arr[:,1]**2
        normal=design.T@(invvar[:,None]*design);rhs=design.T@(invvar*arr[:,0])
        coeff=np.linalg.solve(normal,rhs);cov=np.linalg.solve(normal,np.eye(2))
        q=float(np.sum((arr[:,0]-design@coeff)**2*invvar))
        assert np.max(np.abs(coeff-np.array([model['rand'],model['anteil']])))<1e-9
        assert np.max(np.abs(cov-np.array(model['kov'])))<1e-9
        assert abs(q-model['quadratsumme'])<1e-9
        report['model_fit_checks'][str(model['log_y'])]={'coefficients':coeff.tolist(),'Q':q}
    report['transition']={}
    for name in SIDES:
        s=side_data[name];q=q_naive=q_zero=0.;rows=[]
        for model in M['modell']:
            if model['log_y']>=M['fern_ab']-1e-9:continue
            col=int(np.argmin(np.abs(logy-model['log_y'])));assert abs(logy[col]-model['log_y'])<1e-4
            v=np.array([1.,-s['k']/2]);pred=float(v@np.array([model['rand'],model['anteil']]))
            tolerance=math.sqrt(float(v@np.array(model['kov'])@v))
            z=(s['b'][col]-pred)/math.sqrt(s['e'][col]**2+tolerance**2)
            q+=z*z;q_naive+=((s['b'][col]+s['k']/2)/s['e'][col])**2;q_zero+=(s['b'][col]/s['e'][col])**2
            rows.append({'log_y':round(float(logy[col]),2),'soll':pred,'toleranz':tolerance,'wert':float(s['b'][col]),'fehler':float(s['e'][col]),'z':float(z)})
        assert len(rows)==8
        expected=E['uebergang'][name]
        for key,value in [('q',q),('q_ohne_abschwaechung',q_naive),('q_gegen_null',q_zero)]:
            assert abs(value-expected[key])<1e-8,(name,key,value,expected[key])
        for a,b in zip(rows,expected['zeilen']):
            for key in a:assert abs(a[key]-b[key])<1e-9,(name,key,a[key],b[key])
        report['transition'][name]={'Q':float(q),'Q_naive':float(q_naive),'Q_zero':float(q_zero),'rows':rows}
    # Protect the previously accepted documents, old data, and the historical V3 prediction.
    equal=[];changed=[];missing=[]
    for p in sorted(old.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:continue
        rel=p.relative_to(old);q=root/rel
        if not q.exists():missing.append(str(rel))
        elif p.read_bytes()==q.read_bytes():equal.append(str(rel))
        else:changed.append(str(rel))
    protected=['ausgabe/Primzahlen-Pinnwand_Gesamtausgabe.pdf','ausgabe/quadratpartner/blaetter/Z3_die_gegenprobe.png',
               'ausgabe/quadratpartner/paare_bis_5e11/Z7_gegenprobe_bis_5e11.pdf','ausgabe/abstandsregel/vorhersage.md',
               'ausgabe/abstandsregel/vorhersage.json','ausgabe/abstandsregel/messung.json','ausgabe/abstandsregel/zeichensummen.npz']
    assert all(p in equal for p in protected)
    assert missing==[]
    report['old_file_protection']={'equal_count':len(equal),'changed':changed,'missing':missing,
                                 'protected_sha256':{p:sha(root/p) for p in protected}}
    # Reproduce the added V3 block errors, including the revised uncertainty of 0.879.
    v3=root/'ausgabe/abstandsregel';B=read(v3/'bloecke.json');R=read(v3/'ergebnis.json')
    report['v3_block_summary_checks']={}
    selections=[('new_all',R['neu'],R['lesart_neu']),
                ('new_fresh',[r for r in R['neu'] if r['h'] not in [2,4,6]],R['lesart_neu_frisch']),
                ('old_all',R['bis_1e8'],R['teilbereiche']['bis 10⁸']),
                ('old_fresh',[r for r in R['bis_1e8'] if r['h'] not in [2,4,6,12,36]],R['lesart_bis_1e8_frisch'])]
    for label,values,expected in selections:
        start=values[0]['von']//B['block'];stop=values[0]['bis']//B['block'];nb=stop-start
        active=[v for v in values if not v['null']];null=[v for v in values if v['null']]
        den=sum(v['soll']**2/v['fehler']**2 for v in active)
        slope=sum(v['wert']*v['soll']/v['fehler']**2 for v in active)/den
        residual=np.zeros(nb)
        for v in active:
            key=f"{v['h']}_{v['seite']}";y=np.array(B['messwert'][key][start:stop]);pred=np.array(B['vorhersage'][key][start:stop])
            residual+=(y-slope*pred)*v['soll']/v['fehler']**2/den
        blockse=math.sqrt(nb/(nb-1)*float(residual@residual))
        nw=sum(1/v['fehler']**2 for v in null)
        nullmean=sum(v['wert']/v['fehler']**2 for v in null)/nw
        nullblocks=sum(np.array(B['messwert'][f"{v['h']}_{v['seite']}"][start:stop])/v['fehler']**2/nw for v in null)
        nullse=math.sqrt(nb/(nb-1)*float(np.sum((nullblocks-nullmean/nb)**2)))
        result={'steigung':slope,'steigung_blockfehler':blockse,'null_mittel':nullmean,'null_blockfehler':nullse}
        for key,value in result.items():assert abs(value-expected[key])<1e-11,(label,key,value,expected[key])
        report['v3_block_summary_checks'][label]=result
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':'PASS','classified_patterns':report['classified_patterns'],
                      'raw_sum_checks':report['raw_sum_checks'],'far_field':combined,
                      'transition_Q':{k:v['Q'] for k,v in report['transition'].items()},
                      'v3':report['v3_block_summary_checks'],'changed_old_files':changed,'output':str(args.output)},ensure_ascii=False,indent=2))


if __name__=='__main__':main()
