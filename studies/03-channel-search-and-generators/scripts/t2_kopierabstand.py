"""Diagnose: Aus welchem Abstand kommen Nah-Kopien (Editdistanz 0/1 in Token) in Voynich vs. D? Und wie oft bleibt dabei
erstes Token / letztes Token / Tokenzahl gleich? Je Seite, nächste passende Quelle unter den letzten 10 Wörtern."""
import json
from collections import Counter
from basis import *; from kanaele import edit1
V=voynich(); nW=sum(len(l) for p in V for l in p['lines'])
def diag(pages):
    lag=Counter(); keep=Counter(); n=0
    for p in pages:
        ws=[toks(w) for l in p['lines'] for w in l]
        for i,t in enumerate(ws):
            n+=1
            for d in range(1,11):
                if i-d<0: break
                e=edit1(ws[i-d],t)
                if e is not None:
                    lag[d]+=1; s=ws[i-d]
                    keep['A1']+=s[0]==t[0]; keep['A2']+=s[-1]==t[-1]; keep['A9']+=len(s)==len(t); keep['n']+=1; break
    tot=sum(lag.values())
    return dict(anteil_kopie=tot/n,lag={d:round(lag[d]/tot,3) for d in range(1,11)},erhalt={k:round(keep[k]/keep['n'],3) for k in ('A1','A2','A9')})
out={'Voynich':diag(V),'D':diag(fill(genD_words(nW,10000),V))}
for k,v in out.items(): print(k,v)
json.dump(out,open('t2_kopierabstand.json','w'),indent=1)
