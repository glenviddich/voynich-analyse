"""Was senkt die Kopplung benachbarter Silben auf Voynich-Niveau (~1,9–2,0 bit) bei gleichem Inventar/Zipf?
Varianten je Sprache (Silbenstrom, Leerzeichen wie Voynich neu gesetzt): Silben pur / homophon x2 / x3 / Silbe auf Konsonanten+Vokalklasse reduziert."""
import sys,random; sys.path.insert(0,'.')
from collections import Counter
from h1 import load,vv
from s3 import syl,stats,R
from s4 import respace
random.seed(97)
def homo(U,k):
    return [[x+str(random.randrange(k)) for x in u] for u in U]
def reduce_(U,V,F):
    return [[''.join(('e' if c in F else 'i') if c in V else c for c in x) for x in u] for u in U]
if __name__=='__main__':
  v=stats(R)
  print(f'{"Variante":28} {"Invent":>6} {"Top10":>6} {"Top37":>6} {"Top100":>6} {"MI in":>6} {"MI über":>7}')
  print(f'{"VOYNICH":28} {v["inv"]:6} {100*v["c10"]:5.0f}% {100*v["c37"]:5.0f}% {100*v["c100"]:5.0f}% {v["miw"]:6.2f} {v["mia"]:7.2f}')
  for l in ['Latin','German','Italian','Albanian','Greek']:
      V,F=vv(l); U=[syl(w,V) for w in load(l)]
      for name,u in (('pur',U),('homophon x2',homo(U,2)),('homophon x3',homo(U,3)),('Vokalklasse e/i',reduce_(U,V,F))):
          s=stats(respace(u))
          print(f'{l+" "+name:28} {s["inv"]:6} {100*s["c10"]:5.0f}% {100*s["c37"]:5.0f}% {100*s["c100"]:5.0f}% {s["miw"]:6.2f} {s["mia"]:7.2f}')
