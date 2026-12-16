"""Erklärt die Anschlussregel (Wortende -> nächster Wortanfang) das Doppelungsmuster? Für jedes Top-Wort:
Faktor = P(nächstes Wort beginnt wie w | Vorwort endet wie w) / P(Wort beginnt wie w), gemessen über alle Wortpaare OHNE w selbst.
Plus: Doppelungen bei Wörtern gleicher Rand-Klasse; Doppelungen im Modell D."""
import sys,re; sys.path.insert(0,'.')
from collections import Counter
from k1 import VLINES,TOK
from k3 import genD
f=lambda w:TOK.findall(w)[0]; l=lambda w:TOK.findall(w)[-1]
pairs=[(a,b) for ln in VLINES for a,b in zip(ln,ln[1:])]
base=Counter(f(b) for a,b in pairs); nb=len(pairs)
TOP=['daiin','ol','chedy','aiin','shedy','chol','or','chey','ar','s','qokeedy','qokeey']
for w in TOP:
    sub=[(a,b) for a,b in pairs if l(a)==l(w) and a!=w and b!=w]
    p=sum(f(b)==f(w) for a,b in sub)/len(sub); p0=base[f(w)]/nb
    print(f'{w:8} Ende {l(w):3} -> Anfang {f(w):3}: Faktor {p/p0:.2f}')
D=[w for w in genD(0.8,0.8,10,1.0) if w]
c=Counter(D); dl=[D[i:i+9] for i in range(0,len(D),9)]
print('\nModell D Doppelungen (beob / erwartet bei Zufall):')
for w,_ in c.most_common(8):
    o=sum(1 for ln in dl for a,b in zip(ln,ln[1:]) if a==w==b); e=c[w]**2/len(D)*8/9
    print(f'  {w:8} {o}/{e:.1f}')
