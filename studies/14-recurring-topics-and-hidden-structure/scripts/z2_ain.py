"""Nachpruefung Z: Abstossung der -n/-ii-Klasse und ch-Anlaute bei Abstand 1.
Null 1: Binnenwoerter der Seite gemischt. Null 2: zusaetzlich nur Woerter mit gleichem ersten Glyph getauscht (Anschlussregel bleibt erhalten).
Null 3: gleiches erstes UND letztes... entfaellt fuer -n; statt dessen Null 2 gespiegelt fuer ch-: gleiches letztes Glyph getauscht."""
import json,os,sys,random,numpy as np
import q_quoten as q, zz
T=zz.TOK
def lines_it():
    os.environ['KS_ZL']; old=zz.ZL; zz.ZL=os.environ['KS_IT']; v=q.voy(); zz.ZL=old; return v
def gen(name,seed,V):
    import w_paare as w
    ws=[x for p in w.gen(name,seed) for x in p]; o=[];i=0
    for pg,l in V: o.append((pg,[T.findall(x) for x in ws[i:i+len(l)]])); i+=len(l)
    return o
def run(lines,nn=500):
    rng=np.random.default_rng(2); W=[w for _,ws in lines for w in ws[1:-1]]; L=np.array([i for i,(_,ws) in enumerate(lines) for w in ws[1:-1]]); P=np.array([lines[i][0] for i in L])
    M=np.array([[w[-1]=='n',w[0]=='ch',w[0]=='sh',w[-1]=='y',w[-1]=='l',w[-1]=='r',w[0]=='q',w[0]=='o'] for w in W],int); nm=['-n','ch-','sh-','-y','-l','-r','q-','o-']; adj=L[1:]==L[:-1]
    f=lambda M:((M[1:]*M[:-1])[adj]).sum(0); o=f(M); r={}
    for name,key in(('seite',P),('seite+erstes',np.array([p+w[0] for p,w in zip(P,W)])),('seite+letztes',np.array([p+w[-1] for p,w in zip(P,W)]))):
        s=np.unique(key,return_inverse=True)[1]; q0=np.argsort(s,kind='stable'); nul=[]
        for _ in range(nn):
            a=np.lexsort((rng.random(len(s)),s)); X=M.copy(); X[q0]=M[a]; nul.append(f(X))
        nul=np.array(nul); r[name]={n:(int(o[i]),round(float(o[i]/max(nul[:,i].mean(),.1)),2),round(float((o[i]-nul[:,i].mean())/(nul[:,i].std()+1e-9)),1)) for i,n in enumerate(nm)}
    return r
if __name__=='__main__':
    V=q.voy(); J={'ZL':V,'IT2a':lines_it()}
    for h in '123': J['Hand'+h]=q.voy(lambda d:d['H']==h)
    J['Sterne']=q.voy(lambda d:d['Q']=='T'); J['Bio']=q.voy(lambda d:d['Q']=='M')
    for g in('D','H5'): J[g]=gen(g,3,V)
    R={}
    for n,l in J.items():
        R[n]=run(l,300); print(n,len(l)); [print('   ',k,v) for k,v in R[n].items()]; sys.stdout.flush()
    json.dump(R,open('../data/z2.json','w'),indent=1)
