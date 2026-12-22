"""Test W: Wortpaar-Gedaechtnis ueber weite Distanz (Plan ../PLAN.md).
Env: KS_ZL, KS_BIB, KS_ALT, KS_SKRIPTE, CH_SKRIPTE, WGUT (Ordner mit g49513.txt, g16439.txt). Aufruf: w_paare.py TEILLISTE NULLLAEUFE AUSGABE"""
import os,sys,re,json,random
import numpy as np
from collections import Counter
from multiprocessing import Pool
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import zz
TOK=zz.TOK
def pages():
    out=[];
    for d in zz.lines():
        if not out or out[-1]['page']!=d['page']: out.append(dict(page=d['page'],H=d['H'],L=d['L'],Q=d['Q'],I=d['I'],ws=[]))
        out[-1]['ws']+=d['ws']
    return [p for p in out if len(p['ws'])>=40]
PG=pages(); N=len(PG); LEN=[len(p['ws']) for p in PG]
# Bloecke: bis zu 6 Folgeseiten gleicher Hand x Kapitel
BL=[];b=-1;n=0
for i,p in enumerate(PG):
    if i==0 or (p['H'],p['I'])!=(PG[i-1]['H'],PG[i-1]['I']) or n==6: b+=1;n=0
    BL.append(b);n+=1
BL=np.array(BL); IX=np.arange(N)
FAR=(np.abs(IX[:,None]-IX[None,:])>=8)&(BL[:,None]!=BL[None,:]); FAR=np.triu(FAR,1)
LA=np.array([p['L'] for p in PG])
def units(w,voy): return TOK.findall(w) if voy else list(w)
def kl(w,voy,streng):
    u=units(w,voy); n=len(u); lb=0 if n<=3 else 1 if n<=5 else 2
    return (tuple(u[:2]),tuple(u[-2:])) if streng else (u[0],u[-1],lb)
def test(pws,voy,streng,nn,seed=1,maxdf=None):
    rng=np.random.default_rng(seed)
    df=Counter(w for ws in pws for w in set(ws)); types=sorted(w for w,c in df.items() if c>=2 and (maxdf is None or c<=maxdf)); ti={w:i for i,w in enumerate(types)}
    cm={};cl=np.array([cm.setdefault(kl(w,voy,streng),len(cm)) for w in types])
    M=np.zeros((N,len(types)),bool)
    for i,ws in enumerate(pws):
        for w in set(ws):
            if w in ti: M[i,ti[w]]=1
    # Pruefgroesse W2: nur Wortpaare, die kein einziges Glyph-Bigramm (samt Wortanfang/-ende) teilen
    bg={};R=[]
    for i,w in enumerate(types):
        u=['^']+units(w,voy)+['$']
        for x in set(zip(u,u[1:])): R.append((i,bg.setdefault(x,len(bg))))
    B=np.zeros((len(types),len(bg)),np.float32); B[tuple(np.array(R).T)]=1
    D=(B@B.T==0).astype(np.float32)
    masks={'alle':np.ones(N,bool),'A':LA=='A','B':LA=='B'}
    ni,nj=np.nonzero(np.triu(~(FAR|FAR.T),1))
    def T(M):
        o=[]
        for m in masks.values():
            F=M[m].astype(np.float32); G=F.T@F; k=m[ni]&m[nj]; C=(M[ni[k]]&M[nj[k]]).astype(np.float32)
            o.append(float(((((G*G-G)/2)-C.T@C)*D).sum()/2))
        return o
    obs=T(M); pairs=[(i,j) for i in range(N) for j in range(i+1,min(N,i+6)) if BL[i]==BL[j]]
    moved=[0]
    def sweep():
        for k in rng.permutation(len(pairs)):
            p,q=pairs[k]; idx=np.flatnonzero(M[p]^M[q])
            if len(idx)<2: continue
            c=cl[idx]; a=M[p,idx]
            o1=np.argsort(c+rng.random(len(idx))); o2=np.argsort(c,kind='stable')
            M[p,idx[o1]]=a[o2]; M[q,idx]=~M[p,idx]
    M0=M.copy()
    for _ in range(8): sweep()
    nul=[]
    for _ in range(nn): sweep(); nul.append(T(M))
    beweg=float((M0&~M).sum()/M0.sum())
    nul=np.array(nul); r={'typen':len(types),'klassen':len(cm),'bewegt':beweg}
    for j,k in enumerate(masks):
        x=nul[:,j]; r[k]=dict(T=obs[j],verh=obs[j]/x.mean(),z=(obs[j]-x.mean())/x.std(),p=float((1+(x>=obs[j]).sum())/(nn+1)))
    return r
def cut(ws):
    out=[];i=0
    for n in LEN: out.append(ws[i:i+n]); i+=n
    assert len(out[-1])==LEN[-1],len(ws); return out
def bib(L,start=0):
    t=open(os.path.join(os.environ['KS_BIB'],L+'.xml'),encoding='utf-8',errors='replace').read(); t=' '.join(re.findall(r'<seg[^>]*>([^<]*)',t))
    return re.findall(r'[^\W\d_]+',t.lower())[start:]
def gut(f,a):
    t=open(os.path.join(os.environ['WGUT'],f),encoding='utf-8').read(); return re.findall(r'[^\W\d_]+',t[t.find(a):].lower())
def verschreib(ws,q,seed):
    r=random.Random(seed); ab=list(''.join(ws[:20000])); out=[]
    for w in ws:
        if r.random()<q:
            i=r.randrange(len(w)); o=r.random()
            w=w[:i]+r.choice(ab)+w[i+(o<.6):] if o<.8 or len(w)<2 else w[:i]+w[i+1:]
        out.append(w)
    return out
def gen(name,seed):
    for v in ('KS_SKRIPTE','CH_SKRIPTE'): sys.path.insert(0,os.environ[v])
    import basis
    P=basis.voynich(); need=sum(LEN); w=[];s=0
    while len(w)<need:
        if name=='H5':
            import genh4
            par=[x for x in json.load(open(os.environ['H5_JSON'])) if x['par']['lam']==0.3 and x['par']['n_tail']==1000][0]['par']
            w+=genh4.GenH4(seed+s,**par).page_words(P)
        else:
            import run_ct as R; w+=R.gen('D',seed+s)
        s+=100
    return cut(w[:need])
def text(name):
    if name=='Voynich': return [p['ws'] for p in PG],True
    m=name.split('|')
    if len(m)>1 and m[1][0]=='h':      # Wortcode mit k Homophonen: jedes Klartextwort hat k feste Schreibungen, zufaellig gewaehlt
        import random as _r; r=_r.Random(5); k=int(m[1][1:]); base,_=text(m[0]); V=[w for p in PG for w in p['ws']]; code={}
        used=set(); pool=sorted(set(V)); r.shuffle(pool)
        def neu():
            while True:
                if pool: c=pool.pop()
                else:
                    a,b=r.choice(V),r.choice(V); c=a[:r.randint(1,len(a))]+b[-r.randint(1,len(b)):]
                if c not in used: used.add(c); return c
        return [[r.choice(code.setdefault(w,[neu() for _ in range(k)]) if w not in code else code[w]) for w in p] for p in base],True
    if len(m)>1 and m[1].startswith('naibbe'):   # naibbe[78][:Verschreiberanteil]
        fq=float(m[1].partition(':')[2] or 0); dk=78 if '78' in m[1] else 52    # Naibbe-Chiffre (Studie 12) ueber fortlaufendem Klartext
        sys.path.insert(0,os.environ['CH_SKRIPTE']); import naibbe
        base=gut('g16439.txt','CONDITUM PARADOXUM') if m[0]=='Apicius' else gut('g49513.txt','AMARA DULCIS') if m[0]=='Culpeper' else bib(m[0].partition('+')[0],int(m[0].partition('+')[2] or 0))
        c=naibbe.ciphertext(base[:60000],sum(LEN),seed=3,deck=dk)
        if len(c)<sum(LEN): c=c+c[:sum(LEN)-len(c)]
        if fq:
            r=random.Random(8); gl=[x for y in c[:5000] for x in TOK.findall(y)]
            def f(x):
                u=TOK.findall(x); u[r.randrange(len(u))]=r.choice(gl); return ''.join(u)
            c=[f(x) if r.random()<fq else x for x in c]
        return cut(c),True
    q=float(m[1]) if len(m)>1 else 0
    if m[0].startswith('Culpeper'): ws=gut('g49513.txt','AMARA DULCIS')[int((m[0][8:] or 0)):]
    elif m[0]=='Apicius': ws=gut('g16439.txt','CONDITUM PARADOXUM'); ws=ws+ws[:4000]
    elif m[0][:2] in('D:','H5'): return gen(m[0].split(':')[0],int(m[0].split(':')[1])),True
    else: L,_,s=m[0].partition('+'); ws=bib(L,int(s or 0))
    if q: ws=verschreib(ws,q,7)
    return cut(ws[:sum(LEN)]),False
def job(a):
    name,streng,nn=a; name,_,sd=name.partition('#')
    try:
        t,v=text(name); r=test(t,v,streng,nn,seed=int(sd or 1),maxdf=int(os.environ.get('W_MAXDF','22')))
    except Exception as e: r=dict(fehler=repr(e))
    return dict(name=name,saat=sd,streng=streng,nn=nn,**r)
if __name__=='__main__':
    names=sys.argv[1].split(','); nn=int(sys.argv[2]); res=[]
    print('Seiten',N,'Bloecke',BL.max()+1,'Woerter',sum(LEN),flush=True)
    with Pool(4) as p:
        for r in p.imap_unordered(job,[(n,s,nn) for n in names for s in ((False,) if os.environ.get('W_NORMAL') else (False,True))]):
            res.append(r); print(r['name'],'streng' if r['streng'] else 'normal',r.get('fehler') or ' '.join(f"{k}: x{r[k]['verh']:.3f} z{r[k]['z']:.1f} p{r[k]['p']:.4f}" for k in('alle','A','B')),'bewegt %.2f'%r.get('bewegt',0),flush=True)
            json.dump(res,open(sys.argv[3],'w'),indent=1)
