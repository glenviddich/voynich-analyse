"""P1 Stamm-Echo (Plan Abschnitt 6): Nennt der Text das Ding mit anderem Präfix?
Teil A Pharma: wie M2a (gleiche Reihen/Zuordnung Reihe→Absatz, gleiche Kennzahl T = eigen − Mittel fremd derselben Seite,
  Null 1 = Absätze innerhalb der Seite permutiert, Null 2 = Absatz einer zufälligen Reihe auf anderer Pharma-Seite),
  aber Vergleich auf Stamm-Ebene: Label-Wort-Stamm (Zerlegung m1o: ot/ok/o) gegen Stämme der Absatzwörter
  (Präfix qot/qok/qo/ot/ok/o/keins). Zählung je Label-Wort wie M2a (Stamm kommt im Absatz vor ja/nein). Stämme < 3 Zeichen zählen nicht.
Teil B Tierkreis: Label-Stämme einer Seite gegen Ringtext (C*/R*) derselben Seite, Null = Zuordnung der Seiten permutiert.
Schwelle je Teil 0,0025 (Bonferroni). Positivkontrolle: Teil A 20 % der Reihen, je Label-Wort der Reihe ein Wort
  (anderes Präfix + Label-Stamm) in den eigenen Absatz; Teil B analog 20 % der Labels in den eigenen Ringtext. 200 Läufe."""
import numpy as np, random
from ocommon import *
rng=np.random.default_rng(SEED); prng=random.Random(SEED)
ALPHA=0.0025; NPK=200
PH=sorted({e['page'] for e in E if e['loc'] in ('Lc','Lf')})
def units():   # identisch zu bilder/scripts/m2a.py
    U=[]
    for pg in PH:
        es=[e for e in E if e['page']==pg]; pend=[];cur=None
        for e in es:
            if e['loc'] in ('Lc','Lf'):
                if cur is not None: U.append(cur); cur=None
                pend.append(e)
            elif e['loc'].startswith('P'):
                if cur is None: cur=dict(page=pg,labels=pend,par=[]); pend=[]
                cur['par']+=regwords(e)
        if cur is not None: U.append(cur)
        if pend: U.append(dict(page=pg,labels=pend,par=[]))
    return [u for u in U if u['labels'] and u['par']]
def lstems(entries):
    out=[]
    for e in entries:
        for w in regwords(e):
            s,p=lstrip(w)
            if len(s)>=3: out.append((s,p))
    return out
def tstems(words): return {tstrip(w)[0] for w in words}
def hitmat(LS,TS):
    return np.array([[sum(s in ts for s,_ in ls) for ts in TS] for ls in LS],float)
def otherpre(p): return prng.choice([x for x in TPRE+('',) if x!=p])
# ---------- Teil A Pharma ----------
U=units(); pages=np.array([u['page'] for u in U])
LS=[lstems(u['labels']) for u in U]
multi=[p for p in sorted(set(pages)) if (pages==p).sum()>=2]; idx={p:np.where(pages==p)[0] for p in multi}
def statA(H,a):
    o=f=0.0
    for p,ii in idx.items():
        for i in ii:
            o+=H[i,a[i]]; f+=H[i,[a[j] for j in ii if j!=i]].mean()
    return o,f
def permA():
    a=np.arange(len(U))
    for p,ii in idx.items(): a[ii]=rng.permutation(ii)
    return a
PERMS=[permA() for _ in range(NPERM)]
def testA(H):
    o,f=statA(H,np.arange(len(U))); T=o-f
    null=np.array([np.subtract(*statA(H,a)) for a in PERMS])
    return o,f,T,(1+np.sum(null>=T-1e-9))/(NPERM+1)
TS=[tstems(u['par']) for u in U]
H=hitmat(LS,TS); o,f,T,p=testA(H)
n2=[]
for _ in range(NPERM):
    s=0
    for pp,ii in idx.items():
        for i in ii: s+=H[i,rng.choice(np.where(pages!=pp)[0])]
    n2.append(s)
A=dict(n_reihen=len(U),n_reihen_mehrreihig=int(sum(len(v) for v in idx.values())),
       n_labelstaemme=int(sum(len(LS[i]) for v in idx.values() for i in v)),
       eigen=o,fremd_selbe_seite=round(f,2),verhaeltnis=round(o/f,2) if f else None,T=round(T,2),p_null1=round(float(p),5),
       andere_seiten_mittel=round(float(np.mean(n2)),2),p_null2=round(float((1+np.sum(np.array(n2)>=o))/(NPERM+1)),5))
print('A',A,flush=True)
ok=0
for r in range(NPK):
    TS2=[set(t) for t in TS]
    for i in range(len(U)):
        if prng.random()<0.2:
            for s,pl in LS[i]: TS2[i].add(tstrip(otherpre(pl)+s)[0])
    ok+= testA(hitmat(LS,TS2))[3]<ALPHA
A['positivkontrolle_20pct_reihen']=ok/NPK; print('PK A',ok/NPK,flush=True)
# ---------- Teil B Tierkreis ----------
ZP=sorted({e['page'] for e in E if e['loc']=='Lz'})
LSB=[lstems([e for e in E if e['page']==pg and e['loc']=='Lz']) for pg in ZP]
RW=[[w for e in E if e['page']==pg and e['loc'].startswith(('C','R')) for w in regwords(e)] for pg in ZP]
def testB(H):
    obs=np.trace(H); null=np.array([H[np.arange(len(ZP)),rng.permutation(len(ZP))].sum() for _ in range(NPERM)])
    return obs,float(null.mean()),(1+np.sum(null>=obs))/(NPERM+1)
HB=hitmat(LSB,[tstems(w) for w in RW]); obs,nm,pB=testB(HB)
B=dict(seiten=ZP,labelstaemme_je_seite=[len(x) for x in LSB],ringwoerter_je_seite=[len(x) for x in RW],
       eigen=obs,null_mittel=round(nm,2),verhaeltnis=round(obs/nm,2) if nm else None,p=round(float(pB),5),
       treffer_je_seite=[int(HB[i,i]) for i in range(len(ZP))])
print('B',B,flush=True)
ok=0
for r in range(NPK):
    TS2=[tstems(w) for w in RW]
    for i in range(len(ZP)):
        for s,pl in LSB[i]:
            if prng.random()<0.2: TS2[i].add(tstrip(otherpre(pl)+s)[0])
    ok+= testB(hitmat(LSB,TS2))[2]<ALPHA
B['positivkontrolle_20pct_labels']=ok/NPK; print('PK B',ok/NPK,flush=True)
bestaetigt=(A['p_null1']<ALPHA and A['eigen']>A['fremd_selbe_seite']) or (B['p']<ALPHA and B['eigen']>B['null_mittel'])
pkmin=min(A['positivkontrolle_20pct_reihen'],B['positivkontrolle_20pct_labels'])
urteil='bestätigt' if bestaetigt else ('nein' if pkmin>=0.9 else 'nicht entscheidbar')
save('p1.json',dict(A_pharma=A,B_tierkreis=B,urteil=urteil)); print('Urteil',urteil)
