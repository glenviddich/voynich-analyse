"""Test 1: Woher kommt der Zeilenrand-Effekt (Chunaev-Kopiermasse)?
Klassen Zeilenanfang: Absatz-Erstzeile / Zusatz-Kandidat (Rest nach erstem Glyph = haeufiges Binnenwort, >=10x) / sonst.
Klassen Zeilenende: Abschneide-Kandidat (Rest nach letztem Glyph = haeufiges Binnenwort) / sonst.
Kontrolle: gleiche Kandidaten-Regel auf Binnenwoerter.
Refits: (a) Original, (b) Zusatz am Zeilenanfang abgeschnitten (nur Nicht-Absatz-Zeilen), (c) dazu Endglyph am Zeilenende abgeschnitten,
(d) Kontrolle: gleich viele Binnenwoerter (Kandidaten, zufaellig) am Anfang beschnitten.
Gemessen: Kopiermasse (alle Tokens, nach Fit) je Klasse minus Mitte. Env wie run_ct.py, ZR_OUT."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.environ.get('KS_SKRIPTE', '../../03-channel-search-and-generators/scripts'))
import numpy as np, ct, basis
from collections import Counter
from multiprocessing import Pool
P = basis.voynich()
W, POS, PAR = [], [], []
for p in P:
    for l, par in zip(p['lines'], p['par']):
        for i, w in enumerate(l):
            W.append(w); PAR.append(par)
            POS.append(-1 if len(l) == 1 else (1 if i == 0 else (2 if i == len(l)-1 else 0)))
POS = np.array(POS); PAR = np.array(PAR)
tk = basis.toks
mid = Counter(w for w, p in zip(W, POS) if p == 0)
def head_strip(w):
    t = tk(w); r = ''.join(t[1:]); return r if len(t) > 1 and mid[r] >= 10 else None
def tail_strip(w):
    t = tk(w); r = ''.join(t[:-1]); return r if len(t) > 1 and mid[r] >= 10 else None
HS = np.array([head_strip(w) is not None for w in W]); TS = np.array([tail_strip(w) is not None for w in W])

def classes(cp):
    m = cp[POS == 0].mean(); d = {}
    def put(k, mask): d[k] = dict(n=int(mask.sum()), diff=float(cp[mask].mean()-m)) if mask.sum() else None
    ini = POS == 1; fin = POS == 2
    put('ini_alle', ini); put('ini_absatz', ini & PAR); put('ini_zusatzkand', ini & ~PAR & HS); put('ini_sonst', ini & ~PAR & ~HS)
    put('fin_alle', fin); put('fin_abschneidkand', fin & TS); put('fin_sonst', fin & ~TS)
    put('mid_zusatzkand', (POS == 0) & HS); put('mid_abschneidkand', (POS == 0) & TS)
    return d

def variant(name, seed=0):
    w = list(W); rnd = random.Random(seed)
    if name in ('b', 'c'):
        for i in np.where((POS == 1) & ~PAR & HS)[0]: w[i] = head_strip(W[i])
    if name == 'c':
        for i in np.where((POS == 2) & TS)[0]: w[i] = tail_strip(W[i])
    if name == 'd':
        k = int(((POS == 1) & ~PAR & HS).sum()); idx = list(np.where((POS == 0) & HS)[0]); rnd.shuffle(idx)
        for i in idx[:k]: w[i] = head_strip(W[i])
    return w

def job(name):
    w = variant(name); te = int(0.8*len(w))
    o, cp, ge = ct.fit(w, te, W=250, iters=30, cmin=max(5, int(0.001*te)))
    return name, dict(exact=float(o['exact']), edit=float(o['edit']), gain=float(o['gain']), klassen=classes(cp))

if __name__ == '__main__':
    print('Anteile: ini nicht-Absatz Zusatzkand', float(HS[(POS == 1) & ~PAR].mean()), 'mid', float(HS[POS == 0].mean()),
          '| fin Abschneidkand', float(TS[POS == 2].mean()), 'mid', float(TS[POS == 0].mean()), flush=True)
    res = {}
    with Pool(4) as p:
        for name, o in p.imap_unordered(job, ['a', 'b', 'c', 'd']):
            res[name] = o; print(name, json.dumps(o), flush=True)
    res['anteile'] = dict(ini_HS=float(HS[(POS == 1) & ~PAR].mean()), mid_HS=float(HS[POS == 0].mean()), fin_TS=float(TS[POS == 2].mean()), mid_TS=float(TS[POS == 0].mean()))
    json.dump(res, open(os.environ.get('ZR_OUT', 'zr.json'), 'w'), indent=1)
