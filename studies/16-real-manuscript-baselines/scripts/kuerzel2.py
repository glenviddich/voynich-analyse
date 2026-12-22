"""Zweites Verfahren: welches Ende y verteilt sich auf dieselben Staemme wie X? Kosinus der Wurzelhaeufigkeiten s+X gegen s+y, y 0-3 Glyphen."""
import json,sys,numpy as np
from collections import Counter,defaultdict
import hss
def rang2(Z,gl,X,ymax=3,sig=None):
    N=Counter(tuple(gl(w)) for z in Z for w in z); a={g[:-1]:np.sqrt(c) for g,c in N.items() if g[-1]==X}; V=defaultdict(dict)
    for g,c in N.items():
        for k in range(0,min(ymax,len(g))+1):
            y=g[len(g)-k:]
            if y!=(X,): V[y][g[:len(g)-k]]=np.sqrt(c)
    na=np.sqrt(sum(v*v for v in a.values())); r=[]
    for y,b in V.items():
        gem=[s for s in a if s in b]
        if len(gem)<2: continue
        r.append((sum(a[s]*b[s] for s in gem)/na/np.sqrt(sum(v*v for v in b.values())),len(gem),''.join(y) or '(nichts)'))
    return sorted(r,reverse=True)
if __name__=='__main__':
    R=hss.laden(); t=u=n=0
    for e in json.load(open(sys.argv[1])):
        if e['X']=='&': continue
        r=rang2([x['ws'] for x in R[e['hs']]['zeilen']],hss.glyphen,e['X']); w=e['wahr'][0][0]; y=[q[2] for q in r]; n+=1; t+=y[:1]==[w]; u+=w in y[:3]
        print(e['hs'],e['X'],e['wahr'][:2],[(q[2],round(q[0],2),q[1]) for q in r[:4]],'TREFFER' if y[:1]==[w] else '')
    print(n,'Treffer',t,'Top3',u)
