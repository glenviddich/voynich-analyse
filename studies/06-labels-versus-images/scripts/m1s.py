"""M1-Sensitivität (Erkundung): wie M1, aber Ziehpools aus ALLEN Händen (Hand-4-Pools für Absatz-/Zeilenwörter sind klein: 30/70/100).
Zusätzlich Modell 5a ohne Randzeichen-Einfluss: Kennzahl o_an am 2. Wort der Zeile (eigene Variante 5c)."""
import m1
from bcommon import *
def pools_all(hand):
    es=[e for e in E if e['loc'].startswith(('P','C','R'))]
    tok=m1.wl(es); P={}
    pf=[];lf=[];ll=[];l2=[]
    for e in es:
        ws=[w for w,u in zip(e['words'],e['unsure']) if not u]
        if not ws or not e['loc'].startswith('P'): continue
        if e['par'] or e['sep']=='@': pf.append(ws[0])
        else:
            lf.append(ws[0])
            if len(ws)>1: l2.append(ws[1])
        ll.append(ws[-1])
    t=m1.wl(m1.nonlabel(hand)); P['1_token']=t; P['2_typ']=sorted(set(t)); P['6_ohne_q']=[w for w in t if not w.startswith('q')]
    P['4_absatz_erst']=pf; P['5a_zeile_erst']=lf; P['5b_zeile_letzt']=ll; P['5c_zeile_zweit']=l2
    return P,m1.wl(m1.nonlabel(hand))
m1.pools=pools_all; m1.NR=500
import numpy as np
res={'Lz':m1.run('Lz',['Lz'],'4'),'Pharma':m1.run('Pharma',['Lf','Lc'],'1')}
save('m1_sens_allehaende.json',res)
for k,v in res.items():
    print('==',k,v['pool_n'])
    for m,d in v['modelle'].items():
        if m[0] in '45': print(f"  {m:15} treffer {d['treffer']}/6  "+'  '.join(f"{x}:{d[x]['mittel']}{'*' if d[x]['im_band'] else ''}" for x in m1.KEYS))
