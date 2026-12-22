"""Erkundung: Faellt unter q das Zeichen WEG, oder stehen dort mehr ch/sh-Woerter? Anteile an ALLEN Folgezeilen ab 3. Absatzzeile, 95-%-Spanne ueber Seiten."""
import numpy as np, wahl as W
L=W.zeilen(); rng=np.random.default_rng(1); T=[]
for d in L:
    if d['pos']<2 or not d['ok']: continue
    o=L[d['i']-1]['g'][0]; z=W.zerlege(d['g'][0]); T.append((d['H'],d['page'],o[0]=='q',z is not None and z[0]=='-',z is not None and z[0]!='-',d['g'][0][0]=='q'))
for h in ('1','2','3','123'):
    S=[t for t in T if t[0] in h]; pg=sorted({t[1] for t in S}); M=np.zeros((len(pg),2,4)); ix={p:i for i,p in enumerate(pg)}
    for t in S: M[ix[t[1]],int(t[2])]+=[1,t[3],t[4],t[5]]
    B=M[rng.integers(len(pg),size=(3000,len(pg)))].sum(1)
    for j,n in((1,'ch/sh nackt'),(2,'ch/sh mit Zeichen'),(3,'q-Wort')):
        r=[M[:,a,j].sum()/M[:,a,0].sum() for a in(1,0)]; D=B[:,1,j]/B[:,1,0]-B[:,0,j]/B[:,0,0]
        print('Hand',h,'%-18s unter q %.3f, sonst %.3f, Differenz %.3f [%.3f %.3f]'%(n,*r,r[0]-r[1],*np.percentile(D,(2.5,97.5))),'n',int(M[:,1,0].sum()),int(M[:,0,0].sum()))
