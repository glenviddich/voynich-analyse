"""Test L: haben Absaetze feste Anfangs- oder Schlussformeln wie Rezepte ("Nym ...", "... vnd gib es hin")?
Absatz >= 4 Zeilen. Schluss: letzte Zeile ohne erstes und letztes Wort, hoechstens 6 Woerter. Anfang: Woerter 2-5 der ersten Zeile.
M = groesste Anreicherung eines Worts, max (n-e)/sqrt(e+0,5), n = Absaetze mit dem Wort in der Randzeile, e = Erwartung (Maximum also schon korrigiert). Erste Fassung (Summe C(n,2)) war zu schwach und wurde vor dem Voynich-Lauf ersetzt. Null: statt der Randzeile eine gleich wahrscheinliche Zeile desselben Absatzes (Randzeile eingeschlossen), gleiche Wortplaetze.
Echte Handschriften: CoReMA, <seg> = Rezept, Zeilen wie im Original."""
import re,os,sys,json,numpy as np
from collections import Counter
import hss,zz
def T(sets):
    c=Counter(w for s in sets for w in set(s)); return sum(n*(n-1)//2 for n in c.values())
def test(P,seite,nn=2000,seed=1):
    rng=np.random.default_rng(seed); K=[]
    for A in P:
        if len(A)<4: continue
        if seite=='ende':
            m=min(6,len(A[-1])-2); 
            if m<1: continue
            C=[z[1:1+m] for z in A[1:] if len(z)>=m+2]; R=A[-1][1:1+m]     # erste Zeile nie als Ersatz
        else:
            C=[z[1:5] for z in A[:-1] if len(z)>=6]; R=A[0][1:5]
            if len(A[0])<6: continue
        if len(C)>=3: K.append((R,C))
    if len(K)<15: return None
    e=Counter()
    for _,C in K:
        for c in C:
            for w in set(c): e[w]+=1/len(C)
    ix={w:i for i,w in enumerate(sorted(set(e)|{w for r,_ in K for w in r}))}; ev=np.array([e[w] for w in ix]); sq=np.sqrt(ev+.5)
    def M(S):
        c=np.zeros(len(ix)); 
        for q in S:
            for w in set(q): c[ix[w]]+=1
        return c
    KI=[[sorted({ix[w] for w in c}) for c in C] for _,C in K]
    oc=M([r for r,_ in K]); zz_=(oc-ev)/sq; o=zz_.max(); x=[]
    for _ in range(nn):
        c=np.zeros(len(ix))
        for C in KI: c[C[rng.integers(len(C))]]+=1
        x.append(((c-ev)/sq).max())
    x=np.array(x); W=list(ix); best=[(0,W[i],int(oc[i]),round(float(ev[i]),1)) for i in np.argsort(-zz_)[:5]]
    return dict(n=len(K),oe=float(o/x.mean()),z=float((o-x.mean())/x.std()),p=float((1+(x>=o).sum())/(nn+1)),best=[(w,n,b) for _,w,n,b in best])
def rezepte(f):
    s=open(f,encoding='utf-8').read(); s=s[s.find('<body'):]; s=re.sub(r'<(note|del|fw)\b[^>]*>.*?</\1>','',s,flags=re.S); s=re.sub(r'<am>.*?</am>','',s,flags=re.S)
    out=[]
    for seg in re.findall(r'<seg\b[^>]*>(.*?)</seg>',s,flags=re.S):
        A=[hss.woerter(re.sub(r'<[^>]+>','',z)) for z in re.split(r'<lb\b[^>]*>',seg)]; A=[z for z in A if z]
        out.append(A)
    return out
def voy():
    P=[];M=[]
    for d in zz.lines():
        if d['pos']==0 or not P: P.append([]);M.append((d['H'],d['L'],d['I'],d['Q']))
        P[-1].append(d['ws'])
    return P,M
if __name__=='__main__':
    import glob
    out=[]
    for f in sorted(glob.glob(os.environ['LI_DL']+'/corema/*.xml')):
        if os.path.getsize(f)<2000: continue
        P=rezepte(f)
        for s in('anfang','ende'):
            r=test(P,s)
            if r: out.append((os.path.basename(f)[:-4],s,r)); print(out[-1][0],s,'n %d O/E %.2f z %.1f p %.4f'%(r['n'],r['oe'],r['z'],r['p']),r['best'][:4])
    for s in('anfang','ende'):
        q=[r for _,t,r in out if t==s]; print(s,'Hss',len(q),'p<0.002:',sum(r['p']<.002 for r in q),'| n>=40:',sum(r['n']>=40 for r in q),'davon p<0.002:',sum(r['p']<.002 for r in q if r['n']>=40))
    # nur Absatzzahlen, KEIN Voynich-Ergebnis
    P,M=voy(); print('Voynich Absaetze >=4 Zeilen je (Hand,Kapitel):',Counter((m[0],m[2]) for p,m in zip(P,M) if len(p)>=4))
    json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
