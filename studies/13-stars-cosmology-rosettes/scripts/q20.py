"""Q20 (f103r-f116r): Zeilen mit Stern-Kommentar aus ZL 3b.
Jeder '# ... star ...'-Kommentar gehört zur nächsten Textzeile (so in ZL notiert).
Liefert Liste von Zeilen-Dicts: page, n, par_start (<%>), par_end (<$>), words, star (None oder dict mit light/dotted/points/tail/raw).
Konfiguration: BL_ZL (ZL-Datei)."""
import os,re
ZL=os.environ.get('BL_ZL','ZL.txt')
def fnum(p):
    m=re.match(r'f(\d+)',p); return int(m.group(1)) if m else 0
def clean(w):
    w=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',w); w=re.sub(r'@\d+;','X',w); w=re.sub(r'\{([^}]*)\}',r'\1',w)
    return w.replace("'",'')
def starparse(c):
    s=c.lower()
    pts=re.search(r'(\d)(?:[/|]\d)?\??\s*points',s) or re.search(r'\[(\d)\|\d\]\s*points',s)
    return dict(raw=c,dark=s.startswith(('dark','darkish')),dotted=('dotted' in s and 'dotted?' not in s),
                dotted_unsure='dotted?' in s,points=int(pts.group(1)) if pts else None,
                points_unsure=bool(re.search(r'\d[/|?]|\[\d',s)),tail=('tail' in s and '?' not in s.split('tail')[1][:3]),
                companion='companion' in s)
def load(src=ZL):
    rows=[];pending=None;page=None;meta={}
    for line in open(src,encoding='utf-8',errors='replace'):
        line=line.rstrip('\n')
        m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
        if m: page=m.group(1); meta=dict(re.findall(r'\$(\w)=(\w+)',m.group(2))); pending=None; continue
        if page is None or not (103<=fnum(page)<=116): continue
        if line.startswith('#'):
            c=line[1:].strip()
            if re.search(r'\bstar\b',c,re.I) and 'text only' not in c.lower(): pending=starparse(c)
            continue
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*/-])(\w+)>\s*(.*)$',line)
        if not m: continue
        pg,n,sep,loc,txt=m.groups()
        if not loc.startswith('P'): pending=None; continue
        t=re.sub(r'<!.*?>','',txt); ps='<%>' in t; pe='<$>' in t
        t=re.sub(r'<->|<~>','.',t); t=re.sub(r'<[^>]*>','',t)
        ws=[clean(w) for w in re.split(r'[.,]',t) if w]; ws=[w for w in ws if w]
        rows.append(dict(page=pg,n=int(n),loc=loc,par_start=ps,par_end=pe,words=ws,star=pending,hand=meta.get('H'),lang=meta.get('L')))
        pending=None
    return rows
if __name__=='__main__':
    import collections
    R=load()
    print('Zeilen',len(R),'Sterne',sum(r['star'] is not None for r in R),'Absatzanfänge',sum(r['par_start'] for r in R))
    c=collections.Counter((r['par_start'],r['star'] is not None) for r in R); print('par_start x star',c)
    for pg in sorted(set(r['page'] for r in R),key=lambda p:(fnum(p),p)):
        S=[r['star'] for r in R if r['page']==pg and r['star']]
        print(pg,len(S),'dot:',''.join('D' if s['dotted'] else '.' for s in S),'pts:',''.join(str(s['points'] or '?') for s in S),'tail',sum(s['tail'] for s in S),'dark',sum(s['dark'] for s in S),'par',sum(r['par_start'] for r in R if r['page']==pg))
