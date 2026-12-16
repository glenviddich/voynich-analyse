"""Plan 7: Replikation innerhalb B (Hand 2 / übrige, ungerade / gerade Seiten) gegen 100 G_B-Texte. Ursprünglich Schritt 3 (N1-Kanäle): Replikation in Hälften Currier A / B und Hand 1 / Rest gegen 100 D-Texte, die auf dieselben Seiten
zugeschnitten sind (Saaten 10000+i wie s2_null). Wegen Rechenzeit nur für eine feste Auswahl: alle Kanäle mit S1 über Schwelle,
die 10 stärksten S2-Kanäle und die Grundkanäle A1 A2 A5 A7 A9 B6 C6 C7. p = (1 + #D >= V) / 101."""
import json,sys,os
import numpy as np
from multiprocessing import Pool
from basis import *; from kanaele import extract,WORDCH; from messung import measure
V=voynich_sub(); nW=sum(len(l) for p in V for l in p['lines'])
A=json.load(open('k7_auswertung.json'))['rows']
# Kanalsuche 5 (PLAN5): Prüfkanäle über Schwelle, höchstens 25, stärkste zuerst (max z über S1/S2)
up=[(k,r) for k,r in A.items() if r['fam'] in ('haupt','innen') and r['ueber']]
SEL=sorted(k for k,r in sorted(up,key=lambda x:-max(x[1]['zS1'],x[1]['zS2']))[:25])
NP=len(V)
HALF={'H2':lambda p:p['H']=='2','HRest':lambda p:p['H']!='2','ungerade':lambda p:p['_i']%2==1,'gerade':lambda p:p['_i']%2==0}
if os.environ.get('KS_SUBL')=='A':   # Plan 8: A fast nur Hand 1 -> erste/zweite Hälfte statt Hand-Split
    HALF={'erste':lambda p:p['_i']<NP//2,'zweite':lambda p:p['_i']>=NP//2,'ungerade':lambda p:p['_i']%2==1,'gerade':lambda p:p['_i']%2==0}
WC=sorted(set(k.replace('_innen','') for k in SEL if k.split('_')[0] in WORDCH))
def stats(T):
    out={}
    for h,f in HALF.items():
        ch=extract([p for p in T if f(p)],wordch=WC)
        for k in SEL:
            r=measure(ch[k],nsh=20,seed=1,full=False); out[f'{k}/{h}']=(r['S1'],r['S2'])
    return out
def one(i): return i,stats(fill(genGsub_words(nW,10000+i),V))
if __name__=='__main__':
    print('Auswahl',SEL,flush=True)
    v=stats(V); res={}
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 3,maxtasksperchild=4) as p:
        for i,r in p.imap_unordered(one,range(100)): res[i]=r
    out={}
    for key,(a,b) in v.items():
        d1=np.array([res[i][key][0] for i in res]); d2=np.array([res[i][key][1] for i in res])
        out[key]=dict(S1=a,S2=b,S1_D=float(d1.mean()),S2_D=float(d2.mean()),p1=float((1+(d1>=a).sum())/(len(res)+1)),p2=float((1+(d2>=b).sum())/(len(res)+1)))
        print(key,{k:round(x,4) for k,x in out[key].items()},flush=True)
    json.dump(dict(sel=SEL,res=out),open('k7_haelften.json','w'),indent=0)
