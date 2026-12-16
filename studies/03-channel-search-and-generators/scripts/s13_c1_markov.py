"""Nachträgliche Gegenprobe (nicht im Plan) zum formalen C1-Treffer (Spanisch): Kommt die Wörterbuchdeckung schon aus dem Wechsel
benachbarter Zeilenanfänge? Null = 20 Markov-1-Ersatzfolgen (Übergänge aus C1, gleiche Seitenlängen, Startsymbol wie Original),
gleich gelöst und aufgeteilt. Dazu Klartextproben je Seite für Spanisch (Plan: ausgeben, nicht interpretieren)."""
import json,random
import numpy as np
from multiprocessing import Pool
from basis import *; from kanaele import extract; from messung import encode
from loeser import Problem,solve; import korpus
from s12_c1_haelften_m4 import HALF,V,C1
codes0,n0,keep=encode(C1)
T=np.ones((n0,n0))*1e-3
for c in codes0:
    for a,b in zip(c[:-1],c[1:]): T[a,b]+=1
T/=T.sum(1,keepdims=True)
def surrogate(seed):
    r=np.random.default_rng(seed); out=[]
    for c in codes0:
        if len(c)==0: out.append(c); continue
        s=[int(c[0])]
        for _ in range(len(c)-1): s.append(int(r.choice(n0,p=T[s[-1]])))
        out.append(np.array(s))
    return out
def job(a):
    lang,src=a; ng=korpus.NGram(lang)
    codes=codes0 if src=='V' else surrogate(src)
    ll,m=solve(Problem(codes,n0),ng,restarts=4,seed=3)
    cov={h:korpus.coverage(''.join(''.join(ng.alpha[m[x]] for x in c) for c,p in zip(codes,V) if f(p)),ng.words) for h,f in HALF.items()}
    probe=None
    if src=='V': probe={p['page']:''.join(ng.alpha[m[x]] for x in c) for c,p in zip(codes,V)}
    return lang,str(src),cov,probe,[keep[i] if i<len(keep) else 'Rest' for i in range(n0)],[ng.alpha[i] for i in m]
if __name__=='__main__':
    jobs=[(l,s) for l in ('Spanish','Czech') for s in ['V']+list(range(20))]
    res={};probes={}
    with Pool(4) as p:
        for l,s,cov,pr,cls,key in p.imap_unordered(job,jobs):
            res.setdefault(l,{})[s]=cov
            if pr: probes[l]=dict(schluessel=dict(zip(cls,key)),seiten=pr)
    out={}
    for l,d in res.items():
        nm={h:max(d[s][h] for s in d if s!='V') for h in HALF}; mean={h:float(np.mean([d[s][h] for s in d if s!='V'])) for h in HALF}
        out[l]=dict(V=d['V'],markov_max=nm,markov_mittel=mean)
        print(l,out[l],flush=True)
    json.dump(dict(res=out,proben=probes),open('s13_c1_markov.json','w'),indent=1,ensure_ascii=False)
    print(probes['Spanish']['schluessel']); print(list(probes['Spanish']['seiten'].items())[:6])
