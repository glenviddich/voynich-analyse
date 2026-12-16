"""Plan 7: alle Kanäle auf den Voynich-Seiten des Teiltexts (KS_SUBL), M1 mit 100 Mischungen wie s3; ohne N2-Teil und C10."""
import json
import numpy as np
from basis import *; from kanaele import *; from messung import *
V=voynich_sub(); ch=extract(V); res={}
for k,v in ch.items():
    r=measure(v,nsh=100,seed=1,full=True)
    res[k]={kk:(list(map(float,vv)) if isinstance(vv,np.ndarray) else (float(vv) if isinstance(vv,(float,np.floating)) else vv)) for kk,vv in r.items() if kk not in ('vow','base')}
json.dump(dict(res=res),open('k7_voynich.json','w')); print('fertig',len(res))
