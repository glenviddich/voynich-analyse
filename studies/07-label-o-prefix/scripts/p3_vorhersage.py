"""P3: Sagt der Fließtext die Label-Quote des o-Präfixes voraus?
Modell = P2-Logit (Stamm als Effekt + Fuge + Position + Seite + Lage), am gesamten Fließtext derselben Hand angepasst; damit auch
seltene Stämme vorhergesagt werden können: Stamm-Effekte (Stämme mit >= 2 Vorkommen) mit Ridge λ=1 gegen die Anlaut-Klasse des Stamms
geschrumpft; fehlende Stämme = Mittel ihrer Anlaut-Klasse (Plan). Lesarten: (a) Zeilenanfang (Fuge ^, Position 1, Lage gemittelt über
Zeilenanfänge), (b) Wort mitten im Text ohne Vorwort (Position Mitte, Fuge gemittelt über alle Vorwort-Enden, Lage gemittelt).
Seite = Seite des Labels, wenn sie Fließtext der Hand trägt, sonst Mittel über Seiten. Bootstrap über Stämme (2.000), Rand 99,5 %.
Pharma (Hand 1) bestätigend; Tierkreis (Hand 4) nur beschreibend, weil P2-Mindestmenge in Hand 4 verfehlt (Abbruchregel 2)."""
import numpy as np
from p2_lines import *; from p2core import table
rng=np.random.default_rng(SEED+4)
def aclass(s):
    g=glyphs(s); f=g[0] if g else ''
    return f if f in ('ch','sh','k','t','p','f','e','d','a','l','r','s','y','cth','ckh','i','q','o') else 'R'
def fit(T):
    y=np.array([t['o'] for t in T],float); c=Counter(t['stamm'] for t in T)
    stems=sorted(s for s,v in c.items() if v>=2); si={s:i for i,s in enumerate(stems)}
    cols=[]; blocks={}
    def block(name,vals):
        u=sorted(set(vals)); blocks[name]={v:len(cols)+i for i,v in enumerate(u)}; cols.extend((name,v) for v in u)
    block('stamm',stems); block('klasse',[aclass(t['stamm']) for t in T])
    for fa in ('fuge','position','thema','lage'): block(fa,[t[fa] for t in T])
    X=np.zeros((len(T),len(cols)))
    for n,t in enumerate(T):
        if t['stamm'] in si: X[n,blocks['stamm'][t['stamm']]]=1
        X[n,blocks['klasse'][aclass(t['stamm'])]]=1
        for fa in ('fuge','position','thema','lage'): X[n,blocks[fa][t[fa]]]=1
    lam=np.array([1.0 if c[0]=='stamm' else 1e-2 for c in cols]); beta=np.zeros(len(cols))
    for _ in range(60):
        p=1/(1+np.exp(-(X@beta))); W=p*(1-p)+1e-9
        g=X.T@(y-p)-lam*beta; Hm=(X*W[:,None]).T@X+np.diag(lam)
        st=np.linalg.solve(Hm,g); beta+=st
        if np.max(np.abs(st))<1e-8: break
    return beta,blocks
def predict(beta,blocks,stem,page,ctx):
    """ctx: Liste (Gewicht, fuge, position, lage); Seite fest oder Mittel."""
    b0=beta[blocks['stamm'][stem]] if stem in blocks['stamm'] else 0.0
    b0+=beta[blocks['klasse'][aclass(stem)]] if aclass(stem) in blocks['klasse'] else 0.0
    pages=[(1.0,page)] if page in blocks['thema'] else PW
    p=0.0
    for wp,pg in pages:
        for w,fu,po,la in ctx:
            eta=b0+beta[blocks['thema'][pg]]+beta[blocks['fuge'][fu]]+beta[blocks['position'][po]]+beta[blocks['lage'][la]]
            p+=wp*w/(1+np.exp(-eta))
    return p
res={}
for name,locs,hand,quote in (('Pharma',['Lf','Lc'],'1',None),('Tierkreis',['Lz'],'4',None)):
    T=table(lines(hand),vdecomp); beta,blocks=fit(T)
    pc=Counter(t['thema'] for t in T); PW=[(v/len(T),k) for k,v in pc.items()]
    starts=Counter(t['lage'] for t in T if t['position']=='1'); ns=sum(starts.values())
    ctxA=[(v/ns,'^','1',la) for la,v in starts.items()]
    mid=Counter((t['fuge'],t['lage']) for t in T if t['fuge']!='^'); nm=sum(mid.values())
    ctxB=[(v/nm,fu,'mitte',la) for (fu,la),v in mid.items()]
    labs=[e for e in E if e['loc'] in locs]
    L=[(lstrip(e['label'].split('.')[0]),e['page']) for e in labs]
    real=100*np.mean([p!='' for (s,p),_ in L])
    known=set(t['stamm'] for t in T)
    pa=np.array([predict(beta,blocks,s,pg,ctxA) for (s,_),pg in L]); pb=np.array([predict(beta,blocks,s,pg,ctxB) for (s,_),pg in L])
    stems=np.array([s for (s,_),_ in L]); us=sorted(set(stems)); groups=[np.where(stems==u)[0] for u in us]
    def boot(pv):
        bs=[]
        for _ in range(2000):
            pick=rng.integers(0,len(us),len(us)); ii=np.concatenate([groups[k] for k in pick]); bs.append(100*pv[ii].mean())
        return np.percentile(bs,[0.5,50,99.5])
    ba,bb=boot(pa),boot(pb)
    r=dict(hand=hand,n_labels=len(L),echte_quote=round(real,1),stamm_im_fliesstext=round(100*np.mean([s in known for (s,_),_ in L]),1),
           a_zeilenanfang=dict(mittel=round(100*pa.mean(),1),bootstrap_0_5_50_99_5=[round(x,1) for x in ba]),
           b_textmitte=dict(mittel=round(100*pb.mean(),1),bootstrap_0_5_50_99_5=[round(x,1) for x in bb]),
           fliesstext_o_quote=round(100*np.mean([t['o'] for t in T]),1))
    ueber=real>ba[2] and real>bb[2]; trifft=abs(real-100*pa.mean())<=5 or abs(real-100*pb.mean())<=5
    r['urteil']=('bestätigt (label-eigen)' if ueber else ('widerlegt (gewöhnlich)' if trifft else 'weder noch'))+(' [nur beschreibend]' if hand=='4' else '')
    res[name]=r; print(name,r,flush=True)
save('p3.json',res)
