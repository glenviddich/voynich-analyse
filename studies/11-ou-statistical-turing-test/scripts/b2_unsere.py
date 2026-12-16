"""Schritt 2: Unsere Generatoren (kanalsuche/scripts/basis.py) gegen Ous 8 Kennzahlen, Bezug ZL 3b sauber (P-Loci, <-> = Wortgrenze).
Modelle: D (k3-Standard), D2 (bester Kompromiss t3), E (bester Abstand u2), F (bester Abstand v1), G (GPAR),
neu: G_Currier (A-Seiten mit G_A-Parametern k8A_gpar_A.json, B-Seiten mit GPAR, eigene Instanzen, Seitenfolge wie Voynich),
     D_Abschnitt (eine D-Instanz je Ou-Abschnitt, Seitenfolge wie Voynich).
Tokens < 2 Zeichen werden wie bei Ou verworfen. Env: KS_ALT, KS_ZL, OU_ZL, OU_RUNS, OU_TMP."""
import os,sys,json,pickle,gzip,time,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,'..','..','03-channel-search-and-generators','scripts'))
from multiprocessing import Pool
import korpus_it,ou_metriken as om,basis
D=os.path.join(HERE,'..','data'); TMP=os.environ.get('OU_TMP','/tmp'); R=int(os.environ.get('OU_RUNS','30'))
GA=json.load(open(os.path.join(HERE,'..','..','03-channel-search-and-generators','data','k8A_gpar_A.json')))
PAR=dict(D2=dict(q_hi=0.8,q_lo=0.8,s=0.05,mut=0.9,K=20,e=0.9,m2=0.0,lam=0.05),
         E=dict(gamma=0.1,c=1,q_hi=0.9,q_lo=0.6,s=0.1,mut=0.8,K=10,e=0.5,m2=0.3,lam=0.0),
         F=dict(Np=3000,a=0.8,m=10,n=60,r_new=1.0,p=0.8,mut=0.6))
w0,recs=korpus_it.load(os.environ['OU_ZL'],modus='sauber',loci='P'); N=len(w0)
# Seitenplan: (Wortzahl, Currier, Abschnitt) in Textreihenfolge
plan=[];seen={}
for r in recs:
    if r['folio'] not in seen: seen[r['folio']]=len(plan); plan.append([0,r['currier'],r['section']])
    plan[seen[r['folio']]][0]+=len(r['words'])
def take(g,n):
    out=[]
    while len(out)<n:
        x=g.step()
        if len(x)>=2: out.append(x)
    return out
def strom(mk,seed): g=mk(seed); return take(g,N)
def geschichtet(key,mks,seed):
    gs={};out=[]
    for n,cur,sec in plan:
        k=key(cur,sec)
        if k not in gs: gs[k]=mks(k)(seed*10+len(gs))
        out+=take(gs[k],n)
    return out[:N]
MODELS={
 'D':lambda s:strom(lambda x:basis.GenD(x),s),
 'D2':lambda s:strom(lambda x:basis.GenD2(x,**PAR['D2']),s),
 'E':lambda s:strom(lambda x:basis.GenE(x,**PAR['E']),s),
 'F':lambda s:strom(lambda x:basis.GenF(x,**PAR['F']),s),
 'G':lambda s:strom(lambda x:basis.GenG(x,**basis.GPAR),s),
 'G_Currier':lambda s:geschichtet(lambda c,sec:'A' if c=='A' else 'B',lambda k:(lambda x:basis.GenG(x,**(GA if k=='A' else basis.GPAR))),s),
 'D_Abschnitt':lambda s:geschichtet(lambda c,sec:sec,lambda k:(lambda x:basis.GenD(x)),s),
}
_B=None
def _init():
    global _B; _B=om.Basis(w0,recs)
def job(a):
    name,ri=a; random.seed(ri); w=MODELS[name](70001+ri)
    return name,ri,w,om.run_metrics(w,_B)
if __name__=='__main__':
    B=om.Basis(w0,recs); print('Basis',json.dumps(B.summary()),flush=True)
    jobs=[(m,ri) for m in MODELS for ri in range(R)]
    res={m:[None]*R for m in MODELS}; runs={m:[None]*R for m in MODELS}
    with Pool(4,initializer=_init) as p:
        for name,ri,w,ms in p.imap_unordered(job,jobs):
            res[name][ri]=ms; runs[name][ri]=w
    pickle.dump(runs,gzip.open(os.path.join(TMP,'b2_laeufe.pkl.gz'),'wb'))
    out={m:dict(om.bewerten(res[m],B),laeufe=res[m]) for m in MODELS}
    json.dump(dict(meta=dict(setting='zl_sauber',runs=R,basis=B.summary(),par=PAR,GA=GA,GPAR=basis.GPAR),modelle=out),open(os.path.join(D,'b2_unsere.json'),'w'),indent=1)
    for n,x in out.items(): print(f"{n:14s} {x['n_pass']}/8 D={x['D']:.2f} pass={''.join('P' if x['pass_'][k] else '.' for k in sorted(x['pass_']))} pruef={x['pruef']}")
