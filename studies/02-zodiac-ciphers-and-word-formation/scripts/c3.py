"""Codebuch-Test: Anteil Tokens aus 'einheitseigenen' häufigen Wörtern (>=5x in Einheit, 0x sonst) vs. Zufallsgruppierung der Seiten.
Zusätzlich: Perioden-/Drehscheiben-Test je Einheit (Anfangszeichen ~ Wortindex mod p in der Zeile)."""
import sys,random,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(17)
P,E=load()
pw=defaultdict(list); plines=defaultdict(list)
for e in E:
    if e['loc'].startswith('P') or e['loc']=='Cc':
        pw[e['page']]+=e['words']; plines[e['page']].append(e['words'])
def excl(groups):
    """groups: dict unit->list of pages; returns dict unit->(share, n_exclusive_types)"""
    cnt={u:Counter(w for p in ps for w in pw[p]) for u,ps in groups.items()}
    tot=Counter()
    for c in cnt.values(): tot.update(c)
    out={}
    for u,c in cnt.items():
        ex=[w for w,n in c.items() if n>=5 and tot[w]==n]
        out[u]=(sum(c[w] for w in ex)/sum(c.values()),len(ex))
    return out
def test(key,label,restrict=None):
    pages=[p for p in P if pw[p] and P[p].get(key) and (restrict is None or P[p].get('I')==restrict)]
    G=defaultdict(list)
    for p in pages: G[P[p].get(key)].append(p)
    G={u:ps for u,ps in G.items() if sum(len(pw[p]) for p in ps)>=600}
    pages=[p for ps in G.values() for p in ps]
    obs=excl(G)
    sizes={u:len(ps) for u,ps in G.items()}
    nulls=defaultdict(list)
    for _ in range(300):
        sh=pages[:]; random.shuffle(sh); R={};i=0
        for u,n in sizes.items(): R[u]=sh[i:i+n]; i+=n
        for u,v in excl(R).items(): nulls[u].append(v[0])
    print(f'\n== {label}')
    for u in sorted(G):
        nl=nulls[u]; mu=sum(nl)/len(nl); p=sum(x>=obs[u][0] for x in nl)/len(nl)
        print(f'  {u:>3}: {len(G[u]):3} S., eigene häufige Wörter {obs[u][1]:3}, Tokenanteil {100*obs[u][0]:5.2f}%  | Zufallsgruppen {100*mu:5.2f}%  p={p:.3f}')
test('H','Schreiber, ganzes Buch')
test('H','Schreiber, nur Kräuterseiten',restrict='H')
test('Q','Lagen, ganzes Buch')
# Periodentest
def period(key):
    G=defaultdict(list)
    for p in P:
        if P[p].get(key): G[P[p][key]]+= plines[p]
    print(f'\n== Periodentest ({key}): Chi² Anfangszeichen ~ (Wortindex in Zeile mod p), Index>=1, Wert/Freiheitsgrad; Null=Wörter in Zeile mischen (ohne 1. Wort)')
    for u,lines in sorted(G.items()):
        if sum(map(len,lines))<1500: continue
        row=[]
        for per in (2,3,4,5,6,7,8):
            def chi(ls):
                t=defaultdict(Counter)
                for ws in ls:
                    for i,w in enumerate(ws[1:],1): t[i%per][w[0]]+=1
                cols=Counter(); [cols.update(c) for c in t.values()]; N=sum(cols.values())
                x=0
                for r,c in t.items():
                    n=sum(c.values())
                    for k,v in cols.items():
                        e=n*v/N
                        if e>0: x+=(c[k]-e)**2/e
                return x
            o=chi(lines); nl=[]
            for _ in range(100):
                sh=[]
                for ws in lines:
                    t=ws[1:]; random.shuffle(t); sh.append(ws[:1]+t)
                nl.append(chi(sh))
            pv=sum(x>=o for x in nl)/len(nl); row.append(f'p{per}:{pv:.2f}')
        print(f'  {u:>3}: '+' '.join(row))
period('H'); period('Q')
