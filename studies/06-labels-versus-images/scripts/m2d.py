"""M2d (Erkundung): Bild-Anker Kräuter <-> Pharma. Paare: Stolfi Report 091 (gute Treffer) + ZL-Kommentare 'Same plant as'.
Pharma-Position R:C (Reihe von oben, Pflanze von links) -> Lf-Label = C-tes Lf der R-ten ZL-Gruppe (Annahme Pflanzenfolge = Label-Folge;
am Scan geprüft für f102r2: nur untere Reihe beschriftet, Reihen 1-2 ohne Label -> diese Paare entfallen; f102r1 Reihe 3 ohne Label).
Kennzahl: Zahl der Paare, deren Pharma-Label (Stufe a / b) im Text der Kräuterseite vorkommt; Zusatz: als erstes Wort der Seite.
Null: Kräuterseite durch zufällige Kräuterseite derselben Hand ersetzen, 10000x."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
PAIRS=[('f18v','f102r2',3,1,'Stolfi091'),('f23r','f102r2',3,2,'Stolfi091'),('f19r','f102v1',2,3,'Stolfi091'),('f48r','f89v2',3,4,'Stolfi091'),
       ('f48v','f89v2',1,5,'Stolfi091'),('f51r','f99r',3,1,'Stolfi091 schwach'),('f90v1','f99v',3,2,'Stolfi091 schwach'),
       ('f90v2','f100r',1,3,'ZL Stolfi ?'),('f90v1','f100r',1,3,'ZL Stolfi ?'),('f96v','f99r',4,1,'ZL GL ?'),
       ('f1v','f102r1',3,2,'Stolfi091'),('f37v','f102r1',3,1,'Stolfi091'),('f32v','f102r2',1,2,'Stolfi091'),('f47v','f102r2',1,1,'Stolfi091')]
def groups(pg):
    rows=[];last=None
    for e in E:
        if e['page']!=pg: continue
        if e['loc'] in('Lc','Lf'):
            if last!='L': rows.append([])
            if e['loc']=='Lf': rows[-1].append(e)
            last='L'
        elif e['loc'].startswith('P'): last='P'
    return rows
def label_at(pg,r,c):
    if pg=='f102r2': rows=[[],[],groups(pg)[3]]          # Scan: nur untere Pflanzenreihe beschriftet
    elif pg=='f102r1': rows=[groups(pg)[0],[],[]]         # Scan: Reihe 3 ohne Label
    else: rows=groups(pg)
    if r-1<len(rows) and c-1<len(rows[r-1]): return rows[r-1][c-1]['words'][0]
    return None
herb={p for p,m in P.items() if m.get('I')=='H'}
txt={p:[w for e in E if e['page']==p and e['loc'].startswith('P') for w,u in zip(e['words'],e['unsure']) if not u] for p in herb}
hand={p:P[p].get('H') for p in herb}
use=[]
for h,ph,r,c,src in PAIRS:
    lab=label_at(ph,r,c); use.append(dict(kraut=h,pharma=f'{ph} {r}:{c}',label=lab,quelle=src,hand=hand.get(h)))
U=[u for u in use if u['label'] and u['kraut'] in txt]
def hits(pairs,st):
    return sum(any(match(u['label'],w,st) for w in txt[u['kraut']]) for u in pairs), sum(bool(txt[u['kraut']]) and match(u['label'],txt[u['kraut']][0],st) for u in pairs)
res=dict(paare=use,n_mit_label=len(U))
for st in 'ab':
    o,f=hits(U,st); null=[]
    for _ in range(10000 if st=='a' else 1000):
        V=[dict(u,kraut=rng.choice([p for p in herb if hand[p]==u['hand'] and txt[p]])) for u in U]
        null.append(hits(V,st))
    null=np.array(null)
    res[st]=dict(treffer=o,erwartet=round(float(null[:,0].mean()),2),p=round(float((1+np.sum(null[:,0]>=o))/(len(null)+1)),4),erstwort=f,erstwort_erwartet=round(float(null[:,1].mean()),3))
save('m2d.json',res); print(json.dumps(res,ensure_ascii=False,indent=1))
