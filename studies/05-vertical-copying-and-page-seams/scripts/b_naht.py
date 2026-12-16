"""Teil B: Schreibreihenfolge über Nahtstellen. S(X->Y) = Anteil ähnlicher Wortpaare (Token-Editdistanz <=1, >=2 Token)
zwischen letzten 3 Zeilen von X und ersten 3 Zeilen von Y. Einheit = Blattseite (Fließtext P0/P1/Pb, inkl. Lückenzeilen; Paneele einer Seite zusammengefügt).
B0 Eichung an Seiten mit >=12 Zeilen (Mitte durchgeschnitten) gegen Scheinfortsetzungen = Anfänge anderer Seiten gleicher Hand+Currier
(gleiche Lage, wenn dort >=5 Kandidaten). AUC < 0,60 -> Teil B endet. Sonst B1 Hypothesen h1-h4 gegen h0 je Hand."""
import re,sys,numpy as np,random
from collections import defaultdict,OrderedDict
import qdata,qcore
random.seed(21); rng=np.random.default_rng(21)
V,O=qdata.voynich()
units=OrderedDict()
for l in V:
    m=re.match(r'f(\d+)([rv])',l['page']); u=(int(m.group(1)),m.group(2))
    d=units.setdefault(u,dict(lines=[],H=l['H'],L=l['L'],Q=l['Q'],B=l['B'],F=l['F'],pages=[]))
    if l['page'] not in d['pages']: d['pages'].append(l['page'])
    d['lines'].append([w[0] for w in l['words'] if w[0]])
types=sorted({t for d in units.values() for ln in d['lines'] for t in ln}); tid={t:i for i,t in enumerate(types)}
M=qcore.lev_class_matrix(types)
def ids(lines): return np.array([tid[t] for ln in lines for t in ln],int)
def S(a,b):
    if len(a)==0 or len(b)==0: return np.nan
    return (M[a[:,None],b[None,:]]>0).mean()
END={u:ids(d['lines'][-3:]) for u,d in units.items()}; BEG={u:ids(d['lines'][:3]) for u,d in units.items()}
def auc(t,f):
    f=np.asarray([x for x in f if not np.isnan(x)]); return ((f<t).sum()+0.5*(f==t).sum())/len(f) if len(f) else np.nan
print('Einheiten (Blattseiten mit Fließtext):',len(units))
# ---------- B0 ----------
rows=[]
for u,d in units.items():
    n=len(d['lines'])
    if n<12: continue
    top=d['lines'][:n//2]; bot=d['lines'][n//2:]
    st=S(ids(top[-3:]),ids(bot[:3]))
    same=[v for v,e in units.items() if v!=u and e['H']==d['H'] and e['L']==d['L']]
    sq=[v for v in same if units[v]['Q']==d['Q']]
    cand=sq if len(sq)>=5 else same
    fs=[S(ids(top[-3:]),BEG[v]) for v in cand]
    rows.append((u,d['H'],st,auc(st,fs),int(all(st>x for x in fs if not np.isnan(x))),len(cand),len(sq)>=5))
A=np.nanmean([r[3] for r in rows]); r1=np.mean([r[4] for r in rows])
print(f'\n## B0 Eichung: {len(rows)} Seiten >=12 Zeilen; AUC = {A:.3f}; Rang-1 = {100*r1:.1f}% (Zufall ~{100*np.mean([1/(r[5]+1) for r in rows]):.1f}%)')
for h in sorted({r[1] for r in rows},key=str):
    rr=[r for r in rows if r[1]==h]; print(f'  Hand {h}: n={len(rr)} AUC={np.nanmean([r[3] for r in rr]):.3f} Rang1={100*np.mean([r[4] for r in rr]):.0f}%')
bs=[np.nanmean([rows[i][3] for i in rng.integers(len(rows),size=len(rows))]) for _ in range(1000)]
print(f'  AUC 95%-Intervall (Bootstrap Seiten) [{np.percentile(bs,2.5):.3f},{np.percentile(bs,97.5):.3f}]')
st_mean=np.nanmean([r[2] for r in rows]); print(f'  mittl. S echt {st_mean:.4f}')
if A<0.60:
    print('\nB0 AUC < 0,60: Teil B endet hier mit "nicht trennscharf".'); sys.exit()
# ---------- B1 ----------
U=list(units); 
def side(u,s): return (u[0],s) if (u[0],s) in units else None
bif=defaultdict(list)
for u,d in units.items(): bif[(d['Q'],d['B'])].append(u)
H={}
H['h1 recto->verso']=[(u,(u[0],'v')) for u in U if u[1]=='r' and (u[0],'v') in units]
H['h2 Lesefolge verso->nächstes']=[(U[i],U[i+1]) for i in range(len(U)-1) if U[i][1]=='v' and U[i+1][1]=='r']
def LR(us):
    Ls=sorted({u[0] for u in us if units[u]['F'] in 'abcd'}); Rs=sorted({u[0] for u in us if units[u]['F'] in 'wxyz'})
    return (Ls[0] if len(Ls)==1 else None),(Rs[0] if len(Rs)==1 else None)
for nm,(a,b) in (('h3 innen Lv->Rr',(('L','v'),('R','r'))),('h3 innen Rr->Lv',(('R','r'),('L','v'))),('h3 außen Rv->Lr',(('R','v'),('L','r'))),('h3 außen Lr->Rv',(('L','r'),('R','v')))):
    H[nm]=[]
    for k,us in bif.items():
        l,r=LR(us)
        if l is None or r is None: continue
        f={'L':l,'R':r}; x=(f[a[0]],a[1]); y=(f[b[0]],b[1])
        if x in units and y in units: H[nm].append((x,y))
H['h4 gleicher Bogen, beliebig']=[(x,y) for us in bif.values() for x in us for y in us if x!=y]
print('\n## B1 echte Seitenwechsel: mittl. S(X->Y) vs h0 (Zufallsseite gleicher Hand+Lage), AUC, Permutations-p (5000x), Bonferroni')
nh=len(H)*3; res=[]
for nm,pairs in H.items():
    for h in ('1','2','3'):
        pp=[(x,y) for x,y in pairs if units[x]['H']==h and units[y]['H']==h]
        pool={x:[z for z in U if z!=x and units[z]['H']==h and units[z]['Q']==units[x]['Q']] for x,_ in pp}
        pp=[(x,y) for x,y in pp if len([z for z in pool[x] if z!=y])>=2]
        if len(pp)<3: print(f'  {nm:30} Hand {h}: zu wenige Paare ({len(pp)})'); continue
        obs=np.array([S(END[x],BEG[y]) for x,y in pp]); ok=~np.isnan(obs)
        au=np.nanmean([auc(S(END[x],BEG[y]),[S(END[x],BEG[z]) for z in pool[x] if z!=y]) for x,y in pp])
        cand={x:np.array([S(END[x],BEG[z]) for z in pool[x] if z!=y]) for x,y in pp}
        cand={x:c[~np.isnan(c)] for x,c in cand.items()}
        om=np.nanmean(obs); cnt=0
        for _ in range(5000):
            sm=np.mean([cand[x][rng.integers(len(cand[x]))] for x,_ in pp if len(cand[x])]); cnt+=sm>=om
        p=(cnt+1)/5001; rev=np.nanmean([S(END[y],BEG[x]) for x,y in pp])
        res.append((nm,h,len(pp),om,au,p,min(1,p*nh),rev))
        print(f'  {nm:30} Hand {h}: n={len(pp):3} S={om:.4f} rückwärts={rev:.4f} AUC={au:.3f} p={p:.4f} p_Bonf={min(1,p*nh):.3f}')
import pickle; pickle.dump(dict(B0=rows,B1=res),open('b.pkl','wb'))
