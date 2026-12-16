"""Test Rezept-Hypothese: Bildteile vs. Absatz-/Wort-/Zeilenzahl je Kräuterseite.
Aufruf: python3 p1_text_vs_bild.py <ZL3b-n.txt> <bildkodierung.csv>"""
import sys,re,csv,random
import numpy as np
from scipy.stats import spearmanr,mannwhitneyu
zl,bk=sys.argv[1],sys.argv[2]
meta={};lines={};paras={};words={}
for l in open(zl,encoding='utf-8',errors='replace'):
    m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',l)
    if m: meta[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2)));continue
    m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(.*)$',l.rstrip())
    if not m: continue
    pg,n,_,loc,txt=m.groups()
    if not loc.startswith('P'): continue          # nur Fließtext (Paragraph-Loci)
    lines[pg]=lines.get(pg,0)+1
    if '<%>' in txt or '@P' in loc: paras[pg]=paras.get(pg,0)+1
    t=re.sub(r'<[^>]*>','.',txt); ws=[w for w in re.split(r'[.,]+',t) if w.strip()]
    words[pg]=words.get(pg,0)+len(ws)
rows=[r for r in csv.DictReader(open(bk))]
D=[]
for r in rows:
    p=r['seite']
    if p not in words: continue
    bt,fl,wu=int(r['blatt_t']),int(r['bluete_t']),int(r['wurzel'])
    D.append(dict(p=p,L=meta[p].get('L'),unsicher='UNSICHER' in r['notiz'],n=int(r['n_pfl']),
        teile=bt+fl+(wu>0),komp=(bt>=2)+(fl>=2)+(wu==2),komp_ow=(bt>=2)+(fl>=2),
        par=paras.get(p,0),w=words[p],z=lines[p]))
def perm_within(x,y,g,nperm=20000,seed=1):
    """einseitige Permutation der Spearman-rho, Permutation innerhalb Gruppe g"""
    rng=np.random.default_rng(seed); x=np.array(x,float); y=np.array(y,float); g=np.array(g)
    obs=spearmanr(x,y)[0]; cnt=0; idx=[np.where(g==k)[0] for k in set(g)]
    for _ in range(nperm):
        yp=y.copy()
        for ii in idx: yp[ii]=y[rng.permutation(ii)]
        if spearmanr(x,yp)[0]>=obs: cnt+=1
    return obs,(cnt+1)/(nperm+1)
def partial(x,y,z):
    from scipy.stats import rankdata
    rx,ry,rz=[rankdata(v) for v in (x,y,z)]
    ex=rx-np.polyval(np.polyfit(rz,rx,1),rz); ey=ry-np.polyval(np.polyfit(rz,ry,1),rz)
    return np.corrcoef(ex,ey)[0,1]
for name,sel in [('alle',lambda d:True),('ohne unsicher',lambda d:not d['unsicher']),('nur 1 Pflanze, sicher',lambda d:d['n']==1 and not d['unsicher'])]:
    S=[d for d in D if sel(d)]; g=[d['L'] or '?' for d in S]
    print(f'\n== {name}: n={len(S)} Seiten')
    for k in ('teile','komp','komp_ow'):
        x=[d[k] for d in S]
        print(f'  Verteilung {k}:',{v:x.count(v) for v in sorted(set(x))})
    for k,y in [('par','Absätze'),('w','Wörter'),('z','Zeilen')]:
        r,p=perm_within([d['teile'] for d in S],[d[k] for d in S],g)
        print(f'  H1 teile~{y}: rho={r:+.3f} p(einseitig, Perm. in A/B)={p:.4f}')
    a=[d['w'] for d in S if d['komp']>=1]; b=[d['w'] for d in S if d['komp']==0]
    u=mannwhitneyu(a,b,alternative='greater')
    print(f'  H2 Wörter komp>=1 (n={len(a)}, Median {np.median(a):.0f}) vs komp=0 (n={len(b)}, Median {np.median(b):.0f}): p={u.pvalue:.4f}')
    print(f'  partiell teile~Absätze | Zeilen: {partial([d["teile"] for d in S],[d["par"] for d in S],[d["z"] for d in S]):+.3f}')
    print(f'  Absätze je Seite: Median {np.median([d["par"] for d in S]):.0f}, teile Median {np.median([d["teile"] for d in S]):.0f}; Gleichstand par==teile: {sum(d["par"]==d["teile"] for d in S)}/{len(S)}')
