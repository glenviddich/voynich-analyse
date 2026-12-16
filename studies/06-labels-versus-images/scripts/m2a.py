"""M2a (★): Steht das Pharma-Label im Absatz derselben Reihe?
Einheit = Reihe: zusammenhängender Block von Label-Einträgen (Lc/Lf) + der nächste Absatzblock (P*) auf derselben Seite (ZL-Reihenfolge;
stehen zwei Label-Blöcke vor einem Absatz, gehören beide zu diesem Absatz). Treffer = Label-Wort kommt im Absatz vor (Stufe a/b/c).
Kennzahl T = Summe eigene Treffer - Summe mittlere Treffer in den anderen Absätzen derselben Seite; Verhältnis eigen/fremd.
Null 1: Absätze innerhalb der Seite permutieren (5000x), nur Seiten mit >=2 Reihen. Null 2: Absatz einer zufälligen Reihe derselben Hand auf ANDEREN Pharma-Seiten.
Positivkontrolle: Anteil f (10/20/40 %) der Label-Wörter je Reihe durch Wörter des eigenen Absatzes ersetzt, 200 Läufe, 1000 Permutationen."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
PH=sorted({e['page'] for e in E if e['loc'] in ('Lc','Lf')})
def units():
    U=[]
    for pg in PH:
        es=[e for e in E if e['page']==pg]
        pend=[];cur=None
        for e in es:
            if e['loc'] in ('Lc','Lf'):
                if cur is not None: U.append(cur); cur=None
                pend.append(e)
            elif e['loc'].startswith('P'):
                if cur is None: cur=dict(page=pg,labels=pend,par=[]); pend=[]
                cur['par']+= [w for w,u in zip(e['words'],e['unsure']) if not u]
        if cur is not None: U.append(cur)
        if pend: U.append(dict(page=pg,labels=pend,par=[]))
    return [u for u in U if u['labels'] and u['par']]
U=units()
LW=[[w for e in u['labels'] for w,uu in zip(e['words'],e['unsure']) if not uu] for u in U]
pages=np.array([u['page'] for u in U])
def hitmat(stufe,LW=LW):
    H=np.zeros((len(U),len(U)))
    for i,ws in enumerate(LW):
        for j,u in enumerate(U):
            ps=set(u['par'])
            H[i,j]=sum(any(match(w,x,stufe) for x in ps) if stufe!='a' else (w in ps) for w in ws)
    return H
multi=[p for p in set(pages) if (pages==p).sum()>=2]
idx={p:np.where(pages==p)[0] for p in multi}
def stat(H,assign):
    own=0;foreign=0
    for p,ii in idx.items():
        for i in ii:
            own+=H[i,assign[i]]; others=[assign[j] for j in ii if j!=i]; foreign+=H[i,others].mean()
    return own,foreign
def perm():
    a=np.arange(len(U))
    for p,ii in idx.items(): a[ii]=rng.permutation(ii)
    return a
res=dict(n_reihen=len(U),n_seiten_mehrreihig=len(multi),n_reihen_mehrreihig=int(sum(len(v) for v in idx.values())),n_labelwoerter=int(sum(len(LW[i]) for v in idx.values() for i in v)))
Hs={}
for st in 'abc':
    H=hitmat(st); Hs[st]=H; ident=np.arange(len(U))
    o,f=stat(H,ident); T=o-f
    null=np.array([np.subtract(*stat(H,perm())) for _ in range(5000)])
    # Null 2: andere Seiten derselben Hand (alle Hand 1)
    n2=[]
    for _ in range(2000):
        s=0
        for p,ii in idx.items():
            for i in ii:
                j=rng.choice(np.where(pages!=p)[0]); s+=H[i,j]
        n2.append(s)
    res[st]=dict(eigen=float(o),fremd_selbe_seite=round(float(f),2),verhaeltnis=round(float(o/f) if f else None,2),T=round(float(T),2),
                 p=round(float((1+np.sum(null>=T))/5001),5),andere_seiten_mittel=round(float(np.mean(n2)),2),p_null2=round(float((1+np.sum(np.array(n2)>=o))/2001),5))
    print(st,res[st],flush=True)
# Positivkontrolle (Stufe a)
pk={}
for fr in (0.1,0.2,0.4):
    ok=0
    for r in range(200):
        LW2=[[ (rng.choice(U[i]['par']) if rng.random()<fr else w) for w in ws] for i,ws in enumerate(LW)]
        H=np.zeros((len(U),len(U)))
        for i,ws in enumerate(LW2):
            for j,u in enumerate(U):
                ps=set(u['par']); H[i,j]=sum(w in ps for w in ws)
        o,f=stat(H,np.arange(len(U))); T=o-f
        null=np.array([np.subtract(*stat(H,perm())) for _ in range(1000)])
        p=(1+np.sum(null>=T))/1001
        ok+= (p<0.005 and f>0 and o>=2*f) or (p<0.005 and f==0)
    pk[str(fr)]=ok/200; print('PK',fr,ok/200,flush=True)
res['positivkontrolle']=pk
erfolg=any(res[s]['p']<0.005 and res[s]['verhaeltnis'] and res[s]['verhaeltnis']>=2 for s in 'ab')
res['urteil']='ja' if erfolg else ('nein' if pk['0.2']>=0.8 else 'nicht entscheidbar')
res['reihen']=[dict(page=u['page'],labels=[e['label'] for e in u['labels']],absatz_woerter=len(u['par'])) for u in U]
save('m2a.json',res); print(res['urteil'])
