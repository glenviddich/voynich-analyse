"""M1b (★★): Weiß das Label, an was für einem Ding es hängt?
Paare auf denselben Seiten: Pharma Lc (Gefäß) vs Lf (Pflanzenteil); Bio Ln (Nymphe) vs Lt (Röhre) auf f75v,f77r,f77v,f82r,f82v,f83v,f84r.
Naive Bayes (Bernoulli) auf Label-Merkmalen (Anlaut, Auslaut, Länge, enthält e, Wortzahl, Stamm) + Glyphen-Bigrammen (mit Rand ^ $),
Leave-one-page-out, AUC. Null: Klassen innerhalb der Seite tauschen, 5000x.
Positionskontrolle Pharma: Seiten f100r,f100v,f101v ohne Gefäß-Label: erstes Lf je Reihe vs übrige Lf, Score des auf allen Lc-Seiten trainierten Modells.
Positivkontrolle: Marke (Glyph 'm' angehängt) bei Klasse A mit Wahrscheinlichkeit t, bei Klasse B mit 1-t; t=0.6/0.7/0.8, 200 Läufe;
Nachweis = AUC >= max(0,65; 99,5-%-Quantil der 5000er-Null der echten Daten) (je Lauf eigene Null wäre 1,2 Mio. Modelle).
Erkundung: Lz vs Ln vs Ls, Trigramm-Kosinus der Label-Mengen minus derselbe Abstand der Fließ-/Ringtexte der Seiten, Bootstrap über Seiten."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
def featset(label):
    f=feats(label); s={f'{k}={v}' for k,v in f.items()}
    g=['^']+glyphs(label.replace('.',''))+['$']
    s|={'bg='+a+'_'+b for a,b in zip(g,g[1:])}
    return s
def build(entries,A):
    F=[featset(e['label']) for e in entries]; voc=sorted(set().union(*F)); vi={v:i for i,v in enumerate(voc)}
    X=np.zeros((len(F),len(voc)),np.int8)
    for i,s in enumerate(F):
        for v in s: X[i,vi[v]]=1
    y=np.array([1 if e['loc']==A else 0 for e in entries]); pg=np.array([e['page'] for e in entries])
    return X,y,pg
def _rank(a):
    o=np.argsort(a,kind='mergesort'); r=np.empty(len(a)); r[o]=np.arange(1,len(a)+1); sa=a[o]
    i=0
    while i<len(a):
        j=i
        while j+1<len(a) and sa[j+1]==sa[i]: j+=1
        if j>i: r[o[i:j+1]]=(i+j)/2+1
        i=j+1
    return r
def auc(s,y):
    r=_rank(s); n1=y.sum(); n0=len(y)-n1
    if n1==0 or n0==0: return np.nan
    return (r[y==1].sum()-n1*(n1+1)/2)/(n1*n0)
def nb_scores(X,y,pg,pages):
    """LOPO-Bernoulli-NB, gibt log-odds je Label."""
    s=np.zeros(len(y)); Xf=X.astype(float)
    tot1=Xf[y==1].sum(0); tot0=Xf[y==0].sum(0); n1=(y==1).sum(); n0=(y==0).sum()
    for p in pages:
        m=pg==p
        a1=tot1-Xf[m&(y==1)].sum(0); a0=tot0-Xf[m&(y==0)].sum(0); m1=n1-(m&(y==1)).sum(); m0=n0-(m&(y==0)).sum()
        p1=(a1+1)/(m1+2); p0=(a0+1)/(m0+2)
        w=np.log(p1)-np.log(1-p1)-np.log(p0)+np.log(1-p0); b=np.log(1-p1).sum()-np.log(1-p0).sum()+np.log((m1+1)/(m0+1))
        s[m]=Xf[m]@w+b
    return s
def perm_within(y,pg):
    y2=y.copy()
    for p in np.unique(pg):
        i=np.where(pg==p)[0]; y2[i]=rng.permutation(y[i])
    return y2
def test(X,y,pg,nperm=5000):
    pages=np.unique(pg); a=auc(nb_scores(X,y,pg,pages),y)
    null=np.array([auc(nb_scores(X,yy,pg,pages),yy) for yy in (perm_within(y,pg) for _ in range(nperm))])
    return a,(1+np.sum(null>=a))/(nperm+1),null
def pair(A,B,pages=None):
    es=[e for e in E if e['loc'] in (A,B) and (pages is None or e['page'] in pages)]
    pa={e['page'] for e in es if e['loc']==A}; pb={e['page'] for e in es if e['loc']==B}
    es=[e for e in es if e['page'] in pa&pb]
    return es
res={}
# --- Pharma ---
esP=pair('Lc','Lf'); X,y,pg=build(esP,'Lc')
a,p,null=test(X,y,pg)
res['pharma']=dict(n_A=int(y.sum()),n_B=int((1-y).sum()),seiten=len(set(pg)),auc=round(a,3),p=round(p,5),null_q95=round(float(np.quantile(null,.95)),3),null_q995=round(float(np.quantile(null,.995)),3))
# Positionskontrolle
rows=[];cur=None
for e in E:
    if e['page'] in ('f100r','f100v','f101v') and e['loc']=='Lf':
        if e['sep']=='@' and (cur is None or cur[0]!=e['page'] or not cur[2]): pass
    # Reihe = Folge von L-Einträgen ohne P dazwischen; erstes Lf je Reihe
first=[];rest=[];prev_is_L={} 
last=None
for e in E:
    if e['page'] not in ('f100r','f100v','f101v'): continue
    if e['loc']=='Lf':
        (first if last!='L' else rest).append(e); last='L'
    elif e['loc'].startswith('P'): last='P'
allfeat=sorted(set().union(*[featset(e['label']) for e in esP+first+rest])); vi={v:i for i,v in enumerate(allfeat)}
def mat(es):
    X=np.zeros((len(es),len(allfeat)))
    for i,e in enumerate(es):
        for v in featset(e['label']): X[i,vi[v]]=1
    return X
Xt=mat(esP); p1=(Xt[y==1].sum(0)+1)/(y.sum()+2); p0=(Xt[y==0].sum(0)+1)/((1-y).sum()+2)
w=np.log(p1)-np.log(1-p1)-np.log(p0)+np.log(1-p0)
sf=mat(first)@w; sr=mat(rest)@w; yy=np.r_[np.ones(len(sf)),np.zeros(len(sr))]; ss=np.r_[sf,sr]
apos=auc(ss,yy); nullp=[auc(ss,rng.permutation(yy)) for _ in range(5000)]
res['pharma']['positionskontrolle']=dict(n_reihenanfang=len(first),n_rest=len(rest),auc=round(apos,3),p=round((1+np.sum(np.array(nullp)>=apos))/5001,4),
    erste=[e['label'] for e in first])
# --- Bio ---
bio=['f75v','f77r','f77v','f82r','f82v','f83v','f84r']
esB=pair('Ln','Lt',bio); Xb,yb,pgb=build(esB,'Ln')
a,p,null=test(Xb,yb,pgb)
res['bio']=dict(n_A=int(yb.sum()),n_B=int((1-yb).sum()),seiten=len(set(pgb)),auc=round(a,3),p=round(p,5),null_q95=round(float(np.quantile(null,.95)),3),null_q995=round(float(np.quantile(null,.995)),3))
# --- Positivkontrolle ---
def plant(es,A,t):
    out=[]
    for e in es:
        e2=dict(e); hit=rng.random()<(t if e['loc']==A else 1-t)
        e2['label']=e['label']+('m' if hit else ''); out.append(e2)
    return out
pk={}
for name,es,A in (('pharma',esP,'Lc'),('bio',esB,'Ln')):
    pk[name]={}
    for t in (0.6,0.7,0.8):
        ok=0;aucs=[]
        for r in range(200):
            X2,y2,pg2=build(plant(es,A,t),A); a2=auc(nb_scores(X2,y2,pg2,np.unique(pg2)),y2); aucs.append(a2)
            ok+= (a2>=max(0.65,res[name]['null_q995']))   # kritischer Wert = 99,5-%-Quantil der Null aus den echten Daten (Marke ist unter Null mitpermutiert)
        pk[name][str(t)]=dict(nachweis=ok/200,auc_mittel=round(float(np.mean(aucs)),3))
        print(name,t,pk[name][str(t)],flush=True)
res['positivkontrolle']=pk
for k in ('pharma','bio'):
    r=res[k]; r['nachweisquote_70']=pk[k]['0.7']['nachweis']
    erfolg=r['auc']>=0.65 and r['p']<0.005 and (k!='pharma' or r['positionskontrolle']['p']>=0.05)
    r['urteil']='ja' if erfolg else ('nein' if r['nachweisquote_70']>=0.8 else 'nicht entscheidbar')
save('m1b.json',res); print(json.dumps({k:v for k,v in res.items() if k!='positivkontrolle'},ensure_ascii=False,indent=1))
