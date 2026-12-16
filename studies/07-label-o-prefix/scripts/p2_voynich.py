"""P2 auf Voynich: Hand 1 (Pharma-Hand, bestätigend, falls Mindestmenge 40 Stämme / 1.500 Vorkommen erreicht), Hand 4 (Tierkreis-Hand).
Stämme mit >= 5 o-Formen (o/ot/ok) und >= 5 anderen (nackt oder q-Präfix) in derselben Hand. Schwelle je Faktor 0,00125."""
import numpy as np
from p2_lines import *; from p2core import *
rng=np.random.default_rng(SEED+2)
res={}
for h in ('1','4'):
    T=table(lines(h),vdecomp); Te,nS=eligible(T)
    genug=nS>=40 and len(Te)>=1500
    r=analyse(Te,rng); r['mindestmenge_erreicht']=genug; r['sieger']=verdict(r); r['sieger_df_korr']=verdict(r,key='anteil_df_korr')
    r['staemme']=dict(Counter(t['stamm'] for t in Te).most_common())
    res['hand'+h]=r; print(h,{k:v for k,v in r.items() if k!='staemme'},flush=True)
save('p2_voynich.json',res)
