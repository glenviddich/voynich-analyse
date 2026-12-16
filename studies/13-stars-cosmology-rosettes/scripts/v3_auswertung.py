"""V3-Auswertung (PLAN2_ZUORDNUNG.md, Nachtrag 2): Eichung an Absatzanfang-Sternen, V3a Binomialtest, V3b beschreibend."""
import os,sys,json,csv,math
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import q20
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
K=json.load(open(os.path.join(D,'v3_schluessel.json'))); C={r['id']:r for r in csv.DictReader(open(os.path.join(D,'kodierung_zeilen.csv')))}
R=q20.load(); byk={(r['page'],r['n']):r for r in R}
def zlgal(pg,n): w=byk[(pg,n)]['words']; return bool(w) and w[0][:1] in 'ptkf'
rows=[]
for i,k in K.items():
    c=C[i]; rows.append(dict(id=i,**k,lage=c['lage'],gu=c['galgen_unten'],go=c['galgen_oben'],zl_gal=zlgal(k['page'],k['n'])))
an=[r for r in rows if r['typ']=='anfang' and r['gu'] in ('ja','nein')]
eich=dict(n=len(an),kodierer_galgen=sum(r['gu']=='ja' for r in an),zl_galgen=sum(r['zl_gal'] for r in an),
          uebereinstimmung=float(np.mean([(r['gu']=='ja')==r['zl_gal'] for r in an])),lage={l:sum(r['lage']==l for r in rows if r['typ']=='anfang') for l in ('auf','zwischen','unklar')})
mi=[r for r in rows if r['typ']=='mitte']
auf=[r for r in mi if r['lage']=='auf' and r['gu'] in ('ja','nein')]
k=sum(r['gu']=='ja' for r in auf); n=len(auf); p0=0.0443
pbin=sum(math.comb(n,j)*p0**j*(1-p0)**(n-j) for j in range(k,n+1)) if n else None
zw=[r for r in mi if r['lage']=='zwischen']
res=dict(eichung=eich,v3a=dict(n_auf=n,galgen=k,anteil=k/n if n else None,basis=p0,p_einseitig=pbin),
  v3a_zl_auf=dict(zl_galgen=sum(r['zl_gal'] for r in auf),uebereinstimmung=float(np.mean([(r['gu']=='ja')==r['zl_gal'] for r in auf])) if auf else None),
  v3b=dict(n_zwischen=len(zw),unten_galgen=sum(r['gu']=='ja' for r in zw),oben_galgen=sum(r['go']=='ja' for r in zw),zl_galgen=sum(r['zl_gal'] for r in zw)),
  mitte_lage={l:sum(r['lage']==l for r in mi) for l in ('auf','zwischen','unklar')},
  mitte_zl_galgen_alle=sum(r['zl_gal'] for r in mi),
  zl_galgen_faelle=[dict(page=r['page'],n=r['n'],lage=r['lage'],gu=r['gu'],go=r['go']) for r in mi if r['zl_gal']])
json.dump(res,open(os.path.join(D,'v3.json'),'w'),indent=1,default=float); print(json.dumps(res,indent=1,default=float))
