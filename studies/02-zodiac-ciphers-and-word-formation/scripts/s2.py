"""Wörter in 'Durchläufe' durch die Slotfolge zerlegen (maximale streng steigende Läufe) = Kandidat für Silbe/Baustein.
Statistik: Läufe pro Wort, Inventar der Lauftypen, Häufigkeiten, Abdeckung durch Top-N."""
import sys,re,pickle; sys.path.insert(0,'.')
from parse import load
from collections import Counter
P,E=load()
o,slots,rank,G=pickle.load(open('slots.pkl','rb'))
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
W=[w for e in E if e['loc'].startswith('P') or e['loc']=='Cc' for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
def runs(w):
    ts=TOK.findall(w)
    if not all(t in rank for t in ts): return None
    out=[[ts[0]]]
    for a,b in zip(ts,ts[1:]):
        if rank[b]>rank[a]: out[-1].append(b)
        else: out.append([b])
    return [''.join(r) for r in out]
R=[runs(w) for w in W]; R=[r for r in R if r]
print('Läufe pro Wort:',sorted(Counter(len(r) for r in R).items()))
inv=Counter(x for r in R for x in r)
tot=sum(inv.values())
print('Lauftypen (Inventar):',len(inv),' Tokens:',tot)
cum=0
for n in (10,20,37,50,100,200,500):
    print(f'  Top {n:3}: {100*sum(c for _,c in inv.most_common(n))/tot:5.1f}% der Läufe')
print('Top 40:',' '.join(f'{x}({c})' for x,c in inv.most_common(40)))
# Position der Läufe: erster/mittlerer/letzter
pos=Counter()
for r in R:
    if len(r)==1: pos[('solo',r[0])]+=1
    else:
        pos[('anf',r[0])]+=1; pos[('end',r[-1])]+=1
        for x in r[1:-1]: pos[('mit',x)]+=1
for p in ('anf','end','solo'):
    c=Counter({k[1]:v for k,v in pos.items() if k[0]==p}); print(p,c.most_common(12))
pickle.dump(R,open('runs.pkl','wb'))
