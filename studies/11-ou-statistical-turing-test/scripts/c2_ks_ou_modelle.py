"""Follow-up 1: KS readings V0-V2 (ks_varianten.py) for Ou's 16 non-neural models (setting it_ou = replication,
and zl_sauber = head-to-head) and the LSTM. Run values for V0/V1 come from the stored b1_*.json (30 runs);
block values for V2 need the texts, so C2_RUNS runs per model are regenerated with Ou's seeds (default 10).
Call: python3 c2_ks_ou_modelle.py <it_ou|zl_sauber>   -> ../data/c2_ks_<setting>.json"""
import os,sys,json
from multiprocessing import Pool
import numpy as np
import b1_ou_modelle as b1, gen_ou, ks_varianten as KV
st=sys.argv[1]; RB=int(os.environ.get('C2_RUNS','10'))
def _bv(run): return KV.block_values([x for x in run if len(x)>=2][:_N])
_N=None
def _init(n):
    global _N; _N=n
if __name__=='__main__':
    w,r,B=b1.basis(st); voyblk=KV.block_values(w)
    old=json.load(open(os.path.join(b1.D,f'b1_{st}.json')))['modelle']
    out={}
    with Pool(int(os.environ.get('C2_PROCS','2')),initializer=_init,initargs=(B.N,)) as p:
        for name,f in gen_ou.all_models(w,r,RB):
            g=f(); items=list(g.items()) if isinstance(g,dict) else [(name,g)]
            for nm,runs in items:
                bv=p.map(_bv,runs); bm2=[x for b in bv for x in b[0]]; bm3=[x for b in bv for x in b[1]]
                L=old[nm]['laeufe']; out[nm]=KV.evaluate([x['M2'] for x in L],[x['M3'] for x in L],bm2,bm3,B,voyblk)
                o=out[nm]; print(f"{nm:22s} M2 code {o['M2']['code_pass']:d} V0 {o['M2']['V0_pass']:d} V1 {o['M2']['V1_pass']:d} V2 {o['M2']['V2_pass']:d} (p {o['M2']['V2_p']:.3f}) | M3 code {o['M3']['code_pass']:d} V0 {o['M3']['V0_pass']:d} V1 {o['M3']['V1_pass']:d} V2 {o['M3']['V2_pass']:d} (p {o['M3']['V2_p']:.3f})",flush=True)
    json.dump(dict(setting=st,runs_block=RB,voynich_blocks=dict(M2=voyblk[0],M3=voyblk[1]),modelle=out),open(os.path.join(b1.D,f'c2_ks_{st}.json'),'w'),indent=1)
