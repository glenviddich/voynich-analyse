"""Gemeinsame Bausteine für die Auswertung der Neukodierung (Plan tierkreis-kodierung/PLAN.md).
- Laden: Label-Tabelle (daten/nymphen_v2.csv), Kodierungen (CSV laut KODIERBUCH_V2), Stolfi-Gegenstück.
- Label-Familien wie M3 (bilder/scripts/bcommon.feats), Statistik wie bilder/scripts/m3core.py,
  hier vektorisiert über Permutationen (gleiche Größe: Miller-Madow-MI, max standardisierte MI). Gleichheit mit m3core wird in t3 geprüft.
Konfiguration über Umgebung: BL_ZL (ZL-Datei), BL_SKRIPTE (Ordner bilder/skripte)."""
import os,sys,csv,re,json
import numpy as np
from collections import Counter
BASE='../../08-zodiac-figure-coding'
sys.path.insert(0,os.environ.get('BL_SKRIPTE','../../06-labels-versus-images/scripts'))
os.environ.setdefault('BL_ZL','../../../data/external/ZL.txt')
from bcommon import feats, ed1   # noqa: E402
FAMS=['an','aus','len','hase','nw','stamm']
FE=['halteschnur','freier_schweif','stern_lage','strahlen','gefaess','kleid','kopf','blick','brueste','arm_frei']
MISS=('','?',None)
def rows():
    R=list(csv.DictReader(open(os.path.join(BASE,'data','nymphen_v2.csv'))))
    for r in R:
        h=int(r['clock'][:2])%12; r['half']=0 if h<6 else 1
    return R
def load_coding(path):
    """CSV -> {id: {merkmal: wert}}; Strahlen auf <=7/>=8; keine Zielfigur -> alles '?'."""
    out={}
    for r in csv.DictReader(open(path)):
        d={}
        none=(r.get('ziel','ja')=='nein') or ('keine Zielfigur' in (r.get('notiz') or ''))
        for f in FE:
            v=(r.get(f) or '').strip()
            if none: v='?'
            if f=='strahlen' and v not in MISS:
                try: v='<=7' if int(float(v))<=7 else '>=8'
                except ValueError: v='?'
            d[f]=v if v else '?'
        out[r['id'].strip()]=d
    return out
def stolfi_gold(r):
    """Stolfi-Werte für die Merkmale mit Gegenstück. schweif_oder = halteschnur ODER freier_schweif."""
    g={}
    g['brueste']={'yes':'j','no':'n'}.get(r['st_brst'],'?')
    m=re.match(r'(\d+)',r['st_rays']); g['strahlen']=('<=7' if int(m.group(1))<=7 else '>=8') if (m and '?' not in r['st_rays']) else '?'
    if r['st_tail'] in ('yes','no'): g['schweif_oder']='j' if r['st_tail']=='yes' else 'n'
    elif r['st_rays'].endswith('t'): g['schweif_oder']='j'
    elif re.fullmatch(r'\d+',r['st_rays']): g['schweif_oder']='n'
    else: g['schweif_oder']='?'
    g['kleid']={'yes':'j','no':'n'}.get(r['st_dres'],'?')
    nt=r['st_notes'].lower()
    g['kopf']='bedeckt' if re.search(r'crown|hat|cap|veil|headdress|kerchief|hood|turban',nt) else '?'
    return g
def kappa(a,b):
    P=[(x,y) for x,y in zip(a,b) if x not in MISS and y not in MISS]; n=len(P)
    if n==0: return None,0
    po=sum(x==y for x,y in P)/n; ca=Counter(x for x,_ in P); cb=Counter(y for _,y in P)
    pe=sum(ca[k]*cb[k] for k in set(ca)|set(cb))/n**2
    return (round((po-pe)/(1-pe),3) if pe<1 else None),n
def codes(vals):
    u={v:i for i,v in enumerate(sorted(set(vals)))}; return np.array([u[v] for v in vals]),u
def mi_batch(x,Y,kx,ky):
    """x: (n,) int; Y: (P,n) int. Miller-Madow-MI je Zeile, identisch zu m3core.mi_mm."""
    P,n=Y.shape
    idx=(np.arange(P)[:,None]*(kx*ky)+x[None,:]*ky+Y).ravel()
    c=np.bincount(idx,minlength=P*kx*ky).reshape(P,kx,ky).astype(float)
    px=c.sum(2); py=c.sum(1)
    with np.errstate(divide='ignore',invalid='ignore'):
        t=c*np.log2(c*n/(px[:,:,None]*py[:,None,:]))
    t[c==0]=0
    mi=t.sum((1,2))/n
    b=((c>0).sum((1,2))-(px>0).sum(1)-(py>0).sum(1)+1)/(2*n*np.log(2))
    return mi-b
def perms(strata,rng,nperm):
    st=np.array([hash(s) for s in strata]); n=len(st)
    groups=[np.where(st==g)[0] for g in np.unique(st)]
    M=np.tile(np.arange(n),(nperm,1))
    for g in groups:
        if len(g)<2: continue
        M[:,g]=g[np.argsort(rng.random((nperm,len(g))),axis=1)]
    return M
def run(img,lab,strata,rng,nperm=5000,M=None):
    """Wie m3core.run: max standardisierte MI über alle Kombinationen, Null = Permutation der Labels in Schichten."""
    n=len(strata)
    if M is None: M=perms(strata,rng,nperm)
    L={f:codes(v)[0] for f,v in lab.items()}
    combos=[];obs=[];null=[]
    for k,v in img.items():
        ok=np.array([x not in MISS for x in v])
        if ok.sum()<10: continue
        cv,_=codes([x if x not in MISS else '_' for x in v]); xo=codes(list(cv[ok]))[0]
        for f,lv in L.items():
            ky=lv.max()+1; kx=xo.max()+1
            obs.append(mi_batch(xo,lv[ok][None,:],kx,ky)[0])
            null.append(mi_batch(xo,lv[M][:,ok],kx,ky)); combos.append((k,f))
    obs=np.array(obs); null=np.array(null).T
    pc=(1+(null>=obs[None,:]).sum(0))/(M.shape[0]+1)
    mu=null.mean(0); sd=null.std(0)+1e-12
    zo=((obs-mu)/sd).max(); zn=((null-mu)/sd).max(1)
    p_all=(1+(zn>=zo).sum())/(M.shape[0]+1)
    tab=[dict(bild=k,label=f,mi=round(float(o),4),null_mittel=round(float(mu[i]),4),z=round(float((o-mu[i])/sd[i]),2),p=round(float(pc[i]),4)) for i,((k,f),o) in enumerate(zip(combos,obs))]
    return dict(tabelle=sorted(tab,key=lambda d:d['p']),p_gesamt=round(float(p_all),5),max_z=round(float(zo),2),kombinationen=len(combos))
