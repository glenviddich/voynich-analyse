"""Plan 7 (Kanalsuche B, Teiltext KS_SUBL, Null G_B aus KS_GPARFILE), abgeleitet aus k5. Kanalsuche 5, N1: 200 Modell-G-Texte (GPAR) auf Voynichs Seiten/Zeilen zugeschnitten, gleiche Kanal-Extraktion, M1/M2 (20 Mischungen je Kanal statt 100,
Mittelwert der Mischungen ist bei ~37k Symbolen schon nach 20 stabil; Rechenzeit). Saat je Text = 10000+i (reproduzierbar für Hälften)."""
import json,sys,time
from multiprocessing import Pool
from basis import *; from kanaele import *; from messung import *
V=voynich_sub(); nW=sum(len(l) for p in V for l in p['lines'])
def one(i):
    D=fill(genGsub_words(nW,10000+i),V); ch=extract(D)
    return i,{k:dict(S1=r['S1'],I1=r['I1'],S2=r['S2'],n=r['n'],I=list(map(float,r['I']))) for k,r in ((k,measure(v,nsh=20,seed=i,full=False)) for k,v in ch.items())}
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 200
    import os; out=json.load(open('k7_null.json')) if os.path.exists('k7_null.json') else {}
    out={int(k):v for k,v in out.items()}; todo=[i for i in range(N) if i not in out]; print('fehlen',len(todo),flush=True)
    t=time.time()
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 3,maxtasksperchild=3) as p:
        for i,r in p.imap_unordered(one,todo):
            out[i]=r
            if len(out)%10==0: print(len(out),round(time.time()-t),flush=True); json.dump(out,open('k7_null.json','w'))
    json.dump(out,open('k7_null.json','w'))
