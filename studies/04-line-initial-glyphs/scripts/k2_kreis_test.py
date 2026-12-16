"""Plan 3, Bestätigung: K1 (H1 Endpaare), K2 (H2 Kopfpaare) mit 10.000 Permutationen; Urteil mit Kontrollen aus k1_kreis.json.
Erkundung: Kanten je Hand (H1+H2). Ergänzt ../data/k1_kreis.json"""
import json, os, numpy as np
from k1_kreis import *   # rechnet nicht neu: Kontrollen werden nur gelesen
path = os.path.join(OUT, 'k1_kreis.json'); out = json.load(open(path))
for key, name, P in (('K1', 'H1_Endpaare', H1), ('K2', 'H2_Kopfpaare', H2)):
    a, b, s = prep(P); v = verdict(a, b, s, 10000, np.random.default_rng([SEED, 32, len(P)])); c = out[name]
    if c['fehlalarm'] > 0.02: u = 'abgebrochen (Fehlalarm > 2 %)'
    elif v['n_AQY'] < 150: u = 'nicht entscheidbar (< 150 A/Q/Y-Paare)'
    elif v['bestaetigt']: u = 'bestätigt'
    elif c['trennschaerfe'] < 0.8: u = 'nicht entscheidbar (Trennschärfe < 80 %)'
    else: u = 'nein'
    v['urteil'] = u; out[key] = v; print(key, v, flush=True)
# Erkundung: je Hand, H1+H2
ex = {}
for h in ('1', '2', '3', '4', '5'):
    P = [p for p in H1 + H2 if T[p[1]]['H'] == h]
    if len(P) < 40: continue
    a = np.array([G(T[x]['w'][0][0]) for x, _ in P]); b = np.array([G(T[y]['w'][0][0]) for _, y in P]); N, e1, e2, e3 = edges(a, b)
    ex['Hand' + h] = dict(n=len(P), AQ=e1, QY=e2, YA=e3)
out['Erkundung_Haende'] = ex; print(ex)
out['Gesamturteil'] = 'Kreis repliziert' if out['K1']['urteil'] == 'bestätigt' else 'Kreis nicht repliziert (' + out['K1']['urteil'] + ')'
json.dump(out, open(path, 'w'), indent=1, ensure_ascii=False); print(out['Gesamturteil'])
