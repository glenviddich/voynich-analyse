"""Follow-up 2, step 1: re-calibrate D and G after the word-length fix (wortlaenge.py).
Why: the fix changes what a mutation does (a replaced unit keeps position class and length), so the old D/G
parameters no longer fit (first check: D_PL near-copy locality 15.6 SC units off). Random search, 1 seed per point,
then the best 5 re-run with 3 seeds. Loss = study-03 surface distance (9 metrics, altstats.dist, incl. rigidity h2/h1)
+ word-length KS-D (tokens >= 2 glyphs, as Ou M5) / 0.02. The study-03 sequence/channel terms are NOT in the loss
(too slow); they are not part of either test bench used here.
Call: python3 c3_kalibrierung.py <D|G> <mode ''|P|PL> <inventory full|cur>   ->  ../data/c3_kalib_<D|G><mode>_<inv>.json
inventory 'cur' = calibrate separately on Currier A pages (A blocks) and Currier B pages (B blocks)."""
import os,sys,json,random,time
from multiprocessing import Pool
from scipy import stats
import wortlaenge as W, basis, altstats
GEN,MODE,INV=(sys.argv[1],(sys.argv[2] if sys.argv[2]!='-' else ''),sys.argv[3]) if len(sys.argv)>3 else ('G','PL','cur')   # defaults only when imported (c5)
NPTS=int(os.environ.get('C3_N','120')); OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
PAGES=basis.voynich()
def target(L):
    ws=[w for p in PAGES if L in (None,p['L']) for l in p['lines'] for w in l]
    return len(ws),altstats.allstats(ws,rnd=random.Random(131)),[len(w) for w in ws if len(w)>=2]
_T={}; _I={}
def _init():
    for L in ((None,) if INV=='full' else ('A','B')):
        _T[L]=target(L); _I[L]=W.full_inv() if L is None else W.currier_inv(L)
def sample(r):
    if GEN=='D': return dict(q=r.choice([0.3,0.5,0.6,0.7,0.8,0.9]),mut=r.choice([0.3,0.5,0.7,0.8,0.9,1.0]),K=r.choice([5,10,20,30]))
    return dict(pF=r.choice([0.15,0.2,0.25,0.35,0.5,0.65]),q=r.choice([0.5,0.7,0.8,0.85,0.9]),mutD=r.choice([0.6,0.8,0.9,1.0]),K=r.choice([10,15,20,30]),
                e=r.choice([0.0,0.5,0.9]),Np=r.choice([1000,3000]),a=r.choice([0.7,0.8,1.0]),m=r.choice([10,20,30,40,60]),n=r.choice([10,15,25,60]),
                r_new=r.choice([0.2,0.3,0.6,1.0]),mutF=r.choice([0.3,0.6]),betaF=r.choice([0.0,1.0]))
def ev(a):
    par,seed,L=a; n,vs,vl=_T[L]
    g=(W.GenDX if GEN=='D' else W.GenGX)(seed,inv=_I[L],mode=MODE,**par); ws=[g.step() for _ in range(n)]
    s=altstats.allstats(ws,rnd=random.Random(seed)); d=altstats.dist(s,vs)
    ks=float(stats.ks_2samp(vl,[len(w) for w in ws if len(w)>=2]).statistic); dist=sum(d.values())
    return dict(par=par,seed=seed,L=L,dist=dist,ks=ks,loss=dist+ks/0.02,st=s)
if __name__=='__main__':
    _init(); Ls=(None,) if INV=='full' else ('A','B'); r=random.Random(1301+len(MODE)+(0 if GEN=='D' else 7))
    base=dict(q=0.8,mut=0.8,K=10) if GEN=='D' else dict(basis.GPAR)
    pars=[base]+[sample(r) for _ in range(NPTS)]; t=time.time(); out={}
    with Pool(int(os.environ.get('C3_PROCS','2')),initializer=_init) as p:
        for L in Ls:
            res=p.map(ev,[(pp,50000+i,L) for i,pp in enumerate(pars)],chunksize=4)
            top=sorted(res,key=lambda x:x['loss'])[:5]
            conf=p.map(ev,[(x['par'],60000+s,L) for x in top for s in range(3)])
            summ=[]
            for i,x in enumerate(top):
                cc=conf[3*i:3*i+3]
                summ.append(dict(par=x['par'],loss=sum(c['loss'] for c in cc)/3,dist=sum(c['dist'] for c in cc)/3,ks=sum(c['ks'] for c in cc)/3,
                                 r=sum(c['st']['r'] for c in cc)/3,st={k:sum(c['st'][k] for c in cc)/3 for k in cc[0]['st']}))
            summ.sort(key=lambda x:x['loss']); b0=res[0]
            out[str(L)]=dict(best=summ[0],top5=summ,start=dict(par=b0['par'],loss=b0['loss'],dist=b0['dist'],ks=b0['ks'],r=b0['st']['r']),
                            alle=[dict(par=x['par'],loss=x['loss'],dist=x['dist'],ks=x['ks'],r=x['st']['r']) for x in res],target_r=_T[L][1]['r'] if L in _T else None)
            print(GEN,MODE,L,'start',round(b0['loss'],1),round(b0['dist'],1),round(b0['ks'],3),'| best',{k:(round(v,3) if isinstance(v,float) else v) for k,v in summ[0].items() if k!='st'},round(time.time()-t),'s',flush=True)
    json.dump(dict(gen=GEN,mode=MODE,inv=INV,npts=NPTS,result=out),open(os.path.join(OUT,f'c3_kalib_{GEN}{MODE or "0"}_{INV}.json'),'w'),indent=1)
