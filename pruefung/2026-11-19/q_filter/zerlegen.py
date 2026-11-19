#!/usr/bin/env python3
"""Export unchanged V5 model terms and separate their explicit Q divisibility.

No prime-pair counting. Uses the existing einzeln=True API with original defaults.
Run from a full repository checkout, or pass --repo PATH.
"""
from pathlib import Path
import argparse, csv, hashlib, importlib.util, json, math, time

ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--repo',type=Path,default=ROOT.parents[2])
args=parser.parse_args()
repo=args.repo.resolve()
source=repo/'versuch5_theorie.py'
reference=repo/'ausgabe/versuch5/theorie_erkundung_1e9.json'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
# Freeze the historical computation; do not silently use changed model code.
for p, digest in [
    (source,'2db8f6a29a78ce40542aa8cebab7894989d8abb1539768f348d40e3e7f850ba6'),
    (reference,'99b54cec9cbb648adbb2984c0f6c87a534b62a2e7af94771e1fd21a4d0665d27')]:
    if sha(p)!=digest:
        raise ValueError(f'Historical input has changed: {p.name}')
hist=json.loads(reference.read_text())
assert hist['lo']==10**9
group_names=['00','10','01','11']
group_bits=[(0,0),(1,0),(0,1),(1,1)]
signs=[(1,1),(-1,1),(1,-1),(-1,-1)]
start=time.monotonic()
spec=importlib.util.spec_from_file_location('v5_theory_unchanged',source)
th=importlib.util.module_from_spec(spec)
spec.loader.exec_module(th)
settings={k:getattr(th,k) for k in ['M_TAFEL','J_TAFEL','E_MAX','Y_MIN','C_MIN','Q_MAX','N_GROSS','N_KLEIN','C_GROSS']}
expected={'M_TAFEL':131072,'J_TAFEL':1500,'E_MAX':150,'Y_MIN':2e-5,'C_MIN':.002,'Q_MAX':3000,'N_GROSS':12000,'N_KLEIN':1500,'C_GROSS':.05}
assert settings==expected
result={'status':'retrospective model decomposition, not a new prediction test',
        'source_commit':'2666c8afaa382ddcf1ce82d65b511cb6fece1f47',
        'source_sha256':sha(source),'reference_sha256':sha(reference),
        'lo':hist['lo'],'hi':2*hist['lo'],'side':'gross','contrast':'h12 minus h6',
        'seed':0,'settings':settings,'group_order':group_names,'q_selection':{},'classes':[]}
for h in [6,12]:
    qs=th.schieflagen(h,'gross')
    result['q_selection'][str(h)]=[{'q':q,'c':c,'mask':mask,'parity_sign':sgn,'phi_factor':phi}
                                   for q,c,mask,sgn,phi,divs in qs]
union=sorted({v['q'] for arr in result['q_selection'].values() for v in arr})
result['q_union']=union

def split(terms):
    direct={g:math.fsum(b for q,c,b in terms if (int(q%5==0),int(q%7==0))==bits)
            for g,bits in zip(group_names,group_bits)}
    # Independent assembly: build four signed totals, then apply inverse Walsh.
    signed=[math.fsum((s5 if q%5==0 else 1)*(s7 if q%7==0 else 1)*b for q,c,b in terms)
            for s5,s7 in signs]
    filtered={g:math.fsum((s5**a)*(s7**b)*v for (s5,s7),v in zip(signs,signed))/4
              for g,(a,b) in zip(group_names,group_bits)}
    return direct,signed,filtered

for j,meta in enumerate(hist['klassen']):
    klass=th.Klasse(meta['von'],meta['bis'],keim=0)
    assert klass.anzahl==meta['muster']
    row={'index':j,**meta,'log_y_exact':hist['log_x']-(meta['von']+meta['bis'])/2,'sides':{}}
    for h in [6,12]:
        total,terms=klass.vorhersage(hist['lo'],h,'gross',einzeln=True)
        old=hist['seiten'][f'{h}_gross']['theorie'][j]
        direct,signed,filtered=split(terms)
        included={q:(c,b) for q,c,b in terms}
        selected={v['q']:v['c'] for v in result['q_selection'][str(h)]}
        checks={'historical_difference':total-old,
                'reconstruction_difference':math.fsum(direct.values())-total,
                'walsh_max_difference':max(abs(direct[g]-filtered[g]) for g in group_names)}
        assert max(abs(v) for v in checks.values())<1e-11,(j,h,checks)
        row['sides'][str(h)]={'total':total,'historical':old,'groups':direct,
                             'signed_totals':signed,'walsh_groups':filtered,'checks':checks,
                             'terms':[{'q':q,'selected':q in selected,'emitted':q in included,
                                       'c':selected.get(q,0.0),'contribution':included.get(q,(0.0,0.0))[1],
                                       'group':f'{int(q%5==0)}{int(q%7==0)}'} for q in union]}
        print(f'class {j+1}/10 h={h} log_y={meta["log_y"]:.2f} total={total:.12f} elapsed={time.monotonic()-start:.1f}s',flush=True)
    row['difference']={'total':row['sides']['12']['total']-row['sides']['6']['total'],
                       'groups':{g:row['sides']['12']['groups'][g]-row['sides']['6']['groups'][g] for g in group_names}}
    assert abs(math.fsum(row['difference']['groups'].values())-row['difference']['total'])<1e-11
    result['classes'].append(row)
    (ROOT/'beitraege.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')

result['elapsed_seconds']=time.monotonic()-start
result['checks']={k:max(abs(r['sides'][str(h)]['checks'][k]) for r in result['classes'] for h in [6,12])
                  for k in ['historical_difference','reconstruction_difference','walsh_max_difference']}
(ROOT/'beitraege.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
with (ROOT/'gruppen.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['index','log_y','log10_D_min','log10_D_max','profile','total',*group_names])
    for r in result['classes']:
        for name,s in [('h6',r['sides']['6']),('h12',r['sides']['12']),('h12_minus_h6',r['difference'])]:
            w.writerow([r['index'],r['log_y'],r['von'],r['bis'],name,s['total'],*[s['groups'][g] for g in group_names]])
with (ROOT/'einzelbeitraege.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['class_index','log_y','h','q','selected','emitted','coefficient','contribution','group'])
    for r in result['classes']:
        for h in [6,12]:
            for t in r['sides'][str(h)]['terms']:
                w.writerow([r['index'],r['log_y'],h,t['q'],t['selected'],t['emitted'],t['c'],t['contribution'],t['group']])
print(json.dumps({'done':True,'seconds':result['elapsed_seconds'],'q_union':len(union),'checks':result['checks'],'focus':result['classes'][3]['difference']},ensure_ascii=False),flush=True)
