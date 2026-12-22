import random,csv,json
from PIL import Image,ImageDraw
rows=[l.split(',')[0] for l in open('../../09-herbal-plant-identification/data/bildkodierung.csv').read().splitlines()[1:]]
P=[p[1:] for p in rows if p not in('f94v','f95r1','f95r2')]
random.seed(1721)
for name,(a,b),cols,rowsn,w in(('R',(.52,1),5,3,390),('O',(0,.72),5,2,390)):
    o=P[:];random.shuffle(o);json.dump(o,open(f'key_{name}.json','w'))
    n=cols*rowsn
    for s in range(0,len(o),n):
        ims=[]
        for p in o[s:s+n]:
            im=Image.open(f'img/{p}.jpg').convert('RGB');W,H=im.size
            c=im.crop((0,int(a*H),W,int(b*H)));ims.append(c.resize((w,int(c.height*w/W))))
        h=max(i.height for i in ims);S=Image.new('RGB',(cols*w,rowsn*h))
        d=ImageDraw.Draw(S)
        for k,i in enumerate(ims):
            x,y=(k%cols)*w,(k//cols)*h;S.paste(i,(x,y));d.rectangle((x,y,x+44,y+20),fill='white');d.text((x+4,y+3),f'{s+k}',fill='red',font_size=16)
        S.save(f'sheets/{name}{s//n:02d}.jpg',quality=88)
    print(name,len(o),h)
