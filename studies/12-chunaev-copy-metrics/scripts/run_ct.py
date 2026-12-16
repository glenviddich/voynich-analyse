"""Lauf: Chunaev-Kennzahlen fuer Voynich (ZL, P-Text), 13 Bibelsprachen, Modelle D, D2, E, F, G, G_Currier (je 5 Saaten), IID-Mischung.
Env: KS_ALT, KS_ZL, KS_BIB, CT_OUT."""
import os, sys, json, random, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, '../../03-channel-search-and-generators/scripts')
import numpy as np, basis, korpus, ct
from multiprocessing import Pool

P = basis.voynich()
VW = [x for p in P for l in p['lines'] for x in l]; N = len(VW)
LPOS = []; CUR = []; HAND = []
for p in P:
    for l in p['lines']:
        for i in range(len(l)):
            LPOS.append(-1 if len(l) == 1 else (1 if i == 0 else (2 if i == len(l)-1 else 0)))
            CUR.append(p['L']); HAND.append(p['H'])
LPOS = np.array(LPOS); CUR = np.array(CUR); HAND = np.array(HAND)
GA = json.load(open('../../03-channel-search-and-generators/data/k8A_gpar_A.json'))
PAR = dict(D2=dict(q_hi=0.8, q_lo=0.8, s=0.05, mut=0.9, K=20, e=0.9, m2=0.0, lam=0.05),
           E=dict(gamma=0.1, c=1, q_hi=0.9, q_lo=0.6, s=0.1, mut=0.8, K=10, e=0.5, m2=0.3, lam=0.0),
           F=dict(Np=3000, a=0.8, m=10, n=60, r_new=1.0, p=0.8, mut=0.6))
LANGS = ['Latin', 'Italian', 'German', 'French', 'Spanish', 'Czech', 'Hebrew', 'Arabic', 'English', 'Finnish', 'Turkish', 'Hungarian', 'Vietnamese']

def take(g, n):
    out = []
    while len(out) < n:
        x = g.step()
        if x: out.append(x)
    return out
def gen(name, seed):
    if name == 'G_Currier':
        gs = {}; out = []
        for p in P:
            k = 'A' if p['L'] == 'A' else 'B'
            if k not in gs: gs[k] = basis.GenG(seed*10+len(gs), **(GA if k == 'A' else basis.GPAR))
            out += take(gs[k], sum(len(l) for l in p['lines']))
        return out
    mk = dict(D=lambda s: basis.GenD(s), D2=lambda s: basis.GenD2(s, **PAR['D2']), E=lambda s: basis.GenE(s, **PAR['E']),
              F=lambda s: basis.GenF(s, **PAR['F']), G=lambda s: basis.GenG(s, **basis.GPAR))[name]
    return take(mk(seed), N)
def lang_text(L):
    ws = korpus.words(L); nb = (N+4999)//5000
    starts = np.linspace(0, len(ws)-5000, nb).astype(int)
    out = []
    for s in starts: out += ws[s:s+5000]
    return out[:N]

def job(a):
    kind, name, seed = a
    if kind == 'voy': w = VW
    elif kind == 'iid': w = VW[:]; random.Random(seed).shuffle(w)
    elif kind == 'lang': w = lang_text(name)
    else: w = gen(name, 90001+seed)
    te = int(0.8*len(w))
    o, cp, ge = ct.fit(w, te, W=250, iters=30, cmin=max(5, int(0.001*te)))
    o = {k: (float(v) if not isinstance(v, (int, str)) else v) for k, v in o.items()}
    o.update(kind=kind, name=name, seed=seed, len_mean=float(np.mean([len(x) for x in w])), types=len(set(w)))
    if kind in ('voy', 'gen', 'iid'):
        o['line'] = ct.line_effect(cp, LPOS)
        o['edit_A'] = float(ge[CUR == 'A'].mean()); o['edit_B'] = float(ge[CUR == 'B'].mean())
        o['copy_A'] = float(cp[CUR == 'A'].mean()); o['copy_B'] = float(cp[CUR == 'B'].mean())
    return o

if __name__ == '__main__':
    jobs = [('voy', 'Voynich', 0)] + [('iid', 'Voynich_IID', s) for s in range(3)] + [('lang', L, 0) for L in LANGS]
    jobs += [('gen', m, s) for m in ['D', 'D2', 'E', 'F', 'G', 'G_Currier'] for s in range(5)]
    res = []
    with Pool(4) as p:
        for o in p.imap_unordered(job, jobs):
            res.append(o); print(o['kind'], o['name'], o['seed'], round(o['exact'], 3), round(o['edit'], 3), round(o['gain'], 2), round(o['medial'], 3), o.get('line'), flush=True)
            json.dump(res, open(os.environ.get('CT_OUT', 'ct_res.json'), 'w'), indent=1)
