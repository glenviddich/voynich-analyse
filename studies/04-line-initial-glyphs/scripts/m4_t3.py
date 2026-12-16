"""T3 (Plan §6): Hängt die senkrechte Vermeidung am Zusatz? Markierung = Posterior aus T1 > 0,5.
Entfällt, wenn T1 Lager W ergibt. Ausgabe ../data/m4_t3.json"""
import json, os, numpy as np
import mcore, mtests
OUT = os.environ.get('M_OUT', '../data')
t1 = json.load(open(os.path.join(OUT, 'm3_t1.json')))
if t1['urteil'].startswith('Lager W'): print('T3 entfällt (T1 = Lager W)'); raise SystemExit
if 'Regel 2' in t1['urteil']: print('T3 abgebrochen (Abbruchregel 2)'); raise SystemExit
T = mcore.voynich_text(); z = np.array([np.nan if v is None else v for v in json.load(open(os.path.join(OUT, 'm3_posterior.json')))['z']])
P = mcore.mitte_pairs(T); res = mtests.t3(T, z, P, nperm=2000, rng=np.random.default_rng([mcore.SEED, 6]))
k = json.load(open(os.path.join(OUT, 'm2_kontrollen.json')))['pos2']
res['positiv2_trefferquote'] = float(np.mean([x['hit'] for x in k]))
res['positiv2_D_median'] = float(np.median([x['D'] for x in k])); res['positiv2_p_median'] = float(np.median([x['p'] for x in k]))
res['urteil'] = ('bestätigt: Vermeidung sitzt bei markierten Paaren' if res['bestaetigt'] else
                 ('nein' if res['positiv2_trefferquote'] >= 0.9 else 'nicht entscheidbar (Positiv 2 < 90 %)'))
json.dump(res, open(os.path.join(OUT, 'm4_t3.json'), 'w'), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False))
