import numpy as np,json,math,sys
from PIL import Image
G=json.load(open('geo.json'))
def profile(page,band,r0=None,r1=None,step=0.5):
    g=G[page]; a,b=g['bands'][band]; a=r0 or a; b=r1 or b
    im=np.asarray(Image.open(f"full/{g['canvas']}.jpg").convert('L'),dtype=float)
    cx,cy=g['c']; th=np.radians(np.arange(0,360,step)); rs=np.arange(a,b,6)
    X=(cx+rs[None,:]*np.sin(th[:,None])).astype(int); Y=(cy-rs[None,:]*np.cos(th[:,None])).astype(int)
    X=X.clip(0,im.shape[1]-1); Y=Y.clip(0,im.shape[0]-1)
    v=im[Y,X]; bg=np.median(v); ink=(v<bg-35).mean(1)
    k=np.ones(9)/9; s=np.convolve(np.r_[ink[-4:],ink,ink[:4]],k,'valid')
    return np.arange(0,360,step),s
if __name__=='__main__':
    p,b=sys.argv[1],sys.argv[2]
    t,s=profile(p,b)
    pk=[i for i in range(len(s)) if s[i]==max(s[(i-12)%len(s)] if False else s[max(0,i-12):i+13]) and s[i]>np.percentile(s,40)]
    for i in pk: m=t[i]*2; print('%02d:%02d %.3f'%(m//60,m%60,s[i]))
