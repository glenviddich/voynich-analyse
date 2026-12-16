"""Erkundung: S2-Rechnung für das weite Maß (Familie, Editabstand <=1), ohne Positivkontrolle, 5000 Permutationen."""
import os,json; os.environ.setdefault('NPERM','5000')
import numpy as np, s2s3 as m, cc
rng=np.random.default_rng(cc.SEED+7); E,_=m.Evec('weit'); o,p,pj=m.s2(E,rng,5000)
r=dict(z={f:round(float(v),3) for f,v in zip(m.feats,o)},p_gesamt=round(float(p),4),p_einzeln={f:round(float(v),4) for f,v in zip(m.feats,pj)})
print(r); json.dump(r,open('../../10-chol-doubling-and-root-feature/data/e_weit_s2.json','w'),indent=1)
