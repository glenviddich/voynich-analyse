"""Drift-Test: ot-Anlaut und e-Haltigkeit von Labels entlang der Seitenfolge, je Kapitel; Vergleich Fließtext."""
import sys,random; sys.path.insert(0,'.')
from parse import load
from collections import defaultdict
random.seed(5)
P,E=load(); order={p:i for i,p in enumerate(P)}
NAME={'Z':'Tierkreis','P':'Pharma','B':'Bio','A':'Astro','C':'Kosmo','H':'Kräuter','T':'Text','S':'Sterne/Rezepte'}
def feat(w): return (w.startswith('ot'), w.count('e')>=1, w.startswith('ok'))
def rankcorr(x,y):
    import math
    def rk(v):
        s=sorted(range(len(v)),key=lambda i:v[i]);r=[0]*len(v)
        i=0
        while i<len(s):
            j=i
            while j+1<len(s) and v[s[j+1]]==v[s[i]]: j+=1
            for k in range(i,j+1): r[s[k]]=(i+j)/2
            i=j+1
        return r
    a,b=rk(x),rk(y);ma,mb=sum(a)/len(a),sum(b)/len(b)
    return sum((p-ma)*(q-mb) for p,q in zip(a,b))/math.sqrt(sum((p-ma)**2 for p in a)*sum((q-mb)**2 for q in b))
def test(sec,kind):
    by=defaultdict(list)
    for e in E:
        I=P[e['page']].get('I')
        if I!=sec: continue
        isl=e['loc'].startswith('L')
        if (kind=='L')!=isl: continue
        ws=e['words'][:1] if isl else e['words']
        by[e['page']]+=ws
    pages=sorted([p for p in by if len(by[p])>=4],key=order.get)
    if len(pages)<5: return None
    out=[]
    for fi,fn in ((0,'ot'),(1,'e')):
        share=[sum(feat(w)[fi] for w in by[p])/len(by[p]) for p in pages]
        r=rankcorr(list(range(len(pages))),share)
        null=[]
        for _ in range(2000):
            idx=list(range(len(pages)));random.shuffle(idx);null.append(abs(rankcorr(idx,share)))
        p=sum(x>=abs(r) for x in null)/len(null)
        h=len(pages)//2
        f1=sum(sum(feat(w)[fi] for w in by[q]) for q in pages[:h])/sum(len(by[q]) for q in pages[:h])
        f2=sum(sum(feat(w)[fi] for w in by[q]) for q in pages[h:])/sum(len(by[q]) for q in pages[h:])
        out.append(f'{fn}: 1.Hälfte {100*f1:4.0f}% → 2.Hälfte {100*f2:4.0f}%  rho={r:+.2f} p={p:.3f}')
    return len(pages),sum(len(by[p]) for p in pages),out
for sec in 'ZPBACHST':
    for kind in ('L','P'):
        r=test(sec,kind)
        if r: print(f'{NAME[sec]:14} {"Labels" if kind=="L" else "Text  "} Seiten={r[0]:3} N={r[1]:5} | '+' | '.join(r[2]))
