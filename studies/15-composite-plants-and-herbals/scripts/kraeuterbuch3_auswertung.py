"""Teil 3: V1-V10 auf den neuen Seiten, allein und mit Teil 2 zusammen. Zufall = Wurzeln unter den V-Pflanzen vertauscht."""
import json,re,random
R={'V1':'R','V2':'M','V3':'B','V4':'H','V5':'B','V6':'H','V7':'N','V8':'N','V9':'T','V10':'D'}
V=list(R)
def lade(kod,key):
    F=json.load(open(key));o=[]
    for l in open(kod):
        a,b,c=l.split();L=set(b.split(','))&set(V)
        if L:o.append((a,F[int(re.match(r'\d+',a)[0])],L,set(c.split(','))))
    assert len({r[0] for r in o})==len(o);return o
alt=lade('../data/kraeuterbuch_kodierung.txt','../data/kraeuterbuch_seiten.json');neu=lade('../data/kraeuterbuch3_kodierung.txt','../data/kraeuterbuch3_seiten.json')
def hits(rows,leaf,root):return [r for r in rows if leaf in r[2] and R[root] in r[3]]
for name,rows in(('neu',neu),('alt',alt),('zusammen',alt+neu)):
    print('==',name,'kodierte Bilder',len(rows))
    if name=='neu':
        for v in V:print(v,'Blatt',sum(v in r[2] for r in rows),'Treffer',[(r[0],r[1]) for r in hits(rows,v,v)])
    M={(a,b):len(hits(rows,a,b)) for a in V for b in V};o=[M[q,q] for q in V];o1=sum(x>0 for x in o);o2=sum(o)
    rnd=random.Random(1);N=100000;g1=g2=s1=s2=0
    for _ in range(N):
        p=V[:];rnd.shuffle(p);c=[M[a,b] for a,b in zip(V,p)];x=sum(t>0 for t in c);y=sum(c);g1+=x>=o1;g2+=y>=o2;s1+=x;s2+=y
    print('Pflanzen mit Treffer',o1,'Zufall',round(s1/N,2),'p',round((g1+1)/(N+1),4),'| Bildtreffer',o2,'Zufall',round(s2/N,2),'p',round((g2+1)/(N+1),4))
