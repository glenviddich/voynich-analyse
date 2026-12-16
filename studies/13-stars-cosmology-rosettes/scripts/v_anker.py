"""Nachprüfung A1 mit lokaler Verankerung (PLAN2_ZUORDNUNG.md, Nachtrag). Ohne Textinhalt; ZL nur für Anker (Absatzanfang-Sterne)
und Zeilenzahl. Ergebnis daten/v_anker.json: je Stern ZL-Zeile, Bild-Zeile, zwischen ja/nein; Gültigkeit; V1; V2."""
import os,sys,json
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lage2,q20
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
B=json.load(open(os.path.join(D,'sternband.json'))); B.update(json.load(open(os.path.join(D,'sternband_manuell.json'))))
RAUS={'f112v','f103r','f112r','f114r'}
R=q20.load(); STARS=[]
for pg,b in sorted(B.items()):
    if pg in RAUS: continue
    L=[r for r in R if r['page']==pg]; zs=[i for i,r in enumerate(L) if r['star']]
    g=lage2.load(pg); H,W=g.shape
    S=[s['yc'] for s in lage2.starpeaks(g,b['x0'],b['x1'],int(H*0.07),int(H*0.92))]
    if len(S)!=len(zs): print('Sternzahl weicht ab',pg); continue
    tx=b['x1']+120; ly=np.array(lage2.lines(g,tx,min(W-1,tx+400),int(H*0.03),int(H*0.95))[0]); sp=float(np.median(np.diff(ly)))
    near=lambda y: int(np.argmin(np.abs(ly-y)))
    def amb(y):
        d=np.sort(np.abs(ly-y)); return bool(d[1]-d[0]<0.2*sp)
    anchors=[(y,zi) for y,zi in zip(S,zs) if L[zi]['par_start']]
    for y,zi in zip(S,zs):
        cand=[(abs(ya-y),ya,za) for ya,za in anchors if not (ya==y and za==zi)]
        if not cand: continue
        _,ya,za=min(cand)
        v1=near(y)-near(ya); v2=int(round((y-ya)/sp)); img=za+v1
        STARS.append(dict(page=pg,zl=zi,bild=img,zwischen=amb(y) or v1!=v2,par_start=L[zi]['par_start'],anker_abstand=int(abs(zi-za))))
res={}
ps=[s for s in STARS if s['par_start'] and not s['zwischen']]
res['gueltigkeit']=dict(n=len(ps),gleich=sum(s['zl']==s['bild'] for s in ps),anteil=float(np.mean([s['zl']==s['bild'] for s in ps])),
                        n_zwischen=sum(1 for s in STARS if s['par_start'] and s['zwischen']))
mid=[s for s in STARS if not s['par_start']]
res['mitte']=dict(n=len(mid),zwischen=sum(s['zwischen'] for s in mid),eindeutig_gleich=sum(1 for s in mid if not s['zwischen'] and s['zl']==s['bild']),
                  eindeutig_anders=sum(1 for s in mid if not s['zwischen'] and s['zl']!=s['bild']))
res['sterne']=STARS; res['seiten']=sorted({s['page'] for s in STARS})
json.dump(res,open(os.path.join(D,'v_anker.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in res.items() if k!='sterne'},indent=1))
