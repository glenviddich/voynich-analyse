"""H5: volle Messung (9er-Abstand + Chunaev-Kennzahlen wie h_suche.py) der besten H5_TOP Punkte aus dem Grobsieb (H5_SIEB),
je 3 NEUE Saaten (Auswahl-Optimismus des Siebs raus). Env wie h_suche.py, H_OUT."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import h_suche as HS, genh4
from multiprocessing import Pool
def job(a):
    par, seed = a
    w = genh4.GenH4(seed, **par).page_words(HS.P)
    m = HS.measure(w, seed); m.update(par=par, seed=seed); return m
if __name__ == '__main__':
    sieb = json.load(open(os.environ.get('H5_SIEB', 'h5_sieb.json')))[:int(os.environ.get('H5_TOP', '8'))]
    jobs = [(b['par'], 9000+i*10+s) for i, b in enumerate(sieb) for s in range(3)]
    out = os.environ.get('H_OUT', 'h5_suche.json'); res = []
    with Pool(4) as p:
        for m in p.imap_unordered(job, jobs):
            res.append(m); print(round(m['A9'], 1), round(m['ACT'], 1), m['types'], json.dumps({k: round(v, 3) for k, v in m['ct'].items()}), flush=True)
            json.dump(res, open(out, 'w'), indent=1)
