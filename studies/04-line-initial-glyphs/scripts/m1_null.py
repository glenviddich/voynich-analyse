"""T1-Null: 2.000 neu umbrochene Texte (Wörter je Absatz kreisförmig verschoben), komplette T1-Schätzung je Lauf.
Ausgabe ../data/m1_null.json: Gesamt-Δπ und Δπ je Klasse je Lauf."""
import json, os, numpy as np, multiprocessing as mp
import mcore
OUT = os.environ.get('M_OUT', '../data')
def init():
    global T, PARS, F; T = mcore.voynich_text(); PARS = mcore.paragraphs(T); F = mcore.folds_of(T)
def run(s):
    r = mcore.t1(mcore.rewrap(T, np.random.default_rng([mcore.SEED, 1, s]), PARS), folds=F)
    return r['dtot'], r['dpi'].tolist(), r['piF_tot']
if __name__ == '__main__':
    with mp.Pool(4, init) as p: res = p.map(run, range(2000), chunksize=20)
    d = np.array([x[0] for x in res])
    out = dict(n=len(d), dtot=d.tolist(), dpi=[x[1] for x in res], mittel=float(d.mean()), sd=float(d.std()),
               q995=float(np.quantile(d, 0.995)), max=float(d.max()), klassen=mcore.VCLASSES + ['Rest'])
    json.dump(out, open(os.path.join(OUT, 'm1_null.json'), 'w'))
    print({k: v for k, v in out.items() if k not in ('dtot', 'dpi')})
