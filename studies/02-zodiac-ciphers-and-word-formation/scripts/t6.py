"""Kern-Generator K (schnell): frisches Wort = Kernwort aus Top-N Voynich-Typen (Gewicht Häufigkeit x P(Anfangsglyphe|Ende Vorwort)),
sonst lokale Kopie wie D; danach Mutation (Glyphe im Slot tauschen / Baustein ersetzen). Test: Starrheit + 8 andere Kennzahlen."""
import sys,random,itertools; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from k3 import *
from s2 import runs
random.seed(239)
VW=[w for l in VLINES for w in l]; c=Counter(VW)
# P(Anfangsglyphe | letzte Glyphe Vorwort)
pf={}
for a,cc in cond.items():
    t=sum(cc.values()); d=Counter()
    for u,v in cc.items(): d[firstT(u)]+=v
    pf[a]={k:v/t for k,v in d.items()}
def mkcore(N):
    core=c.most_common(N); byf=defaultdict(lambda:([],[]))
    for w,v in core:
        ws,vs=byf[firstTok(w)]; ws.append(runs(w) or [w]); vs.append(v)
    tot={f:sum(vs) for f,(ws,vs) in byf.items()}; return byf,tot
def genK(N,q,mut,K=10,n=22000):
    byf,tot=mkcore(N); fs=list(byf); words=[]
    while len(words)<n:
        prev=''.join(words[-1]) if words else None
        if words and random.random()<q:
            cands=words[-K:]; ws=[fitw(prev,''.join(x),1.0) for x in cands]; parts=random.choices(cands,ws)[0][:]
        else:
            p=pf.get(lastT(prev),{}) if prev else {}
            f=random.choices(fs,[tot[f]*(p.get(f,0)+1e-3) for f in fs])[0]
            ws,vs=byf[f]; parts=random.choices(ws,vs)[0][:]
        if random.random()<mut:
            j=random.randrange(len(parts)); parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh()
        words.append(parts)
    return [''.join(p) for p in words]
if __name__=='__main__':
    v=allstats(VW); res=[]
    for N,q,mut in itertools.product((30,100,300,1000,3000),(0.5,0.8),(0.6,0.9)):
        s=allstats(genK(N,q,mut)); d=dist(s,v); res.append((sum(d.values()),(N,q,mut),s,d))
        print(f'K N,q,mut={(N,q,mut)} Abstand {sum(d.values()):.1f}  r={s["r"]:.3f} T={s["T"]:.3f} hap={s["hap"]:.3f} loc={s["loc"]:.2f} edge={s["edge"]:.3f} L={s["L"]:.2f}',flush=True)
    res.sort(key=lambda x:x[0])
    for tot,par,s,d in res[:3]:
        print(f'BEST {par} {tot:.1f}\n  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()),'\n  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
