"""M6 (nur beschreibend): Rosettenblatt fRos.
(1) Label-Kennzahlen der 137 L0-Einzelwörter: siehe m0.json (je_typ.fRos).
(2) Benachbarte Rosetten ähnlicher? Wörter je Rosette aus den L0-Einträgen mit <!r:n> (Rosette r). Raster (ZL-Kopf): 1 4 7 / 2 5 8 / 3 6 9.
    Ähnlichkeit = Kosinus der Glyphen-Trigramme (mit Wortgrenzen). Nachbar = waagrecht/senkrecht benachbart (12 Paare) vs Rest (24 Paare).
(3) T-O-Felder f68v3 (Innenkreis: zwei L0 oben, Pb unten) neben die Wörter am Rosetten-'Uhr'-Kreis (fRos.113 'über der Uhr')."""
import numpy as np, itertools
from bcommon import *
raw=open(os.environ['BL_ZL'],encoding='utf-8',errors='replace').read().splitlines()
ros=defaultdict(list)
for e in E:
    if e['page']=='fRos' and e['loc']=='L0':
        line=[l for l in raw if l.startswith(f"<fRos.{e['n']},")][0]
        m=re.search(r'<!(\d):\d+>',line)
        if m: ros[int(m.group(1))]+=[w for w,u in zip(e['words'],e['unsure']) if not u]
def tri(ws):
    c=Counter()
    for w in ws:
        g=['^']+glyphs(w)+['$']
        for i in range(len(g)-2): c[tuple(g[i:i+3])]+=1
    return c
def cos(a,b):
    k=set(a)|set(b); va=np.array([a[x] for x in k],float); vb=np.array([b[x] for x in k],float)
    return float(va@vb/np.linalg.norm(va)/np.linalg.norm(vb))
pos={k:((k-1)//3,(k-1)%3) for k in range(1,10)}
T={k:tri(v) for k,v in ros.items() if v}
nb=[];far=[]
for a,b in itertools.combinations(sorted(T),2):
    d=abs(pos[a][0]-pos[b][0])+abs(pos[a][1]-pos[b][1]); s=cos(T[a],T[b])
    (nb if d==1 else far).append(s)
res=dict(woerter_je_rosette={k:len(v) for k,v in sorted(ros.items())},nachbar_mittel=round(np.mean(nb),3),n_nachbar=len(nb),rest_mittel=round(np.mean(far),3),n_rest=len(far))
f68=[(e['loc'],e['label']) for e in E if e['page']=='f68v3' and e['n']>=15]
uhr=[e['label'] for e in E if e['page']=='fRos' and e['n']==113]
res['TO_f68v3']=f68; res['TO_fRos_ueber_uhr']=uhr
save('m6.json',res); print(json.dumps(res,ensure_ascii=False,indent=1))
