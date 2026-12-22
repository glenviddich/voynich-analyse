"""Nachpruefung F, zwei d-Formen (v101 8/7): welche Woerter, je Hand, 10000 Laeufe."""
import numpy as np, f_feinformen as f, zz
from collections import defaultdict,Counter
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): t,ev=f.main()
H={d['page']:d['H'] for d in zz.lines()}; Q={d['page']:d['Q'] for d in zz.lines()}
E=[e for e in ev['d'] if e[4] in '87' and e[0] in H]
print('Anteil 7 je Hand',{h:(round(np.mean([e[4]=='7' for e in E if H[e[0]]==h]),3),sum(H[e[0]]==h for e in E)) for h in '12345'})
print('je Lage',{q:round(np.mean([e[4]=='7' for e in E if Q[e[0]]==q]),2) for q in sorted(set(Q.values())) if any(Q[e[0]]==q for e in E)})
rng=np.random.default_rng(0)
s=np.unique(['~'.join(e[:3]) for e in E],return_inverse=True)[1]; v=np.array([e[4]=='7' for e in E]).astype(float)
exp=(np.bincount(s,v)/np.bincount(s))[s]; w=defaultdict(list)
for i,e in enumerate(E): w[e[3]].append(i)
r=[]
for k,ix in w.items():
    if len(ix)>=15:
        o=v[ix].sum(); m=exp[ix].sum(); va=(exp[ix]*(1-exp[ix])).sum()+1e-9; r.append(((o-m)/va**.5,k,len(ix),int(o),round(m,1)))
r.sort(); print('Woerter',len(r)); print(r[:8]); print(r[-8:])
for n,sel in [('H1',lambda e:H[e[0]]=='1'),('H2',lambda e:H[e[0]]=='2'),('H3',lambda e:H[e[0]]=='3'),('Rest',lambda e:H[e[0]] in '45')]:
    X=[e for e in E if sel(e)]
    if sum(e[4]=='7' for e in X)>60:
        o=f.test((('d','8','7',0,0),X)); print(n,len(X),o['F1'],o['F2'])
