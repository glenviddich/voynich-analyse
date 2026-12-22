"""Zeilenrand-Effekte: Voynich gegen echte Handschriften, gleiche Kennzahlen, gleiche Stichprobengroesse.
Je Text Bloecke von NZ Zeilen (>=4 Woerter); Kennzahl je Block gegen Mischung der Woerter INNERHALB der Zeile (Layout bleibt).
 L_end/L_anf  : MI(letztes/erstes Glyph des Worts ; Wort steht am Zeilenende/-anfang) in Millibit je Randwort, minus Nullmittel
 F_end/F_anf  : dasselbe mit dem ERSTEN Glyph am Ende / letzten Glyph am Anfang
 len_anf/len_2/len_end : mittlere Wortlaenge relativ zur Zeilenmitte
 hap_anf/hap_end : Einmalwoerter-Anteil am Rand minus Mitte
 max_end : hoechster Anteil eines Glyphs (als Wortende, n>=20), der am Zeilenende steht, geteilt durch Erwartung
 senkr   : gleiche Erstglyphen in Folgezeilen, beobachtet/erwartet (Zeilen in der Seite gemischt)
Aufruf: rand.py AUSGABE [NZ]"""
import sys,json,numpy as np,random
from collections import Counter
from multiprocessing import Pool
import hss,zz
NZ=int(sys.argv[2]) if len(sys.argv)>2 else 400
def mi(a,r):
    n=len(a); J=Counter(zip(a,r)); A=Counter(a); R=Counter(r)
    return sum(c/n*np.log2(c*n/(A[x]*R[y])) for (x,y),c in J.items())*n/max(1,sum(r))*1000
def kenn(Z,gl,rng,nn=40):
    """Z: Zeilen (Listen von Woertern)"""
    G=[[gl(w) for w in z] for z in Z]; hc=Counter(w for z in Z for w in z)
    def st(G,Z):
        o={}; W=[(g,w,j,len(z)) for z,gz in zip(Z,G) for j,(g,w) in enumerate(zip(gz,z))]
        end=[int(j==n-1) for *_,j,n in W]; anf=[int(j==0) for *_,j,n in W]
        fi=[g[0] for g,*_ in W]; la=[g[-1] for g,*_ in W]
        o['L_end']=mi(la,end);o['L_anf']=mi(fi,anf);o['F_end']=mi(fi,end);o['F_anf']=mi(la,anf)
        ln=np.array([len(g) for g,*_ in W],float); j=np.array([x[2] for x in W]); n=np.array([x[3] for x in W]); mid=(j>1)&(j<n-1)
        o['len_anf']=ln[j==0].mean()/ln[mid].mean(); o['len_2']=ln[j==1].mean()/ln[mid].mean(); o['len_end']=ln[j==n-1].mean()/ln[mid].mean()
        h=np.array([hc[x[1]]==1 for x in W]); o['hap_anf']=h[j==0].mean()-h[mid].mean(); o['hap_end']=h[j==n-1].mean()-h[mid].mean()
        c=Counter(la); e=Counter(x for x,y in zip(la,end) if y); q=sum(end)/len(end); b=max(((e[x]/c[x]/q,x) for x in c if c[x]>=20),default=(0,'')); o['max_end']=b[0]; o['_g']=b[1]
        b=Counter(fi); e=Counter(x for x,y in zip(fi,anf) if y); q=sum(anf)/len(anf); b=max(((e[x]/b[x]/q,x) for x in b if b[x]>=20),default=(0,'')); o['max_anf']=b[0]; o['_ga']=b[1]
        return o
    ob=st(G,Z); nul=[]
    for _ in range(nn):
        Y=[];H=[]
        for z,g in zip(Z,G):
            p=rng.permutation(len(z)); Y.append([z[i] for i in p]); H.append([g[i] for i in p])
        nul.append(st(H,Y))
    r={}
    for k in ob:
        if k[0]=='_': r[k]=ob[k]; continue
        x=np.array([u[k] for u in nul]); r[k]=float(ob[k]-x.mean()) if k[:2] in('L_','F_') else float(ob[k]); r['z_'+k]=float((ob[k]-x.mean())/(x.std()+1e-12))
    return r
def senkr(Z,S,gl,rng,nn=300):
    f=np.array([hash(gl(z[0])[0])%10**9 for z in Z]); S=np.unique(S,return_inverse=True)[1]; ok=S[1:]==S[:-1]
    o=((f[1:]==f[:-1])&ok).sum(); x=[]
    for _ in range(nn): y=f[np.lexsort((rng.random(len(f)),S))]; x.append(((y[1:]==y[:-1])&ok).sum())
    x=np.array(x); return dict(o=int(o),e=float(x.mean()),oe=float(o/x.mean()),z=float((o-x.mean())/x.std()))
def job(a):
    name,Z,S,voy=a; gl=zz.TOK.findall if voy else hss.glyphen; rng=np.random.default_rng(1); random.seed(1)
    K=[(z,s) for z,s in zip(Z,S) if len(z)>=4]; out=[]
    bl=[K[i:i+NZ] for i in range(0,len(K)-NZ+1,NZ)] or ([K] if len(K)>=150 else [])
    for b in bl: out.append(kenn([z for z,_ in b],gl,rng))
    m={k:(float(np.mean([o[k] for o in out])) if k[0]!='_' else ' '.join(o[k] for o in out)) for k in out[0]} if out else {}
    return dict(name=name,zeilen=len(Z),bloecke=len(out),mittel=m,senkr=senkr(Z,S,gl,rng),je_block=out)
def voynich():
    L=[d for d in zz.lines() if not d['gap']]
    for H in '123':
        for tag,f in (('',lambda d:True),('-mitte',lambda d:d['pos']>0 and not d['last'])):
            K=[d for d in L if d['H']==H and f(d)]; yield f'VOYNICH-H{H}{tag}',[d['ws'] for d in K],[d['page'] for d in K],True
if __name__=='__main__':
    J=list(voynich())
    for k,v in hss.laden().items():
        z=v['zeilen']; J.append((k,[x['ws'] for x in z],[x['p'] for x in z],False))
        if v['schicht']=='ex' or k.startswith('lat'):      # ohne Zeilen mit Worttrennung
            y=[x for x in z if not x['bruch_a'] and not x['bruch_e']]
            if len(y)>=150 and len(y)<len(z): J.append((k+'-ohneTr',[x['ws'] for x in y],[x['p'] for x in y],False))
    with Pool(4) as p: R=[r for r in p.imap(job,J) if r['mittel']]
    json.dump(R,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
    ks=['L_end','L_anf','F_end','F_anf','len_anf','len_2','len_end','hap_anf','hap_end','max_end','max_anf']
    print('%-34s %3s '%('','Bl'),' '.join('%7s'%k for k in ks),' senkr O/E z')
    for r in R: print('%-34s %3d '%(r['name'],r['bloecke']),' '.join('%7.2f'%r['mittel'][k] for k in ks),' %.2f %.1f'%(r['senkr']['oe'],r['senkr']['z']),r['mittel']['_g'][:12],'|',r['mittel']['_ga'][:12])
