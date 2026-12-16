"""Teil B des Plans tierkreis-kodierung/PLAN.md (§5, §6): B1 Gesamttest, Positiv-/Negativkontrolle, B2 Label-Zwillinge, Erkundung.
Eingaben: daten/konsens.csv (nur Werte, bei denen K1 und K2 übereinstimmen, sonst '?'),
          daten/zulassung.json ({"zugelassen": [...]} aus t3_zulassung.py).
Ausgabe:  daten/t4_ergebnis.json. Seed fest (20261127). Läuft einmal (Abbruchregel 3).
Aufruf:   python3 t4_tests.py [--schnell]   (--schnell nur zum Probelauf: wenige Läufe, kein Ergebnis)."""
import os,sys,json,re
import numpy as np
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tkcore as T
from bcommon import feats, ed1

SCHNELL='--schnell' in sys.argv
NPERM=200 if SCHNELL else 5000      # B1, B2
NPK=10 if SCHNELL else 200          # Läufe je Treue (Positivkontrolle)
NPK_PERM=400                        # Permutationen je Kontrolllauf (wie M3a)
NNEG=20 if SCHNELL else 200         # Läufe Negativkontrolle
TREUE=(0.6,0.7,0.8)
rng=np.random.default_rng(20261127)
# Seiten gleicher Bauart (Ringzahl/Figurenzahl), Spender für die Negativkontrolle
BAUART=[('f70v1','f71r','f71v','f72r1'),('f70v2','f72v3','f72v2','f72v1'),('f72r2','f72r3','f73r','f73v')]

R=T.rows()
K=T.load_coding(os.environ.get('TK_KONSENS',os.path.join(T.BASE,'data','konsens.csv')))
ZUL=json.load(open(os.environ.get('TK_ZUL',os.path.join(T.BASE,'data','zulassung.json'))))['zugelassen']
ids=[f"{r['page']}.{r['n']}" for r in R]
strata=[(r['page'],r['ring_ord'],r['half']) for r in R]
LF={fam:[str(feats(r['label'])[fam]) for r in R] for fam in T.FAMS}
img={f:[K.get(i,{}).get(f,'?') for i in ids] for f in ZUL}
res=dict(zugelassen=ZUL,n=len(R),seed=20261127,schnell=SCHNELL)

# ---- B1 ----
res['B1']=T.run(img,LF,strata,rng,nperm=NPERM)
print('B1 p_gesamt',res['B1']['p_gesamt'],'max_z',res['B1']['max_z'],flush=True)

# ---- Positivkontrolle: je Merkmal, Kopplung an vorhandene Anlaut- bzw. Auslautklasse ----
M_pk=T.perms(strata,rng,NPK_PERM)
pk={}
for f in ZUL:
    vals=sorted({v for v in img[f] if v not in T.MISS})
    tgt={fam:dict(zip(vals,[c for c,_ in Counter(LF[fam]).most_common()])) for fam in ('an','aus')}
    pk[f]={}
    for fam in ('an','aus'):
        for t in TREUE:
            hit=0
            for _ in range(NPK):
                L2={k:list(v) for k,v in LF.items()}
                for i,v in enumerate(img[f]):
                    if v not in T.MISS and rng.random()<t: L2[fam][i]=tgt[fam][v]
                hit+=T.run(img,L2,strata,rng,M=M_pk)['p_gesamt']<0.005
            pk[f][f'{fam}_{t}']=hit/NPK
            print('PK',f,fam,t,hit/NPK,flush=True)
    q=[t for t in TREUE if min(pk[f][f'an_{t}'],pk[f][f'aus_{t}'])>=0.9]
    pk[f]['kleinste_treue_90']=min(q) if q else None
res['positivkontrolle']=pk
pk70=all(min(pk[f]['an_0.7'],pk[f]['aus_0.7'])>=0.9 for f in ZUL)

# ---- Negativkontrolle: Kodierung einer anderen Seite gleicher Bauart, ringweise, zufällige zyklische Verschiebung ----
def spender_img():
    out={f:[None]*len(R) for f in ZUL}
    for grp in BAUART:
        for p in grp:
            d=rng.choice([q for q in grp if q!=p])
            for ring in {r['ring_ord'] for r in R if r['page']==p}:
                ti=[k for k,r in enumerate(R) if r['page']==p and r['ring_ord']==ring]
                di=[k for k,r in enumerate(R) if r['page']==d and r['ring_ord']==ring] or [k for k,r in enumerate(R) if r['page']==d]
                s=rng.integers(len(di))
                for j,k in enumerate(ti):
                    src=di[(s+round(j*len(di)/len(ti)))%len(di)]
                    for f in ZUL: out[f][k]=img[f][src]
    return out
neg=0
for _ in range(NNEG):
    neg+=T.run(spender_img(),LF,strata,rng,M=M_pk)['p_gesamt']<0.005
res['negativkontrolle']=dict(laeufe=NNEG,anschlaege=neg,quote=neg/NNEG,ok=neg/NNEG<=0.01)
print('NEG',neg,'/',NNEG,flush=True)

# ---- B2 Label-Zwillinge ----
n=len(R)
tw=[(a,b) for a in range(n) for b in range(a+1,n) if R[a]['page']==R[b]['page'] and ed1(R[a]['label'].replace('.',''),R[b]['label'].replace('.',''))]
same=[(a,b) for a in range(n) for b in range(a+1,n) if R[a]['page']==R[b]['page'] and R[a]['ring_ord']==R[b]['ring_ord']]
X=np.array([[T.codes([v if v not in T.MISS else '_' for v in img[f]])[0][i] if img[f][i] not in T.MISS else -1 for i in range(n)] for f in ZUL]) if ZUL else np.zeros((0,n),int)
def agree(pairs,perm):
    if not pairs: return np.nan
    A=np.array([perm[a] for a,_ in pairs]); B=np.array([perm[b] for _,b in pairs])
    xa=X[:,A]; xb=X[:,B]; ok=(xa>=0)&(xb>=0)
    return ((xa==xb)&ok).sum()/max(ok.sum(),1)
def stat(perm): return agree(tw,perm)-agree(same,perm)
b2=dict(zwillingspaare=len(tw),vergleichspaare=len(same))
if ZUL:
    obs=stat(np.arange(n)); Mb=T.perms(strata,rng,NPERM)
    null=np.array([stat(m) for m in Mb])
    b2.update(beobachtet=round(float(obs),4),null_mittel=round(float(np.nanmean(null)),4),p=round(float((1+(null>=obs).sum())/(NPERM+1)),5))
b2['status']='bestaetigend' if len(tw)>=30 else 'Erkundung (<30 Paare)'
res['B2']=b2
print('B2',b2,flush=True)

# ---- Urteile ----
p1=res['B1']['p_gesamt']
res['urteil_B1']='bestätigt (Bildbezug)' if p1<0.005 else ('nein' if pk70 else 'nicht entscheidbar (Positivkontrolle < 90 % bei Treue 70 %)')
if len(tw)<30: res['urteil_B2']='nicht gerechnet als Test (<30 Paare), nur Erkundung'
else: res['urteil_B2']='bestätigt' if b2.get('p',1)<0.005 else 'nein'

# ---- Erkundung ----
STRIP=('ot','ok','o')
def st7(lab):
    w=lab.split('.')[0]
    for p in STRIP:
        if w.startswith(p) and len(w)>len(p): return w[len(p):]
    return w
LF7=dict(LF); LF7['stamm_o']=[st7(r['label']) for r in R]
res['erkundung_familie7']=T.run(img,{'stamm_o':LF7['stamm_o']},strata,rng,nperm=2000) if ZUL else None
res['erkundung_einzelwerte']=res['B1']['tabelle']
json.dump(res,open(os.environ.get('TK_OUT',os.path.join(T.BASE,'data','t4_ergebnis'+('_probe' if SCHNELL else '')+'.json')),'w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in res.items() if k not in ('B1','erkundung_einzelwerte','erkundung_familie7')},ensure_ascii=False,indent=1))
