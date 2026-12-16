"""Naibbe (Nachbau) durch Chunaev-Messung + Mischungsprobe + 9er-Abstand. Klartext Bibel Latein/Italienisch (Ausschnitte gleichmaessig verteilt),
Laenge = Voynich-Tokenzahl. Env wie run_ct.py, NB_OUT."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import run_ct as R
import numpy as np, ct, naibbe, altstats
from multiprocessing import Pool
VST = altstats.allstats(R.VW, rnd=random.Random(1))
def plaintext_words(L):
    ws = R.korpus.words(L); nb = 12; blk = 6000
    st = np.linspace(0, len(ws)-blk, nb).astype(int); out = []
    for s in st: out += ws[s:s+blk]
    return out
def job(a):
    L, deck, seed = a
    w = naibbe.ciphertext(plaintext_words(L), R.N, seed=seed, deck=deck)
    te = int(0.8*len(w)); cm = max(5, int(0.001*te))
    o, cp, ge = ct.fit(w, te, W=250, iters=30, cmin=cm)
    ws = [w[i] for i in np.random.RandomState(seed).permutation(len(w))]
    o2, _, _ = ct.fit(ws, te, W=250, iters=30, cmin=cm)
    st = altstats.allstats(w, rnd=random.Random(seed))
    return dict(lang=L, deck=deck, seed=seed, n=len(w), types=len(set(w)), exact=float(o['exact']), edit=float(o['edit']), gain=float(o['gain']),
                h=float(o['h']), medial=float(o['medial']), gain_sh=float(o2['gain']), exact_sh=float(o2['exact']), edit_sh=float(o2['edit']),
                dgain=float(o['gain']-o2['gain']), st=st, A9=sum(altstats.dist(st, VST).values()), d9=altstats.dist(st, VST))
if __name__ == '__main__':
    jobs = [(L, d, s) for L in ('Latin', 'Italian') for d in (52, 78) for s in (1, 2)]
    res = []
    with Pool(4) as p:
        for o in p.imap_unordered(job, jobs):
            res.append(o); print(o['lang'], o['deck'], o['seed'], o['types'], 'exakt %.3f edit %.3f gain %.2f h %.0f dGain %.2f | Misch exakt %.3f edit %.3f | A9 %.1f' % (o['exact'], o['edit'], o['gain'], o['h'], o['dgain'], o['exact_sh'], o['edit_sh'], o['A9']), flush=True)
            json.dump(res, open(os.environ.get('NB_OUT', 'naibbe_res.json'), 'w'), indent=1)
