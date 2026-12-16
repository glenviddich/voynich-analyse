"""Negativkontrolle S1: Modell D (kanalsuche/basis.GenD, q0.8 mut0.8 K10 beta1) auf die Zeilenstruktur der Kräuter-A-Seiten gelegt.
'Familie' in D = die D-Typen auf denselben Häufigkeitsrängen wie die 8 chol-Formen im Kräuter-A-Text (Ranganalog).
Je Lauf S1-Verhältnis (Zeile, Hauptmaß) mit 300 Permutationen. 100 Läufe. Plan: Verhältnis >=1,5 in höchstens 5 % der Läufe.
Braucht KS_ALT (Ordner mit runs.pkl/slots.pkl/parse.py) und KS_ZL."""
import sys,os,json,random; sys.path.insert(0,os.path.dirname(__file__))
sys.path.insert(0,'../../03-channel-search-and-generators/scripts')
import numpy as np, cc, s1_haeufigkeit as s1
from collections import Counter
import basis
L=cc.load(); S=s1.struct(s1.pages_of(L)); pages=sorted(S)
allw=Counter(w for p in pages for ws,oks,_ in S[p] for w,o in zip(ws,oks) if o)
rk=[w for w,_ in allw.most_common()]; famranks=sorted(rk.index(w) for w in cc.FAM if w in allw)
N=sum(len(ws) for p in pages for ws,_,_ in S[p])
res=[]
for run in range(int(os.environ.get('NRUN',100))):
    D=basis.genD_words(N+50,cc.SEED+run)[:N]; k=0; SD={}
    for p in pages:
        SD[p]=[]
        for ws,oks,sp in S[p]:
            n=len(ws); SD[p].append((D[k:k+n],[True]*n,sp)); k+=n
    dc=Counter(D); drk=[w for w,_ in dc.most_common()]
    fam={drk[r] for r in famranks}
    s1.CLASSES={'familie':fam}
    out,_=s1.run(SD,nperm=300,seed=cc.SEED+run)
    z=out['familie']['zeile']; res.append(dict(lauf=run,beob=z['beob'],erw=z['erw'],verh=z['verh'],p=z['p'],fam=sorted(fam)))
    print(run,z,flush=True)
v=[r['verh'] or 0 for r in res]
summ=dict(laeufe=len(res),anteil_verh_ge_1_5=sum(x>=1.5 for x in v)/len(v),
  anteil_verh_ge_1_5_und_p_lt_0_005=sum(r['verh'] and r['verh']>=1.5 and r['p']<0.005 for r in res)/len(res),
  verh_median=float(np.median(v)),verh_q95=float(np.quantile(v,.95)),famraenge=famranks)
print(summ)
json.dump(dict(summary=summ,laeufe=res),open('../../10-chol-doubling-and-root-feature/data/s1d_negkontrolle.json','w'),indent=1)
