"""Erkundung (Plan Abschnitt 9), ohne Urteil: Lage der Doppelungen in Zeile/Absatz, Kontext, Dreifachfolgen,
chol-Dichte gegen Merkmale, Verteilung über Bögen (ZL $B) und die stabilen Bogenpaare aus tierkreis/ERGEBNIS.md."""
import sys,os,json,csv; sys.path.insert(0,os.path.dirname(__file__))
import cc, numpy as np
from collections import Counter,defaultdict
L=cc.load(); meta={}
for line in open(cc.ZL,encoding='utf-8',errors='replace'):
    import re
    m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
    if m: meta[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2)))
ev=[r for r in csv.DictReader(open('../../10-chol-doubling-and-root-feature/data/doppelungen.csv')) if r['luecke']=='0' and r['abschnitt']=='H']
out={}
# relative Position in der Zeile (Position des zweiten Worts)
rel=[(int(r['pos']))/(int(r['zeilenlaenge'])-1) for r in ev]
out['relpos_mittel']=round(float(np.mean(rel)),3); out['am_zeilenanfang(pos=1)']=sum(r['pos']=='1' for r in ev); out['am_zeilenende']=sum(int(r['pos'])==int(r['zeilenlaenge'])-1 for r in ev)
# Zeile im Absatz
pos_in_par={}; pi=-1; prev=None
for d in L:
    if d['page']!=prev or d['pstart']: pi=0
    else: pi+=1
    pos_in_par[(d['page'],d['n'])]=pi; prev=d['page']
out['zeile_im_absatz']=Counter(min(pos_in_par[(r['seite'],int(r['zeile']))],5) for r in ev)
out['dreifach']=sum(r['dreifach']=='1' for r in ev)
out['vor']=Counter(r['vor'] for r in ev).most_common(8); out['nach']=Counter(r['nach'] for r in ev).most_common(8)
out['vor_familie']=sum(r['vor'] in cc.FAM for r in ev); out['nach_familie']=sum(r['nach'] in cc.FAM for r in ev)
# Bögen
bog=Counter((meta[r['seite']].get('Q'),meta[r['seite']].get('B')) for r in ev)
out['boegen']={f'{q}{b}':c for (q,b),c in sorted(bog.items())}
pairs={'f1+f8 / f42+f47':['f1','f8','f42','f47'],'f3+f6 / f17+f24':['f3','f6','f17','f24'],'f18+f23 / f44+f45':['f18','f23','f44','f45'],'f27+f30 / f49+f56':['f27','f30','f49','f56']}
fol=lambda p:re.match(r'(f\d+)',p).group(1)
out['stabile_bogenpaare']={k:sum(fol(r['seite']) in v for r in ev) for k,v in pairs.items()}
# Anteil der Wörter dieser Folien am Kräuter-A-Text
allA=Counter(); 
for d in L:
    if d['I']=='H' and d['L']=='A': allA[fol(d['page'])]+=len(d['toks'])
tot=sum(allA.values())
out['stabile_bogenpaare_wortanteil']={k:round(sum(allA[f] for f in v)/tot,3) for k,v in pairs.items()}
out['ereignisse']=len(ev)
# chol-Dichte gegen Merkmale (Tabelle)
M=json.load(open('../../10-chol-doubling-and-root-feature/data/merkmale.json'))['werte']
info=defaultdict(lambda:[0,0])
for d in L:
    if d['I']=='H' and d['L']=='A':
        for w,ok,_ in d['toks']: info[d['page']][0]+=1; info[d['page']][1]+=(ok and w in cc.FAM)
tab={}
for k,v in M.items():
    if k=='teile':
        ps=[p for p in v if p in info]; from scipy.stats import spearmanr
        tab[k]=dict(spearman=round(float(spearmanr([v[p] for p in ps],[info[p][1]/info[p][0] for p in ps])[0]),3),n=len(ps))
    else:
        g={0:[],1:[]}
        for p,x in v.items():
            if p in info: g[int(x)].append(100*info[p][1]/info[p][0])
        tab[k]={str(x):dict(n=len(g[x]),je100=round(float(np.mean(g[x])),2) if g[x] else None) for x in g}
out['dichte_merkmale']=tab
print(json.dumps(out,indent=1,ensure_ascii=False,default=str))
json.dump(out,open('../../10-chol-doubling-and-root-feature/data/erkundung.json','w'),indent=1,ensure_ascii=False,default=str)
