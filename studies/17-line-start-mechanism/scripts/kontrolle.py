"""Eichung ohne echte Erstwoerter: kuenstliche Erstwoerter aus gewoehnlichen Innenwoertern (Position 3+) je Hand.
Glyphverteilung: Haeufigkeit der Erstglyphen am echten Zeilenanfang (nur Randverteilung). Aufruf: kontrolle.py AUSGABE LAEUFE"""
import sys,json,numpy as np,zmod,mcore as mc
from multiprocessing import Pool
from collections import Counter,defaultdict
ART=[('A',.2),('A',.5),('A',.8),('S',1.),('S',.5),('R',.5),('R',1.),('A+S',.2),('A+S',.5),('N',0)]
def job(a):
    H,art,f,seed=a; rng=np.random.default_rng([int(H),seed,ART.index((art,f))]); T=zmod.text(H); M=mc.main_lines(T); c=Counter(T[i]['w'][0][0] for i in M)
    # Kontrollwoerter: je Mitte-Zeile ein zufaelliges Innenwort, aus Training und Rohstoff entfernt
    T=[dict(d) for d in T]; F=[]
    for i in M:
        n=len(T[i]['w'])
        if n>=4: j=int(rng.integers(2,n-1)); F.append((T[i]['w'][j],T[i]['page'])); T[i]['w']=T[i]['w'][:j]+T[i]['w'][j+1:]
    dichte,voc,B=zmod.bau(T); innen=[T[i]['w'][j] for i,j in B]; nach=defaultdict(list)
    for w in innen: nach[w[0]].append(w)
    gs=[x for x in c if x in nach]; p=np.array([c[x] for x in gs],float); p/=p.sum(); X=[]
    for w,s in F:
        g=gs[rng.choice(len(gs),p=p)]; u=rng.random(); aus=nach[g][rng.integers(len(nach[g]))]
        if art=='A': w=(g,)+w if u<f else w
        if art=='R': w=(g,)+w[1:] if u<f and len(w)>1 else w
        if art=='S': w=aus if u<f else w
        if art=='A+S': w=(g,)+w if u<f else aus
        X.append((w,s))
    return (H,art,f,seed),zmod.pruefe(X,dichte,voc,innen,rng)
if __name__=='__main__':
    n=int(sys.argv[2]); J=[(H,a,f,s) for a,f in ART for H in '123' for s in range(n)]; R=[]
    with Pool(4) as p:
        for k,o in p.imap(job,J): R.append((k,o)); zmod.zeige(k,o) if k[3]==0 else 0
    json.dump(R,open(sys.argv[1],'w'))
