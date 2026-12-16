"""Auswertung Schritt 2 gegen N1: je Kanal z-Wert gegen 200 D-Texte (Mittel/SD), empirisches p, familienweite Schwelle
= 95-%-Quantil des Maximums der z-Werte über alle Kanäle je D-Text (getrennt für S1 und S2; Hauptfamilie ohne N2-Kanäle,
eigene Familie für die '_innen'-Varianten). z statt Rohwert, weil Kanäle mit vielen Klassen sonst das Maximum allein bestimmen
(vor dem Lauf festgelegt)."""
import json,sys
import numpy as np
from kanaele import N2CH
nul=json.load(open('s2_null.json')); V=json.load(open('s3_voynich.json'))
res=V['res']; seeds=sorted(nul,key=int); ND=len(seeds)
chs=[k for k in res if all(k in nul[i] for i in seeds)]
fehlt=[k for k in res if k not in chs]; print('Kanäle ohne D-Vergleich (fehlen in D-Texten):',fehlt)
fam_main=[k for k in chs if not k.endswith('_innen') and k not in N2CH]
fam_inn=[k for k in chs if k.endswith('_innen')]
tab={}
for k in chs:
    row={}
    for s in ('S1','S2','I1'):
        d=np.array([nul[i][k][s] for i in seeds]); mu,sd=d.mean(),d.std(ddof=1)+1e-12
        row[s]=res[k][s]; row[s+'_D']=float(mu); row['z'+s]=float((res[k][s]-mu)/sd); row['p'+s]=float((1+(d>=res[k][s]).sum())/(ND+1))
        row['_d'+s]=(d-mu)/sd
    row.update(n=res[k]['n'],len=res[k]['len'],h1=res[k].get('h1'),r21=res[k].get('r21'),r32=res[k].get('r32'))
    tab[k]=row
thr={}
for fam,name in ((fam_main,'haupt'),(fam_inn,'innen')):
    for s in ('S1','S2'):
        mx=np.max(np.array([tab[k]['_d'+s] for k in fam]),axis=0)
        thr[(name,s)]=float(np.quantile(mx,0.95))
out=dict(ND=ND,thr={f'{a}/{b}':v for (a,b),v in thr.items()},rows={})
for k,row in tab.items():
    fam='haupt' if k in fam_main else ('innen' if k in fam_inn else 'N2')
    r={kk:v for kk,v in row.items() if not kk.startswith('_')}; r['fam']=fam
    if fam!='N2':
        r['ueber']=[s for s in ('S1','S2') if row['z'+s]>thr[(fam,s)]]
    out['rows'][k]=r
json.dump(out,open('s5_auswertung.json','w'),indent=0)
print('D-Texte',ND,'Schwellen (z):',out['thr'])
srt=sorted(out['rows'].items(),key=lambda x:-max(x[1]['zS1'],x[1]['zS2']))
print('Top 25 nach max(zS1,zS2):')
for k,r in srt[:25]: print(f"{k:16} n={r['n']:3} S1={r['S1']:.4f} (D {r['S1_D']:.4f}, z {r['zS1']:6.1f}, p {r['pS1']:.3f})  S2={r['S2']:.4f} (D {r['S2_D']:.4f}, z {r['zS2']:6.1f}, p {r['pS2']:.3f}) über={r.get('ueber')}")
print('Anzahl über Schwelle:',sum(bool(r.get('ueber')) for r in out['rows'].values()))
print('Anteil Kanäle mit S1 unter D-Mittel:',np.mean([r['zS1']<0 for r in out['rows'].values()]))
