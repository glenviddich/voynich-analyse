"""C1-Ursache, Teil b: O/E-Matrix Erst-Token (Mitte-Paare), Zerlegung gleiches Token vs gleiche Gruppe, Lag 2, Bezug auf Zeileninhalt."""
import zz,numpy as np,collections,json
from c1a import L,pages,pairs,MID,G1,rng
P=pairs(MID); top=['d','o','y','q','s','t','p','sh','ch','k','l']
ft=np.array([d['ft'] for d in L],dtype=object)
def perm_counts(P,nperm=500):
    obs=collections.Counter((ft[a],ft[b]) for a,b in P); acc=collections.Counter()
    for _ in range(nperm):
        f2=ft.copy()
        for idx in pages.values():
            v=f2[idx]; rng.shuffle(v); f2[idx]=v
        acc.update((f2[a],f2[b]) for a,b in P)
    return obs,{k:v/nperm for k,v in acc.items()}
obs,exp=perm_counts(P)
print('O/E Zeile=Vorzeile, Spalte=Zeile')
print('     '+' '.join(f'{c:>5}' for c in top))
for r in top: print(f'{r:>4} '+' '.join(f'{obs[(r,c)]/max(exp.get((r,c),0),1e-9):5.2f}' for c in top))
same=sum(v for (a,b),v in obs.items() if a==b); same_e=sum(v for (a,b),v in exp.items() if a==b)
grp=lambda t:'V' if t in G1 else 'K'
sg=sum(v for (a,b),v in obs.items() if a!=b and grp(a)==grp(b)); sg_e=sum(v for (a,b),v in exp.items() if a!=b and grp(a)==grp(b))
print('gleiches Token',same,round(same_e,1),' gleiche Gruppe, anderes Token',sg,round(sg_e,1))
out=dict(same=[same,same_e],samegroup_other=[sg,sg_e],OE={f'{r}>{c}':round(obs[(r,c)]/max(exp.get((r,c),0),1e-9),2) for r in top for c in top})
# Lag 2 (Zeile t-2 -> t, beide Mitte)
P2=[]
for idx in pages.values():
    for a,b,c in zip(idx,idx[1:],idx[2:]):
        if MID(L[a],L[b]) and MID(L[b],L[c]): P2.append((a,c))
from c1a import test
out['lag2']=test(P2); print('lag2',out['lag2'])
# Zeileninhalt: Anteil V-Anfänge unter Binnenwörtern der Vorzeile vs Gruppe des Erst-Tokens
TOK=zz.TOK
for d in L:
    inn=[TOK.findall(w)[0] for w in d['ws'][1:]]
    d['vin']=np.mean([t in G1 for t in inn]) if inn else np.nan
    d['v2']= (TOK.findall(d['ws'][1])[0] in G1) if len(d['ws'])>1 else None
xs=[(L[a]['vin'],L[b]['ft'] in G1) for a,b in P if not np.isnan(L[a]['vin'])]
x=np.array([a for a,_ in xs]); y=np.array([b for _,b in xs],float)
out['corr_Binnen_Vorzeile_vs_Erst']=float(np.corrcoef(x,y)[0,1])
xs=[(L[b]['vin'],L[b]['ft'] in G1) for a,b in P if not np.isnan(L[b]['vin'])]
x=np.array([a for a,_ in xs]); y=np.array([b for _,b in xs],float)
out['corr_Binnen_selbe_Zeile_vs_Erst']=float(np.corrcoef(x,y)[0,1])
# Zweites Wort der Vorzeile -> Erst-Token
xs=[(L[a]['v2'],L[b]['ft'] in G1) for a,b in P if L[a]['v2'] is not None]
c=collections.Counter(xs); out['Zweitwort_Vorzeile_x_Erst']={str(k):v for k,v in c.items()}
# Erst-Token Vorzeile -> zweites Wort dieser Zeile
xs=[(L[a]['ft'] in G1,L[b]['v2']) for a,b in P if L[b]['v2'] is not None]
c=collections.Counter(xs); out['Erst_Vorzeile_x_Zweitwort']={str(k):v for k,v in c.items()}
for k in ('lag2','corr_Binnen_Vorzeile_vs_Erst','corr_Binnen_selbe_Zeile_vs_Erst','Zweitwort_Vorzeile_x_Erst','Erst_Vorzeile_x_Zweitwort'): print(k,out[k])
json.dump(out,open('c1b.json','w'),indent=1)
