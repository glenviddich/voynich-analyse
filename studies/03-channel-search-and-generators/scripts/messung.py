"""Prüfstand M1–M3 (Testplan Abschnitt 5).
M1: I_k = MI(s_t, s_t+k) innerhalb der Seite minus Mittel aus seiteninternen Mischungen; S1 = Summe k=2..6.
M2: Sukhotin-Zweiteilung, S2 = Anteil gemischter Nachbarpaare minus Erwartung bei seiteninterner Mischung (analytisch).
M3: Inventar, h1, h2/h1, h3/h2 (bedingte Entropien, Folge über Seiten verkettet)."""
import numpy as np
from collections import Counter
def encode(seqs,minshare=0.005):
    if seqs and isinstance(seqs[0],np.ndarray):
        allx=np.concatenate(seqs) if seqs else np.zeros(0,np.int64)
        u,cnt=np.unique(allx,return_counts=True); n=cnt.sum()
        order=np.argsort(-cnt); keepm=cnt[order]/max(n,1)>=minshare; keep=u[order][keepm]; R=len(keep)
        mp=np.full(int(u.max())+1 if len(u) else 1,R,np.int64); mp[keep]=np.arange(R)
        has_rest=bool((~keepm).any())
        return [mp[s] for s in seqs],R+(1 if has_rest else 0),list(keep)
    c=Counter(x for s in seqs for x in s); n=sum(c.values())
    keep=[k for k,v in c.most_common() if v/n>=minshare]; idx={k:i for i,k in enumerate(keep)}; R=len(keep)
    has_rest=any(v/n<minshare for v in c.values())
    codes=[np.array([idx.get(x,R) for x in s],dtype=np.int64) for s in seqs]
    return codes,R+(1 if has_rest else 0),keep
def _flat(codes):
    x=np.concatenate([c for c in codes]) if codes else np.zeros(0,np.int64)
    pid=np.concatenate([np.full(len(c),i) for i,c in enumerate(codes)]) if codes else np.zeros(0,np.int64)
    return x,pid
def _mi(a,b,n):
    if len(a)==0: return 0.0
    j=np.bincount(a*n+b,minlength=n*n).astype(float); N=j.sum()
    pa=np.bincount(a,minlength=n)/N; pb=np.bincount(b,minlength=n)/N; pj=j/N
    nz=pj>0; ia=np.repeat(np.arange(n),n)[nz]; ib=np.tile(np.arange(n),n)[nz]
    return float((pj[nz]*np.log2(pj[nz]/(pa[ia]*pb[ib]))).sum())
def lagmi(x,pid,n,K=8):
    out=[]
    for k in range(1,K+1):
        ok=pid[:-k]==pid[k:]; out.append(_mi(x[:-k][ok],x[k:][ok],n))
    return np.array(out)
def shuffle_within(x,pid,rng):
    o=np.lexsort((rng.random(len(x)),pid)); return x[o]
def m1(codes,n,nsh=100,seed=0,K=8):
    x,pid=_flat(codes); rng=np.random.default_rng(seed)
    real=lagmi(x,pid,n,K)
    sh=np.mean([lagmi(shuffle_within(x,pid,rng),pid,n,K) for _ in range(nsh)],axis=0) if nsh else np.zeros(K)
    I=real-sh
    return dict(I=I,S1=float(I[1:6].sum()),I1=float(I[0]),base=sh)
def sukhotin(codes,n):
    M=np.zeros((n,n))
    for c in codes:
        if len(c)>1: np.add.at(M,(c[:-1],c[1:]),1)
    M=M+M.T; np.fill_diagonal(M,0)
    r=M.sum(1).copy(); V=np.zeros(n,bool)
    while True:
        cand=np.where(~V)[0]
        if len(cand)==0: break
        i=cand[np.argmax(r[cand])]
        if r[i]<=0: break
        V[i]=True; r=r-2*M[:,i]
    return V
def m2(codes,n):
    if n<2: return dict(S2=0.0,vow=[])
    V=sukhotin(codes,n); mixed=0; exp=0.0; tot=0
    for c in codes:
        L=len(c)
        if L<2: continue
        v=V[c]; mixed+=int((v[:-1]!=v[1:]).sum()); m=int(v.sum())
        exp+=2*m*(L-m)/L; tot+=L-1   # (L-1)*2m(L-m)/(L(L-1))
    if tot==0: return dict(S2=0.0,vow=list(np.where(V)[0]))
    return dict(S2=(mixed-exp)/tot,vow=list(np.where(V)[0]))
def m3(codes,n):
    x=np.concatenate(codes) if codes else np.zeros(0,int)
    def H(c): p=np.array(list(c.values()),float); p/=p.sum(); return float(-(p*np.log2(p)).sum())
    if len(x)<4: return dict(inv=n,h1=0,r21=0,r32=0)
    c1=Counter(x.tolist()); c2=Counter(zip(x[:-1].tolist(),x[1:].tolist())); c3=Counter(zip(x[:-2].tolist(),x[1:-1].tolist(),x[2:].tolist()))
    h1=H(c1); h2=H(c2)-h1; h3=H(c3)-H(c2)
    return dict(inv=n,h1=h1,r21=h2/h1 if h1 else 0,r32=h3/h2 if h2 else 0)
def measure(seqs,nsh=100,seed=0,full=True):
    codes,n,keep=encode(seqs)
    r=m1(codes,n,nsh,seed); r.update(m2(codes,n)); r['n']=n; r['len']=int(sum(len(c) for c in codes))
    if full: r.update(m3(codes,n))
    return r
