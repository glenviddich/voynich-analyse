"""Diagnose zum Zielkonflikt: Welche Wörter werden nah kopiert? Häufigkeitsrang (im eigenen Text) von Wort und Quelle bei Nah-Kopien
(Token-Editdistanz <= 1 in den letzten 10 Wörtern) in Voynich vs. D vs. bester D2-Kompromiss (Abstand 7,9)."""
import json
import numpy as np
from collections import Counter
from basis import *; from kanaele import edit1
V=voynich(); nW=sum(len(l) for p in V for l in p['lines'])
def diag(pages):
    allw=[w for p in pages for l in p['lines'] for w in l]; c=Counter(allw); rk={w:i for i,(w,_) in enumerate(c.most_common())}
    src=[];nn=0;top=0
    for p in pages:
        ws=[w for l in p['lines'] for w in l]; ts=[toks(w) for w in ws]
        for i in range(len(ws)):
            for d in range(1,11):
                if i-d<0: break
                if edit1(ts[i-d],ts[i]) is not None:
                    src.append(rk[ws[i]]); break
    src=np.array(src)
    return dict(anteil=len(src)/len(allw),median_rang=float(np.median(src)),anteil_top50=float((src<50).mean()),anteil_selten=float((np.array([c[allw[0]]])>0).mean()) if False else float((src>=500).mean()))
g=GenD2(4242,q_hi=0.8,q_lo=0.8,s=0.05,mut=0.9,K=20,e=0.9,m2=0.0,lam=0.05); d2=[g.step() for _ in range(nW)]
out={'Voynich':diag(V),'D':diag(fill(genD_words(nW,10000),V)),'D2_Kompromiss':diag(fill(d2,V))}
for k,v in out.items(): print(k,v)
json.dump(out,open('t5_kopie_haeufigkeit.json','w'),indent=1)
