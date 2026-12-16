"""Gegenprobe zum globalen Muster (Voynich: S1 weit unter D, S2 weit über D in fast allen Kanälen):
Erzeugt eine einzelne Merkmals-Chiffre dasselbe globale Muster? Volle Kanalmessung auf je einem Kontrolltext P1a/P1b (Beda, eps 0, delta 1)
und einem reinen D-Text (Saat 777, nicht im Nullsatz). Gezählt: Kanäle der Hauptfamilie über S2-Schwelle, Anteil zS1<0."""
import json
import numpy as np
from s1_kontrollen import make,V,nW
from basis import fill,genD_words; from kanaele import extract,N2CH; from messung import measure
A=json.load(open('s5_auswertung.json')); nul=json.load(open('s2_null.json')); thr=A['thr']
fam=[k for k,r in A['rows'].items() if r['fam']=='haupt']
mu={k:{s:np.mean([nul[i][k][s] for i in nul]) for s in ('S1','S2')} for k in fam}
sd={k:{s:np.std([nul[i][k][s] for i in nul],ddof=1) for s in ('S1','S2')} for k in fam}
out={}
for name,ws in (('P1a',make('P1a','Beda',0.0,1,5)),('P1b',make('P1b','Beda',0.0,1,5)),('D777',genD_words(nW,777))):
    ch=extract(fill(ws,V)); z1=[];z2=[]
    for k in fam:
        r=measure(ch[k],nsh=20,seed=1,full=False); z1.append((r['S1']-mu[k]['S1'])/sd[k]['S1']); z2.append((r['S2']-mu[k]['S2'])/sd[k]['S2'])
    z1=np.array(z1);z2=np.array(z2)
    out[name]=dict(n=len(fam),S2_ueber=int((z2>thr['haupt/S2']).sum()),S1_neg=float((z1<0).mean()),z1_med=float(np.median(z1)),z2_med=float(np.median(z2)))
    print(name,out[name],flush=True)
VR=A['rows']; out['Voynich']=dict(n=len(fam),S2_ueber=sum('S2' in VR[k]['ueber'] for k in fam),S1_neg=float(np.mean([VR[k]['zS1']<0 for k in fam])),
    z1_med=float(np.median([VR[k]['zS1'] for k in fam])),z2_med=float(np.median([VR[k]['zS2'] for k in fam])))
print('Voynich',out['Voynich'])
json.dump(out,open('s10_globalmuster.json','w'),indent=1)
