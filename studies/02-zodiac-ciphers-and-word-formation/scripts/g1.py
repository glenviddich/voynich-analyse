"""Vokale weglassen (Latein) + Chiffrierung: Varianten ohne Vokale, Anfangsvokal behalten, + sortiert. 1:1-Ersetzung ändert Kennzahlen nicht."""
import sys,random; sys.path.insert(0,'.')
from sig import metrics,lev1,VOY,BEDA,N,anag_sort
from d3 import CATO
random.seed(73)
V=set('aeiouy')
def novow(ws): return [x for x in (''.join(c for c in w if c not in V) for w in ws) if x]
def keepfirst(ws): return [x for x in (w[0]+''.join(c for c in w[1:] if c not in V) for w in ws) if x]
def near(ws):
    ws=ws[:N]; return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
print(f'{"Text":34} {"h2/h1":>6} {"Länge":>6} {"TTR":>5} {"Dichte":>7} {"Nahkop":>7} {"lokal x":>7} {"PosB":>5} {"Kollis.":>8}')
rows=[('Voynich',VOY,None)]
for nm,src in (('Beda',BEDA),('Cato',CATO)):
    rows+=[(nm+' Klartext',src,src),(nm+' ohne Vokale',novow(src),src),(nm+' Anfangsvokal bleibt',keepfirst(src),src),(nm+' ohne Vokale + sortiert',anag_sort(novow(src)),src)]
for name,ws,src in rows:
    ws=ws[:N]; m=metrics(ws); ttr=len(set(ws[:10000]))/10000
    o=near(ws); sh=ws[:]; random.shuffle(sh); s=near(sh)
    col='' if src is None else f'{1-len(set(ws))/len(set(src[:N])):7.0%}'
    print(f'{name:34} {m["h2"]/m["h1"]:6.2f} {m["len"]:6.2f} {ttr:5.2f} {100*s:6.1f}% {100*o:6.1f}% {o/s:7.2f} {m["posb"]:5.2f} {col:>8}')
