"""S2 (Überschuss-Doppelung gegen Pflanzentyp) und S3 (chol-Familie seltener auf Wurzel-Seiten?), Kräuter A, Permutation innerhalb Lage ($Q).
Merkmale = zugelassene Konsenswerte aus daten/merkmale.json. Positivkontrollen nach Plan Abschnitt 10.
S2-Prüfgröße: max |z| über Merkmale (binär: Rangsummen-z, Rang: Spearman rho*sqrt(n-1)). Merkmalsvektoren als ganze Zeile vertauscht.
S3: einseitig, Mittel(Anteil Familie | wurzel2=1) - Mittel(| wurzel2=0), klein = alte Richtung."""
import sys,os,json,random; sys.path.insert(0,os.path.dirname(__file__))
import numpy as np, cc
from scipy.stats import rankdata
NP=int(os.environ.get('NPERM',5000)); NC=int(os.environ.get('NCTRL',200)); NPC=int(os.environ.get('NPERM_CTRL',1000))
M=json.load(open('../../10-chol-doubling-and-root-feature/data/merkmale.json'))['werte']
S1=json.load(open('../../10-chol-doubling-and-root-feature/data/s1.json'))
L=cc.load()
info={}
for d in L:
    if d['I']=='H' and d['L']=='A':
        g=info.setdefault(d['page'],dict(Q=d['Q'],n=0,fam=0))
        for w,ok,_ in d['toks']: g['n']+=1; g['fam']+= (ok and w in cc.FAM)
pages=[p for p in sorted(info) if any(p in M[k] for k in M)]
feats=sorted(M)
X=np.array([[M[k].get(p,np.nan) for k in feats] for p in pages],float)
Q=np.array([info[p]['Q'] for p in pages]); groups=[np.where(Q==q)[0] for q in sorted(set(Q))]
nw=np.array([info[p]['n'] for p in pages],float); fam=np.array([info[p]['fam'] for p in pages],float)
def zstat(y,x):
    m=~np.isnan(x); y=y[m]; x=x[m]; n=len(y)
    if len(set(x))==2:
        r=rankdata(y); n1=(x==1).sum(); n0=n-n1
        if n1==0 or n0==0: return 0.0
        U=r[x==1].sum()-n1*(n1+1)/2; mu=n1*n0/2
        # Bindungskorrektur
        _,c=np.unique(y,return_counts=True); var=n1*n0/12*((n+1)-(c**3-c).sum()/(n*(n-1)))
        return (U-mu)/np.sqrt(var) if var>0 else 0.0
    rx,ry=rankdata(x),rankdata(y); rho=np.corrcoef(rx,ry)[0,1]
    return rho*np.sqrt(n-1) if np.isfinite(rho) else 0.0
def perm_rows(rng):
    idx=np.arange(len(pages))
    for g in groups: idx[g]=rng.permutation(g)
    return idx
def s2(E,rng,nperm):
    obs=np.array([zstat(E,X[:,j]) for j in range(len(feats))]); T=np.abs(obs).max()
    cnt=0; pj=np.zeros(len(feats))
    for _ in range(nperm):
        Xp=X[perm_rows(rng)]; z=np.array([zstat(E,Xp[:,j]) for j in range(len(feats))])
        cnt+= np.abs(z).max()>=T; pj+= np.abs(z)>=np.abs(obs)
    return obs,(cnt+1)/(nperm+1),(pj+1)/(nperm+1)
def Evec(k):
    return np.array([S1[k]['E_seite'].get(p,0.0) for p in pages]), np.array([S1[k]['erw_seite'].get(p,0.0) for p in pages])
if __name__=='__main__':
    rng=np.random.default_rng(cc.SEED); out={'merkmale':feats,'seiten':len(pages)}
    E,expv=Evec('familie'); Ed,_=Evec('daiin')
    obs,p,pj=s2(E,rng,NP); obsd,pd,pjd=s2(Ed,rng,NP)
    out['S2']=dict(z={f:round(float(v),3) for f,v in zip(feats,obs)},p_gesamt=round(float(p),5),p_einzeln={f:round(float(v),4) for f,v in zip(feats,pj)},
        daiin_z={f:round(float(v),3) for f,v in zip(feats,obsd)},daiin_p_einzeln={f:round(float(v),4) for f,v in zip(feats,pjd)},daiin_p_gesamt=round(float(pd),5))
    print('S2',out['S2'],flush=True)
    # Positivkontrolle S2: auf Seiten mit Merkmal=1 zusätzliche Doppelungen, Ratenverhältnis R (Doppelungen je Wort, beobachtet+Überschuss)
    obsc=E+expv; pc={}
    for k in [f for f in feats if f!='teile']:
        j=feats.index(k); x=X[:,j]; on=(x==1); off=(x==0)
        rate_off=obsc[off].sum()/nw[off].sum(); pc[k]={}
        for R in (2,3,5):
            hits=0
            for r in range(NC):
                add=rng.poisson(np.where(on,(R-1)*rate_off*nw,0.0))
                o_,p_,_=s2(E+add,rng,NPC); hits+= p_<0.005
            pc[k][R]=hits/NC; print('PosK S2',k,R,hits/NC,flush=True)
    out['S2_positiv']=pc
    # S3
    j=feats.index('wurzel2'); x=X[:,j]; m=~np.isnan(x)
    share=fam/nw
    def d3(sh,xx): mm=~np.isnan(xx); return sh[mm][xx[mm]==1].mean()-sh[mm][xx[mm]==0].mean()
    o3=d3(share,x); cnt=0
    for _ in range(NP): cnt+= d3(share,X[perm_rows(rng),j])<=o3
    p3=(cnt+1)/(NP+1)
    out['S3']=dict(n_seiten=int(m.sum()),n_wurzel=int((x==1).sum()),anteil_wurzel=round(100*share[m][x[m]==1].mean(),2),anteil_rest=round(100*share[m][x[m]==0].mean(),2),
                   diff_pro100=round(100*o3,3),p_einseitig=round(float(p3),5))
    print('S3',out['S3'],flush=True)
    pk3={}
    for red in (0.2,0.3,0.4):
        hits=0
        for r in range(NC):
            f2=np.where(x==1,rng.binomial(fam.astype(int),1-red),fam); s2_=f2/nw; o=d3(s2_,x); c=0
            for _ in range(NPC): c+= d3(s2_,X[perm_rows(rng),j])<=o
            hits+= (c+1)/(NPC+1)<0.005
        pk3[red]=hits/NC; print('PosK S3',red,hits/NC,flush=True)
    out['S3_positiv']=pk3
    json.dump(out,open('../../10-chol-doubling-and-root-feature/data/s2s3.json','w'),indent=1)
