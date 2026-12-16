"""Zeilenanfang-Marker: Tests T3 (Kopplung an senkrechte Vermeidung) und T4 (Richtung), Plan §6."""
import collections
import numpy as np

def ft_of(T, i): return T[i]['w'][0][0]

def expected_same(T, P, strata_key, pool):
    """Analytische Erwartung P(gleiches Erstzeichen) je Paar unter Permutation innerhalb der Strata (wie c1d)."""
    S = collections.defaultdict(collections.Counter)
    for i in pool: S[strata_key(i)][ft_of(T, i)] += 1
    e = np.empty(len(P))
    for k, (a, b) in enumerate(P):
        sa, sb = strata_key(a), strata_key(b); ca, cb = S[sa], S[sb]; na, nb = sum(ca.values()), sum(cb.values())
        if sa == sb:
            e[k] = sum(v * (v - 1) for v in ca.values()) / (na * (na - 1)) if na > 1 else np.nan
        else:
            e[k] = sum(v * cb[g] for g, v in ca.items()) / (na * nb)
    return e

def t3(T, z, P, nperm=2000, rng=None):
    """O/E gleiches Erstzeichen je Gruppe (beide markiert / gemischt / beide unmarkiert) und Test D = OE_uu - OE_mm."""
    rng = rng or np.random.default_rng(20261124)
    pool = sorted({i for p in P for i in p} | {i for i, d in enumerate(T) if d['w'] and not d['unclear0']})
    pool = [i for i in pool if not np.isnan(z[i])]
    P = [(a, b) for a, b in P if not np.isnan(z[a]) and not np.isnan(z[b])]
    same = np.array([ft_of(T, a) == ft_of(T, b) for a, b in P], float)
    e = expected_same(T, P, lambda i: (T[i]['page'], T[i]['pc']), pool)
    ok = ~np.isnan(e); P = [p for p, o in zip(P, ok) if o]; same, e = same[ok], e[ok]
    mark = np.zeros(len(T), bool); mark[pool] = z[pool] > 0.5
    pa = np.array([a for a, _ in P]); pb = np.array([b for _, b in P])
    def oe(mk):
        g = mk[pa].astype(int) + mk[pb].astype(int)          # 2 = beide markiert, 1 = gemischt, 0 = beide unmarkiert
        s = np.bincount(g, weights=same, minlength=3); x = np.bincount(g, weights=e, minlength=3)
        n = np.bincount(g, minlength=3)
        with np.errstate(invalid='ignore', divide='ignore'): return s / x, n
    o, n = oe(mark); D = o[0] - o[2]
    # Null: Markierung innerhalb (Seite, Anfangszeichen) permutieren
    strata = collections.defaultdict(list)
    for i in pool: strata[(T[i]['page'], ft_of(T, i))].append(i)
    groups = [np.array(v) for v in strata.values() if len(v) > 1]
    Dn = np.empty(nperm)
    for r in range(nperm):
        mk = mark.copy()
        for gidx in groups: mk[gidx] = mark[rng.permutation(gidx)]
        on, _ = oe(mk); Dn[r] = on[0] - on[2]
    Dn = Dn[~np.isnan(Dn)]
    p = float((1 + (Dn >= D).sum()) / (len(Dn) + 1))
    # Zusatz: Null innerhalb (Seite, Position, Markiert-Klasse)
    e2 = expected_same(T, P, lambda i: (T[i]['page'], T[i]['pc'], bool(mark[i])), pool)
    g = mark[pa].astype(int) + mark[pb].astype(int)
    ok2 = ~np.isnan(e2)
    o2 = [float(same[(g == k) & ok2].sum() / e2[(g == k) & ok2].sum()) if ((g == k) & ok2).any() else None for k in range(3)]
    return dict(n_paare=n.tolist(), OE_uu=float(o[0]), OE_gemischt=float(o[1]), OE_mm=float(o[2]), D=float(D), p=p,
                D_null_mittel=float(Dn.mean()), D_null_995=float(np.quantile(Dn, 0.995)),
                OE_Null_in_Markklasse=dict(uu=o2[0], gemischt=o2[1], mm=o2[2]),
                bestaetigt=bool(p < 0.005 and D >= 0.2), n_markiert=int(mark[pool].sum()), n_pool=len(pool))

def t4(T, P, nperm=2000, rng=None):
    """Richtungstest: S = Σ_{a<b} (N_ab - N_ba)^2 / (N_ab + N_ba); Null = je Absatz Paar-Richtung mit p=1/2 umkehren."""
    rng = rng or np.random.default_rng(20261124)
    gs = sorted({ft_of(T, i) for p in P for i in p}); ix = {g: k for k, g in enumerate(gs)}; G = len(gs)
    a = np.array([ix[ft_of(T, x)] for x, _ in P]); b = np.array([ix[ft_of(T, y)] for _, y in P])
    par = np.array([T[y]['par'] for _, y in P]); up, pinv = np.unique(par, return_inverse=True)
    iu = np.triu_indices(G, 1)
    def S(a, b):
        N = np.bincount(a * G + b, minlength=G * G).reshape(G, G); x, y = N[iu], N.T[iu]; m = (x + y) > 0
        return float(((x - y)[m] ** 2 / (x + y)[m]).sum())
    s0 = S(a, b); sn = np.empty(nperm)
    for r in range(nperm):
        fl = rng.random(len(up)) < 0.5; f = fl[pinv]
        sn[r] = S(np.where(f, b, a), np.where(f, a, b))
    p = float((1 + (sn >= s0).sum()) / (nperm + 1))
    N = np.bincount(a * G + b, minlength=G * G).reshape(G, G)
    asym = sorted(((int(N[i, j]), int(N[j, i]), gs[i], gs[j]) for i, j in zip(*iu) if N[i, j] + N[j, i] >= 15),
                  key=lambda t: -abs(t[0] - t[1]) / np.sqrt(t[0] + t[1]))[:10]
    return dict(n=len(P), S=s0, S_null_mittel=float(sn.mean()), S_null_995=float(np.quantile(sn, 0.995)), p=p,
                bestaetigt=bool(p < 0.005), staerkste_asymmetrien=[f'{x}->{y}: {u} / {v}' for u, v, x, y in asym])
