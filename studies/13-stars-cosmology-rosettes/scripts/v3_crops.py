"""V3: Ausschnitte für blinden Kodierer (Stern + Zeilenanfänge, rote gestrichelte Linie auf Sternhöhe).
Alle Sterne mitten im Absatz (Seiten mit stimmender Sternzahl) + gleich viele zufällige Absatzanfang-Sterne. Anonymisiert."""
import os,sys,json,random,shutil
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lage2,q20
SC=os.environ['WB_SCANS']; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); OUT=sys.argv[1]
B=json.load(open(os.path.join(D,'sternband.json'))); B.update(json.load(open(os.path.join(D,'sternband_manuell.json'))))
RAUS={'f112v','f103r','f112r','f114r'}
R=q20.load(); mid=[];par=[]
for pg,b in sorted(B.items()):
    if pg in RAUS: continue
    L=[r for r in R if r['page']==pg]; zs=[i for i,r in enumerate(L) if r['star']]
    g=lage2.load(pg); H,W=g.shape
    S=[s['yc'] for s in lage2.starpeaks(g,b['x0'],b['x1'],int(H*0.07),int(H*0.92))]
    if len(S)!=len(zs): continue
    for y,zi in zip(S,zs):
        it=dict(page=pg,zl=zi,n=L[zi]['n'],y=y,x0=b['x0'],x1=b['x1'])
        (par if L[zi]['par_start'] else mid).append(it)
rnd=random.Random(20261216); par=rnd.sample(par,len(mid)); items=mid+par; rnd.shuffle(items)
ids=rnd.sample(range(10000,99999),len(items)); os.makedirs(OUT,exist_ok=True); key={}
cache={}
for it,i in zip(items,ids):
    pg=it['page']
    if pg not in cache: cache={pg:Image.open(os.path.join(SC,pg+'_full.jpg')).convert('RGB')}
    im=cache[pg]; y=int(2*it['y']); xa=2*it['x0']-40; xb=2*it['x1']+560
    c=im.crop((xa,y-150,xb,y+150)).copy(); d=ImageDraw.Draw(c)
    for x in range(0,c.size[0],14): d.line([(x,150),(x+7,150)],fill=(255,0,0),width=2)
    c=c.resize((int(c.size[0]*1.4),int(c.size[1]*1.4))); c.save(os.path.join(OUT,f'Z{i}.png'))
    key[f'Z{i}']=dict(page=pg,n=it['n'],zl_index=it['zl'],typ='mitte' if it in mid else 'anfang')
json.dump(key,open(os.path.join(D,'v3_schluessel.json'),'w'),indent=1)
open(os.path.join(OUT,'LISTE.txt'),'w').write('\n'.join(k for k in key)+'\n')
print(len(mid),len(par))
