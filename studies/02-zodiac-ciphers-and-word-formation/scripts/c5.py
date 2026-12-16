"""Drehscheibe mit fortlaufendem Schlüssel: Transinformation des Anfangsglyphs zwischen Wort j und j+lag im Absatzstrom.
Periodischer Schlüssel → lokaler Gipfel bei lag=p. Kopiermodell → monoton fallende Kurve. Null für Gipfel: Absatz-Bootstrap."""
import sys,random,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(23)
P,E=load()
def cls(w): return w[:2] if w[:2] in('ch','sh','qo','ok','ot') else w[0]
def mi(paras,lag):
    j=Counter();a=Counter();b=Counter();n=0
    for ws in paras:
        for i in range(len(ws)-lag):
            x,y=cls(ws[i]),cls(ws[i+lag]); j[(x,y)]+=1;a[x]+=1;b[y]+=1;n+=1
    m=0
    for (x,y),c in j.items(): m+=c/n*math.log(c*n/(a[x]*b[y]))
    # Bias-Korrektur Miller-Madow grob
    return m-(len(j)-len(a)-len(b)+1)/(2*n)
for key in ('H','Q'):
    G=defaultdict(lambda:defaultdict(list))
    for e in E:
        if e['loc'].startswith('P') and P[e['page']].get(key):
            G[P[e['page']][key]][(e['page'],e['loc'])]+=e['words']   # Absatz≈Locus-Block je Seite
    print(f'== {key}: MI (milli-nat) je Abstand 1..10; * = lokaler Gipfel signifikant (Bootstrap 95%)')
    for u,d in sorted(G.items()):
        paras=list(d.values())
        if sum(map(len,paras))<1500: continue
        curve=[mi(paras,l) for l in range(1,11)]
        peaks=[]
        for l in range(2,10):
            bs=[]
            for _ in range(100):
                s=[random.choice(paras) for _ in paras]
                bs.append(mi(s,l)-(mi(s,l-1)+mi(s,l+1))/2)
            bs.sort()
            if bs[5]>0: peaks.append(l)
        print(f'  {u:>3}: '+' '.join(f'{1000*c:5.1f}' for c in curve)+f'  Gipfel: {peaks or "keine"}')
