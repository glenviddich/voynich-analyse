"""P2-Kern: Vorkommen-Tabelle (o ja/nein, Stamm, Fuge, Position, Seite, Lage), bedingte Transinformation I(o;F|Stamm)
mit Permutations-Null (o innerhalb Stamm bzw. Stamm×Seite permutiert) und Anteil erklärter Abweichung (Logit, Stamm als fester Effekt, eigenes IRLS).
Zeilen-Eingabe: Liste von dict(page, lage ∈ {erste, weitere, ring}, words=[(wort, regulär?)])."""
import numpy as np
from ocommon import *
FACT=('fuge','position','thema','lage')
def vowel_end(w): return w[-1:] in tuple('aeiouy')
def position(i,n):
    if i==0: return '1'
    if i==n-1: return 'letzt'
    if i==1: return '2'
    return 'mitte'
def table(lines,decomp):
    """decomp(wort) -> (stamm, o_flag) oder None (Wort zählt nicht)."""
    T=[]
    for L in lines:
        ws=L['words']; n=len(ws)
        for i,(w,reg) in enumerate(ws):
            if not reg: continue
            d=decomp(w)
            if d is None: continue
            s,o=d
            prev=ws[i-1][0] if i>0 else None
            fu='^' if prev is None else (prev[-1] if prev[-1:].isalpha() else 'X')
            T.append(dict(stamm=s,o=int(o),fuge=fu,position=position(i,n),thema=L['page'],lage=L['lage']))
    return T
def eligible(T,kmin=5):
    c=Counter(); k=Counter()
    for t in T: c[t['stamm']]+=1; k[t['stamm']]+=t['o']
    ok={s for s in c if k[s]>=kmin and c[s]-k[s]>=kmin}
    return [t for t in T if t['stamm'] in ok],len(ok)
def codes(vals):
    u={v:i for i,v in enumerate(sorted(set(vals)))}; return np.array([u[v] for v in vals]),len(u)
def cmi_batch(O,s,f,nS,nF):
    """O: (K,N) 0/1; I(o;F|S) in nats je Zeile."""
    K,N=O.shape; M=nS*nF*2; out=np.empty(K)
    base=(s*nF+f)*2
    for a in range(0,K,100):
        Ob=O[a:a+100]; k=len(Ob)
        idx=(base[None,:]+Ob+(np.arange(k)*M)[:,None]).ravel()
        c=np.bincount(idx,minlength=k*M).reshape(k,nS,nF,2).astype(float)
        nsf=c.sum(3,keepdims=True); nso=c.sum(2,keepdims=True); ns=c.sum((2,3),keepdims=True)
        with np.errstate(divide='ignore',invalid='ignore'):
            t=np.where(c>0,c*np.log(c*ns/(nsf*nso)),0.0)
        out[a:a+k]=t.sum((1,2,3))/N
    return out
def perm_within(o,group,K,rng):
    b=np.argsort(group,kind='stable'); ob=o[b]; O=np.empty((K,len(o)),np.int64)
    for k in range(K):
        ordk=np.lexsort((rng.random(len(o)),group)); O[k,ordk]=ob
    return O
def logit_dev(y,S,F,nS,nF,ridge=1e-3,it=100):
    """Abweichung (Deviance) des Logit-Modells y ~ Stamm + Faktor (Faktor-Dummies ohne erste Stufe).
    IRLS mit blockweiser Hesse-Matrix aus Zähltabellen (gleiches Modell wie dichte Fassung, nur schneller)."""
    a=np.zeros(nS); b=np.zeros(nF); y=y.astype(float)
    for _ in range(it):
        p=1/(1+np.exp(-(a[S]+b[F]))); W=p*(1-p)+1e-9; r=y-p
        ga=np.bincount(S,r,nS)-ridge*a; gb=(np.bincount(F,r,nF)-ridge*b)[1:]
        Haa=np.diag(np.bincount(S,W,nS)+ridge); Hbb=np.diag((np.bincount(F,W,nF)+ridge)[1:])
        Hab=np.bincount(S*nF+F,W,nS*nF).reshape(nS,nF)[:,1:]
        H=np.block([[Haa,Hab],[Hab.T,Hbb]]); st=np.linalg.solve(H,np.concatenate([ga,gb]))
        a+=st[:nS]; b[1:]+=st[nS:]
        if np.max(np.abs(st))<1e-7: break
    p=np.clip(1/(1+np.exp(-(a[S]+b[F]))),1e-12,1-1e-12)
    return float(-2*np.sum(y*np.log(p)+(1-y)*np.log(1-p))),(a,b)
def dev_stem(y,S,nS):
    n=np.bincount(S,minlength=nS).astype(float); k=np.bincount(S,weights=y,minlength=nS)
    p=np.clip(k/n,1e-12,1-1e-12)
    return float(-2*np.sum(k*np.log(p)+(n-k)*np.log(1-p)))
def analyse(T,rng,K=NPERM,with_share=True,factors=FACT):
    """Vollanalyse auf Tabelle T (bereits auf zulässige Stämme gefiltert)."""
    y=np.array([t['o'] for t in T]); S,nS=codes([t['stamm'] for t in T]); PG,nP=codes([t['thema'] for t in T])
    res={'n_staemme':nS,'n_vorkommen':len(T),'o_quote':round(float(y.mean()),4)}
    D0=dev_stem(y,S,nS) if with_share else None
    for fa in factors:
        F,nF=codes([t[fa] for t in T])
        obs=cmi_batch(y[None,:],S,F,nS,nF)[0]
        grp=S*nP+PG if fa in ('fuge','position') else S
        null=cmi_batch(perm_within(y,grp,K,rng),S,F,nS,nF)
        r=dict(stufen=nF,cmi_bit=round(obs/np.log(2),5),null_mittel_bit=round(float(null.mean())/np.log(2),5),
               p=float((1+np.sum(null>=obs-1e-12))/(K+1)))
        if with_share:
            D1,_=logit_dev(y,S,F,nS,nF); r['anteil_abweichung']=round((D0-D1)/D0,5); r['anteil_df_korr']=round((D0-D1-(nF-1))/D0,5)
        res[fa]=r
    return res
def verdict(res,alpha=0.00125,factors=FACT,key='anteil_abweichung'):
    sig=[f for f in factors if res[f]['p']<alpha]
    if not sig: return 'nichts'
    return max(sig,key=lambda f:res[f][key])
