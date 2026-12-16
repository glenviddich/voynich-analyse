"""Bifolien bilden ($Q,$B), Textprofil, Validierung: Sind Nachbar-Bifolien (B±1) in einer Lage ähnlicher als entferntere?"""
import sys,random,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(53)
P,E=load()
order={p:i for i,p in enumerate(P)}
bif=defaultdict(list); bp=defaultdict(list)
for e in E:
    if e['loc'].startswith('P') or e['loc']=='Cc':
        m=P[e['page']]; k=(m.get('Q'),m.get('B'))
        bif[k]+=e['words']
for p,m in P.items(): bp[(m.get('Q'),m.get('B'))].append(p)
def vec(ws):
    c=Counter()
    for w in ws:
        w='<'+w+'>'
        for i in range(len(w)-2): c[w[i:i+3]]+=1
    n=math.sqrt(sum(v*v for v in c.values())); return {k:v/n for k,v in c.items()}
B=[k for k in bif if len(bif[k])>=150]
V={k:vec(bif[k]) for k in B}
def sim(a,b):
    x,y=V[a],V[b]
    if len(x)>len(y): x,y=y,x
    return sum(v*y.get(k,0) for k,v in x.items())
meta={k:Counter((P[p].get('H'),P[p].get('L'),P[p].get('I')) for p in bp[k]).most_common(1)[0][0] for k in B}
print('Bifolien mit >=150 Wörtern:',len(B))
adj=[];far=[];samehand_adj=[];samehand_far=[]
for a in B:
    for b in B:
        if a<b and a[0]==b[0]:
            d=abs(int(a[1])-int(b[1]))
            same=meta[a][0]==meta[b][0]
            (adj if d==1 else far).append(sim(a,b))
            if same: (samehand_adj if d==1 else samehand_far).append(sim(a,b))
m=lambda v:sum(v)/len(v)
print(f'Gleiche Lage: Nachbar-Bifolien {m(adj):.3f} (n={len(adj)}) vs entfernt {m(far):.3f} (n={len(far)})')
print(f'… nur gleiche Hand: Nachbar {m(samehand_adj):.3f} (n={len(samehand_adj)}) vs entfernt {m(samehand_far):.3f} (n={len(samehand_far)})')
import pickle; pickle.dump((B,V,meta,dict(bp)),open('bif.pkl','wb'))
