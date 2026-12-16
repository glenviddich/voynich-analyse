"""Treffer-Prüfung für C1 (einziger Signal-Kanal, der ohne D steht): gleicher Schlüssel in beiden Hälften.
Schlüssel aus dem Löser auf ganz C1 (4 Neustarts), Deckung getrennt für Currier A / B und Hand 1 / Rest.
Null: 20 seiteninterne Zeilen-Permutationen von C1, gleich gelöst und gleich aufgeteilt. Treffer nur wenn beide Hälften über dem Null-Maximum.
Sprachen: die vier, in denen C1 im M4-Lauf über dem Null-Maximum lag (Latein, Hebräisch, Tschechisch, Spanisch)."""
import json,random,sys
from multiprocessing import Pool
from basis import *; from kanaele import extract; from messung import encode
from loeser import Problem,solve; import korpus
V=voynich(); C1=extract(V,wordch=[])['C1']
HALF={'A':lambda p:p['L']=='A','B':lambda p:p['L']=='B','H1':lambda p:p['H']=='1','Rest':lambda p:p['H']!='1'}
def job(a):
    lang,src=a; ng=korpus.NGram(lang)
    seqs=C1 if src=='V' else [random.Random(src*31+i).sample(list(s),len(s)) for i,s in enumerate(C1)]
    codes,n,_=encode(seqs); ll,m=solve(Problem(codes,n),ng,restarts=4,seed=3)
    out={}
    for h,f in HALF.items():
        s=''.join(''.join(ng.alpha[m[x]] for x in c) for c,p in zip(codes,V) if f(p)); out[h]=korpus.coverage(s,ng.words)
    return lang,str(src),out
if __name__=='__main__':
    jobs=[(l,s) for l in ('Latin','Hebrew','Czech','Spanish') for s in ['V']+list(range(20))]
    res={}
    with Pool(4) as p:
        for l,s,o in p.imap_unordered(job,jobs): res.setdefault(l,{})[s]=o
    out={}
    for l,d in res.items():
        nm={h:max(d[s][h] for s in d if s!='V') for h in HALF}
        out[l]=dict(V=d['V'],null_max=nm,treffer_AB=d['V']['A']>nm['A'] and d['V']['B']>nm['B'],treffer_H=d['V']['H1']>nm['H1'] and d['V']['Rest']>nm['Rest'])
        print(l,out[l],flush=True)
    json.dump(out,open('s12_c1_haelften_m4.json','w'),indent=1)
