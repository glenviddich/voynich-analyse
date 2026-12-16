"""Modell E = D, aber frische Wörter auch INNERHALB des Worts mit Anschlussregel verkettet (Baustein ~ letztes Zeichen des vorigen Bausteins)."""
import sys,random,itertools; sys.path.insert(0,'.')
from k3 import *
random.seed(139)
def genE(q,mut,K,beta,n=22000):
    words=[]
    while len(words)<n:
        prev=''.join(words[-1]) if words else None
        if words and random.random()<q:
            cands=words[-K:]; ws=[fitw(prev,''.join(c),beta) for c in cands]
            parts=random.choices(cands,ws)[0][:]
            if random.random()<mut:
                j=random.randrange(len(parts))
                parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh(parts[j-1] if j>0 else prev,C=True)
            words.append(parts)
        else:
            k=random.choices(upk,upv)[0]; ps=[fresh(prev,C=True)]
            for _ in range(k-1): ps.append(fresh(ps[-1],C=True))
            words.append(ps)
    return [''.join(p) for p in words]
if __name__=='__main__':
    VW=[w for l in VLINES for w in l]; v=allstats(VW)
    for q,mut in itertools.product((0.8,0.9),(0.6,0.8)):
        s=allstats(genE(q,mut,10,1.0)); d=dist(s,v)
        print(f'E q={q} mut={mut} Abstand {sum(d.values()):.1f}');print('  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()));print('  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()),flush=True)
