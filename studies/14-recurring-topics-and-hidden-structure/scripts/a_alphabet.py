"""Test A: alphabetische Ordnung der Absatz-/Seiten-Erstwoerter. Env KS_ZL."""
import json,random
import numpy as np, zz
TOK=zz.TOK
L=zz.lines(); par=[d for i,d in enumerate(L) if d['loc'].startswith('P') and d['pos']==0 and len(d['ws'])>=3]
def key(w,strip):
    t=TOK.findall(w)
    if strip and t[0] in('p','t','k','f') and len(t)>1: t=t[1:]
    return t[0]
def st(ks,pairs): return sum(ks[a]==ks[b] for a,b in pairs)
def test(items,wi,strip,nn=10000,seed=1,plant=False):
    rng=random.Random(seed); ks=[key(d['ws'][wi],strip) for d in items]
    if plant:   # sortiert, dann 50 % der Plaetze untereinander gemischt
        ks=sorted(ks); ix=[i for i in range(len(ks)) if rng.random()<.5]; v=[ks[i] for i in ix]; rng.shuffle(v)
        for i,x in zip(ix,v): ks[i]=x
    gr={}
    for i,d in enumerate(items): gr.setdefault((d['H'],d['I']),[]).append(i)
    pairs=[(i,i+1) for i in range(len(items)-1) if (items[i]['H'],items[i]['I'])==(items[i+1]['H'],items[i+1]['I'])]
    o=st(ks,pairs); c=ks[:]; nul=[]
    for _ in range(nn):
        for g in gr.values():
            v=[c[i] for i in g]; rng.shuffle(v)
            for i,x in zip(g,v): c[i]=x
        nul.append(st(c,pairs))
    nul=np.array(nul); return dict(n=len(pairs),beob=o,null=float(nul.mean()),oe=o/nul.mean(),z=float((o-nul.mean())/nul.std()),p=float((1+(nul>=o).sum())/(nn+1)))
first={}
for d in par: first.setdefault(d['page'],d)
sets={'Q20_Absaetze':[d for d in par if d['Q']=='T'],'Kraeuter_Seiten':[d for d in first.values() if d['I']=='H'],'Kraeuter_A_Seiten':[d for d in first.values() if d['I']=='H' and d['L']=='A'],'alle_Absaetze':par}
res={}
for n,it in sets.items():
    for wi in(0,1):
        for s in(False,True):
            r=test(it,wi,s); res[f'{n}|wort{wi+1}|{"ohne Galgen" if s else "roh"}']=r; print(n,'Wort',wi+1,'ohneGalgen' if s else 'roh',{k:round(v,4) for k,v in r.items()})
    pk=[test(it,0,True,300,s,True)['p']<.004 for s in range(30)]; res[n+'|PK']=float(np.mean(pk)); print('   Positivkontrolle',np.mean(pk))
json.dump(res,open('../data/a.json','w'),indent=1)
