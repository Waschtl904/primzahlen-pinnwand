#!/usr/bin/env python3
"""Compare the JSON conductor-class aggregates with the independent main-family recount."""
import argparse,json,math
from pathlib import Path
r=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--package-path',type=Path,required=True);args=ap.parse_args()
source=json.loads((args.package_path/'ausgabe'/'versuch4'/'bloecke_1e9.json').read_text())
own=json.loads((r/'independent_recount.json').read_text())
edges=source['kanten'];classes=[i for i in range(len(edges)-1) if edges[i+1]<=6.0]
assert classes==list(range(11))
rows=[];checked=0
for case in own['totals']:
    key=f"{case['h']}_{case['side']}";given=source['seiten'][key]
    D=sum(given['summe_a2'][i] for i in classes)
    ownD=case['pairs']/case['sigma_coin_model']**2
    assert math.isclose(D,ownD,rel_tol=2e-13),(key,D,ownD)
    differences=[]
    for b,block in enumerate(own['blocks']):
        point=next(c for c in block['cases'] if c['h']==case['h'] and c['side']==case['side'])
        beta=sum(given['summe_ac'][b][i] for i in classes)/D
        difference=abs(beta-point['beta']);differences.append(difference)
        # Eleven class numerators rounded to six decimals in the supplied JSON.
        assert difference<=len(classes)*0.500001e-6/D+1e-10,(key,b,difference)
        checked+=1
    rows.append({'case':key,'D_from_classes':D,'D_from_independent_recount':ownD,'max_beta_difference':max(differences),'rounding_error_bound':len(classes)*0.500001e-6/D})
ccounts={line.split()[0]:int(line.split()[1]) for line in (r/'gegencheck_paarzahlen.txt').read_text().splitlines()}
for h in [12,36]:
    assert ccounts[f'h{h}']==next(c['pairs'] for c in own['totals'] if c['h']==h)
report={'denominators_checked':4,'main_family_block_points_checked':checked,'independent_c_pair_counts_checked':2,'independent_c_prime_count':ccounts['primes'],'cases':rows}
(r/'class_sums_check.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
