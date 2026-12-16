"""T1 (Plan §6): Mischanteil Zusatz je Anfangszeichen, Binnen-Kontrolle, Gesamt-Δπ, p gegen Umbruch-Null (m1_null.json),
Bootstrap über Seiten (1.000, Wort-Likelihoods fest), Urteil mit Kontrollen (m2_kontrollen.json) und Abbruchregeln §9.
Ausgabe ../data/m3_t1.json, Posterior je Zeile ../data/m3_posterior.json (für T3/T2)."""
import json, os, numpy as np
import mcore
OUT = os.environ.get('M_OUT', '../data')
T = mcore.voynich_text(); r = mcore.t1(T, want=True); K = mcore.VCLASSES + ['Rest']; ncls = len(K)
null = json.load(open(os.path.join(OUT, 'm1_null.json'))); nd = np.array(null['dtot'])
p_null = float((1 + (nd >= r['dtot']).sum()) / (len(nd) + 1))
# Bootstrap über Seiten
rng = np.random.default_rng([mcore.SEED, 5]); pages = sorted({d['page'] for d in T}); pix = {p: k for k, p in enumerate(pages)}
iF = np.array([pix[p] for p in r['pgF']]); iB = np.array([pix[p] for p in r['pgB']])
bd, bt = [], []
for _ in range(1000):
    m = np.bincount(rng.integers(0, len(pages), len(pages)), minlength=len(pages)).astype(float)
    wF, wB = m[iF], m[iB]
    pF, _ = mcore.em(r['lzF'], r['lwF'], r['cF'], ncls, wF); pB, _ = mcore.em(r['lzB'], r['lwB'], r['cB'], ncls, wB)
    nF = np.bincount(r['cF'], weights=wF, minlength=ncls); d = pF - pB
    bd.append(d); bt.append(float(np.nansum(nF * d) / nF.sum()))
bd = np.array(bd); bt = np.array(bt)
ci = lambda x: [round(float(np.nanquantile(x, 0.025)), 3), round(float(np.nanquantile(x, 0.975)), 3)]
je = {k: dict(n=int(r['nF'][i]), pi_erst=round(float(r['piF'][i]), 3), pi_binnen=round(float(r['piB'][i]), 3),
              dpi=round(float(r['dpi'][i]), 3), ki95=ci(bd[:, i])) for i, k in enumerate(K)}
# Kontrollen und Urteil
kt = json.load(open(os.path.join(OUT, 'm2_kontrollen.json'))); q995 = float(np.quantile(nd, 0.995))
neg = {x['text']: round(x['dtot'], 4) for x in kt['neg']}
negD = [x['dtot'] for x in kt['neg'] if x['text'].startswith('D_')]
neg_max = max(abs(v) for v in neg.values())
pos1 = {f: dict(mittel=round(float(np.mean(v)), 3), sd=round(float(np.std(v)), 3),
                im_band=float(np.mean(np.abs(np.array(v) - float(f)) <= 0.05)), anschlag=float(np.mean(np.array(v) > q995)))
        for f, v in kt['pos1'].items()}
abbruch = []
if max(neg.values()) > 0.05: abbruch.append('Regel 2: Negativkontrolle Δπ > 0,05')
if abs(pos1['0.2']['mittel'] - 0.2) > 0.05: abbruch.append('Regel 3: Positiv 1 trifft f=0,20 nicht')
if abbruch: urteil = 'abgebrochen: ' + '; '.join(abbruch)
elif r['dtot'] >= 0.10 and p_null < 0.005: urteil = 'Lager Z bestätigt'
elif r['dtot'] < 0.05 and pos1['0.1']['anschlag'] >= 0.9: urteil = 'Lager W'
else: urteil = 'nicht entscheidbar'
out = dict(n_hauptmenge=len(r['M']), n_binnen=len(r['B']), dtot=round(r['dtot'], 4), dtot_ki95=ci(bt), piF_tot=round(r['piF_tot'], 4),
           p_umbruch=p_null, null=dict(mittel=round(null['mittel'], 4), sd=round(null['sd'], 4), q995=round(q995, 4), max=round(null['max'], 4)),
           je_zeichen=je, negativ=neg, negativ_D_mittel=round(float(np.mean(negD)), 4), negativ_max_betrag=round(neg_max, 4),
           positiv1=pos1, negativ_ok=bool(max(neg.values()) <= 0.03), urteil=urteil)
json.dump(out, open(os.path.join(OUT, 'm3_t1.json'), 'w'), indent=1, ensure_ascii=False)
json.dump(dict(z=[None if np.isnan(v) else round(float(v), 5) for v in r['z']], piF=r['piF'].tolist(), klassen=K),
          open(os.path.join(OUT, 'm3_posterior.json'), 'w'))
print(json.dumps(out, indent=1, ensure_ascii=False))
