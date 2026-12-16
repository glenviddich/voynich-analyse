"""Stabilität: Wortweise Bootstrap der Bifolientexte → wie oft bleiben Nachbarschaften im optimalen Pfad / nächste Nachbarn gleich?"""
import sys,random,math,pickle; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from parse import load
random.seed(61)
P,E=load(); order={p:i for i,p in enumerate(P)}
B,V0,meta,bp=pickle.load(open('bif.pkl','rb'))
bif=defaultdict(list)
for e in E:
    if e['loc'].startswith('P') or e['loc']=='Cc':
        m=P[e['page']]; bif[(m.get('Q'),m.get('B'))]+=e['words']
def vec(ws):
    c=Counter()
    for w in ws:
        w='<'+w+'>'
        for i in range(len(w)-2): c[w[i:i+3]]+=1
    n=math.sqrt(sum(v*v for v in c.values())); return {k:v/n for k,v in c.items()}
name=lambda k:f"{k[0]}{k[1]}"
H1=[k for k in B if meta[k][0]=='1']
adjc=Counter(); nnc=defaultdict(Counter); R=30
for r in range(R):
    V={k:vec(random.choices(bif[k],k=len(bif[k]))) for k in H1}
    def s(a,b):
        x,y=V[a],V[b]
        if len(x)>len(y): x,y=y,x
        return sum(v*y.get(q,0) for q,v in x.items())
    D={(a,b):1-s(a,b) for a in H1 for b in H1}
    for k in H1: nnc[k][name(max((b for b in H1 if b!=k),key=lambda b:s(k,b)))]+=1
    def cost(q): return sum(D[(q[i],q[i+1])] for i in range(len(q)-1))
    q=H1[:];random.shuffle(q);bc=cost(q);imp=True
    while imp:
        imp=False
        for i in range(1,len(q)-1):
            for j in range(i+1,len(q)):
                t=q[:i]+q[i:j+1][::-1]+q[j+1:];c=cost(t)
                if c<bc-1e-12:q,bc,imp=t,c,True
    for a,b in zip(q,q[1:]): adjc[tuple(sorted((name(a),name(b))))]+=1
print('Stabile Nachbarschaften im optimalen Pfad (Hand 1, >=60% von 30 Bootstraps):')
for (a,b),c in adjc.most_common():
    if c>=18: print(f'  {a}–{b}: {c}/30', '(heute benachbart)' if a[0]==b[0] and abs(int(a[1:])-int(b[1:]))<=1 else '(heute getrennt)')
print('Nächster Nachbar je Bifolie (Häufigkeit):')
for k in sorted(H1,key=lambda k:min(order[p] for p in bp[k])):
    t=nnc[k].most_common(1)[0]; print(f'  {name(k)}→{t[0]} {t[1]}/30', '  *fremde Lage*' if t[0][0]!=k[0] else '')
