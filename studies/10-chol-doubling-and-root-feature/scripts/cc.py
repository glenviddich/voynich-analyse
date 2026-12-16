"""chol chol: gemeinsamer Parser. Liest IVTFF (ZL 3b oder IT2a), behält Trennzeichen und Lücken.
Jede Fließtextzeile (Locus P*) -> Liste von Token (wort, sauber?, trenner_davor) ; Lücke <-> / <~> = Trenner 'G'.
Pfade per Umgebung: CC_ZL (Standard ../../../data/external/ZL.txt)."""
import re,os
ZL=os.environ.get('CC_ZL','../../../data/external/ZL.txt')
FAM={'chol','chor','shol','shor','cheol','cheor','sheol','sheor'}
SEED=20261124
def clean(w):
    w=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',w); w=re.sub(r'\{([^}]*)\}',r'\1',w); return w.replace("'",'')
def load(path=ZL, loci='P'):
    meta={}; out=[]
    for line in open(path,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
        if m: meta[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2))); continue
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(.*)$',line.rstrip())
        if not m: continue
        pg,n,sep,loc,txt=m.groups()
        if not loc.startswith(loci): continue
        t=re.sub(r'<![^>]*>','',txt)
        t=re.sub(r'<->|<~>','|',t); pst='<%>' in t; t=re.sub(r'<[^>]*>','',t)
        toks=[]; sepb='^'
        for piece in re.split(r'([.,|])',t):
            if piece in ('.',',','|'):
                sepb = 'G' if (piece=='|' or sepb=='G') else (',' if (piece==',' or sepb==',') else '.')
                continue
            if not piece: continue
            w=clean(piece); ok=bool(re.fullmatch(r'[a-z]+',w))
            toks.append((w,ok,sepb)); sepb='.'
        if not toks: continue
        md=meta.get(pg,{})
        out.append(dict(page=pg,n=int(n),loc=loc,toks=toks,pstart=pst,I=md.get('I','?'),L=md.get('L','?'),Q=md.get('Q','?'),H=md.get('H','?')))
    return out
def lev1(a,b):
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def pairs_main(line, fam=FAM):
    """Hauptmaß: gleiches Familienwort direkt hintereinander, sauber, Trenner '.'"""
    t=line['toks']; r=[]
    for i in range(1,len(t)):
        a,b=t[i-1],t[i]
        if a[1] and b[1] and a[0]==b[0] and a[0] in fam: r.append((i,b[2]))
    return r
