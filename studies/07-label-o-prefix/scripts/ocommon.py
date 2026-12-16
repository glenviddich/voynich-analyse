"""o-Präfix-Plan (opraefix/PLAN.md, 24.11.2026): gemeinsame Bausteine.
Konfiguration über Umgebung: BL_ZL (ZL 3b), OP_BILDER (Ordner bilder/skripte), OP_OUT (Datenordner).
Zerlegung unverändert aus m1o.py: Label-Präfix ∈ {ot, ok, o, keins} (nur erstes Label-Wort, Rest muss nichtleer sein).
Textwort-Zerlegung für P1/P2: Präfix ∈ {qot, qok, qo, ot, ok, o, keins}, Stamm = Rest (nichtleer)."""
import os,sys,json
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.environ.get('OP_BILDER',os.path.join(HERE,'..','..','06-labels-versus-images','scripts')))
os.environ.setdefault('BL_ZL',os.path.join(HERE,'..','..','06-labels-versus-images','text','dl','ZL.txt'))
from bcommon import E,P,SEED,glyphs,Counter,defaultdict   # noqa
OUT=os.environ.get('OP_OUT',os.path.join(HERE,'..','data'))
NPERM=2000
LPRE=('ot','ok','o')
TPRE=('qot','qok','qo','ot','ok','o')
OPRE={'ot','ok','o'}
def lstrip(w):
    """Label-Zerlegung wie m1o.strip."""
    for p in LPRE:
        if w.startswith(p) and len(w)>len(p): return w[len(p):],p
    return w,''
def tstrip(w):
    """Textwort-Zerlegung (P1/P2)."""
    for p in TPRE:
        if w.startswith(p) and len(w)>len(p): return w[len(p):],p
    return w,''
def regwords(e): return [w for w,u in zip(e['words'],e['unsure']) if not u]
def running(hand,loci=('P','C','R')):
    """Fließtext einer Hand wie M1 (P, C, R; Labels ausgeschlossen)."""
    return [e for e in E if e['loc'].startswith(loci) and e['meta'].get('H')==hand]
def save(name,obj):
    os.makedirs(OUT,exist_ok=True)
    json.dump(obj,open(os.path.join(OUT,name),'w'),ensure_ascii=False,indent=1,default=str)
def wilson(k,n,z=1.96):
    if n==0: return [None,None]
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*((p*(1-p)/n+z*z/(4*n*n))**.5)/d
    return [round(100*(c-h),1),round(100*(c+h),1)]
