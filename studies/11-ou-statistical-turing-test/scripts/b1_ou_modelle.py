"""Schritt 1: Ous Generatoren (ohne L6/L7) auf einem Korpus erzeugen und mit Ou-Kennzahlen bewerten.
Aufruf: python3 b1_ou_modelle.py <setting>   setting = it_ou (IT2a, Ou-Parser; Replikation) | zl_sauber (ZL 3b P-Loci, <-> = Grenze; Kopf-an-Kopf mit unseren Modellen)
OU_ZL = Pfad ZL-Datei. Ausgabe ../data/b1_<setting>.json (+ Läufe als .pkl.gz im Scratch, OU_TMP)."""
import os,sys,json,pickle,gzip,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import numpy as np
import korpus_it,ou_metriken as om,gen_ou
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); TMP=os.environ.get('OU_TMP','/tmp')
R=int(os.environ.get('OU_RUNS','30'))
def korpus(setting):
    if setting=='it_ou': return korpus_it.load(korpus_it.IT,modus='ou')
    if setting=='zl_sauber': return korpus_it.load(os.environ['OU_ZL'],modus='sauber',loci='P')
    raise SystemExit(setting)
def basis(setting):
    w,r=korpus(setting); B=om.Basis(w,r)
    if setting=='it_ou':   # Ous veröffentlichte Bezugswerte für M7 (Matrix) und M8 übernehmen -> exakte Replikation seiner Entscheidungen
        ref=json.load(open(os.path.join(D,'ou_baseline_stats.json')))
        B.M7_named=np.array(ref['M7_js_sections']['matrix']); B.acc_eigen=B.acc; B.acc=ref['M8_currier']['cv_accuracy_mean']
    else: B.acc_eigen=B.acc
    return w,r,B
_B=None
def _init(setting):
    global _B; _B=basis(setting)[2]
def _measure(args):
    name,runs=args; t=time.time()
    ms=[om.run_metrics([x for x in run if len(x)>=2][:_B.N],_B) for run in runs]
    res=om.bewerten(ms,_B); res['laeufe']=ms
    # Gegenprobe M8 mit eigenem (korrektem) Voynich-Basiswert
    res['M8_mit_eigener_basis']=bool(res['mittel']['M8_delta']-(_B.acc-_B.acc_eigen)<0.05)
    res['sek']=time.time()-t; return name,res
if __name__=='__main__':
    st=sys.argv[1]; w,r,B=basis(st)
    print(st,'N',B.N,'Basis M8 Ou/eigen',B.acc,B.acc_eigen,flush=True)
    jobs=[]
    for name,f in gen_ou.all_models(w,r,R):
        t=time.time(); g=f(); print('erzeugt',name,round(time.time()-t,1),'s',flush=True)
        if isinstance(g,dict): jobs+=list(g.items())
        else: jobs.append((name,g))
    pickle.dump(dict(jobs),gzip.open(os.path.join(TMP,f'b1_{st}_laeufe.pkl.gz'),'wb'))
    with Pool(4,initializer=_init,initargs=(st,)) as p: out=dict(p.map(_measure,jobs))
    meta=dict(setting=st,runs=R,basis=B.summary(),basis_M8_verwendet=B.acc)
    json.dump(dict(meta=meta,modelle=out),open(os.path.join(D,f'b1_{st}.json'),'w'),indent=1)
    for n,x in out.items(): print(f"{n:22s} {x['n_pass']}/8 D={x['D']:.2f} pass={''.join('P' if x['pass_'][k] else '.' for k in sorted(x['pass_']))} pruef={x['pruef']} M8eigen={x['M8_mit_eigener_basis']}")
