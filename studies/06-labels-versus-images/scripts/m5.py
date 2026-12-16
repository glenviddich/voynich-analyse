"""M5 (Erkundung): Q13 zwei Stoffe? Seitentyp (daten/q13_seitentypen.csv) gegen Text.
Kennzahl: mittlere Kosinus-Ähnlichkeit (Worthäufigkeiten; Glyphen-Trigramme) innerhalb Typ minus zwischen Typen, nur Paare aus verschiedenen Bögen,
Seiten vom Typ 0 ausgelassen. Null: Typ-Vektoren der Bögen über die 5 Bögen permutieren (alle 120 Permutationen, Seiten eines Bogens bleiben zusammen).
Abbruchregel: jeder Bogen nur ein Typ -> nicht entscheidbar. Beschreibend: Top-20-Anteil der Lage je Typ."""
import numpy as np, itertools, csv
from bcommon import *
T=[r for r in csv.reader(open(os.path.join(OUT,'q13_seitentypen.csv'))) if r and not r[0].startswith('#')][1:]
typ={r[0]:r[2] for r in T}; bog={r[0]:int(r[1]) for r in T}
pages=[p for p in typ if typ[p]!='0']
W={p:[w for e in E if e['page']==p and e['loc'].startswith('P') for w,u in zip(e['words'],e['unsure']) if not u] for p in pages}
def tri(ws):
    c=Counter()
    for w in ws:
        g=['^']+glyphs(w)+['$']
        for i in range(len(g)-2): c[tuple(g[i:i+3])]+=1
    return c
def cos(a,b):
    k=set(a)|set(b); va=np.array([a.get(x,0) for x in k],float); vb=np.array([b.get(x,0) for x in k],float)
    return float(va@vb/np.linalg.norm(va)/np.linalg.norm(vb))
V={'wort':{p:Counter(W[p]) for p in pages},'trigramm':{p:tri(W[p]) for p in pages}}
S={k:{(a,b):cos(v[a],v[b]) for a,b in itertools.combinations(pages,2) if bog[a]!=bog[b]} for k,v in V.items()}
def stat(tp,k):
    inn=[s for (a,b),s in S[k].items() if tp[a]==tp[b]]; zw=[s for (a,b),s in S[k].items() if tp[a]!=tp[b]]
    return np.mean(inn)-np.mean(zw),len(inn),len(zw)
bogen=sorted(set(bog.values())); res={}
einheitlich=all(len({typ[p] for p in pages if bog[p]==b})==1 for b in bogen)
res['jeder_bogen_ein_typ']=einheitlich; res['typen_je_bogen']={b:sorted(typ[p] for p in typ if bog[p]==b) for b in bogen}
for k in V:
    obs,ni,nz=stat(typ,k); null=[]
    for perm in itertools.permutations(bogen):
        mp=dict(zip(bogen,perm))
        # Seitentypen von Bogen b auf Bogen mp[b] übertragen (Seiten in Folioreihenfolge)
        tp={}
        for b in bogen:
            src=[p for p in sorted(typ) if bog[p]==b]; dst=[p for p in sorted(typ) if bog[p]==mp[b]]
            for s_,d_ in zip(src,dst): tp[d_]=typ[s_]
        tp={p:tp[p] for p in pages if tp.get(p,'0')!='0'}
        pp=[p for p in pages if p in tp]
        inn=[s for (a,b),s in S[k].items() if a in tp and b in tp and tp[a]==tp[b]]; zw=[s for (a,b),s in S[k].items() if a in tp and b in tp and tp[a]!=tp[b]]
        if inn and zw: null.append(np.mean(inn)-np.mean(zw))
    res[k]=dict(diff=round(obs,4),paare_innen=ni,paare_zwischen=nz,p=round(float(np.mean(np.array(null)>=obs-1e-12)),3),n_perm=len(null))
alle=[w for p in pages for w in W[p]]; top20=set(w for w,_ in Counter(alle).most_common(20))
res['top20_anteil_je_typ']={t:round(100*np.mean([w in top20 for p in pages if typ[p]==t for w in W[p]]),1) for t in 'BRM'}
res['woerter_je_typ']={t:sum(len(W[p]) for p in pages if typ[p]==t) for t in 'BRM'}
save('m5.json',res); print(json.dumps(res,ensure_ascii=False,indent=1))
