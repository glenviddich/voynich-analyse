"""Test G: Gradtabellen gegen Tierkreis-Labels. Env GRAD (Skyscript-Seite deginf.html), Labels ../../06-labels-versus-images/data/zodiac_nymphen.csv."""
import os,re,html,csv,json
import numpy as np
from collections import defaultdict
t=open(os.environ['GRAD'],errors='ignore').read(); t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S); t=re.sub(r'</t[dr]>','|',t); t=re.sub(r'\s+','',html.unescape(re.sub('<[^>]+>','',t)))
S='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
rows=re.findall(r'(\d+)\|\|\|([MF])\*?\|+([LDSV])\|',t)
assert len(rows)>=355,len(rows)
tab=[];cur=[]
for d,g,l in rows:
    if int(d)==1 and cur: tab.append(cur);cur=[]
    cur.append((int(d),g,l))
tab.append(cur); print([len(x) for x in tab])
TERM=dict(Aries=[6,12,20,25,30],Taurus=[8,14,22,27,30],Gemini=[6,12,17,24,30],Cancer=[7,13,19,26,30],Leo=[6,11,18,24,30],Virgo=[7,17,21,28,30],Libra=[6,14,21,28,30],Scorpio=[7,11,19,24,30],Sagittarius=[12,17,21,26,30],Pisces=[12,16,19,28,30])
T={}
for s,x in zip(S,tab):
    if s not in TERM: continue
    g=['M']*30;l=['L']*30
    for d,a,b in x: g[d-1]=a;l[d-1]=b
    T[s]=dict(geschlecht=g,licht=l,bezirk=[str(int(np.searchsorted(TERM[s],d,side='left'))) for d in range(1,31)],dekan=[str(d//10) for d in range(30)])
SG=dict(f70v2='Pisces',f70v1='Aries',f71r='Aries',f71v='Taurus',f72r1='Taurus',f72r2='Gemini',f72r3='Cancer',f72v3='Leo',f72v2='Virgo',f72v1='Libra',f73r='Scorpio',f73v='Sagittarius')
E=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
F=dict(anlaut=lambda w:'ot' if w.startswith('ot') else 'ok' if w.startswith('ok') else 'x',e=lambda w:'e' in w,ende=lambda w:w[-1],laenge=lambda w:len(E.findall(w))>5)
lab=defaultdict(lambda:defaultdict(list))
for r in csv.DictReader(open('../../06-labels-versus-images/data/zodiac_nymphen.csv')): lab[SG[r['page']]][(r['page'],r['band'])].append(re.sub('[^a-z]','',r['label']) or 'o')
print({s:[len(x) for x in v.values()] for s,v in lab.items()})
def mi(a,b):
    a=np.unique(a,return_inverse=True)[1];b=np.unique(b,return_inverse=True)[1];H=np.zeros((a.max()+1,b.max()+1));np.add.at(H,(a,b),1);H/=len(a);q=H.sum(1,keepdims=True)*H.sum(0,keepdims=True);k=H>0;return (H[k]*np.log2(H[k]/q[k])).sum()
def onehot(x): 
    u,i=np.unique(x,return_inverse=True);return np.eye(len(u))[i]
def best(rings,tb):
    """Reihenfolge der Ringe wie gelistet und umgekehrt; je Ring dieselbe Richtung, Drehung global ueber die 30er-Folge (vereinfachte Freiheit)"""
    m=0;Y=onehot(tb)
    for o in (rings,rings[::-1]):
        for d in(1,-1):
            x=np.concatenate([r[::d] for r in o])[:30]; X=onehot(x);n=len(x)
            for k in range(30):
                H=X.T@np.roll(Y,k,0)[:n]/n;q=H.sum(1,keepdims=True)*H.sum(0,keepdims=True);z=H>0;m=max(m,(H[z]*np.log2(H[z]/q[z])).sum())
    return m
def stat(L,fn,tn): return sum(best(L[s],T[s][tn]) for s in L)
def lauf(a):
    f,tn=a; rng=np.random.default_rng(5); L={s:[np.array([str(F[f](w)) for w in v]) for v in lab[s].values()] for s in lab}
    sh=lambda L:{s:[rng.permutation(r) for r in v] for s,v in L.items()}
    o=stat(L,f,tn); nul=np.array([stat(sh(L),f,tn) for _ in range(150)]); mu,sd=nul.mean(),nul.std(); th=np.quantile(nul,.98)
    # Positivkontrolle: Merkmal folgt der Tabelle mit Treue q (zufaellige Drehung), sonst Zufall
    pk={}
    for q in(.6,.8):
        hit=0
        for r in range(10):
            M={}
            for s,v in L.items():
                x=np.concatenate(v);n=len(x);tb=np.roll(np.array(T[s][tn]),rng.integers(30))[:30];tb=np.resize(tb,n);u=np.unique(x);cat=np.unique(tb);mp={c:u[i%len(u)] for i,c in enumerate(cat)}
                y=np.array([mp[c] if rng.random()<q else rng.choice(x) for c in tb]);k=np.cumsum([len(r) for r in v])[:-1];M[s]=np.split(y,k)
            hit+=stat(M,f,tn)>th
        pk[q]=hit/10
    return dict(merkmal=f,tafel=tn,beob=float(o),null=float(mu),z=float((o-mu)/sd),p=float((1+(nul>=o).sum())/151),pk=pk,nz=((nul-mu)/sd).tolist())
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as X
    jobs=[(f,t) for f in F for t in('geschlecht','licht','bezirk','dekan')]
    with X(4) as ex: R=list(ex.map(lauf,jobs))
    zs=np.array([r['nz'] for r in R]); mx=zs.max(0)
    for r in R: r['p_max']=float((1+(mx>=r['z']).sum())/(len(mx)+1)); r.pop('nz'); print(r)
    json.dump(R,open('../data/g.json','w'),indent=1)
