"""C1-Ursache, Teil c: O/E-Matrix mit Strata Seite+Position, Paritätsbindung, Lauflängen."""
import numpy as np,collections,json
from c1a import L,pages,pairs,MID,G1,rng,test
top=['d','o','y','q','s','t','sh','ch','l','k','p']
P=pairs(MID); ft=np.array([d['ft'] for d in L],dtype=object)
groups=collections.defaultdict(list)
for i,d in enumerate(L): groups[(d['page'],d['pc'])].append(i)
obs=collections.Counter((ft[a],ft[b]) for a,b in P); acc=collections.Counter(); N=500
for _ in range(N):
    f2=ft.copy()
    for idx in groups.values():
        v=f2[idx]; rng.shuffle(v); f2[idx]=v
    acc.update((f2[a],f2[b]) for a,b in P)
oe=lambda r,c:obs[(r,c)]/max(acc[(r,c)]/N,1e-9)
print('O/E (Strata Seite+Position), Zeile=Vorzeile');print('    '+''.join(f'{c:>6}' for c in top))
for r in top: print(f'{r:>3} '+''.join(f'{oe(r,c):6.2f}' for c in top), ' n=',sum(obs[(r,c)] for c in top))
out={'OE':{f'{r}>{c}':[obs[(r,c)],round(acc[(r,c)]/N,1)] for r in top for c in top}}
# Parität: Anteil V je Absatzposition 1..8 (nur nicht-letzte Zeilen)
par=collections.defaultdict(lambda:[0,0])
for d in L:
    if 1<=d['pos']<=10 and not d['last']: par[d['pos']][0]+=d['ft'] in G1; par[d['pos']][1]+=1
out['V_Anteil_je_Pos']={k:[v[0],v[1],round(v[0]/v[1],3)] for k,v in sorted(par.items())}
print(out['V_Anteil_je_Pos'])
# Phasenbindung: gerade vs ungerade Position unter Permutation innerhalb Absatz (pos>=1, nicht letzte)
para=collections.defaultdict(list); pid=0
for i,d in enumerate(L):
    if d['pos']==0: pid+=1
    if d['pos']>=1 and not d['last']: para[pid].append(i)
def phase(lab):
    ev=[lab[i] for idx in para.values() for i in idx if L[i]['pos']%2==0]; od=[lab[i] for idx in para.values() for i in idx if L[i]['pos']%2==1]
    return np.mean(ev)-np.mean(od)
lab=np.array([d['ft'] in G1 for d in L],float); o=phase(lab); s=[]
for _ in range(1000):
    l2=lab.copy()
    for idx in para.values(): v=l2[idx]; rng.shuffle(v); l2[idx]=v
    s.append(phase(l2))
s=np.array(s); out['Phase_gerade_minus_ungerade']=dict(obs=round(o,4),sd=round(float(s.std()),4),p2=float((1+(np.abs(s)>=abs(o)).sum())/1001))
print(out['Phase_gerade_minus_ungerade'])
# Lauflängen gleicher Gruppe innerhalb Absatz (pos>=1, nicht letzte)
runs=collections.Counter()
for idx in para.values():
    seq=[L[i]['ft'] in G1 for i in idx]
    if not seq: continue
    r=1
    for a,b in zip(seq,seq[1:]):
        if a==b: r+=1
        else: runs[r]+=1; r=1
    runs[r]+=1
out['Lauflaengen']=dict(sorted(runs.items())); print(out['Lauflaengen'])
json.dump(out,open('c1c.json','w'),indent=1)
