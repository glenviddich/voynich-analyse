"""Cohens Kappa für zwei Kodierungen (nur Fälle, in denen beide einen Wert haben)."""
from collections import Counter
def kappa(a,b,miss=('', '?', None)):
    P=[(x,y) for x,y in zip(a,b) if x not in miss and y not in miss]
    n=len(P)
    if n==0: return None,0
    po=sum(x==y for x,y in P)/n
    ca=Counter(x for x,_ in P); cb=Counter(y for _,y in P)
    pe=sum(ca[k]*cb[k] for k in set(ca)|set(cb))/n**2
    return (round((po-pe)/(1-pe),3) if pe<1 else None),n
