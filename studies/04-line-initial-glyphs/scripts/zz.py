"""Zeilenanfang C1: Zeilentabelle aus ZL mit Layoutmerkmalen. Pfad per KS_ZL."""
import re,os
ZL=os.environ.get('KS_ZL','../../../data/external/ZL.txt')
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
def clean(w):
    w=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',w); w=re.sub(r'\{([^}]*)\}',r'\1',w); return w.replace("'",'')
def lines():
    meta={};out=[]
    for line in open(ZL,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
        if m: cur=m.group(1);meta[cur]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2)));continue
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(.*)$',line.rstrip())
        if not m: continue
        pg,n,sep,loc,txt=m.groups()
        if not (loc.startswith('P') or loc=='Cc'): continue
        raw=re.sub(r'<![^>]*>','',txt)
        pstart='<%>' in raw; pend='<$>' in raw; gap='<->' in raw or '<~>' in raw
        t=re.sub(r'<->|<~>','.',raw); t=re.sub(r'<[^>]*>','',t)
        ws=[clean(w) for w in re.split(r'[.,]',t) if w]
        first_unclear = bool(ws) and ('?' in ws[0] or not re.fullmatch(r'[a-z]+',ws[0]))
        ws=[w for w in ws if w and '?' not in w and re.fullmatch(r'[a-z]+',w)]
        if not ws: continue
        md=meta.get(pg,{})
        out.append(dict(page=pg,n=int(n),sep=sep,loc=loc,ws=ws,pstart=pstart,pend=pend,gap=gap,unclear0=first_unclear,
            H=md.get('H','?'),L=md.get('L','?'),Q=md.get('Q','?'),I=md.get('I','?'),
            ft=TOK.findall(ws[0])[0],fw=ws[0],lt=TOK.findall(ws[-1])[-1]))
    # Position im Absatz
    pi=-1;prevpg=None
    for i,d in enumerate(out):
        if d['page']!=prevpg or d['pstart'] or (i>0 and out[i-1]['pend']): pi=0
        else: pi+=1
        d['pos']=pi; prevpg=d['page']
    for i,d in enumerate(out):
        d['last']= d['pend'] or i+1==len(out) or out[i+1]['page']!=d['page'] or out[i+1]['pos']==0
    return out
