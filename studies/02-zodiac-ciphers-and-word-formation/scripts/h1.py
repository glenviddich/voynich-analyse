"""Modellfamilie 'vokallos + Ordnung + Vokalmarker' über viele Sprachen (Bibel-Parallelkorpus christos-c/bible-corpus).
Varianten je Sprache (danach beliebige 1:1-Chiffre, ändert Kennzahlen nicht):
 M0 Klartext | M1 vokallos, Anfangsvokal bleibt | M2 Konsonanten in Reihenfolge, Vokale -> Marker e (vorn) / i (hinten) an Ort
 M3 Konsonanten fest sortiert, Vokalanzahl als e-Lauf nach 1. Konsonant | M4 Konsonanten sortiert, Vokale als e/i-Marker-Block nach 1. Konsonant
Abstand zu Voynich über h2/h1, Länge, TTR, Dichte, PosB (Skalen 0,1 / 1 / 0,1 / 5 %-Pkt / 0,05)."""
import sys,random,re,unicodedata,glob,os; sys.path.insert(0,'.')
from sig import metrics,lev1,VOY,N
random.seed(79)
BIB='../../../data/external/bib/'
NN=20000
def load(lang):
    t=open(BIB+lang+'.xml',encoding='utf-8').read()
    segs=re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>',t,flags=re.S)
    s=' '.join(segs).lower()
    s=unicodedata.normalize('NFD',s)
    if lang not in('Hebrew','Arabic'): s=''.join(c for c in s if not unicodedata.combining(c))
    else: s=''.join(c for c in s if not unicodedata.combining(c) and not ('ً'<=c<='ٟ') and not ('֑'<=c<='ׇ'))
    ws=re.findall(r'[^\W\d_]+',s)
    return ws[:NN]
VOW={'latin':set('aeiouy'),'Greek':set('αεηιουω'),'Hebrew':set('אוי'),'Arabic':set('اوىي')}
FRONT={'latin':set('eiy'),'Greek':set('εηι'),'Hebrew':set('י'),'Arabic':set('يى')}
def vv(lang): k=lang if lang in VOW else 'latin'; return VOW[k],FRONT[k]
def M1(ws,V,F): return [x for x in (w[0]+''.join(c for c in w[1:] if c not in V) for w in ws) if x]
def M2(ws,V,F): return [''.join(('e' if c in F else 'i') if c in V else c for c in w) for w in ws]
def order_of(ws,V):
    from collections import Counter
    c=Counter(ch for w in ws for ch in w if ch not in V); return {ch:i for i,(ch,_) in enumerate(c.most_common())}
def M3(ws,V,F,O):
    out=[]
    for w in ws:
        cs=sorted([c for c in w if c not in V],key=lambda c:O.get(c,99)); nv=sum(c in V for c in w)
        out.append((cs[0] if cs else '')+'e'*nv+''.join(cs[1:]) if cs else 'e'*nv)
    return [x for x in out if x]
def M4(ws,V,F,O):
    out=[]
    for w in ws:
        cs=sorted([c for c in w if c not in V],key=lambda c:O.get(c,99))
        mk=''.join(sorted(('e' if c in F else 'i') for c in w if c in V))
        out.append((cs[0] if cs else '')+mk+''.join(cs[1:]))
    return [x for x in out if x]
def near(ws):
    return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
def stats(ws):
    ws=ws[:NN]; m=metrics(ws); sh=ws[:]; random.shuffle(sh)
    return dict(r=m['h2']/m['h1'],L=m['len'],T=len(set(ws[:10000]))/10000,D=near(sh),P=m['posb'])
def dist(s,v): return abs(s['r']-v['r'])/0.1+abs(s['L']-v['L'])/1+abs(s['T']-v['T'])/0.1+abs(s['D']-v['D'])/0.05+abs(s['P']-v['P'])/0.05
if __name__=='__main__':
    v=stats(VOY[:NN]); print('Voynich',{k:round(x,3) for k,x in v.items()})
    langs=[l for l in ['Latin','German','Dutch','English','French','Italian','Spanish','Czech','Polish','Greek','Hebrew','Arabic','Turkish','Finnish','Hungarian','Albanian','Maori','Indonesian','Vietnamese'] if os.path.exists(BIB+l+'.xml')]
    res=[]
    print(f'{"Sprache":11} {"Modell":4} {"h2/h1":>6} {"Länge":>6} {"TTR":>5} {"Dichte":>7} {"PosB":>5} {"Abstand":>8}')
    for l in langs:
        ws=load(l)
        if len(ws)<15000: print(l,'zu wenig Wörter',len(ws)); continue
        V,F=vv(l); O=order_of(ws,V)
        for mn,f in (('M0',lambda x:x),('M1',lambda x:M1(x,V,F)),('M2',lambda x:M2(x,V,F)),('M3',lambda x:M3(x,V,F,O)),('M4',lambda x:M4(x,V,F,O))):
            s=stats(f(ws)); d=dist(s,v); res.append((d,l,mn,s))
            print(f'{l:11} {mn:4} {s["r"]:6.2f} {s["L"]:6.2f} {s["T"]:5.2f} {100*s["D"]:6.1f}% {s["P"]:5.2f} {d:8.1f}',flush=True)
    print('\nTop 10 (kleinster Abstand zu Voynich):')
    for d,l,mn,s in sorted(res,key=lambda x:x[0])[:10]: print(f'  {d:5.1f} {l} {mn}  h2/h1 {s["r"]:.2f} Länge {s["L"]:.2f} TTR {s["T"]:.2f} Dichte {100*s["D"]:.1f}% PosB {s["P"]:.2f}')
