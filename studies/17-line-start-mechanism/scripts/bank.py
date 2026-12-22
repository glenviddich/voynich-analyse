"""Einfache Auszaehlung ohne Modell (Erkundung). ch/sh-Woerter: nackt (ch..., sh...) oder mit EINEM Glyph davor (y,d,o,t,s,l + ch/sh...).
Orte: Zeilenanfang (ohne Absatz-Erste), Zeileninneres, direkt nach einer Zeichnungsluecke (<->), Absatzanfang. 95-%-Spanne ueber Seiten."""
import os,re,numpy as np,zz
from collections import defaultdict,Counter
tok=zz.TOK.findall; rng=np.random.default_rng(1)
def art(w):
    g=tok(w)
    if g[0] in('ch','sh'): return 'nackt',''
    if len(g)>1 and g[1] in('ch','sh') and g[0] in 'ydotsl': return 'davor',g[0]
    return 'anderes',g[0]
# Woerter nach Zeichnungsluecke direkt aus der Umschrift
luecke=defaultdict(list); vor=defaultdict(list); H={}
for l in open(os.environ['KS_ZL'],encoding='utf-8',errors='replace'):
    m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',l)
    if m: H[m[1]]=dict(re.findall(r'\$(\w)=(\w+)',m[2])).get('H','?'); continue
    m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(.*)$',l.rstrip())
    if not m or not m[4].startswith('P'): continue
    t=re.sub(r'<![^>]*>','',m[5]).split('<->')
    for x in t[1:]:
        ws=[zz.clean(w) for w in re.split(r'[.,]',re.sub(r'<[^>]*>','',x)) if w]
        if len(ws)>1 and re.fullmatch('[a-z]+',ws[0]): luecke[m[1]].append(ws[0])
L=zz.lines(); O={'Zeilenanfang':defaultdict(list),'innen':defaultdict(list),'nach Zeichnung':luecke,'Absatzanfang':defaultdict(list)}
for d in L:
    if not d['unclear0']: O['Absatzanfang' if d['pos']==0 else 'Zeilenanfang'][d['page']].append(d['ws'][0])
    if not d['gap']: O['innen'][d['page']]+=d['ws'][2:-1]
    H[d['page']]=d['H']
if __name__=='__main__':
    for h in '123':
        for ort,S in O.items():
            P=[p for p in S if H.get(p)==h]; M=np.array([[sum(art(w)[0]=='nackt' for w in S[p]),sum(art(w)[0]=='davor' for w in S[p]),len(S[p])] for p in P]).reshape(-1,3)
            if not len(M): continue
            n,v,a=M.sum(0); B=M[rng.integers(len(M),size=(2000,len(M)))].sum(1); q=B[:,1]/np.maximum(B[:,0]+B[:,1],1); s=(B[:,0]+B[:,1])/B[:,2]
            c=Counter(art(w)[1] for p in P for w in S[p] if art(w)[0]=='davor')
            print(f'Hand {h} {ort:15s} Woerter {a:5d} | ch/sh nackt {n:4d} mit Glyph {v:4d} | Anteil mit Glyph {v/max(1,n+v):.2f} [{np.percentile(q,2.5):.2f} {np.percentile(q,97.5):.2f}] | beide zusammen an allen Woertern {(n+v)/a:.3f} [{np.percentile(s,2.5):.3f} {np.percentile(s,97.5):.3f}]',dict(c))
