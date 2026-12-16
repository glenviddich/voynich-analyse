"""Nachträgliche Gegenprobe (nicht im Plan, als solche gekennzeichnet): Erzeugt ein D mit schwächerem Kopieren dasselbe globale Muster
wie Voynich bzw. wie eine eingepflanzte Merkmals-Chiffre? D-Varianten q=0.6/0.4 (mut 0.8, K 10) und q=0.8 mit K=40, je ein Text;
Messung gegen die Standard-D-Nullverteilung (q=0.8, K=10). Plus 9-Kennzahlen-Abstand zu Voynich."""
import json,random,re
import numpy as np
from s1_kontrollen import V,nW
from basis import fill,GenD,ZL; from kanaele import extract; from messung import measure
from parse import load; from altstats import allstats,dist
A=json.load(open('s5_auswertung.json')); nul=json.load(open('s2_null.json')); thr=A['thr']
fam=[k for k,r in A['rows'].items() if r['fam']=='haupt']
mu={k:{s:np.mean([nul[i][k][s] for i in nul]) for s in ('S1','S2')} for k in fam}
sd={k:{s:np.std([nul[i][k][s] for i in nul],ddof=1) for s in ('S1','S2')} for k in fam}
P,E=load(ZL); VW=[w for e in E if e['loc'].startswith('P') for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
random.seed(131); vst=allstats(VW); out={}
for name,(q,K) in {'q0.6':(0.6,10),'q0.4':(0.4,10),'q0.8_K40':(0.8,40)}.items():
    g=GenD(778,q=q,K=K); ws=[g.step() for _ in range(nW)]
    ch=extract(fill(ws,V)); z1=[];z2=[]
    for k in fam:
        r=measure(ch[k],nsh=20,seed=1,full=False); z1.append((r['S1']-mu[k]['S1'])/sd[k]['S1']); z2.append((r['S2']-mu[k]['S2'])/sd[k]['S2'])
    z1=np.array(z1);z2=np.array(z2); d=sum(dist(allstats(ws,rnd=random.Random(1)),vst).values())
    out[name]=dict(S2_ueber=int((z2>thr['haupt/S2']).sum()),S1_neg=float((z1<0).mean()),z1_med=float(np.median(z1)),z2_med=float(np.median(z2)),abstand=d)
    print(name,out[name],flush=True)
json.dump(out,open('s11_d_varianten.json','w'),indent=1)
