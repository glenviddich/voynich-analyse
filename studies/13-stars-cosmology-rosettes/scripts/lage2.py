"""Sterne und Zeilen im Scan (halbe Auflösung). Bänder je Seite aus bänder.json: [stern_x0, stern_x1, text_x0, text_x1] (halbe Aufl.).
Sterne = zusammenhängende Zeilenbereiche mit Tinte im Sternband (Lücke >= 6 px trennt), Mitte = Schwerpunkt.
Zeilen = Spitzen des geglätteten Zeilenprofils im Textband (Mindestabstand 18 px)."""
import os,sys,json
import numpy as np
from PIL import Image
SC=os.environ.get('WB_SCANS','.')
def load(pg):
    im=Image.open(os.path.join(SC,pg+'_full.jpg')).convert('L'); im=im.resize((im.size[0]//2,im.size[1]//2))
    return np.asarray(im).astype(float)
def inkmask(g,x0,x1):
    b=g[:,x0:x1]; par=np.percentile(b,80); return b<par-50
def stars(g,x0,x1,y0=0,y1=None,gap=6,minh=15):
    m=inkmask(g,x0,x1)[y0:y1]; prof=m.sum(1)>=2
    out=[];s=None;last=-99
    for y,v in enumerate(prof):
        if v:
            if s is None or y-last>gap:
                if s is not None: out.append((s,last))
                s=y
            last=y
    if s is not None: out.append((s,last))
    res=[]
    for a,b in out:
        if b-a<minh: continue
        w=m[a:b+1].sum(1); yc=float((np.arange(a,b+1)*w).sum()/w.sum())
        res.append(dict(y0=a+y0,y1=b+y0,yc=yc+y0,mass=int(w.sum())))
    return res
def starpeaks(g,x0,x1,y0=0,y1=None,mind=38,k=15,frac=0.35):
    """Sternkörper = Spitzen der geglätteten Tintenbreite im Sternband (Schweife sind schmal)."""
    m=inkmask(g,x0,x1)[y0:y1]; p=np.convolve(m.sum(1).astype(float),np.ones(k)/k,'same')
    thr=frac*np.percentile(p,99); pk=[]
    for y in range(1,len(p)-1):
        if p[y]>=thr and p[y]==p[max(0,y-mind//2):y+mind//2+1].max():
            if pk and y-pk[-1]<mind:
                if p[y]>p[pk[-1]]: pk[-1]=y
            else: pk.append(y)
    return [dict(yc=float(y+y0),h=float(p[y])) for y in pk]
def lines(g,x0,x1,y0=0,y1=None,mind=18):
    m=inkmask(g,x0,x1)[y0:y1]; p=np.convolve(m.mean(1),np.ones(9)/9,'same')
    thr=np.percentile(p,55); pk=[]
    for y in range(1,len(p)-1):
        if p[y]>=thr and p[y]==p[max(0,y-mind//2):y+mind//2+1].max():
            if pk and y-pk[-1]<mind:
                if p[y]>p[pk[-1]]: pk[-1]=y
            else: pk.append(y)
    return [y+y0 for y in pk],p
if __name__=='__main__':
    B=json.load(open(sys.argv[1])); 
    for pg in sys.argv[2:]:
        g=load(pg); b=B[pg]
        S=stars(g,b[0],b[1],b[4] if len(b)>4 else 0,b[5] if len(b)>5 else None); L,_=lines(g,b[2],b[3],b[4] if len(b)>4 else 0,b[5] if len(b)>5 else None)
        print(pg,'Sterne',len(S),[round(s['yc']) for s in S]); print('  Zeilen',len(L),L)
