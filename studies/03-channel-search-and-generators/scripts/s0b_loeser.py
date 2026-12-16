"""Schritt 0b: Korpora laden, 4-Gramm-Modelle, Löser an Beda mit einfacher Ersetzung prüfen (muss lösen)."""
import random,time,json
from korpus import *
from loeser import *
out={}
for l in LANGS+['Beda']:
    ws=words(l); print(l,'Wörter',len(ws),'Zeichen',sum(map(len,ws)),flush=True)
ng=NGram('Latin'); print('Latein-Alphabet',''.join(ng.alpha))
s=letters('Beda',8000)
s=''.join(c for c in s if c in ng.idx)
perm=list(range(ng.L)); random.Random(5).shuffle(perm)
seq=[perm[ng.idx[c]] for c in s]; seqs=[seq[i:i+200] for i in range(0,len(seq),200)]
t=time.time(); r=evaluate(seqs,ng.L,ng,restarts=8,seed=1); dt=time.time()-t
inv={perm[ng.idx[c]]:c for c in ng.alpha}
acc=sum(r['key'][x]==inv.get(x) for x in seq)/len(seq)
print(f"Beda Ersetzung 8000 Z.: Zeichen richtig {acc:.3f}  S4a {r['S4a']:.3f}  Deckung {r['S4b']:.3f} (gemischt {r['S4b_sh']:.3f})  {dt:.1f}s")
dec=''.join(r['key'][x] for x in seq[:200]); print('Probe:',dec[:120]); print('Soll :',s[:120])
out['beda_subst']=dict(acc=acc,S4a=r['S4a'],S4b=r['S4b'],S4b_sh=r['S4b_sh'])
# zusätzlich: falsche Sprache (Deutsch-Modell) muss deutlich schlechter decken
ngd=NGram('German'); r2=evaluate(seqs,ng.L,ngd,restarts=8,seed=1)
print(f"Gleiche Chiffre mit Deutsch-Modell: S4a {r2['S4a']:.3f} Deckung {r2['S4b']:.3f}")
out['beda_subst_de']=dict(S4a=r2['S4a'],S4b=r2['S4b'])
json.dump(out,open('s0b_loeser.json','w'),indent=1)
