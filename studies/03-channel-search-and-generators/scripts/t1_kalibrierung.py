"""Plan 2, Abschnitt 2: Zufallssuche D2-Parameter gegen 9 Kennzahlen + S1/S2 von A1, A2, A9 + S1 von B1 (Kalibrierziele)."""
import json,random,re,sys,time
from multiprocessing import Pool
from basis import *; from kanaele import extract; from messung import measure
from altstats import allstats,dist
from parse import load
V=voynich(); nW=sum(len(l) for p in V for l in p['lines'])
P,E=load(ZL); VW=[w for e in E if e['loc'].startswith('P') for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
random.seed(131); VST=allstats(VW)
CAL=['A1','A2','A9']
def chstats(pages):
    ch=extract(pages,wordch=CAL); out={}
    for k in CAL: r=measure(ch[k],nsh=10,seed=1,full=False); out[k]=(r['S1'],r['S2'])
    r=measure(ch['B1'],nsh=10,seed=1,full=False); out['B1']=(r['S1'],r['S2'])
    return out
VCH=chstats(V)
def loss(st,ch):
    d=sum(dist(st,VST).values()); l=d
    for k in CAL: l+=abs(ch[k][0]-VCH[k][0])/0.02+abs(ch[k][1]-VCH[k][1])/0.01
    l+=abs(ch['B1'][0]-VCH['B1'][0])/0.003
    return l,d
def evalp(a):
    par,seed=a; g=GenD2(seed,**par); ws=[g.step() for _ in range(nW)]
    st=allstats(ws,rnd=random.Random(seed)); ch=chstats(fill(ws,V)); l,d=loss(st,ch)
    return dict(par=par,seed=seed,loss=l,dist=d,ch=ch,st=st)
def sample(r):
    return dict(q_hi=r.choice([0.6,0.7,0.8,0.9,0.95]),q_lo=r.choice([0.0,0.2,0.4,0.6,0.8]),s=r.choice([0.0,0.02,0.05,0.1,0.2]),
                mut=r.choice([0.8,0.9,1.0]),K=r.choice([5,10,20,40]),e=r.choice([0.0,0.5,0.9]),m2=r.choice([0.0,0.3,0.6]),lam=r.choice([0.0,0.1,0.3,1.0]))
if __name__=='__main__':
    print('Voynich Kalibrierziele',VCH,flush=True)
    r=random.Random(2024); pars=[dict(q_hi=0.8,q_lo=0.8,s=0.0,mut=0.8,K=10,e=0.0,m2=0.0,lam=0.0)]+[sample(r) for _ in range(159)]
    res=[]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p:
        for x in p.imap_unordered(evalp,[(pp,500+i) for i,pp in enumerate(pars)]):
            res.append(x)
            if len(res)%20==0: print(len(res),round(time.time()-t),'bester',round(min(y['loss'] for y in res),1),flush=True)
    res.sort(key=lambda x:x['loss'])
    top=[x['par'] for x in res[:6]]
    with Pool(4,maxtasksperchild=10) as p:
        rep=p.map(evalp,[(pp,900+j) for pp in top for j in range(3)])
    summ=[]
    for i,pp in enumerate(top):
        rr=rep[3*i:3*i+3]
        summ.append(dict(par=pp,loss=sum(x['loss'] for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in VCH}))
    summ.sort(key=lambda x:x['loss'])
    for s_ in summ: print(round(s_['loss'],1),round(s_['dist'],1),s_['par'],{k:[round(v,4) for v in vv] for k,vv in s_['ch'].items()})
    json.dump(dict(voynich=VCH,suche=[{k:v for k,v in x.items()} for x in res],top=summ),open('t1_kalibrierung.json','w'),indent=0)
