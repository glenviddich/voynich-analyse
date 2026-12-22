"""Startet v_folgen.py mit den Zusatzquellen aus quellen.py. Gleiche Aufrufparameter."""
import quellen,os,runpy,sys
sys.modules['w_paare']=quellen.w
import v_folgen,json
from concurrent.futures import ProcessPoolExecutor as X
if __name__=='__main__':
    res=[]
    with X(4) as ex:
        for r in ex.map(v_folgen.run,[(n,int(sys.argv[2])) for n in sys.argv[1].split(',')]):
            res.append(r); json.dump(res,open(sys.argv[3],'w'),indent=1); a=r['alle']; print(r['name'],' '.join(f"{k}: x{v['verh']:.2f} z{v['z']:.1f}" for k,v in a.items()),'pC %.4f'%a['C']['p'],flush=True)
