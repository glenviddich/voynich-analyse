"""Zulassung der Bildmerkmale (Plan Abschnitt 7): Erstkodierung pflanzen/bildkodierung.csv (A) gegen blinde Zweitkodierung daten/bildkodierung_B.csv (B).
Binär: Cohens kappa >= 0,60; teile: Spearman >= 0,60. Brindley (all_visual_scores.json) als Erstkodierung für 6/7:
6 complexity gegen teile (A/B-Mittel), Spearman >= 0,60; 7 stem verzweigt (branching/multi) gegen einfach (single), kappa gegen B.staengel.
Konsens: binär = nur Seiten, auf denen beide Kodierungen übereinstimmen; Rang = Mittel der Ränge. Ausgabe daten/merkmale.json."""
import csv,json,sys,os
from scipy.stats import spearmanr, rankdata
import numpy as np
A={r['seite']:r for r in csv.DictReader(open('../../09-herbal-plant-identification/data/bildkodierung.csv'))}
B={r['seite']:r for r in csv.DictReader(open('../../10-chol-doubling-and-root-feature/data/bildkodierung_B.csv'))}
BR={x['folio']:x for x in json.load(open(os.environ.get('CC_BRINDLEY','../../../data/external/brindley_all_visual_scores.json')))}
def kappa(x,y):
    x=np.array(x);y=np.array(y);po=(x==y).mean();pe=sum((x==k).mean()*(y==k).mean() for k in set(x)|set(y))
    return (po-pe)/(1-pe) if pe<1 else float('nan')
def I(r,k): return int(r[k])
def teile(r): return I(r,'blatt_t')+I(r,'bluete_t')+(I(r,'wurzel')>0)
F={'wurzel2':lambda r:int(I(r,'wurzel')==2),'wurzel1':lambda r:int(I(r,'wurzel')>=1),
   'blatt2':lambda r:int(I(r,'blatt_t')>=2),'bluete1':lambda r:int(I(r,'bluete_t')>=1)}
pages=[p for p in A if p in B and B[p]['wurzel']!='']
out={'seiten_AB':len(pages),'merkmale':{},'werte':{}}
for k,f in F.items():
    a=[f(A[p]) for p in pages]; b=[f(B[p]) for p in pages]; kp=kappa(a,b)
    cons={p:f(A[p]) for p in pages if f(A[p])==f(B[p])}
    out['merkmale'][k]=dict(maß='kappa',wert=round(kp,3),zugelassen=bool(kp>=0.60),A_ja=sum(a),B_ja=sum(b),konsens_n=len(cons),uebereinst=round(np.mean(np.array(a)==np.array(b)),3))
    if kp>=0.60: out['werte'][k]=cons
ta=[teile(A[p]) for p in pages]; tb=[teile(B[p]) for p in pages]; rho=spearmanr(ta,tb)[0]
out['merkmale']['teile']=dict(maß='spearman',wert=round(rho,3),zugelassen=bool(rho>=0.60))
tm={p:(x+y)/2 for p,x,y in zip(pages,rankdata(ta),rankdata(tb))}
if rho>=0.60: out['werte']['teile']=tm
bp=[p for p in pages if p in BR]
rc=spearmanr([BR[p]['complexity'] for p in bp],[tm[p] for p in bp])[0]
out['merkmale']['komplexitaet_brindley']=dict(maß='spearman gegen teile (A/B-Mittel)',wert=round(rc,3),n=len(bp),zugelassen=bool(rc>=0.60))
if rc>=0.60: out['werte']['komplexitaet_brindley']={p:BR[p]['complexity'] for p in bp}
sm={'branching':1,'multi':1,'single':0}
sp=[p for p in bp if BR[p]['stem'] in sm and B[p].get('staengel','')!='']
ks=kappa([sm[BR[p]['stem']] for p in sp],[int(B[p]['staengel']) for p in sp])
out['merkmale']['staengel_brindley']=dict(maß='kappa gegen B.staengel',wert=round(ks,3),n=len(sp),zugelassen=bool(ks>=0.60),
   brindley_verzweigt=sum(sm[BR[p]['stem']] for p in sp),B_verzweigt=sum(int(B[p]['staengel']) for p in sp))
if ks>=0.60: out['werte']['staengel_brindley']={p:sm[BR[p]['stem']] for p in sp if sm[BR[p]['stem']]==int(B[p]['staengel'])}
json.dump(out,open('../../10-chol-doubling-and-root-feature/data/merkmale.json','w'),indent=1)
print(json.dumps(out['merkmale'],indent=1,ensure_ascii=False))
