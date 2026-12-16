"""Verzerrungsfreie Kopplung: MI(benachbarte Einheiten) minus MI nach Mischen des Einheitenstroms (gleiches Inventar, gleiche Paarzahl)."""
import sys,random; sys.path.insert(0,'.')
from h1 import load,vv
from s3 import syl,R,mi
from s5 import reduce_
random.seed(101)
def excess(U,n=15000,reps=3):
    st=[x for u in U for x in u][:60000]
    pairs=list(zip(st,st[1:])); r=mi(random.sample(pairs,n))
    sh=[]
    for _ in range(reps):
        s=st[:];random.shuffle(s);p=list(zip(s,s[1:]));sh.append(mi(random.sample(p,n)))
    b=sum(sh)/len(sh); return r,b,r-b
print(f'{"Strom":28} {"MI":>5} {"gemischt":>8} {"Überschuss":>10}')
r,b,e=excess(R); print(f'{"VOYNICH Läufe":28} {r:5.2f} {b:8.2f} {e:10.2f}')
for l in ['Latin','German','Italian','Czech','Albanian','Greek','Finnish','Indonesian']:
    V,F=vv(l); U=[syl(w,V) for w in load(l)]
    for nm,u in (('Silben',U),('Silben Vokalklasse',reduce_(U,V,F))):
        r,b,e=excess(u); print(f'{l+" "+nm:28} {r:5.2f} {b:8.2f} {e:10.2f}')
