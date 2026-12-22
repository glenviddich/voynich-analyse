"""Nachlauf (Erkundung, nicht vorab festgelegt).
1 Wie viel der Wahl ist erklaert? Logverlust auf ungesehenen Seiten (10-fach, 4 Aufteilungen), Millibit je Zeile, 95-%-Spanne ueber Seiten
2 Bleibt 'zweites Zeichen darueber' uebrig, wenn das Zeichen darueber im Grundmodell steht?
3 Tafel: Was steht unter welchem Zeichen?"""
import sys,numpy as np
from collections import Counter
import wahl as W
L=W.zeilen(); rng=np.random.default_rng(3)
def vorsage(X,Y,K,tr,te,lam=1.0):
    from scipy.optimize import minimize
    T=np.eye(K)[Y[tr]]; A=X[tr]
    def f(w):
        w=w.reshape(-1,K); Z=A@w; m=Z.max(1,keepdims=True); l=m[:,0]+np.log(np.exp(Z-m).sum(1)); P=np.exp(Z-l[:,None]); R=w.copy(); R[-1]=0
        return l.sum()-(Z*T).sum()+lam/2*(R**2).sum(),(A.T@(P-T)+lam*R).ravel()
    w=minimize(f,np.zeros(X.shape[1]*K),jac=True,method='L-BFGS-B',options=dict(maxiter=300)).x.reshape(-1,K); Z=X@w; P=np.exp(Z-Z.max(1,keepdims=True)); return P/P.sum(1,keepdims=True)
def design(F):
    fe=sorted({(k,x) for f in F for k,x in enumerate(f)}); ix={x:i for i,x in enumerate(fe)}; X=np.zeros((len(F),len(fe)+1)); X[:,-1]=1
    for i,f in enumerate(F):
        for k,x in enumerate(f): X[i,ix[k,x]]=1
    return X
for art in 'ABC':
    ctx,Y,P,(I,y,F)=W.bau(L,art); K=len(ctx.K); n=len(Y)
    ob=[L[i-1]['g'][0] for i in I]; ob1=W.pool([g[0] for g in ob],20); ed=[ctx.kod[k][1] for k in('ende_davor',)]
    neb=lambda k:[ctx.kod[k][1][a] for a in ctx.kod[k][0]]
    M={'grund':F,'+darueber':[f+(a,) for f,a in zip(F,ob1)],'+ende_davor':[f+(a,) for f,a in zip(F,neb('ende_davor'))],
       '+darueber+alle_festen':[f+z for f,z in zip(F,zip(ob1,*[neb(k) for k in('ende_davor','wort_davor','rest_darueber','absatz_erstes','wort2')]))]}
    M={k:design(v) for k,v in M.items()}; ll={k:np.zeros(n) for k in ['rand',*M,'+gleich']}; S=sorted(set(ctx.pg)); sn=np.array([S.index(p) for p in ctx.pg]); treff={k:0 for k in ll}
    gl=np.array([[c==g[0] for c in ctx.K] for g in ob],float)
    for r in range(4):
        fo=rng.permutation(len(S))%10; fo=fo[sn]
        for q in range(10):
            te=fo==q; tr=~te; pr=(np.bincount(Y[tr],minlength=K)+.5)/(tr.sum()+.5*K); ll['rand'][te]+=np.log2(pr[Y[te]])/4; treff['rand']+=(pr.argmax()==Y[te]).sum()/4/n
            for k,X in M.items():
                p=vorsage(X,Y,K,tr,te); ll[k][te]+=np.log2(p[te,Y[te]])/4; treff[k]+=(p[te].argmax(1)==Y[te]).sum()/4/n
                if k=='grund':
                    best=max(np.arange(-3,1.01,.1),key=lambda b:(lambda Q:np.log(Q[np.arange(n),Y]/Q.sum(1))[tr].sum())(p*np.exp(b*gl))); Q=p*np.exp(best*gl); Q/=Q.sum(1,keepdims=True); ll['+gleich'][te]+=np.log2(Q[te,Y[te]])/4; treff['+gleich']+=(Q[te].argmax(1)==Y[te]).sum()/4/n
    def ki(x): B=rng.integers(len(S),size=(2000,len(S))); s=np.bincount(sn,weights=x); c=np.bincount(sn); return [round(float(v)*1000) for v in np.percentile(s[B].sum(1)/c[B].sum(1),(2.5,97.5))]
    print('==',art,n,'Unsicherheit ohne alles %.0f mbit'%(-1000*ll['rand'].mean()))
    for k in ll: print('  %-24s Unsicherheit %5.0f  Treffer %.3f'%(k,-1000*ll[k].mean(),treff[k]),'' if k in('rand','grund') else ('Gewinn gegen Grundmodell %.0f'%(1000*(ll[k]-ll['grund']).mean()),ki(ll[k]-ll['grund'])))
    print('  darueber gegen gleich %.0f'%(1000*(ll['+darueber']-ll['+gleich']).mean()),ki(ll['+darueber']-ll['+gleich']))
    F2=[f+(a,) for f,a in zip(F,ob1)]; KK,Y2,P2,_,_=W.grund(y,F2); o,G=W.teste(ctx,Y2,P2,3000,rng,['ende_davor','wort_davor','rest_darueber','absatz_erstes','wort2']); print('  mit Zeichen darueber im Grundmodell:',{k:(round(v['z'],1),round(v['p'],4)) for k,v in o.items()})
    ks=[k for k,v in Counter(ob1).most_common(9)]; O=np.array([[sum(1 for a,b in zip(ob1,Y) if a==k and b==j) for j in range(K)] for k in ks]); E=np.array([P[[a==k for a in ob1]].sum(0) for k in ks])
    print('  Tafel beob/erw (Grundmodell): oben ->',ctx.K)
    for k,o_,e_ in zip(ks,O,E): print('   %5s'%k,' '.join('%3d/%-5.1f'%(a,b) for a,b in zip(o_,e_)))
    if art=='A':
        for h in '123':
            m=np.array([L[i]['H']==h for i in I]); q=np.array([a=='q' for a in ob1]); w=ctx.K.index('mit'); print('   Hand',h,'mit Zeichen unter q: %.2f (%d), sonst %.2f (%d)'%((Y[m&q]==w).mean(),(m&q).sum(),(Y[m&~q]==w).mean(),(m&~q).sum()))
