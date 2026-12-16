"""Stern-Ausschnitte aus Vollscans (volle Aufl.) nach daten/sternband.json. Name <seite>_<k>.png (k = Bildreihenfolge oben->unten, ab 1).
Kontaktbögen zur Sichtprüfung in WB_TMP."""
import os,sys,json
from PIL import Image,ImageDraw
SC=os.environ['WB_SCANS']; TMP=os.environ.get('WB_TMP','/tmp'); OUTD=sys.argv[1]
B=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','sternband.json')))
os.makedirs(OUTD,exist_ok=True)
for pg,b in B.items():
    im=Image.open(os.path.join(SC,pg+'_full.jpg')).convert('RGB'); cx=(b['x0']+b['x1'])  # volle Aufl. = 2*halbe Mitte
    tiles=[]
    for k,y in enumerate(b['y']):
        c=im.crop((cx-80,2*y-80,cx+80,2*y+80)); c.save(os.path.join(OUTD,f'{pg}_{k+1}.png')); tiles.append(c)
    sheet=Image.new('RGB',(160*len(tiles),180),'white'); d=ImageDraw.Draw(sheet)
    for i,t in enumerate(tiles): sheet.paste(t,(160*i,20)); d.text((160*i+5,3),f'{pg} {i+1}',fill=(255,0,0))
    sheet.save(os.path.join(TMP,f'sheet_{pg}.jpg'))
