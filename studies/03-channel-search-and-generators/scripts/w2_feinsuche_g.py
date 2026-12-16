"""Plan 6: Feinsuche G um den guten Einzellauf; 100 Punkte x 3 Saaten; Annahme wie Plan 5 + Bestätigung mit 3 neuen Saaten."""
import json,random,time
from multiprocessing import Pool
import w1_kalibrierung_g as W1
import t1_kalibrierung as T1
Z=dict(pF=0.2,q=0.85,mutD=1.0,K=20,e=0.0,Np=1000,a=0.8,m=40,n=25,r_new=0.3,mutF=0.3,betaF=1.0)
def sample(r):
    return dict(pF=r.choice([0.15,0.2,0.25,0.3,0.35]),q=r.choice([0.8,0.85,0.9]),mutD=r.choice([0.9,1.0]),K=r.choice([15,20,30]),e=r.choice([0.0,0.5]),
                Np=r.choice([1000,3000]),a=r.choice([0.7,0.8,0.9]),m=r.choice([30,40,60]),n=r.choice([15,25,40]),r_new=r.choice([0.2,0.3,0.45]),mutF=0.3,betaF=1.0)
seq=lambda x:x['loss']-x['dist']
def summ(pp,rr):
    return dict(par=pp,seq=sum(seq(x) for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,dmax=max(x['dist'] for x in rr),
                kopie=[sum(x['kopie'][j] for x in rr)/3 for j in (0,1)],ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in rr[0]['ch']},
                st={k:sum(x['st'][k] for x in rr)/3 for k in rr[0]['st']})
ok=lambda s:s['dist']<=9 and s['seq']<=15 and abs(s['st']['r']-T1.VST['r'])<=0.05
if __name__=='__main__':
    r=random.Random(616161); pars=[Z]+[sample(r) for _ in range(99)]; t=time.time()
    jobs=[(pp,20000+3*i+j) for i,pp in enumerate(pars) for j in range(3)]
    with Pool(4,maxtasksperchild=10) as p:
        res=[]
        for x in p.imap(W1.evalp,jobs):
            res.append(x)
            if len(res)%60==0: print(len(res),round(time.time()-t),flush=True)
    S=[summ(pars[i],res[3*i:3*i+3]) for i in range(len(pars))]
    S.sort(key=lambda s:s['seq'])
    print('Top nach Folge-Verlust (Abstand<=9.5):')
    for s in [s for s in S if s['dist']<=9.5][:10]: print(round(s['seq'],1),round(s['dist'],1),round(s['st']['r'],3),[round(v,3) for v in s['kopie']],s['par'],flush=True)
    acc=[s for s in S if ok(s)]; print('Angenommen (3 Saaten):',len(acc),flush=True)
    best=None; conf=[]
    for s in acc[:3]:
        with Pool(3) as p: rr=p.map(W1.evalp,[(s['par'],21000+j) for j in range(3)])
        c=summ(s['par'],rr); conf.append(c); print('Bestätigung',round(c['seq'],1),round(c['dist'],1),round(c['st']['r'],3),ok(c),flush=True)
        if ok(c): best=dict(erst=s,bestaetigt=c); break
    print('ANGENOMMEN' if best else 'ABBRUCH',best['erst']['par'] if best else '')
    fr=[];m=1e9
    for s in sorted(S,key=lambda s:s['dist']):
        if s['seq']<m: m=s['seq']; fr.append(dict(dist=s['dist'],seq=s['seq'],r=s['st']['r'],par=s['par']))
    print('Pareto (3 Saaten)',[(round(f['dist'],1),round(f['seq'],1),round(f['r'],3)) for f in fr])
    json.dump(dict(punkte=S,angenommen=acc,bestaetigung=conf,ergebnis=best,pareto=fr),open('w2_feinsuche_g.json','w'),indent=0)
