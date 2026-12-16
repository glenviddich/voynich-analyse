"""Teil A, Schritt 1: Kontrollen (Beda, Cato, Deutsch, Italienisch, 20x Modell D) und Positivkontrolle D-2D (v=0,1/0,3/0,5)
im Voynich-Zeilenraster. Je Text: V (Spaltentreue) in K-phys/K-idx/K-rechts gegen N-pos (200 Ziehungen), Bootstrap 1000x über Seiten,
Bilanz A4. Ergebnis -> a1.pkl, Ausgabe a1.out"""
import sys,pickle,numpy as np
from multiprocessing import Pool
import qdata,qcore
from qparse import TOK
def bilanz(R,N,H,NH,coord='xphys'):
    """Überschuss-Treffer (R-R_null)*n: waagerecht (Δz=0, d=1..10), senkrecht (Δz 1-3, |Δx|<=6), Rest (Δz 1-8 sonst)"""
    def ex(r,n):  # r,n [...,3]
        nr=r[...,0]; nn=n[...,0]
        a=(r[...,1]+r[...,2]); b=(n[...,1]+n[...,2])
        rn=np.divide(b,nn,out=np.zeros_like(b),where=nn>0)
        return (a-rn*nr).sum()
    Rs=R[coord].sum(axis=(0,2)); Ns=N[coord].sum(axis=(0,2))   # [Δz, bin, 3]
    m=qcore.binmask(coord,0,6)
    vert=ex(Rs[1:4][:,m],Ns[1:4][:,m]); rest=ex(Rs[1:4][:,~m],Ns[1:4][:,~m])+ex(Rs[4:9],Ns[4:9])
    hz=ex(H.sum(0)[1:],NH.sum(0)[1:])
    tot=hz+vert+rest
    return dict(h=hz,v=vert,rest=rest,ph=100*hz/tot,pv=100*vert/tot,pr=100*rest/tot)
def analyze(lines,ndraw=200,seed=1,keep=False):
    C=qcore.Corpus(lines); R,H=C.real(); N,NH=C.null_pos(ndraw,seed=seed)
    out={c:qcore.V_boot(R[c],N[c],c,nb=1000,seed=seed) for c in qcore.COORDS}
    out['A4']=bilanz(R,N,H,NH); out['nlines']=len(C.lines)
    if keep: out['arr']=(C,R,H,N,NH)
    return out
def job(a):
    name,kind,par=a
    V,O=qdata.voynich()
    if kind=='latin': L=qdata.pour(V,qdata.latin(par))
    elif kind=='bible': L=qdata.pour(V,qdata.bible(par))
    else:
        import qgen; v,s=par; L=qdata.pour(V,qgen.genD2D(V,v,seed=s),tok=TOK.findall)
    r=analyze(L,seed=hash(name)%1000); print(name,'V_phys %.3f [%.3f,%.3f]'%(r['xphys']['V'],r['xphys']['lo'],r['xphys']['hi']),flush=True); return name,r
if __name__=='__main__':
    jobs=[('Beda','latin','bede'),('Cato','latin','cato'),('Deutsch','bible','German'),('Italienisch','bible','Italian')]
    jobs+=[('D2D_v%.1f'%v,'d',(v,100+i)) for i,v in enumerate((0.1,0.3,0.5))]
    jobs+=[('D_%02d'%s,'d',(0.0,s)) for s in range(20)]
    with Pool(4) as p: res=dict(p.map(job,jobs,chunksize=1))
    pickle.dump(res,open('a1.pkl','wb'))
    print(f"{'Text':12} {'Zeilen':>6} | "+' | '.join(f'{c:>22}' for c in qcore.COORDS)+' | waag% senk% rest%')
    for n,r in res.items():
        print(f"{n:12} {r['nlines']:6} | "+' | '.join(f"{r[c]['V']:.3f} [{r[c]['lo']:.3f},{r[c]['hi']:.3f}]" for c in qcore.COORDS)
              +f" | {r['A4']['ph']:5.1f} {r['A4']['pv']:5.1f} {r['A4']['pr']:5.1f}")
