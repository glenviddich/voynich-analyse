"""M1b-Erkundung: Sind Tierkreis-Nymphen-Labels (Lz) den Bio-Nymphen-Labels (Ln) ähnlicher als den Stern-Labels (Ls)?
Abstand = 1 - Kosinus der Glyphen-Trigramme (mit Wortgrenzen). Bereinigt: Label-Abstand minus Abstand der Nicht-Label-Texte derselben Seiten
(Lz: Ringtexte Cc der Tierkreisseiten; Ln: Fließtext der Ln-Seiten; Ls: Fließ-/Ringtext der Ls-Seiten). Bootstrap über Seiten (2000x).
Kennzahl D = bereinigt(Lz,Ls) - bereinigt(Lz,Ln) (>0: Lz näher an Ln)."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
def tri(ws):
    c=Counter()
    for w in ws:
        g=['^']+glyphs(w)+['$']
        for i in range(len(g)-2): c[tuple(g[i:i+3])]+=1
    return c
def dist(a,b):
    k=set(a)|set(b); va=np.array([a.get(x,0) for x in k],float); vb=np.array([b.get(x,0) for x in k],float)
    return 1-float(va@vb/np.linalg.norm(va)/np.linalg.norm(vb))
def bypage(loc,textloci):
    pg=sorted({e['page'] for e in E if e['loc']==loc})
    L={p:[w for e in E if e['page']==p and e['loc']==loc for w,u in zip(e['words'],e['unsure']) if not u] for p in pg}
    T={p:[w for e in E if e['page']==p and e['loc'].startswith(textloci) for w,u in zip(e['words'],e['unsure']) if not u] for p in pg}
    return pg,L,T
G={'Lz':bypage('Lz',('C','R')),'Ln':bypage('Ln',('P',)),'Ls':bypage('Ls',('P','C','R'))}
def D(sel):
    agg={k:(tri([w for p in sel[k] for w in G[k][1][p]]),tri([w for p in sel[k] for w in G[k][2][p]])) for k in G}
    adj=lambda a,b: dist(agg[a][0],agg[b][0])-dist(agg[a][1],agg[b][1])
    return adj('Lz','Ls')-adj('Lz','Ln'),dist(agg['Lz'][0],agg['Ln'][0]),dist(agg['Lz'][0],agg['Ls'][0]),adj('Lz','Ln'),adj('Lz','Ls')
full={k:G[k][0] for k in G}; d0=D(full)
bs=[D({k:list(rng.choice(G[k][0],len(G[k][0]))) for k in G})[0] for _ in range(2000)]
res=dict(D=round(d0[0],4),roh_Lz_Ln=round(d0[1],4),roh_Lz_Ls=round(d0[2],4),bereinigt_Lz_Ln=round(d0[3],4),bereinigt_Lz_Ls=round(d0[4],4),
         KI95=[round(float(x),4) for x in np.percentile(bs,[2.5,97.5])],seiten={k:len(G[k][0]) for k in G})
save('m1b_erkundung.json',res); print(res)
