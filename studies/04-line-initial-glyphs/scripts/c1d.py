"""C1-Ursache, Teil d: Ist die Selbstvermeidung senkrecht nur am Zeilenanfang oder an jeder Spalte? Plus Zerlegung Diagonale/Gruppe."""
import numpy as np,collections,json
from c1a import L,pages,pairs,MID,G1,rng
TOK=__import__('zz').TOK
P=pairs(MID)
groups=collections.defaultdict(list)
for i,d in enumerate(L): groups[(d['page'],d['pc'])].append(i)
def vtest(feat,P,nperm=500,strata=groups):
    lab=np.array([feat(d) for d in L],dtype=object)
    ok=[(a,b) for a,b in P if lab[a] is not None and lab[b] is not None]
    st=lambda l:np.mean([l[a]==l[b] for a,b in ok])
    o=st(lab); s=[]
    for _ in range(nperm):
        l2=lab.copy()
        for idx in strata.values():
            idx=[i for i in idx if lab[i] is not None]
            v=l2[idx]; rng.shuffle(v); l2[idx]=v
        s.append(st(l2))
    s=np.array(s); return dict(n=len(ok),obs=round(float(o),4),erw=round(float(s.mean()),4),OE=round(float(o/s.mean()),3),p_klein=float((1+(s<=o).sum())/(nperm+1)))
def wt(k,last=False):
    def f(d):
        if len(d['ws'])<=abs(k) if k<0 else len(d['ws'])<=k: return None
        t=TOK.findall(d['ws'][k]); return t[-1] if last else t[0]
    return f
out={}
out['Wort1_Anfang']=vtest(wt(0),P)
out['Wort1_Gruppe']=vtest(lambda d:d['ft'] in G1,P)
out['Wort2_Anfang']=vtest(wt(1),P)
out['Wort3_Anfang']=vtest(wt(2),P)
out['Wort1_Ende']=vtest(wt(0,True),P)
out['letztes_Wort_Anfang']=vtest(wt(-1),P)
out['letztes_Wort_Ende']=vtest(wt(-1,True),P)
out['Wort1_ganz']=vtest(lambda d:d['fw'],P)
out['Wort2_ganz']=vtest(lambda d:d['ws'][1] if len(d['ws'])>1 else None,P)
out['Wort1_ohne_Erstzeichen']=vtest(lambda d:d['fw'][len(d['ft']):] or None,P)
# waagrecht: Wort1 vs Wort2 derselben Zeile (Permutation der Wort2-Anfänge innerhalb Seite)
hz=[(TOK.findall(d['ws'][0])[0],TOK.findall(d['ws'][1])[0],d['page']) for d in L if len(d['ws'])>1 and d['pos']>=1]
o=np.mean([a==b for a,b,_ in hz]); bypg=collections.defaultdict(list)
for i,(_,b,p) in enumerate(hz): bypg[p].append(i)
s=[]
for _ in range(300):
    bb=[b for _,b,_ in hz]
    for idx in bypg.values():
        v=[bb[i] for i in idx]; rng.shuffle(v)
        for i,x in zip(idx,v): bb[i]=x
    s.append(np.mean([a==b for (a,_,_),b in zip(hz,bb)]))
out['waagrecht_W1_W2_Anfang']=dict(obs=round(float(o),4),erw=round(float(np.mean(s)),4),OE=round(float(o/np.mean(s)),3))
for k,v in out.items(): print(k,v,flush=True)
json.dump(out,open('c1d.json','w'),indent=1)
