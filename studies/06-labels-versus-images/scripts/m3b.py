"""M3b (★): Pharma, Bildmerkmal gegen Label. Zwei blinde Kodierer A/B (daten/pharma_A.csv, pharma_B.csv, Kodierbuch bilder/KODIERBUCH_PHARMA.md).
Zuordnung Kodierzeile -> ZL-Label über (Seite, Gruppe, Position; Gefäße zuerst). Zulassung: Kappa(A,B) >= 0,7 und Variation in >= 3 Seiten.
Wert = übereinstimmender Code (bei Abweichung fehlend). Merkmale: teil (Lf: W/B/F/P/U), platz (Lf: 1/2/3/4+, aus Transkription, keine Kodierung nötig),
gefaess (Lc: G1/G2). Schicht: Seite. Zwei Teiltests (Lf, Lc), Gesamt-p = min(2*p_Lf, 2*p_Lc) (Bonferroni). Positivkontrolle auf teil wie M3a."""
import csv, numpy as np
from bcommon import *
from kappa import kappa
import m3core
rng=np.random.default_rng(SEED)
def load(f): return {(r['page'],int(r['reihe']),int(r['pos'])):r for r in csv.DictReader(open(os.path.join(OUT,f)))}
A=load('pharma_A.csv'); B=load('pharma_B.csv')
PH=sorted({e['page'] for e in E if e['loc'] in ('Lc','Lf')})
items=[]
for pg in PH:
    g=0;pos=0;last=None;fpos=0
    for e in E:
        if e['page']!=pg: continue
        if e['loc'] in ('Lc','Lf'):
            if last!='L': g+=1;pos=0;fpos=0
            pos+=1; last='L'
            if e['loc']=='Lf': fpos+=1
            a=A.get((pg,g,pos),{}); b=B.get((pg,g,pos),{})
            items.append(dict(page=pg,g=g,pos=pos,loc=e['loc'],label=e['label'],a=a.get('code',''),b=b.get('code',''),sa=a.get('sicher',''),sb=b.get('sicher',''),
                              platz=str(min(fpos,4)) if e['loc']=='Lf' else ''))
        elif e['loc'].startswith('P'): last='P'
res={'n':len(items),'fehlend_A':sum(not i['a'] for i in items),'fehlend_B':sum(not i['b'] for i in items)}
for kind,loc in (('teil','Lf'),('gefaess','Lc')):
    I=[i for i in items if i['loc']==loc]
    k,n=kappa([i['a'] for i in I],[i['b'] for i in I])
    ks,ns=kappa([i['a'] for i in I if i['sa']=='1' and i['sb']=='1'],[i['b'] for i in I if i['sa']=='1' and i['sb']=='1'])
    for i in I: i[kind]=i['a'] if i['a']==i['b'] and i['a'] not in ('','U') else ''
    var=sum(1 for p in PH if len({i[kind] for i in I if i['page']==p and i[kind]})>=2)
    res[kind]=dict(kappa=k,n=n,kappa_nur_sicher=ks,n_sicher=ns,uebereinstimmung=sum(1 for i in I if i[kind]),verteilung=dict(Counter(i[kind] for i in I)),
                   verteilung_A=dict(Counter(i['a'] for i in I)),verteilung_B=dict(Counter(i['b'] for i in I)),seiten_mit_variation=var,zugelassen=bool(k is not None and k>=0.7 and var>=3))
print(json.dumps(res,ensure_ascii=False,indent=1))
tests={}
Lf=[i for i in items if i['loc']=='Lf']; Lc=[i for i in items if i['loc']=='Lc']
imgF={'platz':[i['platz'] for i in Lf]}
if res['teil']['zugelassen']: imgF['teil']=[i['teil'] or None for i in Lf]
tests['Lf']=m3core.run(imgF,{f:[str(feats(i['label'])[f]) for i in Lf] for f in m3core.FAMS},[i['page'] for i in Lf],rng,nperm=5000)
if res['gefaess']['zugelassen']:
    tests['Lc']=m3core.run({'gefaess':[i['gefaess'] or None for i in Lc]},{f:[str(feats(i['label'])[f]) for i in Lc] for f in m3core.FAMS},[i['page'] for i in Lc],rng,nperm=5000)
res['tests']=tests
p=min(min(1,len(tests)*t['p_gesamt']) for t in tests.values())
res['p_gesamt_bonferroni']=round(p,5)
# Positivkontrolle auf teil (falls zugelassen), sonst platz
fpk='teil' if 'teil' in imgF else 'platz'; pk={}
# Einpflanzen in BESTEHENDE Kategorien: Merkmalswert -> je eine häufige vorhandene Kategorie der Familie (Treue t = Anteil umgesetzt)
LF0={f:[str(feats(i['label'])[f]) for i in Lf] for f in ('an','aus')}
vals=sorted({v for v in imgF[fpk] if v}); TGT={f:dict(zip(vals,[c for c,_ in Counter(LF0[f]).most_common()])) for f in ('an','aus')}
LFb={f:[str(feats(i['label'])[f]) for i in Lf] for f in m3core.FAMS}
for fam in ('an','aus'):
    for t in (0.6,0.7,0.8,0.9):
        ok=0
        for _ in range(200):
            L2={k:list(v) for k,v in LFb.items()}
            for j,v in enumerate(imgF[fpk]):
                if v and rng.random()<t: L2[fam][j]=TGT[fam][v]
            ok+=min(1,len(tests)*m3core.run(imgF,L2,[i['page'] for i in Lf],rng,nperm=400)['p_gesamt'])<0.005
        pk[f'{fam}_{t}']=ok/200; print('PK',fam,t,ok/200,flush=True)
res['positivkontrolle']=dict(merkmal=fpk,**pk)
nq=min(pk['an_0.7'],pk['aus_0.7'])
res['urteil']='ja' if p<0.005 else ('nein' if nq>=0.8 else 'nicht entscheidbar')
res['items']=items
save('m3b.json',res); print(json.dumps({k:v for k,v in res.items() if k!='items'},ensure_ascii=False,indent=1)[:4000])
