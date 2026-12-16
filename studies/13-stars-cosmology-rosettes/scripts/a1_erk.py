"""A1-Erkundung: Teilmengen (nur sterndichte Seiten f108v/f111r/f111v; ohne f103r/f116r) und Galgen-Einzelbuchstaben."""
import os,sys,json
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import q20
R=q20.load(); rng=np.random.default_rng(20261217)
mid=[r for r in R if not r['par_start'] and r['words']]
for r in mid: r['gal']=int(r['words'][0][:1] in 'ptkf')
def test(pages,n=10000):
    M=[r for r in mid if r['page'] in pages]; pg=np.array([r['page'] for r in M]); g=np.array([r['gal'] for r in M]); f=np.array([r['star'] is not None for r in M])
    obs=g[f].mean()-g[~f].mean(); cnt=0
    for _ in range(n):
        h=f.copy()
        for p in set(pg):
            ix=np.where(pg==p)[0]; h[ix]=rng.permutation(h[ix])
        cnt+= (g[h].mean()-g[~h].mean())>=obs
    return dict(n_mitte=len(M),n_stern=int(f.sum()),galgen_stern=int(g[f].sum()),galgen_ohne=int(g[~f].sum()),d=float(obs),p=(cnt+1)/(n+1))
allp=sorted(set(r['page'] for r in R))
res=dict(dicht=test({'f108v','f111r','f111v'}),ohne_f103r_f116r=test(set(allp)-{'f103r','f116r'}),
         erstes_zeichen_stern=dict(__import__('collections').Counter(r['words'][0][:1] for r in mid if r['star'])),
         erstes_zeichen_ohne=dict(__import__('collections').Counter(r['words'][0][:1] for r in mid if not r['star']).most_common(8)))
json.dump(res,open('../data/a1_erkundung.json','w'),indent=1); print(json.dumps(res,indent=1))
