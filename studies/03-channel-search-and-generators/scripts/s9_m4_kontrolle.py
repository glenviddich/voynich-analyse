"""M4-Positivkontrolle: Löser auf eingepflanzten Chiffren (Träger D). P1b (Slots 3+6, Kanal A11.3-6) und P3 (Akrostichon, C1),
Beda-Latein, eps 0 und 0.2, delta 1 und 1/2; Latein-Modell, 4 Neustarts wie im Voynich-Lauf."""
import json
from s1_kontrollen import make,V
from basis import fill; from kanaele import extract; from messung import encode
from loeser import evaluate; import korpus
ng=korpus.NGram('Latin'); out=[]
for sc,ch in (('P1b','A11.3-6'),('P3','C1'),('P1a','A1')):
    for eps,step in ((0.0,1),(0.2,1),(0.0,2)):
        T=fill(make(sc,'Beda',eps,step,5),V)
        seqs=extract(T,wordch=[])[ch] if ch=='C1' else extract(T,words_only=True,wordch=[ch])[ch]
        codes,n,_=encode(seqs); r=evaluate(codes,n,ng,restarts=4,seed=3)
        probe=''.join(r['key'][x] for x in codes[1][:60].tolist())
        out.append(dict(scheme=sc,eps=eps,step=step,S4a=r['S4a'],S4b=r['S4b'],S4b_sh=r['S4b_sh'],probe=probe)); print(out[-1],flush=True)
json.dump(out,open('s9_m4_kontrolle.json','w'),indent=1)
