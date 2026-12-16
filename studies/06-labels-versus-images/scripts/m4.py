"""M4 (Erkundung, p<0,01): Zwölfer-Kreise f67r1 (12 Ri, im Uhrzeigersinn ab Nord), f67r2 (12 rote Rand-Labels; 12 Sektor-Absätze Pb,
nachfolgende L0-'Überschrift' zum vorangehenden Sektor) gegen die 10 Tierkreiszeichen (Widder f70v1+f71r, Stier f71v+f72r1 zusammengelegt).
Kalenderfolge Fische..Schütze auf Kreisplätze 0..9 (Steinbock, Wassermann fehlen = 10, 11).
S[i,j] = Treffer der Segmentwörter i im Wortbestand von Zeichen j (Labels + Ringtext) minus Mittel über die anderen 9 Zeichen.
Kennzahl = max über 12 Drehungen x 2 Richtungen von sum_j S[(d*j+r) mod 12, j]. Null: Segmente umordnen, 10000x.
Positivkontrolle: bei k=4/6/8 Zeichen ein Wort aus dessen Bestand in das 'richtige' Segment (r=0, d=+1) einfügen, 200 Läufe x 1000 Perm."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
SIGNS=[('Fische',['f70v2']),('Widder',['f70v1','f71r']),('Stier',['f71v','f72r1']),('Zwillinge',['f72r2']),('Krebs',['f72r3']),
       ('Loewe',['f72v3']),('Jungfrau',['f72v2']),('Waage',['f72v1']),('Skorpion',['f73r']),('Schuetze',['f73v'])]
def ws(es): return [w for e in es for w,u in zip(e['words'],e['unsure']) if not u]
inv=[set(ws([e for e in E if e['page'] in pp and (e['loc']=='Lz' or e['loc'].startswith(('C','R')))])) for _,pp in SIGNS]
def segs_ri(): return [ws([e]) for e in E if e['page']=='f67r1' and e['loc']=='Ri']
def segs_lab(): return [ws([e]) for e in E if e['page']=='f67r2' and e['n']<=12]
def segs_par():
    S=[];cur=None
    for e in E:
        if e['page']!='f67r2' or not (13<=e['n']<=51): continue
        if e['loc']=='Pb' and e['sep']=='@': cur=[]; S.append(cur)
        cur+=ws([e])
    return S
def Smat(segs,st):
    H=np.array([[sum(any(match(w,x,st) for x in I) if st!='a' else (w in I) for w in sg) for I in inv] for sg in segs],float)
    S=H-(H.sum(1,keepdims=True)-H)/9
    return S
def score(S,order):
    best=-1e9
    for d in (1,-1):
        for r in range(12):
            v=sum(S[order[(d*j+r)%12],j] for j in range(10)); best=max(best,v)
    return best
res={}
for name,f in (('f67r1_Ri',segs_ri),('f67r2_Labels',segs_lab),('f67r2_Absaetze',segs_par)):
    sg=f(); assert len(sg)==12,(name,len(sg)); res[name]={'n_woerter':sum(map(len,sg))}
    for st in 'abc':
        S=Smat(sg,st); ident=np.arange(12); obs=score(S,ident)
        null=np.array([score(S,rng.permutation(12)) for _ in range(10000)])
        res[name][st]=dict(kennzahl=round(float(obs),2),null_mittel=round(float(null.mean()),2),p=round(float((1+np.sum(null>=obs))/10001),4))
    print(name,res[name],flush=True)
# Positivkontrolle auf f67r1_Ri, Stufe a
sg0=segs_ri(); pk={}
for k in (4,6,8):
    ok=0
    for _ in range(200):
        sg=[list(s) for s in sg0]
        for j in rng.choice(10,k,replace=False): sg[j].append(rng.choice(sorted(inv[j])))
        S=Smat(sg,'a'); obs=score(S,np.arange(12)); null=np.array([score(S,rng.permutation(12)) for _ in range(1000)])
        ok+= (1+np.sum(null>=obs))/1001<0.01
    pk[str(k)]=ok/200; print('PK',k,ok/200,flush=True)
res['positivkontrolle_Ri_stufe_a']=pk
save('m4.json',res)
