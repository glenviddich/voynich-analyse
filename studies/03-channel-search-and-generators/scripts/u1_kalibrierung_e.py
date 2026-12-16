"""Plan 3: Zufallssuche Modell E. Verlust = Plan-2-Verlust + Kopieranteil (Ziel 31 %) + log Median-Rang der Kopien (Ziel 39)."""
import json,random,time,math
import numpy as np
from collections import Counter
from multiprocessing import Pool
from basis import *; from kanaele import edit1
import t1_kalibrierung as T1
from altstats import allstats
V,nW=T1.V,T1.nW
def kopie(pages):
    allw=[w for p in pages for l in p['lines'] for w in l]; c=Counter(allw); rk={w:i for i,(w,_) in enumerate(c.most_common())}; src=[]
    for p in pages:
        ws=[w for l in p['lines'] for w in l]; ts=[toks(w) for w in ws]
        for i in range(len(ws)):
            for d in range(1,11):
                if i-d<0: break
                if edit1(ts[i-d],ts[i]) is not None: src.append(rk[ws[i]]); break
    return len(src)/len(allw),float(np.median(src)) if src else 1e4
VK=kopie(V)
def evalp(a):
    par,seed=a; g=GenE(seed,**par); ws=[g.step() for _ in range(nW)]; P=fill(ws,V)
    st=allstats(ws,rnd=random.Random(seed)); ch=T1.chstats(P); l,d=T1.loss(st,ch); k=kopie(P)
    l2=l+abs(k[0]-VK[0])/0.03+abs(math.log(k[1]+1)-math.log(VK[1]+1))/0.3
    return dict(par=par,seed=seed,loss=l2,dist=d,ch=ch,st=st,kopie=k)
def sample(r):
    return dict(gamma=r.choice([0.0,0.5,1.0,1.5,2.0]),c=r.choice([0,2,5,10]),q_hi=r.choice([0.5,0.6,0.7,0.8,0.9]),q_lo=r.choice([0.2,0.4,0.6,0.8]),
                s=r.choice([0.0,0.05,0.1]),mut=r.choice([0.8,0.9,1.0]),K=r.choice([10,20,40]),e=r.choice([0.0,0.5,0.9]),m2=r.choice([0.0,0.3]),lam=r.choice([0.0,0.05,0.1]))
if __name__=='__main__':
    print('Voynich Kopie',VK,flush=True)
    r=random.Random(31337); pars=[sample(r) for _ in range(200)]; res=[]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p:
        for x in p.imap_unordered(evalp,[(pp,3000+i) for i,pp in enumerate(pars)]):
            res.append(x)
            if len(res)%25==0: print(len(res),round(time.time()-t),flush=True)
    res.sort(key=lambda x:x['loss']); top=[x['par'] for x in res[:6]]
    with Pool(4,maxtasksperchild=10) as p: rep=p.map(evalp,[(pp,4000+j) for pp in top for j in range(3)])
    summ=[]
    for i,pp in enumerate(top):
        rr=rep[3*i:3*i+3]
        summ.append(dict(par=pp,loss=sum(x['loss'] for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,dmax=max(x['dist'] for x in rr),
                         kopie=[sum(x['kopie'][j] for x in rr)/3 for j in (0,1)],ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in rr[0]['ch']},
                         st={k:sum(x['st'][k] for x in rr)/3 for k in rr[0]['st']}))
    summ.sort(key=lambda x:x['loss'])
    for s_ in summ: print(round(s_['loss'],1),round(s_['dist'],1),round(s_['dmax'],1),[round(v,3) for v in s_['kopie']],s_['par'],{k:[round(v,4) for v in vv] for k,vv in s_['ch'].items()},flush=True)
    ok=sorted([x for x in res if x['dist']<=9],key=lambda x:x['loss']-x['dist'])
    print('Einzelläufe mit Abstand<=9:',len(ok))
    for x in ok[:5]: print(' ',round(x['loss']-x['dist'],1),round(x['dist'],1),[round(v,3) for v in x['kopie']],x['par'],{k:round(v[0],4) for k,v in x['ch'].items()})
    json.dump(dict(voynich_kopie=VK,suche=res,top=summ),open('u1_kalibrierung_e.json','w'),indent=0)
