"""Parametersuche H4 (feste Affix-Tabelle) mit derselben Messung wie h_suche.py (9er-Abstand + Chunaev-Kennzahlen).
Basis = beste H3-Punkte; variiert Inventar, p_uni, alpha, p_glyph, K. Env wie h_suche.py, H_OUT, H_N, H_STAGE."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import h_suche as HS, genh4
from multiprocessing import Pool
BASE = dict(p_sec=0.9, p_rec=0.5, L_rec=3000, sec_key='Q', v_near=0.2, p_new=0.4, m_mut=0.1, r_loc=0.05, L=500, k_cand=2, z=0.3, f_new=2.0, e_m=0.1, g=0.6)
def sample(r):
    inv = r.choice(['naibbe', 'voy'])
    d = dict(BASE, inv=inv, alpha=r.choice([0.5, 1.0]), p_glyph=r.choice([0.0, 0.3, 0.6]), m_mut=r.choice([0.1, 0.3, 0.6]),
             p_new=r.choice([0.3, 0.4]), v_near=r.choice([0.1, 0.2]), k_fit=r.choice([4, 8, 16]))
    if inv == 'naibbe': d.update(p_uni=r.choice([0.3, 0.47]))
    else: d.update(K=r.choice([80, 150, 300]), p_uni=0.0)
    return d
def job(a):
    par, seed = a
    w = genh4.GenH4(seed, **par).page_words(HS.P)
    m = HS.measure(w, seed); m.update(par=par, seed=seed); return m
if __name__ == '__main__':
    out = os.environ.get('H_OUT', 'h4_suche.json')
    if os.environ.get('H_STAGE', '1') == '1':
        r = random.Random(2027); jobs = [(sample(r), 3000+i) for i in range(int(os.environ.get('H_N', '32')))]
    else:
        prev = json.load(open(out)); jobs = []
        for inv in ('naibbe', 'voy'):
            best = sorted([x for x in prev if x['par']['inv'] == inv], key=lambda x: x['A9']+x['ACT'])[:3]
            jobs += [(b['par'], 7000+i*10+s+(500 if inv == 'voy' else 0)) for i, b in enumerate(best) for s in range(3)]
            # Zusatz: bester Punkt mit k_cand=4 (Sondierung: hebt Randkopplung/edge)
            jobs += [(dict(best[0]['par'], k_cand=4), 7900+s+(500 if inv == 'voy' else 0)) for s in range(3)]
        out = out.replace('.json', '_stufe2.json')
    res = []
    with Pool(4) as p:
        for m in p.imap_unordered(job, jobs):
            res.append(m); print(round(m['A9'], 1), round(m['ACT'], 1), m['types'], 'r=%.3f L=%.2f hap=%.2f' % (m['st']['r'], m['st']['L'], m['st']['hap']), json.dumps(m['par']), json.dumps({k: round(v, 3) for k, v in m['ct'].items()}), flush=True)
            json.dump(res, open(out, 'w'), indent=1)
