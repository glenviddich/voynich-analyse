"""Modell D3 = D, aber frische Bausteine positions- und fugengebunden:
 erster Baustein ~ P(.|Ende Vorwort) (wie D); Folgebaustein ~ P(Baustein | letzte Glyphe des vorigen Bausteins, ist letzter ja/nein) aus Voynich-Wörtern;
 Mutation 'Baustein ersetzen' nutzt dieselbe bedingte Tabelle; Glyphentausch im Slot nur in nicht-letzten Bausteinen (Wortenden bleiben regelhaft).
Frage: Trifft das Starrheit UND Formenvielfalt gleichzeitig?"""
import sys,random,itertools; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from k3 import *
random.seed(257)
VW=[w for l in VLINES for w in l]
T=defaultdict(Counter)
for r_ in R:
    for i in range(1,len(r_)): T[(lastT(r_[i-1]),i==len(r_)-1)][r_[i]]+=1
TL={k:(list(c),list(c.values())) for k,c in T.items()}
def nxt(prevu,islast):
    k=(lastT(prevu),islast)
    if k in TL: us,ws=TL[k]; return random.choices(us,ws)[0]
    return fresh()
def mut3(parts):
    j=random.randrange(len(parts)); last=j==len(parts)-1
    if random.random()<0.5 and not last: parts[j]=mutate_glyph(parts[j])
    elif j==0: parts[0]=fresh()
    else: parts[j]=nxt(parts[j-1],last)
    return parts
def genD3(q,mut,K=10,n=22000):
    words=[]
    while len(words)<n:
        prev=''.join(words[-1]) if words else None
        if words and random.random()<q:
            cands=words[-K:]; ws=[fitw(prev,''.join(x),1.0) for x in cands]; parts=random.choices(cands,ws)[0][:]
            if random.random()<mut: parts=mut3(parts)
        else:
            k=random.choices(upk,upv)[0]; parts=[fresh(prev,C=True)]
            for i in range(1,k): parts.append(nxt(parts[-1],i==k-1))
        words.append(parts)
    return [''.join(p) for p in words]
if __name__=='__main__':
    v=allstats(VW); res=[]
    for q,mut in itertools.product((0.6,0.7,0.8,0.9),(0.5,0.8)):
        s=allstats(genD3(q,mut)); d=dist(s,v); res.append((sum(d.values()),(q,mut),s,d))
        print(f'D3 q,mut={(q,mut)} Abstand {sum(d.values()):.1f}  r={s["r"]:.3f} T={s["T"]:.3f} hap={s["hap"]:.3f} loc={s["loc"]:.2f} edge={s["edge"]:.3f} L={s["L"]:.2f}',flush=True)
    res.sort(key=lambda x:x[0])
    for tot,par,s,d in res[:2]:
        print(f'BEST {par} {tot:.1f}\n  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()),'\n  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
