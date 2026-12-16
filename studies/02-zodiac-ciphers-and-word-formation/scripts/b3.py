"""Kapitelübergreifend: Sagt der Text das Bildkapitel ($I) voraus – auch innerhalb derselben Hand/Sprache? + seitenübergreifende Phrasen."""
import sys,random,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(4)
P,E=load()
NAME={'Z':'Tierkreis','P':'Pharma','B':'Bio','A':'Astro','C':'Kosmo','H':'Kräuter','T':'Text','S':'Sterne'}
txt=defaultdict(list)
for e in E:
    if e['loc'].startswith('P') or e['loc']=='Cc': txt[e['page']]+=e['words']
pages=[p for p in P if len(txt[p])>=40]
def vec(ws):
    c=Counter()
    for w in ws:
        w='<'+w+'>'
        for i in range(len(w)-2): c[w[i:i+3]]+=1
    n=math.sqrt(sum(v*v for v in c.values())); return {k:v/n for k,v in c.items()}
V={p:vec(txt[p]) for p in pages}
def cos(a,b):
    if len(a)>len(b): a,b=b,a
    return sum(v*b.get(k,0) for k,v in a.items())
S={(a,b):cos(V[a],V[b]) for a in pages for b in pages if a<b}
def s(a,b): return S[(a,b)] if a<b else S[(b,a)]
print('Seiten mit >=40 Wörtern:',len(pages),Counter(P[p].get('I') for p in pages))
print('Hände:',Counter(P[p].get('H') for p in pages),'Sprache:',Counter(P[p].get('L') for p in pages))
# kNN (k=1) Kapitel-Vorhersage, nur Nachbarn gleicher Hand (falls vorhanden)
def knn(cond):
    hit=tot=0; base=0
    for p in pages:
        cands=[q for q in pages if q!=p and cond(p,q)]
        if not cands: continue
        q=max(cands,key=lambda q:s(p,q))
        hit+= P[q].get('I')==P[p].get('I'); tot+=1
        # Zufallsbasis: Anteil gleicher Kapitel unter Kandidaten
        base+=sum(P[c].get('I')==P[p].get('I') for c in cands)/len(cands)
    return hit,tot,base
for name,cond in [('alle',lambda p,q:True),('gleiche Hand',lambda p,q:P[p].get('H')==P[q].get('H')),('gleiche Hand+Sprache',lambda p,q:P[p].get('H')==P[q].get('H') and P[p].get('L')==P[q].get('L')),('andere Lage (Quire)',lambda p,q:P[p].get('Q')!=P[q].get('Q')),('gleiche Hand, andere Lage',lambda p,q:P[p].get('H')==P[q].get('H') and P[p].get('Q')!=P[q].get('Q'))]:
    h,t,b=knn(cond); print(f'1-NN Kapitel richtig [{name}]: {h}/{t} = {h/t:.2f}  (Zufall {b/t:.2f})')
# Welche Hände decken mehrere Kapitel ab?
hc=defaultdict(Counter)
for p in pages: hc[P[p].get('H')][NAME.get(P[p].get('I'),'?')]+=1
print('Hand×Kapitel:',{h:dict(c) for h,c in hc.items()})
# Kapitel-Ähnlichkeitsmatrix (Mittel der Seitenpaare), gleiche Hand vs andere
secs=sorted({P[p].get('I') for p in pages})
print('Mittlere Seitenähnlichkeit Kapitel×Kapitel:')
print('      '+' '.join(f'{NAME[x][:6]:>7}' for x in secs))
for a in secs:
    row=[]
    for b in secs:
        v=[s(p,q) for p in pages for q in pages if p!=q and P[p].get('I')==a and P[q].get('I')==b]
        row.append(sum(v)/len(v) if v else float('nan'))
    print(f'{NAME[a][:6]:>6}'+' '.join(f'{x:7.3f}' for x in row))
# Seiten, deren nächster Nachbar aus anderem Kapitel stammt (Ausreißer = 'vermischte' Seiten)
odd=[]
for p in pages:
    q=max((q for q in pages if q!=p),key=lambda q:s(p,q))
    if P[q].get('I')!=P[p].get('I'): odd.append((p,NAME[P[p].get('I')],q,NAME[P[q].get('I')],round(s(p,q),3),P[p].get('H'),P[q].get('H')))
print('Seiten mit nächstem Nachbarn aus anderem Kapitel:',len(odd))
for o in odd: print('  ',o)

# Sauberer Test: gleiche Hand, andere Lage – ähnelt eine Seite eher Seiten gleichen Kapitels oder anderen Kapitels?
print('\n--- Hand-kontrolliert, nur fremde Lagen ---')
diffs=[];rows=[]
for p in pages:
    h=P[p].get('H')
    same=[s(p,q) for q in pages if q!=p and P[q].get('H')==h and P[q].get('Q')!=P[p].get('Q') and P[q].get('I')==P[p].get('I')]
    oth=[s(p,q) for q in pages if q!=p and P[q].get('H')==h and P[q].get('Q')!=P[p].get('Q') and P[q].get('I')!=P[p].get('I')]
    if same and oth:
        d=sum(same)/len(same)-sum(oth)/len(oth); diffs.append(d); rows.append((h,NAME[P[p].get('I')],d))
pos=sum(d>0 for d in diffs)
print(f'Seiten testbar: {len(diffs)}, gleiche Kapitel ähnlicher bei {pos} ({pos/len(diffs):.0%}), mittl. Differenz {sum(diffs)/len(diffs):+.4f}')
# Vorzeichen-Permutation
null=[]
for _ in range(5000):
    null.append(sum(d*random.choice((1,-1)) for d in diffs)/len(diffs))
obs=sum(diffs)/len(diffs); print('p (Vorzeichenperm.) =',sum(abs(x)>=abs(obs) for x in null)/len(null))
g=defaultdict(list)
for h,sec,d in rows: g[(h,sec)].append(d)
for k,v in sorted(g.items()): print('  Hand',k[0],k[1],'n=',len(v),'mittl. Diff %+.3f'%(sum(v)/len(v)),'positiv',sum(x>0 for x in v))
# Vergleich: gleiche Lage, gleiches Kapitel vs. fremde Lage gleiches Kapitel (Lage-Effekt), gleiche Hand
d2=[]
for p in pages:
    h=P[p].get('H')
    a=[s(p,q) for q in pages if q!=p and P[q].get('H')==h and P[q].get('I')==P[p].get('I') and P[q].get('Q')==P[p].get('Q')]
    b=[s(p,q) for q in pages if q!=p and P[q].get('H')==h and P[q].get('I')==P[p].get('I') and P[q].get('Q')!=P[p].get('Q')]
    if a and b: d2.append(sum(a)/len(a)-sum(b)/len(b))
print(f'Lage-Effekt (gleiche Hand+Kapitel): gleiche Lage ähnlicher bei {sum(x>0 for x in d2)}/{len(d2)}, mittl. Diff {sum(d2)/len(d2):+.4f}')
