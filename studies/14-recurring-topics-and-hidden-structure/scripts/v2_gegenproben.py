"""Gegenproben zu V (Erkundung): (1) engere Null: erste zwei UND letzte zwei Glyphen gleich; (2) k1-Ueberschuss getrennt nach
formaehnlichen (gemeinsames Glyph-Bigramm ohne Rand) und unaehnlichen Paaren; (3) staerkste Einzelpaare. Aufruf: v2_gegenproben.py TEXTE LAEUFE AUS"""
import sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
import w_paare as w, v_folgen as v
def run(a):
    name,nn=a; t,voy=w.text(name); rng=np.random.default_rng(3); W=[x for p in t for x in p]
    page=[];line=[];rand=[]
    for li,(p,n) in enumerate(v.LZ): page+=[p]*n; line+=[li]*n; rand+=[j in(0,n-1) for j in range(n)]
    page=np.array(page);line=np.array(line);rand=np.array(rand); U=[w.units(x,voy) for x in W]
    ty,wid=np.unique(W,return_inverse=True); nw=len(ty); T=[w.units(x,voy) for x in ty]
    big={};R=[(i,big.setdefault(b,len(big))) for i,u in enumerate(T) for b in set(zip(u,u[1:]))|{('1',g) for g in u if g in('k','t','p','f','ee','eee')}]
    B=np.zeros((nw,len(big)),bool); B[tuple(np.array(R).T)]=1
    i=np.arange(len(W)-1); i=i[(line[i]==line[i+1])&~rand[i]&~rand[i+1]]; out=dict(name=name)
    def st(y):
        a,b=y[i],y[i+1]; m=a!=b; c=a[m].astype(np.int64)*nw+b[m]; u=np.unique(c*1000+page[i][m]); c=u//1000;p=u%1000
        cu,s,n=np.unique(c,return_index=True,return_counts=True); val=(n*(n-1)//2).astype(float)
        for d in range(1,8):
            j=np.flatnonzero((c[d:]==c[:-d])&(p[d:]-p[:-d]<8)); np.subtract.at(val,np.searchsorted(cu,c[j]),1)
        k=val>0; cu,val=cu[k],val[k]; ae=(B[cu//nw]&B[cu%nw]).any(1); return cu,val,ae
    for lab,kf in(('normal',lambda u:(u[0],u[-1])),('eng',lambda u:(tuple(u[:2]),tuple(u[-2:])))):
        key=np.unique([f'{p}|{r}|{kf(u)}' for p,r,u in zip(page,rand,U)],return_inverse=True)[1]; q0=np.argsort(key,kind='stable'); nul=[]; acc={}
        for _ in range(nn):
            y=wid.copy(); y[q0]=wid[np.lexsort((rng.random(len(key)),key))]; cu,va,ae=st(y); nul.append((va[ae].sum(),va[~ae].sum()))
            for c,x in zip(cu,va): acc[c]=acc.get(c,0)+x/nn
        cu,va,ae=st(wid); nul=np.array(nul); o=(va[ae].sum(),va[~ae].sum())
        out[lab]={n:dict(o=float(o[j]),verh=float(o[j]/nul[:,j].mean()),z=float((o[j]-nul[:,j].mean())/nul[:,j].std())) for j,n in enumerate(('aehnlich','unaehnlich'))}
        if lab=='normal':
            d=va-np.array([acc.get(c,0) for c in cu]); s=np.argsort(-d); out['summe']=float(d.sum()); out['top']=[(ty[cu[k]//nw],ty[cu[k]%nw],int(va[k]),round(acc.get(cu[k],0),1)) for k in s[:12]]
    return out
if __name__=='__main__':
    res=[]
    with X(4) as ex:
        for r in ex.map(run,[(n,int(sys.argv[2])) for n in sys.argv[1].split(',')]):
            res.append(r); json.dump(res,open(sys.argv[3],'w'),indent=1)
            print(r['name'],*[f"{l}/{k} x{r[l][k]['verh']:.2f} z{r[l][k]['z']:.1f} |" for l in('normal','eng') for k in r[l]],flush=True)
            if r['name']=='Voynich': print(r['summe'],r['top'])
