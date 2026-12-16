"""a) Starrheit nach Häufigkeitsklasse: Voynich vs Modell D vs Latein/Deutsch/Hebräisch/Arabisch (Bibel, gleiche Tokenzahl 15k).
b) Modell K: frische Wörter = Kernwortschatz (Top-N Voynich-Typen mit ihren Häufigkeiten) statt Baustein-Zufall; Rest wie D (lokale Kopie + Mutation + Anschluss).
   Frage: Wie klein darf der Kern sein, damit r=0,556 UND die übrigen Kennzahlen stimmen?"""
import sys,random,itertools; sys.path.insert(0,'.')
from collections import Counter
from k3 import *
from h1 import load as bload
from s2 import runs
random.seed(227)
VW=[w for l in VLINES for w in l]
def r(ws): m=metrics(ws); return m['h2']/m['h1']
def grad(ws):
    c=Counter(ws[:15000]); out=[]
    for lo,hi in ((1,1),(2,4),(5,19),(20,99),(100,10**6)):
        ty=[w for w,n in c.items() if lo<=n<=hi]; out.append(f'{r(ty):.2f}({len(ty)})' if len(ty)>3 else '  -  ')
    return f'Token {r(ws[:15000]):.3f} Typen {r(list(c)):.3f} | '+' '.join(out)
print('Starrheit je Häufigkeitsklasse 1 | 2-4 | 5-19 | 20-99 | 100+  (r der Typen, Anzahl)')
print(f'{"Voynich":9}',grad(VW))
print(f'{"Modell D":9}',grad([w for w in genD(0.8,0.8,10,1.0) if w]))
for L in ('Latin','German','Hebrew','Arabic'):
    try: print(f'{L:9}',grad(bload(L)))
    except Exception as e: print(L,'Fehler',e)
c=Counter(VW); 
def genK(N,q,mut,K,n=22000):
    core=c.most_common(N); cw=[w for w,_ in core]; cv=[v for _,v in core]
    split={w:(runs(w) or [w]) for w in cw}
    words=[]
    while len(words)<n:
        prev=''.join(words[-1]) if words else None
        if words and random.random()<q:
            cands=words[-K:]; ws=[fitw(prev,''.join(x),1.0) for x in cands]; parts=random.choices(cands,ws)[0][:]
        else:
            # Kernwort, gewichtet nach Häufigkeit x Anschluss
            ws=[v*fitw(prev,w,1.0) for w,v in zip(cw,cv)]; parts=split[random.choices(cw,ws)[0]][:]
        if random.random()<mut:
            j=random.randrange(len(parts)); parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh()
        words.append(parts)
    return [''.join(p) for p in words]
if __name__=='__main__':
    v=allstats(VW); res=[]
    for N,q,mut in itertools.product((30,100,300,1000),(0.5,0.8),(0.3,0.6)):
        s=allstats(genK(N,q,mut,10)); d=dist(s,v); res.append((sum(d.values()),(N,q,mut),s,d))
        print(f'K N,q,mut={(N,q,mut)} Abstand {sum(d.values()):.1f}  r={s["r"]:.3f} T={s["T"]:.3f} hap={s["hap"]:.3f} loc={s["loc"]:.2f} edge={s["edge"]:.3f} L={s["L"]:.2f}',flush=True)
    res.sort(key=lambda x:x[0])
    for tot,par,s,d in res[:3]:
        print(f'BEST {par} {tot:.1f}\n  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()),'\n  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
