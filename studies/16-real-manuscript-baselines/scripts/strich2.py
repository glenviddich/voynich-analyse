"""Gegenproben zu strich.py: (a) dieselbe Kuerzungsregel am 2.-4. Wort, (b) kuenstliche Zeilenanfaenge: Zeilen ohne ihr Erstwort, dann das neue Erstwort
veraendert: ZUSATZ (Glyph davor) oder TAUSCH (erstes Glyph ersetzt), Glyphen aus der echten Zeilenanfangsverteilung, Anteil q."""
import sys; sys.argv=['x','/dev/null']
import rand,zz,random,numpy as np
from strich import ab
from collections import Counter
from multiprocessing import Pool
gl=zz.TOK.findall
if __name__=='__main__':
    J=[]
    for n,Z,S,v in [t for t in rand.voynich() if 'mitte' in t[0]]:
        c=Counter(w for z in Z for w in z[1:]); 
        def quote(j): x=[(gl(z[j]),z[j]) for z in Z if len(z)>j+1]; return np.mean([len(g)>1 and c[''.join(g[1:])]>c[w]-(j>0) for g,w in x])
        print(n,'Anteil kuerzbar je Wortplatz',[round(float(quote(j)),2) for j in range(5)])
        K=[(z,s) for z,s in zip(Z,S) if len(z)>=5]; fg=[gl(z[0])[0] for z,_ in K]
        J.append((n+' ohne Erstwort',[z[1:] for z,_ in K],[s for _,s in K],True))
        for art in('ZUSATZ','TAUSCH'):
            for q in(.25,.5,1.):
                r=random.Random(4); Y=[]
                for z,_ in K:
                    z=list(z[1:])
                    if r.random()<q: g=gl(z[0]); z[0]=r.choice(fg)+''.join(g if art=='ZUSATZ' else g[1:])
                    Y.append(z)
                S2=[s for _,s in K]; W,a=ab(Y,gl); J+=[(f'{n} {art} q{q}',Y,S2,True),(f'{n} {art} q{q} gekuerzt {a:.2f}',W,S2,True)]
    with Pool(4) as p:
        for r in p.imap(rand.job,J): m=r['mittel']; print(r['name'],'L_anf %.0f len_anf %.2f hap_anf %.2f'%(m['L_anf'],m['len_anf'],m['hap_anf'])) if m else print(r['name'],'zu kurz')
