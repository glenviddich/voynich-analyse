"""Struktur-Tests: Ringe, Tagesnummer-Hypothese, Nachbar-Ähnlichkeit, Seiten-Ähnlichkeit, Label in Ringtext."""
import sys,random,math,itertools; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(7)
P,E=load()
Z=[p for p,m in P.items() if m.get('I')=='Z']
SIGN={'f70v2':'Fische','f70v1':'Widder','f71r':'Widder','f71v':'Stier','f72r1':'Stier','f72r2':'Zwillinge','f72r3':'Krebs','f72v3':'Löwe','f72v2':'Jungfrau','f72v1':'Waage','f73r':'Skorpion','f73v':'Schütze'}
def clk(c):
    if not c: return 0
    h,m=c.split(':');return (int(h)%12)*60+int(m)
# Ringe = Blöcke ab '@'
rings=[];cur=None
for line in open('../../../data/external/ZL.txt',encoding='utf-8',errors='replace'):
    pass
labs=[]
for e in E:
    if e['page'] in Z and e['loc'].startswith('L'): labs.append(e)
# Ring-ID aus Rohdatei: '@' startet neuen Block
import re
ring=0;ringof={}
for line in open('../../../data/external/ZL.txt',encoding='utf-8',errors='replace'):
    m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&])(\w+)>',line)
    if m and m.group(1) in Z and m.group(4).startswith('L'):
        if m.group(3)=='@': ring+=1
        ringof[(m.group(1),int(m.group(2)))]=ring
for e in labs: e['ring']=ringof[(e['page'],e['n'])]
print('Ringgrößen je Seite:')
for p in Z:
    rs=Counter(e['ring'] for e in labs if e['page']==p)
    print(' ',p,SIGN[p],[rs[r] for r in sorted(rs)])
def w1(e): return e['words'][0] if e['words'] else ''
def prefcls(w):
    for p in ('ot','ok','o','y','ch'):
        if w.startswith(p): return p
    return 'x'
# 1) Wiederholungen innerhalb vs zwischen Zeichen (Tagesnummer: keine Wiederholung innerhalb)
def stem(w): return w[2:] if w[:2] in('ot','ok','op','of') else (w[1:] if w[:1] in 'oy' else w)
def within_frac(key):
    items=[(SIGN[e['page']],key(w1(e))) for e in labs if w1(e)]
    by=defaultdict(list)
    for s,k in items: by[k].append(s)
    w=b=0
    for k,ss in by.items():
        for a,c in itertools.combinations(ss,2):
            if a==c: w+=1
            else: b+=1
    return w,b
signs=[SIGN[e['page']] for e in labs if w1(e)]
cs=Counter(signs);N=len(signs)
exp=sum(v*(v-1)/2 for v in cs.values())/(N*(N-1)/2)
for name,key in [('ganzes Wort',lambda w:w),('Stamm ohne o-/y-Präfix',stem),('letzte 2 Zeichen',lambda w:w[-2:]),('letzte 3',lambda w:w[-3:])]:
    w,b=within_frac(key)
    # Binomialtest grob
    n=w+b; mu=n*exp; sd=math.sqrt(n*exp*(1-exp))
    print(f'{name}: Paare gleich innerhalb Zeichen {w}/{n} = {w/n:.3f}, erwartet {exp:.3f}, z={(w-mu)/sd:.2f}')
# 2) Nachbar-Ähnlichkeit im Ring vs zufällige Paare gleicher Seite
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        prev,d[0]=d[0],i
        for j,cb in enumerate(b,1):
            prev,d[j]=d[j],min(d[j]+1,d[j-1]+1,prev+(ca!=cb))
    return d[-1]
def nd(a,b): return lev(a,b)/max(len(a),len(b))
adj=[];rnd=[]
ringseq=defaultdict(list)
for e in labs:
    if w1(e): ringseq[e['ring']].append((clk(e['clock']),w1(e),e['page']))
for r,seq in ringseq.items():
    seq.sort()
    ws=[w for _,w,_ in seq]
    for i in range(len(ws)): 
        if len(ws)>2: adj.append(nd(ws[i],ws[(i+1)%len(ws)]))
obs=sum(adj)/len(adj)
# Null: Labels innerhalb jedes Rings permutieren
null=[]
for _ in range(2000):
    v=[]
    for r,seq in ringseq.items():
        ws=[w for _,w,_ in seq]; random.shuffle(ws)
        if len(ws)>2: v+= [nd(ws[i],ws[(i+1)%len(ws)]) for i in range(len(ws))]
    null.append(sum(v)/len(v))
p=sum(x<=obs for x in null)/len(null)
print(f'Nachbarn im Ring: mittl. norm. Editdistanz {obs:.3f} vs Permutation {sum(null)/len(null):.3f}, p={p:.4f}')
# 3) Präfixklasse nach Ring (innen/außen) – Chi² über alle Seiten gepoolt
tab=defaultdict(Counter)
for p in Z:
    rs=sorted({e['ring'] for e in labs if e['page']==p})
    for e in labs:
        if e['page']==p and w1(e):
            pos='erster Block' if e['ring']==rs[0] else ('letzter Block' if e['ring']==rs[-1] else 'mitte')
            tab[pos][prefcls(w1(e))]+=1
print('Präfix je Ringblock:',{k:dict(v) for k,v in tab.items()})
# 4) Seiten-Ähnlichkeit (Bigramm-Kosinus) Labels
def bigr(ws):
    c=Counter()
    for w in ws:
        w='<'+w+'>'
        for i in range(len(w)-1): c[w[i:i+2]]+=1
    return c
def cos(a,b):
    s=sum(a[k]*b[k] for k in a); return s/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
LV={p:bigr([w1(e) for e in labs if e['page']==p and w1(e)]) for p in Z}
CV={p:bigr([w for e in E if e['page']==p and e['loc'].startswith('C') for w in e['words']]) for p in Z}
print('Label-Ähnlichkeit (Kosinus) Matrix:')
print('       '+' '.join(f'{p[1:]:>6}' for p in Z))
for a in Z: print(f'{a:>6} '+' '.join(f'{cos(LV[a],LV[b]):6.2f}' for b in Z))
# Abstand in Manuskript-Reihenfolge vs Ähnlichkeit
pairs=[(abs(i-j),cos(LV[a],LV[b]),cos(CV[a],CV[b])) for (i,a),(j,b) in itertools.combinations(enumerate(Z),2)]
def corr(x,y):
    mx,my=sum(x)/len(x),sum(y)/len(y)
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
print('Korr. Seitenabstand~Labelähnl.: %.2f, ~Ringtextähnl.: %.2f'%(corr([p[0] for p in pairs],[p[1] for p in pairs]),corr([p[0] for p in pairs],[p[2] for p in pairs])))
# 5) Labels im Ringtext derselben Seite vs anderer Seiten
ringwords={p:set(w for e in E if e['page']==p and e['loc'].startswith('C') for w in e['words']) for p in Z}
same=other=0;so=0
for e in labs:
    w=w1(e)
    if not w: continue
    same+= w in ringwords[e['page']]
    other+= sum(w in ringwords[q] for q in Z if q!=e['page'])/(len(Z)-1)
print(f'Label taucht im Ringtext auf: gleiche Seite {same}, im Mittel andere Seite {other:.1f} (von {len(signs)})')
import json; json.dump([dict(page=e['page'],sign=SIGN[e['page']],ring=e['ring'],clock=e['clock'],label='.'.join(e['words'])) for e in labs],open('labels.json','w'),ensure_ascii=False,indent=0)
