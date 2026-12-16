"""A1 (bestätigend): Markieren Sterne mitten im Absatz textliche Absatzgrenzen?
Einheit: Q20-Zeilen ohne ZL-Absatzanfang. S = mit Stern, U = ohne. k1 = Galgen am Zeilenanfang (p,t,k,f),
k2 = Länge der Vorzeile / Seitenmedian (kurz = Absatzende). Prüfgröße max(z1, z2) mit z gegen Permutationsnull
(Sternmarken innerhalb der Seite über Absatzmitte-Zeilen permutiert). Positiv-/Negativkontrolle laut PLAN.md."""
import os,sys,json,random
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import q20
sys.path.insert(0,os.environ.get('BL_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','06-labels-versus-images','scripts')))
from bparse import glyphs
SEED=20261216; NPERM=10000; NCTL=200
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
R=q20.load()
pages=sorted(set(r['page'] for r in R))
glen=lambda r: sum(len(glyphs(w)) for w in r['words'])
for pg in pages:
    L=[r for r in R if r['page']==pg]; med=np.median([glen(r) for r in L])
    for i,r in enumerate(L):
        r['gal']=int(bool(r['words']) and r['words'][0][:1] in 'ptkf')
        r['prev']=glen(L[i-1])/med if i>0 else np.nan
# Kalibrierung: echte Absatzanfänge vs Absatzmitte
st=[r for r in R if r['par_start'] and not np.isnan(r['prev'])]; mid=[r for r in R if not r['par_start']]
kal=dict(gal_start=np.mean([r['gal'] for r in st]),gal_mid=np.mean([r['gal'] for r in mid]),
         prev_start=float(np.nanmedian([r['prev'] for r in st])),prev_mid=float(np.nanmedian([r['prev'] for r in mid])))
# Absatzmitte-Zeilen je Seite
M={pg:[r for r in mid if r['page']==pg and not np.isnan(r['prev'])] for pg in pages}
def stat(flags):
    g=np.array([r['gal'] for pg in pages for r in M[pg]]); p=np.array([r['prev'] for pg in pages for r in M[pg]]); f=np.array(flags,bool)
    return g[f].mean()-g[~f].mean(), p[~f].mean()-p[f].mean()
def realflags(shift=0):
    out=[]
    for pg in pages:
        L=[r for r in R if r['page']==pg]
        idx={id(r):i for i,r in enumerate(L)}
        for r in M[pg]:
            i=idx[id(r)]+shift
            out.append(int(0<=i<len(L) and L[i]['star'] is not None))
    return out
def permnull(flags,rng,n):
    seg=[];k=0
    for pg in pages: seg.append((k,k+len(M[pg]))); k+=len(M[pg])
    f=np.array(flags); res=[]
    for _ in range(n):
        g=f.copy()
        for a,b in seg: g[a:b]=rng.permutation(g[a:b])
        res.append(stat(g))
    return np.array(res)
rng=np.random.default_rng(SEED)
flags=realflags(); obs=stat(flags); N=permnull(flags,rng,NPERM)
mu,sd=N.mean(0),N.std(0); zN=(N-mu)/sd; zmax=zN.max(1); zo=(np.array(obs)-mu)/sd
p=float((np.sum(zmax>=zo.max())+1)/(NPERM+1))
res=dict(kalibrierung=kal,n_mitte=int(sum(len(v) for v in M.values())),n_stern_mitte=int(sum(flags)),
         stern_mitte_je_seite={pg:int(sum(1 for r in M[pg] if r['star'])) for pg in pages},
         beob=dict(d_gal=obs[0],d_prev=obs[1],z=zo.tolist()),p_max=p,
         gal_S=float(np.mean([r['gal'] for pg in pages for r in M[pg] if r['star']])),
         gal_U=float(np.mean([r['gal'] for pg in pages for r in M[pg] if not r['star']])),
         prev_S=float(np.mean([r['prev'] for pg in pages for r in M[pg] if r['star']])),
         prev_U=float(np.mean([r['prev'] for pg in pages for r in M[pg] if not r['star']])))
# kritischer Wert für Kontrollen
crit=np.quantile(zmax,1-0.005)
# Positivkontrolle: echte Absatzanfänge (mit Stern, Vorzeile vorhanden) als Mitte-Zeilen einmischen
rr=random.Random(SEED); starts=[r for r in R if r['par_start'] and r['star'] and not np.isnan(r['prev'])]
U_all=[r for pg in pages for r in M[pg] if not r['star']]
def ctl(phi):
    hits=0
    for _ in range(NCTL):
        k=len([1 for f in flags if f]); nt=int(round(phi*k))
        S=rr.sample(starts,nt)+rr.sample(U_all,k-nt)
        sid={id(x) for x in S}
        # Datensatz: alle U_all + eingemischte Starts; je Seite
        pool={pg:[r for r in U_all if r['page']==pg]+[r for r in S if r['par_start'] and r['page']==pg] for pg in pages}
        g=[];pp=[];fl=[];seg=[];k0=0
        for pg in pages:
            for r in pool[pg]: g.append(r['gal']); pp.append(r['prev']); fl.append(id(r) in sid)
            seg.append((k0,len(fl))); k0=len(fl)
        g=np.array(g);pp=np.array(pp);fl=np.array(fl)
        def st2(f): return g[f].mean()-g[~f].mean(), pp[~f].mean()-pp[f].mean()
        o=np.array(st2(fl)); loc=np.random.default_rng(rr.randrange(1<<30)); NN=[]
        for _ in range(300):
            h=fl.copy()
            for a,b in seg: h[a:b]=loc.permutation(h[a:b])
            NN.append(st2(h))
        NN=np.array(NN); m_,s_=NN.mean(0),NN.std(0); zz=((NN-m_)/s_).max(1); zo2=((o-m_)/s_).max()
        hits+= (np.sum(zz>=zo2)+1)/301 < 0.01   # 300 Perm. -> Schwelle 0,01 (gröber, konservativ beschriftet)
    return hits/NCTL
res['positivkontrolle']={str(phi):ctl(phi) for phi in (0.3,0.5,0.7)}
res['negativkontrolle']=ctl(0.0)
res['hinweis_kontrollen']='Kontrollen mit 300 Permutationen und Schwelle p<0,01 (Rechenzeit); Hauptlauf 10000 Perm., Schwelle 0,005'
# Empfindlichkeit: Verschiebung ±1 nur f108v/f111r/f111v
sens={}
for sh in (-1,1):
    fl=realflags(sh); o=stat(fl); NN=permnull(fl,np.random.default_rng(SEED+sh),2000); m_,s_=NN.mean(0),NN.std(0)
    zz=((NN-m_)/s_).max(1); zo2=((np.array(o)-m_)/s_).max(); sens[str(sh)]=dict(beob=o,p=float((np.sum(zz>=zo2)+1)/2001),n_S=int(sum(fl)))
res['empfindlichkeit_verschiebung']=sens
json.dump(res,open(os.path.join(OUT,'a1.json'),'w'),indent=1,default=float)
print(json.dumps(res,indent=1,default=float))
