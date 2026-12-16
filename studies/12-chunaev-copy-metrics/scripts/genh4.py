"""Modell H4 = H3 (Drift, Abwandlungs-Echos, Randformen) + Woerter aus FESTEM Affix-Inventar wie bei Naibbe.
Neues Wort: mit p_uni ein ganzes Tabellenwort (UNI), sonst Praefix + Suffix aus der Tabelle (Gewichte ^ alpha).
Frische Woerter: k_fit Kandidaten, Wahl nach Anschlussregel basis.fitw.
Abwandlung: Wort in Praefix|Suffix zerlegen (falls im Inventar), eine Haelfte neu aus der Tabelle ziehen;
mit p_glyph stattdessen Glyph-Abwandlung wie H. Nicht zerlegbare Woerter (Randformen) -> Glyph-Abwandlung.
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

_CACHE = {}
def inventory(inv, K):
    key = (inv, K)
    if key not in _CACHE: _CACHE[key] = inv_naibbe() if inv == 'naibbe' else inv_voy(K)
    return _CACHE[key]

class GenH4(genh.GenH):
    def __init__(self, seed, inv='naibbe', K=80, p_uni=0.47, alpha=1.0, p_glyph=0.0, k_fit=4, **kw):
        super().__init__(seed, **kw)
        self.p.update(inv=inv, K=K, p_uni=p_uni, alpha=alpha, p_glyph=p_glyph, k_fit=k_fit)
        pre, suf, uni = inventory(inv, K)
        self.PRE = (list(pre), [v**alpha for v in pre.values()]); self.SUF = (list(suf), [v**alpha for v in suf.values()])
        self.UNI = (list(uni), [v**alpha for v in uni.values()]) if uni else None
        self.pset = set(pre); self.sset = set(suf)
        self._sp = {}
    def _fresh(self, plt):
        r = self.r
        if self.UNI and r.random() < self.p['p_uni']: c = r.choices(*self.UNI, k=self.p['k_fit'])
        else: c = [a + b for a, b in zip(r.choices(*self.PRE, k=self.p['k_fit']), r.choices(*self.SUF, k=self.p['k_fit']))]
        # Anschlussregel wie D: Kandidaten nach Wortende(vorher) -> Wortanfang gewichtet
        return r.choices(c, [basis.fitw(plt, TOK.findall(x)[0]) for x in c])[0]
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
