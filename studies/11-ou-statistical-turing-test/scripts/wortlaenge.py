"""Follow-up 2 (Dec 2026): word-length fix and Currier-specific building blocks for generators D and G.

Diagnosis (c3_wortlaenge.py, step 0): D/G build a fresh word from k units ("runs" through the slot order, study 02)
that are drawn INDEPENDENTLY of k and of their position in the word. Real units are not exchangeable: a unit that
forms a whole word is long (mean 4.3 glyphs), units inside 2-4-unit words are short. Independent drawing therefore
spreads word lengths far too wide (D: 10 % one-glyph and 6 % >=12-glyph words; Voynich 3.5 % / 0.1 %).

Modes for building a fresh word (and for the unit that replaces a mutated part):
  ''   original D/G behaviour (any unit, frequency-weighted; first unit conditioned on the previous word's last glyph)
  'P'  unit drawn from its POSITION class (S = whole word, F = first, M = middle, L = last unit of a k-unit word)
  'PL' the word's BLUEPRINT is drawn from a real Voynich word: number of units k and the glyph length of each unit;
       every slot is then filled with a unit of the same position class and the same length. A replaced unit keeps
       position class and length. This is the "number of building blocks per word adapted to Voynich" fix.
Inventory: built from any word list (whole text, Currier A pages or Currier B pages = "Currier-specific blocks").
The slot grammar (rank, slots) stays the whole-text one, as in study 03 (Plan 8).
GenDX/GenGX mirror basis.GenD/basis.GenG step for step; with mode '' and the whole-text inventory they reproduce
them exactly (checked in c3_wortlaenge.py, step 0)."""
import os,sys,math,random
from collections import Counter,defaultdict
sys.path.insert(0,os.environ.get('KS_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','03-channel-search-and-generators','scripts')))
import basis
from basis import TOK,mutate_glyph

def pos(i,k): return 'S' if k==1 else ('F' if i==0 else ('L' if i==k-1 else 'M'))
def lastT(u): return TOK.findall(u)[-1]
def firstT(u): return TOK.findall(u)[0]

class Inv:
    """Building-block inventory from a word list (decomposition = basis._runs, i.e. study 02 s2.py)."""
    def __init__(self,words):
        R=[r for r in map(basis._runs,words) if r]; self.R=R
        inv=Counter(x for r in R for x in r); self.units=list(inv); self.uw=[inv[u] for u in self.units]
        upw=Counter(len(r) for r in R); self.upk=list(upw); self.upv=[upw[k] for k in self.upk]
        stream=[x for r in R for x in r]
        cond=defaultdict(Counter)
        for a,b in zip(stream,stream[1:]): cond[lastT(a)][b]+=1
        self.cond=cond; self.condL={k:(list(c),list(c.values())) for k,c in cond.items()}
        self.FIT={}
        for lt,c in cond.items():
            tot=sum(c.values()); f=Counter()
            for u,v in c.items(): f[firstT(u)]+=v
            self.FIT[lt]={k:v/tot for k,v in f.items()}
        cp=defaultdict(Counter); cl=defaultdict(Counter)
        for r in R:
            for i,u in enumerate(r): cp[pos(i,len(r))][u]+=1; cl[(pos(i,len(r)),len(u))][u]+=1
        self.cp={k:(list(c),list(c.values())) for k,c in cp.items()}; self.cl={k:(list(c),list(c.values())) for k,c in cl.items()}
        self._cache={}
    def fitw(self,lt,ft,beta=1.0):
        if lt is None or lt not in self.FIT: return 1.0
        return (self.FIT[lt].get(ft,0.0)+1e-3)**beta
    def fresh(self,r,prev_lt=None):            # = basis.fresh
        if prev_lt is not None and prev_lt in self.condL:
            us,ws=self.condL[prev_lt]; return r.choices(us,ws)[0]
        return r.choices(self.units,self.uw)[0]
    def _cls(self,key):
        return self.cl.get(key) if isinstance(key,tuple) else self.cp.get(key)
    def _first(self,r,key,prev_lt):
        """unit of class key, weighted by the continuation counts after prev_lt (falls back to the class frequencies)."""
        us,ws=self._cls(key)
        if prev_lt is not None and prev_lt in self.cond:
            ck=(key,prev_lt)
            if ck not in self._cache:
                c=self.cond[prev_lt]; w2=[c.get(u,0) for u in us]; self._cache[ck]=w2 if sum(w2)>0 else None
            w2=self._cache[ck]
            if w2: return r.choices(us,w2)[0]
        return r.choices(us,ws)[0]
    def new_word(self,r,prev_lt,mode):
        if mode=='':
            k=r.choices(self.upk,self.upv)[0]; return [self.fresh(r,prev_lt)]+[self.fresh(r) for _ in range(k-1)]
        if mode=='P':
            k=r.choices(self.upk,self.upv)[0]; keys=[pos(i,k) for i in range(k)]
        else:
            t=r.choice(self.R); k=len(t); keys=[(pos(i,k),len(u)) for i,u in enumerate(t)]
        return [self._first(r,keys[0],prev_lt)]+[r.choices(*self._cls(kk))[0] for kk in keys[1:]]
    def repl(self,r,parts,j,mode):
        """unit that replaces part j in a mutation"""
        if mode=='': return self.fresh(r)
        key=pos(j,len(parts))
        if mode=='PL' and (key,len(parts[j])) in self.cl: key=(key,len(parts[j]))
        return r.choices(*self._cls(key))[0]

FULL=None
def full_inv():
    global FULL
    if FULL is None: FULL=Inv([w for p in basis.voynich() for l in p['lines'] for w in l])
    return FULL
def currier_inv(L): return Inv([w for p in basis.voynich() if p['L']==L for l in p['lines'] for w in l])

class GenDX:
    """= basis.GenD with exchangeable inventory and word-building mode."""
    def __init__(self,seed,inv=None,mode='',q=0.8,mut=0.8,K=10,beta=1.0):
        self.r=random.Random(seed); self.inv=inv or full_inv(); self.mode=mode
        self.q,self.mut,self.K,self.beta=q,mut,K,beta; self.words=[]
    def _mutpart(self,parts,j):
        r=self.r
        parts[j]=mutate_glyph(parts[j],r) if r.random()<0.5 else self.inv.repl(r,parts,j,self.mode)
        if not parts[j]: parts[j]=self.inv.repl(r,parts,j,self.mode)
    def propose(self):
        r=self.r; W=self.words; prev_lt=W[-1][2] if W else None
        if W and r.random()<self.q:
            cands=W[-self.K:]; ws=[self.inv.fitw(prev_lt,c[1],self.beta) for c in cands]
            parts=list(r.choices(cands,ws)[0][0])
            if r.random()<self.mut: self._mutpart(parts,r.randrange(len(parts)))
        else: parts=self.inv.new_word(r,prev_lt,self.mode)
        return parts
    def accept(self,parts):
        w=''.join(parts); ts=TOK.findall(w); self.words.append((tuple(parts),ts[0],ts[-1])); return w
    def step(self): return self.accept(self.propose())

class GenGX(GenDX):
    """= basis.GenG (mixture of sub-vocabulary pool F and window copy D) with exchangeable inventory and mode."""
    def __init__(self,seed,inv=None,mode='',pF=0.35,q=0.7,mutD=0.9,K=10,e=0.0,Np=1000,a=1.0,m=20,n=25,r_new=0.6,mutF=0.3,betaF=0.0,beta=1.0):
        super().__init__(seed,inv,mode,q,mutD,K,beta); R=self.r; I=self.inv
        self.pool=[tuple(I.new_word(R,None,mode)) for _ in range(Np)]
        self.pft=[firstT(p[0]) for p in self.pool]; self.zw=[(i+1)**(-a) for i in range(Np)]
        self.pF,self.e,self.m,self.n,self.r_new,self.mutF,self.betaF=pF,e,m,n,r_new,mutF,betaF
        self.sub=[R.choices(range(Np),self.zw)[0] for _ in range(m)]; self.i=0
    def _mut(self,parts):
        R=self.r
        if R.random()<self.e and len(parts)>0: j=0 if R.random()<0.5 else len(parts)-1
        else: j=R.randrange(len(parts))
        self._mutpart(parts,j)
    def propose(self):
        R=self.r; W=self.words; prev_lt=W[-1][2] if W else None; I=self.inv
        if R.random()<self.pF:
            ws=[self.zw[j]*(I.fitw(prev_lt,self.pft[j],self.betaF) if self.betaF>0 else 1.0) for j in self.sub]
            parts=list(self.pool[R.choices(self.sub,ws)[0]])
            if R.random()<self.mutF: self._mut(parts)
            return parts
        if W and R.random()<self.q:
            cands=W[-self.K:]; ws=[I.fitw(prev_lt,c[1],self.beta) for c in cands]
            parts=list(R.choices(cands,ws)[0][0])
            if R.random()<self.mut: self._mut(parts)
            return parts
        return I.new_word(R,prev_lt,self.mode)
    def accept(self,parts):
        w=super().accept(parts); self.i+=1
        if self.i%self.n==0:
            for j in range(self.m):
                if self.r.random()<self.r_new: self.sub[j]=self.r.choices(range(len(self.pool)),self.zw)[0]
        return w
