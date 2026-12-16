"""Test 3 (Chiffren): Wortcode mit k Homophonen. Lateinische Bibel (gleiche Laenge wie Voynich), jedes Lateinwort bekommt k
verschiedene Voynich-Wortformen (Rang-treu: haeufige Lateinwoerter -> haeufige Voynich-Typen), je Vorkommen zufaellig eine.
k=1 = einfacher Wortcode. Gemessen: Chunaev-Kennzahlen + Mischungs-Gegenprobe (Delta Gewinn = lokale Wiederholung).
Env wie run_ct.py, HOM_OUT."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, ct
import run_ct as R
from collections import Counter
from multiprocessing import Pool

def code(k, seed=0):
    rnd = random.Random(seed)
    lat = R.lang_text('Latin')
    vt = [w for w, _ in Counter(R.VW).most_common()]
    lt = [w for w, _ in Counter(lat).most_common()]
    pool = list(vt); out_map = {}; i = 0
    for w in lt:   # Rang-treu, Voynich-Typen reihum vergeben (danach zufaellige neue Formen durch Wiederverwendung mit Suffixziffer vermeiden)
        hs = []
        for _ in range(k):
            hs.append(pool[i % len(pool)] + ('' if i < len(pool) else 'q'*(i//len(pool)))); i += 1
        out_map[w] = hs
    return [rnd.choice(out_map[w]) for w in lat]

def job(a):
    k, sh = a; w = code(k)
    if sh: w = [w[i] for i in np.random.RandomState(500+sh).permutation(len(w))]
    te = int(0.8*len(w))
    o, cp, ge = ct.fit(w, te, W=250, iters=30, cmin=max(5, int(0.001*te)))
    return dict(k=k, shuffle=sh, exact=float(o['exact']), edit=float(o['edit']), gain=float(o['gain']), h=float(o['h']), types=len(set(w)))

if __name__ == '__main__':
    jobs = [(k, s) for k in (1, 2, 4, 8, 16) for s in (0, 1)]
    res = []
    with Pool(4) as p:
        for o in p.imap_unordered(job, jobs):
            res.append(o); print(json.dumps(o), flush=True)
    json.dump(res, open(os.environ.get('HOM_OUT', 'hom.json'), 'w'), indent=1)
