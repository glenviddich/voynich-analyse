"""Test F: tragen v101-Varianten desselben EVA-Zeichens Information? Env KS_ZL, KS_GC."""
import os,re,json
import numpy as np, zz
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor as X
TOK=zz.TOK
def locs(f,conv):
    o={}
    for line in open(f,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\w+)\.(\d+),(.)(\w+)>\s*(.*)$',line.rstrip())
        if not m or not m.group(4).startswith('P'): continue
        t=re.sub(r'<!.*?>','',m.group(5)); t=re.sub(r'<->|<~>','.',t); t=re.sub(r'<[^>]*>','',t)
        o[(m.group(1),int(m.group(2)))]=[conv(w) for w in re.split('[.]',t.replace(',','')) if w]
    return o
def gcu(w): return re.findall(r'@\d+;|\S',re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',w))
def evu(w):
    w=zz.clean(re.sub(r'@\d+;','?',w)); return TOK.findall(w) if re.fullmatch('[a-z]+',w) else None
Z=locs(os.environ['KS_ZL'],evu); G=locs(os.environ['KS_GC'],gcu)
def main():
    pairs=[]
    for k in Z:
        if k in G and len(Z[k])==len(G[k]):
            for i,(a,b) in enumerate(zip(Z[k],G[k])):
                if a and '?' not in b: pairs.append((k,i,len(Z[k]),a,b))
    print('Zeilen ZL',len(Z),'wortgleich',len({p[0] for p in pairs}),'Woerter',len(pairs))
    # Glyph-Zuordnung: EM-artig nur aus Woertern, die sich per DP eindeutig zerlegen lassen; Startwert Kookkurrenz
    co=Counter();ce=Counter();cg=Counter()
    for _,_,_,a,b in pairs:
        for x in set(a): ce[x]+=1
        for y in set(b): cg[y]+=1
        for x in set(a):
            for y in set(b): co[x,y]+=1
    P=lambda x,y:co[x,y]**2/(ce[x]*cg[y]) if co[x,y] else 1e-6
    import math
    def align(a,b,sc):
        # monotone Zuordnung: Einheiten von a mit 0..1 Zeichen von b, freie Zeichen erlaubt (z. B. iin -> m deckt mehrere a)
        n,m=len(a),len(b); D=np.full((n+1,m+1),-1e9); D[0,0]=0; B={}
        for i in range(n+1):
            for j in range(m+1):
                for di,dj,s in((1,1,sc(a[i-1],b[j-1]) if i and j else 0),(1,0,-4),(0,1,-4)):
                    if i>=di and j>=dj and D[i-di,j-dj]+s>D[i,j]: D[i,j]=D[i-di,j-dj]+s;B[i,j]=(di,dj)
        i,j=n,m;o=[None]*n
        while i or j:
            di,dj=B[i,j]
            if di and dj:o[i-1]=b[j-1]
            i-=di;j-=dj
        return o
    sc=lambda x,y:math.log(P(x,y)+1e-6)
    for it in range(3):
        c2=Counter();cx=Counter();cy=Counter();al=[]
        for p in pairs:
            o=align(p[3],p[4],sc); al.append(o)
            for x,y in zip(p[3],o):
                if y: c2[x,y]+=1;cx[x]+=1;cy[y]+=1
        sc=lambda x,y,c2=c2,cx=cx:max(math.log((c2[x,y]+.01)/(cx[x]+1)),-7.9)
    grp=defaultdict(Counter)
    for p,o in zip(pairs,al):
        for x,y in zip(p[3],o):
            if y: grp[x][y]+=1
    # Zusammengesetzte v101-Zeichen (m=iin, n=in, C=ee ...) fallen bei i/e-Laeufen heraus: diese Gruppen auslassen
    skip={'i','ii','iii','e','ee','eee','n','m','c','h','r'}
    tasks=[]
    for x,c in grp.items():
        if x in skip: continue
        top=c.most_common(6); main_=top[0][0]
        for y,k in top[1:]:
            if k>=200: tasks.append((x,main_,y,k,c[main_]))
        print(x,top)
    ev=defaultdict(list)
    for p,o in zip(pairs,al):
        a=p[3]
        for i,(x,y) in enumerate(zip(a,o)):
            if y: ev[x].append((p[0][0],a[i-1] if i else '^',a[i+1] if i+1<len(a) else '$',''.join(a)+f'|{i}',y,p[0][1],p[1]))
    return tasks,ev
def mi(a,b,na,nb):
    H=np.bincount(a*nb+b,minlength=na*nb).reshape(na,nb)/len(a); q=H.sum(1,keepdims=True)*H.sum(0,keepdims=True); k=H>0
    return float((H[k]*np.log2(H[k]/q[k])).sum())
def test(a):
    (x,m,y,k,km),E=a; E=[e for e in E if e[4] in(m,y)]; rng=np.random.default_rng(3)
    v=np.array([e[4]==y for e in E]).astype(int); u=lambda f:np.unique([f(e) for e in E],return_inverse=True)[1]
    w=u(lambda e:e[3]); cnt=np.bincount(w); keep=cnt[w]>=10
    s1=u(lambda e:'~'.join([e[0],e[1],e[2]])); s2=u(lambda e:e[0]); seq=(s2[1:]==s2[:-1])
    def perm(v,s): o=np.lexsort((rng.random(len(v)),s)); q=np.argsort(s,kind='stable'); r=v.copy(); r[q]=v[o]; return r
    f1=lambda v:mi(w[keep],v[keep],w.max()+1,2)
    f2=lambda v:mi(v[:-1][seq],v[1:][seq],2,2)*np.sign(np.corrcoef(v[:-1][seq],v[1:][seq])[0,1])
    N=1000; o1,o2=f1(v),f2(v); n1=np.array([f1(perm(v,s1)) for _ in range(N)]); n2=np.array([f2(perm(v,s2)) for _ in range(N)])
    # Positivkontrolle F1: 20 % der Worttypen bekommen feste Variante
    pk=[]
    ut=np.unique(w[keep])
    for r in range(20):
        t=rng.permutation(ut)[:max(1,len(ut)//5)]; vv=perm(v,s1); vv[np.isin(w,t[::2])]=0; vv[np.isin(w,t[1::2])]=1
        o=f1(vv); nn=[f1(perm(vv,s1)) for _ in range(60)]; pk.append((o-np.mean(nn))/np.std(nn)>3.3)
    # Seiten-/Handgebundenheit
    return dict(eva=x,haupt=m,neben=y,n_neben=k,n_haupt=km,F1=dict(mi=o1,null=float(n1.mean()),z=float((o1-n1.mean())/n1.std()),p=float((1+(n1>=o1).sum())/(N+1))),F2=dict(mi=float(o2),z=float((o2-n2.mean())/n2.std()),p=float((1+(n2>=o2).sum())/(N+1))),PK=float(np.mean(pk)))
if __name__=='__main__':
    t,ev=main()
    with X(4) as ex: R=list(ex.map(test,[(q,ev[q[0]]) for q in t]))
    for r in R: print(r['eva'],r['haupt'],r['neben'],r['n_haupt'],r['n_neben'],'F1 z%.1f p%.4f mi%.4f/%.4f'%(r['F1']['z'],r['F1']['p'],r['F1']['mi'],r['F1']['null']),'F2 z%.1f p%.4f'%(r['F2']['z'],r['F2']['p']),'PK',r['PK'])
    json.dump(R,open('../data/f.json','w'),indent=1)
