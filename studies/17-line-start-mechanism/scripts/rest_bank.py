"""Sind die Reste (dchedy -> chedy) am Zeilenanfang dieselben Woerter wie gewoehnliche ch/sh-Woerter? (Erkundung)
Kennzahl: JSD der zwei auf ch/sh folgenden Glyphen bzw. Anteil im Zeileninneren belegter Woerter; Vergleich: gleich viele zufaellige Innenwoerter gegen die uebrigen."""
import numpy as np,zz,zmod
from bank import art,tok,L
rng=np.random.default_rng(2)
for h in '123':
    I=[w for d in L if d['H']==h and not d['gap'] for w in d['ws'][2:-1] if art(w)[0]=='nackt']; R=[w[len(tok(w)[0]):] for d in L if d['H']==h and d['pos']>0 and not d['unclear0'] for w in d['ws'][:1] if art(w)[0]=='davor']
    f=lambda W:[tok(w)[:3] and '.'.join(tok(w)[:3]) for w in W]; n=len(R); x=zmod.jsd(f(R),f(I)); v=np.mean([w in set(I) for w in R]); N=[];V=[]
    for _ in range(1000):
        p=rng.permutation(len(I)); a=[I[i] for i in p[:n]]; b=[I[i] for i in p[n:]]; N.append(zmod.jsd(f(a),f(b))); V.append(np.mean([w in set(b) for w in a])) if _<200 else 0
    print('Hand',h,'Reste',n,'JSD %.3f Zufall %.3f..%.3f p %.3f'%(x,*np.percentile(N,(.5,99.5)),np.mean(np.array(N)>=x)),'| innen belegt %.2f, Zufall %.2f..%.2f'%(v,*np.percentile(V,(.5,99.5))))
