"""M3-Kern: Transinformation (Miller-Madow) Bildmerkmal x Label-Merkmalsfamilie, Permutation der Labels innerhalb Schichten,
ein p-Wert über alle Kombinationen: Maximum der standardisierten MI (z je Kombination aus derselben Null), Gesamt-p = Anteil Nullläufe mit max z >= beobachtet.
(Erste Fassung mit min-p hatte bei 400 Permutationen eine Bindungs-Untergrenze von (1+Kombinationen)/401 > 0,005 -> Positivkontrolle 0; ersetzt.)
Fehlende Bildwerte ('' oder '?') werden je Kombination ausgelassen (Permutation trotzdem über alle Labels der Schicht)."""
import numpy as np
FAMS=['an','aus','len','hase','nw','stamm']
def mi_mm(x,y):
    """x,y int-Codes (>=0), gleiche Länge. Miller-Madow-korrigierte MI in bit."""
    n=len(x)
    if n==0: return 0.0
    kx=x.max()+1; ky=y.max()+1
    c=np.bincount(x*ky+y,minlength=kx*ky).reshape(kx,ky).astype(float)
    px=c.sum(1); py=c.sum(0)
    nz=c>0
    mi=(c[nz]*np.log2(c[nz]*n/(px[:,None]*py[None,:])[nz])).sum()/n
    # Miller-Madow: Bias (Kxy - Kx - Ky + 1)/(2 n ln2)
    b=(nz.sum()-(px>0).sum()-(py>0).sum()+1)/(2*n*np.log(2))
    return mi-b
def codes(vals):
    u={v:i for i,v in enumerate(sorted(set(vals)))}; return np.array([u[v] for v in vals]),u
def run(img,lab,strata,rng,nperm=5000,return_null=False):
    """img: dict name->list Werte (None = fehlt); lab: dict fam->list Werte; strata: Liste Schicht-Keys. Gibt Tabelle + Gesamt-p."""
    n=len(strata); st=np.array([hash(s) for s in strata])
    groups=[np.where(st==g)[0] for g in np.unique(st)]
    L={f:codes(v)[0] for f,v in lab.items()}
    I={}
    for k,v in img.items():
        ok=np.array([x not in (None,'','?') for x in v])
        if ok.sum()<10: continue
        cv,_=codes([x if x not in (None,'','?') else '_' for x in v]); I[k]=(cv,ok)
    combos=[(k,f) for k in I for f in L]
    def allmi(perm):
        return np.array([mi_mm(I[k][0][I[k][1]],L[f][perm][I[k][1]]) for k,f in combos])
    obs=allmi(np.arange(n))
    null=np.zeros((nperm,len(combos)))
    for r in range(nperm):
        perm=np.arange(n)
        for g in groups: perm[g]=rng.permutation(g)
        null[r]=allmi(perm)
    # p je Kombination (beschreibend)
    pc=(1+(null>=obs[None,:]).sum(0))/(nperm+1)
    # Gesamttest: Maximum der standardisierten MI über alle Kombinationen (z je Spalte aus der Null), stetig, keine Bindungsprobleme
    mu=null.mean(0); sd=null.std(0)+1e-12
    zo=((obs-mu)/sd).max(); zn=((null-mu)/sd).max(1)
    p_all=(1+(zn>=zo).sum())/(nperm+1)
    minp_null=zn
    tab=[dict(bild=k,label=f,mi=round(float(o),4),null_mittel=round(float(null[:,i].mean()),4),p=round(float(pc[i]),4)) for i,((k,f),o) in enumerate(zip(combos,obs))]
    out=dict(tabelle=sorted(tab,key=lambda d:d['p']),p_gesamt=round(float(p_all),5),min_p=round(float(pc.min()),5),max_z=round(float(zo),2),bestes=tab[int(pc.argmin())] if tab else None)
    if return_null: out['_null_minp']=minp_null
    return out
def direction(img_vals,lab_vals,half):
    """Residuen-Tabellen (O-E) je Hälfte, Korrelation der Residuen über gemeinsame Zellen (>0 = gleiche Richtung)."""
    import collections
    R=[]
    for h in (0,1):
        idx=[i for i in range(len(img_vals)) if half[i]==h and img_vals[i] not in (None,'','?')]
        c=collections.Counter((img_vals[i],lab_vals[i]) for i in idx); n=len(idx)
        a=collections.Counter(img_vals[i] for i in idx); b=collections.Counter(lab_vals[i] for i in idx)
        R.append({k:(c[k]-a[k[0]]*b[k[1]]/n)/max(1,n) for k in set((x,y) for x in a for y in b)})
    keys=sorted(set(R[0])&set(R[1]))
    if len(keys)<3: return None,len(keys)
    x=np.array([R[0][k] for k in keys]); y=np.array([R[1][k] for k in keys])
    if x.std()==0 or y.std()==0: return None,len(keys)
    return float(np.corrcoef(x,y)[0,1]),len(keys)
