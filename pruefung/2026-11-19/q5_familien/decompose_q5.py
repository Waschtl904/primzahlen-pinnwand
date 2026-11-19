#!/usr/bin/env python3
"""Retrospective Q=5 decomposition of the frozen V5 model; no prime counts.

Uses original tables, cutoffs, global sample, weights and class denominator.
The additive split is exact algebra; outputs are floating-point model values.
"""
from pathlib import Path
import csv, hashlib, importlib.util, json, math, time
import numpy as np

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'source'
OUT=ROOT/'output'
OUT.mkdir(exist_ok=True)
expected={
 'versuch5_theorie.py':'2db8f6a29a78ce40542aa8cebab7894989d8abb1539768f348d40e3e7f850ba6',
 'theorie_erkundung_1e9.json':'99b54cec9cbb648adbb2984c0f6c87a534b62a2e7af94771e1fd21a4d0665d27',
 'einzelbeitraege.csv':'5048d5433193cb0a14f1fc2f8413ea89d89bfdc516e97fa04ba878880ced1948',
}
for name,digest in expected.items():
 assert hashlib.sha256((SRC/name).read_bytes()).hexdigest()==digest,name
historical=json.loads((SRC/'theorie_erkundung_1e9.json').read_text())
with (SRC/'einzelbeitraege.csv').open(newline='') as f:
 reference={(int(r['class_index']),int(r['h'])):float(r['contribution'])
            for r in csv.DictReader(f) if int(r['q'])==5}
started=time.monotonic()
spec=importlib.util.spec_from_file_location('original_v5',SRC/'versuch5_theorie.py')
th=importlib.util.module_from_spec(spec);spec.loader.exec_module(th)
settings={k:getattr(th,k) for k in ['M_TAFEL','J_TAFEL','E_MAX','Y_MIN','C_MIN','Q_MAX','N_GROSS','N_KLEIN','C_GROSS']}
rows=[]; classes=[]; max_reconstruction=0.0; max_identity=0.0

for j,meta in enumerate(historical['klassen']):
 klass=th.Klasse(meta['von'],meta['bis'],keim=0)
 assert klass.anzahl==meta['muster']
 # Recover labels lost by the original concatenation, without changing order.
 odd=np.ones(klass.anzahl); odd_sign=np.ones(klass.anzahl,dtype=np.int64)
 for k,l in enumerate(th.L):
  present=(klass.maske>>k)&1==1
  odd[present]*=l
  if l%4==3:odd_sign[present]*=-1
 base=klass.d/odd
 psi_sign=np.where(klass.gerade==1,1,-1)*odd_sign
 labels=np.full(klass.anzahl,'invalid',dtype='<U7')
 labels[(base==4)&(psi_sign==-1)]='-4'
 labels[(base==8)&(psi_sign==1)]='8'
 labels[(base==8)&(psi_sign==-1)]='-8'
 assert np.all(labels!='invalid')
 n=min(klass.anzahl,th.N_GROSS)
 idx=klass.reihenfolge[:n]
 qterm={h:next(x for x in th.schieflagen(h,'gross') if x[0]==5) for h in (6,12)}
 assert qterm[6][1]==-1/3 and qterm[12][1]==1/3
 assert qterm[6][2:]==qterm[12][2:] and qterm[6][3]==1
 _,_,mask,_,phi_q,divs=qterm[6]
 gut=(klass.maske[idx]&mask)==0
 x=historical['lo']*math.sqrt(2)
 y=x/klass.d[idx]/5
 even=klass.gerade[idx]
 phi=klass.phi[idx]*phi_q
 upper=klass.h_funktion(n,gut,y*math.sqrt(2),even,phi,divs)
 lower=klass.h_funktion(n,gut,y/math.sqrt(2),even,phi,divs)
 bracket=math.sqrt(2)*upper-lower
 by_h={}
 for h in (6,12):
  z,a2=klass.gewichte(h,'gross')
  denominator=float(a2.sum())
  c=qterm[h][1]
  scale=-2**0.25*(klass.anzahl/n)/denominator
  native=scale*c*float((z[idx]*bracket)[gut].sum())
  max_reconstruction=max(max_reconstruction,abs(native-reference[j,h]))
  family_rows=[]
  for family in ('-4','8','-8'):
   sel=gut&(labels[idx]==family)
   full=(labels==family)
   su=float((z[idx]*upper)[sel].sum())
   sl=float((z[idx]*lower)[sel].sum())
   endpoint_upper=scale*c*math.sqrt(2)*su
   endpoint_lower=-scale*c*sl
   total=endpoint_upper+endpoint_lower
   row={
    'class_index':j,'log_y_label':meta['log_y'],'log10_D_min':meta['von'],'log10_D_max':meta['bis'],
    'h':h,'family':family,'q':5,'coefficient':c,
    'class_population':klass.anzahl,'family_population':int(full.sum()),
    'global_sample_size':n,'family_sample_count':int((labels[idx]==family).sum()),
    'q5_eligible_family_sample_count':int(sel.sum()),
    'twisted_even_count':int((sel&(even==1)).sum()),'twisted_odd_count':int((sel&(even==0)).sum()),
    'global_extrapolation_factor':klass.anzahl/n,'global_denominator':denominator,
    'family_denominator_component':float(a2[full].sum()),
    'eligible_sample_weight_sum':float(z[idx][sel].sum()),
    'weighted_upper_H_sum':su,'weighted_lower_H_sum':sl,
    'upper_endpoint_signed_contribution':endpoint_upper,
    'lower_endpoint_signed_contribution':endpoint_lower,
    'contribution':total,'T_contribution':total/c,
    'effective_argument_min':float(y[sel].min()) if sel.any() else None,
    'effective_argument_max':float(y[sel].max()) if sel.any() else None,
    'endpoint_upper_parity_even':scale*c*math.sqrt(2)*float((z[idx]*upper)[sel&(even==1)].sum()),
    'endpoint_upper_parity_odd':scale*c*math.sqrt(2)*float((z[idx]*upper)[sel&(even==0)].sum()),
    'endpoint_lower_parity_even':-scale*c*float((z[idx]*lower)[sel&(even==1)].sum()),
    'endpoint_lower_parity_odd':-scale*c*float((z[idx]*lower)[sel&(even==0)].sum()),
   }
   assert abs(row['endpoint_upper_parity_even']+row['endpoint_upper_parity_odd']-endpoint_upper)<1e-12
   assert abs(row['endpoint_lower_parity_even']+row['endpoint_lower_parity_odd']-endpoint_lower)<1e-12
   rows.append(row);family_rows.append(row)
  family_total=math.fsum(r['contribution'] for r in family_rows)
  max_reconstruction=max(max_reconstruction,abs(family_total-reference[j,h]))
  by_h[h]={'native_order_value':native,'family_sum':family_total,'historical_q5':reference[j,h],
           'denominator':denominator,'families':family_rows}
 contrasts=[]
 for family in ('-4','8','-8'):
  a=next(r for r in by_h[6]['families'] if r['family']==family)
  b=next(r for r in by_h[12]['families'] if r['family']==family)
  diff=b['contribution']-a['contribution']
  ident=(b['T_contribution']+a['T_contribution'])/3
  sum_ident=(b['T_contribution']-a['T_contribution'])/3
  max_identity=max(max_identity,abs(diff-ident),abs(a['contribution']+b['contribution']-sum_ident))
  contrasts.append({'family':family,'b6':a['contribution'],'b12':b['contribution'],'difference':diff,
   'upper_endpoint_difference':b['upper_endpoint_signed_contribution']-a['upper_endpoint_signed_contribution'],
   'lower_endpoint_difference':b['lower_endpoint_signed_contribution']-a['lower_endpoint_signed_contribution'],
   'T6':a['T_contribution'],'T12':b['T_contribution']})
 classes.append({'index':j,**meta,'by_h':by_h,'family_contrasts':contrasts,
                 'difference':by_h[12]['family_sum']-by_h[6]['family_sum']})
 print(json.dumps({'class':j,'delta':classes[-1]['difference'],'elapsed_seconds':time.monotonic()-started}),flush=True)

assert max_reconstruction<1e-12 and max_identity<1e-12
result={'status':'RETROSPECTIVE_NONRIGOROUS_MODEL_DECOMPOSITION','source_commit':'40d905bb0fc8d7d6688927ff3fc9b84cd397cb6b',
 'source_hashes':expected,'settings':settings,'seed':0,'class_count':10,'q':5,'side':'gross',
 'interval':[historical['lo'],2*historical['lo']],
 'no_new_prime_counts':True,'family_renormalization':False,
 'preserved_original_global_sample':True,'profile_same_for_both_h':True,
 'scope':'Floating-point decomposition of existing finite model. No new model-error bound, no empirical family test, no control of nonquadratic remainder.',
 'max_reconstruction_error':max_reconstruction,'max_coefficient_identity_error':max_identity,
 'elapsed_seconds':time.monotonic()-started,'classes':classes}
(OUT/'q5_family_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
with (OUT/'q5_family_endpoints.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('FOCUS',json.dumps(classes[3],ensure_ascii=False),flush=True)
print('CHECKS',max_reconstruction,max_identity,flush=True)
