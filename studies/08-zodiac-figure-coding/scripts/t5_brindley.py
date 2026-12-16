"""Erkundung (Plan §5): Nachprüfung Brindley 2026 'Ringtexte innen -ey, außen -al'.
ZL-Ringtexte (@Cc/+Cc) der Seiten f70v2–f73v; Ringreihenfolge = Reihenfolge der @Cc-Zeilen (erste = außen, letzte = innen).
Anteil Wörter auf -ey bzw. -al je Ring; Vergleich äußerster gegen innersten Ring je Seite, Vorzeichenzählung + gepoolte Anteile."""
import re,json,os,collections
ZL=os.environ.get('BL_ZL','../../../data/external/ZL.txt')
PAGES=['f70v2','f70v1','f71r','f71v','f72r1','f72r2','f72r3','f72v3','f72v2','f72v1','f73r','f73v']
rings=collections.defaultdict(list)
for line in open(ZL,encoding='utf8',errors='replace'):
    m=re.match(r'<(f7[0-3][rv]\d?)\.(\d+),([@+])Cc>\s*(.*)',line)
    if not m or m.group(1) not in PAGES: continue
    p,_,mk,t=m.groups()
    if mk=='@': rings[p].append([])
    t=re.sub(r'<[^>]*>','',t); t=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',t); t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'@\d+;','',t)
    rings[p][-1]+= [w for w in re.split(r'[.,]',t) if w and '?' not in w]
res={};cmp=[]
for p in PAGES:
    rr=[dict(n=len(w),ey=round(sum(x.endswith('ey') for x in w)/len(w),3),al=round(sum(x.endswith('al') for x in w)/len(w),3)) for w in rings[p] if w]
    res[p]=rr
    if len(rr)>=2: cmp.append((p,rr[-1]['ey']-rr[0]['ey'],rr[0]['al']-rr[-1]['al']))
pool=lambda idx:{k:round(sum(sum(x.endswith(k) for x in rings[p][idx]) for p in PAGES)/sum(len(rings[p][idx]) for p in PAGES),3) for k in ('ey','al')}
out=dict(je_seite=res,vergleich_innen_minus_aussen=cmp,
  seiten_ey_innen_hoeher=sum(c[1]>0 for c in cmp),seiten_al_aussen_hoeher=sum(c[2]>0 for c in cmp),seiten=len(cmp),
  gepoolt_aussen=pool(0),gepoolt_innen=pool(-1))
json.dump(out,open('../../08-zodiac-figure-coding/data/t5_brindley.json','w'),indent=1)
print({k:v for k,v in out.items() if k!='je_seite'})
