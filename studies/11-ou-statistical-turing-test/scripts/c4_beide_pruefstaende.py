"""Follow-up 2, step 2: word-length fix + Currier-specific blocks against BOTH test benches at once.
Bench 1 = Ou's 8 metrics (ou_metriken.run_metrics; code rules + corrected readings M1 ranks 1-500, M7 equal blocks,
M8 classifier spread) + KS readings V1/V2 for M2/M3 (ks_varianten.py).
Bench 2 = study-03 surface distance (altstats, 9 metrics incl. rigidity h2/h1, near-copy locality, edge coupling).
Setting as b2_unsere.py: ZL 3b, paragraph loci, <-> = word break, tokens < 2 glyphs dropped (also in the Voynich
reference for bench 2, so both sides are cut the same way). 30 runs per model, seeds 70001+i as b2.
Parameters of the new models = best confirmed point of c3_kalibrierung.py (../data/c3_kalib_*.json).
Models:
  D, G               original generators, original parameters (reference; = b2 D, G)
  D_P, G_P           position-class units, re-calibrated
  D_PL, G_PL         blueprint (k units + unit lengths from a real word), re-calibrated
  G_cur              Currier-specific blocks only: A pages from an A-inventory G (study-03 G_A parameters),
                     B pages from a B-inventory G (GPAR); no length fix
  D_PL_cur, G_PL_cur blueprint fix + Currier-specific blocks, parameters calibrated separately on A and B pages
  D_PL_cur_gem, G_PL_cur_gem  same, parameters calibrated on both benches at once (c5_gemeinsam.py), if present
  H5a, H5b           reference: study 12 models H5a/H5b (genh4.GenH4, parameters from studies/12 data/t7_h5*_ou.json)
Bench 2 is reported twice: 'abstand' on the >=2-glyph stream vs the >=2-glyph Voynich text (same cut as bench 1) and
'abstand03' on the raw stream vs the full Voynich text exactly as in studies 03/12 (comparable with H5's 5.6).
Call: python3 c4_beide_pruefstaende.py   -> ../data/c4_beide.json"""
import os,sys,json,random,time
from multiprocessing import Pool
import numpy as np
from scipy import stats
HERE=os.path.dirname(os.path.abspath(__file__)); DD=os.path.join(HERE,'..','data')
import wortlaenge as W  # first: puts study-03 scripts (basis, altstats) on the path
import korpus_it,ou_metriken as om,ks_varianten as KV,altstats,basis
R=int(os.environ.get('OU_RUNS','30'))
w0,recs=korpus_it.load(os.environ['OU_ZL'],modus='sauber',loci='P'); N=len(w0)
plan=[];seen={}
for r in recs:
    if r['folio'] not in seen: seen[r['folio']]=len(plan); plan.append([0,r['currier'],r['section']])
    plan[seen[r['folio']]][0]+=len(r['words'])
GA=json.load(open(os.path.join(HERE,'..','..','03-channel-search-and-generators','data','k8A_gpar_A.json')))
def cal(name,L='None'): return json.load(open(os.path.join(DD,f'c3_kalib_{name}.json')))['result'][L]['best']['par']
RAW=[]   # raw stream (incl. 1-glyph tokens) of the text generated last in this process, for bench 2 'abstand03'
def take(g,n):
    out=[]
    while len(out)<n:
        x=g.step(); RAW.append(x)
        if len(x)>=2: out.append(x)
    return out
def strom(g): RAW.clear(); return take(g,N)
def cur(mk,seed):
    gs={};out=[]; RAW.clear()
    for n,c,sec in plan:
        k='A' if c=='A' else 'B'
        if k not in gs: gs[k]=mk(k,seed*10+len(gs))
        out+=take(gs[k],n)
    return out[:N]
sys.path.insert(0,os.environ.get('CH_SKRIPTE',os.path.join(HERE,'..','..','12-chunaev-copy-metrics','scripts')))
H5DIR=os.path.join(HERE,'..','..','12-chunaev-copy-metrics','data')
_PAGES=None
def h5(par,seed):
    global _PAGES
    import genh4
    if _PAGES is None: _PAGES=basis.voynich()
    RAW.clear(); out=[]; s=0
    while len(out)<N:
        ws=genh4.GenH4(80001+seed*7+s,**par).page_words(_PAGES); RAW.extend(ws); out+=[x for x in ws if len(x)>=2]; s+=1
    return out[:N]
_INV={}
def inv(L):
    if L not in _INV: _INV[L]=W.full_inv() if L=='full' else W.currier_inv(L)
    return _INV[L]
def models():
    P={}
    for nm in ('DP','DPL','GP','GPL'): P[nm]=cal(f'{nm}_full')
    for nm in ('DPL','GPL'):
        for L in 'AB': P[f'{nm}_{L}']=cal(f'{nm}_cur',L)
    M={
     'D':lambda s:strom(W.GenDX(s)),
     'G':lambda s:strom(W.GenGX(s,**basis.GPAR)),
     'D_P':lambda s:strom(W.GenDX(s,mode='P',**P['DP'])),
     'G_P':lambda s:strom(W.GenGX(s,mode='P',**P['GP'])),
     'D_PL':lambda s:strom(W.GenDX(s,mode='PL',**P['DPL'])),
     'G_PL':lambda s:strom(W.GenGX(s,mode='PL',**P['GPL'])),
     'G_cur':lambda s:cur(lambda L,x:W.GenGX(x,inv=inv(L),**(GA if L=='A' else basis.GPAR)),s),
     'D_PL_cur':lambda s:cur(lambda L,x:W.GenDX(x,inv=inv(L),mode='PL',**P['DPL_'+L]),s),
     'G_PL_cur':lambda s:cur(lambda L,x:W.GenGX(x,inv=inv(L),mode='PL',**P['GPL_'+L]),s),
    }
    for g,G in (('D',W.GenDX),('G',W.GenGX)):
        f=os.path.join(DD,f'c5_gemeinsam_{g}.json')
        if os.path.exists(f):
            b=json.load(open(f))['best']; P[f'{g}PL_gem_A']=b['pA']; P[f'{g}PL_gem_B']=b['pB']
            M[f'{g}_PL_cur_gem']=(lambda G,g:lambda s:cur(lambda L,x:G(x,inv=inv(L),mode='PL',**P[f'{g}PL_gem_'+L]),s))(G,g)
    for h in ('h5a','h5b'):
        f=os.path.join(H5DIR,f't7_{h}_ou.json')
        if os.path.exists(f):
            P[h]=json.load(open(f))['par']; M[h.upper()[:1]+h[1:]]=(lambda h:lambda s:h5(P[h],s))(h)
    return M,P
_B=None;_VS=None;_VS3=None;_M=None
def _init():
    global _B,_VS,_VS3,_M
    _B=om.Basis(w0,recs); _VS=altstats.allstats(w0,rnd=random.Random(131)); _M=models()[0]
    _VS3=altstats.allstats([w for p in basis.voynich() for l in p['lines'] for w in l],rnd=random.Random(131))
def job(a):
    name,ri=a; random.seed(ri); w=_M[name](70001+ri)
    o=om.run_metrics(w,_B); s=altstats.allstats(w,rnd=random.Random(ri)); d=altstats.dist(s,_VS)
    o['abstand']=float(sum(d.values())); o['abstand_teile']=d; o['st']=s
    s3=altstats.allstats(list(RAW),rnd=random.Random(ri)); d3=altstats.dist(s3,_VS3); o['abstand03']=float(sum(d3.values())); o['abstand03_teile']=d3; o['st03']=s3
    o['blk_M2'],o['blk_M3']=KV.block_values(w)
    c=np.bincount([min(len(x),15) for x in w],minlength=16)/len(w); o['len_hist']=c.tolist()
    return name,ri,o
if __name__=='__main__':
    _init(); M,P=models(); voyblk=KV.block_values(w0)
    jobs=[(m,ri) for m in M for ri in range(R)]; res={m:[None]*R for m in M}; t=time.time()
    with Pool(int(os.environ.get('C4_PROCS','3')),initializer=_init) as p:
        for k,(name,ri,o) in enumerate(p.imap_unordered(job,jobs)):
            res[name][ri]=o
            if k%30==29: print(k+1,'/',len(jobs),round(time.time()-t),'s',flush=True)
    out={}
    for m,L in res.items():
        core=[{k:v for k,v in x.items() if k in ('slope','r2','slope500','M2','M3','M4','ks_D','ks_p','M6','M7','M7_eq','M7_js_mean','M8_delta','M8_sig','M8_fracB')} for x in L]
        e=om.bewerten(core,_B)
        e['ks_M2M3']=KV.evaluate([x['M2'] for x in L],[x['M3'] for x in L],[v for x in L for v in x['blk_M2']],[v for x in L for v in x['blk_M3']],_B,voyblk)
        e['abstand']=float(np.mean([x['abstand'] for x in L])); e['abstand_sd']=float(np.std([x['abstand'] for x in L]))
        e['abstand_teile']={k:float(np.mean([x['abstand_teile'][k] for x in L])) for k in L[0]['abstand_teile']}
        e['st']={k:float(np.mean([x['st'][k] for x in L])) for k in L[0]['st']}
        e['abstand03']=float(np.mean([x['abstand03'] for x in L])); e['abstand03_sd']=float(np.std([x['abstand03'] for x in L]))
        e['abstand03_teile']={k:float(np.mean([x['abstand03_teile'][k] for x in L])) for k in L[0]['abstand03_teile']}
        e['st03']={k:float(np.mean([x['st03'][k] for x in L])) for k in L[0]['st03']}
        e['len_hist']=np.mean([x['len_hist'] for x in L],axis=0).tolist()
        # corrected 8: M1 ranks 1-500, M8 = classifier spread; M7 equal-block reference
        pc=dict(e['pass_']); pc['M1']=e['pruef']['M1_500']; pc['M7']=e['pruef']['M7_eq']; pc['M8']=e['pruef']['M8_sig']
        e['pass_korrigiert']=pc; e['n_pass_korrigiert']=int(sum(pc.values())); e['laeufe']=core
        out[m]=e
    vlen=np.bincount([min(len(x),15) for x in w0],minlength=16)/len(w0)
    json.dump(dict(meta=dict(setting='zl_sauber',runs=R,N=N,basis=_B.summary(),voynich_allstats=_VS,voynich_allstats03=_VS3,voynich_len_hist=vlen.tolist(),par=P,GA=GA,GPAR=basis.GPAR,
                   voynich_blocks=dict(M2=voyblk[0],M3=voyblk[1])),modelle=out),open(os.path.join(DD,'c4_beide.json'),'w'),indent=1)
    keys=['M1','M2','M3','M4','M5','M6','M7','M8']
    for m,e in out.items():
        print(f"{m:9s} Ou-Code {e['n_pass']}/8 {''.join('P' if e['pass_'][k] else '.' for k in keys)} korr {e['n_pass_korrigiert']}/8 {''.join('P' if e['pass_korrigiert'][k] else '.' for k in keys)} "
              f"D {e['D']:.2f} | M2 {e['mittel']['M2']:.3f} M3 {e['mittel']['M3']:.3f} lenKS {e['mittel']['ks_D']:.3f} M8sig {e['mittel']['M8_sig']:.3f} | Abstand {e['abstand']:.1f} /03 {e['abstand03']:.1f} r {e['st03']['r']:.3f} | V2 M2 {e['ks_M2M3']['M2']['V2_p']:.3f} M3 {e['ks_M2M3']['M3']['V2_p']:.3f}")
