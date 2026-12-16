"""a) Wie viel Steifheit steckt im Zipf-Kopf? r ohne Top-N-Typen; r bei gleichverteilt gezogenen Token aus den Typen.
b) Modell D2: wie D, aber mit Anteil g Kopie aus der GESAMTEN Vorgeschichte (Tokenweise = bevorzugte Anbindung -> Zipf-Kopf)."""
import sys,random,itertools; sys.path.insert(0,'.')
from collections import Counter
from k3 import *
random.seed(223)
VW=[w for l in VLINES for w in l]
def r(ws): m=metrics(ws); return m['h2']/m['h1']
c=Counter(VW[:15000])
print('Top-20:',' '.join(f'{w}({n})' for w,n in c.most_common(20)))
for N in (0,10,30,100,300):
    top=set(w for w,_ in c.most_common(N)); ws=[w for w in VW[:15000] if w not in top]
    print(f'ohne Top-{N:3}: r={r(ws):.3f}  Tokenanteil weg {100*(1-len(ws)/15000):.0f}%')
# Steifheit der Typen nach Häufigkeitsklasse
for lo,hi in ((1,1),(2,4),(5,19),(20,99),(100,10**6)):
    ty=[w for w,n in c.items() if lo<=n<=hi]; print(f'Typen mit {lo}-{hi} Vork.: n={len(ty):5} Länge {sum(map(len,ty))/len(ty):.2f} r(Typen)={r(ty):.3f}')
def genD2(q,mut,K,beta,g,n=22000):
    words=[]
    while len(words)<n:
        prev=''.join(words[-1]) if words else None
        if words and random.random()<q:
            if random.random()<g: parts=random.choice(words)[:]
            else:
                cands=words[-K:]; ws=[fitw(prev,''.join(x),beta) for x in cands]; parts=random.choices(cands,ws)[0][:]
            if random.random()<mut:
                j=random.randrange(len(parts))
                parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh()
            words.append(parts)
        else:
            k=random.choices(upk,upv)[0]; first=fresh(prev,C=True); words.append([first]+[fresh() for _ in range(k-1)])
    return [''.join(p) for p in words]
if __name__=='__main__':
    v=allstats(VW); res=[]
    for q,mut,g in itertools.product((0.8,0.9),(0.5,0.8),(0.0,0.3,0.6)):
        s=allstats(genD2(q,mut,10,1.0,g)); d=dist(s,v); res.append((sum(d.values()),(q,mut,g),s,d))
        print(f'D2 q,mut,g={(q,mut,g)} Abstand {sum(d.values()):.1f}  r={s["r"]:.3f} T={s["T"]:.3f} hap={s["hap"]:.3f} loc={s["loc"]:.2f} edge={s["edge"]:.3f}',flush=True)
    res.sort(key=lambda x:x[0])
    for tot,par,s,d in res[:2]:
        print(f'BEST {par} {tot:.1f}\n  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()),'\n  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
