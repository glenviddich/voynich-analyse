"""H5 Grobsieb: viele Zufallspunkte, nur die 9 alten Kennzahlen (altstats, schnell). Ausgabe H5_SIEB (json), sortiert nach 9er-Abstand.
Danach h5_suche.py: volle Messung (Chunaev) der besten Punkte."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.environ.get('KS_SKRIPTE', '../../03-channel-search-and-generators/scripts'))
import basis, altstats, genh4
from multiprocessing import Pool
P = basis.voynich(); VW = [x for p in P for l in p['lines'] for x in l]; VST = altstats.allstats(VW, rnd=random.Random(1))
BASE = dict(p_sec=0.9, p_rec=0.5, L_rec=3000, sec_key='Q', m_mut=0.1, r_loc=0.05, L=500, z=0.3, f_new=2.0, e_m=0.1, g=0.6, inv='naibbe', alpha=1.0, k_fit=16)
def sample(r):
    return dict(BASE, v_near=r.choice([0.1, 0.15, 0.2]), p_new=r.choice([0.3, 0.4, 0.5]), k_cand=r.choice([2, 4]), p_glyph=r.choice([0.3, 0.6]),
                p_uni=r.choice([0.3, 0.47, 0.6]), lam=r.choice([0.0, 0.15, 0.3, 0.5]), n_tail=r.choice([0, 300, 1000, 3000]),
                tail_mass=r.choice([0.1, 0.2, 0.35]), beta=r.choice([1.0, 2.0, 3.0]))
def job(a):
    par, seed = a
    w = genh4.GenH4(seed, **par).page_words(P); st = altstats.allstats(w, rnd=random.Random(seed)); d = altstats.dist(st, VST)
    return dict(par=par, seed=seed, st=st, d9=d, A9=sum(d.values()), types=len(set(w)))
if __name__ == '__main__':
    r = random.Random(2028); jobs = [(sample(r), 4000+i) for i in range(int(os.environ.get('H_N', '300')))]
    with Pool(4) as p: res = p.map(job, jobs)
    res.sort(key=lambda m: m['A9']); json.dump(res, open(os.environ.get('H5_SIEB', 'h5_sieb.json'), 'w'), indent=1)
    for m in res[:12]: print(round(m['A9'], 1), m['types'], {k: round(v, 3) for k, v in m['st'].items()}, {k: m['par'][k] for k in ['v_near', 'p_new', 'k_cand', 'p_glyph', 'p_uni', 'lam', 'n_tail', 'tail_mass', 'beta']})
