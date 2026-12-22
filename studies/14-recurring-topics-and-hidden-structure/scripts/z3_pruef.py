"""Bestaetigung Nachtrag 2 an unberuehrten Zeilen. Env wie z2_ain.py."""
import json,sys,os,numpy as np, zz, q_quoten as q
from concurrent.futures import ProcessPoolExecutor as X
T=zz.TOK
def hold(): return [(d['page'],[T.findall(w) for w in d['ws']]) for d in zz.lines() if (d['pos']<1 or d['last'] or d['gap']) and len(d['ws'])>=5]
def run(a):
    name,lines,nn=a; rng=np.random.default_rng(9); W=[w for _,ws in lines for w in ws[1:-1]]; L=np.array([i for i,(_,ws) in enumerate(lines) for w in ws[1:-1]]); P=[lines[i][0] for i in L]
    adj=L[1:]==L[:-1]; wid=np.unique([''.join(w) for w in W],return_inverse=True)[1]; e=np.array([w[-1]=='n' for w in W]); c=np.array([w[0]=='ch' for w in W]); out={'n_woerter':len(W),'n_-n':int(e.sum())}
    for lab,v,keys in(('-n',e,(P,[p+w[0] for p,w in zip(P,W)])),('ch-',c,(P,[p+w[-1] for p,w in zip(P,W)]))):
        for kn,key in zip(('seite','seite+glyph'),keys):
            s=np.unique(key,return_inverse=True)[1]; q0=np.argsort(s,kind='stable')
            f=lambda v,i:((v[1:]&v[:-1]&adj).sum(),(v[1:]&v[:-1]&adj&(i[1:]!=i[:-1])).sum())
            o=np.array(f(v,wid)); nul=[]
            for _ in range(nn):
                a=np.lexsort((rng.random(len(s)),s)); y=v.copy();y[q0]=v[a];i=wid.copy();i[q0]=wid[a]; nul.append(f(y,i))
            nul=np.array(nul); out[lab+'|'+kn]=[dict(o=int(o[j]),oe=float(o[j]/nul[:,j].mean()),z=float((o[j]-nul[:,j].mean())/nul[:,j].std()),p=float((1+(nul[:,j]<=o[j]).sum())/(nn+1))) for j in(0,1)]
    return name,out
if __name__=='__main__':
    import z2_ain; V=q.voy(); J=[('PRUEF',hold(),4000),('Fundmenge',V,4000)]+[(f'{g}:{s}',z2_ain.gen(g,100*s,V),150) for g in('D','H5') for s in range(1,11)]
    R={}
    with X(3) as ex:
        for n,o in ex.map(run,J):
            R[n]=o; print(n,{k:([tuple(round(x,4) for x in d.values()) for d in v] if isinstance(v,list) else v) for k,v in o.items()} if ':' not in n else (n,round(o['-n|seite+glyph'][0]['oe'],2),round(o['ch-|seite+glyph'][0]['oe'],2)),flush=True)
    json.dump(R,open('../data/z3.json','w'),indent=1)
