"""Kanal-Extraktion (Testplan Abschnitt 4). Eingabe: Seitenliste wie basis.voynich() (lines, par).
Ausgabe: {Kanal: [Symbolfolge je Seite]}. Klassen < 0,5 % werden in messung.py zu 'Rest' gelegt.
Umsetzungsdetails, die der Plan offen lässt (vor dem Lauf festgelegt):
 - A6/A7: längster e-/i-Lauf im Wort (Token e/ee/eee bzw. i/ii/iii -> 1/2/3), 0 wenn keiner.
 - A5: 'mehrere' wenn >1 Galgen-Token im Wort.
 - B1–B4: Quelle = nächstes der letzten 10 Wörter (Seite) mit Distanz 0, sonst nächstes mit Distanz 1, sonst 'N'
   (Plan: kleinste Distanz, Gleichstand -> nächstes; da >=2 ohnehin 'N' ist, ist das gleichwertig). Seitenanfang -> 'N'.
 - B5: Menge der Zattera-Slots, in denen sich Wort und Vorwort unterscheiden; 'X' wenn eines nicht regulär; '=' wenn gleich.
 - B6: Quelle = Zeile darüber, Positionen j-2..j+2, Gleichstand -> kleinerer Versatz; Symbol wie B2.
 - C4: Absatz-Erstwort auf A2 bzw. A5 reduziert (C4a, C4b); A1 davon ist identisch mit C3.
 - C7: Wortlänge in EVA-Zeichen (A9 ist Länge in Token). C9: Abstand in Token zwischen seltenen Token (<1 ‰), log2-Klassen.
 - '_innen'-Varianten der Wort-Kanäle: ohne Zeilen-Erst- und -Letztwörter."""
from basis import toks,zslots
from collections import Counter
import math
GAL={'t','k','p','f','cth','ckh','cph','cfh'}
ERUN={'e':1,'ee':2,'eee':3}; IRUN={'i':1,'ii':2,'iii':3}
PAIRS=[(i,j) for i in range(12) for j in range(i+1,12)]
TRIPS=[(a,b,c) for a in (0,1,2) for b in (3,4,5,6) for c in (7,8,9,10,11)]
def wordfeat(w,_c={}):
    if w in _c: return _c[w]
    ts=toks(w); z=zslots(w)
    g=[t for t in ts if t in GAL]
    f={'A1':ts[0],'A2':ts[-1],'A3':'+'.join(ts[:2]),'A4':'+'.join(ts[-2:]),
       'A5':'keiner' if not g else (g[0] if len(g)==1 else 'mehrere'),
       'A6':max([ERUN.get(t,0) for t in ts]),'A7':max([IRUN.get(t,0) for t in ts])}
    f['A8']=f"{f['A6']}x{f['A7']}"; f['A9']=len(ts); f['C7']=len(w)
    for s in range(12): f[f'A10.{s}']='X' if z is None else z[s]
    for i,j in PAIRS: f[f'A11.{i}-{j}']='X' if z is None else z[i]+'|'+z[j]
    for a,b,c in TRIPS: f[f'A12.{a}-{b}-{c}']='X' if z is None else z[a]+'|'+z[b]+'|'+z[c]
    _c[w]=(ts,z,f); return _c[w]
WORDCH=['A1','A2','A3','A4','A5','A6','A7','A8','A9']+[f'A10.{s}' for s in range(12)]+[f'A11.{i}-{j}' for i,j in PAIRS]+[f'A12.{a}-{b}-{c}' for a,b,c in TRIPS]
def edit1(a,b):
    """a=Quelle, b=Wort (Token-Listen). Rückgabe None (Distanz>=2), ('=',) oder (op, Ort, alt, neu)."""
    if a==b: return ('=',)
    la,lb=len(a),len(b)
    def ort(i,n): return 'A' if i==0 else ('E' if i==n-1 else 'M')
    if la==lb:
        d=[i for i in range(la) if a[i]!=b[i]]
        if len(d)==1: i=d[0]; return ('S',ort(i,la),a[i],b[i])
        return None
    if lb==la+1:   # eingefügt
        i=0
        while i<la and a[i]==b[i]: i+=1
        if a[i:]==b[i+1:]: return ('I',ort(i,lb),'',b[i])
        return None
    if la==lb+1:   # gelöscht
        i=0
        while i<lb and a[i]==b[i]: i+=1
        if a[i+1:]==b[i:]: return ('D',ort(i,la),a[i],'')
        return None
    return None
def bsym(e,kind):
    if e is None: return 'N'
    if e[0]=='=': return '='
    op,o,old,new=e
    if kind=='B1': return op
    if kind=='B2': return op+':'+(new if op!='D' else old)
    if kind=='B3': return op+o
    if kind=='B4': return f'{op}:{old}>{new}'
def extract(pages,words_only=False,wordch=None):
    import numpy as np, basis
    if len(wordfeat.__defaults__[0])>100000: wordfeat.__defaults__[0].clear(); basis._zc.clear()   # Speicher begrenzen
    wordch=WORDCH if wordch is None else wordch
    ch={}
    # Wort-Kanäle über Typ-Tabelle (schnell): F[typ, kanal] = Code
    types={}; ids=[]; edges=[]
    for p in pages:
        pi_ids=[];pe=[]
        for l in p['lines']:
            for wi,w in enumerate(l):
                if w not in types: types[w]=len(types)
                pi_ids.append(types[w]); pe.append(wi==0 or wi==len(l)-1)
        ids.append(np.array(pi_ids,dtype=np.int64)); edges.append(np.array(pe,bool))
    tl=list(types)
    for k in wordch:
        vals=[wordfeat(w)[2][k] for w in tl]; vm={}
        col=np.array([vm.setdefault(v,len(vm)) for v in vals],dtype=np.int64)
        ch[k]=[col[i] for i in ids]; ch[k+'_innen']=[col[i][~e] for i,e in zip(ids,edges)]
    def add(k,pi,s):
        ch.setdefault(k,[[] for _ in pages])[pi].append(s)
    alltok=Counter(t for p in pages for l in p['lines'] for w in l for t in wordfeat(w)[0])
    ntok=sum(alltok.values()); rare={t for t,v in alltok.items() if v/ntok<1e-3}
    for pi,p in enumerate(pages):
        hist=[]   # (Tokenliste) der bisherigen Wörter der Seite
        prevz=None; prevline=None; gap=None
        for li,l in enumerate(p['lines']):
            for wi,w in enumerate(l):
                ts,z,f=wordfeat(w); edge=(wi==0 or wi==len(l)-1)
                # B1-B4
                src=None
                for d in (0,1):
                    for a in reversed(hist[-10:]):
                        e=edit1(a,ts)
                        if e is not None and (len(e)==1)==(d==0): src=e;break
                    if src: break
                for kind in ('B1','B2','B3','B4'):
                    s=bsym(src,kind); add(kind,pi,s)
                    if not edge: add(kind+'_innen',pi,s)
                # B5
                if not hist: s='N'
                elif z is None or prevz is None: s='X'
                else:
                    dd=[str(i) for i in range(12) if z[i]!=prevz[i]]; s='=' if not dd else ','.join(dd)
                add('B5',pi,s)
                if not edge: add('B5_innen',pi,s)
                # B6
                e6=None
                if prevline is not None:
                    best=None
                    for off in (0,-1,1,-2,2):
                        j=wi+off
                        if 0<=j<len(prevline):
                            e=edit1(wordfeat(prevline[j])[0],ts)
                            if e is None: continue
                            rk=0 if len(e)==1 else 1
                            if best is None or rk<best[0]: best=(rk,e)
                    e6=best[1] if best else None
                s=bsym(e6,'B2'); add('B6',pi,s)
                if not edge: add('B6_innen',pi,s)
                hist.append(ts); prevz=z
                if words_only: continue
                # C5 Galgen, C6 Lauflängen, C9 seltene Token
                for t in ts:
                    if t in GAL: add('C5',pi,t)
                    if t in ERUN: add('C6',pi,f'e{ERUN[t]}')
                    if t in IRUN: add('C6',pi,f'i{IRUN[t]}')
                    if gap is not None: gap+=1
                    if t in rare:
                        if gap is not None: add('C9',pi,str(int(math.log2(gap))))
                        gap=0
                add('C7',pi,f['C7'])
            prevline=[w for w in l]
            if words_only: continue
            f0=wordfeat(l[0])[2]; fl=wordfeat(l[-1])[2]
            add('C1',pi,f0['A1']); add('C2',pi,fl['A2']); add('C8',pi,len(l))
            if p['par'][li]:
                add('C3',pi,f0['A1']); add('C4a',pi,f0['A2']); add('C4b',pi,f0['A5'])
    return ch
N2CH=['C1','C2','C3','C4a','C4b','C8']
