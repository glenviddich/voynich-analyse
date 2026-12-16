"""Gegenprobe Lokalitaet: dieselben Texte, Woerter global gemischt (IID wie Chunaev-Surrogat).
Differenz Original - Mischung = Anteil, der wirklich am lokalen Kopieren haengt.
Fuer Voynich zusaetzlich: Zeilenrand-Effekt der Wortformen selbst (Kopiermasse aus der Mischung auf die Originalposition zurueckgelegt).
Env wie run_ct.py, CT_OUT2."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, ct
import run_ct as R
from multiprocessing import Pool

def job(a):
    kind, name, seed, sh = a
    if kind == 'voy': w = R.VW
    elif kind == 'lang': w = R.lang_text(name)
    else: w = R.gen(name, 90001+seed)
    perm = np.random.RandomState(1000+sh).permutation(len(w))
    ws = [w[i] for i in perm]
    te = int(0.8*len(ws))
    o, cp, ge = ct.fit(ws, te, W=250, iters=30, cmin=max(5, int(0.001*te)))
    o = {k: (float(v) if not isinstance(v, (int, str)) else v) for k, v in o.items()}
    o.update(kind=kind, name=name, seed=seed, shuffle=sh)
    if kind == 'voy':
        back = np.empty_like(cp); back[perm] = cp      # Masse des Worts an seiner Originalstelle
        o['line_wordform'] = ct.line_effect(back, R.LPOS)
    return o

if __name__ == '__main__':
    jobs = [('voy', 'Voynich', 0, s) for s in range(5)]
    jobs += [('lang', L, 0, 0) for L in R.LANGS]
    jobs += [('gen', m, s, 0) for m in ['D', 'D2', 'E', 'F', 'G', 'G_Currier'] for s in range(3)]
    res = []
    with Pool(4) as p:
        for o in p.imap_unordered(job, jobs):
            res.append(o); print(o['kind'], o['name'], o['seed'], o['shuffle'], round(o['exact'], 3), round(o['edit'], 3), round(o['gain'], 2), o.get('line_wordform'), flush=True)
            json.dump(res, open(os.environ.get('CT_OUT2', 'ct_res2.json'), 'w'), indent=1)
