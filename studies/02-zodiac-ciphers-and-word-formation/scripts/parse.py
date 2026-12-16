"""Parser für ZL-IVTFF: liefert Einträge (page, locus, type, clock, words) + Seiten-Metadaten."""
import re,sys,json
SRC=sys.argv[1] if len(sys.argv)>1 else '../../../data/external/ZL.txt'
def clean(w):
    w=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',w)   # erste Lesart
    w=re.sub(r'\{([^}]*)\}',r'\1',w)
    w=w.replace("'",'')
    return w
def load(src=SRC):
    pages={};entries=[];cur=None
    for line in open(src,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
        if m:
            cur=m.group(1);pages[cur]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2)));continue
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(?:<!([^>]*)>)?(.*)$',line.rstrip())
        if not m: continue
        pg,n,_,loc,clk,txt=m.groups()
        txt=re.sub(r'<->|<~>','.',txt); txt=re.sub(r'<[^>]*>','',txt)
        ws=[clean(w) for w in re.split(r'[.,]',txt) if w]
        ws=[w for w in ws if w and '?' not in w]
        entries.append(dict(page=pg,n=int(n),loc=loc,clock=clk,words=ws,raw=txt))
    return pages,entries
