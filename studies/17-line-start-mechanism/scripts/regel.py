"""Nachgelagerte Erkundung (NICHT vorab festgelegt): haengt das Zusatzzeichen vom folgenden Wort ab?
K  : gewoehnliches Wort aus dem Zeileninneren; davor je nach SEINEM Erstglyph r1 mit Wahrscheinlichkeit t(g|r1) ein Glyph g. Sonst nichts.
     (Bilanz: jedes ch-Wort, das am Zeilenanfang fehlt, muss als y+ch, d+ch ... wieder auftauchen.)
KS : dasselbe, aber die gewoehnlichen Woerter duerfen zusaetzlich nach Erstglyph ausgewaehlt sein.
Bewertung wie zmod: eine Seitenhaelfte schaetzen, andere bewerten. Aufruf: regel.py AUSGABE"""
import sys,json,numpy as np,zmod,mcore as mc
from collections import Counter,defaultdict
from multiprocessing import Pool
NM=['N','NA','S','SA','SAR','K','KS']
def dich(W,pg,dichte,voc,ps):
    D=dichte(W,pg); ix={t:i for i,t in enumerate(voc.t)}; g=np.array([ix[w[0]] for w in W]); r=np.array([ix[w[1]] if len(w)>1 else 0 for w in W]); kurz=np.array([len(w)<2 for w in W])
    a=D['S']; b=np.where(kurz,-60,D['A']-np.log(ps[r]))      # log P(w|g), log P(r|r1)
    return D,g,r,a,b
def fitK(g,r,a,b,ps,frei,G,it=200):
    U=np.full((G,G+1),1/(G+1))*ps[:,None]       # U[r1, g] ; Spalte G = kein Zusatz
    prior=.3*ps[:,None]*np.r_[np.full(G,1/G),1][None,:]
    for _ in range(it):
        x=np.log(U[g,G]+1e-300)+a; y=np.log(U[r,g]+1e-300)+b; z=1/(1+np.exp(np.clip(y-x,-60,60))); C=prior.copy()
        np.add.at(C,(g,np.full(len(g),G)),z); np.add.at(C,(r,g),1-z)
        V=C/C.sum() if frei else C/C.sum(1,keepdims=True)*ps[:,None]
        if np.abs(V-U).max()<1e-7: U=V; break
        U=V
    return U
def llK(U,g,r,a,b): return np.logaddexp(np.log(U[g,U.shape[0]]+1e-300)+a,np.log(U[r,g]+1e-300)+b)
def vergleich(F,dichte,voc,innen,rng,spl=10):
    W=[w for w,_ in F]; pg=[p for _,p in F]; G=len(voc.t); ix={t:i for i,t in enumerate(voc.t)}; ps=(np.bincount([ix[w[0]] for w in innen],minlength=G)+.5); ps=ps/ps.sum()
    D,g,r,a,b=dich(W,pg,dichte,voc,ps); S=sorted(set(pg)); sn=np.array([S.index(p) for p in pg]); acc={m:np.zeros(len(W)) for m in NM}
    for _ in range(spl):
        h=np.zeros(len(S),int); h[rng.permutation(len(S))[:len(S)//2]]=1; h=h[sn]
        for q in(0,1):
            tr=h==q; te=~tr
            for m in NM:
                if m[0]=='K': U=fitK(g[tr],r[tr],a[tr],b[tr],ps,m=='KS',G); acc[m][te]+=llK(U,g[te],r[te],a[te],b[te])
                else: acc[m][te]+=zmod.ll({k:v[te] for k,v in D.items()},g[te],zmod.fit({k:v[tr] for k,v in D.items()},g[tr],G,m))
    sc=1000/np.log(2)/spl; d={m:(acc[m]-acc['N'])*sc for m in NM}; I=rng.integers(len(S),size=(2000,len(S))); ns=np.bincount(sn)
    def ki(x): s=np.bincount(sn,weights=x); return [round(float(v)) for v in np.percentile(s[I].sum(1)/ns[I].sum(1),(.5,99.5))]
    UK=fitK(g,r,a,b,ps,False,G); UF=fitK(g,r,a,b,ps,True,G)
    return dict(n=len(W),gewinn={m:round(float(d[m].mean())) for m in NM},K_SAR=ki(d['K']-d['SAR']),KS_K=ki(d['KS']-d['K']),KS_SAR=ki(d['KS']-d['SAR'])),UK,UF,ps
def zieh(U,innen,voc,n,rng,ps):
    ix={t:i for i,t in enumerate(voc.t)}; nach=defaultdict(list); G=len(voc.t)
    for w in innen: nach[ix[w[0]]].append(w)
    V=U.copy(); V[[i for i in range(G) if i not in nach]]=0; c=rng.choice(V.size,n,p=(V/V.sum()).ravel()); o=[]
    for x in c: r,g=divmod(int(x),G+1); w=nach[r][rng.integers(len(nach[r]))]; o.append(w if g==G else (voc.t[g],)+w)
    return o
def job(H):
    T=zmod.text(H); dichte,voc,B=zmod.bau(T); innen=[T[i]['w'][j] for i,j in B]; rng=np.random.default_rng(5); kn=set(innen); out={}
    F=[(x['w'][0],x['page']) for x in T if x['pos']>=1 and not x['unclear0']]; pg=[p for _,p in F]
    r,UK,UF,ps=vergleich(F,dichte,voc,innen,rng); m0=zmod.merk([w for w,_ in F],kn); i0=zmod.merk([innen[i] for i in rng.integers(len(innen),size=20000)],kn)
    for nm,U in(('K',UK),('KS',UF)):
        s=zmod.merk(zieh(U,innen,voc,20000,rng,ps),kn); t=zmod.merk(zieh(U,innen,voc,len(F),rng,ps),kn)
        r['passt_'+nm]={k:round(1-(zmod.jsd(m0[k],s[k])-zmod.jsd(t[k],s[k]))/(zmod.jsd(m0[k],i0[k])-zmod.jsd(t[k],s[k])),2) for k in m0}
    G=len(voc.t); o=[i for i in np.argsort(-ps) if ps[i]>.01]
    r['tabelle']={voc.t[i]:dict(innen=round(float(ps[i]),3),bilanz=round(float(UF[i].sum()),3),zusatz=round(float(1-UF[i,G]/UF[i].sum()),2),welche={voc.t[j]:round(float(UF[i,j]/UF[i].sum()),2) for j in np.argsort(-UF[i,:G])[:4] if UF[i,j]/UF[i].sum()>.03}) for i in o}
    # Gegenproben: kuenstlich mit K, mit KS, mit SA-Modell (Zusatz ohne Regel)
    D=dichte([w for w,_ in F],pg); ix={t:i for i,t in enumerate(voc.t)}; g=np.array([ix[w[0]] for w,_ in F]); P=zmod.fit(D,g,G,'SA')
    r['kontrolle']={n:vergleich(list(zip(X,pg)),dichte,voc,innen,rng,4)[0] for n,X in(('aus K',zieh(UK,innen,voc,len(F),rng,ps)),('aus KS',zieh(UF,innen,voc,len(F),rng,ps)),('aus SA',zmod.zieh(P,innen,voc,len(F),rng)))}
    return H,r
if __name__=='__main__':
    with Pool(3) as p: R=dict(p.map(job,'123'))
    for H,r in R.items():
        print('HAND',H,{k:v for k,v in r.items() if k not in('tabelle','kontrolle')})
        for k,v in r['tabelle'].items(): print('   ',k,v)
        for k,v in r['kontrolle'].items(): print('   ',k,v)
    json.dump(R,open(sys.argv[1],'w'),indent=1)
