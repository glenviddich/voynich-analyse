"""Gemeinsame Bausteine: Labels, Fließtext, Label-Merkmale, Abgleichstufen, Seeds.
Konfiguration: BL_ZL (ZL-Datei), BL_ALT (Ordner mit tierkreis-Skripten + runs.pkl/slots.pkl für Modell D), BL_OUT (Datenordner)."""
import os,re,json,random
from collections import Counter,defaultdict
import bparse
from bparse import glyphs
OUT=os.environ.get('BL_OUT',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'))
SEED=20261124
P,E=bparse.load()
LTYPES=['Lz','Lf','Lc','Ls','Ln','Lt','L0']
def zlabel(e):
    """Label wie Zandbergen: ganzer Eintrag, Kommas = kein Leerzeichen, Punkte = Wortgrenze."""
    import bparse as b
    t=e['label']
    return t
# Label-String mit Kommas entfernt: aus Rohwörtern neu bauen
def labels(loc=None,pages=None):
    out=[]
    for e in E:
        if not e['loc'].startswith('L'): continue
        if loc and e['loc'] not in (loc if isinstance(loc,(list,tuple,set)) else [loc]): continue
        if pages and e['page'] not in pages: continue
        out.append(e)
    return out
def running(hand=None,quire=None,pages=None,loci=('P',)):
    """Fließtext-Einträge (P*), optional nach Hand/Lage/Seite."""
    out=[]
    for e in E:
        if not e['loc'].startswith(loci): continue
        m=e['meta']
        if hand and m.get('H')!=hand: continue
        if quire and m.get('Q') not in quire: continue
        if pages and e['page'] not in pages: continue
        out.append(e)
    return out
def toks_of(entries,regular=True):
    return [w for e in entries for w,u in zip(e['words'],e['unsure']) if not (regular and u)]
# ---- Label-Merkmale (fest laut Plan) ----
def anlaut(w):
    for p,c in (('ot','ot'),('ok','ok')):
        if w.startswith(p): return c
    if w.startswith('o'): return 'o+'
    if w.startswith('y'): return 'y'
    if w.startswith(('ch','sh')): return 'ch/sh'
    if w.startswith('d'): return 'd'
    if w.startswith('s'): return 's'
    return 'R'
def auslaut(w):
    if w.endswith('dy'): return 'dy'
    if w.endswith('y'): return 'y'
    if w.endswith(('al','ar','am')): return 'al/ar/am'
    if w.endswith(('ol','or')): return 'ol/or'
    if w.endswith(('aiin','ain')): return 'aiin/ain'
    return 'R'
def stamm(w):
    for p in ('ot','ok','o','y'):
        if w.startswith(p) and len(w)>len(p): return w[len(p):]
    return w
def feats(label):
    ws=label.split('.'); w=ws[0]; full=label.replace('.','')
    L=len(glyphs(full))
    return dict(an=anlaut(w),aus=auslaut(ws[-1]),len=min(L,9),hase='e' in full,nw=min(len(ws),3),stamm=stamm(w))
# ---- Abgleich ----
def ed1(a,b):
    """Editdistanz <=1 auf Glyphen."""
    A,B=glyphs(a),glyphs(b)
    if A==B: return True
    if abs(len(A)-len(B))>1: return False
    if len(A)==len(B): return sum(x!=y for x,y in zip(A,B))==1
    if len(A)>len(B): A,B=B,A
    for i in range(len(B)):
        if B[:i]+B[i+1:]==A: return True
    return False
def match(a,b,stufe):
    if stufe=='a': return a==b
    if stufe=='b': return ed1(a,b)
    if stufe=='c': return stamm(a)==stamm(b)
def save(name,obj):
    os.makedirs(OUT,exist_ok=True)
    json.dump(obj,open(os.path.join(OUT,name),'w'),ensure_ascii=False,indent=1,default=str)
