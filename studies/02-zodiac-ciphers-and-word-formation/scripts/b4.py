"""Wort-3-Gramme, die in mehreren Kapiteln vorkommen (Phrasen-Parallelen), vs. Erwartung über Kapitel-Permutation der Seiten."""
import sys,random; sys.path.insert(0,'.')
from parse import load
from collections import defaultdict,Counter
random.seed(9)
P,E=load()
NAME={'Z':'Tierkreis','P':'Pharma','B':'Bio','A':'Astro','C':'Kosmo','H':'Kräuter','T':'Text','S':'Sterne'}
loc=defaultdict(set)
for e in E:
    ws=e['words']
    for i in range(len(ws)-2):
        g=tuple(ws[i:i+3])
        loc[g].add(e['page'])
multi=[(g,ps) for g,ps in loc.items() if len(ps)>=2]
def secs(ps,lab): return {lab[p] for p in ps}
lab={p:P[p].get('I') for p in P}
cross=[(g,ps) for g,ps in multi if len(secs(ps,lab))>=2]
print('3-Gramme auf >=2 Seiten:',len(multi),'davon kapitelübergreifend:',len(cross))
# Null: Kapitel-Etiketten als ganze Lagen-Blöcke? einfach: Seiten-Etiketten permutieren
pl=list(P); null=[]
for _ in range(500):
    v=[lab[p] for p in pl]; random.shuffle(v); l2=dict(zip(pl,v))
    null.append(sum(len(secs(ps,l2))>=2 for g,ps in multi))
print('Erwartet bei zufälliger Kapitelzuordnung: %.0f'%(sum(null)/len(null)))
cc=Counter()
for g,ps in cross:
    s=sorted(NAME[x] for x in secs(ps,lab))
    for i in range(len(s)):
        for j in range(i+1,len(s)): cc[(s[i],s[j])]+=1
print('Kapitelpaare:',cc.most_common(12))
print('Beispiele (seltene Wörter, nicht nur daiin/chedy):')
wc=Counter(w for e in E for w in e['words'])
ex=sorted(cross,key=lambda x:sum(wc[w] for w in x[0]))[:15]
for g,ps in ex: print('  ','.'.join(g),sorted(ps),[NAME[lab[p]] for p in sorted(ps)])
