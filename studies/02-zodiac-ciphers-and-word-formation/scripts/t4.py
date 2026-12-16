"""Denis' Idee: Zeichenbeschränkung / Schreibzwänge als Quelle der Starrheit.
a) je Schreiber (Hand) und Currier-Sprache: Zeichenvorrat, h1, h2, r
b) nach Position in der Zeile: erstes Wort, Mitte, letztes Wort; erste Absatzzeile vs Rest
c) r ohne Zeilenränder (erstes+letztes Wort weg) -> wie viel Steifheit stammt von Zeilenzwängen?
d) Drift: r je Lage in Buchreihenfolge
Alle Vergleiche bei gleicher Tokenzahl (Stichprobe) wegen Größenabhängigkeit von h2."""
import sys,re,random,math; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from parse import load
from sig import metrics
random.seed(229)
P,E=load()
SRC=open('../../../data/external/ZL.txt',encoding='utf-8',errors='replace').read() if False else None
L=[]  # (page, words, paraStart)
prev_end=True
for e in E:
    if not e['loc'].startswith('P'): continue
    ws=[w for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
    if not ws: continue
    L.append(dict(page=e['page'],ws=ws,first=e['loc']=='P0' or '%' in e['raw'] if False else None,raw=e['raw']))
# Absatzanfang über Marker: raw enthält Absatzmarke nicht mehr (entfernt) -> aus Rohdatei lesen
raw=defaultdict(str)
for line in open('../../../data/external/ZL.txt',encoding='utf-8',errors='replace'):
    m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>',line)
    if m and m.group(4).startswith('P'): raw[(m.group(1),int(m.group(2)))]=line
ents=[e for e in E if e['loc'].startswith('P') and any(re.fullmatch(r'[a-z]+',w) for w in e['words'])]
para_first=[]; para_last=[]
for e in ents:
    ln=raw[(e['page'],e['n'])]; para_first.append('<%>' in ln); para_last.append('<$>' in ln)
def R(ws,n):
    ws=[w for w in ws if w]
    if len(ws)<n: return None
    s=random.sample(ws,n); m=metrics(s); return m['h2']/m['h1'],m['h1'],m['alph']
def rep(ws,n,k=5):
    v=[R(ws,n) for _ in range(k)]; v=[x for x in v if x]
    if not v: return '   zu wenig'
    return f'r={sum(x[0] for x in v)/len(v):.3f} h1={sum(x[1] for x in v)/len(v):.2f} Zeichen={sum(x[2] for x in v)/len(v):.0f}'
W=lambda es:[w for e in es for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
N=2500
print(f'Stichprobe je Gruppe {N} Wörter (5 Wiederholungen)\n')
print('a) je Hand / Sprache')
for key in ('H','L'):
    g=defaultdict(list)
    for e in ents: g[P[e['page']].get(key,'?')].append(e)
    for k in sorted(g): print(f'  ${key}={k:2} n={len(W(g[k])):6}  {rep(W(g[k]),N)}')
print('\nb) Position in der Zeile')
fw=[];mw=[];lw=[]
for e in ents:
    ws=[w for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
    if len(ws)<3: continue
    fw.append(ws[0]); lw.append(ws[-1]); mw+=ws[1:-1]
for n,ws in (('erstes Wort',fw),('Mitte',mw),('letztes Wort',lw)):
    print(f'  {n:13} n={len(ws):6} Länge {sum(map(len,ws))/len(ws):.2f}  {rep(ws,N)}')
print('  Absatz-1.Zeile ',rep(W([e for e,f in zip(ents,para_first) if f]),N),' | übrige Zeilen',rep(W([e for e,f in zip(ents,para_first) if not f]),N))
print('  Absatz-letzte Z',rep(W([e for e,f in zip(ents,para_last) if f]),N))
# Zeichen nur am Zeilenrand
cf=Counter(ch for w in fw for ch in w); cl=Counter(ch for w in lw for ch in w); cm=Counter(ch for w in mw for ch in w)
tf,tl,tm=sum(cf.values()),sum(cl.values()),sum(cm.values())
print('  Zeichen mit starkem Randbezug (Anteil Anfang/Mitte/Ende in Promille):')
for ch in sorted(set(cm)|set(cf)|set(cl)):
    a,b,c=1000*cf[ch]/tf,1000*cm[ch]/tm,1000*cl[ch]/tl
    if max(a,c)>2*max(b,0.3) and max(a,c)>1: print(f'    {ch}: {a:5.1f} {b:5.1f} {c:5.1f}')
print('\nc) Gesamter Fließtext ohne Zeilenränder')
allw=W(ents); print('  alle Wörter      ',rep(allw,15000,2)); print('  ohne 1.+letztes  ',rep(mw,15000,2))
print('\nd) je Lage (Buchreihenfolge)')
g=defaultdict(list)
for e in ents: g[P[e['page']].get('Q','?')].append(e)
for k in g:
    ws=W(g[k]); print(f'  Lage {k:2} n={len(ws):6} {rep(ws,1500) if len(ws)>=1500 else "   <1500"}')
