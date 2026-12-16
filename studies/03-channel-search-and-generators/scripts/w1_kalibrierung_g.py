"""Plan 5: Zufallssuche Mischmodell G; Annahme: Mittel 3 Saaten Abstand <= 9, Folge-Verlust <= 15, |Δ h2/h1| <= 0,05."""
import json,random,time,math
from multiprocessing import Pool
from basis import *
import t1_kalibrierung as T1
import u1_kalibrierung_e as U1
from altstats import allstats
V,nW=T1.V,T1.nW
def evalp(a):
    par,seed=a; g=GenG(seed,**par); ws=[g.step() for _ in range(nW)]; P=fill(ws,V)
    st=allstats(ws,rnd=random.Random(seed)); ch=T1.chstats(P); l,d=T1.loss(st,ch); k=U1.kopie(P)
    l2=l+abs(k[0]-U1.VK[0])/0.03+abs(math.log(k[1]+1)-math.log(U1.VK[1]+1))/0.3
    return dict(par=par,seed=seed,loss=l2,dist=d,ch=ch,st=st,kopie=k)
def sample(r):
    return dict(pF=r.choice([0.2,0.35,0.5,0.65]),q=r.choice([0.3,0.5,0.7,0.85]),mutD=r.choice([0.8,0.9,1.0]),K=r.choice([10,20]),e=r.choice([0.0,0.5,0.9]),
                Np=r.choice([1000,3000]),a=r.choice([0.8,1.0]),m=r.choice([10,20,40]),n=r.choice([10,25,60]),r_new=r.choice([0.3,0.6,1.0]),
                mutF=r.choice([0.3,0.6]),betaF=r.choice([0.0,1.0]))
VR=0.5560   # Voynich h2/h1 (altstats, wie k3.out)
if __name__=='__main__':
    r=random.Random(424242); pars=[sample(r) for _ in range(240)]; res=[]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p:
        for x in p.imap_unordered(evalp,[(pp,9000+i) for i,pp in enumerate(pars)]):
            res.append(x)
            if len(res)%50==0: print(len(res),round(time.time()-t),flush=True)
    seq=lambda x:x['loss']-x['dist']
    ok=sorted([x for x in res if x['dist']<=9],key=seq); print('Abstand<=9:',len(ok),'von',len(res),flush=True)
    for x in ok[:6]: print(' ',round(seq(x),1),round(x['dist'],1),[round(v,3) for v in x['kopie']],x['par'],{k:round(v[0],4) for k,v in x['ch'].items()},flush=True)
    top=[x['par'] for x in ok[:5]]; summ=[]
    if top:
        with Pool(4,maxtasksperchild=10) as p: rep=p.map(evalp,[(pp,9500+j) for pp in top for j in range(3)])
        for i,pp in enumerate(top):
            rr=rep[3*i:3*i+3]
            summ.append(dict(par=pp,seq=sum(seq(x) for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,dmax=max(x['dist'] for x in rr),kopie=[sum(x['kopie'][j] for x in rr)/3 for j in (0,1)],
                             ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in rr[0]['ch']},st={k:sum(x['st'][k] for x in rr)/3 for k in rr[0]['st']}))
        summ.sort(key=lambda x:x['seq'])
        print('3 Saaten:')
        for s_ in summ: print(round(s_['seq'],1),round(s_['dist'],1),round(s_['dmax'],1),[round(v,3) for v in s_['kopie']],s_['par'],{k:[round(v,4) for v in vv] for k,vv in s_['ch'].items()})
    acc=[s_ for s_ in summ if s_['dist']<=9 and s_['seq']<=15 and abs(s_['st']['r']-T1.VST['r'])<=0.05]
    print('ANGENOMMEN' if acc else 'ABBRUCH', acc[0]['par'] if acc else '')
    P_=sorted(res,key=lambda x:x['dist']); best=1e9; fr=[]
    for x in P_:
        if seq(x)<best: best=seq(x); fr.append(dict(dist=x['dist'],seq=seq(x),par=x['par'],kopie=x['kopie'],st=x['st']))
    print('Pareto',[(round(f['dist'],1),round(f['seq'],1)) for f in fr])
    json.dump(dict(suche=res,top=summ,angenommen=acc,pareto=fr),open('w1_kalibrierung_g.json','w'),indent=0)
