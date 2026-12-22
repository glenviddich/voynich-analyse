"""Zeichenwahl am Zeilenanfang: Was bestimmt, OB und WELCHES Zeichen vor dem Wort steht?
Daten     : zeilen()    Zeilentabelle (zz.py, Pfad per KS_ZL)
Mengen    : menge(A|B|C) A = ob ein Zeichen vor ch/sh steht, B = welches (nur Zeilen mit Zeichen), C = Erstzeichen aller Zeilen
Grundmodell: multinomiale Logistik (Ridge) aus Hand, folgendem Wort, Platz im Absatz
Test      : Pearson-Summe je (Zeichen, Merkmal) gegen Grundmodell; Null = Tausch der Zeichen innerhalb der Seite,
            mit Annahme nach Grundmodell (bedingt exakt: Seitenvorrat, folgendes Wort, Platz bleiben erhalten)
Aufruf    : wahl.py eich AUSGABE | wahl.py echt AUSGABE A|B|C 0|1   (0 = Zeilenanfang, 1 = Gegenprobe zweites Wort)"""
import sys,os,json,re,numpy as np
from collections import Counter,defaultdict
from scipy.optimize import minimize
sys.path.insert(0,os.environ.get('ZA_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','zeilenanfang','skripte')))
import zz
tok=zz.TOK.findall
OPEN='ydotsl'
MERK=['ende_davor','wort_davor','zeichen_darueber','rest_darueber','zwei_darueber','letzte_wahl','absatz_erstes','wort2','zeichen_darunter']
AUTO={'zeichen_darueber','zwei_darueber','letzte_wahl','zeichen_darunter'}   # haengen selbst von den getauschten Zeichen ab
def zeilen():
    L=zz.lines()
    for i,d in enumerate(L):
        d['i']=i; d['g']=[tok(w) for w in d['ws']]; d['ok']=not d['unclear0'] and d['loc']!='Cc'
    return L
def zerlege(w):
    """(Zeichen davor oder '-', folgendes ch/sh-Wort) oder None"""
    if w[0] in('ch','sh'): return '-',w
    if len(w)>1 and w[1] in('ch','sh') and w[0] in OPEN: return w[0],w[1:]
def pool(v,m):
    c=Counter(v); return [x if c[x]>=m else 'Rest' for x in v]
def menge(L,art,wort=0):
    """Zeilen mit pos>=1. wort=1: Gegenprobe, zweites Wort als waere es der Zeilenanfang."""
    I=[]; y=[]; F=[]
    for d in L:
        if d['pos']<1 or not d['ok'] or len(d['g'])<=wort+1: continue
        w=d['g'][wort]; pl='2' if d['pos']==1 else 'E' if d['last'] else 'M'; h=d['H'] if d['H'] in '123' else 'x'
        if art in 'AB':
            z=zerlege(w)
            if not z or (art=='B' and z[0]=='-'): continue
            r=z[1]; y.append(('mit' if z[0]!='-' else '-') if art=='A' else z[0])
            F.append(('H'+h,'r'+r[0],'n'+(r[1] if len(r)>1 else '$'),'P'+pl,'H'+h+r[0],'e'+r[-1]))
        else:
            r=w[1:]; y.append(w[0]); F.append(('H'+h,'r'+(r[0] if r else '$'),'n'+(r[1] if len(r)>1 else '$'),'P'+pl,'H'+h+(r[0] if r else '$'),'Q'+h+pl))
        I.append(d['i'])
    y=pool(y,25); n=len(F[0]); F=list(zip(*[pool([f[k] for f in F],15) for k in range(n)]))
    return np.array(I),y,F
def grund(y,F,lam=1.0):
    K=sorted(set(y)); Y=np.array([K.index(a) for a in y]); fe=sorted({(k,x) for f in F for k,x in enumerate(f)}); ix={x:i for i,x in enumerate(fe)}
    X=np.zeros((len(y),len(fe)+1)); X[:,-1]=1
    for i,f in enumerate(F):
        for k,x in enumerate(f): X[i,ix[k,x]]=1
    k=len(K); T=np.eye(k)[Y]
    def f(w):
        W=w.reshape(-1,k); Z=X@W; m=Z.max(1,keepdims=True); l=m[:,0]+np.log(np.exp(Z-m).sum(1)); P=np.exp(Z-l[:,None])
        R=W.copy(); R[-1]=0
        return l.sum()-(Z*T).sum()+lam/2*(R**2).sum(),(X.T@(P-T)+lam*R).ravel()
    w=minimize(f,np.zeros(X.shape[1]*k),jac=True,method='L-BFGS-B',options=dict(maxiter=500)).x.reshape(-1,k)
    Z=X@w; P=np.exp(Z-Z.max(1,keepdims=True)); return K,Y,P/P.sum(1,keepdims=True),X,w
class Kontext:
    """Merkmale je Zeile. Feste Merkmale einmal; 'auto'-Merkmale aus dem (getauschten) Zeichenvektor neu."""
    def __init__(s,L,I,K,art):
        s.I=I; s.K=K; s.art=art; n=len(I); s.pg=np.array([L[i]['page'] for i in I]); wo={i:j for j,i in enumerate(I)}; s.fest={}
        def nb(i,k):
            j=i+k; return L[j] if 0<=j<len(L) and L[j]['page']==L[i]['page'] and L[i]['pos']+k>=0 and L[j]['pos']==L[i]['pos']+k else None
        v=[nb(i,-1) for i in I]
        s.fest['ende_davor']=[d['g'][-1][-1] for d in v]
        s.fest['wort_davor']=[d['g'][-1][0] for d in v]
        s.fest['rest_darueber']=[d['g'][0][1] if len(d['g'][0])>1 else '$' for d in v]
        s.fest['absatz_erstes']=[L[i-L[i]['pos']]['g'][0][0] for i in I]
        s.fest['wort2']=[L[i]['g'][1][0] for i in I]
        s.kod={}
        for k,x in s.fest.items():
            x=pool(x,20); c=sorted(set(x)); s.kod[k]=(np.array([c.index(a) for a in x]),c)
        # auto: Verweis auf eigene Menge (j>=0) oder fester Wert
        s.ref={}
        for k,o in(('zeichen_darueber',-1),('zwei_darueber',-2),('zeichen_darunter',1)):
            ref=np.full(n,-1); fx=[]
            for a,i in enumerate(I):
                d=nb(i,o)
                if d is None: fx.append('kein'); continue
                if d['i'] in wo: ref[a]=wo[d['i']]; fx.append('?'); continue
                fx.append('f:'+d['g'][0][0])
            fx2=pool([x for x in fx],20); c=sorted(set(fx2)|{'m:'+q for q in K}); 
            s.ref[k]=(ref,np.array([c.index(x) for x in fx2]),np.array([c.index('m:'+q) for q in K]),c)
        ref=np.full(n,-1); let={}
        for a in range(n):
            ref[a]=let.get(s.pg[a],-1); let[s.pg[a]]=a
        c=['kein']+['m:'+q for q in K]; s.ref['letzte_wahl']=(ref,np.zeros(n,int),np.arange(1,len(K)+1),c)
    def merkmal(s,k,G):
        """G: (R,n) Zeichenindizes -> (R,n) Merkmalsindizes, Zahl der Werte"""
        if k in s.kod: x,c=s.kod[k]; return np.broadcast_to(x,G.shape),len(c),c
        ref,fx,mk,c=s.ref[k]; X=np.where(ref>=0,mk[G[:,np.maximum(ref,0)]],fx); return X,len(c),c
def tausch(Y,P,pg,R,rng,runden=8):
    """R unabhaengige Ketten; Vorschlaege: Zeichentausch zweier Zeilen derselben Seite"""
    lP=np.log(P+1e-12); G=np.tile(Y,(R,1)); a=np.arange(R)
    for p in dict.fromkeys(pg):
        ix=np.flatnonzero(pg==p); m=len(ix)
        if m<2 or len(set(Y[ix]))<2: continue
        H=G[:,ix]; l=lP[ix]
        for _ in range(runden*m):
            i=rng.integers(m,size=R); j=(i+rng.integers(1,m,size=R))%m; gi=H[a,i]; gj=H[a,j]
            ok=np.log(rng.random(R))<l[i,gj]+l[j,gi]-l[i,gi]-l[j,gj]
            H[a[ok],i[ok]]=gj[ok]; H[a[ok],j[ok]]=gi[ok]
        G[:,ix]=H
    return G
def stat(ctx,k,G,P,want=False):
    X,m,c=ctx.merkmal(k,G); R,n=G.shape; K=P.shape[1]; r=np.arange(R)[:,None]
    O=np.bincount((r*m*K+X*K+G).ravel(),minlength=R*m*K).reshape(R,m,K).astype(float)
    if k in ctx.kod: E=np.zeros((m,K)); np.add.at(E,X[0],P); E=E[None]
    else:
        E=np.stack([np.bincount((r*m+X).ravel(),weights=np.broadcast_to(P[:,q],G.shape).ravel(),minlength=R*m).reshape(R,m) for q in range(K)],2)
    if want: return O,E,c
    return ((O-E)**2/(E+1)).sum((1,2))
def teste(ctx,Y,P,R,rng,merk=MERK,G=None):
    G=tausch(Y,P,ctx.pg,R,rng) if G is None else G; out={}
    for k in merk:
        s0=stat(ctx,k,Y[None],P)[0]; s=np.concatenate([stat(ctx,k,G[i:i+500],P) for i in range(0,len(G),500)])
        out[k]=dict(s=float(s0),null=float(s.mean()),z=float((s0-s.mean())/s.std()),p=float((1+(s>=s0).sum())/(1+len(s))))
    return out,G
def tafel(ctx,k,Y,G,P):
    """beobachtet / Null-Mittel je Zelle"""
    O,E,c=stat(ctx,k,Y[None],P,True); O=O[0]; N=np.mean([stat(ctx,k,G[i:i+500],P,True)[0].mean(0) for i in range(0,len(G),500)],0); SD=stat(ctx,k,G[:500],P,True)[0].std(0)
    r=[(c[a],ctx.K[b],int(O[a,b]),round(float(N[a,b]),1),round(float((O[a,b]-N[a,b])/max(SD[a,b],.5)),1)) for a in range(len(c)) for b in range(len(ctx.K)) if N[a,b]>=3 or O[a,b]>=5]
    return sorted(r,key=lambda x:-abs(x[4]))
def bau(L,art,wort=0):
    I,y,F=menge(L,art,wort); K,Y,P,X,w=grund(y,F); return Kontext(L,I,K,art),Y,P,(I,y,F)
ALPHA=.05/27
def eich(L):
    """Fehlalarm: Zeichen aus Grundmodell gezogen + Seitentausch. Trennschaerfe: Anteil f der Zeilen folgt einer festen Zuordnung Merkmal->Zeichen."""
    rng=np.random.default_rng(7); res={}
    for art in 'ABC':
        ctx,Y,P,(I,y,F)=bau(L,art); print(art,len(Y),Counter(y),flush=True); K=len(ctx.K)
        G0=tausch(Y,P,ctx.pg,40,rng); fa=defaultdict(int)
        for g in G0:
            K2,Y2,P2,_,_=grund([ctx.K[a] for a in g],F)
            o,_=teste(ctx,Y2,P2,1000,rng)
            for k in MERK: fa[k]+=o[k]['p']<.05
        res[art,'fehlalarm5%']={k:fa[k]/40 for k in MERK}; print('  Fehlalarm bei 5 %',res[art,'fehlalarm5%'],'gesamt %.3f'%(sum(fa.values())/40/len(MERK)),flush=True)
        for f in(.1,.2,.3):
            tr=defaultdict(int); nn=12
            for r in range(nn):
                for k in('ende_davor','zeichen_darueber','letzte_wahl'):
                    g=G0[r].copy(); q=np.bincount(Y,minlength=K)/len(Y); mp=rng.choice(K,size=60,p=q)
                    if len(set(mp[:5]))==1: mp[0]=(mp[0]+1)%K
                    for a in range(len(g)):              # der Reihe nach, damit auto-Merkmale stimmen
                        if rng.random()<f:
                            if k in ctx.kod: x=ctx.kod[k][0][a]
                            else: ref,fx,mk,c=ctx.ref[k]; x=mk[g[ref[a]]] if ref[a]>=0 else fx[a]
                            g[a]=mp[x]
                    if len(set(g))<K: continue
                    K2,Y2,P2,_,_=grund([ctx.K[a] for a in g],F); o,_=teste(ctx,Y2,P2,2000,rng,[k]); tr[k]+=o[k]['p']<ALPHA
            print('  Trennschaerfe f=%.1f'%f,{k:round(v/nn,2) for k,v in tr.items()},flush=True); res[art,f]={k:v/nn for k,v in tr.items()}
    return {'%s %s'%k:v for k,v in res.items()}
def echt(L,arten='ABC',woerter=(0,1),R=6000):
    rng=np.random.default_rng(20261222); res={}
    for wort in woerter:
        for art in arten:
            if wort and art=='B': continue
            ctx,Y,P,_=bau(L,art,wort); o,G=teste(ctx,Y,P,R,rng); nm=art+('' if not wort else ' (zweites Wort)'); print('==',nm,len(Y),dict(Counter(ctx.K[a] for a in Y)))
            for k in MERK:
                o[k]['tafel']=tafel(ctx,k,Y,G,P)[:12]; print('  %-17s z %5.1f p %.5f %s'%(k,o[k]['z'],o[k]['p'],'***' if o[k]['p']<ALPHA else ''),o[k]['tafel'][:6] if o[k]['p']<.01 else '',flush=True)
            H=np.array([L[i]['H'] for i in ctx.I]); res[nm]=o
            if wort: continue
            for h in '123':
                S=[d for d in L]; m=H==h; ii=ctx.I[m]
                # je Hand: gleiche Pruefgroesse, nur Zeilen dieser Hand
                sub=Teil(ctx,m); oh,_=teste(sub,Y[m],P[m],2000,rng); print('   Hand',h,m.sum(),{k:round(v['p'],4) for k,v in oh.items()},flush=True); res[nm+' Hand '+h]=oh
    return res
class Teil:
    def __init__(s,c,m):
        neu=np.cumsum(m)-1; s.pg=c.pg[m]; s.K=c.K; s.I=c.I[m]; s.kod={k:(x[m],n) for k,(x,n) in c.kod.items()}; s.ref={}
        for k,(ref,fx,mk,n) in c.ref.items(): s.ref[k]=(np.where(ref[m]>=0,neu[np.maximum(ref[m],0)],-1),fx[m],mk,n)
    merkmal=Kontext.merkmal
if __name__=='__main__':
    L=zeilen(); r=eich(L) if sys.argv[1]=='eich' else echt(L,sys.argv[3],(int(sys.argv[4]),)); json.dump(r,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
