"""Erkundung Z: Abstossung gleicher Wortklassen (Syntaxspur). O/E, dass zwei Woerter im Abstand k (gleiche Zeile, ohne Randwoerter)
beide Merkmal m tragen; Null = Binnenwoerter der Seite gemischt. Sprachen haben stark abstossende Klassen (nach Artikel kein Artikel)."""
import json,os,sys,numpy as np
import q_quoten as q
from concurrent.futures import ProcessPoolExecutor as X
def run(a):
    name,lines=a; rng=np.random.default_rng(1); from collections import Counter
    wc=Counter(''.join(w) for _,ws in lines for w in ws[1:-1]); voc=q.vocab(lines)
    F={}
    for g in voc:
        F['^'+g]=lambda w,g=g:w[0]==g
        F['$'+g]=lambda w,g=g:w[-1]==g
        F['*'+g]=lambda w,g=g:g in w
    for n in(1,2,3): F[f'len{n}']=lambda w,n=n:len(w)==n
    for x,_ in wc.most_common(40): F['='+x]=lambda w,x=x:''.join(w)==x
    W=[w for _,ws in lines for w in ws[1:-1]]; L=np.array([i for i,(_,ws) in enumerate(lines) for w in ws[1:-1]]); P=np.unique([lines[i][0] for i in L],return_inverse=True)[1]
    M=np.array([[f(w) for f in F.values()] for w in W],np.float32); gr=[np.flatnonzero(P==k) for k in range(P.max()+1)]; nm=list(F)
    S=lambda M:np.array([(M[:-k]*M[k:]*(L[:-k]==L[k:])[:,None]).sum(0) for k in(1,2,3,4,5)])
    o=S(M); nul=[]
    for _ in range(200):
        pi=np.arange(len(M))
        for g in gr: pi[g]=rng.permutation(g)
        nul.append(S(M[pi]))
    nul=np.array(nul); mu=nul.mean(0); sd=nul.std(0)+1e-9; out=[]
    for i in range(5):
        ok=np.flatnonzero(mu[i]>=30); z=(o[i]-mu[i])/sd[i]; zn=((nul[:,i]-mu[i])/sd[i])[:,ok]
        s=ok[np.argsort(z[ok])]; thr=np.quantile(zn.min(1),.02)
        out.append(dict(lag=i+1,n_merkmale=len(ok),abstossend=int((z[ok]<thr).sum()),anziehend=int((z[ok]>np.quantile(zn.max(1),.98)).sum()),median_oe=float(np.median(o[i][ok]/mu[i][ok])),top=[(nm[j],round(float(o[i,j]/mu[i,j]),2),round(float(z[j]),1)) for j in s[:5]]))
    return name,out
if __name__=='__main__':
    V=q.voy(); J=[('Voynich',V),('Voy A',q.voy(lambda d:d['L']=='A')),('Voy B',q.voy(lambda d:d['L']=='B'))]+[(l,q.breite(l,V)) for l in 'Latin German Hebrew Arabic Turkish Finnish Vietnamese Italian Czech'.split()]
    res={}
    with X(3) as ex:
        for n,o in ex.map(run,J):
            res[n]=o; print(n)
            for r in o[:3]: print('  ',r)
            sys.stdout.flush()
    json.dump(res,open('../data/z.json','w'),indent=1)
