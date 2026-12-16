"""A2: Zackenzahl (7/8, ZL) gegen Absatz. Einheit = Absatzanfang mit Stern, Zacken 7 oder 8, sicher.
A2a: max Miller-Madow-Transinformation über Familien (erstes Zeichen, Anlaut, Auslaut erstes Wort, Absatzlänge).
A2b: Kosinus Worthäufigkeit gleiche minus ungleiche Zackenzahl, nur Paare derselben Seite.
Null: Zackenzahl innerhalb der Seite permutiert, 10 000×. Positivkontrolle Treue 60/70/80 %, 200 Läufe × 500 Perm."""
import os,sys,json,random
import numpy as np
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get('BL_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','06-labels-versus-images','scripts')))
import q20
from bcommon_lite import anlaut,auslaut
SEED=20261216
R=q20.load(); pages=sorted(set(r['page'] for r in R))
U=[]
for pg in pages:
    L=[r for r in R if r['page']==pg]; st=[i for i,r in enumerate(L) if r['par_start']]
    for j,i in enumerate(st):
        e=st[j+1] if j+1<len(st) else len(L); r=L[i]; s=r['star']
        if not s or s['points'] not in (7,8) or s['points_unsure'] or not r['words']: continue
        words=[w for x in L[i:e] for w in x['words']]; n=e-i
        U.append(dict(page=pg,pts=s['points'],f1=r['words'][0][0] if r['words'][0][0] in 'ptkf' else 'R',
                      an=anlaut(r['words'][0]),aus=auslaut(r['words'][0]),ln='1-2' if n<=2 else ('3' if n==3 else '4+'),words=words))
pg=np.array([u['page'] for u in U]); y=np.array([u['pts'] for u in U])
def mi_mm(x,y):
    n=len(x); cx=Counter(x); cy=Counter(y); cxy=Counter(zip(x,y))
    H=lambda c: -sum(v/n*np.log(v/n) for v in c.values())+ (len(c)-1)/(2*n)
    return H(cx)+H(cy)-H(cxy)
FAM=['f1','an','aus','ln']
def a2a(yy,UU=None):
    UU=UU or U; return max(mi_mm([u[f] for u in UU],list(yy)) for f in FAM)
vocab=sorted({w for u in U for w in u['words']}); vix={w:i for i,w in enumerate(vocab)}
def cosmat(UU):
    M=np.zeros((len(UU),len(vocab)+50))
    for i,u in enumerate(UU):
        for w in u['words']: M[i,vix.get(w,len(vocab)+hash(w)%50)]+=1
    M/=np.linalg.norm(M,axis=1,keepdims=True); return M@M.T
samepg=(pg[:,None]==pg[None,:]); iu=np.triu_indices(len(U),1); SP=samepg[iu]
def a2b(yy,S):
    yy=np.array(yy); same=(yy[:,None]==yy[None,:])[iu]; v=S[iu]
    return v[SP&same].mean()-v[SP&~same].mean()
def perm(yy,rng):
    z=yy.copy()
    for p in set(pg):
        ix=np.where(pg==p)[0]; z[ix]=rng.permutation(z[ix])
    return z
def run(yy,UU,S,n,rng):
    oa,ob=a2a(yy,UU),a2b(yy,S); ga=gb=0
    for _ in range(n):
        z=perm(yy,rng); ga+=a2a(z,UU)>=oa-1e-12; gb+=a2b(z,S)>=ob-1e-12
    return oa,(ga+1)/(n+1),ob,(gb+1)/(n+1)
if __name__=='__main__':
    rng=np.random.default_rng(SEED); S=cosmat(U)
    oa,pa,ob,pb=run(y,U,S,10000,rng)
    res=dict(n=len(U),n7=int((y==7).sum()),n8=int((y==8).sum()),seiten_mit_beiden=int(sum(len(set(y[pg==p]))>1 for p in set(pg))),
             a2a=dict(mi_max=oa,p=pa,je_familie={f:mi_mm([u[f] for u in U],list(y)) for f in FAM}),a2b=dict(d=ob,p=pb))
    res['tabellen']={f:{str(k):dict(Counter(u['pts'] for u in U if u[f]==k)) for k in sorted(set(u[f] for u in U))} for f in FAM}
    # Positivkontrolle
    rr=random.Random(SEED); pk={}
    for t in (0.6,0.7,0.8):
        ha=hb=0
        for _ in range(200):
            UU=[dict(u) for u in U]
            for u in UU:
                if rr.random()<t: u['an']='ot' if u['pts']==8 else 'd'
                if rr.random()<t: u['words']=u['words']+(['MARK8'] if u['pts']==8 else ['MARK7'])
            S2=cosmat(UU); r2=run(y,UU,S2,500,np.random.default_rng(rr.randrange(1<<30)))
            ha+=r2[1]<0.005; hb+=r2[3]<0.005
        pk[str(t)]=dict(a2a=ha/200,a2b=hb/200)
    res['positivkontrolle']=pk
    json.dump(res,open(os.path.join(os.path.dirname(__file__),'..','data','a2.json'),'w'),indent=1,default=float); print(json.dumps(res,indent=1,default=float))
