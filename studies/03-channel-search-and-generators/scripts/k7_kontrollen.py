"""Plan 7 (Kanalsuche B, Teiltext KS_SUBL, Null G_B aus KS_GPARFILE), abgeleitet aus k5. Schritt 1: Positivkontrollen. Träger = Modell G (GPAR, Kanalsuche 5), Klartext Beda (Latein) bzw. Genesis (Deutsch), leerzeichenfrei.
 P1a Merkmal erstes Token (Kanal A1) | P1b Zattera-Slots 3+6 (A11.3-6) | P1c Endung = letzte zwei Token (A4)
 P2  Änderung: Kopie aus letzten K, ein Token ersetzt/eingefügt, das Token kodiert den Buchstaben (Kanal B2)
 P3  Akrostichon: erstes Token des Zeilen-Erstworts (Kanal C1)
Raster eps (Wort frei statt kodiert, Buchstabe geht verloren) x delta (nur jedes 1/delta-te Wort bzw. Zeile trägt).
Kodierung: Buchstaben nach Häufigkeitsrang auf Klassen nach Häufigkeitsrang in D (günstigste Wahl für den Schreiber).
Umsetzung P1/P3: D schlägt Wörter vor, bis eines die Klasse hat (max. 50, sonst letzter Vorschlag).
Gespeichert: Rohwerte S1/S2 des Zielkanals (Auswertung gegen N1-Schwellen in s5_auswertung.py), für P3 zusätzlich N2-p (200 Perm.),
für 3 Texte je Zelle der Abstand zu Voynich auf den 9 Kennzahlen (altstats.dist)."""
import sys,json,random,time
import numpy as np
from collections import Counter
from multiprocessing import Pool
from basis import *; from kanaele import wordfeat,extract,edit1,bsym
from messung import measure,encode,m1,m2,lagmi,shuffle_within,_flat
import korpus
from altstats import allstats,dist
V=voynich_sub(); nW=sum(len(l) for p in V for l in p['lines'])
LINES=[len(l) for p in V for l in p['lines']]
LINESTART=set(np.cumsum([0]+LINES[:-1]).tolist())
def plain(name):
    s=korpus.letters('Beda') if name=='Beda' else korpus.genesis_de(200000)
    return ''.join(c for c in s if 'a'<=c<='z')
PT={n:plain(n) for n in ('Beda','Genesis')}
CLS={'P1a':lambda w:wordfeat(w)[2]['A1'],'P1b':lambda w:wordfeat(w)[2]['A11.3-6'],'P1c':lambda w:wordfeat(w)[2]['A4'],
     'P3':lambda w:wordfeat(w)[2]['A1']}
TARGET={'P1a':'A1','P1b':'A11.3-6','P1c':'A4','P2':'B2','P3':'C1'}
# Klassenränge aus einem D-Text (Saat 999)
_ref=genGsub_words(nW,999)
RANK={k:[c for c,_ in Counter(f(w) for w in _ref).most_common() if c!='X'] for k,f in CLS.items()}
TOKRANK=[t for t,_ in Counter(t for w in _ref for t in toks(w)).most_common()]
def code(name,scheme):
    lr=[c for c,_ in Counter(PT[name]).most_common()]
    pool=TOKRANK if scheme=='P2' else RANK[scheme]
    return {c:pool[min(i,len(pool)-1)] for i,c in enumerate(lr)}
def make(scheme,name,eps,step,seed):
    r=random.Random(seed); g=GenG(seed,**gpar_sub()); C=code(name,scheme); it=iter(PT[name][(seed*7919)%100000:]); out=[]
    li=-1
    for i in range(nW):
        if i in LINESTART: li+=1
        carrier=(li%step==0 and i in LINESTART) if scheme=='P3' else (i%step==0)
        if not carrier: out.append(g.step()); continue
        target=C[next(it)]
        if r.random()<eps: out.append(g.step()); continue
        if scheme=='P2':
            W=g.words
            if not W: out.append(g.step()); continue
            prev_lt=W[-1][2]; cands=W[-g.K:]; ws=[fitw(prev_lt,c[1]) for c in cands]
            ts=toks(''.join(r.choices(cands,ws)[0][0]))
            j=r.randrange(len(ts)+1)
            if r.random()<0.5 and j<len(ts): ts[j]=target
            else: ts.insert(j,target)
            out.append(g.accept([''.join(ts)])); continue
        f=CLS[scheme]
        for _ in range(50):
            parts=g.propose()
            if f(''.join(parts))==target: break
        out.append(g.accept(parts))
    return out
def run(job):
    scheme,name,eps,step,seed,withdist=job
    ws=make(scheme,name,eps,step,seed); T=fill(ws,V); tgt=TARGET[scheme]
    if tgt in ('B2','C1'): ch=extract(T,wordch=[])
    else: ch=extract(T,words_only=True,wordch=[tgt])
    r=measure(ch[tgt],nsh=20,seed=seed,full=False)
    res=dict(scheme=scheme,name=name,eps=eps,step=step,seed=seed,S1=r['S1'],S2=r['S2'],I1=r['I1'],n=r['n'])
    if scheme=='P3':
        rng=np.random.default_rng(seed); codes,n,_=encode(ch['C1']); x,pid=_flat(codes); base=m1(codes,n,20,seed)['base']; s1=[]
        for _ in range(200): s1.append((lagmi(shuffle_within(x,pid,rng),pid,n)-base)[1:6].sum())
        res['p_N2']=float((1+(np.array(s1)>=r['S1']).sum())/201)
    if withdist:
        res['stats']=allstats(ws,rnd=random.Random(seed))
    return res
if __name__=='__main__':
    nper=int(sys.argv[1]) if len(sys.argv)>1 else 20; workers=int(sys.argv[2]) if len(sys.argv)>2 else 4
    jobs=[]
    for scheme in ('P1a','P1b','P1c','P2','P3'):
        for name in ('Beda','Genesis'):
            for eps in (0.0,0.2,0.4):
                for step in (1,2,3):
                    for s in range(nper): jobs.append((scheme,name,eps,step,100*s+1+int(eps*10)+step*1000,s<3))
    part=int(sys.argv[3]) if len(sys.argv)>3 else 0; nparts=int(sys.argv[4]) if len(sys.argv)>4 else 1
    jobs=jobs[part::nparts]; fn=f'k7_kontrollen_{part}.json'
    import os; out=json.load(open(fn)) if os.path.exists(fn) else []
    done={(r['scheme'],r['name'],r['eps'],r['step'],r['seed']) for r in out}; jobs=[j for j in jobs if j[:5] not in done]; print('offen',len(jobs),flush=True)
    t=time.time()
    with Pool(workers,maxtasksperchild=5) as p:
        for res in p.imap_unordered(run,jobs,chunksize=2):
            out.append(res)
            if len(out)%50==0: print(len(out),'/',len(jobs),round(time.time()-t),flush=True); json.dump(out,open(fn,'w'))
    json.dump(out,open(fn,'w')); print('fertig')
