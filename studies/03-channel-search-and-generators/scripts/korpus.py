"""Klartext-Korpora: Bibel (christos-c/bible-corpus, 8 Sprachen) + Beda (The Latin Library).
Leerzeichenfrei, nur Buchstaben, Kleinschreibung, Diakritika entfernt (Hebr./Arab.: Vokalzeichen entfernt, wie h1.py).
Hälfte 1 -> 4-Gramm-Modell, Hälfte 2 -> Wortliste (>=5 Buchstaben) für Wörterbuchdeckung."""
import os,re,glob,unicodedata,math
import numpy as np
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__))
BIB=os.environ.get('KS_BIB',os.path.join(HERE,'..','bib'))
LAT=os.environ.get('KS_LAT',os.path.join(HERE,'..','lat'))
LANGS=['Latin','Italian','German','French','Spanish','Czech','Hebrew','Arabic']
def norm(s,lang):
    s=unicodedata.normalize('NFD',s.lower())
    if lang in ('Hebrew','Arabic'): s=''.join(c for c in s if not unicodedata.combining(c) and not ('ً'<=c<='ٟ') and not ('֑'<=c<='ׇ'))
    else: s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('ß','ss')
    return re.findall(r'[^\W\d_]+',s)
_cache={}
def words(lang):
    if lang in _cache: return _cache[lang]
    if lang=='Beda':
        t=''
        for f in sorted(glob.glob(os.path.join(LAT,'bede*.html'))):
            h=open(f,encoding='latin-1').read(); h=re.sub(r'<[^>]*>',' ',h); t+=' '+h
        ws=norm(t,'Latin')
    else:
        t=open(os.path.join(BIB,lang+'.xml'),encoding='utf-8').read()
        segs=re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>',t,flags=re.S)
        ws=norm(' '.join(segs),lang)
    _cache[lang]=ws; return ws
def letters(lang,n=None,start=0):
    s=''.join(words(lang)); return s[start:start+n] if n else s[start:]
def genesis_de(n): return letters('German',n)   # Bibel beginnt mit Genesis
class NGram:
    """Zeichen-4-Gramm, logP(d|abc) mit add-k-Glättung, als dichtes Array [L,L,L,L]."""
    def __init__(self,lang,k=0.05):
        ws=words(lang); h=len(ws)//2
        s=''.join(ws[:h]); c=Counter(s)
        self.alpha=[a for a,v in c.most_common() if v/len(s)>=1e-4]
        self.idx={a:i for i,a in enumerate(self.alpha)}; L=len(self.alpha)
        x=np.array([self.idx.get(ch,-1) for ch in s]); x=x[x>=0]
        # Interpolierte Glättung (Jelinek-Mercer): ohne Rückfall bekämen unbekannte Kontexte Gleichverteilung,
        # und der Löser flüchtet in seltene Buchstaben ('xxzx'), siehe ERGEBNIS.md (v1-Lauf verworfen).
        def cond(order):
            if order==1:
                p=np.bincount(x,minlength=L).astype(float)+k; return p/p.sum()
            g=np.zeros(len(x)-order+1,np.int64)
            for j in range(order): g=g*L+x[j:len(x)-order+1+j]
            c=np.bincount(g,minlength=L**order).astype(float).reshape((L,)*order)
            tot=c.sum(axis=-1,keepdims=True)
            return np.where(tot>0,c/np.maximum(tot,1),1.0/L)
        P1,P2,P3,P4=cond(1),cond(2),cond(3),cond(4)
        P=0.55*P4+0.25*P3[None,:,:,:]+0.15*P2[None,None,:,:]+0.05*P1[None,None,None,:]
        self.LP=np.log(P)
        self.freq=np.bincount(x,minlength=L)/len(x)
        self.words=set(w for w in ws[h:] if 5<=len(w)<=14)
        self.L=L; self.lang=lang
def coverage(s,wordset,maxlen=14):
    """Anteil Zeichen in gierig gefundenen Wörterbuch-Treffern (>=5 Buchstaben, längster zuerst)."""
    i=0;cov=0;n=len(s)
    while i<n:
        hit=0
        for L in range(min(maxlen,n-i),4,-1):
            if s[i:i+L] in wordset: hit=L;break
        if hit: cov+=hit;i+=hit
        else: i+=1
    return cov/max(n,1)
