"""C1-Ursache, Teil f: senkrechte Selbstvermeidung des Erstzeichens je Hälfte/Hand/Seitentyp (Strata Seite+Position)."""
import numpy as np,collections,json
from c1a import L,pairs,MID,rng
groups=collections.defaultdict(list)
for i,d in enumerate(L): groups[(d['page'],d['pc'])].append(i)
lab=np.array([d['ft'] for d in L],dtype=object)
def oe(P,nperm=500):
    st=lambda l:np.mean([l[a]==l[b] for a,b in P]); o=st(lab); s=[]
    for _ in range(nperm):
        l2=lab.copy()
        for idx in groups.values(): v=l2[idx]; rng.shuffle(v); l2[idx]=v
        s.append(st(l2))
    s=np.array(s); return dict(n=len(P),obs=round(float(o),3),erw=round(float(s.mean()),3),OE=round(float(o/s.mean()),2),p_klein=round(float((1+(s<=o).sum())/(nperm+1)),3))
out={}
F=[('A',lambda d:d['L']=='A'),('B',lambda d:d['L']=='B')]+[('H'+h,(lambda h:lambda d:d['H']==h)(h)) for h in '123']+[('I_'+i,(lambda i:lambda d:d['I']==i)(i)) for i in 'HSBPT']
for k,f in F:
    out[k]=oe(pairs(lambda a,b,f=f:MID(a,b) and f(b))); print(k,out[k],flush=True)
json.dump(out,open('c1f.json','w'),indent=1)
