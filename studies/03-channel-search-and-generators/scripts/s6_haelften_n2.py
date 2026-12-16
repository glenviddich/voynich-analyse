"""Schritt 3 für N2-Kanäle (C1–C4, C8): Replikation in Hälften (Currier A / B, Hand 1 / Rest), je 1000 seiteninterne Permutationen.
Zusätzlich Diagnose C1: Sukhotin-Gruppen und Anteil gemischter Paare; Kontrolle ohne Absatz-Erstzeilen."""
import json
import numpy as np
from basis import *; from kanaele import *; from messung import *; import messung
V=voynich()
HALF={'A':lambda p:p['L']=='A','B':lambda p:p['L']=='B','H1':lambda p:p['H']=='1','Rest':lambda p:p['H']!='1'}
def n2test(seqs,rng,nperm=1000):
    codes,n,keep=encode(seqs); x,pid=messung._flat(codes); r=m1(codes,n,100,1); s2=m2(codes,n)
    a1=[];a2=[]
    for _ in range(nperm):
        xs=shuffle_within(x,pid,rng); cs=np.split(xs,np.cumsum([len(c) for c in codes])[:-1])
        a1.append((lagmi(xs,pid,n)-r['base'])[1:6].sum()); a2.append(m2(cs,n)['S2'])
    return dict(S1=r['S1'],S2=s2['S2'],p1=float((1+(np.array(a1)>=r['S1']).sum())/(nperm+1)),p2=float((1+(np.array(a2)>=s2['S2']).sum())/(nperm+1)),
                vow=[keep[i] if i<len(keep) else 'Rest' for i in s2['vow']],len=len(x))
rng=np.random.default_rng(11); out={}
for k in ('C1','C8'):
    for h,f in HALF.items():
        out[f'{k}/{h}']=n2test(extract([p for p in V if f(p)])[k],rng); print(k,h,out[f'{k}/{h}'],flush=True)
# Diagnose C1: ohne Absatz-Erstzeilen (Galgen-Anfänge) und ohne Seiten-Erstzeile
def c1_ohne_par(pages):
    return [[ts for ts,par in zip([wordfeat(l[0])[2]['A1'] for l in p['lines']],p['par']) if not par] for p in pages]
out['C1/ohne_Absatzanfang']=n2test(c1_ohne_par(V),rng); print('C1 ohne Absatzanfang',out['C1/ohne_Absatzanfang'])
out['C1/alle']=n2test(extract(V)['C1'],rng); print('C1 alle',out['C1/alle'])
json.dump(out,open('s6_haelften_n2.json','w'),indent=1)
