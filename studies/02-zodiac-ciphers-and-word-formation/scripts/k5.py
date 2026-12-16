"""Modell F = D, aber frische Wörter aus Zatteras 12-Slot-Grammatik erzeugt (Slot-Belegung erste Ordnung: P(Slot j belegt mit g | voriger belegter Slot+Glyphe), geschätzt aus regulären Voynich-Wörtern).
Ziel: Starrheit (h2/h1) treffen, ohne Randkopplung/Einzelformen/lokales Kopieren zu verlieren."""
import sys,random,itertools,re,pickle; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from k3 import *
random.seed(149)
Z=pickle.load(open('zattera.pkl','rb'))
TOKZ=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
def assign(ts,lo=0):
    if not ts: return []
    for s in range(lo,12):
        if ts[0] in Z[s]:
            r=assign(ts[1:],s+1)
            if r is not None: return [(s,ts[0])]+r
    return None
trans=defaultdict(Counter)
for w in [w for l in VLINES for w in l]:
    a=assign(TOKZ.findall(w))
    if a is None: continue
    st=('^',None)
    for x in a: trans[st][x]+=1; st=x
    trans[st]['$']+=1
def zword(start_tok=None):
    st=('^',None); out=[]
    if start_tok:
        cands=[(k,c) for k,c in trans[st].items() if k!='$' and k[1]==start_tok]
        if cands:
            x=random.choices([k for k,_ in cands],[c for _,c in cands])[0]; out.append(x[1]); st=x
    while True:
        ks=list(trans[st]); x=random.choices(ks,[trans[st][k] for k in ks])[0]
        if x=='$' or len(out)>10: break
        out.append(x[1]); st=x
    return ''.join(out) or 'o'
def first_by_rule(prev):
    if prev is None: return None
    c=cond.get(lastT(prev))
    if not c: return None
    u=random.choices(list(c),list(c.values()))[0]; return RT.findall(u)[0]
def genF(q,mut,K,beta,n=22000):
    words=[]
    while len(words)<n:
        prev=words[-1] if words else None
        if words and random.random()<q:
            cands=words[-K:]; ws=[fitw(prev,c,beta) for c in cands]
            w=random.choices(cands,ws)[0]
            if random.random()<mut:
                w=mutate_glyph(w) if random.random()<0.5 else (w[:len(w)//2]+zword()[len(zword())//2:] if len(w)>2 else zword())
            words.append(w)
        else: words.append(zword(first_by_rule(prev)))
    return words
if __name__=='__main__':
    VW=[w for l in VLINES for w in l]; v=allstats(VW)
    for q,mut in itertools.product((0.7,0.8),(0.6,0.8)):
        s=allstats(genF(q,mut,10,1.0)); d=dist(s,v)
        print(f'F q={q} mut={mut} Abstand {sum(d.values()):.1f}');print('  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()));print('  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()),flush=True)
