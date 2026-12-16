"""Einheiten + Wortschatz-Überlappung + Substitutions-Suche (pro Schreiber/Lage eigener Zeichenschlüssel?)."""
import sys,random,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(11)
P,E=load()
def units(key):
    u=defaultdict(list)
    for e in E:
        if e['loc'].startswith('P') or e['loc']=='Cc':
            k=P[e['page']].get(key)
            if k: u[k]+=e['words']
    return u
H=units('H'); Q=units('Q')
print('Hände:',{k:len(v) for k,v in sorted(H.items())})
print('Lagen:',{k:len(v) for k,v in sorted(Q.items())})
def cover(x,y):
    vx=set(x); return sum(w in vx for w in y)/len(y)
print('\nToken-Abdeckung (Anteil Tokens von Zeile-Hand, deren Wort bei Spalten-Hand vorkommt):')
hk=sorted(H)
print('    '+' '.join(f'{k:>6}' for k in hk))
for a in hk: print(f'{a:>3} '+' '.join(f'{cover(H[b],H[a]):6.2f}' for b in hk))
# Kontrolle: zufällig geteilte Hälften derselben Hand gleicher Größe
for a in hk:
    w=H[a][:]; h=len(w)//2
    print(f'Hand {a}: 1. vs 2. Hälfte Abdeckung {cover(w[:h],w[h:]):.2f}')
