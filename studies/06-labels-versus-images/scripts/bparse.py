"""Bild-Label-Test: Parser für ZL 3b (IVTFF), erweitert um fRos und Kommentare.
Pfad zur ZL-Datei über Umgebungsvariable BL_ZL (kein hartcodierter Pfad).
Liefert je Eintrag: page, n, sep (@ & + = ~ * -), loc (P0, Lz, Lf ...), clock (falls <!hh:mm>), label (ganzer Eintrag, Wörter mit '.'),
words (Wörter, getrennt an . und ,), unsure (Wort mit ? oder Sonderglyph), comments (#-Zeilen seit dem letzten Eintrag), par (Absatzanfang <%>).
Lesart: bei [a:b] die erste. {..} Ligaturklammern entfernt, ' entfernt, @nnn; (Sonderglyph) -> 'X'."""
import os,re
ZL=os.environ.get('BL_ZL','ZL.txt')
PG=r'(f\d+[rv]\d*|fRos)'
def clean(w):
    w=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',w)
    w=re.sub(r'@\d+;','X',w)
    w=re.sub(r'\{([^}]*)\}',r'\1',w)
    return w.replace("'",'')
def load(src=ZL):
    pages={};E=[];com=[]
    for line in open(src,encoding='utf-8',errors='replace'):
        line=line.rstrip('\n')
        if line.startswith('#'):
            c=line[1:].strip()
            if c: com.append(c)
            continue
        m=re.match(r'^<'+PG+r'>\s+<!(.*)>',line)
        if m:
            pages[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2))); pages[m.group(1)]['_com']=com; com=[]; continue
        m=re.match(r'^<'+PG+r'\.(\d+),([@&+=~*/-])(\w+)>\s*(.*)$',line)
        if not m: continue
        pg,n,sep,loc,txt=m.groups()
        clk=None; mc=re.match(r'<!(\d\d:\d\d)[^>]*>',txt)
        if mc: clk=mc.group(1)
        par='<%>' in txt
        t=re.sub(r'<!.*?>','',txt); t=re.sub(r'<->|<~>','.',t); t=re.sub(r'<[^>]*>','',t)
        parts=[clean(w) for w in re.split(r'[.,]',t) if w]
        parts=[w for w in parts if w]
        label='.'.join(clean(w) for w in re.split(r'\.',t.replace(',','.')) if clean(w))
        E.append(dict(page=pg,n=int(n),sep=sep,loc=loc,clock=clk,par=par,label=label,words=parts,
                      unsure=[('?' in w or 'X' in w or not re.fullmatch(r'[a-z]+',w)) for w in parts],comments=com,meta=pages.get(pg,{})))
        com=[]
    return pages,E
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|[a-z]')   # Glyphen für Editdistanz (ch, sh, cth, ckh, cph, cfh je ein Zeichen; e/i einzeln)
def glyphs(w): return TOK.findall(w)
