"""Erzeugt je Nymphe einen gedrehten Ausschnitt (Außenseite oben) aus dem Vollscan. Position: manuelle Angabe > Stolfi-Platz (gleiches Band) > ZL-Uhrzeit."""
import math,json,csv,os,sys
from PIL import Image,ImageDraw
G=json.load(open('geo.json')); MAN=json.load(open('manual_pos.json'))
rows=list(csv.DictReader(open('../../08-zodiac-figure-coding/data/nymphen_v2.csv')))
os.makedirs('crops',exist_ok=True)
def ang(c): h,m=map(int,c.split(':')); return ((h%12)*60+m)/2
cache={}; pos={}
import numpy as np
from prof import profile
PK={}
def peaks(page,band):
    if (page,band) not in PK:
        t,s_=profile(page,band); n=len(s_); thr=np.percentile(s_,40); out=[]
        for i in range(n):
            w=[s_[(i+j)%n] for j in range(-12,13)]
            if s_[i]>=max(w) and s_[i]>thr and (not out or (t[i]-out[-1])>4): out.append(t[i])
        PK[(page,band)]=out
    return PK[(page,band)]
def snap(page,band,t0):
    P=peaks(page,band); 
    if not P: return t0,None
    d=[min(abs(p-t0),360-abs(p-t0)) for p in P]; i=int(np.argmin(d))
    return (P[i],d[i]) if d[i]<=10 else (t0,None)
RAD=json.load(open('fix_rad.json')) if os.path.exists('fix_rad.json') else {}
FIX=json.load(open('fix_deg.json')) if os.path.exists('fix_deg.json') else {}
PRE={}
for r in rows:
    rid=f"{r['page']}.{r['n']}"
    if rid in MAN: c=MAN[rid]; src='manuell'
    elif r['st_place']: c=r['st_place']; src='stolfi'
    else: c=r['clock']; src='zl'
    t0=ang(c); t,dd=snap(r['page'],r['band'],t0) if src!='manuell' else (t0,None)
    PRE[rid]=[r,c,src,t0,t,dd]
# Kollisionen: gleiche Spitze im selben Band -> der mit größerem Abstand nimmt die nächste freie Spitze auf seiner Seite
import collections
grp=collections.defaultdict(list)
for rid,v in PRE.items(): grp[(v[0]['page'],v[0]['band'],v[4])].append(rid)
for (pg,bd,t),ids in grp.items():
    if len(ids)<2 or ids[0] in MAN: continue
    ids.sort(key=lambda k:-abs(PRE[k][3]-t)); k=ids[0]; t0=PRE[k][3]
    used={v[4] for v in PRE.values() if v[0]['page']==pg and v[0]['band']==bd}
    side=1 if ((t0-t+180)%360-180)>0 else -1
    cand=[p for p in peaks(pg,bd) if p not in used and 0<side*((p-t+180)%360-180)<=12]
    if cand: PRE[k][4]=min(cand,key=lambda p:abs((p-t+180)%360-180)); PRE[k][5]='kollision'
for rid,(r,c,src,t0,t,dd) in PRE.items():
    if rid in FIX: t=FIX[rid]; dd='fix'
    g=G[r['page']]; a,b=g['bands'][r['band']]; rr=g.get('rmid',{}).get(r['band'],(a+b)/2)
    nb=sum(1 for x in rows if x['page']==r['page'] and x['band']==r['band'])
    hh=int(1.3*(b-a)); ww=int(min(hh,max(0.75*(b-a),1.25*2*math.pi*rr/nb)))
    if rid in RAD: rr=RAD[rid]
    if g['canvas'] not in cache: cache[g['canvas']]=Image.open(f"full/{g['canvas']}.jpg")
    im=cache[g['canvas']]; cx,cy=g['c']
    px=cx+rr*math.sin(math.radians(t)); py=cy-rr*math.cos(math.radians(t))
    big=int(max(hh,ww)*1.5)
    sub=im.crop((int(px-big/2),int(py-big/2),int(px+big/2),int(py+big/2))).rotate(t,resample=Image.BICUBIC,fillcolor=(40,40,40))
    sub=sub.crop(((big-ww)//2,(big-hh)//2,(big-ww)//2+ww,(big-hh)//2+hh))
    m=30; out=Image.new('RGB',(ww+2*m,hh+2*m),(255,255,255)); out.paste(sub,(m,m)); d=ImageDraw.Draw(out)
    W,H=ww+2*m,hh+2*m
    for y0,y1 in ((0,m-4),(H,H-m+4)): d.polygon([(W/2-18,y0),(W/2+18,y0),(W/2,y1)],fill=(220,0,0))
    for x0,x1 in ((0,m-4),(W,W-m+4)): d.polygon([(x0,H/2-18),(x0,H/2+18),(x1,H/2)],fill=(220,0,0))
    out.save(f'crops/{rid}.jpg',quality=92); pos[rid]=dict(uhr=c,grad=round(t,1),snap=dd,quelle=src,radius=rr,breite=ww,hoehe=hh)
json.dump(pos,open('crop_pos.json','w'),indent=0)
print(len(pos))
