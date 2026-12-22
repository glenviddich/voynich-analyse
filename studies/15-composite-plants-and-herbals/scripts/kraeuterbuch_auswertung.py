import json,re,itertools,random,collections
F=json.load(open('../data/kraeuterbuch_seiten.json'));m=json.load(open('../data/kraeuterbuch_kapitel.json'));ctrl=json.load(open('../data/ctrl_order.json'))[:10]
norm=lambda t:re.sub(r'[^\w.]','',t[5:].replace(' ','_'))
CH={norm(t):v['ch'] for t,v in m.items()}
R={'V1':'R','V2':'M','V3':'B','V4':'H','V5':'B','V6':'H','V7':'N','V8':'N','V9':'T','V10':'D','K1':'F','K2':'F','K3':'FS','K4':'0','K5':'F','K6':'F','K7':'T','K8':'S','K9':'R','K10':'F'}
rows=[]
for l in open('../data/kraeuterbuch_kodierung.txt'):
    a,b,c=l.split();n=int(re.match(r'\d+',a)[0]);rows.append((a,n,set(b.split(',')),set(c.split(','))))
assert len({r[0] for r in rows})==len(rows)
ok=lambda q,r:any(x in r[3] for x in R[q])
def hits(leaf,root):return [r for r in rows if leaf in r[2] and ok(root,r)]
print('kodierte Bilder',len(rows))
K=0;pag=collections.defaultdict(list)
for i,c in enumerate(ctrl,1):
    q=f'K{i}';right=[n for n,f in enumerate(F) if c in CH.get(f,[])]
    L=[r[0] for r in rows if q in r[2]];H=[r[0] for r in hits(q,q)]
    lh=[r[0] for r in rows if r[1] in right and q in r[2]];h=[r[0] for r in hits(q,q) if r[1] in right]
    K+=bool(h);print(q,c,'richtige Seiten',right,'Blatt trifft',lh,'Treffer',h,'| Treffer gesamt',len(H),'Blatt gesamt',len(L))
print('K =',K,'/10')
V=[f'V{i}' for i in range(1,11)]
for v in V:
    H=hits(v,v);print(v,'Blatt',sum(v in r[2] for r in rows),'Treffer',[(r[0],F[r[1]],CH.get(F[r[1]])) for r in H])
def T(Q,p):
    c=[len(hits(a,b)) for a,b in zip(Q,p)];return sum(x>0 for x in c),sum(c)
for name,Q in(('V',V),('K',[f'K{i}' for i in range(1,11)])):
    M={(a,b):len(hits(a,b)) for a in Q for b in Q};o=[M[q,q] for q in Q];o1=sum(x>0 for x in o);o2=sum(o)
    rnd=random.Random(1);N=100000;g1=g2=0;s1=s2=0
    for _ in range(N):
        p=Q[:];rnd.shuffle(p);c=[M[a,b] for a,b in zip(Q,p)];x=sum(t>0 for t in c);y=sum(c);g1+=x>=o1;g2+=y>=o2;s1+=x;s2+=y
    print(name,'Pflanzen mit Treffer',o1,'Zufall',s1/N,'p',(g1+1)/(N+1),'| Bildtreffer',o2,'Zufall',s2/N,'p',(g2+1)/(N+1))
# nachträglich (explorativ): dasselbe Kapitel trifft in beiden Büchern
def beide(a,b):
    d={'BL':set(),'Ca':set()}
    for r in hits(a,b):
        f=F[r[1]]
        if f[:2] in d:d[f[:2]]|=set(CH.get(f,[]))
    return d['BL']&d['Ca']
for name,Q in(('V',V),('K',[f'K{i}' for i in range(1,11)])):
    M={(a,b):len(beide(a,b)) for a in Q for b in Q};o=sum(M[q,q]>0 for q in Q);rnd=random.Random(2);g=s=0;N=50000
    for _ in range(N):
        p=Q[:];rnd.shuffle(p);x=sum(M[a,b]>0 for a,b in zip(Q,p));g+=x>=o;s+=x
    print('EXPLORATIV beide Bücher',name,{q:sorted(beide(q,q)) for q in Q if M[q,q]},'Zufall',s/N,'p',(g+1)/(N+1))
Q=[f'K{i}' for i in range(1,11)];RI={q:[n for n,f in enumerate(F) if ctrl[i] in CH.get(f,[])] for i,q in enumerate(Q)}
MM={(a,b):any(r[1] in RI[a] for r in hits(a,b)) for a in Q for b in Q};rnd=random.Random(3);xs=[]
for _ in range(50000):
    p=Q[:];rnd.shuffle(p);xs.append(sum(MM[a,b] for a,b in zip(Q,p)))
print('K mit vertauschten Wurzeln: Mittel',sum(xs)/len(xs),'p(>=7)',(sum(x>=7 for x in xs)+1)/50001)
random.seed(4);xs=[sum(any(r[1] in RI[a] for r in hits(b,b)) for a,b in zip(Q,random.sample(Q,10))) for _ in range(20000)]
print('K mit vertauschter ganzer Pflanze: Mittel',sum(xs)/len(xs),'max',max(xs),'Anteil>=7',sum(x>=7 for x in xs)/20000)
