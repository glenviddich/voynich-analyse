"""Eichung/Validierung von rang2: Regelvarianten auf den am Zeilenende gehaeuften Zeichen (Eichmenge), dann die gewaehlte Regel auf allen uebrigen Kuerzelzeichen (frische Menge)."""
import json,sys,hss
from collections import defaultdict,Counter
from kuerzel2 import rang2
import unicodedata
R=hss.laden(); gl=hss.glyphen
def wahr(k):
    A=R[k]['zeilen'];B=R[k[:-2]+'ex']['zeilen'];T=defaultdict(Counter)
    for a,b in zip(A,B):
        if len(a['ws'])!=len(b['ws']): continue
        for u,v in zip(a['ws'],b['ws']):
            g,h=gl(u),gl(v)
            if g!=h and h[:len(g)-1]==g[:-1]: T[g[-1]][''.join(h[len(g)-1:])]+=1
    return T
eich={(e['hs'],e['X']) for e in json.load(open('../daten/kuerzel_eichung.json'))}
def regel(r,ns,m,anteil,rein):
    return [q for q in r if q[1]>=max(m,anteil*ns) and (not rein or not any(unicodedata.combining(c) and c not in '\u0308\u030a' or c in 'ꝭɖꝰ᷑&ꝯ' for c in q[2]))]
fall=[]
for k in [k for k in R if k.startswith('corema') and k.endswith('/ab')]:
    T=wahr(k); Z=[x['ws'] for x in R[k]['zeilen']]
    for X,c in T.items():
        if X=='&' or sum(c.values())<15 or c.most_common(1)[0][1]<.7*sum(c.values()): continue
        ns=len({tuple(gl(w))[:-1] for z in Z for w in z if gl(w)[-1]==X}); fall.append((k,X,c.most_common(1)[0][0],ns,rang2(Z,gl,X),(k,X) in eich))
for m,a,rein in ((2,0,0),(3,0,0),(3,0,1),(3,.2,1),(5,.2,1),(3,.3,1)):
    o=[]
    for menge in(True,False):
        F=[f for f in fall if f[5]==menge]; t=u=n=0
        for k,X,w,ns,r,_ in F:
            y=[q[2] for q in regel(r,ns,m,a,rein)]
            if not y: continue
            n+=1;t+=y[0]==w;u+=w in y[:3]
        o.append(f'{"Eich" if menge else "Frisch"} {t}/{n} (Top3 {u}) von {len(F)}')
        if menge: continue
    print(m,a,rein,' | '.join(o))
# Abstand Platz1/Platz2 gegen Trefferquote, Regel 3/.2/rein
B=[]
for k,X,w,ns,r,e in fall:
    q=regel(r,ns,3,.2,1)
    if len(q)>1: B.append((float(q[0][0]/q[1][0]),q[0][2]==w,k,X,w,q[0][2],round(float(q[0][0]),2),e))
B.sort(); 
for i in range(0,len(B),max(1,len(B)//5)): b=B[i:i+max(1,len(B)//5)]; print('Vorsprung %.2f-%.2f'%(b[0][0],b[-1][0]),sum(x[1] for x in b),'/',len(b))
print([x for x in B if not x[1]])
