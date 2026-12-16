"""Modell H4 = H3 (Drift, Abwandlungs-Echos, Randformen) + Woerter aus FESTEM Affix-Inventar wie bei Naibbe.
Neues Wort: mit p_uni ein ganzes Tabellenwort (UNI), sonst Praefix + Suffix aus der Tabelle (Gewichte ^ alpha).
Frische Woerter: k_fit Kandidaten, Wahl nach Anschlussregel basis.fitw.
Abwandlung: Wort in Praefix|Suffix zerlegen (falls im Inventar), eine Haelfte neu aus der Tabelle ziehen;
mit p_glyph stattdessen Glyph-Abwandlung wie H. Nicht zerlegbare Woerter (Randformen) -> Glyph-Abwandlung.
H5-Erweiterungen (Standard aus): lam = Laengengewicht exp(-lam*Glyphen) auf Tabellenteile; n_tail/tail_mass = Long Tail
seltener Teile (add_tail); beta = Exponent der Anschlussregel (auch bei Wiederverwendung).
Inventare:
  inv='naibbe': Praefixe/Suffixe/Unigramm-Woerter aller 6 Naibbe-Tabellen (Greshko 2026), Gewicht je Eintrag
                = lateinische Buchstabenhaeufigkeit x Deckgewicht (52er-Deck). Externes Inventar, nicht an Voynich angepasst.
  inv='voy':    Voynich-Typen per Haeufigkeits-Zerlegung in Praefix|Suffix gespalten (3 Runden), oberste K Praefixe und
                K Suffixe nach Tokenzahl; Praefix darf leer sein. An Voynich angepasst = Obergrenze, kein fairer Test."""
import os, json, math, random
from collections import Counter
import basis, genh
TOK = basis.TOK
HERE = os.path.dirname(os.path.abspath(__file__))
# Lateinische Buchstabenhaeufigkeit (Vulgata, 23 Buchstaben nach Naibbe-Normalisierung j->i, k->c, w->u), gerundet
LAT = dict(A=8.9, B=1.6, C=3.6, D=3.0, E=11.4, F=0.9, G=1.2, H=1.0, I=11.4, L=3.3, M=5.6, N=6.8, O=5.2, P=2.6, Q=1.6, R=6.4,
           S=7.6, T=8.4, U=8.5, V=0.0, X=0.4, Y=0.1, Z=0.1)
DECK52 = dict(a=20, b1=8, b2=8, b3=8, g1=4, g2=4)

def inv_naibbe():
    T = json.load(open(os.environ.get('NAIBBE_TAB', os.path.join(HERE, 'naibbe_tabellen.json'))))
    pre, suf, uni = Counter(), Counter(), Counter()
    for n, dw in DECK52.items():
        for L, e in T[n].items():
            w = LAT.get(L, 0.1) * dw
            pre[e['pre']] += w; suf[e['suf']] += w; uni[e['uni']] += w
    return pre, suf, uni

def _ks(ts):
    """Erlaubte Spaltstellen: Praefix und Suffix je mind. 1 Glyph; Ein-Glyph-Woerter = leeres Praefix."""
    return range(1, len(ts)) if len(ts) >= 2 else [0]

def inv_voy(K=80, rounds=3):
    P = basis.voynich(); tc = Counter(x for p in P for l in p['lines'] for x in l)
    types = {w: TOK.findall(w) for w in tc}
    fp, fs = Counter(), Counter()
    for w, ts in types.items():                      # Start: alle Spaltungen gleich
        for k in _ks(ts):
            fp[''.join(ts[:k])] += 1; fs[''.join(ts[k:])] += 1
    split = {}
    for _ in range(rounds):
        split = {}
        for w, ts in types.items():
            best = max(_ks(ts), key=lambda k: math.log(fp[''.join(ts[:k])]+1) + math.log(fs[''.join(ts[k:])]+1))
            split[w] = (''.join(ts[:best]), ''.join(ts[best:]))
        fp, fs = Counter(), Counter()
        for w, (a, b) in split.items(): fp[a] += 1; fs[b] += 1
    tp, ts_ = Counter(), Counter()
    for w, (a, b) in split.items(): tp[a] += tc[w]; ts_[b] += tc[w]
    pre = Counter(dict(tp.most_common(K))); suf = Counter(dict(ts_.most_common(K)))
    return pre, suf, Counter()

def add_tail(cnt, n_tail, tail_mass, seed):
    """Long Tail (H5): n_tail zusaetzliche seltene Teile, einmalig und fest erzeugt (unabhaengig von der Generator-Saat):
    Tabellenteil nach Gewicht ziehen, 1 Glyph tauschen (Slot-Nachbar) oder streichen. Gewichte ~ 1/Rang,
    zusammen Anteil tail_mass an der Gesamtmasse."""
    if not n_tail or not cnt: return cnt
    r = random.Random(seed); keys = list(cnt); ws = list(cnt.values()); new = []; seen = set(cnt); tries = 0
    while len(new) < n_tail and tries < 200*n_tail:
        tries += 1; b = r.choices(keys + new, ws + [min(ws)]*len(new))[0]; ts = TOK.findall(b)
        if len(ts) > 1 and r.random() < 0.4: del ts[r.randrange(len(ts))]; x = ''.join(ts)
        else: x = basis.mutate_glyph(b, r)
        if x and x not in seen: seen.add(x); new.append(x)
    tot = sum(ws); H = sum(1.0/(i+1) for i in range(len(new))); m = tot*tail_mass/(1-tail_mass)
    out = Counter(cnt)
    for i, x in enumerate(new): out[x] = m/(i+1)/H
    return out

_CACHE = {}
def inventory(inv, K, n_tail=0, tail_mass=0.0):
    key = (inv, K, n_tail, tail_mass)
    if key not in _CACHE:
        pre, suf, uni = inv_naibbe() if inv == 'naibbe' else inv_voy(K)
        _CACHE[key] = (add_tail(pre, n_tail, tail_mass, 11), add_tail(suf, n_tail, tail_mass, 12), uni)
    return _CACHE[key]

class GenH4(genh.GenH):
    def __init__(self, seed, inv='naibbe', K=80, p_uni=0.47, alpha=1.0, p_glyph=0.0, k_fit=4, lam=0.0, n_tail=0, tail_mass=0.0, beta=1.0, **kw):
        super().__init__(seed, **kw)
        self.p.update(inv=inv, K=K, p_uni=p_uni, alpha=alpha, p_glyph=p_glyph, k_fit=k_fit, lam=lam, n_tail=n_tail, tail_mass=tail_mass, beta=beta)
        pre, suf, uni = inventory(inv, K, n_tail, tail_mass)
        # Gewicht^alpha, dazu Laengengewicht exp(-lam * Glyphenzahl) (H5: kuerzere Teile bevorzugen)
        W = lambda c: (list(c), [v**alpha * math.exp(-lam*len(TOK.findall(k))) for k, v in c.items()])
        self.PRE = W(pre); self.SUF = W(suf); self.UNI = W(uni) if uni else None
        self.pset = set(pre); self.sset = set(suf)
        self._sp = {}
    def _fresh(self, plt):
        r = self.r
        if self.UNI and r.random() < self.p['p_uni']: c = r.choices(*self.UNI, k=self.p['k_fit'])
        else: c = [a + b for a, b in zip(r.choices(*self.PRE, k=self.p['k_fit']), r.choices(*self.SUF, k=self.p['k_fit']))]
        # Anschlussregel wie D: Kandidaten nach Wortende(vorher) -> Wortanfang gewichtet
        return r.choices(c, [basis.fitw(plt, TOK.findall(x)[0], self.p['beta']) for x in c])[0]
    def _split(self, w):
        if w in self._sp: return self._sp[w]
        ts = TOK.findall(w); out = None
        for k in range(0, len(ts)):
            a, b = ''.join(ts[:k]), ''.join(ts[k:])
            if a in self.pset and b in self.sset: out = (a, b); break
        self._sp[w] = out; return out
    def _mutate(self, w):
        r = self.r; sp = self._split(w)
        if sp is None or r.random() < self.p['p_glyph']: return super()._mutate(w)
        a, b = sp
        if r.random() < 0.5: return r.choices(*self.PRE)[0] + b
        return a + r.choices(*self.SUF)[0]
