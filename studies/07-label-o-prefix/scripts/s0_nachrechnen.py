"""Schritt 0: Nachrechnen. Soll: 299 Tierkreis-Labels, o-Anlaut 77 %, Präfixe Tierkreis ot 28/ok 25/o 23/keins 23 %,
Pharma 17/17/19/47 %, je ±2 Punkte. Abbruch sonst."""
from ocommon import *
SOLL={'Lz':dict(ot=28,ok=25,o=23,keins=23),'Pharma':dict(ot=17,ok=17,o=19,keins=47)}
res={};ok=True
for name,locs in (('Lz',['Lz']),('Pharma',['Lf','Lc'])):
    L=[e['label'] for e in E if e['loc'] in locs]
    c=Counter(lstrip(x.split('.')[0])[1] or 'keins' for x in L); n=len(L)
    pct={k:round(100*c[k]/n,1) for k in ('ot','ok','o','keins')}
    oan=round(100*sum(x.startswith('o') for x in L)/n,1)
    dev={k:round(pct[k]-SOLL[name][k],1) for k in pct}
    good=all(abs(v)<=2 for v in dev.values())
    if name=='Lz': good=good and n==299 and abs(oan-77)<=2
    ok&=good
    res[name]=dict(n=n,o_anlaut=oan,praefix_pct=pct,abweichung=dev,ok=good)
    print(name,res[name])
res['bestanden']=ok; save('s0.json',res); print('Schritt 0 bestanden' if ok else 'ABBRUCH')
