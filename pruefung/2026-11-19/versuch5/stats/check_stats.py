#!/usr/bin/env python3
"""Independent read of V5 NPZ block aggregates; no project modules imported."""
import json, pathlib, math, sys
import numpy as np
from scipy.stats import f, chi2

repo=pathlib.Path(sys.argv[1])
out=pathlib.Path(__file__).with_name('stats_check.json')
root=repo/'ausgabe/versuch5'
v=json.loads((root/'vorhersage.json').read_text())
e=json.loads((root/'ergebnis.json').read_text())
z=np.load(root/'test_1e9.npz')
names=list(v['seiten']); ns=6; nb=z['paare'].shape[-1]
x=int(z['lo'])*math.sqrt(2)
n=np.repeat(z['paare'].sum(axis=-1),2)
units=n/math.sqrt(x)
shares=np.repeat(z['paare']/z['paare'].sum(axis=-1)[:,None],2,axis=0)
sa=z['summe_ac'].reshape(ns,nb,3,27,2).sum(axis=(2,4))
ss=z['summe_a2'].reshape(ns,3,27,2).sum(axis=(1,3))
blocks=sa/ss[:,None,:]/units[:,None,None]
vals=blocks.sum(axis=1)
res=blocks-vals[:,None,:]*shares[:,:,None]
se=np.sqrt(nb/(nb-1)*np.sum(res**2,axis=1))
ys=math.log10(x)-(z['kanten'][:-1:2]+z['kanten'][2::2])/2
ly=[c['log_y'] for c in v['klassen']]
ix=np.array([np.argmin(abs(ys-t)) for t in ly])
pred=np.array([v['seiten'][name]['theorie'] for name in names])
delta=vals[:,ix]-pred
sig=se[:,ix]
tol=.02
zz=delta/np.sqrt(sig**2+tol**2)
share_bar=shares.mean(axis=0)
bm=blocks.mean(axis=0)
rm=bm-bm.sum(axis=0)[None,:]*share_bar[:,None]
sm=np.sqrt(nb/(nb-1)*np.sum(rm**2,axis=0))[ix]
dm=delta.mean(axis=0)
zm=dm/np.sqrt(sm**2+tol**2)
calc={'A1':float((zz[:,3]**2).sum()),'A2':[float(dm[3]),float(sm[3]),float(zm[3])],
      'B1':float((zz[:,2:]**2).sum()),'B2':float((zm[2:]**2).sum()),
      'B3':float(np.max((zz[:,2:]**2).sum(axis=1))),
      'B_seite':{name:float((zz[i,2:]**2).sum()) for i,name in enumerate(names)},
      'C1':float((zz[:,:2]**2).sum())}
checks=[]
def check(key,a,b,atol=1e-10):
 checks.append({'key':key,'max_abs_error':float(np.max(np.abs(np.asarray(a)-np.asarray(b)))),'pass':bool(np.allclose(a,b,atol=atol,rtol=1e-12))})
for k in ['A1','A2','B1','B2','B3','C1']:
 check(k,calc[k],e[k])
for i,name in enumerate(names):
 check(name+'.B',calc['B_seite'][name],e['B_seite'][name])
 check(name+'.N',n[i],e['seiten'][name]['n'])
 check(name+'.K',z['dK'].reshape(ns,nb)[i].sum(),e['seiten'][name]['dK'])
 for j,y in enumerate(ly):
  check(f'{name}.b.{y}',vals[i,ix[j]],e['seiten'][name]['b'][str(y)])
  check(f'{name}.se.{y}',sig[i,j],e['seiten'][name]['blockfehler'][str(y)])
  check(f'{name}.prediction.{y}',pred[i,j],e['seiten'][name]['vorhersage'][str(y)])

model4={round(m['log_y'],2):m for m in json.loads((repo/'ausgabe/versuch4/modell.json').read_text())['modell']}
k_actual=z['dK'].reshape(ns,nb).sum(axis=1)/units
comp={}
for art in ['modell4','naiv','null']:
 if art=='modell4':
  old=np.array([[model4[y]['rand']-kk/2*model4[y]['anteil'] for y in ly[2:]] for kk in k_actual])
 elif art=='naiv':old=np.repeat((-k_actual/2)[:,None],8,axis=1)
 else:old=np.zeros((ns,8))
 quads=((vals[:,ix[2:]]-old)/sig[:,2:])**2
 comp[art]={'A':float(quads[:,1].sum()),'B':float(quads.sum())}
 check(art+'.A',comp[art]['A'],e['A_vergleich'][art])
 check(art+'.B',comp[art]['B'],e['B_vergleich'][art])
calc['comparisons_without_tolerance']=comp

def far(threshold, expected):
 mask=ys>=threshold-1e-9
 k=(np.array([v['seiten'][name]['k_erwartet'] for name in names]) if expected
    else z['dK'].reshape(ns,nb).sum(axis=1)/units)
 # Weights equal the inverse coin-model variance; no original routines imported.
 weights=ss[:,mask]*units[:,None]**2/n[:,None]
 contrib=(blocks[:,:,mask]*weights[:,None,:]).sum(axis=2)/weights.sum(axis=1)[:,None]/(-k[:,None]/2)
 indiv=contrib.sum(axis=1)
 indiv_se=np.sqrt(nb/(nb-1)*np.sum((contrib-indiv[:,None]*shares)**2,axis=1))
 denom=np.sum(weights.sum(axis=1)*(k/2)**2)
 combined=((blocks[:,:,mask]*weights[:,None,:]).sum(axis=2)*(-k[:,None]/2)).sum(axis=0)/denom
 slope=combined.sum()
 err=np.sqrt(nb/(nb-1)*np.sum((combined-slope*share_bar)**2))
 return {'wert':float(slope),'fehler':float(err),'abstand':float(abs(slope-1)/err),
         'einzeln':{name:{'wert':float(indiv[i]),'fehler':float(indiv_se[i])} for i,name in enumerate(names)}}
for key,t,k in [('C2',2.4,True),('C2_tatsaechlich',2.4,False),('C_wie_versuch4',1.4,False)]:
 calc[key]=far(t,k)
 for item in ['wert','fehler','abstand']: check(key+'.'+item,calc[key][item],e[key][item])
 for name in names:
  for item in ['wert','fehler']:check(key+'.'+name+'.'+item,calc[key]['einzeln'][name][item],e[key]['einzeln'][name][item])

def covdiag(d,R):
 C=nb/(nb-1)*(R.T@R)
 std=np.sqrt(np.diag(C))
 corr=C/std[:,None]/std[None,:]
 q=float(d@np.linalg.solve(C,d))
 dim=len(d)
 fp=q*(nb-dim)/(dim*(nb-1))
 return {'cov':C.tolist(),'correlation':corr.tolist(),'condition_number':float(np.linalg.cond(C)),
         'Q_no_tolerance':q,'Hotelling_F':float(fp),'F_df':[dim,nb-dim],
         'p_assuming_iid_normal_blocks':float(f.sf(fp,dim,nb-dim)),
         'Q_add_diagonal_0p02_squared':float(d@np.linalg.solve(C+tol**2*np.eye(dim),d))}
diagnostics={
 'no_tolerance':{'A1':float(np.sum((delta[:,3]/sig[:,3])**2)),
                 'B1':float(np.sum((delta[:,2:]/sig[:,2:])**2)),
                 'B2':float(np.sum((dm[2:]/sm[2:])**2)),
                 'B3':float(np.max(np.sum((delta[:,2:]/sig[:,2:])**2,axis=1))),
                 'C1':float(np.sum((delta[:,:2]/sig[:,:2])**2)),
                 'max_abs_individual_z':float(np.max(abs(delta/sig)))},
 'A_six_side_covariance':covdiag(delta[:,3],res[:,:,ix[3]].T),
 'B_eight_class_means_covariance':covdiag(dm[2:],rm[:,ix[2:]]),
 'class_means':[{'log_y':y,'delta':float(dm[j]),'block_se':float(sm[j]),
                 'z_block_only':float(dm[j]/sm[j]),'z_with_tolerance':float(zm[j])} for j,y in enumerate(ly)],
 'difference_correct_side_residual_vs_common_share_SE':float(np.max(abs(
     np.sqrt(nb/(nb-1)*np.sum(res.mean(axis=0)**2,axis=0))[ix]-sm))),
 'chi_square_thresholds':{str(df):[float(chi2.ppf(.99,df)),float(chi2.ppf(.999,df))] for df in [6,48,8,12]},
 'warning':'All covariance diagnostics are post hoc and conditional on block assumptions. They do not replace preregistered criteria.'}
oi,oj=np.unravel_index(np.argmax(abs(delta/sig)),delta.shape)
diagnostics['largest_residual']={'side':names[oi],'log_y':ly[oj],'predicted':float(pred[oi,oj]),
 'measured':float(vals[oi,ix[oj]]),'block_se':float(sig[oi,oj]),'z_block_only':float(delta[oi,oj]/sig[oi,oj]),
 'z_with_tolerance':float(zz[oi,oj])}
result={'all_pass':all(c['pass'] for c in checks),'comparisons':len(checks),'max_abs_error':max(c['max_abs_error'] for c in checks),
        'reproduced':calc,'diagnostics':diagnostics,'checks':checks}
out.write_text(json.dumps(result,indent=2))
print(json.dumps({k:result[k] for k in ['all_pass','comparisons','max_abs_error','reproduced']},indent=2))
print(json.dumps({k:diagnostics[k] for k in ['no_tolerance','difference_correct_side_residual_vs_common_share_SE']},indent=2))
for k in ['A_six_side_covariance','B_eight_class_means_covariance']:
 print(k,json.dumps({a:b for a,b in diagnostics[k].items() if a not in ['cov','correlation']}))
