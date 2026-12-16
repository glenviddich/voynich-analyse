"""E4 (nur Zahlen): Rosetten-Labels (fRos L0 mit <!r:n>) je Rosette; Kennzahlen je Bildtyp (Strahlenstern / Sternfeld / Rest);
exakte Permutation über 9 Rosetten für o-Anlaut-Anteil und Trigramm-Ähnlichkeit innerhalb vs zwischen."""
import os,sys,json,re,csv,itertools
import numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,os.environ.get('BL_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','06-labels-versus-images','scripts')))
import bparse
from bparse import glyphs
ZL=os.environ['BL_ZL']; P,E=bparse.load(ZL)
raw=open(ZL,encoding='utf-8',errors='replace').read().splitlines()
ros=defaultdict(list)
for e in E:
    if e['page']=='fRos' and e['loc']=='L0':
        line=[l for l in raw if l.startswith(f"<fRos.{e['n']},")][0]; m=re.search(r'<!(\d):\d+>',line)
        if m: ros[int(m.group(1))]+=[w for w,u in zip(e['words'],e['unsure']) if not u]
T=list(csv.DictReader(open(os.path.join(os.path.dirname(__file__),'..','data','rosetten_typ.csv'))))
def kz(ws):
    first=ws
    return dict(n=len(ws),o_anlaut=float(np.mean([w.startswith('o') for w in ws])) if ws else None,
                ot_unter_o=float(np.mean([w.startswith('ot') for w in ws if w.startswith(('ot','ok'))])) if any(w.startswith(('ot','ok')) for w in ws) else None)
def tri(ws):
    c=Counter()
    for w in ws:
        g=['^']+glyphs(w)+['$']
        for i in range(len(g)-2): c[tuple(g[i:i+3])]+=1
    return c
R=list(range(1,10)); Tr=[tri(ros[r]) for r in R]; keys=sorted(set().union(*Tr)); ix={k:i for i,k in enumerate(keys)}
M=np.zeros((9,len(keys)))
for i,t in enumerate(Tr):
    for k,v in t.items(): M[i,ix[k]]=v
M/=np.linalg.norm(M,axis=1,keepdims=True); S=M@M.T; iu=np.triu_indices(9,1)
def sim(lab):
    """Typgruppe untereinander minus alle übrigen Paare."""
    lab=np.array(lab); same=((lab[:,None]==1)&(lab[None,:]==1))[iu]
    v=S[iu]; return v[same].mean()-v[~same].mean()
o=np.array([np.mean([w.startswith('o') for w in ros[r]]) for r in R])
res=dict(je_rosette={r:kz(ros[r]) for r in R})
for col in ('strahlenstern','sternfeld'):
    lab=[int(t[col]) for t in T]; k=sum(lab)
    od=o[np.array(lab)==1].mean()-o[np.array(lab)==0].mean(); sd=sim(lab); ge_o=ge_s=n=0
    for c in itertools.combinations(range(9),k):
        l=[1 if i in c else 0 for i in range(9)]; n+=1
        ge_o+= abs(o[np.array(l)==1].mean()-o[np.array(l)==0].mean())>=abs(od)-1e-12; ge_s+= sim(l)>=sd-1e-12
    res[col]=dict(rosetten=[r for r,l in zip(R,lab) if l],o_diff=float(od),p_o=ge_o/n,sim_diff=float(sd),p_sim=ge_s/n,kleinstes_p=1/n)
json.dump(res,open(os.path.join(os.path.dirname(__file__),'..','data','e4.json'),'w'),indent=1); print(json.dumps(res,indent=1))
