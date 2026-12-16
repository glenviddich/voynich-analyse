"""Plan 3, Stufe 2 (nachträglich, gekennzeichnet): Stufe 1 zeigte γ ≥ 0,5 kollabiert auf wenige Superwörter (Median-Rang 1–10, Dichte/loc kaputt),
γ = 0 bleibt bei Abstand ≥ 10,7. Feineres Gitter γ ∈ {0,1; 0,2; 0,3; 0,4}, c ∈ {0; 1; 2}, 160 Konfigurationen."""
import json,random,time
from multiprocessing import Pool
from u1_kalibrierung_e import evalp
def sample(r):
    return dict(gamma=r.choice([0.1,0.2,0.3,0.4]),c=r.choice([0,1,2]),q_hi=r.choice([0.6,0.7,0.8,0.9]),q_lo=r.choice([0.4,0.6,0.8]),
                s=r.choice([0.0,0.05,0.1]),mut=r.choice([0.8,0.9,1.0]),K=r.choice([10,20,40]),e=r.choice([0.0,0.5,0.9]),m2=r.choice([0.0,0.3]),lam=r.choice([0.0,0.05,0.1]))
if __name__=='__main__':
    r=random.Random(4711); pars=[sample(r) for _ in range(160)]; res=[]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p:
        for x in p.imap_unordered(evalp,[(pp,5000+i) for i,pp in enumerate(pars)]): res.append(x)
    seq=lambda x:x['loss']-x['dist']
    ok=sorted([x for x in res if x['dist']<=9],key=seq); print('Abstand<=9:',len(ok),'von',len(res),round(time.time()-t),flush=True)
    for x in ok[:6]: print(' ',round(seq(x),1),round(x['dist'],1),[round(v,3) for v in x['kopie']],x['par'],{k:round(v[0],4) for k,v in x['ch'].items()},flush=True)
    top=[x['par'] for x in ok[:5]]; summ=[]
    if top:
        with Pool(4,maxtasksperchild=10) as p: rep=p.map(evalp,[(pp,6000+j) for pp in top for j in range(3)])
        for i,pp in enumerate(top):
            rr=rep[3*i:3*i+3]
            summ.append(dict(par=pp,seq=sum(seq(x) for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,dmax=max(x['dist'] for x in rr),kopie=[sum(x['kopie'][j] for x in rr)/3 for j in (0,1)],
                             ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in rr[0]['ch']},st={k:sum(x['st'][k] for x in rr)/3 for k in rr[0]['st']}))
        summ.sort(key=lambda x:x['seq'])
        print('3 Saaten:')
        for s_ in summ: print(round(s_['seq'],1),round(s_['dist'],1),round(s_['dmax'],1),[round(v,3) for v in s_['kopie']],s_['par'],{k:[round(v,4) for v in vv] for k,vv in s_['ch'].items()})
    json.dump(dict(suche=res,top=summ),open('u2_kalibrierung_e_stufe2.json','w'),indent=0)
