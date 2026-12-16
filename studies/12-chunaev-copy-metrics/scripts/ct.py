"""Nachbau der Copy-Transform-Kennzahlen nach Chunaev 2026 (arXiv 2612.21159), vereinfacht.

Modell je Token t:  S_t = (1-pi)*P_bg(x_t) + pi * sum_{j in Fenster} kappa(t-j) * phi_{r(j,t)}
  - P_bg: Zeichen-Bigramm mit STX/ETX, add-0.25 (BO=2), Zaehlungen per EM mit Hintergrund-Verantwortung gewichtet.
  - r(j,t): eindeutige LCP/LCS-Blockregel (copy_full, ins/del/sub an beg/mid/end mit Zeichenketten).
    Filter wie im Paper: |Laengendiff|<=ED=3, Bigramm-Jaccard>=0.15 (ausser exakt), max(del,ins)<=3, del+ins<=BL=6.
  - kappa: exp(-eta*d) normiert ueber alle Positionen im Fenster W (Rueckblick), Halbwertszeit in [2,500], Prior lognormal um 50.
  - phi: (n_r + alpha*w_r)/(sum n + alpha), w_r ~ exp(-lambda*L_r), alpha=0.5, lambda=1.
  - Gate pi=(1+n_copy)/(2+T).
Abweichungen: epsilon-Terme (Regel passt nicht) weggelassen, kein Zweistufen-Pruning (nur phi>0.001 = aktiv), W fest.
Kennzahlen auf den letzten 20 % (Quellen duerfen im Training liegen):
  exact, edit = mittlere Verantwortung; gain = mittl. log S_t - log P_bg0 (reines Bigramm, auf Training gefittet), nats/Token;
  medial = Anteil 'mid' an der Edit-Verantwortung; Zeilenrand: Kopiermasse Zeilenanfang/-ende minus Mitte (alle Tokens, Verantwortungen nach Fit)."""
import math, numpy as np
from collections import Counter, defaultdict

ED, BL, ALPHA, LAM, A0, B0, K = 3, 6, 0.5, 1.0, 1.0, 1.0, 0.25

def bigr(w): return set(w[i:i+2] for i in range(len(w)-1)) if len(w) > 1 else {w}

def rule(src, tgt):
    if src == tgt: return ('copy',)
    m = min(len(src), len(tgt)); p = 0
    while p < m and src[p] == tgt[p]: p += 1
    s = 0
    while s < m - p and src[-1-s] == tgt[-1-s]: s += 1
    d = src[p:len(src)-s]; i = tgt[p:len(tgt)-s]
    if max(len(d), len(i)) > ED or len(d)+len(i) > BL: return None
    pos = 'beg' if p == 0 else ('end' if s == 0 else 'mid')
    op = 'ins' if not d else ('del' if not i else 'sub')
    return (op, pos, d, i)

def candidates(words, W):
    """Liste je t: [(d, rule_id)], rules: Liste Regeln."""
    rid = {}; rules = []; T = len(words)
    bg = [bigr(w) for w in words]
    cand_t, cand_d, cand_r = [], [], []
    cache = {}
    for t in range(1, T):
        x = words[t]; lx = len(x); bx = bg[t]
        for j in range(max(0, t-W), t):
            y = words[j]
            if abs(len(y)-lx) > ED: continue
            key = (y, x)
            if key in cache: r = cache[key]
            else:
                if y != x:
                    by = bg[j]; inter = len(bx & by)
                    if inter == 0 or inter/len(bx | by) < 0.15: cache[key] = None; continue
                r = rule(y, x); cache[key] = r
            if r is None: continue
            if r not in rid: rid[r] = len(rules); rules.append(r)
            cand_t.append(t); cand_d.append(t-j); cand_r.append(rid[r])
    return np.array(cand_t, np.int64), np.array(cand_d, np.int64), np.array(cand_r, np.int64), rules

class Bigram:
    def __init__(self, words, weights=None, alpha=None):
        self.alpha = alpha or sorted(set(''.join(words)) | {'^', '$'})
        self.ix = {c: i for i, c in enumerate(self.alpha)}; V = len(self.alpha)
        C = np.zeros((V, V))
        if weights is None: weights = np.ones(len(words))
        for w, g in zip(words, weights):
            s = '^'+w+'$'
            for a, b in zip(s, s[1:]): C[self.ix[a], self.ix[b]] += g
        self.LP = np.log((C+K)/(C.sum(1, keepdims=True)+K*V))
    def logp(self, w):
        s = '^'+w+'$'; ix = self.ix
        return sum(self.LP[ix[a], ix[b]] for a, b in zip(s, s[1:]))

NORM = 'cand'   # 'cand' = Normierung ueber behaltene Kandidaten (Paper-Lesart), 'win' = ueber ganzes Fenster
def kappa_log_c(d, h, W, t, T):
    if NORM == 'win': return kappa_log(d, h, W, t)
    eta = math.log(2)/h; a = -eta*d
    Z = np.bincount(t, weights=np.exp(a), minlength=T)
    return a - np.log(Z[t])
def kappa_log(d, h, W, t):
    """log kappa fuer Abstaende d bei Token t (Normierung ueber 1..min(t,W))."""
    eta = math.log(2)/h; n = np.minimum(t, W).astype(float)
    # sum_{k=1}^{n} exp(-eta k) = e^{-eta}(1-e^{-eta n})/(1-e^{-eta})
    Z = math.exp(-eta)*(1-np.exp(-eta*n))/(1-math.exp(-eta))
    return -eta*d - np.log(Z)

def fit(words, train_end, W=250, iters=40, h0=50.0, verbose=False, cmin=None, cand=None):
    T = len(words)
    ct, cd, cr, rules = cand if cand is not None else candidates(words, W)
    alpha = sorted(set(''.join(words)) | {'^', '$'})
    R = len(rules)
    L = np.array([0 if r[0] == 'copy' else len(r[2])+len(r[3]) for r in rules], float)
    wprior = np.exp(-LAM*L); wprior /= wprior.sum()
    # Training: Tokens 0..train_end-1 ; Quellen jeweils davor
    tr = ct < train_end
    lbg_cache = {}
    def bglp(bg):
        return np.array([bg.logp(w) for w in words])
    bg = Bigram(words[:train_end], alpha=alpha)
    bg0 = bg
    lb0 = bglp(bg0)
    pi = 0.3; h = h0; phi = np.full(R, 1.0/R)
    tt = np.arange(T)
    for it in range(iters):
        lb = bglp(bg)
        lk = kappa_log_c(cd, h, W, ct, T)
        lc = math.log(pi) + lk + np.log(phi[cr]+1e-300)
        ec = np.exp(lc)
        copysum = np.bincount(ct, weights=ec, minlength=T)
        bgp = (1-pi)*np.exp(lb)
        S = bgp + copysum
        gam = ec / S[ct]
        gbg = bgp / S
        # M-Schritt nur auf Training
        m = tr
        n_copy = gam[m].sum(); Ttr = train_end
        pi = (A0+n_copy)/(A0+B0+Ttr)
        nr = np.bincount(cr[m], weights=gam[m], minlength=R)
        phi = (nr + ALPHA*wprior)/(nr.sum()+ALPHA)
        # h: Gitter-Maximierung mit Prior
        best = None
        for hh in np.exp(np.linspace(math.log(2), math.log(500), 60)):
            v = (gam[m]*kappa_log_c(cd, hh, W, ct, T)[m]).sum() - 0.5*(math.log(hh/50))**2
            if best is None or v > best[0]: best = (v, hh)
        h = best[1]
        bg = Bigram(words[:train_end], weights=gbg[:train_end], alpha=alpha)
        if cmin and it == iters//2 - 1:
            keep = nr >= cmin; keep |= np.array([r[0]=='copy' for r in rules])
            k = keep[cr]; ct, cd, cr = ct[k], cd[k], cr[k]; tr = ct < train_end
            phi = np.where(keep, phi, 0.0); phi /= phi.sum()
        if verbose: print(it, round(pi, 3), round(h, 1), round(float(np.log(S[:train_end]).mean()), 4), flush=True)
    # Endzustand: Verantwortungen
    lb = bglp(bg); lk = kappa_log_c(cd, h, W, ct, T)
    ec = np.exp(math.log(pi)+lk+np.log(phi[cr]+1e-300))
    copysum = np.bincount(ct, weights=ec, minlength=T); bgp = (1-pi)*np.exp(lb); S = bgp+copysum
    gam = ec/S[ct]
    isexact = np.array([r[0] == 'copy' for r in rules])
    pos = np.array([r[1] if r[0] != 'copy' else 'copy' for r in rules])
    gx = np.bincount(ct, weights=gam*isexact[cr], minlength=T)
    ge = np.bincount(ct, weights=gam*(~isexact[cr]), minlength=T)
    gmid = np.bincount(ct, weights=gam*(pos[cr] == 'mid'), minlength=T)
    gbeg = np.bincount(ct, weights=gam*(pos[cr] == 'beg'), minlength=T)
    ho = tt >= train_end
    out = dict(T=T, W=W, pi=pi, h=h, active=int((phi > 0.001).sum()), nrules=R,
               exact=float(gx[ho].mean()), edit=float(ge[ho].mean()),
               gain=float((np.log(S[ho]) - lb0[ho]).mean()),
               medial=float(gmid[ho].sum()/max(ge[ho].sum(), 1e-12)),
               beg=float(gbeg[ho].sum()/max(ge[ho].sum(), 1e-12)))
    return out, gx+ge, ge

def line_effect(copy, lines_pos):
    """lines_pos: Array 0=Mitte,1=Zeilenanfang,2=Zeilenende (Einwortzeilen ausgelassen = -1)."""
    lp = np.asarray(lines_pos)
    mid = copy[lp == 0].mean()
    return dict(ini_minus_mid=float(copy[lp == 1].mean()-mid), fin_minus_mid=float(copy[lp == 2].mean()-mid), mid=float(mid))
