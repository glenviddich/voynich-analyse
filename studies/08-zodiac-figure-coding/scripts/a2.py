import json,csv,math,random
from PIL import Image,ImageDraw,ImageFont
G=json.load(open('geo.json')); P=json.load(open('crop_pos.json'))
R=list(csv.DictReader(open('../../08-zodiac-figure-coding/data/nymphen_v2.csv')))
rng=random.Random(20261124); pages=list(dict.fromkeys(r['page'] for r in R)); S=[]
for pg in pages: S+=rng.sample([r['id'] for r in R if r['page']==pg],3)
json.dump(S,open('a2_sample.json','w'))
byid={r['id']:r for r in R}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
ims=[]
for k in S:
    r=byid[k]; v=P[k]; g=G[r['page']]; im=Image.open(f"full/{g['canvas']}.jpg"); cx,cy=g['c']
    t=v['grad']; rr=v['radius']; ww=v['breite']*3; hh=int(v['hoehe']*1.5)
    px=cx+rr*math.sin(math.radians(t)); py=cy-rr*math.cos(math.radians(t)); big=int(max(ww,hh)*1.5)
    sub=im.crop((int(px-big/2),int(py-big/2),int(px+big/2),int(py+big/2))).rotate(t,resample=Image.BICUBIC,fillcolor=(40,40,40))
    sub=sub.crop(((big-ww)//2,(big-hh)//2,(big-ww)//2+ww,(big-hh)//2+hh)); d=ImageDraw.Draw(sub)
    x0=(ww-v['breite'])//2; y0=(hh-v['hoehe'])//2; d.rectangle([x0,y0,x0+v['breite'],y0+v['hoehe']],outline=(0,200,0),width=6)
    band=[x for x in R if x['page']==r['page'] and x['band']==r['band']]; i=band.index(r)
    nb=[band[(i-1)%len(band)],r,band[(i+1)%len(band)]]
    txt='  |  '.join(f"{x['id']} {x['clock']} {x['label']}" for x in nb)
    sub=sub.resize((1200,int(1200*hh/ww)))
    c=Image.new('RGB',(1200,sub.height+40),(255,255,255)); c.paste(sub,(0,40)); ImageDraw.Draw(c).text((5,5),txt,fill=(0,0,0),font=f)
    ims.append(c)
for j in range(0,len(ims),3):
    grp=ims[j:j+3]; H=sum(x.height for x in grp); C=Image.new('RGB',(1200,H),(255,255,255)); y=0
    for x in grp: C.paste(x,(0,y)); y+=x.height
    C.save(f'a2_{j//3:02d}.jpg',quality=88)
print(S)
