#!/usr/bin/env python3
"""Audit exported Q contributions; no theory rerun and no prime-counting run.

Usage: python audit_groups.py BEITRAEGE_JSON REPOSITORY_PATH
"""
from pathlib import Path
from fractions import Fraction
import json,hashlib,math,sys

ROOT=Path(__file__).resolve().parent
SRC=Path(sys.argv[1]);REPO=Path(sys.argv[2])
doc=json.loads(SRC.read_text())
refpath=REPO/'ausgabe/versuch5/theorie_erkundung_1e9.json'
sourcepath=REPO/'versuch5_theorie.py'
ref=json.loads(refpath.read_text())
assert hashlib.sha256(refpath.read_bytes()).hexdigest()==doc['reference_sha256']
assert hashlib.sha256(sourcepath.read_bytes()).hexdigest()==doc['source_sha256']
assert doc['seed']==0 and doc['lo']==10**9 and doc['hi']==2*10**9 and doc['side']=='gross'
assert doc['settings']['C_MIN']==.002 and doc['settings']['Q_MAX']==3000
GROUPS=['00','10','01','11']
assert doc['group_order']==GROUPS

def factors(q):
    r=q; out=[];p=2
    while p*p<=r:
        if r%p==0:
            e=0
            while r%p==0:r//=p;e+=1
            out.append((p,e))
        p+=1
    if r>1:out.append((r,1))
    return out

def legendre(h,p):
    k=pow(h%p,(p-1)//2,p)
    return 0 if k==0 else 1 if k==1 else -1

def coef(h,fac):
    c=Fraction(1)
    for p,_ in fac:c*=-Fraction(legendre(h,p),p-2)
    return c

def group(q):return ('1' if q%5==0 else '0')+('1' if q%7==0 else '0')

# Finite coefficient-filter enumeration, not a sieve of prime data.
selected={}
for q in range(1,3001,2):
    fac=factors(q)
    if any(e!=1 for p,e in fac) or q%3==0:continue
    c=coef(6,fac)
    if abs(c)>=Fraction(1,500):selected[q]=fac
assert set(doc['q_union'])==set(selected)
assert len(doc['q_union'])==len(selected)==191
by_side={h:{r['q']:r for r in doc['q_selection'][str(h)]} for h in [6,12]}
assert all(set(x)==set(selected) and len(x)==191 for x in by_side.values())

coefficient_error=0.; coefficient_relation_error=0.
for q,fac in selected.items():
    c6=coef(6,fac);c12=coef(12,fac)
    twist=math.prod(legendre(2,p) for p,_ in fac)
    assert c12==twist*c6
    for h,c in [(6,c6),(12,c12)]:
        err=abs(float(c)-by_side[h][q]['c']);coefficient_error=max(coefficient_error,err)
        assert err<1e-15
    err=abs(by_side[12][q]['c']-twist*by_side[6][q]['c'])
    coefficient_relation_error=max(coefficient_relation_error,err)
    assert err<1e-15

H=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]
rows=[];max_group=0.;max_walsh=0.;max_total=0.;checks_count=0
for k,cl in enumerate(doc['classes']):
    assert cl['index']==k
    sides={}
    for h in [6,12]:
        side=cl['sides'][str(h)]
        terms=side['terms']
        assert {t['q'] for t in terms}==set(selected) and len(terms)==191
        for t in terms:
            assert t['selected'] is True and t['group']==group(t['q'])
            assert t['c']==by_side[h][t['q']]['c']
            if not t['emitted']:assert t['contribution']==0
        groups={g:math.fsum(t['contribution'] for t in terms if group(t['q'])==g) for g in GROUPS}
        # Signed filters are evaluated directly from individual terms, not stored groups.
        signed=[math.fsum(row[GROUPS.index(group(t['q']))]*t['contribution'] for t in terms) for row in H]
        back={g:math.fsum(H[i][j]*signed[j] for j in range(4))/4 for i,g in enumerate(GROUPS)}
        for g in GROUPS:
            max_group=max(max_group,abs(groups[g]-side['groups'][g]))
            max_walsh=max(max_walsh,abs(back[g]-groups[g]),abs(back[g]-side['walsh_groups'][g]))
            assert abs(groups[g]-side['groups'][g])<3e-15
            assert abs(back[g]-groups[g])<3e-15
        assert max(abs(a-b) for a,b in zip(signed,side['signed_totals']))<3e-15
        historical=ref['seiten'][f'{h}_gross']['theorie'][k]
        assert side['total']==side['historical']==historical
        direct=math.fsum(t['contribution'] for t in terms)
        max_total=max(max_total,abs(direct-historical))
        assert abs(direct-historical)<3e-15
        sides[h]={'groups':groups,'signed_totals':signed,'walsh_groups':back,'direct_total':direct,'historical_total':historical}
        checks_count+=1
    deltas={g:sides[12]['groups'][g]-sides[6]['groups'][g] for g in GROUPS}
    direct_delta=math.fsum(t12['contribution']-t6['contribution'] for t12,t6 in zip(cl['sides']['12']['terms'],cl['sides']['6']['terms']))
    assert all(a['q']==b['q'] for a,b in zip(cl['sides']['12']['terms'],cl['sides']['6']['terms']))
    for g in GROUPS:assert abs(deltas[g]-cl['difference']['groups'][g])<3e-15
    assert abs(direct_delta-cl['difference']['total'])<3e-15
    assert abs(math.fsum(deltas.values())-cl['difference']['total'])<3e-15
    rows.append({'index':k,'log_y':cl['log_y'],'groups':deltas,'direct_delta':direct_delta,
                 'historical_delta':cl['difference']['total'],'sides':sides})

result={'all_pass':True,'input_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),
 'source_commit':doc['source_commit'],'q_count':191,'historical_totals_checked':checks_count,
 'coefficient_formula_max_abs_error':coefficient_error,'coefficient_twist_max_abs_error':coefficient_relation_error,
 'direct_group_max_abs_error':max_group,'walsh_max_abs_error':max_walsh,'direct_total_max_abs_error':max_total,
 'group_order':GROUPS,'walsh_matrix':H,'rows':rows,
 'scope':'Arithmetic audit of exported contributions; no independent regeneration of the G kernels or their truncation error.'}
(ROOT/'groups_audit.json').write_text(json.dumps(result,indent=2)+'\n')
lines=['# Unabhängige Prüfung der Q-Gruppen und Walsh-Filter','',
       'Geprüft wird die nachträgliche Zerlegung des unveränderten historischen Modells für h=12 minus h=6, größere Seite. Keine neue Primzahlzählung, kein neuer Vorhersagetest und kein erneuter Lauf der Theorie-Numerik.',
       '', '## Rechenprüfung','',
       '- Die 191 ausgewählten quadratfreien Q wurden separat als endliche Koeffizientenmenge Q≤3000, |c_Q|≥1/500 rekonstruiert. Beide Abstände verwenden exakt dieselbe Menge.',
       '- Die Koeffizienten wurden unabhängig mit rationaler Arithmetik aus den lokalen Legendre-Symbolen berechnet.',
       '- Für alle Q gilt exakt c_Q(12)=χ_Q(2)c_Q(6). Das ist eine Koeffizientenidentität; für die vollständigen Beiträge gilt sie wegen der unterschiedlichen Mustergewichte und Normalisierungen nicht automatisch.',
       '- Alle 20 gespeicherten Original-Gesamtsummen stimmen bitgleich mit den historischen JSON-Werten überein.',
       '- Die vier Gruppen wurden unabhängig aus den Einzelbeiträgen über die Teilbarkeit von Q durch 5 und 7 gebildet.',
       '- Vier vorzeichenveränderte Summen (++), (−+), (+−), (−−) wurden direkt aus den Einzelbeiträgen gerechnet und mit der 4×4-Walsh-Matrix zurücktransformiert.',
       f'- Größte Differenz der unabhängigen Gruppensumme: {max_group:.3g}; Walsh-Rekonstruktion: {max_walsh:.3g}; direkte Einzelbeitragssumme gegen historische Gesamtsumme: {max_total:.3g}.',
       '', '| log₁₀ y | Δ00 | Δ10 | Δ01 | Δ11 | Summe Δ |', '|---:|---:|---:|---:|---:|---:|']
for r in rows:lines.append('| '+f"{r['log_y']:.2f}"+' | '+' | '.join(f"{r['groups'][g]:.12f}" for g in GROUPS)+f" | {r['historical_delta']:.12f} |")
lines+=['', '00 bedeutet 5∤Q und 7∤Q; 10 bedeutet 5|Q und 7∤Q; 01 bedeutet 5∤Q und 7|Q; 11 bedeutet 35|Q.',
        '', '## Aussagegrenze','',
        'Diese Identitäten prüfen Buchführung, Koeffizientenselektion und Filterrekonstruktion. Die Walsh-Filter ändern rechnerisch Vorzeichen der ausgewählten Beiträge; sie sind keine neuen Primzahldaten und keine eigenständige kausale Probe der lokalen Paarbedingung.',
        'Die Einzelbeiträge der ursprünglichen Theorie-Numerik wurden hier nicht ein zweites Mal erzeugt. Insbesondere wird durch die exakte Rekonstruktion keine neue Fehlerschranke für Stichproben, Tabelleninterpolation oder Reihenabbrüche bewiesen.',
        '', 'Reproduktion: `python audit_groups.py PFAD_ZU_BEITRAEGE_JSON PFAD_ZUM_REPOSITORY`. Ausschließlich Python-Standardbibliothek.']
(ROOT/'GRUPPEN_AUDIT.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='rows'},indent=2))
print('focus',json.dumps({k:v for k,v in rows[3].items() if k!='sides'},indent=2))
