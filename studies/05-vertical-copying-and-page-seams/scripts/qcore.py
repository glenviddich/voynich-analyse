"""Quellenkarte, Kern (Teil A): Paarzählung Zielwort x Quellwort nach (Δz, Δx) mit Nullmodellen N-pos und N-seite.
Korpus = Liste Zeilen dict(page, ln (Index der Fließtextzeile auf der Seite), H, L, I, Q, B, F, role (0 Absatzanfang / 1 Folgezeile),
 gap, words=[(toks|None, xphys, xidx, xright)]). Ähnlich = Token-Editdistanz <= 1 (beide >= 2 Token); identisch / genau 1 getrennt.
Zählung je Zielseite -> Bootstrap über Seiten. Δz = 1..8 (senkrecht), Δz = 0 waagerecht nach Wortabstand d = 1..10 und Δx (nur links).
Paarklasse c: 0 = Quelle im selben Absatz, 1 = dazwischen beginnt ein Absatz (A6)."""
import numpy as np, random
from collections import defaultdict
DZ=8; OFF=64; NB=2*OFF+1; DMAX=10
COORDS=('xphys','xidx','xright')

def lev_class_matrix(types):
    """types: Liste Token-Tupel -> int8-Matrix 2 identisch, 1 Abstand genau 1, 0 sonst (Index über Löschungs-/Platzhalter-Schlüssel)."""
    idx={t:i for i,t in enumerate(types)}; n=len(types)
    M=np.zeros((n+1,n+1),np.int8)            # letzte Zeile/Spalte = ungültig
    np.fill_diagonal(M[:n,:n],2)
    sub=defaultdict(list)
    for t,i in idx.items():
        for k in range(len(t)): sub[(len(t),k,t[:k]+t[k+1:])].append(i)
    for g in sub.values():
        if len(g)>1:
            for a in g:
                for b in g:
                    if a!=b: M[a,b]=1
    for t,i in idx.items():                   # Einfügung/Löschung: t ohne Position k ist selbst ein Typ
        for k in range(len(t)):
            u=t[:k]+t[k+1:]
            j=idx.get(u)
            if j is not None: M[i,j]=1; M[j,i]=1
    return M

class Corpus:
    def __init__(self,lines,use_gap=False):
        self.all=lines
        self.lines=[l for l in lines if use_gap or not l['gap']]
        L=self.lines; n=len(L)
        types=sorted({w[0] for l in L for w in l['words'] if w[0]})
        self.M=lev_class_matrix(types); tid={t:i for i,t in enumerate(types)}; inv=len(types)
        W=max(len(l['words']) for l in L)
        self.T=np.full((n,W),inv,np.int32); self.X={c:np.zeros((n,W),np.int32) for c in COORDS}
        for i,l in enumerate(L):
            for j,w in enumerate(l['words']):
                if w[0]: self.T[i,j]=tid[w[0]]
                self.X['xphys'][i,j]=w[1]; self.X['xidx'][i,j]=w[2]; self.X['xright'][i,j]=w[3]
        self.valid=self.T!=inv
        pages=sorted({l['page'] for l in L}); self.pages=pages; pid={p:i for i,p in enumerate(pages)}
        self.pid=np.array([pid[l['page']] for l in L])
        # Paare (Ziel, Quelle, Δz, Klasse) innerhalb der Seite
        pos={(l['page'],l['ln']):i for i,l in enumerate(L)}
        pstart=defaultdict(set)
        for l in lines:
            if l['role']==0: pstart[l['page']].add(l['ln'])
        tg,sr,dz,cl=[],[],[],[]
        for i,l in enumerate(L):
            tg.append(i);sr.append(i);dz.append(0);cl.append(0)      # Δz=0: gleiche Zeile (nur Δx<0 auswerten)
            for d in range(1,DZ+1):
                j=pos.get((l['page'],l['ln']-d))
                if j is None: continue
                c=int(any((l['ln']-k) in pstart[l['page']] for k in range(0,d)))
                tg.append(i);sr.append(j);dz.append(d);cl.append(c)
        self.tg=np.array(tg);self.sr=np.array(sr);self.dz=np.array(dz);self.cl=np.array(cl)
        # Pools für N-pos: gleiche Hand, Currier, Rolle; andere Seite
        key=lambda l:(l['H'],l['L'],l['role'])
        pool=defaultdict(list)
        for i,l in enumerate(L): pool[key(l)].append(i)
        self.pool={k:np.array(v) for k,v in pool.items()}
        self.key=[key(l) for l in L]
        # Pools für N-seite: gleiche Seite, Abstand > 8
        self.ln=np.array([l['ln'] for l in L])
        bypage=defaultdict(list)
        for i,l in enumerate(L): bypage[l['page']].append(i)
        self.bypage={p:np.array(v) for p,v in bypage.items()}
        self.P=len(pages)

    def _acc(self,tg,sr,dz,cl,out,coords=COORDS):
        """vertikale Zählung: out[coord] Array [Seite, Δz, Klasse, Δx-Bin, 3] (Paare, identisch, genau1)"""
        B=4096
        for a in range(0,len(tg),B):
            t=tg[a:a+B]; s=sr[a:a+B]
            Tt=self.T[t][:,:,None]; Ts=self.T[s][:,None,:]
            sim=self.M[Tt,Ts]
            ok=self.valid[t][:,:,None]&self.valid[s][:,None,:]
            base=((self.pid[t]*(DZ+1)+dz[a:a+B])*2+cl[a:a+B])[:,None,None]
            for c in coords:
                dx=np.clip(self.X[c][s][:,None,:]-self.X[c][t][:,:,None],-OFF,OFF)+OFF
                k=(base*NB+dx)[ok]; sv=sim[ok]
                n=self.P*(DZ+1)*2*NB
                out[c][...,0]+=np.bincount(k,minlength=n).reshape(out[c].shape[:-1])
                out[c][...,1]+=np.bincount(k,weights=(sv==2),minlength=n).reshape(out[c].shape[:-1])
                out[c][...,2]+=np.bincount(k,weights=(sv==1),minlength=n).reshape(out[c].shape[:-1])

    def _acc_h(self,tg,sr,out):
        """waagerecht: Ziel Wort i in Zeile tg, Quelle Wort i-d in Zeile sr (sr=tg real, sonst Ersatzzeile). out [Seite, d, 3]"""
        Wn=self.T.shape[1]
        for d in range(1,DMAX+1):
            Tt=self.T[tg][:,d:]; Ts=self.T[sr][:,:Wn-d]
            ok=self.valid[tg][:,d:]&self.valid[sr][:,:Wn-d]
            sim=self.M[Tt,Ts]
            pg=np.broadcast_to(self.pid[tg][:,None],ok.shape)[ok]; sv=sim[ok]
            out[:,d,0]+=np.bincount(pg,minlength=self.P); out[:,d,1]+=np.bincount(pg,weights=(sv==2),minlength=self.P)
            out[:,d,2]+=np.bincount(pg,weights=(sv==1),minlength=self.P)

    def empty(self): return {c:np.zeros((self.P,DZ+1,2,NB,3)) for c in COORDS}

    def real(self):
        o=self.empty(); self._acc(self.tg,self.sr,self.dz,self.cl,o)
        h=np.zeros((self.P,DMAX+1,3)); ix=np.arange(len(self.lines)); self._acc_h(ix,ix,h)
        return o,h

    def draw_pos(self,src,tgt,rng):
        """je Paar Ersatzquelle: Zeile gleicher Rolle/Hand/Currier von anderer Seite"""
        out=np.empty_like(src)
        for i,(s,t) in enumerate(zip(src,tgt)):
            p=self.pool[self.key[s]]
            for _ in range(20):
                r=p[rng.integers(len(p))]
                if self.pid[r]!=self.pid[t]: break
            out[i]=r
        return out

    def null_pos(self,ndraw=200,seed=1):
        rng=np.random.default_rng(seed); o=self.empty(); h=np.zeros((self.P,DMAX+1,3))
        ix=np.arange(len(self.lines))
        # Vorab je Paar Pool-Arrays für Vektorisierung
        keys=sorted(self.pool,key=str); kid={k:i for i,k in enumerate(keys)}
        ks=np.array([kid[self.key[s]] for s in self.sr]); kt=np.array([kid[self.key[i]] for i in ix])
        def vdraw(kk,tg):
            r=np.empty(len(kk),np.int64)
            for k in np.unique(kk):
                m=np.where(kk==k)[0]; p=self.pool[keys[k]]; rr=p[rng.integers(len(p),size=len(m))]
                for _ in range(20):
                    bad=self.pid[rr]==self.pid[tg[m]]
                    if not bad.any(): break
                    rr[bad]=p[rng.integers(len(p),size=bad.sum())]
                r[m]=rr
            return r
        for _ in range(ndraw):
            s2=vdraw(ks,self.tg); self._acc(self.tg,s2,self.dz,self.cl,o)
            s3=vdraw(kt,ix); self._acc_h(ix,s3,h)
        return o,h

    def null_seite(self,ndraw=200,seed=2):
        rng=np.random.default_rng(seed); o=self.empty()
        cand=[]
        for t in self.tg:
            p=self.bypage[self.lines[t]['page']]; c=p[np.abs(self.ln[p]-self.ln[t])>8]; cand.append(c)
        okm=np.array([len(c)>0 for c in cand])
        tg=self.tg[okm]; dz=self.dz[okm]; cl=self.cl[okm]; cand=[c for c in cand if len(c)]
        for _ in range(ndraw):
            s2=np.array([c[rng.integers(len(c))] for c in cand]); self._acc(tg,s2,dz,cl,o,coords=('xphys',))
        return o,okm

# ---------- Auswertung ----------
def binmask(coord,lo,hi):
    """Bins mit lo <= |Δx| <= hi"""
    v=np.abs(np.arange(NB)-OFF); return (v>=lo)&(v<=hi)
NEAR={'xphys':(0,3),'xright':(0,3),'xidx':(0,0)}
FAR={'xphys':(13,30),'xright':(13,30),'xidx':(3,6)}
def rate(a,sel=(1,2)):
    """a [...,3] -> (ähnlich, Paare)"""
    return sum(a[...,k] for k in sel),a[...,0]
def E_of(R,N,pages,dzs,cls,mask,sel=(1,2),nd=1.0):
    r=R[pages][:,dzs][:,:,cls][...,mask,:].sum(axis=(0,1,2,3)); n=N[pages][:,dzs][:,:,cls][...,mask,:].sum(axis=(0,1,2,3))
    rr=sum(r[k] for k in sel)/max(r[0],1); rn=sum(n[k] for k in sel)/max(n[0],1)
    return rr/rn if rn>0 else np.nan, rr, rn, r[0]
def V_boot(R,N,coord,pages=None,dz=1,cls=(0,),nb=1000,seed=7,sel=(1,2)):
    P=R.shape[0]; pages=np.arange(P) if pages is None else np.asarray(pages)
    mn=binmask(coord,*NEAR[coord]); mf=binmask(coord,*FAR[coord])
    def V(pg):
        en=E_of(R,N,pg,[dz],list(cls),mn,sel)[0]; ef=E_of(R,N,pg,[dz],list(cls),mf,sel)[0]; return en/ef,en,ef
    v,en,ef=V(pages)
    rng=np.random.default_rng(seed); bs=[V(rng.choice(pages,len(pages)))[0] for _ in range(nb)]
    lo,hi=np.nanpercentile(bs,[2.5,97.5]); return dict(V=v,lo=lo,hi=hi,En=en,Ef=ef)
