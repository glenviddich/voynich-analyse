"""Schritt 2: alle Kanäle auf Voynich. M1 (100 Mischungen), M2, M3. N2 (1000 seiteninterne Permutationen) für C1–C4, C8.
C10 Tierkreis-Labels (Ringreihenfolge, A1/A2/A5) nur M1 gegen N0 (1000 Mischungen)."""
import json,re
import numpy as np
from basis import *; from kanaele import *; from messung import *
V=voynich(); ch=extract(V)
res={}
for k,v in ch.items():
    r=measure(v,nsh=100,seed=1,full=True)
    res[k]={kk:(list(map(float,vv)) if isinstance(vv,np.ndarray) else (float(vv) if isinstance(vv,(float,np.floating)) else vv)) for kk,vv in r.items() if kk not in ('vow','base')}
# N2
rng=np.random.default_rng(7); n2={}
for k in N2CH:
    codes,n,_=encode(ch[k]); x,pid=__import__('messung')._flat(codes)
    base=m1(codes,n,100,1)['base']
    s1=[];s2=[]
    for _ in range(1000):
        xs=shuffle_within(x,pid,rng); cs=np.split(xs,np.cumsum([len(c) for c in codes])[:-1])
        I=lagmi(xs,pid,n)-base; s1.append(I[1:6].sum()); s2.append(m2(cs,n)['S2'])
    s1=np.array(s1);s2=np.array(s2)
    n2[k]=dict(S1=res[k]['S1'],S2=res[k]['S2'],p1=float((1+(s1>=res[k]['S1']).sum())/1001),p2=float((1+(s2>=res[k]['S2']).sum())/1001),
               q95_S1=float(np.quantile(s1,0.95)),q95_S2=float(np.quantile(s2,0.95)))
    print('N2',k,n2[k],flush=True)
json.dump(dict(res=res,n2=n2),open('s3_voynich.json','w'))
# C10 Tierkreis
L=json.load(open(os.path.join(ALT,'labels.json')))
def ck(c):
    if not c: return -1
    h,m=c.split(':'); return int(h)*60+int(m)
bysign={}
for e in L:
    w=[x for x in e['label'].split('.') if re.fullmatch(r'[a-z]+',x)]
    if not w: continue
    bysign.setdefault(e['sign'],[]).append((e['ring'] or 0,ck(e['clock']),w[0]))
c10={}
for f in ('A1','A2','A5'):
    seqs=[[wordfeat(w)[2][f] for _,_,w in sorted(v)] for v in bysign.values()]
    codes,n,_=encode(seqs); x,pid=__import__('messung')._flat(codes); r=m1(codes,n,100,1)
    sims=[]
    for _ in range(1000):
        xs=shuffle_within(x,pid,rng); I=lagmi(xs,pid,n)-r['base']; sims.append(I[1:6].sum())
    c10['C10_'+f]=dict(S1=r['S1'],I1=r['I1'],n=n,len=len(x),p=float((1+(np.array(sims)>=r['S1']).sum())/1001))
    print('C10',f,c10['C10_'+f],flush=True)
json.dump(dict(res=res,n2=n2,c10=c10),open('s3_voynich.json','w'))
print('fertig',len(res))
