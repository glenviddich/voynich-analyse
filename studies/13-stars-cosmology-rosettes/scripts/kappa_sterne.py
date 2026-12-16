"""Zulassung A2: Quelle 1 (ZL-Kommentar) gegen Quelle 2 (blinder Scan-Kodierer, daten/kodierung_B.csv).
Zuordnung über Bildreihenfolge = ZL-Reihenfolge auf Seiten mit gleicher Sternzahl. κ für Zacken 7 vs 8, Punkt, Schweif."""
import os,sys,json,csv
import numpy as np
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import q20
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
R=q20.load(); key=json.load(open(os.path.join(D,'sterne_schluessel.json')))
B={r['id']:r for r in csv.DictReader(open(os.path.join(D,'kodierung_B.csv')))}
def kappa(a,b):
    n=len(a); po=np.mean([x==y for x,y in zip(a,b)]); ca,cb=Counter(a),Counter(b)
    pe=sum(ca[k]*cb[k] for k in set(a)|set(b))/n/n; return (po-pe)/(1-pe) if pe<1 else float('nan'),po,n
rows=[]
for sid,(pg,k) in key.items():
    zs=[r['star'] for r in R if r['page']==pg and r['star']]; s=zs[k-1]; b=B.get(sid)
    if not b or b['lesbar']!='ja': continue
    rows.append(dict(id=sid,page=pg,k=k,zl_pts=s['points'],zl_unsure=s['points_unsure'],zl_dot=s['dotted'],zl_tail=s['tail'],
                     b_pts=int(b['zacken']) if b['zacken'] else None,b_unsure=b['zacken_unsicher']=='1',b_dot=b['punkt'],b_tail=b['schweif']))
P=[r for r in rows if r['zl_pts'] in (7,8) and r['b_pts'] in (7,8) and not r['zl_unsure']]
P2=[r for r in P if not r['b_unsure']]
dot=[r for r in rows if r['b_dot'] in ('ja','nein')]; tail=[r for r in rows if r['b_tail'] in ('ja','nein')]
res=dict(n_lesbar=len(rows),
 zacken_7_8=dict(zip(('kappa','uebereinstimmung','n'),kappa([r['zl_pts'] for r in P],[r['b_pts'] for r in P]))),
 zacken_7_8_beide_sicher=dict(zip(('kappa','uebereinstimmung','n'),kappa([r['zl_pts'] for r in P2],[r['b_pts'] for r in P2]))),
 zacken_alle=dict(zip(('kappa','uebereinstimmung','n'),kappa([r['zl_pts'] for r in rows if r['b_pts']],[r['b_pts'] for r in rows if r['b_pts']]))),
 kreuztabelle=dict(Counter(f"{r['zl_pts']}/{r['b_pts']}" for r in rows)),
 punkt=dict(zip(('kappa','uebereinstimmung','n'),kappa([r['zl_dot'] for r in dot],[r['b_dot']=='ja' for r in dot]))),
 schweif=dict(zip(('kappa','uebereinstimmung','n'),kappa([r['zl_tail'] for r in tail],[r['b_tail']=='ja' for r in tail]))),
 seiten_mit_7_und_8_zl=sorted({r['page'] for r in P if any(x['page']==r['page'] and x['zl_pts']!=r['zl_pts'] for x in P)}))
json.dump(res,open(os.path.join(D,'a2_zulassung.json'),'w'),indent=1,default=float); print(json.dumps(res,indent=1,default=float))
