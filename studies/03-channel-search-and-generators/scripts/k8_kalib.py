"""Plan 8, Teil 1 (Bauinventar KS_INV aus dem Teiltext), sonst wie Plan 7, Abschnitt 2: G getrennt kalibrieren für Currier A bzw. B. Aufruf: python3 k7_kalib.py A|B
Ziele je Teiltext neu gemessen, Verlust wie Plan 5 (w1_kalibrierung_g.evalp), Annahme streng (Abstand<=9) oder gelockert (<=11)."""
import sys,json,random,math,time
from multiprocessing import Pool
from basis import *
import t1_kalibrierung as T1, u1_kalibrierung_e as U1
from altstats import allstats,dist
L=sys.argv[1] if __name__=='__main__' else None
import os; L=os.environ.get('KS_SUBL',L)
VS=[p for p in voynich() if p['L']==L]; nS=sum(len(l) for p in VS for l in p['lines'])
VW=[w for p in VS for l in p['lines'] for w in l]
VST=allstats(VW,rnd=random.Random(131)); VCH=T1.chstats(VS); VK=U1.kopie(VS)
def loss(st,ch,k):
    d=sum(dist(st,VST).values()); l=d
    for c in T1.CAL: l+=abs(ch[c][0]-VCH[c][0])/0.02+abs(ch[c][1]-VCH[c][1])/0.01
    l+=abs(ch['B1'][0]-VCH['B1'][0])/0.003
    l+=abs(k[0]-VK[0])/0.03+abs(math.log(k[1]+1)-math.log(VK[1]+1))/0.3
    return l,d
def evalp(a):
    par,seed=a; g=GenG(seed,**par); ws=[g.step() for _ in range(nS)]; P=fill(ws,VS)
    st=allstats(ws,rnd=random.Random(seed)); ch=T1.chstats(P); k=U1.kopie(P); l,d=loss(st,ch,k)
    return dict(par=par,seed=seed,loss=l,dist=d,ch=ch,st=st,kopie=k)
def sample(r):
    return dict(pF=r.choice([0.15,0.2,0.25,0.35,0.5,0.65]),q=r.choice([0.5,0.7,0.8,0.85,0.9]),mutD=r.choice([0.8,0.9,1.0]),K=r.choice([10,15,20,30]),
                e=r.choice([0.0,0.5,0.9]),Np=r.choice([1000,3000]),a=r.choice([0.7,0.8,1.0]),m=r.choice([10,20,30,40,60]),n=r.choice([10,15,25,60]),
                r_new=r.choice([0.2,0.3,0.6,1.0]),mutF=r.choice([0.3,0.6]),betaF=r.choice([0.0,1.0]))
seq=lambda x:x['loss']-x['dist']
def summ(pp,rr):
    return dict(par=pp,seq=sum(seq(x) for x in rr)/3,dist=sum(x['dist'] for x in rr)/3,dmax=max(x['dist'] for x in rr),
                kopie=[sum(x['kopie'][j] for x in rr)/3 for j in (0,1)],st={k:sum(x['st'][k] for x in rr)/3 for k in rr[0]['st']},
                ch={k:[sum(x['ch'][k][j] for x in rr)/3 for j in (0,1)] for k in rr[0]['ch']})
def ok(s,dmax): return s['dist']<=dmax and s['seq']<=15 and abs(s['st']['r']-VST['r'])<=0.05
if __name__=='__main__':
    print(L,'Seiten',len(VS),'Wörter',nS,'Ziele r',round(VST['r'],3),'Kopie',VK,flush=True)
    r=random.Random(8007 if L=='A' else 8008); pars=[GPAR]+[sample(r) for _ in range(200)]; res=[]; t=time.time()
    with Pool(4,maxtasksperchild=10) as p:
        for x in p.imap_unordered(evalp,[(pp,40000+i) for i,pp in enumerate(pars)]):
            res.append(x)
            if len(res)%50==0: print(len(res),round(time.time()-t),flush=True)
    cand=sorted([x for x in res if x['dist']<=11],key=seq)[:8]; print('Abstand<=11 einzeln:',sum(x['dist']<=11 for x in res),'<=9:',sum(x['dist']<=9 for x in res),flush=True)
    with Pool(4,maxtasksperchild=10) as p: rep=p.map(evalp,[(c['par'],41000+3*i+j) for i,c in enumerate(cand) for j in range(3)])
    S=sorted([summ(c['par'],rep[3*i:3*i+3]) for i,c in enumerate(cand)],key=lambda s:s['seq'])
    for s in S: print('3S',round(s['dist'],1),round(s['seq'],1),round(s['st']['r'],3),[round(v,3) for v in s['kopie']],s['par'],flush=True)
    ergebnis=None; conf=[]
    for stufe,dm in (('streng',9),('gelockert',11)):
        for s in [s for s in S if ok(s,dm)][:3]:
            with Pool(3) as p: rr=p.map(evalp,[(s['par'],42000+j) for j in range(3)])
            c=summ(s['par'],rr); conf.append(dict(stufe=stufe,erst=s,neu=c)); print('Bestätigung',stufe,round(c['dist'],1),round(c['seq'],1),round(c['st']['r'],3),ok(c,dm),flush=True)
            if ok(c,dm): ergebnis=dict(stufe=stufe,erst=s,neu=c); break
        if ergebnis: break
    print('ERGEBNIS',ergebnis['stufe'] if ergebnis else 'ABBRUCH',ergebnis['erst']['par'] if ergebnis else '')
    fr=[];m=1e9
    for x in sorted(res,key=lambda x:x['dist']):
        if seq(x)<m: m=seq(x); fr.append((round(x['dist'],1),round(seq(x),1),round(x['st']['r'],3)))
    print('Pareto einzeln',fr)
    json.dump(dict(L=L,ziele=dict(st=VST,ch=VCH,kopie=VK),suche=res,drei=S,bestaetigung=conf,ergebnis=ergebnis,pareto=fr),open(f'k8_kalib_{L}.json','w'),indent=0)
