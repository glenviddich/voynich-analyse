"""Quellenkarte, Schritt 0: Parser-Erweiterung zu tierkreis/scripts/parse.py.
Liefert je Fließtextzeile (Loci P0/P1/Pb; Pt Titel, Pc zentriert, Pr rechtsbündig ausgeschlossen, da nicht linksbündig):
 page, n (Zeilennr.), loc, Seitenkopf (Q,B,F,H,L,I), para_start (<%> bzw. Locus @/*), para_end (<$> bzw. Locus =),
 gap (Zeichnungslücke <-> vorhanden), words: Liste dict(w, toks, valid, xphys, xidx, xright, after_gap)
Koordinaten: xphys = Glyphen-Offset ab Zeilenanfang = Summe Token (TOK aus z1) aller Wörter davor + 1 je Leerzeichen;
 xidx = Wortnummer; xright = Glyphen-Offset vom Zeilenende (Ende des Worts bis Zeilenende).
 Unlesbare Zeichen (?), Sonderglyphen (@nnn;) zählen als 1 Glyphe; Wörter mit ihnen sind nicht 'valid'.
 Lücke <-> zählt als 1 Leerzeichen (Breite unbekannt) -> Zeilen mit Lücke nur in Nebenauswertung."""
import re
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
GL=re.compile(r'@\d+;|cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z?*]')
KEEP={'P0','P1','Pb'}
def clean_line(t):
    t=re.sub(r'<![^>]*>','',t)                       # Kommentare
    t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t)         # erste Lesart
    t=t.replace('{','').replace('}','').replace("'",'')
    return t
def load(src='dl/ZL.txt'):
    pages={};order=[];lines=[]
    for line in open(src,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
        if m:
            pg=m.group(1);pages[pg]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2)));order.append(pg);continue
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(.*)$',line.rstrip())
        if not m: continue
        pg,n,mark,loc,txt=m.groups()
        if loc not in KEEP: continue
        txt=clean_line(txt)
        ps='<%>' in txt or mark in '@*'; pe='<$>' in txt or mark=='='
        txt=txt.replace('<%>','').replace('<$>','')
        gap='<->' in txt
        txt=txt.replace('<->','.§.'); txt=re.sub(r'<[^>]*>','',txt)
        raw=[w for w in re.split(r'[.,]',txt) if w]
        words=[];x=0;ag=False
        for w in raw:
            if w=='§': ag=True; continue
            g=len(GL.findall(w)) or len(w)
            valid=bool(re.fullmatch(r'[a-z]+',w))
            toks=tuple(TOK.findall(w)) if valid else ()
            words.append(dict(w=w,toks=toks,valid=valid and len(toks)>=2,glyphs=g,xphys=x,after_gap=ag))
            x+=g+1
        L=x-1 if words else 0
        for i,d in enumerate(words): d['xidx']=i; d['xright']=L-(d['xphys']+d['glyphs'])
        h=pages[pg]
        lines.append(dict(page=pg,n=int(n),loc=loc,Q=h.get('Q'),B=h.get('B'),F=h.get('F'),H=h.get('H'),L=h.get('L'),I=h.get('I'),
                          para_start=ps,para_end=pe,gap=gap,words=words))
    return pages,order,lines
if __name__=='__main__':
    P,O,Ls=load()
    from collections import Counter
    print('Zeilen',len(Ls),'Seiten',len({l['page'] for l in Ls}),'Wörter',sum(len(l['words']) for l in Ls),'gültig(>=2 Token)',sum(w['valid'] for l in Ls for w in l['words']))
    print('Lücken-Zeilen',sum(l['gap'] for l in Ls),'Absatzanfänge',sum(l['para_start'] for l in Ls),'Hände',Counter(l['H'] for l in Ls))
    print('Locus',Counter(l['loc'] for l in Ls)); print(Ls[1]['words'][:4])
