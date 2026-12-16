"""Kanalsuche – Basis: Voynich-Text mit Struktur, Tokenisierung, Zattera-Slots, Modell D (schnelle, gleichwertige Umsetzung von k3.genD).
Pfade über Umgebungsvariablen (KS_ZL, KS_ALT), damit nichts hartcodiert im Code steht.
Übernommen aus tierkreis/skripte: parse.py (Parser), z1.py (TOK, Zattera Z), k2.py/k3.py (Generator D, q=0.8 mut=0.8 K=10 beta=1)."""
import os,re,random,pickle,sys,math
from collections import Counter,defaultdict
HERE=os.path.dirname(os.path.abspath(__file__))
ALT=os.environ.get('KS_ALT',os.path.join(HERE,'..','alt'))      # Ordner mit parse.py, runs.pkl, slots.pkl, labels.json
ZL=os.environ.get('KS_ZL',os.path.join(HERE,'..','dl','ZL.txt'))
sys.path.insert(0,ALT)
from parse import load as zl_load

TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')   # = z1.TOK
def toks(w): return TOK.findall(w)
Z=[{'q','s','d'},{'o','y'},{'l','r'},{'t','k','p','f'},{'ch','sh'},{'cth','ckh','cph','cfh'},{'e','ee','eee'},{'s','d'},{'o','a'},{'i','ii','iii'},{'d','l','r','m','n'},{'y'}]
_zc={}
def zslots(w):
    """Zattera-Zuordnung (erste gültige, gierig von niedrigem Slot an wie z1.regular). None = nicht regulär."""
    if w in _zc: return _zc[w]
    ts=toks(w)
    def rec(i,lo):
        if i==len(ts): return []
        for s in range(lo,12):
            if ts[i] in Z[s]:
                r=rec(i+1,s+1)
                if r is not None: return [(s,ts[i])]+r
        return None
    r=rec(0,0)
    v=None if r is None else tuple(dict(r).get(s,'_') for s in range(12))
    _zc[w]=v; return v

# ---------- Voynich-Text: Seiten -> Zeilen (Wörter), Absatzanfang, Metadaten ----------
def voynich():
    P,E=zl_load(ZL)
    pages={}
    for e in E:
        loc=e['loc']
        if not (loc.startswith('P') or loc=='Cc'): continue
        ws=[w for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
        if not ws: continue
        pg=e['page']; meta=P.get(pg,{})
        if pg not in pages: pages[pg]=dict(page=pg,H=meta.get('H','?'),L=meta.get('L','?'),Q=meta.get('Q','?'),lines=[],par=[])
        pages[pg]['lines'].append(ws)
    # Absatzanfang: '@' im Locus-Kopf (IVTFF) – parse.py verwirft das Kennzeichen, daher aus Rohdatei; erste Zeile der Seite zählt auch
    par=set()
    for line in open(ZL,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),@(P\w*|Cc)>',line)
        if m: par.add((m.group(1),int(m.group(2))))
    for d in pages.values(): d['par']=[]
    for e in E:
        loc=e['loc']
        if not (loc.startswith('P') or loc=='Cc'): continue
        ws=[w for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
        if not ws: continue
        d=pages[e['page']]; d['par'].append((e['page'],e['n']) in par or not d['par'])
    return [pages[k] for k in pages]

def structure(pages): return [[len(l) for l in p['lines']] for p in pages]
def fill(words,pages):
    """Wortstrom auf Voynichs Seiten/Zeilen zuschneiden (gleiche Metadaten, gleiche Absatzanfänge)."""
    out=[];i=0
    for p in pages:
        q=dict(p); q['lines']=[]
        for l in p['lines']: q['lines'].append(words[i:i+len(l)]); i+=len(l)
        out.append(q)
    return out

# ---------- Modell D (k3.genD, Bestwert q=0.8 mut=0.8 K=10 beta=1) ----------
# Pickles stammen aus s1.py/s2.py (selbst erzeugt, vertrauenswürdig)
R=pickle.load(open(os.path.join(ALT,'runs.pkl'),'rb')); o,slots,rank,G=pickle.load(open(os.path.join(ALT,'slots.pkl'),'rb'))
inv=Counter(x for r in R for x in r); units=list(inv); uw=[inv[u] for u in units]
upw=Counter(len(r) for r in R); upk=list(upw); upv=[upw[k] for k in upk]
stream=[x for r in R for x in r]
lastT=lambda u:TOK.findall(u)[-1]; firstT=lambda u:TOK.findall(u)[0]
cond=defaultdict(Counter)
for a,b in zip(stream,stream[1:]): cond[lastT(a)][b]+=1
condL={k:(list(c),list(c.values())) for k,c in cond.items()}
slotof={g:i for i,sl in enumerate(slots) for g in sl}
# Passungstabelle P(erstes Token des Folgeworts | letztes Token Vorwort) – wie k3.fitw
FIT={}
for lt,c in cond.items():
    tot=sum(c.values()); f=Counter()
    for u,v in c.items(): f[firstT(u)]+=v
    FIT[lt]={k:v/tot for k,v in f.items()}
def fitw(lt,ft,beta=1.0):
    if lt is None or lt not in FIT: return 1.0
    return (FIT[lt].get(ft,0.0)+1e-3)**beta
def mutate_glyph(u,rnd):
    ts=TOK.findall(u)
    if not ts: return u
    i=rnd.randrange(len(ts)); t=ts[i]
    if t in slotof:
        alts=[g for g in slots[slotof[t]] if g!=t]
        if alts: ts[i]=rnd.choice(alts)
        elif rnd.random()<0.5 and len(ts)>1: del ts[i]
    return ''.join(ts)
def fresh(rnd,prev_lt=None):
    if prev_lt is not None and prev_lt in condL:
        us,ws=condL[prev_lt]; return rnd.choices(us,ws)[0]
    return rnd.choices(units,uw)[0]

class GenD:
    """Zustandsbehafteter Generator, damit Chiffren (Positivkontrollen) Vorschläge ablehnen und neu ziehen können."""
    def __init__(self,seed,q=0.8,mut=0.8,K=10,beta=1.0):
        self.r=random.Random(seed); self.q,self.mut,self.K,self.beta=q,mut,K,beta
        self.words=[]   # Liste (parts, first, last)
    def propose(self):
        r=self.r; W=self.words; prev_lt=W[-1][2] if W else None
        if W and r.random()<self.q:
            cands=W[-self.K:]; ws=[fitw(prev_lt,c[1],self.beta) for c in cands]
            parts=list(r.choices(cands,ws)[0][0])
            if r.random()<self.mut:
                j=r.randrange(len(parts))
                parts[j]=mutate_glyph(parts[j],r) if r.random()<0.5 else fresh(r)
                if not parts[j]: parts[j]=fresh(r)
        else:
            k=r.choices(upk,upv)[0]; parts=[fresh(r,prev_lt)]+[fresh(r) for _ in range(k-1)]
        return parts
    def accept(self,parts):
        w=''.join(parts); ts=TOK.findall(w)
        self.words.append((tuple(parts),ts[0],ts[-1])); return w
    def step(self): return self.accept(self.propose())
def genD_words(n,seed): g=GenD(seed); return [g.step() for _ in range(n)]

class GenD2(GenD):
    """D2 (Plan 2): D + Schübe (Zustand Kopieren/frisch, Wechsel s, Raten q_hi/q_lo) + Randmutation e + Doppelmutation m2
    + Quellenalter lam (Gewicht exp(-lam*Alter)). Mit s=0, q_hi=q_lo=q, e=m2=lam=0 identisch zu D."""
    def __init__(self,seed,q_hi=0.8,q_lo=0.8,s=0.0,mut=0.8,K=10,beta=1.0,e=0.0,m2=0.0,lam=0.0):
        super().__init__(seed,q_hi,mut,K,beta); self.q_hi,self.q_lo,self.s,self.e,self.m2,self.lam=q_hi,q_lo,s,e,m2,lam
        self.state=1
    def _mut(self,parts):
        r=self.r
        if r.random()<self.e and len(parts)>0: j=0 if r.random()<0.5 else len(parts)-1
        else: j=r.randrange(len(parts))
        parts[j]=mutate_glyph(parts[j],r) if r.random()<0.5 else fresh(r)
        if not parts[j]: parts[j]=fresh(r)
    def propose(self):
        r=self.r; W=self.words; prev_lt=W[-1][2] if W else None
        if r.random()<self.s: self.state=1-self.state
        q=self.q_hi if self.state==1 else self.q_lo
        if W and r.random()<q:
            cands=W[-self.K:]; n=len(cands)
            ws=[fitw(prev_lt,c[1],self.beta)*math.exp(-self.lam*(n-1-i)) for i,c in enumerate(cands)]
            parts=list(r.choices(cands,ws)[0][0])
            if r.random()<self.mut:
                self._mut(parts)
                if r.random()<self.m2: self._mut(parts)
        else:
            k=r.choices(upk,upv)[0]; parts=[fresh(r,prev_lt)]+[fresh(r) for _ in range(k-1)]
        return parts

class GenE(GenD2):
    """Modell E (Plan 3): D2 + Häufigkeitsbindung der Kopierquelle: Gewicht *= (n(w)+1)^gamma; Quellen mit n(w) < c nicht kopierbar."""
    def __init__(self,seed,gamma=1.0,c=0,**kw):
        super().__init__(seed,**kw); self.gamma,self.c=gamma,c; self.cnt=Counter()
    def propose(self):
        r=self.r; W=self.words; prev_lt=W[-1][2] if W else None
        if r.random()<self.s: self.state=1-self.state
        q=self.q_hi if self.state==1 else self.q_lo
        if W and r.random()<q:
            cands=[x for x in W[-self.K:] if self.cnt[''.join(x[0])]>=self.c]
            if cands:
                n=len(cands)
                ws=[fitw(prev_lt,x[1],self.beta)*math.exp(-self.lam*(n-1-i))*(self.cnt[''.join(x[0])]+1)**self.gamma for i,x in enumerate(cands)]
                parts=list(r.choices(cands,ws)[0][0])
                if r.random()<self.mut:
                    self._mut(parts)
                    if r.random()<self.m2: self._mut(parts)
                return parts
        k=r.choices(upk,upv)[0]; return [fresh(r,prev_lt)]+[fresh(r) for _ in range(k-1)]
    def accept(self,parts):
        w=super().accept(parts); self.cnt[w]+=1; return w

class GenF(GenD):
    """Modell F (Plan 4): Teilvokabular je Abschnitt aus Zipf-Pool, kein Abschreiben aus dem Wortfenster."""
    def __init__(self,seed,Np=1000,a=1.0,m=10,n=25,r_new=0.6,p=0.8,mut=0.3,beta=1.0):
        super().__init__(seed,0.0,mut,10,beta); R=self.r
        self.pool=[]
        for _ in range(Np):
            k=R.choices(upk,upv)[0]; self.pool.append(tuple(fresh(R) for _ in range(k)))
        self.zw=[(i+1)**(-a) for i in range(Np)]; self.m,self.n,self.r_new,self.p=m,n,r_new,p
        self.sub=self._draw(m); self.i=0
    def _draw(self,k): return [self.r.choices(range(len(self.pool)),self.zw)[0] for _ in range(k)]
    def propose(self):
        R=self.r; W=self.words; prev_lt=W[-1][2] if W else None
        if R.random()<self.p:
            ws=[self.zw[j]*fitw(prev_lt,TOK.findall(self.pool[j][0])[0],self.beta) for j in self.sub]
            parts=list(self.pool[R.choices(self.sub,ws)[0]])
            if R.random()<self.mut:
                j=R.randrange(len(parts)); parts[j]=mutate_glyph(parts[j],R) if R.random()<0.5 else fresh(R)
                if not parts[j]: parts[j]=fresh(R)
            return parts
        k=R.choices(upk,upv)[0]; return [fresh(R,prev_lt)]+[fresh(R) for _ in range(k-1)]
    def accept(self,parts):
        w=super().accept(parts); self.i+=1
        if self.i%self.n==0:
            for j in range(self.m):
                if self.r.random()<self.r_new: self.sub[j]=self._draw(1)[0]
        return w

class GenG(GenD):
    """Modell G (Plan 5): Mischung aus F (Teilvokabular, Anteil pF) und D (Fensterkopie, Anteil q vom Rest), sonst frisch."""
    def __init__(self,seed,pF=0.35,q=0.7,mutD=0.9,K=10,e=0.0,Np=1000,a=1.0,m=20,n=25,r_new=0.6,mutF=0.3,betaF=0.0,beta=1.0):
        super().__init__(seed,q,mutD,K,beta); R=self.r
        self.pool=[]
        for _ in range(Np):
            k=R.choices(upk,upv)[0]; self.pool.append(tuple(fresh(R) for _ in range(k)))
        self.pft=[TOK.findall(p[0])[0] for p in self.pool]
        self.zw=[(i+1)**(-a) for i in range(Np)]
        self.pF,self.e,self.m,self.n,self.r_new,self.mutF,self.betaF=pF,e,m,n,r_new,mutF,betaF
        self.sub=[R.choices(range(Np),self.zw)[0] for _ in range(m)]; self.i=0
    def _mut(self,parts):
        R=self.r
        if R.random()<self.e and len(parts)>0: j=0 if R.random()<0.5 else len(parts)-1
        else: j=R.randrange(len(parts))
        parts[j]=mutate_glyph(parts[j],R) if R.random()<0.5 else fresh(R)
        if not parts[j]: parts[j]=fresh(R)
    def propose(self):
        R=self.r; W=self.words; prev_lt=W[-1][2] if W else None
        u=R.random()
        if u<self.pF:
            ws=[self.zw[j]*(fitw(prev_lt,self.pft[j],self.betaF) if self.betaF>0 else 1.0) for j in self.sub]
            parts=list(self.pool[R.choices(self.sub,ws)[0]])
            if R.random()<self.mutF: self._mut(parts)
            return parts
        if W and R.random()<self.q:
            cands=W[-self.K:]; ws=[fitw(prev_lt,c[1],self.beta) for c in cands]
            parts=list(R.choices(cands,ws)[0][0])
            if R.random()<self.mut: self._mut(parts)
            return parts
        k=R.choices(upk,upv)[0]; return [fresh(R,prev_lt)]+[fresh(R) for _ in range(k-1)]
    def accept(self,parts):
        w=super().accept(parts); self.i+=1
        if self.i%self.n==0:
            for j in range(self.m):
                if self.r.random()<self.r_new: self.sub[j]=self.r.choices(range(len(self.pool)),self.zw)[0]
        return w

# Kanalsuche 5 (nachträglich gelockerte Null, siehe ERGEBNIS6/PLAN5-Nachtrag): stabiler Pareto-Punkt der Feinsuche,
# 3 Saaten: Abstand 10,6 / Folge-Verlust 13,1 / h2/h1 0,601.
GPAR=dict(pF=0.2,q=0.9,mutD=0.9,K=30,e=0.5,Np=1000,a=0.7,m=30,n=15,r_new=0.3,mutF=0.3,betaF=1.0)
def genG_words(n,seed): g=GenG(seed,**GPAR); return [g.step() for _ in range(n)]

# Plan 7 (Kanalsuche B): Teiltext nach Currier-Sprache (KS_SUBL=A|B), G-Parameter aus Datei (KS_GPARFILE, von k7_kalib geschrieben).
def voynich_sub(L=None):
    L=L or os.environ['KS_SUBL']; out=[dict(p) for p in voynich() if p['L']==L]
    for i,p in enumerate(out): p['_i']=i          # Seitenindex im Teiltext (für ungerade/gerade-Split)
    return out
def gpar_sub():
    import json; return json.load(open(os.environ['KS_GPARFILE']))
def genGsub_words(n,seed): g=GenG(seed,**gpar_sub()); return [g.step() for _ in range(n)]

# Plan 8: Bauinventar nur aus einem Teiltext (KS_INV=A|B). Zerlegung wie alt/s2.py, Slot-Grammatik (rank, slots) bleibt vom Gesamttext.
def _runs(w):
    ts=TOK.findall(w)
    if not ts or not all(t in rank for t in ts): return None
    out=[[ts[0]]]
    for a,b in zip(ts,ts[1:]):
        if rank[b]>rank[a]: out[-1].append(b)
        else: out.append([b])
    return [''.join(r) for r in out]
def set_inventory(L):
    global R,inv,units,uw,upw,upk,upv,stream,cond,condL,FIT
    ws=[w for p in voynich() if p['L']==L for l in p['lines'] for w in l]
    R=[r for r in map(_runs,ws) if r]
    inv=Counter(x for r in R for x in r); units=list(inv); uw=[inv[u] for u in units]
    upw=Counter(len(r) for r in R); upk=list(upw); upv=[upw[k] for k in upk]
    stream=[x for r in R for x in r]
    cond=defaultdict(Counter)
    for a,b in zip(stream,stream[1:]): cond[lastT(a)][b]+=1
    condL={k:(list(c),list(c.values())) for k,c in cond.items()}
    FIT={}
    for lt,c in cond.items():
        tot=sum(c.values()); f=Counter()
        for u,v in c.items(): f[firstT(u)]+=v
        FIT[lt]={k:v/tot for k,v in f.items()}
if os.environ.get('KS_INV'): set_inventory(os.environ['KS_INV'])
