"""S1: Ist die Doppelung mehr als Häufigkeit? Kräuterseiten Currier A (ZL $I=H, $L=A), Fließtext.
Null: Token (inkl. unsicherer) innerhalb der Seite zufällig auf die vorhandenen Plätze verteilt, Zeilenlängen und Trenner-Positionen bleiben.
Zählt Hauptmaß (gleiches Wort direkt hintereinander, beide sauber, Trenner '.') und senkrecht (gleiches Wort an gleicher Stelle der Vorzeile).
Wortklassen: Familie (8 Formen), chol allein, chor allein, daiin. Zusätzlich weites Maß (Familie, Editabstand <=1, Trenner . oder ,).
5000 Permutationen, Seed 20261124. Ausgabe daten/s1.json inkl. Überschuss E je Seite."""
import sys,os,json,random; sys.path.insert(0,os.path.dirname(__file__))
import numpy as np, cc
from collections import defaultdict
NPERM=int(os.environ.get('NPERM',5000))
def pages_of(L):
    P=defaultdict(list)
    for d in L:
        if d['I']=='H' and d['L']=='A': P[d['page']].append(d)
    return P
CLASSES={'familie':cc.FAM,'chol':{'chol'},'chor':{'chor'},'daiin':{'daiin'}}
def count_page(lines, cls):
    """lines: Liste von (wörter, ok, trenner). Rückgabe dict klasse->(zeile, senkrecht), plus weit"""
    res={}
    for k,S in CLASSES.items():
        h=v=0
        for li,(w,ok,sp) in enumerate(lines):
            for i in range(1,len(w)):
                if sp[i]=='.' and ok[i] and ok[i-1] and w[i]==w[i-1] and w[i] in S: h+=1
            if li>0:
                pw,pok,_=lines[li-1]
                for i in range(min(len(w),len(pw))):
                    if ok[i] and pok[i] and w[i]==pw[i] and w[i] in S: v+=1
        res[k]=(h,v)
    wd=0
    for w,ok,sp in lines:
        for i in range(1,len(w)):
            if sp[i] in '.,' and ok[i] and ok[i-1] and w[i] in cc.FAM and w[i-1] in cc.FAM and cc.lev1(w[i],w[i-1]): wd+=1
    res['weit']=(wd,0)
    return res
def struct(P):
    S={}
    for p,ls in P.items():
        S[p]=[([t[0] for t in d['toks']],[t[1] for t in d['toks']],[t[2] for t in d['toks']]) for d in ls]
    return S
def shuffle_page(lines,rng):
    pool=[(w,o) for ws,oks,_ in lines for w,o in zip(ws,oks)]; rng.shuffle(pool); out=[];k=0
    for ws,oks,sp in lines:
        n=len(ws); seg=pool[k:k+n]; k+=n; out.append(([a for a,_ in seg],[b for _,b in seg],sp))
    return out
def run(S,nperm=NPERM,seed=cc.SEED):
    rng=random.Random(seed); pages=sorted(S)
    obs={p:count_page(S[p],None) for p in pages}
    keys=list(obs[pages[0]])
    null={k:np.zeros((nperm,len(pages),2)) for k in keys}
    for r in range(nperm):
        for j,p in enumerate(pages):
            c=count_page(shuffle_page(S[p],rng),None)
            for k in keys: null[k][r,j]=c[k]
    out={}
    for k in keys:
        o=np.array([obs[p][k] for p in pages],float)
        exp=null[k].mean(0); tot_o=o.sum(0); tot_n=null[k].sum(1)
        res={}
        for d,name in ((0,'zeile'),(1,'senkrecht')):
            e=tot_n[:,d].mean(); p_=(1+(tot_n[:,d]>=tot_o[d]).sum())/(nperm+1)
            res[name]=dict(beob=float(tot_o[d]),erw=round(float(e),2),verh=round(float(tot_o[d]/e),2) if e>0 else None,p=round(float(p_),5))
        res['E_seite']={p:round(float(o[j,0]-exp[j,0]),3) for j,p in enumerate(pages)}
        res['erw_seite']={p:round(float(exp[j,0]),3) for j,p in enumerate(pages)}
        out[k]=res
    return out,pages
if __name__=='__main__':
    L=cc.load(); P=pages_of(L); S=struct(P)
    out,pages=run(S)
    out['_n_seiten']=len(pages); out['_n_woerter']=sum(len(w) for p in S for w,_,_ in S[p])
    json.dump(out,open('../../10-chol-doubling-and-root-feature/data/s1.json','w'),indent=1)
    for k in ['familie','chol','chor','daiin','weit']:
        print(k,{n:out[k][n] for n in ('zeile','senkrecht')})
    print('Seiten',len(pages),'Wörter',out['_n_woerter'])
