"""P1 Zusatz (nur Einordnung, ändert kein Urteil): Warum erreicht die Positivkontrolle Teil A nur ~34 %?
(a) Auflösung der Null: Anzahl verschiedener Permutationen innerhalb der Seiten; (b) Nachweis bei 20 % der Label-Wörter über ALLE Reihen
(Pflanzschema wie M2a-Positivkontrolle), 200 Läufe."""
import math
import p1_stammecho as p
from ocommon import *
res={}
res['reihen_je_seite']={k:len(v) for k,v in p.idx.items()}
res['verschiedene_permutationen']=math.prod(math.factorial(len(v)) for v in p.idx.values())
ok=0
for r in range(200):
    TS2=[set(t) for t in p.TS]
    for i in range(len(p.U)):
        for s,pl in p.LS[i]:
            if p.prng.random()<0.2: TS2[i].add(tstrip(p.otherpre(pl)+s)[0])
    ok+= p.testA(p.hitmat(p.LS,TS2))[3]<p.ALPHA
res['nachweis_20pct_labelwoerter_alle_reihen']=ok/200
save('p1_pk_nachweis.json',res); print(res)
