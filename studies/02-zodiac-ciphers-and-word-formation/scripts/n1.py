"""Nomenklator auf Arabisch/Hebräisch (Bibel): Klartext-Wortformen nach Häufigkeitsrang auf Voynich-Wortformen abgebildet (Codebuch, gibt Voynich-Unigramme fast geschenkt).
N1: 1 Schlüssel | N2: 2 Schlüssel (2. Form = Voynich-Form mit Editdistanz 1 zur ersten, falls vorhanden), zufällig je Token
N3: N2 + 50 % Verschreiber (1 Glyphe im selben Slot getauscht) | N4: N3, aber Schlüsselwahl passend zum Ende des Vorworts (Anschlussregel)
Gemessen wird, was die SEQUENZ liefert: lokaler Kopierfaktor, Rand-MI, Folgewort%, Wort-MI (+ übrige Kennzahlen)."""
import sys,random,pickle; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from k2 import allstats,dist,VLINES,mutate_glyph,cond,lastT,firstT,RT
from sig import lev1
from h1 import load as bload
random.seed(137)
VW=[w for l in VLINES for w in l]
vc=Counter(VW); vtypes=[w for w,_ in vc.most_common()]
byLen=defaultdict(list)
for w in vtypes: byLen[len(w)].append(w)
def alt(w):
    for c in vtypes[:3000]:
        if c!=w and lev1(c,w): return c
    return mutate_glyph(w)
def codebook(ws):
    pc=Counter(ws); pt=[w for w,_ in pc.most_common()]
    # mehr Klartexttypen als Voynichtypen -> Rest bekommt mutierte Formen
    k1={}
    for i,w in enumerate(pt): k1[w]=vtypes[i] if i<len(vtypes) else mutate_glyph(random.choice(vtypes))
    k2={w:alt(c) for w,c in list(k1.items())[:3000]}
    for w,c in k1.items(): k2.setdefault(w,mutate_glyph(c))
    return k1,k2
def fit(prev,cand):
    c=cond.get(RT.findall(prev)[-1]) if prev else None
    if not c: return 0
    tot=sum(c.values()); f=RT.findall(cand)[0]
    return sum(v for u,v in c.items() if firstT(u)==f)/tot
def encode(ws,variant):
    k1,k2=codebook(ws); out=[]
    for w in ws:
        a,b=k1[w],k2[w]
        if variant=='N1': c=a
        elif variant in('N2','N3'): c=random.choice((a,b))
        else:
            prev=out[-1] if out else None; c=a if fit(prev,a)>=fit(prev,b) else b
        if variant in('N3','N4') and random.random()<0.5: c=mutate_glyph(c)
        out.append(c)
    return out
if __name__=='__main__':
    v=allstats(VW); print('VOYNICH  ',' '.join(f'{k}={x:.3f}' for k,x in v.items()))
    for lang in ('Arabic','Hebrew','Latin'):
        ws=bload(lang)
        for var in ('N1','N2','N3','N4'):
            s=allstats(encode(ws,var)); d=dist(s,v)
            print(f'{lang[:6]} {var}',' '.join(f'{k}={x:.3f}' for k,x in s.items()),f'| Abstand {sum(d.values()):.1f}',flush=True)
