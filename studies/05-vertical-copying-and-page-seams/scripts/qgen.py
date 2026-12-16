"""Modell D (k3.genD, q 0,8 / mut 0,8 / K 10 / beta 1) zeilenweise im Voynich-Raster; D-2D: beim Kopieren mit Wahrscheinlichkeit v
Quelle = Wort der Zeile darüber (gleiche Seite) mit nächstliegendem Glyphen-Offset. v=0 ist exakt Modell D."""
import sys,random; sys.path.insert(0,'../scripts')
import os; _cwd=os.getcwd(); os.chdir('../scripts')
import k3
from k2 import RT,fresh,mutate_glyph,upk,upv
os.chdir(_cwd)
def genD2D(grid,v,q=0.8,mut=0.8,K=10,beta=1.0,seed=0):
    random.seed(seed); words=[]; above={}; out=[]
    for l in grid:
        up=above.get((l['page'],l['ln']-1)); cur=[]; x=0
        for _ in l['words']:
            prev=''.join(words[-1]) if words else None
            if words and random.random()<q:
                if up and random.random()<v:
                    parts=min(up,key=lambda e:abs(e[0]-x))[1][:]
                else:
                    cands=words[-K:]; ws=[k3.fitw(prev,''.join(c),beta) for c in cands]; parts=random.choices(cands,ws)[0][:]
                if random.random()<mut:
                    j=random.randrange(len(parts)); parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh()
            else:
                k=random.choices(upk,upv)[0]; parts=[fresh(prev,C=True)]+[fresh() for _ in range(k-1)]
            words.append(parts); cur.append((x,parts)); x+=len(RT.findall(''.join(parts)))+1
        above[(l['page'],l['ln'])]=cur
    return [''.join(p) for p in words]
