"""Test Q: Unterstreuung von Merkmalen je Zeile (Vers/Formular/Quote). Env KS_ZL, KS_BIB."""
import json,os,re,sys
import numpy as np, zz
from collections import defaultdict
TOK=zz.TOK
def feats(voy_vocab,ws_units):
    pass
def run(lines,vocab,nn=1000,seed=1,plant=None):
    """lines: Liste (seite, [woerter als Einheitenlisten]); Null: Binnenwoerter innerhalb der Seite gemischt."""
    rng=np.random.default_rng(seed); names=[f'{a}{g}' for g in vocab for a in('^','$','*')]; ix={n:i for i,n in enumerate(names)}
    W=[];L=[];P=[]
    for li,(pg,ws) in enumerate(lines):
        for w in ws[1:-1]:
            v=np.zeros(len(names),np.float32)
            if w[0] in vocab: v[ix['^'+w[0]]]=1
            if w[-1] in vocab: v[ix['$'+w[-1]]]=1
            for g in set(w):
                if g in vocab: v[ix['*'+g]]=1
            W.append(v);L.append(li);P.append(pg)
    W=np.array(W);L=np.array(L);P=np.array(P)
    if plant is not None:   # Positivkontrolle: in 30 % der Zeilen genau 1 Merkmalstraeger
        k=ix[plant]
        for li in range(len(lines)):
            if rng.random()<.3:
                m=np.flatnonzero(L==li)
                if len(m): W[m,k]=0; W[rng.choice(m),k]=1
    n=np.bincount(L,minlength=len(lines)); 
    def stat(W):
        C=np.zeros((len(lines),W.shape[1]),np.float32); np.add.at(C,L,W); return C
    # Seitenerwartung p_seite*n; Pruefgroesse = Summe (C-E)^2
    pu=np.unique(P,return_inverse=True)[1]; pm=np.zeros((pu.max()+1,W.shape[1])); np.add.at(pm,pu,W); pm/=np.bincount(pu)[:,None]
    E=np.zeros((len(lines),W.shape[1])); fl=np.zeros(len(lines),int); fl[L]=pu; E=pm[fl]*n[:,None]
    S=lambda W:((stat(W)-E)**2).sum(0)
    o=S(W); nul=[]
    groups=[np.flatnonzero(pu==k) for k in range(pu.max()+1)]
    for _ in range(nn):
        pi=np.arange(len(W))
        for g in groups: pi[g]=rng.permutation(g)
        nul.append(S(W[pi]))
    nul=np.array(nul); mu=nul.mean(0); sd=nul.std(0)+1e-9; tot=W.sum(0); ok=tot>=200
    z=(o-mu)/sd; zn=(nul-mu)/sd; mn=zn[:,ok].min(1); mx=zn[:,ok].max(1)
    r=[dict(m=names[i],n=int(tot[i]),verh=float(o[i]/mu[i]),z=float(z[i]),p_unter=float((1+(mn<=z[i]).sum())/(nn+1)),p_ueber=float((1+(mx>=z[i]).sum())/(nn+1))) for i in np.flatnonzero(ok)]
    return sorted(r,key=lambda x:x['z'])
def voy(sel=lambda d:True):
    return [(d['page'],[TOK.findall(w) for w in d['ws']]) for d in zz.lines() if d['pos']>=1 and not d['last'] and not d['gap'] and len(d['ws'])>=5 and sel(d)]
def vocab(lines): 
    from collections import Counter
    c=Counter(g for _,ws in lines for w in ws for g in w); return [g for g,k in c.items() if k>=200]
def breite(L,lines):
    """Bibeltext auf Voynichs Zeilenbreite (Glyphen+Leerraum) umbrochen = Breitenzwang."""
    t=open(os.path.join(os.environ['KS_BIB'],L+'.xml'),encoding='utf-8',errors='replace').read(); t=' '.join(re.findall(r'<seg[^>]*>([^<]*)',t))
    ws=re.findall(r'[^\W\d_]+',t.lower()); i=0; out=[]
    for pg,l in lines:
        b=sum(len(w)+1 for w in l); s=0; z=[]
        while s+len(ws[i])/2<b: z.append(list(ws[i])); s+=len(ws[i])+1; i+=1
        out.append((pg,z))
    return out
if __name__=='__main__':
    V=voy(); res={}
    from concurrent.futures import ProcessPoolExecutor as X
    jobs=dict(voynich=(V,None),A=(voy(lambda d:d['L']=='A'),None),B=(voy(lambda d:d['L']=='B'),None),latein_breite=(breite('Latin',V),None),deutsch_breite=(breite('German',V),None),pk_k=(V,'*k'),pk_l=(V,'$l'))
    with X(4) as ex:
        f={k:ex.submit(run,l,vocab(l),400,1,p) for k,(l,p) in jobs.items()}
        for k,x in f.items():
            r=x.result(); res[k]=r; print(k,len(jobs[k][0]),'Zeilen; UNTER:',[(d['m'],d['n'],round(d['verh'],3),round(d['z'],1),round(d['p_unter'],4)) for d in r[:6]]); print('   UEBER:',[(d['m'],d['n'],round(d['verh'],3),round(d['z'],1),round(d['p_ueber'],4)) for d in r[-5:]],flush=True)
    json.dump(res,open('../data/q.json','w'),indent=1)
