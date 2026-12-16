"""Nachprüfung A1 (PLAN2_ZUORDNUNG.md): Stern → Zeile aus dem Scan, ohne Text.
Sternband: daten/sternband.json, überschrieben durch daten/sternband_manuell.json (Seiten mit falschem Auto-Band).
Zeilen: Tintenprofil im Band [Sternband-Ende+120, +520] (halbe Aufl.), Spitzen Mindestabstand 18 px."""
import os,sys,json
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lage2,q20
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
B=json.load(open(os.path.join(D,'sternband.json'))); B.update(json.load(open(os.path.join(D,'sternband_manuell.json'))))
AUSGESCHLOSSEN={'f112v'}   # Band zeigt nur Falz, keine Sterne (Sichtprüfung Kontaktbogen)
R=q20.load(); out={}
for pg,b in sorted(B.items()):
    L=[r for r in R if r['page']==pg]; zs=[i for i,r in enumerate(L) if r['star']]
    g=lage2.load(pg); H,W=g.shape
    S=[s['yc'] for s in lage2.starpeaks(g,b['x0'],b['x1'],int(H*0.07),int(H*0.92))]
    tx=b['x1']+120; ly,_=lage2.lines(g,tx,min(W-1,tx+400),int(H*0.03),int(H*0.95))
    ok=(pg not in AUSGESCHLOSSEN) and len(S)==len(zs) and len(ly)==len(L)
    rec=dict(n_zeilen_bild=len(ly),n_zeilen_zl=len(L),n_sterne_bild=len(S),n_sterne_zl=len(zs),nutzbar=ok)
    if ok:
        sp=np.median(np.diff(ly)); ass=[]
        for s,zi in zip(S,zs):
            d=np.abs(np.array(ly)-s); o=np.argsort(d); amb=bool(d[o[1]]-d[o[0]]<0.2*sp)
            ass.append(dict(zl=int(zi),bild=int(o[0]),zweite=int(o[1]),zwischen=amb,y=float(s)))
        rec['zuordnung']=ass
    out[pg]=rec; print(pg,rec['n_zeilen_bild'],rec['n_zeilen_zl'],rec['n_sterne_bild'],rec['n_sterne_zl'],ok)
json.dump(out,open(os.path.join(D,'v_zuordnung.json'),'w'),indent=1)
