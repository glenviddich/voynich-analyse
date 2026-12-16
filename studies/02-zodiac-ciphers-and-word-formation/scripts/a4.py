"""Cluster-Treiber: Präfix/Endung je Seite, Permutationstest Recto- vs Verso-Gruppe."""
import sys,json,random,math; sys.path.insert(0,'.')
from collections import Counter
from parse import load
random.seed(3)
L=json.load(open('labels.json'))
P,E=load()
order=['f70v2','f70v1','f71r','f71v','f72r1','f72r2','f72r3','f72v3','f72v2','f72v1','f73r','f73v']
def w1(l): return l['label'].split('.')[0] if l['label'] else ''
def feats(w):
    f=[]
    for p in ('ot','ok','op','of','o','y','ch'):
        if w.startswith(p): f.append('P:'+p);break
    else: f.append('P:x')
    for s in ('aiin','dy','ly','ry','am','al','ar','y'):
        if w.endswith(s): f.append('S:'+s);break
    else: f.append('S:x')
    f.append('e:'+str(min(w.count('e'),3)))
    return f
rows={p:Counter(f for l in L if l['page']==p for f in feats(w1(l))) for p in order}
keys=sorted({k for c in rows.values() for k in c})
n={p:sum(1 for l in L if l['page']==p) for p in order}
print('Merkmal %  '+' '.join(f'{p[1:]:>5}' for p in order))
for k in keys: print(f'{k:10} '+' '.join(f'{100*rows[p][k]/n[p]:5.0f}' for p in order))
# Gruppentest: A=f70v2..f72r3 (Recto+davor), B=f72v3..f73v
A=order[:7];B=order[7:]
labs=[(l['page'],w1(l)) for l in L if w1(l)]
def stat(assign):
    ca=Counter();cb=Counter()
    for (p,w),g in zip(labs,assign):
        (ca if g else cb).update(feats(w))
    na=sum(ca.values());nb=sum(cb.values())
    return sum(abs(ca[k]/na-cb[k]/nb) for k in keys)
obs=stat([p in A for p,_ in labs])
# Null: ganze Seiten zufällig in 7/5 Gruppen
null=[]
for _ in range(3000):
    s=random.sample(order,7)
    null.append(stat([p in s for p,_ in labs]))
print('Gruppenunterschied A|B: %.3f, p(Seitenpermutation)=%.4f'%(obs,sum(x>=obs for x in null)/len(null)))
# Ringtext gleiche Merkmale
for p in order:
    cw=[w for e in E if e['page']==p and e['loc'].startswith('C') for w in e['words']]
    e_=sum(w.count('e') for w in cw)/len(cw); o=sum(w.startswith('o') for w in cw)/len(cw)
    print(p,'Ringtext: e/Wort %.2f  o-Anlaut %.0f%%  ch/sh-Anlaut %.0f%%'%(e_,100*o,100*sum(w[:2] in('ch','sh') for w in cw)/len(cw)))
