"""Wofuer steht ein Zeichen, das sich am Zeilenende haeuft? Eichung an CoReMA (Aufloesung bekannt), Verfahren ohne Kenntnis der Aufloesung.
Fuer Zeichen X (Wortende): Staemme s mit s+X belegt. Fuer jede Endung y (1-3 Glyphen, s+y belegt) Defizit am Zeilenende:
D_y = Summe_s (E - O)(s+y am Zeilenende), E = Zahl(s+y) * Anteil Zeilenendwoerter der Seite. Rang nach D_y/sqrt(Summe E)."""
import sys,json,numpy as np
from collections import Counter,defaultdict
import hss,zz
def rang(Z,S,gl,X,ymax=3,frei=lambda s:True):
    q=defaultdict(lambda:[0,0])
    for z,s in zip(Z,S): q[s][0]+=1;q[s][1]+=len(z)
    N=Counter();E=Counter();O=Counter()
    for z,s in zip(Z,S):
        p=q[s][0]/q[s][1]
        for j,w in enumerate(z):
            g=tuple(gl(w)); N[g]+=1;E[g]+=p;O[g]+=j==len(z)-1
    st={g[:-1]:N[g] for g in N if g[-1]==X}; ex=sum(O[g]-E[g] for g in N if g[-1]==X); nX=sum(st.values())
    D=Counter();V=Counter();M=Counter()
    for g in N:
        for k in range(0,ymax+1):
            if k>len(g): break
            s,y=(g[:len(g)-k],g[len(g)-k:])
            if y==(X,) or s not in st or (len(s)==0 and k==0): continue
            D[y]+=E[g]-O[g];V[y]+=E[g];M[y]+=1
    r=sorted(((D[y]/np.sqrt(V[y]+1),D[y],V[y],M[y],''.join(y) or '(nichts)') for y in D),reverse=True)
    return dict(n=nX,ueber=float(ex),anteil=float(sum(O[g] for g in N if g[-1]==X)/max(1,nX)),oe=float(sum(O[g] for g in N if g[-1]==X)/max(1e-9,sum(E[g] for g in N if g[-1]==X))),rang=[(y,round(float(a),2),round(float(d),1),round(float(v),1),m) for a,d,v,m,y in r[:8]])
def eichung():
    R=hss.laden(); out=[]
    for k in [k for k in R if k.startswith('corema') and k.endswith('/ab')]:
        A=R[k]['zeilen'];B=R[k[:-2]+'ex']['zeilen']; Z=[x['ws'] for x in A];S=[x['p'] for x in A]; gl=hss.glyphen
        if len(A)!=len(B): print('Zeilenzahl',k,len(A),len(B)); continue
        T=defaultdict(Counter)
        for a,b in zip(A,B):
            if len(a['ws'])!=len(b['ws']): continue
            for u,v in zip(a['ws'],b['ws']):
                g,h=gl(u),gl(v)
                if g!=h and h[:len(g)-1]==g[:-1]: T[g[-1]][''.join(h[len(g)-1:])]+=1
        for X in T:
            if sum(T[X].values())<15: continue
            r=rang(Z,S,gl,X)
            if r['oe']<1.5 or r['ueber']<10: continue
            w=T[X].most_common(1)[0][0]; rg=[y for y,*_ in r['rang']]; out.append(dict(hs=k,X=X,wahr=T[X].most_common(3),treffer=rg[0]==w if rg else False,top3=w in rg[:3],**r))
            print(k,X,'n',r['n'],'O/E %.1f'%r['oe'],'wahr',T[X].most_common(2),'->',[(y,a) for y,a,*_ in r['rang'][:4]],'TREFFER' if rg and rg[0]==w else 'top3' if w in rg[:3] else '-')
    print('Zeichen',len(out),'Treffer',sum(x['treffer'] for x in out),'Top3',sum(x['top3'] for x in out)); return out
if __name__=='__main__': json.dump(eichung(),open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
