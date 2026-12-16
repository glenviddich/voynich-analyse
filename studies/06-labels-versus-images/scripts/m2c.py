"""M2c (Erkundung): Ls (76) und Lz (299) gegen Absatz-Erstwörter im Sterne-Teil Q20.
Kennzahl: Anteil der Labels (erstes Wort), die in der Menge der Q20-Absatz-Erstwörter vorkommen (Stufe a, b).
Vergleich: gleich viele zufällige Q20-Wörter (nicht Absatz-erst) mit gleichem Anlaut-Glyph wie das jeweilige Absatz-Erstwort, 2000x."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
q20=[e for e in E if e['meta'].get('Q')=='T' and e['loc'].startswith('P')]
pf=[];rest=[]
for e in q20:
    ws=[w for w,u in zip(e['words'],e['unsure']) if not u]
    if not ws: continue
    if e['par'] or e['sep']=='@': pf.append(ws[0]); rest+=ws[1:]
    else: rest+=ws
byfirst=defaultdict(list)
for w in rest: byfirst[glyphs(w)[0]].append(w)
res=dict(n_absatz_erst=len(pf),q20_lage=sorted({e['page'] for e in q20})[:3])
for name,loc in (('Ls','Ls'),('Lz','Lz')):
    L=[e['words'][0] for e in E if e['loc']==loc and e['words'] and not e['unsure'][0]]
    r={}
    for st in 'ab':
        def rate(S):
            S=set(S)
            return np.mean([ (w in S) if st=='a' else any(ed1(w,x) for x in S) for w in L])
        obs=rate(pf)
        nl=[rate([rng.choice(byfirst[glyphs(w)[0]]) if byfirst[glyphs(w)[0]] else w for w in pf]) for _ in range(2000 if st=='a' else 300)]
        r[st]=dict(beob=round(float(obs),3),zufall=round(float(np.mean(nl)),3),faktor=round(float(obs/np.mean(nl)),2) if np.mean(nl) else None,p=round(float((1+np.sum(np.array(nl)>=obs))/(len(nl)+1)),4))
    res[name]=dict(n=len(L),**r); print(name,res[name],flush=True)
save('m2c.json',res)
