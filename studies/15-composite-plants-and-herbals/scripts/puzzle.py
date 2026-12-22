"""P0-P2 des Pflanzen-Puzzles. Aufruf: python3 puzzle.py <ordner mit R.txt O.txt ref.txt key_R.json key_O.json> <ausgabe.json>"""
import sys,json,re,csv
import numpy as np
from scipy.optimize import linear_sum_assignment as lsa
D,out=sys.argv[1:3];rng=np.random.default_rng(1721)
Ls,Fs,Rs='lorhpgn','KGDASB0','fpkr'
ref=[l.split() for l in open(D+'/ref.txt')]
RL=np.array([Ls.index(r[1]) for r in ref]);RF=np.array([Fs.index(r[2]) for r in ref]);RR=np.array([Rs.index(r[3]) for r in ref])
def model(L,F,R,a=1.):
    """log P(R|L)/P(R) + log P(R|F)/P(R), geglättet -> Tabelle [L,F,R]"""
    pr=np.array([(R==r).sum()+a for r in range(4)],float);pr/=pr.sum()
    def t(X,n):
        M=np.zeros((n,4));np.add.at(M,(X,R),1);M+=a*4*pr;M/=M.sum(1,keepdims=True);return np.log(M/pr)
    return t(L,7)[:,None,:]+t(F,7)[None,:,:]
T=model(RL,RF,RR)
res={}
# --- P0
def noisy(X,n,q):
    X=X.copy();m=rng.random(len(X))<q;X[m]=rng.integers(0,n,m.sum());return X
def p0(q,reps=300):
    ok=[];cls=[]
    for _ in range(reps):
        # Bestimmung bekannt: jede Oberteil-Karte braucht die richtige Wurzel-Karte; Oberteil evtl. falsch kodiert
        L,F,R=noisy(RL,7,q),noisy(RF,7,q),noisy(RR,4,q);p=rng.permutation(len(R))
        S=T[L][np.arange(len(L)),F][:,R[p]]+rng.random((len(L),len(L)))*1e-6
        i,j=lsa(-S);ok.append(np.mean(p[j]==i));cls.append(np.mean(RR[p[j]]==RR[i]))
    return dict(stueck_richtig=np.mean(ok),wurzelart_richtig=np.mean(cls))
res['P0']={str(q):p0(q) for q in(0,.2)}
res['P0_wurzelart_zufall']=float(np.sum(np.bincount(RR,minlength=4)**2)/len(RR)**2)
combo={}
for r in ref: combo.setdefault(tuple(r[1:3]),[]).append((r[0],r[3]))
res['P0_oberteil_mehrdeutig']=float(np.mean([len({x[1] for x in combo[tuple(r[1:3])]})>1 for r in ref]))
# --- Voynich
kR=json.load(open(D+'/key_R.json'));kO=json.load(open(D+'/key_O.json'))
r=dict(zip(kR,open(D+'/R.txt').read().split()));o=dict(zip(kO,open(D+'/O.txt').read().split()))
def order(p): n,s=re.match(r'(\d+)([rv])',p).groups();return int(n)*2+(s=='v')
P=sorted(kR,key=order)
csv.writer(open(out.replace('.json','_kodierung.csv'),'w')).writerows([['seite','blatt','bluete','wurzel','naht']]+[['f'+p,o[p][0],o[p][1],r[p][0],r[p][1]] for p in P])
res['wurzeltypen']={k:sum(r[p][0]==k for p in P) for k in 'fpkrwx'};res['naht']=sum(r[p][1]=='1' for p in P)
res['naht_je_wurzel']={k:float(np.mean([r[p][1]=='1' for p in P if r[p][0]==k])) for k in 'fpkrw'}
U=[p for p in P if o[p][0] in Ls and o[p][1] in Fs and r[p][0] in Rs]
def arr(U): return [np.array([a.index(x) for x in y]) for a,y in((Ls,[o[p][0] for p in U]),(Fs,[o[p][1] for p in U]),(Rs,[r[p][0] for p in U]))]
def perm(L,F,R,n=20000):
    S=T[L,F];ob=S[np.arange(len(R)),R].mean();nu=np.array([S[np.arange(len(R)),rng.permutation(R)].mean() for _ in range(n)])
    return ob,nu.mean(),nu.std(),(np.sum(nu>=ob-1e-12)+1)/(n+1)
L,F,R=arr(U);res['P1']=dict(zip(('beob','zufall','sd','p'),perm(L,F,R)),n=len(U))
nah=[p for p in U if r[p][1]=='0'];res['P1_ohne_naht']=dict(zip(('beob','zufall','sd','p'),perm(*arr(nah))),n=len(nah))
nah=[p for p in U if r[p][1]=='1'];res['P1_mit_naht']=dict(zip(('beob','zufall','sd','p'),perm(*arr(nah))),n=len(nah))
# Nachweisstärke: halbe Vergleichsliste als Modell, andere Hälfte + Fehler als "Manuskript", Anteil heil h
def power(h,q,reps=200):
    global T
    T0=T;hit=0
    for _ in range(reps):
        ix=rng.permutation(len(RL));a,b=ix[:len(ix)//2],ix[len(ix)//2:]
        T=model(RL[a],RF[a],RR[a]);b=rng.choice(b,len(U))
        L,F,R=noisy(RL[b],7,q),noisy(RF[b],7,q),noisy(RR[b],4,q)
        m=np.where(rng.random(len(b))>h)[0];R[m]=R[rng.permutation(m)]
        hit+=perm(L,F,R,300)[3]<.05
    T=T0;return hit/reps
res['P1_power']={f'heil{h}_fehler{q}':power(h,q) for h in(1,.5,0) for q in(0,.2,.4)}
# --- P2 Verschiebung und feste Tauschregeln
pos={order(p):p for p in U}
def shift(k,rr):
    v=[T[Ls.index(o[p][0]),Fs.index(o[p][1]),rr[pos[order(p)+k]]] for p in U if order(p)+k in pos];return np.mean(v)
ks=[k for k in range(-8,9)];base={p:x for p,x in zip(U,R)}
ob=np.array([shift(k,base) for k in ks]);nu=[]
for _ in range(3000):
    q=dict(zip(U,rng.permutation(R)));nu.append([shift(k,q) for k in ks])
nu=np.array(nu);z=(ob-nu.mean(0))/nu.std(0);zm=((nu-nu.mean(0))/nu.std(0)).max(1)
res['P2']=dict(z=dict(zip(map(str,ks),z.round(2).tolist())),max=float(z.max()),p_max=float(np.mean(zm>=z.max())))
# Eindeutigkeit des Voynich-Puzzles: Zahl gleich guter Lösungen über austauschbare Karten
i,j=lsa(-T[L,F][:,R]);res['P2_beste_loesung']=dict(mittel=float(T[L,F][:,R][i,j].mean()),unveraendert=float(np.mean(i==j)),
  gleichwertige_log10=float(sum(np.sum(np.log10(np.arange(1,c+1))) for c in np.bincount(R))))
js=lambda x:float(x) if isinstance(x,np.floating) else x
json.dump(res,open(out,'w'),indent=1,default=js);print(json.dumps(res,indent=1,default=js))
