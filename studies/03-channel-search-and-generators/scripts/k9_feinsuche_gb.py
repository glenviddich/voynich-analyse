"""Plan 9: Feinsuche G_B (KS_INV=B, KS_SUBL=B) um Einzelläufe mit h2/h1 <= 0,566; nur strenge Annahme + Bestätigung."""
import json,random,time
from multiprocessing import Pool
import k8_kalib as K
GRID=dict(pF=[0.15,0.2,0.25,0.35,0.5,0.65],q=[0.5,0.7,0.8,0.85,0.9],mutD=[0.8,0.9,1.0],K=[10,15,20,30],e=[0.0,0.5,0.9],Np=[1000,3000],a=[0.7,0.8,1.0],
          m=[10,20,30,40,60],n=[10,15,25,60],r_new=[0.2,0.3,0.6,1.0],mutF=[0.3,0.6],betaF=[0.0,1.0])
def nb(c,r):
    p=dict(c)
    for k in r.sample(list(GRID),r.choice([1,2])):
        i=GRID[k].index(p[k]); j=max(0,min(len(GRID[k])-1,i+r.choice([-1,1])))
        if j==i: j=i+1 if i==0 else i-1
        p[k]=GRID[k][j]
    return p
if __name__=='__main__':
    d=json.load(open('k8_kalib_B.json'))
    C=[x['par'] for x in sorted([x for x in d['suche'] if x['st']['r']<=0.566 and x['dist']<=11],key=lambda x:x['dist'])]
    r=random.Random(9009); pars=[]
    for c in C:
        pars.append(c); pars+= [nb(c,r) for _ in range(11)]
    print('Zentren',len(C),'Punkte',len(pars),'Ziel r',round(K.VST['r'],3),flush=True)
    jobs=[(pp,50000+3*i+j) for i,pp in enumerate(pars) for j in range(3)]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p: res=p.map(K.evalp,jobs)
    print('fertig',round(time.time()-t),flush=True)
    S=sorted([K.summ(pars[i],res[3*i:3*i+3]) for i in range(len(pars))],key=lambda s:s['seq'])
    ok=lambda s:K.ok(s,9)
    print('Abstand<=9:',sum(s['dist']<=9 for s in S),'Folge<=15:',sum(s['seq']<=15 for s in S),'Starr ok:',sum(abs(s['st']['r']-K.VST['r'])<=0.05 for s in S),'alle drei:',sum(ok(s) for s in S),flush=True)
    for s in sorted(S,key=lambda s:abs(s['st']['r']-K.VST['r'])+s['dist']/20)[:10]: print(round(s['dist'],1),round(s['seq'],1),round(s['st']['r'],3),s['par'],flush=True)
    acc=[s for s in S if ok(s)]; conf=[]; best=None
    for s in acc[:3]:
        with Pool(3) as p: rr=p.map(K.evalp,[(s['par'],51000+j) for j in range(3)])
        c=K.summ(s['par'],rr); conf.append(dict(erst=s,neu=c)); print('Bestätigung',round(c['dist'],1),round(c['seq'],1),round(c['st']['r'],3),ok(c),flush=True)
        if ok(c): best=dict(erst=s,neu=c); break
    print('ANGENOMMEN' if best else 'ABBRUCH',best['erst']['par'] if best else '')
    fr=[];m=1e9
    for s in sorted(S,key=lambda s:s['dist']):
        if abs(s['st']['r']-K.VST['r'])<=0.05 and s['seq']<m: m=s['seq']; fr.append((round(s['dist'],1),round(s['seq'],1),round(s['st']['r'],3)))
    print('Pareto (nur Starrheit ok)',fr)
    json.dump(dict(punkte=S,angenommen=acc,bestaetigung=conf,ergebnis=best,pareto_starr=fr),open('k9_feinsuche_gb.json','w'),indent=0)
    if best: json.dump(best['erst']['par'],open('gpar_B.json','w'))
