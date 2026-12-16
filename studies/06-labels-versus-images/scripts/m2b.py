"""M2b (Erkundung): Bio-Labels (Ln, Lt) gegen Fließtext derselben Seite. Kennzahl: Zahl der Label-Wörter, die im Text der eigenen Seite stehen (Stufe a).
Null: Seiten innerhalb Q13 permutieren (Label-Satz einer Seite gegen Text einer zufälligen anderen Q13-Seite), 10000x."""
import numpy as np
from bcommon import *
rng=np.random.default_rng(SEED)
q13=sorted(p for p,m in P.items() if m.get('Q')=='M')
txt={p:set(w for e in E if e['page']==p and e['loc'].startswith('P') for w,u in zip(e['words'],e['unsure']) if not u) for p in q13}
res={}
for loc in ('Ln','Lt'):
    lab={p:[w for e in E if e['page']==p and e['loc']==loc for w,u in zip(e['words'],e['unsure']) if not u] for p in q13}
    lp=[p for p in q13 if lab[p]]
    obs=sum(sum(w in txt[p] for w in lab[p]) for p in lp)
    null=[]
    for _ in range(10000):
        perm=dict(zip(q13,rng.permutation(q13)))
        null.append(sum(sum(w in txt[perm[p]] for w in lab[p]) for p in lp))
    null=np.array(null); res[loc]=dict(n=sum(len(lab[p]) for p in lp),seiten=len(lp),eigen=int(obs),erwartet=round(float(null.mean()),2),p=round(float((1+np.sum(null>=obs))/10001),4))
save('m2b.json',res); print(res)
