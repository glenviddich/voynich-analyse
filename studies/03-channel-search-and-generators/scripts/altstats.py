"""Wörtliche Kopie der 9 Kennzahlen aus tierkreis/skripte (sig.metrics, sig.lev1, k1.bench, k2.allstats, k2.dist),
ohne deren Modul-Kopf (der lädt Korpora aus einem alten Scratch-Pfad). Saat wie k3 nicht nötig für Vergleich."""
import re,math,random
from collections import Counter,defaultdict
N=36000
TOK1=re.compile(r'cth|ckh|cph|cfh|ch|sh|[a-z]')   # k1.TOK
def lev1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    i=0
    while i<len(a) and a[i]==b[i]: i+=1
    return a[i:]==b[i+1:]
def metrics(ws):
    ws=[w for w in ws if w][:N]
    c1=Counter(ch for w in ws for ch in w); n1=sum(c1.values())
    h1=-sum(v/n1*math.log2(v/n1) for v in c1.values())
    big=Counter();ctx=Counter()
    for w in ws:
        s='^'+w+'$'
        for i in range(len(s)-1): big[s[i:i+2]]+=1; ctx[s[i]]+=1
    nb=sum(big.values()); h2=-sum(v/nb*math.log2(v/ctx[k[0]]) for k,v in big.items())
    return dict(h1=h1,h2=h2,len=sum(map(len,ws))/len(ws))
def mi(pairs):
    j=Counter(pairs);a=Counter(x for x,_ in pairs);b=Counter(y for _,y in pairs);n=len(pairs)
    return sum(c/n*math.log2(c*n/(a[x]*b[y])) for (x,y),c in j.items())
def bench(lines,tok,NT=20000,rnd=random):
    ws=[w for l in lines for w in l][:NT]
    c=Counter(ws); hapax=sum(v==1 for v in c.values())/len(c)
    pairs=[(tok(ws[i])[-1],tok(ws[i+1])[0]) for i in range(len(ws)-1)]
    sh=ws[:];rnd.shuffle(sh); sp=[(tok(sh[i])[-1],tok(sh[i+1])[0]) for i in range(len(sh)-1)]
    edge=mi(pairs)-mi(sp)
    h=len(ws)//2; nxt=defaultdict(Counter)
    for a,b in zip(ws[:h],ws[1:h]): nxt[a][b]+=1
    ok=sum(1 for a,b in zip(ws[h:],ws[h+1:]) if nxt[a] and nxt[a].most_common(1)[0][0]==b)/(len(ws)-h-1)
    wp=list(zip(ws,ws[1:])); wsh=list(zip(sh,sh[1:]))
    return dict(hapax=hapax,edge=edge,nextp=ok,wordmi=mi(wp)-mi(wsh))
def near(ws):
    return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
def allstats(ws,NT=15000,rnd=random):
    ws=[w for w in ws if w][:NT]
    m=metrics(ws); sh=ws[:];rnd.shuffle(sh); d=near(sh); nr=near(ws)
    lines=[ws[i:i+9] for i in range(0,len(ws),9)]
    b=bench(lines,lambda w:TOK1.findall(w),NT,rnd)
    return dict(r=m['h2']/m['h1'],L=m['len'],T=len(set(ws[:10000]))/10000,D=d,loc=nr/max(d,1e-9),hap=b['hapax'],edge=b['edge'],nxt=b['nextp'],wmi=b['wordmi'])
SC=dict(r=0.05,L=0.5,T=0.05,D=0.03,loc=0.1,hap=0.05,edge=0.03,nxt=0.01,wmi=0.1)
def dist(s,v): return {k:abs(s[k]-v[k])/SC[k] for k in SC}
