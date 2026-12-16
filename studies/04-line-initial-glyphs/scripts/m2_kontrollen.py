"""Kontrollen Plan §8: Positiv 1 (Zusatz f=0,05/0,10/0,20/0,40, je 100), Positiv 2 (Zusatz mit Abstimmung, T3),
Positiv 3 (Reihung, T4), Negativ (Latein/Deutsch auf Voynich-Zeilen, 20 Texte Modell D). Basis: neu umbrochener Voynich-Text.
Ausgabe ../data/m2_kontrollen.json"""
import json, os, sys, numpy as np, multiprocessing as mp
import mcore, mtests
OUT = os.environ.get('M_OUT', '../data')
def init():
    global T, PARS, F, DIST
    T = mcore.voynich_text(); PARS = mcore.paragraphs(T); F = mcore.folds_of(T); DIST = mcore.anlaut_dist(T)
def base(tag, s):
    rng = np.random.default_rng([mcore.SEED, tag, s]); return mcore.rewrap(T, rng, PARS), rng
def pos1(args):
    f, s = args; X, rng = base(2, int(f * 100) * 1000 + s); X = mcore.insert_prefix(X, f, rng, DIST)
    r = mcore.t1(X, folds=F); return f, r['dtot']
def pos2(s):
    X, rng = base(3, s); X = mcore.insert_prefix(X, 0.2, rng, DIST, avoid_prev=True)
    r = mcore.t1(X, folds=F); t = mtests.t3(X, r['z'], mcore.mitte_pairs(X), rng=np.random.default_rng([mcore.SEED, 33, s]))
    return dict(dtot=r['dtot'], D=t['D'], p=t['p'], OE_mm=t['OE_mm'], OE_uu=t['OE_uu'], hit=t['bestaetigt'])
def pos3(s):
    X, rng = base(4, s); X = mcore.insert_sequence(X, rng, DIST)
    t = mtests.t4(X, mcore.mitte_pairs(X), rng=np.random.default_rng([mcore.SEED, 44, s]))
    return dict(S=t['S'], p=t['p'], hit=t['bestaetigt'])
def neg(job):
    kind, arg = job
    if kind == 'D':
        n = sum(len(d['w']) for d in T); X = mcore.fill(T, mcore.d_words(n, 1000 + arg)); cl = mcore.VCLASSES
    else:
        ws = mcore.natural_words(kind); X = mcore.fill(T, ws[arg:]); cl = mcore.class_list_for(X, mcore.main_lines(X))
    r = mcore.t1(X, classes=cl, folds=F)
    return dict(text=f'{kind}_{arg}', dtot=r['dtot'], piF_tot=r['piF_tot'], klassen=cl, dpi=np.round(r['dpi'], 3).tolist())
if __name__ == '__main__':
    which = sys.argv[1:] or ['neg', 'pos1', 'pos2', 'pos3']
    path = os.path.join(OUT, 'm2_kontrollen.json'); out = json.load(open(path)) if os.path.exists(path) else {}
    with mp.Pool(4, init) as p:
        if 'neg' in which:
            out['neg'] = p.map(neg, [('Latin', 0), ('Latin', 200000), ('German', 0), ('German', 200000)] + [('D', s) for s in range(20)])
            print('neg', [(x['text'], round(x['dtot'], 3)) for x in out['neg']], flush=True)
        if 'pos1' in which:
            res = p.map(pos1, [(f, s) for f in (0.05, 0.10, 0.20, 0.40) for s in range(100)], chunksize=5)
            out['pos1'] = {str(f): [d for g, d in res if g == f] for f in (0.05, 0.10, 0.20, 0.40)}
            print('pos1', {f: round(float(np.mean(v)), 3) for f, v in out['pos1'].items()}, flush=True)
        if 'pos2' in which:
            out['pos2'] = p.map(pos2, range(100)); print('pos2 hits', sum(x['hit'] for x in out['pos2']), flush=True)
        if 'pos3' in which:
            out['pos3'] = p.map(pos3, range(100)); print('pos3 hits', sum(x['hit'] for x in out['pos3']), flush=True)
        json.dump(out, open(path, 'w'), indent=0)
