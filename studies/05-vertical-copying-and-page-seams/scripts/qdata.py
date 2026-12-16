"""Korpora für Teil A/B: Voynich (aus qparse) und Kontrolltexte im Voynich-Zeilenraster (gleiche Wortzahl je Zeile)."""
import re,sys,random,unicodedata
from collections import defaultdict
import qparse
RAW='../raw/'
def voynich(src='dl/ZL.txt'):
    P,O,L=qparse.load(src); out=[]; cnt=defaultdict(int)
    for l in sorted(L,key=lambda l:(O.index(l['page']),l['n'])):
        ln=cnt[l['page']]; cnt[l['page']]+=1
        out.append(dict(page=l['page'],ln=ln,H=l['H'],L=l['L'],I=l['I'],Q=l['Q'],B=l['B'],F=l['F'],role=0 if l['para_start'] else 1,
            gap=l['gap'],words=[(w['toks'] if w['valid'] else None,w['xphys'],w['xidx'],w['xright']) for w in l['words']],
            strs=[w['w'] for w in l['words']]))
    return out,O
def pour(grid,words,tok=list):
    """Wörter der Reihe nach ins Raster (gleiche Wortzahl je Zeile); Text reicht nicht -> Rest der Zeilen fällt weg."""
    out=[];it=iter(words)
    for l in grid:
        ws=[]
        for _ in l['words']:
            try: ws.append(next(it))
            except StopIteration: return out
        x=0;wd=[]
        for i,w in enumerate(ws):
            t=tuple(tok(w)); g=len(t); wd.append([t if len(t)>=2 else None,x,i,0,g]); x+=g+1
        L=x-1
        for d in wd: d[3]=L-(d[1]+d[4])
        m=dict(l); m['words']=[tuple(d[:4]) for d in wd]; m['strs']=ws; out.append(m)
    return out
def latin(name): return open(RAW+name+'.words').read().split()
def bible(lang,skip=0):
    t=open(RAW+lang+'.xml',encoding='utf-8').read()
    s=' '.join(re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>',t,flags=re.S)).lower()
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.findall(r'[^\W\d_]+',s)
