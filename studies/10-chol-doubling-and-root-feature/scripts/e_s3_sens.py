"""Erkundung zu S3 (ändert das Urteil nicht): gleicher Test mit Kodierung A allein, B allein, alter Claude-Kodierung (feats.txt, Okt.) und Kimi (feats_kimi.txt) aus glenviddich/voynich-analyse, je innerhalb Lage, 5000 Perm."""
import os,json,csv; os.environ.setdefault('NPERM','10')
import numpy as np, s2s3 as m, cc
REPO=os.environ.get('CC_REPO','../../..')
A={r['seite']:int(int(r['wurzel'])==2) for r in csv.DictReader(open('../../09-herbal-plant-identification/data/bildkodierung.csv'))}
B={r['seite']:int(int(r['wurzel'])==2) for r in csv.DictReader(open('../../10-chol-doubling-and-root-feature/data/bildkodierung_B.csv'))}
def ft(f): return {l.split()[0]:int(l.split()[1]) for l in open(os.path.join(REPO,f)) if l.strip() and not l.startswith('#')}
sets={'A allein':A,'B allein':B,'Claude Okt (feats.txt, Wurzel betont)':ft('feats.txt'),'Kimi (feats_kimi.txt)':ft('feats_kimi.txt')}
info={}
for d in m.L:
    if d['I']=='H' and d['L']=='A':
        g=info.setdefault(d['page'],dict(Q=d['Q'],n=0,fam=0,H=d['H']))
        for w,ok,_ in d['toks']: g['n']+=1; g['fam']+=(ok and w in cc.FAM)
rng=np.random.default_rng(cc.SEED+3); out={}
for k,F in sets.items():
    ps=[p for p in sorted(info) if p in F]; x=np.array([F[p] for p in ps]); sh=np.array([info[p]['fam']/info[p]['n'] for p in ps])
    Q=np.array([info[p]['Q'] for p in ps]); gs=[np.where(Q==q)[0] for q in set(Q)]
    d=lambda xx: sh[xx==1].mean()-sh[xx==0].mean(); o=d(x); c=0
    for _ in range(5000):
        xp=x.copy()
        for g in gs: xp[g]=x[rng.permutation(g)]
        c+= d(xp)<=o
    out[k]=dict(n=len(ps),wurzel=int(x.sum()),je100_wurzel=round(100*sh[x==1].mean(),2),je100_rest=round(100*sh[x==0].mean(),2),p=round((c+1)/5001,4))
    print(k,out[k])
json.dump(out,open('../../10-chol-doubling-and-root-feature/data/e_s3_sens.json','w'),indent=1,ensure_ascii=False)
