"""T4 (Plan §6): Richtung der Erstzeichen-Folge (Zählung oder Abwechslung), Null = Absatz mit p=1/2 umkehren.
Erkundung: Transinformation Erstzeichen ~ Zeilennummer im Absatz (Null: Zeilen ab Zeile 2 im Absatz permutiert),
Dreierfolgen I(a;c|b) gegen Markov-1-Ersatzfolgen. Ausgabe ../data/m5_t4.json"""
import json, os, collections, numpy as np
import mcore, mtests
OUT = os.environ.get('M_OUT', '../data')
T = mcore.voynich_text(); P = mcore.mitte_pairs(T); rng = np.random.default_rng([mcore.SEED, 7])
res = dict(T4=mtests.t4(T, P, 2000, rng))
k = json.load(open(os.path.join(OUT, 'm2_kontrollen.json')))['pos3']; q = float(np.mean([x['hit'] for x in k]))
res['T4']['positiv3_trefferquote'] = q
res['T4']['urteil'] = 'gerichtete Folge bestätigt' if res['T4']['bestaetigt'] else ('keine Richtung: Zählung vom Tisch' if q >= 0.9 else 'nicht entscheidbar')
ft = lambda i: T[i]['w'][0][0]
def mi(x, y):
    n = len(x); c = collections.Counter(zip(x, y)); cx = collections.Counter(x); cy = collections.Counter(y)
    return sum(v / n * np.log2(v * n / (cx[a] * cy[b])) for (a, b), v in c.items())
# Erkundung 1: MI Erstzeichen ~ Zeilennummer (pos>=1, lesbar, nicht Absatz-Letzte), Nummern ab 8 zusammengefasst
L = [i for i, d in enumerate(T) if d['pos'] >= 1 and not d['last'] and not d['unclear0'] and d['w']]
pars = collections.defaultdict(list)
for i in L: pars[T[i]['par']].append(i)
X = [ft(i) for i in L]; Y = [min(T[i]['pos'], 8) for i in L]; m0 = mi(X, Y); idx = {i: k for k, i in enumerate(L)}
mn = []
for _ in range(2000):
    X2 = list(X)
    for v in pars.values():
        ks = [idx[i] for i in v]; vals = [X[j] for j in ks]; rng.shuffle(vals)
        for j, val in zip(ks, vals): X2[j] = val
    mn.append(mi(X2, Y))
mn = np.array(mn); res['MI_Zeilennummer'] = dict(n=len(L), MI_bit=round(m0, 4), null_mittel=round(float(mn.mean()), 4),
                                             p=float((1 + (mn >= m0).sum()) / (len(mn) + 1)))
# Erkundung 2: Dreierfolgen. Ketten aus aufeinanderfolgenden Mitte-Paaren.
nxt = {a: b for a, b in P}; prv = {b for _, b in P}; chains = []
for a, _ in P:
    if a in prv: continue
    c = [a]
    while c[-1] in nxt: c.append(nxt[c[-1]])
    chains.append([ft(i) for i in c])
def cmi(chs):
    tr = [(s[j], s[j + 1], s[j + 2]) for s in chs for j in range(len(s) - 2)]; n = len(tr)
    abc = collections.Counter(tr); ab = collections.Counter((a, b) for a, b, _ in tr); bc = collections.Counter((b, c) for _, b, c in tr)
    b_ = collections.Counter(b for _, b, _ in tr)
    return sum(v / n * np.log2(v * b_[b] / (ab[(a, b)] * bc[(b, c)])) for (a, b, c), v in abc.items()), n
tm = collections.defaultdict(collections.Counter)
for s in chains:
    for a, b in zip(s, s[1:]): tm[a][b] += 1
def surrogate():
    out = []
    for s in chains:
        c = [s[0]]
        for _ in range(len(s) - 1):
            nx = tm.get(c[-1])
            if not nx: nx = collections.Counter(x for s2 in chains for x in s2)
            ks = list(nx); ws = np.array([nx[k] for k in ks], float); c.append(ks[rng.choice(len(ks), p=ws / ws.sum())])
        out.append(c)
    return out
c0, nt = cmi(chains); cs = np.array([cmi(surrogate())[0] for _ in range(1000)])
res['Dreier_I(a;c|b)'] = dict(n_dreier=nt, n_ketten=len(chains), bit=round(c0, 4), markov1_mittel=round(float(cs.mean()), 4),
                              markov1_sd=round(float(cs.std()), 4), p_groesser=float((1 + (cs >= c0).sum()) / 1001),
                              p_kleiner=float((1 + (cs <= c0).sum()) / 1001))
json.dump(res, open(os.path.join(OUT, 'm5_t4.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False))
