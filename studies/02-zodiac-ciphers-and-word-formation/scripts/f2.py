"""Ist Voynich 'sortiert'? Beste lineare Zeichenordnung (Präzedenz-Mehrheit + lokale Verbesserung) und Anteil Wörter, die ihr exakt folgen.
Sortierter Text: 100 %. Zusätzlich Kontrolle: Latein, Rasm+sortiert. Wiederholte Zeichen (ee, ii) erlaubt (nicht-fallend)."""
import sys,random; sys.path.insert(0,'.')
from sig import VOY,BEDA,anag_sort
from f1 import rasm
from collections import Counter
random.seed(71)
def best_order(ws):
    al=sorted({c for w in ws for c in w}); pre=Counter()
    for w in ws:
        for i in range(len(w)):
            for j in range(i+1,len(w)):
                if w[i]!=w[j]: pre[(w[i],w[j])]+=1
    score=lambda o:sum(pre[(o[i],o[j])] for i in range(len(o)) for j in range(i+1,len(o)))
    o=sorted(al,key=lambda a:-sum(pre[(a,b)]-pre[(b,a)] for b in al)); s=score(o); imp=True
    while imp:
        imp=False
        for i in range(len(o)):
            for j in range(len(o)):
                if i==j: continue
                t=o[:]; c=t.pop(i); t.insert(j,c); v=score(t)
                if v>s: o,s,imp=t,v,True
    tot=sum(pre.values()); return o,s/tot
def frac_sorted(ws,o):
    r={c:i for i,c in enumerate(o)}
    return sum(all(r[a]<=r[b] for a,b in zip(w,w[1:])) for w in ws)/len(ws)
for name,ws in (('Voynich',VOY[:20000]),('Latein Beda',BEDA[:20000]),('Arab. Rasm + sortiert',anag_sort(rasm)[:20000])):
    o,pf=best_order(ws); fs=frac_sorted(ws,o)
    print(f'{name:24} Paar-Reihenfolge eingehalten {100*pf:5.1f}%  Wörter komplett geordnet {100*fs:5.1f}%  Ordnung: {"".join(o)[:40]}')
