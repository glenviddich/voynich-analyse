"""Schritt 0a: Daten + Modell D nachrechnen. Abstand muss 7–9 sein (k3.out: 7,8), sonst Abbruch."""
import random,time,json
from basis import *
from altstats import allstats,dist
V=voynich()
nW=sum(len(l) for p in V for l in p['lines'])
print('Seiten',len(V),'Zeilen',sum(len(p['lines']) for p in V),'Wörter',nW,'Absatzanfänge',sum(sum(p['par']) for p in V))
print('Hände',Counter(p['H'] for p in V),'Currier',Counter(p['L'] for p in V))
# Vergleichstext wie k2/k3: nur Loci P (VLINES), Saat 131 wie k3
from parse import load
P,E=load(ZL)
VW=[w for e in E if e['loc'].startswith('P') for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
random.seed(131); v=allstats(VW)
print('VOYNICH',' '.join(f'{k}={x:.3f}' for k,x in v.items()))
res=[]
for s in range(3):
    t=time.time(); ws=genD_words(22000,1000+s); dt=time.time()-t
    st=allstats(ws); d=dist(st,v); res.append(sum(d.values()))
    print(f'D Saat {s}: Abstand {sum(d.values()):.1f}  ({dt:.1f}s)  ',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
print('Mittel',sum(res)/len(res)); json.dump(dict(dist=res),open('s0_check.json','w'))
