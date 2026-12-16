"""Ous Generatoren L0–L5, L8–L8d nachgebaut nach yangou2012/voynich_stt src/03a + 03d (Logik und Saaten wie dort).
L6/L7 (neuronal) in gen_ou_neural.py. Eingabe: Wortliste + Records (mit 'section') des jeweiligen Korpus."""
import random
from collections import Counter,defaultdict
import numpy as np
SECTION_ORDER=['Herbal','Astronomical','Biological','Pharmaceutical','Recipes']

def L0(words,R):
    rng=random.Random(42); vocab=sorted(set(words)); N=len(words)
    return [[rng.choice(vocab) for _ in range(N)] for _ in range(R)]
def L1(words,R):
    N=len(words); f=Counter(words); vu,pu=zip(*[(w,c/N) for w,c in f.most_common()]); pu=np.array(pu); pu/=pu.sum()
    np.random.seed(42); out=[]
    for _ in range(R):
        idx=np.random.choice(len(vu),size=N,p=pu); out.append([vu[i] for i in idx])
    return out
def L2(words,R):
    fr=Counter()
    for w in words:
        for n in range(2,min(4+1,len(w)+1)):
            for i in range(len(w)-n+1): fr[w[i:i+n]]+=1
    syl=[f for f,_ in fr.most_common(200)]; N=len(words); out=[]
    for ri in range(R):
        r=random.Random(ri); c=[]
        while len(c)<N:
            n=r.randint(1,3); w=''.join(r.choice(syl) for _ in range(n))
            if 2<=len(w)<=12: c.append(w)
        out.append(c[:N])
    return out
def _char_model(words,order):
    s=' '.join(words); m=defaultdict(Counter)
    for i in range(order,len(s)): m[s[i-order:i]][s[i]]+=1
    return {k:(list(c.keys()),np.array(list(c.values()),float)/sum(c.values())) for k,c in m.items()}
def L3(words,R,order):
    """wie Ou sample_char_markov; schneller: Ziehung per kumulierter Verteilung statt np.random.choice(p) – gleiche Verteilung, andere Zufallsfolge."""
    m=_char_model(words,order); s=' '.join(words); seed=s[:max(order,10)]; vc=sorted(set(s)); N=len(words); out=[]
    cum={k:(ch,np.cumsum(p)) for k,(ch,p) in m.items()}
    for ri in range(R):
        rs=np.random.RandomState(100+order*100+ri); seq=list(seed[:order]); wo=[]; cur=[]; it=0
        U=rs.random_sample(N*25); ui=0
        while len(wo)<N and it<N*20:
            it+=1; ctx=''.join(seq[-order:])
            if ctx in cum:
                ch,cp=cum[ctx]; j=int(np.searchsorted(cp,U[ui]*cp[-1],side='right')); c=ch[min(j,len(ch)-1)]
            else: c=vc[int(U[ui]*len(vc))]
            ui+=1; seq.append(c)
            if len(seq)>64: seq=seq[-8:]
            if c==' ':
                if len(cur)>=2: wo.append(''.join(cur))
                cur=[]
            else: cur.append(c)
        out.append(wo[:N])
    return out
def L4(words,R,order):
    m=defaultdict(Counter)
    for i in range(order,len(words)): m[tuple(words[i-order:i])][words[i]]+=1
    cum={k:(list(c.keys()),np.cumsum(list(c.values()))) for k,c in m.items()}
    voc=sorted(set(words)); N=len(words); out=[]
    for ri in range(R):
        rs=np.random.RandomState(200+order*100+ri); o=list(words[:10][:order]); U=rs.random_sample(N)
        for k in range(N):
            ctx=tuple(o[-order:])
            if ctx in cum:
                ws,cp=cum[ctx]; o.append(ws[min(int(np.searchsorted(cp,U[k]*cp[-1],side='right')),len(ws)-1)])
            else: o.append(voc[int(U[k]*len(voc))])
        out.append(o[order:])
    return out
def L5(words,R):
    from hmmlearn import hmm
    s=' '.join(words); ac=sorted(set(s)); c2i={c:i for i,c in enumerate(ac)}; i2c={i:c for c,i in c2i.items()}
    obs=np.array([c2i[c] for c in s]).reshape(-1,1)
    h=hmm.CategoricalHMM(n_components=2,n_iter=200,random_state=42,tol=1e-4); h.fit(obs)
    rng=random.Random(42); N=len(words); out=[]
    for ri in range(R):
        so,_=h.sample(len(s),random_state=ri); t=''.join(i2c[int(o[0])] for o in so)
        wo=[w for w in t.split(' ') if len(w)>=2][:N]
        if len(wo)<N: wo+=[rng.choice(words) for _ in range(N-len(wo))]
        out.append(wo[:N])
    return out
def L8fam(words,recs,R):
    N=len(words); sw=defaultdict(list)
    for r in recs: sw[r['section']].extend(r['words'])
    tot=sum(len(sw[s]) for s in SECTION_ORDER)
    tp={s:round(N*len(sw[s])/tot) for s in SECTION_ORDER[:-1]}; tp[SECTION_ORDER[-1]]=N-sum(tp.values())
    ch=N//5; te={s:ch for s in SECTION_ORDER}; te[SECTION_ORDER[-1]]=N-4*ch
    bg={}
    for s in SECTION_ORDER:
        b=defaultdict(Counter); x=sw[s]
        for i in range(1,len(x)): b[x[i-1]][x[i]]+=1
        bg[s]={c:(list(k.keys()),np.array(list(k.values()),float)/sum(k.values())) for c,k in b.items()}
    def samp(s,n,rng,lam,alpha):
        f=Counter(sw[s]); vu=list(f.keys()); p=np.array([f[w] for w in vu],float)
        if alpha!=1.0: p=p**alpha
        p/=p.sum(); cur=vu[rng.choice(len(vu),p=p)]; res=[cur]
        for _ in range(n-1):
            if lam<1.0 and rng.random()>lam: cur=vu[rng.choice(len(vu),p=p)]
            elif cur in bg[s]: nx,ps=bg[s][cur]; cur=nx[rng.choice(len(nx),p=ps)]
            else: cur=vu[rng.choice(len(vu),p=p)]
            res.append(cur)
        return res
    out={k:[] for k in ('L8_section_bigram','L8b_section_interp','L8c_equal_interp','L8d_interp_smooth')}
    for ri in range(R):
        ra,rb,rc,rd=[np.random.default_rng(seed=x+ri) for x in (8000,8500,9000,9500)]
        a,b,c,d=[],[],[],[]
        for s in SECTION_ORDER:
            a+=samp(s,tp[s],ra,1.0,1.0); b+=samp(s,tp[s],rb,0.5,1.0); c+=samp(s,te[s],rc,0.5,0.879); d+=samp(s,tp[s],rd,0.5,0.879)
        out['L8_section_bigram'].append(a); out['L8b_section_interp'].append(b); out['L8c_equal_interp'].append(c); out['L8d_interp_smooth'].append(d)
    return out
def all_models(words,recs,R):
    yield 'L0_uniform',lambda:L0(words,R)
    yield 'L1_unigram',lambda:L1(words,R)
    yield 'L2_cardan',lambda:L2(words,R)
    for o in range(1,6): yield f'L3_markov_char_O{o}',(lambda o=o:L3(words,R,o))
    for o in range(1,4): yield f'L4_markov_word_O{o}',(lambda o=o:L4(words,R,o))
    yield 'L5_hmm',lambda:L5(words,R)
    yield 'L8fam',lambda:L8fam(words,recs,R)
