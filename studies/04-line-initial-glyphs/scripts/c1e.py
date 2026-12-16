"""C1-Ursache, Teil e: (1) Klartext-Kontrolle: Latein/Deutsch auf Voynich-Zeilen gesetzt, senkrechte Selbstvermeidung Erstbuchstabe.
(2) Präfix-Test: Ist Erstwort ohne Erstzeichen öfter ein bekanntes Wort als ein Binnenwort ohne Erstzeichen?"""
import numpy as np,collections,json,re,os
from c1a import L,pages,pairs,MID,G1,rng
TOK=__import__('zz').TOK
BIB=os.environ.get('KS_BIB','../bib')
P=pairs(MID); groups=collections.defaultdict(list)
for i,d in enumerate(L): groups[(d['page'],d['pc'])].append(i)
def oe(lab,nperm=300):
    lab=np.array(lab,dtype=object); st=lambda l:np.mean([l[a]==l[b] for a,b in P]); o=st(lab); s=[]
    for _ in range(nperm):
        l2=lab.copy()
        for idx in groups.values(): v=l2[idx]; rng.shuffle(v); l2[idx]=v
        s.append(st(l2))
    s=np.array(s); return dict(obs=round(o,4),erw=round(float(s.mean()),4),OE=round(float(o/s.mean()),3),p_klein=float((1+(s<=o).sum())/(nperm+1)))
out={}
for lang in ('Latin','German'):
    t=open(os.path.join(BIB,lang+'.xml'),encoding='utf-8').read()
    ws=re.findall(r'[^\W\d_]+',' '.join(re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>',t,flags=re.S)).lower())
    for off in (0,200000):
        i=off; lab=[]
        for d in L: lab.append(ws[i][0]); i+=len(d['ws'])
        out[f'{lang}_{off}_Erstbuchstabe']=oe(lab)
        print(lang,off,out[f'{lang}_{off}_Erstbuchstabe'],flush=True)
# Präfix-Test
voc=collections.Counter(w for d in L for w in d['ws'][1:])
def rest_known(w):
    t=TOK.findall(w); r=''.join(t[1:]); return voc[r]>=5 if r else None
init=collections.defaultdict(list); mid=collections.defaultdict(list)
for d in L:
    if d['pos']<1: continue
    x=rest_known(d['fw'])
    if x is not None: init[d['ft']].append(x)
    for w in d['ws'][1:]:
        x=rest_known(w)
        if x is not None: mid[TOK.findall(w)[0]].append(x)
out['Praefix']={g:[len(init[g]),round(float(np.mean(init[g])),3),round(float(np.mean(mid[g])),3) if mid[g] else None] for g in ['d','o','y','q','s','t','p','sh','ch','k','l']}
print('Präfix: Erstzeichen: [n Zeilenanfang, Anteil Rest=bekanntes Wort am Zeilenanfang, dito Binnenwort]');print(out['Praefix'])
json.dump(out,open('c1e.json','w'),indent=1)
