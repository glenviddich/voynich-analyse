"""Plan 7 (Kanalsuche B, Teiltext KS_SUBL, Null G_B aus KS_GPARFILE), abgeleitet aus k5. Kanalsuche 5 (Träger/Null G): Auswertung Positivkontrollen: Nachweis am Zielkanal gegen N1-Familienschwellen (z gegen 200 D-Texte); P3 zusätzlich N2 (Bonferroni 0,05/6).
Abstand zu Voynich (9 Kennzahlen) je Schema/Zelle."""
import json,glob,random,re
import numpy as np
from collections import defaultdict
A=json.load(open('k7_auswertung.json')); nul=json.load(open('k7_null.json')); thr=A['thr']
K=[r for f in glob.glob('k7_kontrollen_*.json') for r in json.load(open(f))]
TARGET={'P1a':'A1','P1b':'A11.3-6','P1c':'A4','P2':'B2','P3':'C1'}
def zz(ch,s,v):
    d=np.array([nul[i][ch][s] for i in nul]); return (v-d.mean())/d.std(ddof=1)
from basis import ZL
from parse import load
from altstats import allstats,dist
from basis import voynich_sub
VW=[w for p in voynich_sub() for l in p['lines'] for w in l]   # Plan 7: Abstand gegen den Teiltext
vst=allstats(VW,rnd=random.Random(131))
cell=defaultdict(list)
for r in K:
    ch=TARGET[r['scheme']]; z1=zz(ch,'S1',r['S1']); z2=zz(ch,'S2',r['S2'])
    det1=z1>thr['haupt/S1']; det2=z2>thr['haupt/S2']
    if r['scheme']=='P3': det1=r['p_N2']<0.05/6
    d=sum(dist(r['stats'],vst).values()) if 'stats' in r else None
    cell[(r['scheme'],r['eps'],r['step'])].append(dict(z1=z1,z2=z2,d1=det1,d2=det2,any=det1 or det2,dist=d))
out=[]
print('Schema eps delta  n  Nachweis S1  S2  S1|S2   z1(Mittel) z2(Mittel)  Abstand(Mittel, n)')
for k in sorted(cell):
    c=cell[k]; ds=[x['dist'] for x in c if x['dist'] is not None]
    row=dict(scheme=k[0],eps=k[1],delta=f'1/{k[2]}',n=len(c),S1=np.mean([x['d1'] for x in c]),S2=np.mean([x['d2'] for x in c]),any=np.mean([x['any'] for x in c]),
             z1=float(np.mean([x['z1'] for x in c])),z2=float(np.mean([x['z2'] for x in c])),dist=float(np.mean(ds)) if ds else None,ndist=len(ds))
    out.append(row)
    print(f"{k[0]:5} {k[1]:.1f}  1/{k[2]}  {len(c):2}  {row['S1']:.2f} {row['S2']:.2f} {row['any']:.2f}   {row['z1']:7.1f} {row['z2']:7.1f}   {row['dist']:.1f} ({len(ds)})")
json.dump(out,open('k7_kontroll_auswertung.json','w'),indent=0)
