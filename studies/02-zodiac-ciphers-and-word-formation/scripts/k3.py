"""Modell D = Wort-Kopie (A) + Anschlussregel an der Wortgrenze: frisches Wort beginnt mit Baustein ~ P(.|letztes Zeichen Vorwort);
kopiertes Wort wird aus den letzten K Wörtern gewichtet nach Passung seines Anfangs zum Vorwort gewählt (Gewicht^beta).
Gittersuche über q, mut, K, beta. Gleiche 9 Kennzahlen wie k2."""
import sys,random,itertools,pickle; sys.path.insert(0,'.')
from k2 import *
random.seed(131)
firstTok=lambda w:RT.findall(w)[0]
def fitw(prev,cand,beta):
    if prev is None: return 1.0
    c=cond.get(lastT(prev))
    if not c: return 1.0
    tot=sum(c.values()); f=firstTok(cand)
    p=sum(v for u,v in c.items() if firstT(u)==f)/tot
    return (p+1e-3)**beta
def genD(q,mut,K,beta,n=22000):
    words=[]
    while len(words)<n:
        prev=''.join(words[-1]) if words else None
        if words and random.random()<q:
            cands=words[-K:]; ws=[fitw(prev,''.join(c),beta) for c in cands]
            parts=random.choices(cands,ws)[0][:]
            if random.random()<mut:
                j=random.randrange(len(parts))
                parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh()
            words.append(parts)
        else:
            k=random.choices(upk,upv)[0]; first=fresh(prev,C=True); words.append([first]+[fresh() for _ in range(k-1)])
    return [''.join(p) for p in words]
if __name__=='__main__':
    VW=[w for l in VLINES for w in l]; v=allstats(VW)
    res=[]
    for q,mut,K,beta in itertools.product((0.6,0.8),(0.5,0.8),(5,10),(1.0,3.0)):
        s=allstats(genD(q,mut,K,beta)); d=dist(s,v); res.append((sum(d.values()),(q,mut,K,beta),s,d)); print(f"{(q,mut,K,beta)} {sum(d.values()):.1f}",flush=True)
    res.sort(key=lambda x:x[0])
    for tot,par,s,d in res[:3]:
        print(f'D q,mut,K,beta={par} Gesamtabstand {tot:.1f}')
        print('  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()))
        print('  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
    pickle.dump(res[:5],open('k3_best.pkl','wb'))
