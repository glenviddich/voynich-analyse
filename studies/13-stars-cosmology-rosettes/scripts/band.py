"""Sternband je Seite automatisch suchen: Band (Breite 50–60 px, halbe Aufl.) im linken Drittel, dessen Sternspitzenzahl
der ZL-Sternzahl gleicht; bei mehreren das linkeste mit größter mittlerer Spitzenhöhe. Ergebnis daten/sternband.json."""
import os,sys,json
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lage2,q20
R=q20.load(); out={}
pages=sorted(set(r['page'] for r in R))
for pg in pages:
    nz=sum(1 for r in R if r['page']==pg and r['star']); g=lage2.load(pg); H,W=g.shape
    best=None; cand=[]
    for x0 in range(60,int(W*0.30),8):
        for w in (48,60):
            S=lage2.starpeaks(g,x0,x0+w,int(H*0.07),int(H*0.92))
            cand.append((abs(len(S)-nz),-np.mean([s['h'] for s in S]) if S else 0,x0,w,len(S)))
    cand.sort(); d,h,x0,w,n=cand[0]
    S=lage2.starpeaks(g,x0,x0+w,int(H*0.07),int(H*0.92))
    out[pg]=dict(x0=x0,x1=x0+w,n_bild=n,n_zl=nz,y=[round(s['yc']) for s in S])
    print(pg,x0,w,n,nz)
json.dump(out,open('../data/sternband.json','w'),indent=1)
