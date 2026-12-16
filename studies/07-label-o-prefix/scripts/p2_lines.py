"""Zeilen des Fließtexts je Hand (P, C, R wie M1) für P2/P3; Lage = erste Zeile des Absatzes (<%>), weitere, oder ring (C*/R*)."""
from ocommon import *
def lines(hand):
    out=[]
    for e in running(hand):
        lage='ring' if e['loc'].startswith(('C','R')) else ('erste' if e['par'] else 'weitere')
        out.append(dict(page=e['page'],lage=lage,words=[(w,not u) for w,u in zip(e['words'],e['unsure'])]))
    return out
def vdecomp(w):
    s,p=tstrip(w); return (s,p in OPRE)
