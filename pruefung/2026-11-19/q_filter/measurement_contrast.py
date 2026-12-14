#!/usr/bin/env python3
"""Existing V5 data only: contrast h=12 minus h=6, upper side.

Reads numeric NPZ fields independently, without importing project modules.
No prime enumeration, no data mutation.
"""
import sys,json,hashlib,math
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
REPO=Path(sys.argv[1])
folder=REPO/'ausgabe'/'versuch5'
src=folder/'erkundung_1e9.npz'
predsrc=folder/'theorie_erkundung_1e9.json'
raw=np.load(src,allow_pickle=False)
hist=json.loads(predsrc.read_text())
lo,hi=int(raw['lo']),int(raw['hi'])
assert (lo,hi)==(10**9,2*10**9)
x=lo*math.sqrt(2)
gaps=list(map(int,raw['abstaende']))
nb=raw['paare'].shape[1]
assert nb==40
edges=raw['kanten']
log_y=math.log10(x)-(edges[:-1:2]+edges[2::2])/2
ix=np.array([int(np.argmin(abs(log_y-k['log_y']))) for k in hist['klassen']])
assert all(abs(log_y[i]-k['log_y'])<.02 for i,k in zip(ix,hist['klassen']))
assert [int(i) for i in ix]==list(range(13,23))

data={}
comparisons=[]
for h in [6,12]:
 i=gaps.index(h)
 pairs=raw['paare'][i]
 n=int(pairs.sum())
 Nunit=n/math.sqrt(x)
 # Family and quarter-class axes are summed independently of project functions.
 numerator=raw['summe_ac'][i,0].reshape(nb,3,27,2).sum(axis=(1,3))
 denom=raw['summe_a2'][i,0].reshape(3,27,2).sum(axis=(0,2))
 bc=numerator[:,ix]/denom[ix][None,:]/Nunit
 b=bc.sum(axis=0)
 share=pairs/n
 residual=bc-share[:,None]*b[None,:]
 se=np.sqrt(nb/(nb-1)*np.sum(residual**2,axis=0))
 old=hist['seiten'][f'{h}_gross']
 for label,new,existing in [('b',b,old['b']),('blockfehler',se,old['blockfehler'])]:
  difference=float(np.max(np.abs(new-np.array(existing))))
  comparisons.append({'side':h,'field':label,'max_abs_difference':difference})
  assert np.allclose(new,existing,rtol=1e-12,atol=1e-12)
 data[h]=dict(n=n,unit=Nunit,pairs=pairs,block=bc,mean=b,residual=residual,se=se,
              prediction=np.array(old['theorie']))

d=data[12]['mean']-data[6]['mean']
rd=data[12]['residual']-data[6]['residual']
covariance=nb/(nb-1)*np.sum(data[12]['residual']*data[6]['residual'],axis=0)
rho=covariance/(data[12]['se']*data[6]['se'])
sd=np.sqrt(nb/(nb-1)*np.sum(rd**2,axis=0))
naive=np.sqrt(data[12]['se']**2+data[6]['se']**2)
assert np.allclose(sd**2,naive**2-2*covariance,rtol=1e-12,atol=1e-13)
pred=data[12]['prediction']-data[6]['prediction']

rows=[]
for j,k in enumerate(hist['klassen']):
 rows.append(dict(index=j,half_class_index=int(ix[j]),log_y=k['log_y'],d_exponent_low=k['von'],d_exponent_high=k['bis'],
    patterns=k['muster'],b_6=float(data[6]['mean'][j]),b_12=float(data[12]['mean'][j]),
    se_6=float(data[6]['se'][j]),se_12=float(data[12]['se'][j]),
    covariance=float(covariance[j]),correlation=float(rho[j]),difference_12_minus_6=float(d[j]),
    difference_block_se=float(sd[j]),difference_se_if_independent=float(naive[j]),
    historical_model_difference=float(pred[j]),observed_minus_model=float(d[j]-pred[j]),
    residual_in_block_se=float((d[j]-pred[j])/sd[j])))

result={'description':'Retrospective contrast of existing exploration data, not a new test',
 'definition':'r_h,b = contribution_h,b - (N_h,b/N_h)*sum_b(contribution_h,b); SE(delta)^2 = 40/39 * sum_b (r_12,b-r_6,b)^2',
 'input_files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [src,predsrc]},
 'lo':lo,'hi':hi,'blocks':nb,'side':'upper','pair_counts':{str(h):data[h]['n'] for h in data},
 'existing_value_comparisons':comparisons,'rows':rows,
 'block_data':{str(h):{'pair_counts':data[h]['pairs'].tolist(),'contributions':data[h]['block'].tolist(),
                     'centered_residuals':data[h]['residual'].tolist()} for h in data}}
(ROOT/'measurement_contrast.json').write_text(json.dumps(result,indent=2)+'\n')
lines=['# Vorhandene Messdaten: h=12 minus h=6, größere Seite','',
       'Nachträgliche Zerlegung des bereits ausgewerteten Erkundungsabschnitts 10⁹<p≤2·10⁹. Keine neue Zählung und kein unabhängiger Test.',
       '', 'Die Fehler berücksichtigen die gemeinsame Nutzung derselben Primzahlen: Jeder der 40 Blockbeiträge wird zunächst mit dem jeweiligen Paaranteil N(h,b)/N(h) zentriert. Danach werden die Residuen für h=12 und h=6 subtrahiert. Der Fehler der Differenz ist sqrt(40/39 · Summe der quadrierten Differenzresiduen).',
       '', '| log₁₀ y | b₆ | b₁₂ | b₁₂−b₆ | gemeinsamer Blockfehler | Fehler bei angenommener Unabhängigkeit | Blockkorrelation | historische Modelldifferenz | Messung−Modell |',
       '|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:
 keys=['log_y','b_6','b_12','difference_12_minus_6','difference_block_se','difference_se_if_independent','correlation','historical_model_difference','observed_minus_model']
 lines.append('| '+' | '.join(f'{r[k]:.9f}' for k in keys)+' |')
f=rows[3]
lines+=['','## Auffällige Klasse','',
       f"Für 10^8,5≤d<10⁹ (Index 3, log₁₀ y≈0,40) ist die gemessene Differenz **{f['difference_12_minus_6']:.12f} ± {f['difference_block_se']:.12f}**.",
       f"Die historische Modelldifferenz lautet {f['historical_model_difference']:.12f}; Messung minus Modell ist {f['observed_minus_model']:.12f}, entsprechend {f['residual_in_block_se']:.6f} reinen Blockfehlern.",
       '', 'Die Rechnung enthält keine zusätzliche theoretische oder numerische Toleranz für die Modelldifferenz. Die Modellwerte stammen aus der historischen JSON-Datei; ihre Zerlegung wird gesondert geprüft.',
       'Die 40 Blöcke liefern einen empirischen Fehler unter den bekannten Blockannahmen. Deterministischer Profilverlauf innerhalb des Intervalls und Abhängigkeit zwischen Blöcken sind dadurch nicht automatisch entfernt.',
       '', 'Reproduktion: `python measurement_contrast.py PFAD_ZUM_REPOSITORY`. Benötigt NumPy. Die Quelldateien werden nur gelesen.']
(ROOT/'MESSVERGLEICH.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({'comparisons':comparisons,'focus':f,'pairs':result['pair_counts']},indent=2))
