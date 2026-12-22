"""Echte Handschriften mit Originalzeilen: CoReMA (TEI), CREMMA-Medieval-LAT und HTRomance (ALTO), HTR Winter School 2025 (txt).
laden() -> dict name -> dict(schicht 'ab' wie geschrieben | 'ex' aufgeloest, zeilen=[dict(p=Seite, ws=Woerter, bruch_a, bruch_e)])
bruch_e: Zeile endet mit getrenntem Wort; bruch_a: Zeile beginnt mit dem Rest."""
import os,re,glob,unicodedata,html
D=os.environ['LI_DL']
SATZ=re.compile(r"[.,:;·‧•/⁄⫽|჻¶§!?()\[\]⟦⟧{}'\"“”„»«†+*…⸗‑_–—჻§]")
TR=re.compile(r'[=¬\-⸗]\s*$')
def glyphen(w):
    out=[]
    for c in w:
        if unicodedata.combining(c) and out: out[-1]+=c
        else: out.append(c)
    return out
def woerter(t):
    t=unicodedata.normalize('NFD',html.unescape(t)).lower().replace('ſ','s'); t=SATZ.sub(' ',t)
    return [w for w in re.sub(r'[=¬\-]',' ',t).split() if any(c.isalpha() or c in '&' for c in w)]
def fertig(roh):
    out=[];off=False
    for p,t,wb in roh:
        b=bool(TR.search(t)) or wb; ws=woerter(t)
        if ws: out.append(dict(p=p,ws=ws,bruch_a=off,bruch_e=b)); off=b
    return out
def corema(f,ab):
    s=open(f,encoding='utf-8').read(); s=s[s.find('<body'):]
    s=re.sub(r'<(note|del|fw)\b[^>]*>.*?</\1>','',s,flags=re.S)
    s=re.sub(r'<ex>.*?</ex>' if ab else r'<am>.*?</am>','',s,flags=re.S)
    if not ab: s=s  # Aufloesung in <ex> bleibt stehen
    # im Wort liegende Zeilenwechsel markieren
    s=re.sub(r'<w>(.*?)</w>',lambda m:re.sub(r'\s*<lb\b','\x01<lb',m.group(1)),s,flags=re.S)
    s=re.sub(r'<pb n="([^"]*)"[^>]*>',lambda m:'\x02'+m.group(1)+'\x03',s); s=re.sub(r'<lb\b[^>]*>','\x04',s); s=re.sub(r'<seg\b[^>]*>','',s)
    s=re.sub(r'<[^>]+>','',s); roh=[];pg='?'
    for t in re.split(r'\x04',s):
        m=re.search('\x02(.*?)\x03',t); wb='\x01' in t; t0=re.sub('\x02.*?\x03',' ',t).replace('\x01',' '); t0=re.sub(r'\s+',' ',t0).strip()
        if t0: roh.append((pg,t0,wb))
        if m: pg=m.group(1)
    return fertig(roh)
def alto(d):
    roh=[]
    fs=sorted(glob.glob(d+'/*.chocomufin.xml')) or sorted(glob.glob(d+'/*.xml'))
    for f in fs:
        s=open(f,encoding='utf-8').read(); tags=dict(re.findall(r'<OtherTag ID="([^"]*)" LABEL="([^"]*)"',s)); k=0
        for h,b in re.findall(r'<TextBlock([^>]*)>(.*?)</TextBlock>',s,flags=re.S):
            z=re.search(r'TAGREFS="([^"]*)"',h)
            if not z or not tags.get(z.group(1).split()[0],'').startswith('Main'): continue
            k+=1
            for lh,l in re.findall(r'<TextLine([^>]*)>(.*?)</TextLine>',b,flags=re.S):
                q=re.search(r'TAGREFS="([^"]*)"',lh)
                if q and not tags.get(q.group(1).split()[0],'Default').startswith('Default'): continue
                c=' '.join(re.findall(r'CONTENT="([^"]*)"',l)).strip()
                if c: roh.append((os.path.basename(f)+f'#{k}',c,False))
    return fertig(roh)
def laden():
    R={}
    for f in sorted(glob.glob(D+'/corema/*.xml')):
        if os.path.getsize(f)<2000: continue
        n=os.path.basename(f)[:-4]
        for ab in(True,False): R[f'corema-{n}/'+('ab' if ab else 'ex')]=dict(schicht='ab' if ab else 'ex',zeilen=corema(f,ab))
    for d in sorted(glob.glob(D+'/8407213/*/data/*/')+glob.glob(D+'/8362890/*/data/*/')): R['lat-'+os.path.basename(d[:-1])+'/ab']=dict(schicht='ab',zeilen=alto(d[:-1]))
    for d in sorted(glob.glob(D+'/17911438/*/txt')):
        if 'Under' in d or 'MACOSX' in d or 'Dalimil' in d: continue
        roh=[(os.path.basename(f),l,False) for f in sorted(glob.glob(glob.escape(d)+'/*.txt')) for l in open(f,encoding='utf-8').read().split('\n') if l.strip()]
        R['ws-'+os.path.basename(os.path.dirname(d))[:22]+'/ex']=dict(schicht='ex',zeilen=fertig(roh))
    return {k:v for k,v in R.items() if len(v['zeilen'])>=150}
if __name__=='__main__':
    R=laden()
    for k,v in R.items():
        z=v['zeilen']; n=sum(len(x['ws']) for x in z); print(k,len(z),'Zeilen',n,'W; W/Z %.1f'%(n/len(z)),'Trennung %.2f'%(sum(x['bruch_e'] for x in z)/len(z)),'Seiten',len({x['p'] for x in z}),'|',' '.join(z[60]['ws']))
