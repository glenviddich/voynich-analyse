"""Modell H (beste Parameter aus h2_suche_stufe2) gegen Ous 8 Kennzahlen, Bezug ZL sauber wie b2_unsere.py. Env: OUH_GEN (h4 fuer H4), KS_ALT, KS_ZL, OU_ZL, OU_RUNS, OUH_OUT."""
import os, sys, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OU = os.environ.get('OU_SKRIPTE', '../../11-ou-statistical-turing-test/scripts'); sys.path.insert(0, OU); sys.path.insert(0, os.environ.get('KS_SKRIPTE', '../../03-channel-search-and-generators/scripts'))
import korpus_it, ou_metriken as om, basis, genh, genh4
GEN = genh4.GenH4 if os.environ.get('OUH_GEN') == 'h4' else genh.GenH   # OUH_GEN=h4: Modell H4 (feste Affix-Tabelle)
from multiprocessing import Pool
HPAR = json.loads(os.environ['OUH_PAR']) if os.environ.get('OUH_PAR') else dict(L=500, e_m=0.1, f_new=2.0, g=0.6, k_cand=2, m_mut=0.1, p_new=0.5, r_loc=0.05, v_near=0.2, z=0.3)
w0, recs = korpus_it.load(os.environ['OU_ZL'], modus='sauber', loci='P'); N = len(w0)
P = basis.voynich(); R = int(os.environ.get('OU_RUNS', '10'))
_B = None
def _init():
    global _B; _B = om.Basis(w0, recs)
def job(ri):
    w = []; s = 0
    while len(w) < N:
        w += [x for x in GEN(80001+ri*7+s, **HPAR).page_words(P) if len(x) >= 2]; s += 1
    return ri, om.run_metrics(w[:N], _B)
if __name__ == '__main__':
    B = om.Basis(w0, recs); res = [None]*R
    with Pool(4, initializer=_init) as p:
        for ri, ms in p.imap_unordered(job, range(R)): res[ri] = ms
    out = dict(om.bewerten(res, B), laeufe=res, par=HPAR)
    json.dump(out, open(os.environ.get('OUH_OUT', 'ou_h.json'), 'w'), indent=1, default=float)
    print('H', out['n_pass'], '/8 D=%.2f' % out['D'], ''.join('P' if out['pass_'][k] else '.' for k in sorted(out['pass_'])), out.get('pruef'))
