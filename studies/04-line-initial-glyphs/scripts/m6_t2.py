"""T2 Erkundung (Plan §7): Sieht der Zeilenanfang nach Abtrennen des Erstzeichens normaler aus?
Markiert = Posterior Zusatz > 0,5. Vergleich derselben Prozedur an Erstwörtern (A), Wörtern an Position 3 (B, gleiche π_g)
und an Erstwörtern neu umbrochener Texte (C, 50 Umbrüche). Bootstrap über Seiten (1.000) für A und B.
Maße: Länge (EVA-Buchstaben), Überraschung je Zeichen (bit, P_int), JSD Anlaut gegen Binnen (bit), Timm-Zweitwort
(Wort 2 echtes Teilstück von Wort 1), Anomalie-Rate nach JoJo_Jost (Wort enthält Token-Bigramm mit PMI < 0, Binnen-Statistik).
Ausgabe ../data/m6_t2.json"""
import json, os, collections, numpy as np
import mcore
OUT = os.environ.get('M_OUT', '../data'); rng = np.random.default_rng([mcore.SEED, 8])
T = mcore.voynich_text(); K = len(mcore.VCLASSES) + 1; cix = {g: i for i, g in enumerate(mcore.VCLASSES)}
s = lambda w: ''.join(w)
def jsd(p, q):
    ks = set(p) | set(q); P = np.array([p.get(k, 0) for k in ks], float); Q = np.array([q.get(k, 0) for k in ks], float)
    P /= P.sum(); Q /= Q.sum(); M = (P + Q) / 2
    f = lambda a: np.sum(a[a > 0] * np.log2(a[a > 0] / M[a > 0])); return float((f(P) + f(Q)) / 2)
def analyse(X, r):
    """Liefert je Wortmenge Listen pro Wort (für Bootstrap) und Referenzen."""
    B = r['B']; voc, tab, F = r['voc'], r['tables'], r['folds']
    bw = [X[i]['w'][j] for i, j in B]
    bg = collections.Counter((a, b) for w in bw for a, b in zip(w, w[1:])); u = collections.Counter(x for w in bw for x in w)
    nb = sum(bg.values()); nu = sum(u.values())
    def anom(w):
        for a, b in zip(w, w[1:]):
            if bg[(a, b)] == 0 or np.log(bg[(a, b)] / nb / (u[a] / nu * u[b] / nu)) < 0: return 1
        return 0
    def surpr(ws, pages):
        lp = mcore.score(tab, ws, pages, F, voc); return -lp / np.log(2) / np.array([len(w) + 1 for w in ws])
    ref = dict(laenge=float(np.mean([len(s(w)) for w in bw])), anomalie=float(np.mean([anom(w) for w in bw])),
               ueberr=float(np.mean(surpr(bw, [X[i]['page'] for i, _ in B]))), anlaut=collections.Counter(w[0] for w in bw))
    # Position-3-Wörter, gleiche π_g wie Erstwörter
    P3 = [(i, 2) for i, d in enumerate(X) if len(d['w']) > 3]
    lz, lw, w3 = mcore.word_lik(X, P3, tab, F, voc); c3 = np.array([cix.get(w[0], K - 1) for w in w3])
    lpi = np.log(np.clip(r['piF'], 1e-12, 1 - 1e-12)) - np.log(np.clip(1 - r['piF'], 1e-12, 1))
    z3 = 1 / (1 + np.exp(-(lpi[c3] + np.clip(lz - lw, -60, 60))))
    M = r['M']; zM = r['z'][M]
    def rows(items, z):
        out = []
        for (i, j), zz in zip(items, z):
            w = X[i]['w'][j]; nx = X[i]['w'][j + 1] if j + 1 < len(X[i]['w']) else None; m = zz > 0.5 and len(w) > 1
            rr = w[1:] if m else w
            out.append(dict(pg=X[i]['page'], m=m, w=w, r=rr, nx=nx))
        return out
    return ref, rows([(i, 0) for i in M], zM), rows(P3, z3), surpr
def metrics(rowsA, ref, surpr):
    mk = [x for x in rowsA if x['m']]
    if not mk: return None
    sub = lambda w, v: v is not None and len(v) >= 1 and s(v) != s(w) and s(v) in s(w)
    pg = [x['pg'] for x in mk]
    out = dict(n=len(rowsA), n_markiert=len(mk), anteil_markiert=len(mk) / len(rowsA),
               laenge_vor=np.mean([len(s(x['w'])) for x in mk]), laenge_nach=np.mean([len(s(x['r'])) for x in mk]),
               ueberr_vor=float(np.mean(surpr([x['w'] for x in mk], pg))), ueberr_nach=float(np.mean(surpr([x['r'] for x in mk], pg))),
               jsd_vor=jsd(collections.Counter(x['w'][0] for x in rowsA), ref['anlaut']),
               jsd_nach=jsd(collections.Counter(x['r'][0] for x in rowsA), ref['anlaut']),
               timm_vor=np.mean([sub(x['w'], x['nx']) for x in rowsA]), timm_nach=np.mean([sub(x['r'], x['nx']) for x in rowsA]),
               timm_mk_vor=np.mean([sub(x['w'], x['nx']) for x in mk]), timm_mk_nach=np.mean([sub(x['r'], x['nx']) for x in mk]))
    return out
def with_anom(rowsA, ref, surpr, anom):
    m = metrics(rowsA, ref, surpr)
    if m is None: return None
    m['anom_alle_vor'] = np.mean([anom(x['w']) for x in rowsA]); m['anom_alle_nach'] = np.mean([anom(x['r']) for x in rowsA])
    for k in ('laenge', 'ueberr', 'jsd', 'timm', 'timm_mk', 'anom_alle'): m['d_' + k] = m[k + '_nach'] - m[k + '_vor']
    return {k: float(v) for k, v in m.items()}
def run(X):
    r = mcore.t1(X, want=True); ref, A, B3, surpr = analyse(X, r)
    bw = [X[i]['w'][j] for i, j in r['B']]
    bg = collections.Counter((a, b) for w in bw for a, b in zip(w, w[1:])); u = collections.Counter(x for w in bw for x in w)
    nb = sum(bg.values()); nu = sum(u.values())
    anom = lambda w: int(any(bg[(a, b)] == 0 or np.log(bg[(a, b)] / nb / (u[a] / nu * u[b] / nu)) < 0 for a, b in zip(w, w[1:])))
    return r, ref, A, B3, surpr, anom
r, ref, A, B3, surpr, anom = run(T)
res = dict(referenz_binnen={k: v for k, v in ref.items() if k != 'anlaut'})
res['A_Erstwort'] = with_anom(A, ref, surpr, anom); res['B_Position3'] = with_anom(B3, ref, surpr, anom)
pages = sorted({d['page'] for d in T})
def boot(rows, n=1000):
    by = collections.defaultdict(list)
    for x in rows: by[x['pg']].append(x)
    out = collections.defaultdict(list)
    for _ in range(n):
        smp = [x for p in rng.choice(pages, len(pages)) for x in by.get(p, [])]
        m = with_anom(smp, ref, surpr, anom)
        for k in ('d_laenge', 'd_ueberr', 'd_jsd', 'd_timm', 'd_anom_alle'): out[k].append(m[k])
    return {k: [round(float(np.quantile(v, 0.025)), 4), round(float(np.quantile(v, 0.975)), 4)] for k, v in out.items()}
res['A_ki95'] = boot(A); res['B_ki95'] = boot(B3)
C = []
for k in range(50):
    X = mcore.rewrap(T, np.random.default_rng([mcore.SEED, 9, k])); rr, rf, Ar, _, sp, an = run(X)
    m = with_anom(Ar, rf, sp, an)
    if m: C.append(m)
res['C_Umbruch'] = {k: [round(float(np.mean([c[k] for c in C])), 4), round(float(np.quantile([c[k] for c in C], 0.025)), 4),
                        round(float(np.quantile([c[k] for c in C], 0.975)), 4)] for k in C[0]}
res['C_hinweis'] = 'Mittel, 2,5 %- und 97,5 %-Quantil über 50 Umbrüche'
json.dump(res, open(os.path.join(OUT, 'm6_t2.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False))
