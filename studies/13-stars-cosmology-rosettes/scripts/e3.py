"""E3 (Erkundung): Ähneln sich Kosmologie-Diagramme der Hand 4 mit gleichem Mittelbild textlich mehr?
Einheit = Seite (alle Wörter aller Loci). Ähnlichkeit = Kosinus Glyphen-Trigramme (mit Wortgrenzen).
Prüfgröße = mittlere Ähnlichkeit innerhalb Typ minus zwischen Typen. Null: Typen permutiert (2 Typen exakt, 4 Typen 10 000×).
Nachweisgrenze: je Typ ein Markerwort in q = 10/20/40 % der Wortstellen einsetzen, 100 Läufe."""
import os,sys,json,itertools,csv,random
import numpy as np
sys.path.insert(0,os.environ.get('BL_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','06-labels-versus-images','scripts')))
import bparse
from bparse import glyphs
from collections import Counter
P,E=bparse.load(os.environ['BL_ZL'])
D=list(csv.DictReader(open(os.path.join(os.path.dirname(__file__),'..','data','kosmo_diagrammtyp.csv'))))
pages=[d['seite'] for d in D]
W={pg:[w for e in E if e['page']==pg for w,u in zip(e['words'],e['unsure']) if not u] for pg in pages}
def tri(ws):
    c=Counter()
    for w in ws:
        g=['^']+glyphs(w)+['$']
        for i in range(len(g)-2): c[tuple(g[i:i+3])]+=1
    return c
def cosm(words):
    T=[tri(words[p]) for p in pages]; keys=sorted(set().union(*T)); ix={k:i for i,k in enumerate(keys)}
    M=np.zeros((len(pages),len(keys)))
    for i,t in enumerate(T):
        for k,v in t.items(): M[i,ix[k]]=v
    M/=np.linalg.norm(M,axis=1,keepdims=True); return M@M.T
iu=np.triu_indices(len(pages),1)
def stat(S,lab):
    lab=np.array(lab); same=(lab[:,None]==lab[None,:])[iu]; v=S[iu]; return v[same].mean()-v[~same].mean()
def p_exact2(S,lab):
    k=sum(lab); obs=stat(S,lab); ge=0; n=0
    for c in itertools.combinations(range(len(lab)),k):
        l=[0]*len(lab)
        for i in c: l[i]=1
        n+=1; ge+= stat(S,l)>=obs-1e-12
    return obs,ge/n
def p_perm(S,lab,n=10000,seed=1):
    r=np.random.default_rng(seed); obs=stat(S,lab); ge=sum(stat(S,r.permutation(lab))>=obs-1e-12 for _ in range(n)); return obs,(ge+1)/(n+1)
S=cosm(W)
g2=[int(d['gesicht_mitte']) for d in D]; t4=[d['typ4'] for d in D]
res=dict(n_woerter={p:len(W[p]) for p in pages})
res['gesicht']=dict(zip(('d','p'),p_exact2(S,g2)))
res['typ4']=dict(zip(('d','p'),p_perm(S,t4)))
# Nachweisgrenze (2 Typen): Markerwort je Typ
rr=random.Random(20261216); pk={}
for q in (0.1,0.2,0.4):
    hits=0
    for _ in range(100):
        W2={}
        for p,gl in zip(pages,g2):
            mk='qokchodam' if gl else 'shotaral'
            W2[p]=[mk if rr.random()<q else w for w in W[p]]
        hits+= p_exact2(cosm(W2),g2)[1]<0.01
    pk[str(q)]=hits/100
res['nachweis_2typen']=pk
json.dump(res,open(os.path.join(os.path.dirname(__file__),'..','data','e3.json'),'w'),indent=1); print(json.dumps(res,indent=1))
