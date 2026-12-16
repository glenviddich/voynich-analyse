"""M4-Löser: Abbildung Klasse -> Buchstabe (mehrere Klassen dürfen auf denselben Buchstaben), Hill-Climbing mit Neustarts,
Bewertung = Zeichen-4-Gramm-Log-Likelihood der Sprache. Kennzahlen: LL je Symbol, Wörterbuchdeckung (korpus.coverage)."""
import numpy as np, random
from korpus import coverage
class Problem:
    def __init__(self,seqs,ncls):
        """seqs: Liste von int-Folgen (je Seite), Klassen 0..ncls-1. 4-Gramme nur innerhalb einer Seite."""
        gs=[]
        for s in seqs:
            s=np.asarray(s)
            if len(s)>=4: gs.append(np.stack([s[:-3],s[1:-2],s[2:-1],s[3:]],1))
        G=np.concatenate(gs) if gs else np.zeros((0,4),int)
        key=((G[:,0]*ncls+G[:,1])*ncls+G[:,2])*ncls+G[:,3]
        u,c=np.unique(key,return_counts=True)
        self.g=np.stack([u//ncls**3,(u//ncls**2)%ncls,(u//ncls)%ncls,u%ncls],1); self.c=c.astype(float)
        self.n=ncls; self.N=c.sum(); self.seqs=seqs
        self.aff=[np.where((self.g==k).any(1))[0] for k in range(ncls)]
    def score(self,m,LP,sub=None):
        g=self.g if sub is None else self.g[sub]; c=self.c if sub is None else self.c[sub]
        return float((c*LP[m[g[:,0]],m[g[:,1]],m[g[:,2]],m[g[:,3]]]).sum())
def emis(m,cf):
    """Emissionsterm einer homophonen Abbildung: sum_k n_k log(n_k / n_Buchstabe(k)). Bestraft das Zusammenlegen
    vieler Klassen auf häufige Buchstaben (sonst gewinnt 'tetete')."""
    tot={}
    for k,l in enumerate(m): tot[l]=tot.get(l,0)+cf[k]
    return float(sum(cf[k]*np.log(cf[k]/tot[l]) for k,l in enumerate(m) if cf[k]>0))
def solve(pr,ng,restarts=50,seed=0,iters=None):
    """Simuliertes Abkühlen auf log P(Klartext) [4-Gramm] + log P(Klassen|Klartext) [Emission].
    Start: Häufigkeitsrang Klasse -> Rang Buchstabe (Neustart 0), sonst zufällig.
    Züge: Klasse auf anderen Buchstaben umhängen (mehrere Klassen je Buchstabe erlaubt) oder Buchstaben zweier Klassen tauschen."""
    rnd=random.Random(seed); L=ng.L; best=(-1e18,None)
    iters=iters or 300*pr.n
    cf=np.zeros(pr.n)
    for s in pr.seqs:
        for x in s: cf[x]+=1
    cf=cf*pr.N/max(cf.sum(),1)   # auf Zahl der 4-Gramm-Positionen skalieren
    lr=list(np.argsort(-ng.freq)); cr=list(np.argsort(-cf))
    T0=0.3*pr.N/1000.0
    for r in range(restarts):
        if r==0:
            m=np.zeros(pr.n,int)
            for i,k in enumerate(cr): m[k]=lr[min(i,L-1)]
        else: m=np.array([rnd.randrange(L) for _ in range(pr.n)])
        e=emis(m,cf); cur=pr.score(m,ng.LP)+e; bm,bs=m.copy(),cur
        for it in range(iters):
            T=T0*(1-it/iters)+1e-6
            if rnd.random()<0.5:
                k=rnd.randrange(pr.n); l=rnd.randrange(L)
                if l==m[k] or len(pr.aff[k])==0: continue
                sub=pr.aff[k]; b=pr.score(m,ng.LP,sub)+e; old=m[k]; m[k]=l; e2=emis(m,cf); v=pr.score(m,ng.LP,sub)+e2
                if v>=b or rnd.random()<np.exp((v-b)/T): cur+=v-b; e=e2
                else: m[k]=old
            else:
                k,j=rnd.sample(range(pr.n),2)
                if m[k]==m[j]: continue
                sub=np.union1d(pr.aff[k],pr.aff[j]); b=pr.score(m,ng.LP,sub)+e
                m[k],m[j]=m[j],m[k]; e2=emis(m,cf); v=pr.score(m,ng.LP,sub)+e2
                if v>=b or rnd.random()<np.exp((v-b)/T): cur+=v-b; e=e2
                else: m[k],m[j]=m[j],m[k]
            if cur>bs: bs,bm=cur,m.copy()
        bs=pr.score(bm,ng.LP)+emis(bm,cf)   # exakt nachrechnen
        if bs>best[0]: best=(bs,bm)
    return best[0]/max(pr.N,1),best[1]
def decode(seqs,m,ng): return [''.join(ng.alpha[m[x]] for x in s) for s in seqs]
def evaluate(seqs,ncls,ng,restarts=50,seed=0,shuffle_seed=None):
    """LL/Symbol für echte Folge und für seitenintern gemischte Folge (eigener Löserlauf); Deckung für beide."""
    pr=Problem(seqs,ncls); ll,m=solve(pr,ng,restarts,seed)
    cov=coverage(''.join(decode(seqs,m,ng)),ng.words)
    rnd=random.Random(seed+777 if shuffle_seed is None else shuffle_seed)
    sh=[]
    for s in seqs: s=list(s); rnd.shuffle(s); sh.append(s)
    pr2=Problem(sh,ncls); ll2,m2=solve(pr2,ng,restarts,seed+1)
    cov2=coverage(''.join(decode(sh,m2,ng)),ng.words)
    return dict(ll=ll,ll_sh=ll2,S4a=ll-ll2,S4b=cov,S4b_sh=cov2,key=[ng.alpha[i] for i in m])
