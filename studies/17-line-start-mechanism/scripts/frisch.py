"""Bestaetigung der Schreibregel an Zeilen, die in regel.py/bank.py NICHT eingingen: Hand 4, Hand 5, f115r (Plan: PLAN2_FRISCH.md).
Aufruf: frisch.py eich | echt"""
import sys,numpy as np,zz
from collections import Counter
from bank import art
def sammeln(L,j=0):
    """je Folgezeile (nicht Absatz-Erste, kein Kreistext, Erstwort lesbar, >=4 Woerter): Klassen aller Woerter; j = Platz, der als Zeilenanfang gilt"""
    Z=[]
    for d in L:
        if d['pos']<1 or d['unclear0'] or d['loc']=='Cc' or len(d['ws'])<4 or d['gap']: continue
        a=[art(w) for w in d['ws']]; Z.append((a[j],a[2:-1] if j<2 else a[3:-1],d['page']))
    return Z
def test(Z,rng,n=5000):
    kod=lambda a:1 if a[0]=='davor' else 2 if a[0]=='nackt' else 0
    A=[[kod(f)]+[kod(x) for x in I] for f,I,_ in Z]; s=np.array([a[0] for a in A]); inn=np.concatenate([a[1:] for a in A])
    q=lambda x:(x==1).sum()/max(1,((x>0)).sum())
    # Null: Platz des Erstworts in der Zeile gelost
    obs=(s==1).sum(); m=max(map(len,A)); M=np.full((len(A),m),-1); l=np.array([len(a) for a in A])
    for i,a in enumerate(A): M[i,:len(a)]=a
    nul=np.array([(M[np.arange(len(A)),(rng.random(len(A))*l).astype(int)]==1).sum() for _ in range(n)])
    c=Counter(f[1] for f,_,_ in Z if f[0]=='davor'); v=sum(c.values())
    ges=((s>0).mean())/((inn>0).mean()); nackt=(s==2).mean()/(inn==2).mean()
    r=dict(zeilen=len(Z),nackt=int((s==2).sum()),davor=int(obs),anteil_anfang=q(s),anteil_innen=q(inn),p=(1+(nul>=obs).sum())/(n+1),yd=(c['y']+c['d'])/max(1,v),bilanz=ges,bilanz_nackt=nackt,glyphen=dict(c))
    r['V1']=bool(r['p']<.005 and r['anteil_anfang']>=.4); r['V2']=bool(r['yd']>=.5); r['V3']=bool(.7<=ges<=1.3 and nackt<=.6); return r
if __name__=='__main__':
    L=zz.lines(); rng=np.random.default_rng(20261222); neu=lambda d:d['H'] not in '123'
    N=sum(1 for d in L if neu(d) and d['pos']>=1 and not d['unclear0'] and d['loc']!='Cc' and len(d['ws'])>=4 and not d['gap']); print('neue Zeilen',N)
    if sys.argv[1]=='eich':
        for j,nm in((0,'Erstwort Haende 1-3'),(1,'Gegenprobe zweites Wort'),(2,'Gegenprobe drittes Wort')):
            Z=sammeln([d for d in L if not neu(d)],j); P=sorted({z[2] for z in Z}); R=[]
            for _ in range(300):
                X=[]; 
                for p in rng.permutation(P):
                    X+=[z for z in Z if z[2]==p]
                    if len(X)>=N: break
                R.append(test(X[:N],rng,1000))
            print(nm,{k:round(float(np.mean([r[k] for r in R])),2) for k in('V1','V2','V3','anteil_anfang','anteil_innen','bilanz','bilanz_nackt')},'V1+V3 %.2f'%np.mean([r['V1'] and r['V3'] for r in R]),'Bilanz 90%%: %.2f..%.2f'%tuple(np.percentile([r['bilanz'] for r in R],(5,95))))
    else:
        for nm,f in(('ALLE NEUEN',neu),('Hand 4',lambda d:d['H']=='4'),('Hand 5',lambda d:d['H']=='5'),('f115r',lambda d:d['H']=='?')): print(nm,test(sammeln([d for d in L if f(d)]),np.random.default_rng(1)))
        print('zweites Wort',test(sammeln([d for d in L if neu(d)],1),np.random.default_rng(1)))
