"""Prüfung 1: Ist Ous „Zipf-Anomalie" (alle Wortstichproben-Modelle steiler als Voynich) ein Schätzartefakt?
Idee: Ou fittet log f gegen log Rang über ALLE Ränge (Code), dominiert von Tausenden Hapax-Punkten. Wer aus der Häufigkeitsverteilung
eines Textes neu zieht (Unigramm), verliert Hapaxe -> Schwanz kürzer -> Steigung steiler. Gilt das genauso für echte Sprachen,
ist die „Anomalie" kein Voynich-Merkmal. Test: Bibel Latein/Deutsch/Italienisch/Hebräisch, je N = 36.374 Wörter (Ou-N),
Steigung Text vs. 30 Unigramm-Ziehungen; dazu Ränge 1–500 (Paper-Definition). Env OU_BIB = Ordner mit <Sprache>.xml."""
import os,sys,re,json,unicodedata; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from collections import Counter
import korpus_it,ou_metriken as om
BIB=os.environ['OU_BIB']; R=30
def bib(lang,n):
    t=open(os.path.join(BIB,lang+'.xml'),encoding='utf-8').read(); segs=re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>',t,flags=re.S)
    s=unicodedata.normalize('NFD',' '.join(segs).lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    w=[x for x in re.findall(r'[^\W\d_]+',s) if len(x)>=2]; m=len(w)//2; return w[m:m+n]
def prof(words):
    N=len(words); f=Counter(words); vu=list(f); p=np.array([f[x] for x in vu],float); p/=p.sum(); rs=np.random.RandomState(1)
    a=[];b=[];ty=[]
    for _ in range(R):
        s=[vu[i] for i in rs.choice(len(vu),N,p=p)]; a.append(om.zipf_fit(s)[0]); b.append(om.zipf500(s)); ty.append(len(set(s)))
    return dict(N=N,typen=len(f),hapax=sum(1 for v in f.values() if v==1),slope_alle=om.zipf_fit(words)[0],slope_500=om.zipf500(words),
                uni_slope_alle=float(np.mean(a)),uni_slope_500=float(np.mean(b)),uni_typen=float(np.mean(ty)),
                diff_alle=float(np.mean(a))-om.zipf_fit(words)[0],diff_500=float(np.mean(b))-om.zipf500(words))
out={}
w,_=korpus_it.load(korpus_it.IT,modus='ou'); N=len(w); out['Voynich_IT2a_ou']=prof(w)
w2,_=korpus_it.load(korpus_it.IT,modus='sauber'); out['Voynich_IT2a_sauber']=prof(w2)
for L in ['Latin','German','Italian','Hebrew']: out['Bibel_'+L]=prof(bib(L,N))
for k,v in out.items(): print(f"{k:22s} Typen {v['typen']:5d} Hapax {v['hapax']:5d} | alle Ränge: Text {v['slope_alle']:.3f} Unigr {v['uni_slope_alle']:.3f} Δ {v['diff_alle']:+.3f} | 1–500: Text {v['slope_500']:.3f} Unigr {v['uni_slope_500']:.3f} Δ {v['diff_500']:+.3f}")
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','p1_zipf_artefakt.json'),'w'),indent=1)
