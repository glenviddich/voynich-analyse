"""Startet w_paare.py mit den Zusatzquellen aus quellen.py. Gleiche Aufrufparameter."""
import quellen,os,runpy,sys
sys.modules['w_paare']=quellen.w
import json
from multiprocessing import Pool
if __name__=='__main__':
    nn=int(sys.argv[2]); res=[]
    with Pool(4) as p:
        for r in p.imap_unordered(quellen.w.job,[(n,False,nn) for n in sys.argv[1].split(',')]):
            res.append(r); print(r['name'],r.get('fehler') or ' '.join(f"{k}: x{r[k]['verh']:.3f} z{r[k]['z']:.1f} p{r[k]['p']:.4f}" for k in('alle','A','B')),flush=True); json.dump(res,open(sys.argv[3],'w'),indent=1)
