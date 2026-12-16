"""Bild-Label-Tests, Textteil: Parser (ZL-IVTFF inkl. fRos), Label-Merkmale, Abgleichstufen, Kennzahlen.
Pfad zur Umschrift über Umgebungsvariable BL_ZL (Standard ../../../data/external/ZL.txt). Unsichere Leerzeichen (Komma) gelten
wie bei Zandbergen NICHT als Wortgrenze (Abweichung von tierkreis/scripts/parse.py, das am Komma trennt)."""
import os,re,math,random
from collections import Counter,defaultdict
HERE=os.path.dirname(os.path.abspath(__file__))
ZL=os.environ.get('BL_ZL',os.path.join(HERE,'..','dl','ZL.txt'))
SEED=20261124
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|[a-z]')
def toks(w): return TOK.findall(w)
OK=re.compile(r'[a-z]+$')
def clean(txt):
    tag=re.match(r'\s*<!([^>]*)>',txt); tag=tag.group(1) if tag else ''
    ps='<%>' in txt; pe='<$>' in txt
    txt=re.sub(r'<![^>]*>','',txt); txt=re.sub(r'<->|<~>','.',txt); txt=re.sub(r'<[^>]*>','',txt)
    txt=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',txt); txt=re.sub(r'\{([^}]*)\}',r'\1',txt)
    txt=re.sub(r'@\d+;','*',txt).replace("'",'').replace(',','')
    return [w for w in txt.strip().split('.') if w],tag,ps,pe
def load(src=None):
    """-> pages{page:meta}, entries[dict(page,n,mark,loc,tag,words,ps,pe)] in Dateireihenfolge."""
    pages={};E=[]
    for line in open(src or ZL,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\w+)>\s+<!(.*)>',line)
        if m: pages[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2))); continue
        m=re.match(r'^<(f\w+)\.(\d+),(.)(\w+)(?:;\w+)?>\s*(.*)$',line.rstrip())
        if not m: continue
        pg,n,mark,loc,txt=m.groups(); ws,tag,ps,pe=clean(txt)
        E.append(dict(page=pg,n=int(n),mark=mark,loc=loc,tag=tag,words=ws,ps=ps,pe=pe))
    return pages,E
def is_label(e): return e['loc'][0]=='L'
def is_text(e): return e['loc'][0]=='P'
def label(e): return '.'.join(e['words'])
def good(w): return bool(OK.match(w))
# ---- Merkmale ----
def anlaut(w):
    for p in ('ot','ok'):
        if w.startswith(p): return p
    if w[:1]=='o': return 'o'
    if w[:1]=='y': return 'y'
    if w[:2] in ('ch','sh'): return 'c'
    if w[:1] in 'dsq': return w[0]
    return '_'
def auslaut(w):
    if w.endswith('dy'): return 'dy'
    if w.endswith('y'): return 'y'
    if re.search(r'a[lrm]$',w): return 'aX'
    if re.search(r'o[lr]$',w): return 'oX'
    if re.search(r'ai+n$',w): return 'ain'
    return '_'
def stem(w):
    s=re.sub(r'^(ot|ok|o|y)','',w); return s if len(toks(s))>=2 else None
def feats(lab):
    ws=lab.split('.'); w=ws[0]; z=ws[-1]; t=toks(lab.replace('.',''))
    f=['A='+anlaut(w),'Z='+auslaut(z),'L=%d'%min(max(len(t),3),8)//1,'E=%d'%('e' in lab),'N=%d'%min(len(ws),2)]
    g=['^']+t+['$']; f+=['B='+a+b for a,b in zip(g,g[1:])]
    return f
# ---- Abgleich ----
def ed1(a,b):
    """Editdistanz <=1 auf Glyphenlisten."""
    la,lb=len(a),len(b)
    if abs(la-lb)>1: return False
    if la==lb: return sum(x!=y for x,y in zip(a,b))<=1
    if la>lb: a,b=b,a
    i=0
    while i<len(a) and a[i]==b[i]: i+=1
    return a[i:]==b[i+1:]
class Vocab:
    """Wortmenge mit schnellen Abgleichen a (exakt), b (ED<=1), c (gleicher Stamm)."""
    def __init__(self,words):
        self.s=set(w for w in words if good(w)); self.bylen=defaultdict(list)
        for w in self.s: t=toks(w); self.bylen[len(t)].append(t)
        self.st=set(x for x in map(stem,self.s) if x)
    def a(self,w): return w in self.s
    def b(self,w):
        if w in self.s: return True
        t=toks(w)
        return any(ed1(t,u) for L in (len(t)-1,len(t),len(t)+1) for u in self.bylen.get(L,()))
    def c(self,w):
        s=stem(w); return bool(s) and s in self.st
    def hit(self,w,lev): return getattr(self,lev)(w)
def hapax_pct(ws):
    c=Counter(ws); return 100*sum(1 for v in c.values() if v==1)/len(ws)
def wtop(ws):
    v=sorted(Counter(ws).values(),reverse=True)+[0,0]; return v[0]*3/6+v[1]*2/6+v[2]*1/6
def auc(pos,neg):
    """Rang-AUC; pos/neg = Listen von Scores."""
    allv=sorted([(s,1) for s in pos]+[(s,0) for s in neg]); r=0;i=0;n=len(allv)
    while i<n:
        j=i
        while j<n and allv[j][0]==allv[i][0]: j+=1
        avg=(i+j+1)/2
        r+=avg*sum(1 for k in range(i,j) if allv[k][1]); i=j
    return (r-len(pos)*(len(pos)+1)/2)/(len(pos)*len(neg))
