"""Plan 3 (zeilenanfang/PLAN3_KREIS.md): Kreis A={d,o} -> Q={q} -> Y={y,ch,sh} -> A an unberührten Zeilenpaaren.
H1 Endpaare (Folgezeile = Absatz-Letzte, pos>=2), H2 Kopfpaare (pos0 -> pos1). Null: Folgezeilen-Gruppe in
(Currier-Sprache x Abschnitt) permutiert. Kontrollen: Trennschärfe (O/E der Mitte-Paare) und Fehlalarm (symmetrisiert).
Ausgabe ../data/k1_kreis.json"""
import json, os, collections, numpy as np
import mcore, zz
OUT = os.environ.get('M_OUT', '../data'); SEED = mcore.SEED
T = mcore.voynich_text(); sect = {d['page']: d['I'] for d in zz.lines()}
G = lambda t: 0 if t in ('d', 'o') else (1 if t == 'q' else (2 if t in ('y', 'ch', 'sh') else 3))   # A Q Y R
S = np.zeros((4, 4)); S[0, 1] = S[1, 2] = S[2, 0] = 1; S[1, 0] = S[2, 1] = S[0, 2] = -1
def sets():
    H1, H2 = [], []
    for i in range(1, len(T)):
        a, b = T[i - 1], T[i]
        if a['page'] != b['page'] or a['par'] != b['par'] or a['unclear0'] or b['unclear0']: continue
        if b['last'] and b['pos'] >= 2 and a['pos'] >= 1: H1.append((i - 1, i))
        if a['pos'] == 0 and b['pos'] == 1: H2.append((i - 1, i))
    return H1, H2
def prep(P):
    a = np.array([G(T[x]['w'][0][0]) for x, _ in P]); b = np.array([G(T[y]['w'][0][0]) for _, y in P])
    st = [(T[y]['L'], sect.get(T[y]['page'])) for _, y in P]; u = {s: k for k, s in enumerate(sorted(set(st), key=str))}
    s = np.array([u[x] for x in st]); o = np.argsort(s, kind='stable')
    return a[o], b[o], s[o]
def pval(a, b, s, nperm, rng):
    c0 = S[a, b].sum(); R = rng.random((nperm, len(b))) + s[None, :]
    bp = b[np.argsort(R, axis=1)]; cn = S[a[None, :], bp].sum(1)
    return float(c0), float((1 + (cn >= c0).sum()) / (nperm + 1)), float(cn.mean())
def edges(a, b):
    N = np.zeros((4, 4), int); np.add.at(N, (a, b), 1)
    return N, [int(N[0, 1]), int(N[1, 0])], [int(N[1, 2]), int(N[2, 1])], [int(N[2, 0]), int(N[0, 2])]
def verdict(a, b, s, nperm, rng):
    c, p, cm = pval(a, b, s, nperm, rng); N, e1, e2, e3 = edges(a, b)
    return dict(C=c, C_null=cm, p=p, AQ=e1, QY=e2, YA=e3, alle_kanten=all(x > y for x, y in (e1, e2, e3)),
                bestaetigt=bool(p < 0.005 and all(x > y for x, y in (e1, e2, e3))), n=len(a), n_AQY=int(((a < 3) & (b < 3)).sum()))
# O/E der Mitte-Paare (Quelle der Hypothese)
MP = mcore.mitte_pairs(T); ma = np.array([G(T[x]['w'][0][0]) for x, _ in MP]); mb = np.array([G(T[y]['w'][0][0]) for _, y in MP])
Nm = np.zeros((4, 4)); np.add.at(Nm, (ma, mb), 1); OE = Nm / (Nm.sum(1, keepdims=True) * Nm.sum(0, keepdims=True) / Nm.sum())
OEs = (OE + OE.T) / 2
def simulate(a, b, s, OEx, nsim, rng):
    hits = 0
    marg = np.array([np.bincount(b[s == k], minlength=4) for k in range(s.max() + 1)], float); marg /= marg.sum(1, keepdims=True)
    for _ in range(nsim):
        pr = marg[s] * OEx[a]; pr /= pr.sum(1, keepdims=True)
        bs = (rng.random(len(a))[:, None] > np.cumsum(pr, 1)).sum(1)
        hits += verdict(a, bs, s, 2000, rng)['bestaetigt']
    return hits / nsim
H1, H2 = sets()
if __name__ == '__main__':
  out = dict(OE_mitte=np.round(OE, 3).tolist())
  for name, P in (('H1_Endpaare', H1), ('H2_Kopfpaare', H2)):
    a, b, s = prep(P); rng = np.random.default_rng([SEED, 31, len(P)])
    pw = simulate(a, b, s, OE, 1000, rng); fa = simulate(a, b, s, OEs, 1000, rng)
    out[name] = dict(n=len(P), trennschaerfe=pw, fehlalarm=fa); print(name, out[name], flush=True)
  json.dump(out, open(os.path.join(OUT, 'k1_kreis.json'), 'w'), indent=1)
