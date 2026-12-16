"""Fairer Vergleich für feine Zerlegungen: gleiche mechanische 2er-Stückelung auch für Sprachen (Buchstaben), dann Kopplung innen/über + Überschuss."""
import sys,random; sys.path.insert(0,'.')
from h1 import load
from s3 import stats
from s6 import excess
random.seed(109)
def z4(w): return [w[i:i+2] for i in range(0,len(w),2)]
print(f'{"Sprache":12} {"Einh/W":>6} {"Invent":>6} {"in/über":>8} {"Überschuss":>10}')
for l in ['Latin','German','Italian','Czech','Greek','Albanian','Finnish']:
    U=[z4(w) for w in load(l)]; s=stats(U); r,b,e=excess(U)
    print(f'{l:12} {s["upw"]:6.2f} {s["inv"]:6} {s["miw"]/s["mia"]:8.2f} {e:10.2f}')
