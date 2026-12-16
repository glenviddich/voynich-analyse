"""Follow-up 2, step 3: calibrate the blueprint + Currier-block models on BOTH benches at once.
Composite text as in c4 (A pages from an A-inventory generator, B pages from a B-inventory generator), parameters for
A and B drawn independently (same grid as c3). Loss = study-03 surface distance (sum of 9) + 8 x Ou distance in the
corrected reading (mean of |slope ranks 1-500|/0.10, |M2|/0.10, |M3|/0.10, |M4|/0.02, length KS-D/0.05, |M6|/0.02,
M7 vs equal-block reference/0.05, |M8 classifier spread - Voynich|/0.05). Start points = the c3 per-language optima.
1 seed per point, best 5 AND the start point confirmed with 3 seeds (selection on one seed is noisy: guards against
picking a lucky point that is worse than the start). Call: python3 c5_gemeinsam.py <D|G>  -> ../data/c5_gemeinsam_<D|G>.json"""
import os,sys,json,random,time
from multiprocessing import Pool
import numpy as np
import c4_beide_pruefstaende as C4
import c3_kalibrierung as C3
import ou_metriken as om, altstats, wortlaenge as W
GEN=sys.argv[1]; C3.GEN=GEN; NPTS=int(os.environ.get('C5_N','150'))
def dkorr(o,B):
    s=[abs(o['slope500']-B.slope500)/.10,abs(o['M2']-B.H1c)/.10,abs(o['M3']-B.H1w)/.10,abs(o['M4']-B.sttr)/.02,o['ks_D']/.05,
       abs(o['M6']-B.npmi)/.02,o['M7_eq']/.05,abs(o['M8_sig']-B.sig)/.05]
    return float(np.mean(s))
_B=None;_VS=None
def _init():
    global _B,_VS
    _B=om.Basis(C4.w0,C4.recs); _VS=altstats.allstats(C4.w0,rnd=random.Random(131))
def ev(a):
    pA,pB,seed=a; G=W.GenDX if GEN=='D' else W.GenGX
    w=C4.cur(lambda L,x:G(x,inv=C4.inv(L),mode='PL',**(pA if L=='A' else pB)),seed)
    o=om.run_metrics(w,_B); s=altstats.allstats(w,rnd=random.Random(seed)); ab=float(sum(altstats.dist(s,_VS).values())); dk=dkorr(o,_B)
    return dict(pA=pA,pB=pB,seed=seed,abstand=ab,dkorr=dk,loss=ab+8*dk,r=s['r'],ou=o)
if __name__=='__main__':
    nm='DPL' if GEN=='D' else 'GPL'; sA=C4.cal(f'{nm}_cur','A'); sB=C4.cal(f'{nm}_cur','B')
    r=random.Random(1501 if GEN=='D' else 1502)
    pts=[(sA,sB)]+[(C3.sample(r),C3.sample(r)) for _ in range(NPTS)]; t=time.time()
    with Pool(int(os.environ.get('C5_PROCS','2')),initializer=_init) as p:
        res=p.map(ev,[(a,b,80000+i) for i,(a,b) in enumerate(pts)],chunksize=2)
        print('search done',round(time.time()-t),'s',flush=True)
        top=sorted(res[1:],key=lambda x:x['loss'])[:5]+[res[0]]
        conf=p.map(ev,[(x['pA'],x['pB'],90000+s) for x in top for s in range(3)])
    summ=[]
    for i,x in enumerate(top):
        cc=conf[3*i:3*i+3]
        summ.append(dict(start=(i==len(top)-1),pA=x['pA'],pB=x['pB'],loss=float(np.mean([c['loss'] for c in cc])),abstand=float(np.mean([c['abstand'] for c in cc])),
                         dkorr=float(np.mean([c['dkorr'] for c in cc])),r=float(np.mean([c['r'] for c in cc]))))
    summ.sort(key=lambda x:x['loss']); s0=res[0]
    json.dump(dict(gen=GEN,npts=NPTS,start=dict(loss=s0['loss'],abstand=s0['abstand'],dkorr=s0['dkorr']),best=summ[0],top5=summ,
                   alle=[{k:v for k,v in x.items() if k!='ou'} for x in res]),open(os.path.join(C4.DD,f'c5_gemeinsam_{GEN}.json'),'w'),indent=1)
    print(GEN,'start loss %.2f abst %.2f dk %.2f'%(s0['loss'],s0['abstand'],s0['dkorr']),'| best',{k:(round(v,3) if isinstance(v,float) else v) for k,v in summ[0].items()},flush=True)
