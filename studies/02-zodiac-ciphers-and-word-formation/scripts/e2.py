"""Seriation je Hand: Trägt die heutige Reihenfolge der Bifolien Information (Kosten < Zufall)? Beste Reihenfolge + Umbindungs-Kandidaten."""
import sys,random,pickle; sys.path.insert(0,'.')
from collections import defaultdict
random.seed(59)
B,V,meta,bp=pickle.load(open('bif.pkl','rb'))
from parse import load
P,_=load(); order={p:i for i,p in enumerate(P)}
def sim(a,b):
    x,y=V[a],V[b]
    if len(x)>len(y): x,y=y,x
    return sum(v*y.get(k,0) for k,v in x.items())
D={(a,b):1-sim(a,b) for a in B for b in B}
def cost(seq): return sum(D[(seq[i],seq[i+1])] for i in range(len(seq)-1))
def two_opt(seq):
    best=seq[:];bc=cost(best);imp=True
    while imp:
        imp=False
        for i in range(1,len(best)-1):
            for j in range(i+1,len(best)):
                s=best[:i]+best[i:j+1][::-1]+best[j+1:]
                c=cost(s)
                if c<bc-1e-12: best,bc,imp=s,c,True
    return best,bc
pos=lambda k:min(order[p] for p in bp[k])
name=lambda k:f"{k[0]}{k[1]}[{min(bp[k],key=order.get)}]"
byhand=defaultdict(list)
for k in B: byhand[meta[k][0]].append(k)
for h,ks in sorted(byhand.items()):
    if len(ks)<6: continue
    cur=sorted(ks,key=pos); c0=cost(cur)
    rnd=[]
    for _ in range(2000): s=ks[:]; random.shuffle(s); rnd.append(cost(s))
    p=sum(x<=c0 for x in rnd)/len(rnd)
    best=None
    for _ in range(20):
        s=ks[:];random.shuffle(s); b,bc=two_opt(s)
        if best is None or bc<best[1]: best=(b,bc)
    print(f'\nHand {h}: {len(ks)} Bifolien. Kosten heutige Reihenfolge {c0:.3f}, Zufall Mittel {sum(rnd)/len(rnd):.3f}, p={p:.4f}, Optimum {best[1]:.3f}')
    print('  heute :',' '.join(name(k) for k in cur))
    print('  optimal:',' '.join(name(k) for k in best[0]))
# Umbindungs-Kandidaten: nächster Nachbar gleicher Hand in anderer Lage, und eigene Lage im Mittel deutlich ferner
print('\nUmbindungs-Kandidaten (gleiche Hand):')
for k in B:
    same=[b for b in B if b!=k and meta[b][0]==meta[k][0]]
    if not same: continue
    nn=max(same,key=lambda b:sim(k,b))
    own=[sim(k,b) for b in same if b[0]==k[0]]
    oth=[sim(k,b) for b in same if b[0]!=k[0]]
    if nn[0]!=k[0] and own and oth and sum(own)/len(own) < sum(oth)/len(oth):
        print(f'  {name(k)} ({meta[k][2]},{meta[k][1]}) → nächster {name(nn)} ({meta[nn][2]}) sim {sim(k,nn):.3f}; eigene Lage Ø {sum(own)/len(own):.3f} < fremde Ø {sum(oth)/len(oth):.3f}')
