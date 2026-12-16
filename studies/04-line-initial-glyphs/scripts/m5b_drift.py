"""Erkundung zu T4 (nachträglich, nicht vorregistriert): Erklärt eine Häufigkeitsdrift entlang des Absatzes die Richtung?
Null D: Erstzeichen innerhalb (Currier-Sprache, Abschnitt $I, Zeilennummer im Absatz 1..8+) über Absätze permutiert
-> erhält Drift, zerstört Vermeidung und Folge. Zweite Null D2: zusätzlich je Seite (Seite, Zeilennummer).
Ausgabe ../data/m5b_drift.json"""
import json, os, collections, numpy as np
import mcore, mtests
OUT = os.environ.get('M_OUT', '../data'); rng = np.random.default_rng([mcore.SEED, 10])
T = mcore.voynich_text(); P = mcore.mitte_pairs(T)
I = {}
for d in mcore.voynich_text(): pass
import zz
meta = {d['page']: d['I'] for d in zz.lines()}
ft = [d['w'][0][0] if d['w'] else None for d in T]
gs = sorted({ft[i] for p in P for i in p}); ix = {g: k for k, g in enumerate(gs)}; G = len(gs); iu = np.triu_indices(G, 1)
pa = np.array([a for a, _ in P]); pb = np.array([b for _, b in P])
def S(lab):
    a = lab[pa]; b = lab[pb]; N = np.bincount(a * G + b, minlength=G * G).reshape(G, G); x, y = N[iu], N.T[iu]; m = (x + y) > 0
    return float(((x - y)[m] ** 2 / (x + y)[m]).sum())
lab0 = np.array([ix.get(f, 0) for f in ft]); s0 = S(lab0)
pool = sorted({i for p in P for i in p})
out = dict(S_beobachtet=s0)
for name, key in [('Sprache+Abschnitt+Zeilennr', lambda i: (T[i]['L'], meta.get(T[i]['page']), min(T[i]['pos'], 8))),
                  ('Seite+Zeilennr', lambda i: (T[i]['page'], min(T[i]['pos'], 8)))]:
    st = collections.defaultdict(list)
    for i in pool: st[key(i)].append(i)
    st = [np.array(v) for v in st.values() if len(v) > 1]; sn = []
    for _ in range(2000):
        l = lab0.copy()
        for v in st: l[v] = lab0[rng.permutation(v)]
        sn.append(S(l))
    sn = np.array(sn); out[name] = dict(S_null_mittel=round(float(sn.mean()), 1), q995=round(float(np.quantile(sn, 0.995)), 1),
                                      p=float((1 + (sn >= s0).sum()) / 2001))
# Anteil q und y/d/o nach Zeilennummer
c = collections.defaultdict(collections.Counter)
for i in pool: c[min(T[i]['pos'], 8)][ft[i]] += 1
out['Anteile_nach_Zeilennr'] = {str(k): dict(n=sum(v.values()), **{g: round(v[g] / sum(v.values()), 3) for g in ('q', 'd', 'o', 'y', 'ch', 'sh', 't')}) for k, v in sorted(c.items())}
json.dump(out, open(os.path.join(OUT, 'm5b_drift.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(out, indent=1, ensure_ascii=False))
