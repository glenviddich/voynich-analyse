"""Plan 2, Kalibrierung Stufe 2 (nachträglich ergänzt, im Bericht gekennzeichnet): 120 Konfigurationen im Bereich der Stufe-1-Kandidaten
mit Abstand <= 9; Ziel = kleinster Folge-Verlust unter der Nebenbedingung Abstand <= 9. Je Konfiguration 1 Text, beste 5 mit 3 Saaten."""
import json,random,time
from multiprocessing import Pool
from t1_kalibrierung import evalp
def sample(r):
    return dict(q_hi=r.choice([0.5,0.6,0.7,0.8,0.9]),q_lo=r.choice([0.0,0.2,0.4,0.6,0.8]),s=r.choice([0.0,0.02,0.05,0.1,0.2]),
                mut=r.choice([0.9,1.0]),K=r.choice([10,20,40]),e=r.choice([0.5,0.7,0.9]),m2=r.choice([0.0,0.2,0.4,0.6]),lam=r.choice([0.0,0.05,0.1,0.3]))
if __name__=='__main__':
    r=random.Random(77); pars=[sample(r) for _ in range(120)]; res=[]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p:
        for x in p.imap_unordered(evalp,[(pp,1500+i) for i,pp in enumerate(pars)]): res.append(x)
    seq=lambda x:x['loss']-x['dist']
    ok=sorted([x for x in res if x['dist']<=9],key=seq); print('mit Abstand<=9:',len(ok),'von',len(res),round(time.time()-t),flush=True)
    top=[x['par'] for x in ok[:5]]
    with Pool(4,maxtasksperchild=10) as p: rep=p.map(evalp,[(pp,2900+j) for pp in top for j in range(3)])
    summ=[]
    for i,pp in enumerate(top):
        rr=rep[3*i:3*i+3]
        summ.append(dict(par=pp,seq=sum(seq(x) for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,dmax=max(x['dist'] for x in rr),ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in rr[0]['ch']}))
    summ.sort(key=lambda x:x['seq'])
    for s_ in summ: print(round(s_['seq'],1),round(s_['dist'],1),round(s_['dmax'],1),s_['par'],{k:[round(v,4) for v in vv] for k,vv in s_['ch'].items()})
    json.dump(dict(suche=res,top=summ),open('t3_kalibrierung_stufe2.json','w'),indent=0)
