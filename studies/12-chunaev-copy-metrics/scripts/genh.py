"""Modell H (H3: Drift ueber p_sec = Quelle aus eigenem Abschnitt/Hand, p_rec = Quelle aus juengsten L_rec Tokens; H2 mit v_near: kurze Abwandlungs-Echos aus den letzten K_near Woertern, nie exakt): Wortschatz waechst durch Abwandlung GLOBAL (nicht aus dem Nahfenster), Wiederverwendung nach Haeufigkeit,
schwache weitreichende Wiederholung, Anschlussregel wie D, eigene Formen an Zeilenraendern. Erzeugt direkt in Voynichs Seiten/Zeilen.

Pro Token:
  mit p_new: neuer Typ  -> mit m_mut Abwandlung (1 Glyph sub/del/ins) eines Typs, gezogen nach Haeufigkeit global,
                           sonst frisch aus dem Lauf-Modell (basis.fresh)
  sonst Wiederverwendung -> mit r_loc aus den letzten L Tokens (gleichverteilt), sonst global nach Haeufigkeit (Ziehung aus allen bisherigen Tokens)
  Kandidaten (k_cand Stueck) werden nach der Anschlussregel basis.fitw (Wortende->Wortanfang) gewichtet.
Zeilenanfang (nicht Absatzanfang): mit z ein Zusatzglyph (y,o,d,t,s nach ZL-Traegeranteilen) vor das Wort.
Zeilenende: p_new mal f_new (seltene Formen), mit e_m Endglyph durch 'm' ersetzt.
Absatzanfang: mit g Galgen-Glyph (p,t,k,f) vorangestellt."""
import random, numpy as np
import basis
TOK = basis.TOK
CARR = (['y', 'o', 'd', 't', 's'], [0.39, 0.29, 0.28, 0.23, 0.15])
GAL = (['p', 't', 'k', 'f'], [0.45, 0.3, 0.2, 0.05])

class GenH:
    def __init__(self, seed, p_sec=0.0, p_rec=0.0, L_rec=2000, sec_key='H', v_near=0.0, K_near=10, p_new=0.12, m_mut=0.7, a=1.0, r_loc=0.1, L=200, k_cand=4, z=0.2, f_new=2.0, e_m=0.1, g=0.6):
        self.r = random.Random(seed); self.p = dict(p_sec=p_sec, p_rec=p_rec, L_rec=L_rec, sec_key=sec_key, v_near=v_near, K_near=K_near, p_new=p_new, m_mut=m_mut, a=a, r_loc=r_loc, L=L, k_cand=k_cand, z=z, f_new=f_new, e_m=e_m, g=g)
        self.types = []; self.tix = {}; self.cnt = []; self.hist = []; self.sec_hist = {}; self.cur = None
    def _mutate(self, w):
        r = self.r; ts = TOK.findall(w)
        u = r.random()
        if u < 0.6 or len(ts) < 2:
            x = basis.mutate_glyph(w, r)
            if x and x != w: return x
        if u < 0.8 and len(ts) >= 2:
            i = r.randrange(len(ts)); del ts[i]; return ''.join(ts)
        g = TOK.findall(basis.fresh(r))
        if r.random() < 0.5: return ''.join([g[0]] + ts)
        return ''.join(ts + [g[-1]])
    def _fresh(self, plt):
        """Frisches Wort aus dem Lauf-Modell (H4 ueberschreibt: Praefix x Suffix aus fester Tabelle)."""
        r = self.r; return ''.join(basis.fresh(r, plt) if j == 0 else basis.fresh(r) for j in range(r.choice([1, 1, 2])))
    def _src(self):
        """Quelle fuer Wiederverwendung/Abwandlung: eigener Abschnitt (p_sec), juengste L_rec Tokens (p_rec), sonst global."""
        r = self.r; P = self.p; u = r.random()
        sh = self.sec_hist.get(self.cur)
        if sh and u < P['p_sec']: return r.choice(sh)
        if u < P['p_sec'] + P['p_rec']: return r.choice(self.hist[-P['L_rec']:])
        return r.choice(self.hist)
    def _add(self, w):
        if w not in self.tix: self.tix[w] = len(self.types); self.types.append(w); self.cnt.append(0)
        self.cnt[self.tix[w]] += 1
    def word(self, pnew_mult=1.0):
        r = self.r; P = self.p; prev = self.hist[-1] if self.hist else None
        plt = TOK.findall(prev)[-1] if prev else None
        if self.hist and r.random() < P['v_near']:
            # Abwandlungs-Echo: Variante (nie exakte Kopie) eines der letzten K_near Woerter
            src = r.choice(self.hist[-P['K_near']:]); x = self._mutate(src)
            if x and x != src: return x
        if not self.hist or r.random() < min(1.0, P['p_new']*pnew_mult):
            cands = []
            for _ in range(P['k_cand']):
                if self.hist and r.random() < P['m_mut']:
                    src = self._src(); cands.append(self._mutate(src) or basis.fresh(r))
                else:
                    cands.append(self._fresh(plt))
        else:
            if self.hist and r.random() < P['r_loc']:
                win = self.hist[-P['L']:]; cands = [r.choice(win) for _ in range(P['k_cand'])]
            else:
                cands = [self._src() for _ in range(P['k_cand'])]
        ws = [basis.fitw(plt, TOK.findall(c)[0], P.get('beta', 1.0)) if c else 1e-9 for c in cands]   # beta: Staerke der Anschlussregel (H5), Standard 1
        w = r.choices(cands, ws)[0]
        return w
    def page_words(self, pages):
        """Liefert Wortliste in Voynich-Struktur."""
        out = []; P = self.p; r = self.r
        for p in pages:
            self.cur = p.get(P['sec_key'], '?'); self.sec_hist.setdefault(self.cur, [])
            for l, par in zip(p['lines'], p['par']):
                n = len(l)
                for i in range(n):
                    fin = (i == n-1 and n > 1)
                    w = self.word(P['f_new'] if fin else 1.0)
                    if not w: w = basis.fresh(r)
                    self._add(w); self.hist.append(w); self.sec_hist[self.cur].append(w)
                    if i == 0 and par and r.random() < P['g']: w = r.choices(*GAL)[0] + w
                    elif i == 0 and not par and n > 1 and r.random() < P['z']: w = r.choices(*CARR)[0] + w
                    if fin and r.random() < P['e_m']:
                        ts = TOK.findall(w); ts[-1] = 'm'; w = ''.join(ts)
                    out.append(w)
        return out
