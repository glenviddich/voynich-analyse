"""Leerzeichen-Test: Silbenstrom der Sprachen, Leerzeichen zufällig neu gesetzt (Voynich-Verteilung Einheiten/Wort).
Dann MI innerhalb/über 'Wort'. Echte Wortgrenzen: Verhältnis in/über >1,4. Zufällige Leerzeichen: ~1. Voynich: 0,91.
Plus: Kopplungsprofil Voynich: MI(Ende Wort i, Anfang Wort i+1) vs. MI(Ende Lauf, Anfang nächster Lauf im Wort)."""
import sys,random,pickle; sys.path.insert(0,'.')
from collections import Counter
from h1 import load,vv
from s3 import syl,stats,R
random.seed(89)
dist=Counter(len(r) for r in R); pop=list(dist.keys()); wts=[dist[k] for k in pop]
def respace(units_per_word):
    stream=[x for u in units_per_word for x in u]; out=[];i=0
    while i<len(stream):
        k=random.choices(pop,wts)[0]; out.append(stream[i:i+k]); i+=k
    return out
if __name__=='__main__':
  print(f'{"Sprache":12} {"echt in/über":>13} {"neu gesetzt in/über":>20}')
  v=stats(R); print(f'{"VOYNICH":12} {v["miw"]:5.2f}/{v["mia"]:5.2f}={v["miw"]/v["mia"]:4.2f}')
  for l in ['Latin','German','Italian','Czech','Greek','Albanian','Finnish','Indonesian','Turkish']:
      V,_=vv(l); U=[syl(w,V) for w in load(l)]
      a=stats(U); b=stats(respace(U))
      print(f'{l:12} {a["miw"]:5.2f}/{a["mia"]:5.2f}={a["miw"]/a["mia"]:4.2f}   {b["miw"]:5.2f}/{b["mia"]:5.2f}={b["miw"]/b["mia"]:4.2f}')
