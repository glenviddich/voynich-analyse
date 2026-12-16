"""Zeilenanfang-Marker (Plan zeilenanfang/PLAN.md, 24.11.2026): gemeinsamer Kern.

Bausteine (strikt getrennt):
  Daten     : voynich_text(), natural_text(), d_text()  -> Liste von Zeilen (dict) mit 'w' = Liste Wörter als Token-Tupel
  Struktur  : main_lines(), mitte_pairs(), binnen(), rewrap()
  Modell    : WB  (Zeichen-4-Gramm mit Wortrand, Witten-Bell, dicht in numpy), cv_scores() 10-fach nach Seiten
  Mischung  : em() (Anteil Zusatz je Klasse), t1() komplette Schätzung inkl. Binnen-Kontrolle
Pfade per Umgebung: KS_ZL (ZL 3b), KS_BIB (Bibel-XML), KS_ALT (runs.pkl/slots.pkl für Modell D), KS_SKRIPTE (kanalsuche/skripte mit basis.py).
"""
import os, sys, re, unicodedata, collections
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SEED = 20261124
TOK = re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
VCLASSES = ['y', 'o', 'd', 's', 'sh', 'ch', 't', 'p', 'q', 'k', 'l']   # + 'Rest' (Plan §6 T1)
ORDER = 4

# ---------------------------------------------------------------- Daten
def voynich_text():
    import zz
    L = zz.lines()
    out = []; par = -1
    for d in L:
        if d['pos'] == 0: par += 1
        out.append(dict(page=d['page'], pos=d['pos'], last=d['last'], unclear0=d['unclear0'], par=par,
                        H=d['H'], L=d['L'], pc=('F' if d['pos'] == 0 else ('E' if d['last'] else ('2' if d['pos'] == 1 else 'M'))),
                        w=[tuple(TOK.findall(x)) for x in d['ws']]))
    return out

def fill(lines, words):
    """Wortstrom (Token-Tupel) auf die Zeilenstruktur legen."""
    out = []; i = 0
    for d in lines:
        n = len(d['w']); e = dict(d); e['w'] = list(words[i:i + n]); i += n; out.append(e)
    assert i <= len(words)
    return out

def natural_words(lang, bib=os.environ.get('KS_BIB', os.path.join(HERE, '..', 'bib'))):
    t = open(os.path.join(bib, lang + '.xml'), encoding='utf-8').read()
    s = ' '.join(re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>', t, flags=re.S))
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c)).replace('ß', 'ss')
    return [tuple(w) for w in re.findall(r'[^\W\d_]+', s)]

def d_words(n, seed):
    sys.path.insert(0, os.environ.get('KS_SKRIPTE', os.path.join(HERE, '..', '..', '03-channel-search-and-generators', 'scripts')))
    import basis
    return [tuple(TOK.findall(x)) for x in basis.genD_words(n, seed)]

# ---------------------------------------------------------------- Struktur
def main_lines(T):
    """Hauptmenge: Mitte-Zeilen (pos>=2, nicht Absatz-Letzte), Erstwort sicher lesbar."""
    return [i for i, d in enumerate(T) if d['pos'] >= 2 and not d['last'] and not d['unclear0']]

def mitte_pairs(T, readable=True):
    P = []
    for i in range(1, len(T)):
        a, b = T[i - 1], T[i]
        if a['page'] != b['page']: continue
        if b['pos'] >= 2 and not b['last'] and a['pos'] >= 1:
            if readable and (a['unclear0'] or b['unclear0']): continue
            P.append((i - 1, i))
    return P

def binnen(T, k=2):
    """Binnenwörter: Position >= k+1 (Index >= k) und nicht letztes Wort. Liefert (Zeile, Index)."""
    return [(i, j) for i, d in enumerate(T) for j in range(k, len(d['w']) - 1)]

def paragraphs(T):
    g = collections.defaultdict(list)
    for i, d in enumerate(T): g[d['par']].append(i)
    return list(g.values())

def rewrap(T, rng, PARS=None):
    """Umbruch-Null: Wörter je Absatz kreisförmig um zufällige Zahl verschieben, Wortzahlen je Zeile bleiben."""
    PARS = PARS or paragraphs(T)
    out = [dict(d) for d in T]
    for idx in PARS:
        ws = [w for i in idx for w in T[i]['w']]; n = len(ws)
        if n < 2: continue
        k = int(rng.integers(1, n)); ws = ws[k:] + ws[:k]; p = 0
        for i in idx:
            m = len(T[i]['w']); out[i]['w'] = ws[p:p + m]; p += m
    return out

def folds_of(T, k=10, seed=SEED):
    pages = sorted({d['page'] for d in T}); r = np.random.default_rng(seed); perm = r.permutation(len(pages))
    return {pages[j]: int(i % k) for i, j in enumerate(perm)}

# ---------------------------------------------------------------- Zeichenmodell
class Vocab:
    """Token-Kodierung: Kontextsymbol 0 = '^', Tokens 1..V; Ziel-Index 0..V-1 = Token, V = '$'."""
    def __init__(self, toks):
        self.t = sorted(set(toks)); self.ix = {t: i + 1 for i, t in enumerate(self.t)}; self.V = len(self.t)
        self.ev = {}   # Zeichenfolge -> Ereignis-Indizes (flach in P4)
    def events(self, s):
        e = self.ev.get(s)
        if e is None:
            V = self.V; C = V + 1; T = V + 1
            c = [self.ix[x] for x in s]; pad = [0] * (ORDER - 1) + c; tg = [x - 1 for x in c] + [V]
            e = np.array([((pad[j] * C + pad[j + 1]) * C + pad[j + 2]) * T + tg[j] for j in range(len(tg))], dtype=np.int64)
            self.ev[s] = e
        return e

def wb_table(cnt4, V):
    """Witten-Bell-interpolierte log-Wahrscheinlichkeiten, Ordnung 4, dichte Tabelle (C,C,C,T)."""
    C = V + 1; T = V + 1
    c4 = cnt4.reshape(C, C, C, T); c3 = c4.sum(0); c2 = c3.sum(0); c1 = c2.sum(0)
    P = np.full(T, 1.0 / T)
    def step(c, Plow):
        tot = c.sum(-1, keepdims=True); ty = (c > 0).sum(-1, keepdims=True)
        with np.errstate(invalid='ignore', divide='ignore'):
            p = (c + ty * Plow) / (tot + ty)
        return np.where(tot > 0, p, np.broadcast_to(Plow, c.shape))
    P1 = step(c1, P); P2 = step(c2, P1[None, :]); P3 = step(c3, P2[None, :, :]); P4 = step(c4, P3[None, :, :, :])
    return np.log(P4).ravel()

def fold_tables(train_items, folds, voc):
    """10 CV-Modelle: Tabelle k trainiert auf Binnenwörtern aller Seiten außerhalb Falte k."""
    V = voc.V; size = (V + 1) ** 4; K = max(folds.values()) + 1
    cnt = collections.defaultdict(lambda: np.zeros(K))
    for pg, s in train_items: cnt[s][folds[pg]] += 1
    arr = list(cnt); C = np.array([cnt[s] for s in arr])
    EV = [voc.events(s) for s in arr]; lens = np.array([len(e) for e in EV]); flat = np.concatenate(EV)
    sid = np.repeat(np.arange(len(arr)), lens); tot = C.sum(1)
    return [wb_table(np.bincount(flat, weights=(tot - C[:, k])[sid], minlength=size), V) for k in range(K)]

def score(tables, strings, pages, folds, voc):
    """log P_int je Zeichenfolge, jeweils mit dem Modell der eigenen Falte (Seite nicht im Training)."""
    EV = [voc.events(s) for s in strings]; lens = np.array([len(e) for e in EV]); flat = np.concatenate(EV)
    sid = np.repeat(np.arange(len(strings)), lens); qf = np.array([folds[p] for p in pages])[sid]
    lp = np.empty(len(flat))
    for k, LP in enumerate(tables):
        m = qf == k; lp[m] = LP[flat[m]]
    return np.bincount(sid, weights=lp, minlength=len(strings))

def start_lp(tables, gs, pages, folds, voc):
    return np.array([tables[folds[p]][voc.ix[g] - 1] for g, p in zip(gs, pages)])

# ---------------------------------------------------------------- Mischung
def em(lZ, lW, cls, ncls, w=None, it=500, tol=1e-9):
    """Anteil pi_c je Klasse: Wort = pi*Z + (1-pi)*W. w = Gewichte (Bootstrap). Liefert pi (ncls,), Posterior z."""
    w = np.ones(len(lZ)) if w is None else w
    d = np.clip(lZ - lW, -60, 60); pi = np.full(ncls, 0.3)
    n = np.bincount(cls, weights=w, minlength=ncls)
    for _ in range(it):
        lp = np.log(np.clip(pi, 1e-12, 1 - 1e-12)) - np.log(np.clip(1 - pi, 1e-12, 1))
        z = 1 / (1 + np.exp(-(lp[cls] + d)))
        new = np.where(n > 0, np.bincount(cls, weights=w * z, minlength=ncls) / np.maximum(n, 1e-12), np.nan)
        if np.nanmax(np.abs(new - pi)) < tol: pi = new; break
        pi = np.nan_to_num(new, nan=0.0)
    lp = np.log(np.clip(pi, 1e-12, 1 - 1e-12)) - np.log(np.clip(1 - pi, 1e-12, 1))
    z = 1 / (1 + np.exp(-(lp[cls] + d)))
    return pi, z

def class_list_for(T, M):
    """Natürliche Sprachen: Anfangsbuchstaben mit >= 30 Fällen in der Hauptmenge einzeln, Rest gepoolt."""
    c = collections.Counter(T[i]['w'][0][0] for i in M)
    return sorted(g for g, v in c.items() if v >= 30)

def word_lik(T, items, tables, folds, voc):
    """Für Wörter (Zeile, Index): log P_Z (Rest als ganzes Wort) und log P_W (Wort | Anlaut)."""
    words = [T[i]['w'][j] for i, j in items]; pages = [T[i]['page'] for i, _ in items]
    lw_full = score(tables, words, pages, folds, voc); lz = score(tables, [w[1:] for w in words], pages, folds, voc)
    ls = start_lp(tables, [w[0] for w in words], pages, folds, voc)
    return lz, lw_full - ls, words

def t1(T, classes=VCLASSES, folds=None, M=None, want=False):
    """Komplette T1-Schätzung. Liefert dict mit pi je Klasse (Erstwort, Binnen), Delta, Gesamt-Delta, Posterior je Zeile."""
    folds = folds or folds_of(T); M = main_lines(T) if M is None else M
    cix = {g: i for i, g in enumerate(classes)}; R = len(classes); ncls = R + 1
    B = binnen(T); train = [(T[i]['page'], T[i]['w'][j]) for i, j in B]
    voc = Vocab([x for d in T for w in d['w'] for x in w]); tables = fold_tables(train, folds, voc)
    first = [(i, 0) for i in range(len(T)) if T[i]['w']]   # alle Zeilen (Posterior für T3), Schätzung nur auf M
    lzF, lwF, wF = word_lik(T, first, tables, folds, voc)
    lzB, lwB, wB = word_lik(T, B, tables, folds, voc)
    cF = np.array([cix.get(s[0], R) for s in wF]); cB = np.array([cix.get(s[0], R) for s in wB])
    row = {i: k for k, (i, _) in enumerate(first)}; mi = np.array([row[i] for i in M])
    piF, _ = em(lzF[mi], lwF[mi], cF[mi], ncls); piB, _ = em(lzB, lwB, cB, ncls)
    nF = np.bincount(cF[mi], minlength=ncls)
    dpi = piF - piB; tot = float(np.nansum(nF * dpi) / nF.sum())
    # Posterior aller Erstwörter mit pi der Hauptmenge
    lp = np.log(np.clip(piF, 1e-12, 1 - 1e-12)) - np.log(np.clip(1 - piF, 1e-12, 1))
    zF = 1 / (1 + np.exp(-(lp[cF] + np.clip(lzF - lwF, -60, 60))))
    zline = np.full(len(T), np.nan); zline[[i for i, _ in first]] = zF
    res = dict(piF=piF, piB=piB, dpi=dpi, nF=nF, dtot=tot, piF_tot=float((nF * piF).sum() / nF.sum()), z=zline)
    if want:
        res.update(lzF=lzF[mi], lwF=lwF[mi], cF=cF[mi], pgF=[T[i]['page'] for i in M], lzB=lzB, lwB=lwB, cB=cB,
                   pgB=[T[i]['page'] for i, _ in B], B=B, M=M, voc=voc, tables=tables, folds=folds)
    return res

# ---------------------------------------------------------------- Einfügungen (Positivkontrollen)
def anlaut_dist(T, M=None):
    M = main_lines(T) if M is None else M
    c = collections.Counter(T[i]['w'][0][0] for i in M); g = sorted(c); p = np.array([c[x] for x in g], float)
    return g, p / p.sum()

def insert_prefix(T, f, rng, dist, avoid_prev=False):
    gs, p = dist; out = [dict(d) for d in T]
    for i, d in enumerate(out):
        if not d['w'] or rng.random() >= f: continue
        q = p.copy()
        if avoid_prev and i > 0 and out[i - 1]['page'] == d['page'] and out[i - 1]['w']:
            pv = out[i - 1]['w'][0][0]
            if pv in gs: q[gs.index(pv)] = 0; q /= q.sum()
        g = gs[rng.choice(len(gs), p=q)]
        d['w'] = [(g,) + d['w'][0]] + list(d['w'][1:])
    return out

def insert_sequence(T, rng, dist, k=6, noise=0.3):
    """Positiv 3: je Absatz feste zyklische Reihenfolge der k häufigsten Anlaute, Start zufällig, 30 % Störung."""
    gs, p = dist; order = [gs[j] for j in np.argsort(-p)[:k]]; out = [dict(d) for d in T]
    for idx in paragraphs(T):
        s = int(rng.integers(k))
        for n, i in enumerate(idx):
            d = out[i]
            if not d['w']: continue
            g = order[(s + n) % k] if rng.random() >= noise else gs[rng.choice(len(gs), p=p)]
            d['w'] = [(g,) + d['w'][0]] + list(d['w'][1:])
    return out
