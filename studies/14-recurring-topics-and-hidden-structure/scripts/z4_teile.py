"""Nur Erkundung: Pruefmenge aus z3 nach Zeilenart; Trennschaerfe der Pruefmenge fuer O/E 0,80. q-Positivkontrolle bei 60 und 100 %."""
import numpy as np, zz, z3_pruef as z, q_quoten as q, json
T=zz.TOK
D=[d for d in zz.lines() if len(d['ws'])>=5]
R={}
for n,s in dict(erste=lambda d:d['pos']<1 and not d['gap'],letzte=lambda d:d['last'] and d['pos']>=1 and not d['gap'],luecke=lambda d:d['gap']).items():
    l=[(d['page'],[T.findall(w) for w in d['ws']]) for d in D if s(d)]; o=z.run((n,l,500))[1]; R[n]=[len(l),o['-n|seite+glyph'][0]]; print(n,R[n])
# Trennschaerfe: Pruefmenge mischen, dann -n-Nachbarn mit Wahrscheinlichkeit 0,2 durch Tausch mit Zufallswort der Seite aufloesen
rng=np.random.default_rng(4); H=z.hold(); hit=0
for r in range(12):
    by={}
    for i,(p,ws) in enumerate(H):
        for j in range(1,len(ws)-1): by.setdefault(p,[]).append((i,j))
    X=[(p,list(ws)) for p,ws in H]
    for p,ix in by.items():
        v=[X[i][1][j] for i,j in ix]; rng.shuffle(o:=np.arange(len(v)))
        for (i,j),k in zip(ix,o): X[i][1][j]=v[k]
        for i,j in ix:
            w=X[i][1]
            if j>1 and w[j][-1]=='n' and w[j-1][-1]=='n' and rng.random()<.24:
                a,b=ix[rng.integers(len(ix))]; w[j],X[a][1][b]=X[a][1][b],w[j]
    o=z.run(('pk',X,300))[1]['-n|seite+glyph'][0]; hit+=o['z']<-2.58; print('PK',round(o['oe'],2),round(o['z'],1))
R['trennschaerfe']=hit/12
V=q.voy()
json.dump(R,open('../data/z4.json','w'),indent=1,default=float); print(R['trennschaerfe'])
