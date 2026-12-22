"""Erkundung nach der Hauptrechnung: Was laesst das Vollmodell uebrig? Erste zwei Glyphen, beobachtet gegen Modell (z grob nach Poisson)."""
import zmod,mcore as mc,numpy as np
from collections import Counter
for H in '123':
    T=zmod.text(H); d,voc,B=zmod.bau(T); innen=[T[i]['w'][j] for i,j in B]; M=set(mc.main_lines(T)); rng=np.random.default_rng(3)
    F=[(x['w'][0],x['page']) for i,x in enumerate(T) if x['pos']>=1 and not x['unclear0']]; ix={t:i for i,t in enumerate(voc.t)}
    D=d([w for w,_ in F],[p for _,p in F]); g=np.array([ix[w[0]] for w,_ in F]); P=zmod.fit(D,g,len(voc.t),'SAR'); n=len(F)
    f=lambda W:Counter('.'.join(w[:2]) for w in W); o=f([w for w,_ in F]); e=f(zmod.zieh(P,innen,voc,40000,rng)); i0=f(innen)
    R=[]
    for k in set(o)|set(e): x=e[k]*n/40000; R.append(((o[k]-x)/np.sqrt(x+1),k,o[k],round(x,1),round(i0[k]*n/len(innen),1)))
    R.sort(); print('Hand',H,'n',n,'(Folge, beobachtet, Modell, innen)\n  zu viel',[r[1:] for r in R[::-1][:14]],'\n  zu wenig',[r[1:] for r in R[:10]])
