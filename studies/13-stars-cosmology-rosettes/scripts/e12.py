"""E1: Brüche der Punktfolge (zwei gleiche hintereinander) mit Text des Absatzes. E2: Sternabstände (Zeilen) auf f108v/f111r/f111v
gegen Abstände echter Absatzanfänge auf den übrigen Seiten."""
import os,sys,json
import numpy as np
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import q20
R=q20.load(); pages=sorted(set(r['page'] for r in R))
br=[]
for pg in pages:
    L=[r for r in R if r['page']==pg]; S=[(i,r) for i,r in enumerate(L) if r['star']]
    for (i0,a),(i1,b) in zip(S,S[1:]):
        if a['star']['dotted']==b['star']['dotted']:
            br.append(dict(seite=pg,zeile=b['n'],dotted=b['star']['dotted'],absatzanfang=b['par_start'],erstes=' '.join(b['words'][:2])))
gaps_dense=[];gaps_par=[]
for pg in pages:
    L=[r for r in R if r['page']==pg]
    si=[i for i,r in enumerate(L) if r['star']]; pi=[i for i,r in enumerate(L) if r['par_start']]
    if pg in ('f108v','f111r','f111v'): gaps_dense+=list(np.diff(si))
    else: gaps_par+=list(np.diff(pi))
res=dict(punktfolge_brueche=br,n_brueche=len(br),
  abstand_stern_dicht=dict(Counter(int(x) for x in gaps_dense)),mittel_dicht=float(np.mean(gaps_dense)),sd_dicht=float(np.std(gaps_dense)),
  abstand_absatz_sonst=dict(Counter(int(x) for x in gaps_par)),mittel_absatz=float(np.mean(gaps_par)),sd_absatz=float(np.std(gaps_par)),
  cv_dicht=float(np.std(gaps_dense)/np.mean(gaps_dense)),cv_absatz=float(np.std(gaps_par)/np.mean(gaps_par)))
json.dump(res,open('../data/e12.json','w'),indent=1,ensure_ascii=False); print(json.dumps(res,indent=1,ensure_ascii=False))
