"""Gegenproben zum C1-Befund (Zeilen-Erst-Token wechseln zwischen zwei Gruppen):
 (a) gleicher N2-Test auf 5 Modell-D-Texten (prüft, ob der Test selbst verzerrt ist)
 (b) C1 nur auf Zeilen, deren Vorzeile nicht Absatzende ist, bereits in s6; hier: Abhängigkeit vom Zeilenende der Vorzeile:
     MI(C2[t-1],C1[t]) und MI(C1[t-1],C1[t]) je minus Mischung; S2 von C1 nach Herausrechnen von C2[t-1] (Permutation innerhalb gleicher C2[t-1]-Klasse)
 (c) Zeilen-Erstwort: ganzes Wort gleich / Editdistanz 1 zur Vorzeile, gegen Permutation."""
import json
import numpy as np
from collections import Counter
from basis import *; from kanaele import *; from messung import *; import messung
from s6_haelften_n2 import n2test
V=voynich(); nW=sum(len(l) for p in V for l in p['lines']); rng=np.random.default_rng(21); out={}
for i in range(5):
    D=fill(genD_words(nW,10000+i),V); out[f'D{i}']=n2test(extract(D,wordch=[])['C1'],rng,300); print('D',i,out[f'D{i}'],flush=True)
# (b) Zeilenende Vorzeile -> Zeilenanfang
pairsLF=[];pairsFF=[];grp=[]
for p in V:
    L=p['lines']
    for a,b in zip(L,L[1:]):
        pairsLF.append((wordfeat(a[-1])[2]['A2'],wordfeat(b[0])[2]['A1'])); pairsFF.append((wordfeat(a[0])[2]['A1'],wordfeat(b[0])[2]['A1']))
def mi(pr):
    j=Counter(pr);A=Counter(x for x,_ in pr);B=Counter(y for _,y in pr);n=len(pr)
    return sum(c/n*np.log2(c*n/(A[x]*B[y])) for (x,y),c in j.items())
def excess(pr,n=200):
    xs=[a for a,_ in pr]; ys=[b for _,b in pr]; sh=[]
    for _ in range(n): yy=ys[:]; rng.shuffle(yy); sh.append(mi(list(zip(xs,yy))))
    return mi(pr)-np.mean(sh), float((1+(np.array(sh)>=mi(pr)).sum())/(n+1))
out['MI_Ende_Vorzeile_zu_Anfang']=excess(pairsLF); out['MI_Anfang_Vorzeile_zu_Anfang']=excess(pairsFF)
print(out['MI_Ende_Vorzeile_zu_Anfang'],out['MI_Anfang_Vorzeile_zu_Anfang'])
# (c) ganze Erstwörter
fw=[[l[0] for l in p['lines']] for p in V]
def same_rate(seqs): return sum(a==b for s in seqs for a,b in zip(s,s[1:]))
obs=same_rate(fw); sims=[]
for _ in range(300):
    ss=[]; 
    for s in fw: s=s[:]; rng.shuffle(s); ss.append(s)
    sims.append(same_rate(ss))
out['Erstwort_gleich_Vorzeile']=dict(obs=obs,erw=float(np.mean(sims)),p_kleiner=float((1+(np.array(sims)<=obs).sum())/301))
print(out['Erstwort_gleich_Vorzeile'])
json.dump(out,open('s7_c1_gegenprobe.json','w'),indent=1)
