"""Kopiergeneratoren, auf Voynich kalibriert (Gittersuche), gegen 9 Kennzahlen:
h2/h1, Länge, TTR, Dichte(gemischt), lokaler Kopierfaktor, Einzelformen, Rand-MI, Folgewort%, Wort-MI.
Baustein-Inventar = Voynich-Durchläufe (s2) mit ihren Häufigkeiten (bewusst gegeben, getestet wird der PROZESS).
 A  Wort-Kopie (Timm/Schinner-artig): neues Wort = Kopie aus letzten K Wörtern mit Mutation (1 Baustein ersetzen / 1 Glyphe im selben Slot tauschen) oder frisch aus Bausteinen
 B  Baustein-Strom: Kopie auf Baustein-Ebene aus letzten K Bausteinen, Leerzeichen zufällig (Voynich-Verteilung Bausteine/Wort)
 C  B + Anschlussregel: frischer Baustein abhängig vom letzten Zeichen des vorigen Bausteins (Tabelle aus Voynich)"""
import sys,re,random,math,pickle,itertools; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from sig import metrics,lev1
from k1 import bench,VLINES,TOK
random.seed(127)
R=pickle.load(open('runs.pkl','rb')); o,slots,rank,G=pickle.load(open('slots.pkl','rb'))
RT=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
inv=Counter(x for r in R for x in r); units=list(inv); uw=[inv[u] for u in units]
upw=Counter(len(r) for r in R); upk=list(upw); upv=[upw[k] for k in upk]
# Anschlusstabelle: erstes Token des nächsten Bausteins ~ letztes Token des vorigen (über alle Bausteingrenzen im Strom)
stream=[x for r in R for x in r]
lastT=lambda u:RT.findall(u)[-1]; firstT=lambda u:RT.findall(u)[0]
cond=defaultdict(Counter)
for a,b in zip(stream,stream[1:]): cond[lastT(a)][b]+=1
condL={k:(list(c),list(c.values())) for k,c in cond.items()}
slotof={g:i for i,sl in enumerate(slots) for g in sl}
def mutate_glyph(u):
    ts=RT.findall(u)
    if not ts: return u
    i=random.randrange(len(ts)); t=ts[i]
    if t in slotof:
        alts=[g for g in slots[slotof[t]] if g!=t]
        if alts: ts[i]=random.choice(alts)
        elif random.random()<0.5 and len(ts)>1: del ts[i]
    return ''.join(ts)
def fresh(prev=None,C=False):
    if C and prev is not None and lastT(prev) in condL:
        us,ws=condL[lastT(prev)]; return random.choices(us,ws)[0]
    return random.choices(units,uw)[0]
def gen(model,q,mut,K,n=22000):
    if model=='A':
        words=[]
        while len(words)<n:
            if words and random.random()<q:
                src=random.choice(words[-K:]); parts=src[:]
                if random.random()<mut:
                    j=random.randrange(len(parts))
                    parts[j]=mutate_glyph(parts[j]) if random.random()<0.5 else fresh()
                words.append(parts)
            else:
                k=random.choices(upk,upv)[0]; words.append([fresh() for _ in range(k)])
        return [''.join(p) for p in words]
    st=[]
    while len(st)<n*1.6:
        if st and random.random()<q:
            u=random.choice(st[-K:])
            if random.random()<mut: u=mutate_glyph(u)
        else: u=fresh(st[-1] if st else None,C=(model=='C'))
        st.append(u)
    out=[];i=0
    while i<len(st):
        k=random.choices(upk,upv)[0]; out.append(''.join(st[i:i+k])); i+=k
    return out[:n]
def near(ws):
    return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
def allstats(ws,NT=15000):
    ws=[w for w in ws if w][:NT]
    m=metrics(ws); sh=ws[:];random.shuffle(sh); d=near(sh); nr=near(ws)
    lines=[ws[i:i+9] for i in range(0,len(ws),9)]
    b=bench(lines,lambda w:TOK.findall(w),NT)
    return dict(r=m['h2']/m['h1'],L=m['len'],T=len(set(ws[:10000]))/10000,D=d,loc=nr/max(d,1e-9),hap=b['hapax'],edge=b['edge'],nxt=b['nextp'],wmi=b['wordmi'])
SC=dict(r=0.05,L=0.5,T=0.05,D=0.03,loc=0.1,hap=0.05,edge=0.03,nxt=0.01,wmi=0.1)
def dist(s,v): return {k:abs(s[k]-v[k])/SC[k] for k in SC}
if __name__=='__main__':
    VW=[w for l in VLINES for w in l]
    v=allstats(VW); print('VOYNICH',' '.join(f'{k}={x:.3f}' for k,x in v.items()),flush=True)
    best={}
    for model in 'ABC':
        for q,mut,K in itertools.product((0.2,0.4,0.6),(0.3,0.7),(10,40)):
            s=allstats(gen(model,q,mut,K)); d=dist(s,v); tot=sum(d.values())
            if model not in best or tot<best[model][0]: best[model]=(tot,(q,mut,K),s,d)
        tot,par,s,d=best[model]
        print(f'\nModell {model} bestes q,mut,K={par} Gesamtabstand {tot:.1f}',flush=True)
        print('  Werte  :',' '.join(f'{k}={x:.3f}' for k,x in s.items()))
        print('  Abstand:',' '.join(f'{k}={x:.1f}' for k,x in d.items()))
    pickle.dump(best,open('k2_best.pkl','wb'))
