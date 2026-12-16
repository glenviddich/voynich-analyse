"""M3a (★): Tierkreis, Bildmerkmal gegen Label. Quellen: Stolfi-Tabellen (daten/zodiac_nymphen.csv) und Scan-Kodierung (daten/zodiac_scan.csv, blind).
Zulassung je Merkmal: Cohens Kappa >= 0,7 zwischen beiden Quellen UND Variation innerhalb der Seite auf >= 3 Seiten.
Werte: Stolfi wo vorhanden, sonst Scan. Merkmale ohne Stolfi-Gegenstück (blick, kleid, zuber, krone) haben keine Zweitquelle -> nicht zulassungsfähig,
nur beschreibend berichtet. Schicht: Seite x Ring x Ringhälfte (Uhr < 06:00 = rechte Hälfte, sonst linke). 5000 Permutationen.
Erfolg: Gesamt-p < 0,005 UND gleiche Richtung in beiden Hälften (Fische-Krebs / Löwe-Schütze).
Positivkontrolle: Label-Anlaut bzw. -Auslaut mit Treue t (0,6/0,7/0,8/0,9) auf eine dem Merkmalswert zugeordnete VORHANDENE Kategorie gesetzt, 200 Läufe x 400 Permutationen."""
import csv, numpy as np
from bcommon import *
from kappa import kappa
import m3core
rng=np.random.default_rng(SEED)
Z=list(csv.DictReader(open(os.path.join(OUT,'zodiac_nymphen.csv'))))
S={r['id']:r for r in csv.DictReader(open(os.path.join(OUT,'zodiac_scan.csv')))}
Z=[z for z in Z if z['band']!='central']
def st_schweif(z):
    if z['st_tail'] in ('yes','no'): return 'j' if z['st_tail']=='yes' else 'n'
    r=z['st_rays']
    if not r: return ''
    if r.endswith('t'): return 'j'
    if re.fullmatch(r'\d+',r): return 'n'
    return ''
def st_strahlen(z):
    m=re.match(r'(\d+)',z['st_rays']); return m.group(1) if m and not z['st_rays'].startswith('?') else ''
def st_brueste(z): return {'yes':'j','no':'n'}.get(z['st_brst'],'')
def st_hand(z):
    h=z['st_hand'].rstrip('?')
    if h in ('hip','waist','belly','ribs'): return 'H'
    if h in ('butt','back'): return 'G'
    if re.fullmatch(r'\d\d:\d\d',h): return 'A'
    if h=='tub': return 'Z'
    return ''
def bin_str(v): 
    try: return '<=7' if int(v)<=7 else '>=8'
    except: return ''
rows=[]
for z in Z:
    s=S.get(f"{z['page']}.{z['n']}",{})
    clk=z['clock'] or '00:00'; h=int(clk[:2])%12
    rows.append(dict(id=f"{z['page']}.{z['n']}",page=z['page'],ring=z['ring_ord'],half=0 if h<6 else 1,label=z['label'],
        schweif=(st_schweif(z),s.get('schweif','')),strahlen=(bin_str(st_strahlen(z)),bin_str(s.get('strahlen',''))),
        brueste=(st_brueste(z),s.get('brueste','')),hand=(st_hand(z),s.get('hand','')),
        blick=('',s.get('blick','')),kleid=('',s.get('kleid','')),zuber=('',s.get('zuber','')),krone=('',s.get('krone',''))))
FE=['schweif','strahlen','brueste','hand','blick','kleid','zuber','krone']
res={'n':len(rows),'merkmale':{}}
admitted=[]
for f in FE:
    a=[r[f][0] for r in rows]; b=[r[f][1] for r in rows]
    k,n=kappa(a,b)
    val=[x if x not in ('','?') else (y if y not in ('','?') else '') for x,y in zip(a,b)]
    var=sum(1 for p in {r['page'] for r in rows} if len({v for v,r in zip(val,rows) if r['page']==p and v})>=2)
    ok=(k is not None and k>=0.7 and var>=3)
    res['merkmale'][f]=dict(kappa=k,n_beide=n,seiten_mit_variation=var,verteilung=dict(Counter(val)),zugelassen=ok)
    if ok: admitted.append(f)
    for r,v in zip(rows,val): r[f+'_v']=v
print(json.dumps(res['merkmale'],ensure_ascii=False,indent=1))
LF={fam:[str(feats(r['label'])[fam]) for r in rows] for fam in m3core.FAMS}
strata=[(r['page'],r['ring'],r['half']) for r in rows]
res['zugelassen']=admitted
if admitted:
    img={f:[r[f+'_v'] or None for r in rows] for f in admitted}
    out=m3core.run(img,LF,strata,rng,nperm=5000)
    b=out['bestes']; first=('f70v2','f70v1','f71r','f71v','f72r1','f72r2','f72r3')
    half=[0 if r['page'] in first else 1 for r in rows]
    d,nk=m3core.direction(img[b['bild']],LF[b['label']],half)
    out['richtung_haelften']=dict(korrelation=d,zellen=nk)
    res['test']=out
    # Positivkontrolle: häufigstes zugelassenes Merkmal, Anlaut und Auslaut
    fpk=max(admitted,key=lambda f:sum(1 for r in rows if r[f+'_v']))
    vals=sorted({r[fpk+'_v'] for r in rows if r[fpk+'_v']}); TGT={f:dict(zip(vals,[c for c,_ in Counter(LF[f]).most_common()])) for f in ('an','aus')}
    pk={}
    for fam in ('an','aus'):
        for t in (0.6,0.7,0.8,0.9):
            ok=0
            for _ in range(200):
                L2={k:list(v) for k,v in LF.items()}
                for i,r in enumerate(rows):
                    v=r[fpk+'_v']
                    if v and rng.random()<t: L2[fam][i]=TGT[fam][v]
                o=m3core.run(img,L2,strata,rng,nperm=400)
                ok+=o['p_gesamt']<0.005
            pk[f'{fam}_{t}']=ok/200; print('PK',fam,t,ok/200,flush=True)
    res['positivkontrolle']=dict(merkmal=fpk,**pk)
    nq=min(pk['an_0.7'],pk['aus_0.7'])
    erfolg=out['p_gesamt']<0.005 and (d is None or d>0)
    res['urteil']='ja' if erfolg else ('nein' if nq>=0.8 else 'nicht entscheidbar')
else:
    res['urteil']='nicht entscheidbar (kein Merkmal zugelassen)'
# beschreibend: nicht zulassungsfähige Merkmale (nur Scan) mit gleicher Statistik, als Erkundung
desc={f:[r[f+'_v'] or None for r in rows] for f in FE if f not in admitted}
res['erkundung_nicht_zugelassen']=m3core.run(desc,LF,strata,rng,nperm=2000)
# Erkundungs-Positivkontrolle (nur Information): Merkmal schweif (zusammengeführt), Auslaut, 100 Läufe x 400 Perm.
if not admitted:
    vals=sorted({v for v in desc['schweif'] if v}); TGT={'aus':dict(zip(vals,[c for c,_ in Counter(LF['aus']).most_common()]))}
    epk={}
    for t in (0.7,0.9):
        ok=0
        for _ in range(100):
            L2={k:list(v) for k,v in LF.items()}
            for i,v in enumerate(desc['schweif']):
                if v and rng.random()<t: L2['aus'][i]=TGT['aus'][v]
            ok+=m3core.run(desc,L2,strata,rng,nperm=400)['p_gesamt']<0.005
        epk[str(t)]=ok/100; print('EPK',t,ok/100,flush=True)
    res['erkundung_positivkontrolle_schweif_aus']=epk
save('m3a.json',res); print(json.dumps({k:v for k,v in res.items() if k not in('merkmale',)},ensure_ascii=False,indent=1)[:3000])
