"""Erkundung E1–E4 (Plan Abschnitt 7), ohne Schwelle.
E1 o-Anlaut je Label-Typ (Wilson-95-%-Intervall) gegen Fließtext derselben Hand(e) (alle Wörter und Zeilen-Erstwörter).
E2 Muster o[tk]…al (erstes Label-Wort) Lz/Ln gegen Ls.
E3 Paradigma: verschiedene Präfixe (qot/qok/qo/ot/ok/o/keins) je Label-Stamm im Fließtext derselben Hand gegen gleich häufige Nicht-Label-Stämme (1.000 Ziehungen).
E4 ot gegen ok × erstes Glyph des Stamms, Label gegen Fließtext derselben Hand (Transinformation, Permutation 2.000)."""
import re,numpy as np,random
from ocommon import *
from p2_lines import lines
from p2core import table
rng=np.random.default_rng(SEED+5)
res={}
# Fließtext je Hand
TXT={h:[w for e in running(h) for w in regwords(e)] for h in '12345'}
FIRST={h:[regwords(e)[0] for e in running(h) if regwords(e) and e['loc'].startswith('P')] for h in '12345'}
def labtype(e):
    if e['page']=='fRos': return 'fRos'
    return e['loc']
E1={}
for ty in ('Lz','Lf','Lc','Ls','Ln','Lt','L0','fRos'):
    L=[e for e in E if e['loc'].startswith('L') and labtype(e)==ty]
    k=sum(e['label'].startswith('o') for e in L); n=len(L)
    hs=Counter(e['meta'].get('H') for e in L)
    tr=sum(v*np.mean([w.startswith('o') for w in TXT[h]]) for h,v in hs.items() if h in TXT)/max(1,sum(v for h,v in hs.items() if h in TXT))
    fr=sum(v*np.mean([w.startswith('o') for w in FIRST[h]]) for h,v in hs.items() if h in FIRST and FIRST[h])/max(1,sum(v for h,v in hs.items() if h in FIRST and FIRST[h]))
    okot=sum(e['label'].startswith(('ok','ot')) for e in L)
    E1[ty]=dict(n=n,o_anlaut=round(100*k/n,1),ki95=wilson(k,n),ok_ot=round(100*okot/n,1),haende=dict(hs),
                fliesstext_o=round(100*tr,1),zeilen_erst_o=round(100*fr,1))
    print('E1',ty,E1[ty])
res['E1']=E1
# E2
pat=re.compile(r'^o[tk].*al$')
E2={}
for ty in ('Lz','Ln','Ls'):
    L=[e['label'].split('.')[0] for e in E if e['loc']==ty]
    k=sum(bool(pat.match(w)) for w in L); E2[ty]=dict(n=len(L),treffer=k,pct=round(100*k/len(L),1),ki95=wilson(k,len(L)))
    if ty!='Ls': E2[ty+'_ganzes_label']=sum(bool(re.match(r'^o[tk].*al$',e['label'])) for e in E if e['loc']==ty)
LzLn=E2['Lz']['treffer']+E2['Ln']['treffer']; nLzLn=E2['Lz']['n']+E2['Ln']['n']
E2['Lz+Ln']=dict(n=nLzLn,treffer=LzLn,pct=round(100*LzLn/nLzLn,1))
E2['vorabdruck']='49/386 Nymphen (12,7 %) gegen 0/83 Sterne'
res['E2']=E2; print('E2',E2)
# E3
E3={}
for name,locs,h in (('Tierkreis',['Lz'],'4'),('Pharma',['Lf','Lc'],'1')):
    pre=defaultdict(set); cnt=Counter()
    for w in TXT[h]:
        s,p=tstrip(w); pre[s].add(p); cnt[s]+=1
    ls={lstrip(e['label'].split('.')[0])[0] for e in E if e['loc'] in locs}
    ls=[s for s in ls if s in cnt and len(s)>=3]
    bylen=defaultdict(list)
    for s,c in cnt.items():
        if s not in ls and len(s)>=3: bylen[c].append(s)
    pool=sorted((c,s) for cs in bylen.values() for s in cs for c in [cnt[s]])
    pc=np.log([c for c,_ in pool]); MC={}
    def match(c):
        """Gleich häufige Vergleichsstämme: alle mit Häufigkeit im Faktor 1,25, mindestens die 10 nächsten (log-Abstand)."""
        if c in MC: return MC[c]
        d=np.abs(pc-np.log(c)); idx=np.where(d<=np.log(1.25))[0]
        if len(idx)<10: idx=np.argsort(d)[:10]
        MC[c]=[pool[i][1] for i in idx]; return MC[c]
    real=np.mean([len(pre[s]) for s in ls])
    sims=[np.mean([len(pre[random.Random(SEED+i*7919+j).choice(match(cnt[s]))]) for j,s in enumerate(ls)]) for i in range(1000)]
    E3[name]=dict(n_staemme=len(ls),praefixe_label=round(real,3),praefixe_vergleich=round(float(np.mean(sims)),3),
                  band95=[round(float(x),3) for x in np.percentile(sims,[2.5,97.5])],p_zweiseitig=round(float(min(1,2*min(np.mean(np.array(sims)>=real),np.mean(np.array(sims)<=real)))),4),
                  haeufigkeit_median=float(np.median([cnt[s] for s in ls])))
    print('E3',name,E3[name])
res['E3']=E3
# E4
def mi(a,b):
    A,nA=np.unique(a,return_inverse=True); B,nB=np.unique(b,return_inverse=True)
    c=np.zeros((len(A),len(B))); np.add.at(c,(nA,nB),1); p=c/c.sum(); pa=p.sum(1,keepdims=True); pb=p.sum(0,keepdims=True)
    with np.errstate(divide='ignore',invalid='ignore'): return float(np.nansum(np.where(p>0,p*np.log2(p/(pa*pb)),0)))
def g1(s):
    g=glyphs(s); return g[0] if g else ''
E4={}
for name,locs,h in (('Tierkreis',['Lz'],'4'),('Pharma',['Lf','Lc'],'1')):
    out={}
    for src,words in (('label',[e['label'].split('.')[0] for e in E if e['loc'] in locs]),('fliesstext',TXT[h])):
        pp=[];gg=[]
        for w in words:
            s,p=lstrip(w)
            if p in ('ot','ok'): pp.append(p); gg.append(g1(s))
        pp=np.array(pp); gg=np.array(gg); m=mi(pp,gg)
        null=[mi(rng.permutation(pp),gg) for _ in range(NPERM)]
        tab=defaultdict(Counter)
        for p,g in zip(pp,gg): tab[g][p]+=1
        top={g:dict(v) for g,v in sorted(tab.items(),key=lambda x:-sum(x[1].values()))[:8]}
        out[src]=dict(n=len(pp),mi_bit=round(m,4),null_mittel=round(float(np.mean(null)),4),p=round(float((1+np.sum(np.array(null)>=m))/(NPERM+1)),4),tabelle=top)
    E4[name]=out; print('E4',name,out)
res['E4']=E4
# Zusatz zu P2 (beschreibend): o-Quote je Fuge in Hand 1, zulässige Stämme, und Anteil q-Formen unter den Nicht-o-Formen
from p2core import eligible
from p2_lines import vdecomp
T,_=eligible(table(lines('1'),vdecomp))
qs={}
for t,(w) in zip(T,[None]*len(T)): pass
L1=[];
for L in lines('1'):
    ws=L['words']
    for i,(w,reg) in enumerate(ws):
        if not reg: continue
        s,p=tstrip(w); fu='^' if i==0 else (ws[i-1][0][-1] if ws[i-1][0][-1:].isalpha() else 'X'); L1.append((s,p,fu))
ok={t['stamm'] for t in T}
fz=defaultdict(Counter)
for s,p,fu in L1:
    if s in ok: fz[fu]['o' if p in OPRE else ('q' if p.startswith('q') else 'nackt')]+=1
res['P2_fuge_beschreibung_hand1']={fu:dict(n=sum(c.values()),o=round(100*c['o']/sum(c.values()),1),q=round(100*c['q']/sum(c.values()),1),nackt=round(100*c['nackt']/sum(c.values()),1)) for fu,c in sorted(fz.items(),key=lambda x:-sum(x[1].values())) if sum(c.values())>=40}
print('Fuge',res['P2_fuge_beschreibung_hand1'])
save('erkundung.json',res)
