"""Steht das Zeichen X am Zeilenende, wenn die Zeile voll ist? d = mittlere Zeilenbreite (Glyphen ohne letztes Wort, relativ zum Seitenmedian, Laenge des letzten Worts herausgerechnet) mit X minus ohne X,
nur Zeilen >= 70 % des Seitenmedians; p aus Vertauschen innerhalb der Seite. Einseitig in beide Richtungen angegeben."""
import numpy as np,json,sys
from collections import defaultdict
def test(Z,S,gl,Xs,nn=2000,seed=1):
    rng=np.random.default_rng(seed); by=defaultdict(list)
    for z,s in zip(Z,S):
        if len(z)>=3: by[s].append((sum(len(gl(w)) for w in z[:-1])+len(z)-1,gl(z[-1])[-1] in Xs,len(gl(z[-1]))))
    b=[];x=[];sid=[];wl=[];k=0
    for s,L in by.items():
        md=np.median([l for l,*_ in L]); L=[(l/md,e,min(n,9)) for l,e,n in L if l>=.7*md]
        if len(L)<4: continue
        for l,e,n in L: b.append(l);x.append(e);sid.append(k);wl.append(n)
        k+=1
    b=np.array(b);x=np.array(x,bool);sid=np.array(sid)
    if x.sum()<10: return None
    # Seitenmittel abziehen
    m=np.bincount(sid,b)/np.bincount(sid); b=b-m[sid]
    # Laenge des letzten Worts herausrechnen (kurze Woerter passen auch auf volle Zeilen)
    wl=np.array(wl); q=np.bincount(wl,b)/np.maximum(1,np.bincount(wl)); b=b-q[wl]
    f=lambda x:b[x].mean()-b[~x].mean()
    d=f(x); srt=np.argsort(sid,kind='stable'); nul=[]
    for _ in range(nn):
        y=x[np.lexsort((rng.random(len(x)),sid))]; w=np.empty_like(x); w[srt]=y; nul.append(f(w))
    nul=np.array(nul); return dict(n=int(x.sum()),d=float(d),z=float((d-nul.mean())/nul.std()),p_mehr=float((1+(nul>=d).sum())/(nn+1)),p_wen=float((1+(nul<=d).sum())/(nn+1)))
if __name__=='__main__':
    import hss,unicodedata
    R=hss.laden(); KZ=set('ꝭɖꝰ᷑ꝯꝑ'); zz=[]
    for k,v in R.items():
        if not k.endswith('/ab'): continue
        Z=[x['ws'] for x in v['zeilen']];S=[x['p'] for x in v['zeilen']]
        Xs={hss.glyphen(w)[-1] for z in Z for w in z}; Xs={x for x in Xs if x in KZ or any(unicodedata.combining(c) and c not in '\u0308\u030a' for c in x)}
        r=test(Z,S,hss.glyphen,Xs)
        if r: print(k,'n %d d %+.3f z %.1f'%(r['n'],r['d'],r['z'])); zz.append((k,r))
    print('Mittel z',np.mean([r['z'] for _,r in zz]),'positiv',sum(r['d']>0 for _,r in zz),'/',len(zz),'z>1.64:',sum(r['z']>1.64 for _,r in zz),'z<-1.64:',sum(r['z']<-1.64 for _,r in zz))
    json.dump(zz,open(sys.argv[1],'w'),indent=1)
