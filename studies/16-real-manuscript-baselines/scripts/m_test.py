"""PLAN 3 und 4 am Voynich. Aufruf: m_test.py AUSGABE"""
import sys,json,re,numpy as np
import zz,kuerzel2,gedraengt,formel
from collections import Counter
L=[d for d in zz.lines()]; gl=zz.TOK.findall; out={}
print('== 3a wofuer steht m'); A={}
for n,f in (('alle',lambda d:True),('H1',lambda d:d['H']=='1'),('H2',lambda d:d['H']=='2'),('H3',lambda d:d['H']=='3')):
    Z=[d['ws'] for d in L if f(d)]; ns=len({tuple(gl(w))[:-1] for z in Z for w in z if gl(w)[-1]=='m'})
    r=[q for q in kuerzel2.rang2(Z,gl,'m') if q[1]>=max(3,.2*ns)]; A[n]=r[:8]
    print(n,'Staemme',ns,[(y,round(float(c),2),k) for c,k,y in r[:6]],'Vorsprung %.2f'%(r[0][0]/r[1][0]))
out['3a']={k:[(y,float(c),k2) for c,k2,y in v] for k,v in A.items()}
print('Vergleich: andere Endglyphen, alle Haende')
Z=[d['ws'] for d in L]
for X in 'lrnsdg':
    ns=len({tuple(gl(w))[:-1] for z in Z for w in z if gl(w)[-1]==X}); r=[q for q in kuerzel2.rang2(Z,gl,X) if q[1]>=max(3,.2*ns)]; print(' ',X,[(y,round(float(c),2)) for c,k,y in r[:4]])
print('== 3b gedraengte Zeile'); out['3b']={}
G=[d for d in L if not d['gap'] and not d['last']]
for n,f in (('alle',lambda d:True),('H1',lambda d:d['H']=='1'),('H2',lambda d:d['H']=='2'),('H3',lambda d:d['H']=='3')):
    K=[d for d in G if f(d)]; r=gedraengt.test([d['ws'] for d in K],[d['page'] for d in K],gl,{'m'},10000); out['3b'][n]=r; print(n,r)
print('== 4 Formeln'); P,M=formel.voy(); out['4']={}
def norm(w): return w.replace('cph','cth').replace('cfh','ckh').replace('p','t').replace('f','k')
Gr={'alle':lambda m:True,'Q20':lambda m:m[0]=='3' and m[2]=='S','KraeuterH1':lambda m:m[0]=='1' and m[2]=='H','BadH2':lambda m:m[0]=='2' and m[2]=='B'}
for g,f in Gr.items():
    X=[p for p,m in zip(P,M) if f(m)]; Y=[[[norm(w) for w in z] for z in p] for p in X]
    for s,q,tag in (('anfang',Y,'norm'),('anfang',X,'roh'),('ende',X,'roh')):
        r=formel.test(q,s,5000)
        if not r: continue
        h=[formel.test(q[i::2],s,500) for i in(0,1)]; out['4'][f'{g}|{s}|{tag}']=dict(r,haelften=[x and x['best'] for x in h])
        print(g,s,tag,'n %d O/E %.2f z %.1f p %.4f'%(r['n'],r['oe'],r['z'],r['p']),r['best'],'| Haelften',[x and x['best'][:3] for x in h])
json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False,default=float)
