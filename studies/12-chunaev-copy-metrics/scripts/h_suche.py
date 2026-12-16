"""Parametersuche Modell H gegen (a) 9 alte Kennzahlen (altstats, Abstand wie bei D–G) und (b) Chunaev-Kennzahlen
(exakt, Edit, Halbwertszeit, Delta-Gewinn gegen Mischung, Zeilenrand Anfang/Ende). Env wie run_ct.py, H_OUT, H_N (Anzahl Zufallspunkte), H_STAGE.
Stufe 1: Zufallssuche. Stufe 2 (H_STAGE=2): beste 5 aus H_OUT mit 3 weiteren Saaten."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.environ.get('KS_SKRIPTE', '../../03-channel-search-and-generators/scripts'))
import numpy as np, basis, ct, altstats, genh
from multiprocessing import Pool
P = basis.voynich()
VW = [x for p in P for l in p['lines'] for x in l]
LPOS = np.array([(-1 if len(l) == 1 else (1 if i == 0 else (2 if i == len(l)-1 else 0))) for p in P for l in p['lines'] for i in range(len(l))])
VST = altstats.allstats(VW, rnd=random.Random(1))
CT_V = dict(exact=0.400, edit=0.381, h=236.0, dgain=0.49, ini=-0.128, fin=-0.152)
SC = dict(exact=0.03, edit=0.03, h=80.0, dgain=0.15, ini=0.04, fin=0.04)

def measure(w, seed):
    st = altstats.allstats(w, rnd=random.Random(seed)); d9 = altstats.dist(st, VST)
    te = int(0.8*len(w))
    o, cp, ge = ct.fit(w, te, W=250, iters=30, cmin=max(5, int(0.001*te)))
    ws = [w[i] for i in np.random.RandomState(seed).permutation(len(w))]
    o2, _, _ = ct.fit(ws, te, W=250, iters=30, cmin=max(5, int(0.001*te)))
    le = ct.line_effect(cp, LPOS)
    c = dict(exact=float(o['exact']), edit=float(o['edit']), h=float(o['h']), dgain=float(o['gain']-o2['gain']), ini=le['ini_minus_mid'], fin=le['fin_minus_mid'])
    dc = {k: abs(c[k]-CT_V[k])/SC[k] for k in SC}
    return dict(st=st, d9=d9, ct=c, dct=dc, A9=sum(d9.values()), ACT=sum(dc.values()), types=len(set(w)))

def sample(r):
    if os.environ.get('H_DRIFT'):
        return dict(p_sec=r.choice([0.3, 0.6, 0.9]), p_rec=r.choice([0.0, 0.2, 0.5]), L_rec=r.choice([1000, 3000]), sec_key=r.choice(['H', 'Q']),
                    v_near=r.choice([0.15, 0.2, 0.25]), p_new=r.choice([0.4, 0.5]), m_mut=0.1, r_loc=0.05, L=500, k_cand=2, z=0.3, f_new=2.0, e_m=0.1, g=0.6)
    return dict(v_near=r.choice([0.05, 0.1, 0.15, 0.2, 0.3]), p_new=r.choice([0.3, 0.35, 0.4, 0.5]), m_mut=r.choice([0.1, 0.2, 0.3, 0.5]), r_loc=r.choice([0.0, 0.05, 0.1]),
                L=r.choice([50, 500]), k_cand=r.choice([1, 2, 4]), z=r.choice([0.1, 0.2, 0.3]), f_new=r.choice([1.0, 1.5, 2.0, 3.0]),
                e_m=r.choice([0.05, 0.1, 0.15]), g=0.6)
def job(a):
    par, seed = a
    w = genh.GenH(seed, **par).page_words(P)
    m = measure(w, seed); m.update(par=par, seed=seed); return m

if __name__ == '__main__':
    out = os.environ.get('H_OUT', 'h_suche.json')
    if os.environ.get('H_STAGE', '1') == '1':
        r = random.Random(2026); jobs = [(sample(r), 1000+i) for i in range(int(os.environ.get('H_N', '60')))]
    else:
        prev = json.load(open(out)); best = sorted(prev, key=lambda x: x['A9']+x['ACT'])[:5]
        jobs = [(b['par'], 5000+i*10+s) for i, b in enumerate(best) for s in range(3)]; out = out.replace('.json', '_stufe2.json')
    res = []
    with Pool(4) as p:
        for m in p.imap_unordered(job, jobs):
            res.append(m); print(round(m['A9'], 1), round(m['ACT'], 1), m['types'], json.dumps(m['par']), json.dumps({k: round(v, 3) for k, v in m['ct'].items()}), flush=True)
            json.dump(res, open(out, 'w'), indent=1)
