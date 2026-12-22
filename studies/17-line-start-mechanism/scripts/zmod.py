"""Zeilenanfang: Welcher Mechanismus erzeugt das erste Wort der Zeile?
N  gewoehnliches Wort aus dem Zeileninneren                       P(w)
A  ZUSATZ   : ein Glyph g vor ein gewoehnliches Wort r             qA(g) P(r)
S  AUSWAHL  : gewoehnliches Wort, nach Erstglyph ausgesucht        aS(g) P(w | Erstglyph g)
R  TAUSCH   : erstes Glyph eines gewoehnlichen Worts ersetzt       qR(g) Summe_h P(h r)
P = Zeichen-4-Gramm (mcore, Seiten der eigenen Falte nicht im Training), je Hand trainiert.
Alle Anteile und Glyphverteilungen per EM auf der einen Seitenhaelfte geschaetzt, auf der anderen bewertet."""
import sys,os,numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,os.environ.get('ZA_SKRIPTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','04-line-initial-glyphs','scripts')))
import mcore as mc
MOD={'N':'N','NA':'NA','S':'S','NR':'NR','SA':'SA','SR':'SR','SAR':'SAR'}
def bau(T):
    """Zeichenmodell aus dem Zeileninneren; liefert Funktion Woerter,Seiten -> Matrix log-Dichten"""
    B=mc.binnen(T); fo=mc.folds_of(T); voc=mc.Vocab([x for d in T for w in d['w'] for x in w])
    tab=mc.fold_tables([(T[i]['page'],T[i]['w'][j]) for i,j in B],fo,voc)
    def dichte(W,pg):
        sc=lambda X:mc.score(tab,X,pg,fo,voc)
        lN=sc(W); lA=np.array([x if len(w)>1 else -40. for x,w in zip(sc([w[1:] for w in W]),W)])
        lS=lN-mc.start_lp(tab,[w[0] for w in W],pg,fo,voc)
        lR=np.logaddexp.reduce([sc([(h,)+w[1:] for w in W]) for h in voc.t],0)
        return dict(N=lN,A=lA,S=lS,R=lR)
    return dichte,voc,B
def fit(D,g,G,mod,it=300):
    K=list(mod); n=len(g); pi=np.full(len(K),1/len(K)); q={k:(np.bincount(g,minlength=G)+.5)/(n+.5*G) for k in K if k!='N'}
    for _ in range(it):
        L=np.array([np.log(pi[i]+1e-300)+D[k]+(np.log(q[k][g]) if k!='N' else 0) for i,k in enumerate(K)]); m=np.logaddexp.reduce(L,0); Z=np.exp(L-m)
        neu=Z.mean(1); 
        for i,k in enumerate(K):
            if k!='N': q[k]=(np.bincount(g,weights=Z[i],minlength=G)+.5/G)/(Z[i].sum()+.5)
        if np.abs(neu-pi).max()<1e-6: pi=neu; break
        pi=neu
    return K,pi,q
def ll(D,g,P):
    K,pi,q=P; return np.logaddexp.reduce([np.log(pi[i]+1e-300)+D[k]+(np.log(q[k][g]) if k!='N' else 0) for i,k in enumerate(K)],0)
def zieh(P,innen,voc,n,rng):
    """n kuenstliche Erstwoerter aus dem geschaetzten Modell, echte Innenwoerter als Rohstoff"""
    K,pi,q=P; nach=defaultdict(list)
    for w in innen: nach[w[0]].append(w)
    out=[]; ks=rng.choice(len(K),n,p=pi/pi.sum()); idx=rng.integers(len(innen),size=n)
    hat=np.array([len(nach[t])>0 for t in voc.t],float)
    for k,i in zip(ks,idx):
        w=innen[i]; k=K[k]
        if k=='N': out.append(w); continue
        p=q[k]*(hat if k=='S' else 1); g=voc.t[rng.choice(len(p),p=p/p.sum())]
        out.append((g,)+w if k=='A' else (g,)+w[1:] if k=='R' else nach[g][rng.integers(len(nach[g]))])
    return out
def merk(W,kn): return dict(g12=[w[:2] for w in W],laenge=[min(len(w),9) for w in W],neu=[(w[0],w in kn) for w in W])
def jsd(a,b):
    A=Counter(a);B=Counter(b);na=len(a);nb=len(b);s=0
    for x in set(A)|set(B):
        p=A[x]/na;q=B[x]/nb;m=(p+q)/2
        s+=(p*np.log2(p/m) if p else 0)/2+(q*np.log2(q/m) if q else 0)/2
    return s
def pruefe(first,dichte,voc,innen,rng,spl=6,sim=20000):
    """first: Liste (Wort,Seite). Liefert Gewinne je Modell (Millibit je Wort, ungesehene Haelfte), je Seite, Anteile, Passguete."""
    W=[w for w,_ in first]; pg=[p for _,p in first]; D=dichte(W,pg); ix={t:i for i,t in enumerate(voc.t)}; g=np.array([ix[w[0]] for w in W]); G=len(voc.t)
    S=sorted(set(pg)); sn=np.array([S.index(p) for p in pg]); kn=set(innen); acc={m:np.zeros(len(W)) for m in MOD}; E=defaultdict(list); par=defaultdict(list); qs=defaultdict(list)
    for _ in range(spl):
        h=np.zeros(len(S),int); h[rng.permutation(len(S))[:len(S)//2]]=1; h=h[sn]
        for a in(0,1):
            tr=h==a; te=~tr; Dt={k:v[tr] for k,v in D.items()}; De={k:v[te] for k,v in D.items()}; We=[w for w,x in zip(W,te) if x]
            fits={m:fit(Dt,g[tr],G,m) for m in MOD}
            for m in MOD: acc[m][te]+=ll(De,g[te],fits[m])/spl/np.log(2)*1000
            for m in('NA','SAR'): par[m].append(dict(zip(fits[m][0],fits[m][1]))); qs[m].append(fits[m][2])
            r0=merk(We,kn); s0=merk([innen[i] for i in rng.integers(len(innen),size=sim)],kn)
            for m in('NA','S','NR','SAR'):
                s1=merk(zieh(fits[m],innen,voc,sim,rng),kn); s2=merk(zieh(fits[m],innen,voc,len(We),rng),kn)
                for k in r0: E[m,k].append((jsd(r0[k],s1[k])-jsd(s2[k],s1[k]),jsd(r0[k],s0[k])-jsd(s2[k],s1[k])))
    d={m:acc[m]-acc['N'] for m in MOD}
    seit={m:np.bincount(sn,weights=d[m]) for m in MOD}; ns=np.bincount(sn)
    I=rng.integers(len(S),size=(2000,len(S))); boot={m:seit[m][I].sum(1)/ns[I].sum(1) for m in MOD}
    ki=lambda x:[float(v) for v in np.percentile(x,(.5,99.5))]
    o=dict(n=len(W),gewinn={m:float(d[m].mean()) for m in MOD},NA_S=ki(boot['NA']-boot['S']),NA_NR=ki(boot['NA']-boot['NR']),SAR_S=ki(boot['SAR']-boot['S']),SAR_NA=ki(boot['SAR']-boot['NA']),SAR_SR=ki(boot['SAR']-boot['SR']),SAR_SA=ki(boot['SAR']-boot['SA']),
      anteil=float(d['NA'].mean()/d['SAR'].mean()),anteil_S=float(d['S'].mean()/d['SAR'].mean()),
      passt={m+':'+k:float(1-sum(x for x,_ in v)/sum(y for _,y in v)) for (m,k),v in E.items()},
      pi={m:{k:float(np.mean([x[k] for x in par[m]])) for k in par[m][0]} for m in par},
      q={m:{k:{t:round(float(x),3) for t,x in zip(voc.t,np.mean([y[k] for y in qs[m]],0)) if x>.01} for k in qs[m][0]} for m in qs})
    return o
def text(H):
    T=[d for d in mc.voynich_text() if d['H']==H and d['w']]; return T
def urteil(o):
    """eingefrorene Regeln, siehe PLAN.md"""
    dabei=o['SAR_SR'][0]>0 and o['pi']['SAR']['A']>=.1; mehr=o['SAR_NA'][0]>0; reicht=dabei and not mehr and o['anteil']>=.9 and o['passt']['NA:g12']>=.7
    return dict(zusatz_dabei=dabei,zusatz_reicht_allein=bool(reicht),zusatz_reicht_nicht=mehr,tausch_dabei=o['SAR_SA'][0]>0 and o['pi']['SAR']['R']>=.15)
def zeige(n,o):
    print(n,'n',o['n'],'| Gewinn',' '.join('%s %.0f'%(m,v) for m,v in o['gewinn'].items()),'| Anteil NA %.2f S %.2f'%(o['anteil'],o['anteil_S']),'| NA-S %.0f..%.0f NA-NR %.0f..%.0f SAR-NA %.0f..%.0f SAR-SR %.0f..%.0f'%(*o['NA_S'],*o['NA_NR'],*o['SAR_NA'],*o['SAR_SR']),'| passt',' '.join('%s %.2f'%x for x in o['passt'].items()),'| pi',{m:{k:round(x,2) for k,x in v.items()} for m,v in o['pi'].items()},flush=True)
