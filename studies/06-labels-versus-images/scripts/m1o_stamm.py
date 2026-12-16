"""Gegenprobe zu m1o: Anteil der abgetrennten Stämme von o/ot/ok-Labels, die im Text ANDERER Hände vorkommen,
gegen gleich viele Zufallswörter (ohne o/q-Anlaut) aus dem Nicht-Label-Text derselben Hand, 1000x. Ergebnis daten/m1o_stammcheck.json."""
import random
from bcommon import *
PRE=('ot','ok','o')
def strip(w):
    for p in PRE:
        if w.startswith(p) and len(w)>len(p): return w[len(p):],p
    return w,''
rng=random.Random(7); out={}
for locs,hand in ((['Lz'],'4'),(['Lf','Lc'],'1')):
    other=set(w for e in E if e['loc'].startswith(('P','C','R')) and e['meta'].get('H')!=hand for w in e['words'])
    same=[w for e in E if e['loc'].startswith(('P','C','R')) and e['meta'].get('H')==hand for w,u in zip(e['words'],e['unsure']) if not u and not w.startswith(('o','q'))]
    st=[strip(e['label'].split('.')[0])[0] for e in E if e['loc'] in locs and strip(e['label'].split('.')[0])[1]]
    sims=sorted(sum(rng.choice(same) in other for _ in st)/len(st) for _ in range(1000))
    out['+'.join(locs)]=dict(n_o_labels=len(st),stamm_in_fremdtext=round(100*sum(s in other for s in st)/len(st),1),
        zufallswort_gleiche_hand_in_fremdtext=round(100*sum(sims)/len(sims),1),band=[round(100*sims[25],1),round(100*sims[974],1)])
save('m1o_stammcheck.json',out); print(out)
