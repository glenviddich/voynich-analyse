"""Test V: kehren FOLGEN wieder? Erkennt Sprache auch durch Chiffren, die Wortgrenzen aufloesen (Naibbe).
Pruefgroesse je Abstand k: Zahl der Wiederholungen des Paars (w_i, w_{i+k}) (gleiche Zeile, ohne Randwoerter) auf Seiten >= 8 auseinander.
Null: innerhalb der Seite nur Woerter mit gleichem ersten UND letzten Glyph getauscht: Wortschatz jeder Seite und die
gesamte Randglyph-Folge bleiben exakt erhalten. Uebrig bleibt nur Reihenfolge-Information im Wortinneren.
Zusaetzlich 'kern': nur Paare zweier verschiedener Woerter (keine Doppelungen). Env wie w_paare.py.
Aufruf: v_folgen.py TEXTLISTE NULLLAEUFE AUSGABE"""
import sys,json,os,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
import w_paare as w, zz
from collections import Counter
PG=w.PG; SET={p['page'] for p in PG}; IDX={p['page']:i for i,p in enumerate(PG)}
LZ=[(IDX[d['page']],len(d['ws'])) for d in zz.lines() if d['page'] in SET]     # Zeilenbau
META={k:np.array([p[k] for p in PG]) for k in('L','H')}
KS=(1,2,3,4,5,6)
def run(a):
    name,nn=a; nm,_,sd=name.partition('#'); t,voy=w.text(nm); rng=np.random.default_rng(int(sd or 1))
    W=[x for p in t for x in p]; page=[];line=[];rand=[]
    for li,(p,n) in enumerate(LZ):
        page+=[p]*n; line+=[li]*n; rand+=[j in(0,n-1) for j in range(n)]
    page=np.array(page);line=np.array(line);rand=np.array(rand); assert len(page)==len(W)
    U=[w.units(x,voy) for x in W]; wid=np.unique(W,return_inverse=True)[1]; nw=wid.max()+1
    ML=int(os.environ.get('V_MINLEN','0'))
    key=np.unique([f'{p}|{r}|{u[0]}|{u[-1]}|{len(u)>=ML}' for p,r,u in zip(page,rand,U)],return_inverse=True)[1]; q0=np.argsort(key,kind='stable')
    ix={}
    for k in KS:
        i=np.arange(len(W)-k); i=i[(line[i]==line[i+k])&~rand[i]&~rand[i+k]]
        ml=int(os.environ.get('V_MINLEN','0'))      # Gegenprobe: Paare mit Kurzwoertern (or, ol, s ...) auslassen
        if ml: ln=np.array([len(u) for u in U]); i=i[(ln[i]>=ml)&(ln[i+k]>=ml)]
        ix[k]=i
    def stat(wid,sel=None):
        o=[]
        for k in KS:
            i=ix[k]
            if sel is not None: i=i[sel[page[i]]]
            a,b=wid[i],wid[i+k]; m=a!=b; c=(a[m].astype(np.int64)*nw+b[m]); p=page[i][m]
            u=np.unique(c*1000+p); c=u//1000;p=u%1000        # je Seite einmal
            _,s,n=np.unique(c,return_index=True,return_counts=True); far=0
            tot=(n*(n-1)//2).sum(); near=0
            for d in range(1,int(n.max()) if len(n) else 1):  # nahe Paare abziehen (p sortiert je c)
                j=(c[d:]==c[:-d]); x=(p[d:]-p[:-d])[j]
                nn_=(x<8).sum(); near+=nn_
                if nn_==0: break
            o.append(tot-near)
        return o
    sels={'alle':None}
    if voy and nm=='Voynich': sels.update({x:META['L']==x for x in'AB'},**{'H'+h:META['H']==h for h in'123'})
    obs={s:stat(wid,v) for s,v in sels.items()}; nul={s:[] for s in sels}
    for _ in range(nn):
        y=wid.copy(); y[q0]=wid[np.lexsort((rng.random(len(key)),key))]
        for s,v in sels.items(): nul[s].append(stat(y,v))
    fest=float(np.mean(np.bincount(key)[key]==1)); r=dict(name=name,nn=nn,fest=fest)
    for s in sels:
        n=np.array(nul[s],float); o=np.array(obs[s],float); r[s]={k:dict(o=int(o[i]),verh=float(o[i]/n[:,i].mean()),z=float((o[i]-n[:,i].mean())/n[:,i].std()),p=float((1+(n[:,i]>=o[i]).sum())/(nn+1))) for i,k in enumerate(KS)}
        lg=np.log(np.maximum(n,1)/n.mean(0)); cn=lg[:,0]-lg[:,3:].mean(1); co=np.log(np.maximum(o,1)/n.mean(0)); co=co[0]-co[3:].mean()
        r[s]['C']=dict(o=float(co),verh=float(np.exp(co)),z=float((co-cn.mean())/cn.std()),p=float((1+(cn>=co).sum())/(nn+1)))
    return r
if __name__=='__main__':
    res=[]
    with X(4) as ex:
        for r in ex.map(run,[(n,int(sys.argv[2])) for n in sys.argv[1].split(',')]):
            res.append(r); json.dump(res,open(sys.argv[3],'w'),indent=1)
            for s in r:
                if isinstance(r[s],dict): print(r['name'],s,'fest %.2f'%r['fest'],' '.join(f"{k}: x{v['verh']:.2f} z{v['z']:.1f}" for k,v in r[s].items()),flush=True)
