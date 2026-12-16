"""Steifheit zerlegen. r=h2/h1 auf EVA-Zeichen mit ^/$ (wie sig.metrics).
1) r Token vs Typen, EVA-Zeichen vs Glyphen-Token
2) Beitrag je Übergangsklasse: Wortanfang ^->x, innerhalb Durchlauf, Durchlauf-Fuge im Wort, Wortende x->$
Vergleich Voynich vs Modell D (bestes k3) vs Latein (Beda)."""
import sys,re,math,random,pickle; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from k3 import genD,VLINES,metrics
from s2 import runs
random.seed(211)
C='../../../data/external/corp/'
VW=[w for l in VLINES for w in l][:15000]
D=[w for w in genD(0.8,0.8,10,1.0) if w][:15000]
BEDA=open(C+'bede.words').read().split()[:15000]
def r(ws): m=metrics(ws); return m['h2']/m['h1'],m['h1'],m['h2']
def classes(ws):
    """liefert (klasse, prev, next) für jeden Übergang in ^w$; Klassen über Durchlauf-Zerlegung"""
    out=[]
    for w in ws:
        rr=runs(w)
        if not rr: continue
        bounds=set(); p=0
        for x in rr[:-1]: p+=len(x); bounds.add(p)
        s='^'+w+'$'
        for i in range(len(s)-1):
            if i==0: k='anfang'
            elif i==len(s)-2: k='ende'
            elif i in bounds: k='fuge'
            else: k='innen'
            out.append((k,s[i],s[i+1]))
    return out
def decomp(ws):
    tr=classes(ws); n=len(tr)
    big=Counter((a,b) for _,a,b in tr); ctx=Counter(a for _,a,b in tr)
    res=defaultdict(float); cnt=Counter()
    for k,a,b in tr: res[k]+= -math.log2(big[(a,b)]/ctx[a]); cnt[k]+=1
    return {k:(cnt[k]/n, res[k]/cnt[k], res[k]/n) for k in ('anfang','innen','fuge','ende')}
if __name__=='__main__':
    for name,ws in (('Voynich',VW),('Modell D',D)):
        a=r(ws); t=r(list(set(ws)))
        print(f'{name:9} Token r={a[0]:.3f} (h1 {a[1]:.2f} h2 {a[2]:.2f}) | Typen r={t[0]:.3f} | Typen n={len(set(ws))}')
    print('Beda Token r=%.3f'%r(BEDA)[0])
    print('\nBeitrag zu h2 (Anteil Übergänge, mittl. bit je Übergang, Beitrag bit):')
    for name,ws in (('Voynich',VW),('Modell D',D)):
        d=decomp(ws); print(name,' | '.join(f'{k}: {100*a:.0f}% {b:.2f}bit ->{c:.3f}' for k,(a,b,c) in d.items()), ' Summe %.3f'%sum(c for _,_,c in d.values()))
    # Wortlängen-/Durchlaufzahl
    for name,ws in (('Voynich',VW),('Modell D',D)):
        rr=[runs(w) for w in ws]; rr=[x for x in rr if x]
        print(name,'Durchläufe/Wort',Counter(len(x) for x in rr).most_common(5))
