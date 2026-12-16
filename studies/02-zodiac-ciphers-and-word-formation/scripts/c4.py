"""Periodentest bereinigt um Zeilenpositions-Effekt: Ist das Anfangszeichen an Position i und i+p ähnlicher als bei i+p±1? (Dip im Abstand p)"""
import sys,random,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(19)
P,E=load()
def js(a,b):
    ks=set(a)|set(b); na=sum(a.values()); nb=sum(b.values()); d=0
    for k in ks:
        p=a[k]/na; q=b[k]/nb; m=(p+q)/2
        if p>0: d+=p*math.log(p/m)/2
        if q>0: d+=q*math.log(q/m)/2
    return d
def dips(lines,maxi=10):
    pos=defaultdict(Counter)
    for ws in lines:
        for i,w in enumerate(ws[1:maxi+1],1): pos[i][w[:2] if w[:2] in('ch','sh','qo','ok','ot') else w[0]]+=1
    res={}
    for p in range(2,7):
        v=[]
        for i in range(1,maxi-p):
            if i+p+1>maxi: break
            v.append((js(pos[i],pos[i+p-1])+js(pos[i],pos[i+p+1]))/2-js(pos[i],pos[i+p]))
        res[p]=sum(v)/len(v) if v else 0
    return res
for key in ('H','Q'):
    G=defaultdict(list)
    for e in E:
        if e['loc'].startswith('P') and P[e['page']].get(key): G[P[e['page']][key]].append(e['words'])
    print(f'== {key}: Dip(p) >0 heißt Abstand p ähnlicher als Nachbarabstände; Null: Wortfolge je Zeile gemischt')
    for u,ls in sorted(G.items()):
        if sum(map(len,ls))<1500: continue
        o=dips(ls); nl=defaultdict(list)
        for _ in range(200):
            sh=[]
            for ws in ls: t=ws[1:]; random.shuffle(t); sh.append(ws[:1]+t)
            for p,v in dips(sh).items(): nl[p].append(v)
        print(f'  {u:>3}: '+' '.join(f'p{p}:{o[p]*1000:+.1f}(p={sum(x>=o[p] for x in nl[p])/200:.2f})' for p in o))
