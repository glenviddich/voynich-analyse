"""Denis: Bedeutet ein Kernwort (chol, daiin ...) je nach Anzahl pro Zeile/Absatz etwas anderes (Zähl-/Mengenangabe, Funktionswort)?
Null-Modell: Wörter innerhalb derselben SEITE zufällig auf deren Zeilen verteilt (Zeilenlängen + Seitenwortschatz bleiben).
1) Häufung: Varianz/Mittel der Anzahl je Zeile und je Absatz, beobachtet vs Null (200 Mischungen) -> z
2) direkte Doppelung "w w": beobachtet vs Null
3) Nachbarn: Verteilung der linken/rechten Nachbar-Anfangsglyphe, wenn w 1x vs >=2x in der Zeile steht; JS-Divergenz vs Null (zufällige Aufteilung gleicher Größe)
4) Zeilenposition: mittlere relative Position bei 1x vs >=2x"""
import sys,re,random,math; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from parse import load
from s2 import TOK
random.seed(251)
P,E=load()
raw={}
for line in open('../../../data/external/ZL.txt',encoding='utf-8',errors='replace'):
    m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>',line)
    if m: raw[(m.group(1),int(m.group(2)))]=line
lines=[];para=[];pid=-1
for e in E:
    if not e['loc'].startswith('P'): continue
    ws=[w for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
    if not ws: continue
    if '<%>' in raw.get((e['page'],e['n']),'') or pid<0 or (lines and lines[-1][0]!=e['page']): pid+=1
    lines.append((e['page'],ws)); para.append(pid)
pages=defaultdict(list)
for i,(p,ws) in enumerate(lines): pages[p].append(i)
def shuffled():
    out=[None]*len(lines)
    for p,idx in pages.items():
        pool=[w for i in idx for w in lines[i][1]]; random.shuffle(pool); k=0
        for i in idx: n=len(lines[i][1]); out[i]=pool[k:k+n]; k+=n
    return out
L=[ws for _,ws in lines]
NULLS=[shuffled() for _ in range(200)]
def vm(cnts): m=sum(cnts)/len(cnts); return (sum((c-m)**2 for c in cnts)/len(cnts))/m if m else 0
def stats(Ls,w):
    cl=[l.count(w) for l in Ls]
    pc=Counter()
    for l,pi in zip(Ls,para): pc[pi]+=l.count(w)
    dbl=sum(1 for l in Ls for a,b in zip(l,l[1:]) if a==w==b)
    return vm(cl),vm(list(pc.values())),dbl,sum(c>=2 for c in cl)
def z(o,ns): m=sum(ns)/len(ns); s=(sum((x-m)**2 for x in ns)/len(ns))**.5 or 1e-9; return (o-m)/s,m
def nb(Ls,w):
    one=[];two=[];pos1=[];pos2=[]
    for l in Ls:
        k=l.count(w)
        for i,x in enumerate(l):
            if x!=w: continue
            ctx=[TOK.findall(l[i-1])[0] if i>0 else '^', TOK.findall(l[i+1])[0] if i<len(l)-1 else '$']
            (one if k==1 else two).append(ctx); (pos1 if k==1 else pos2).append(i/max(1,len(l)-1))
    return one,two,pos1,pos2
def js(a,b):
    ca,cb=Counter(a),Counter(b); na,nb_=len(a),len(b); keys=set(ca)|set(cb); s=0
    for k in keys:
        p=ca[k]/na; q=cb[k]/nb_; m=(p+q)/2
        if p: s+=p/2*math.log2(p/m)
        if q: s+=q/2*math.log2(q/m)
    return s
TOP=[w for w,_ in Counter(w for l in L for w in l).most_common(12)]
print(f'{"Wort":8} {"N":>5} {"Zeilen>=2":>9} {"V/M Zeile z":>12} {"V/M Absatz z":>13} {"Doppel beob/erw":>15} {"Nachbar-JS z (l/r)":>19} {"Pos 1x/>=2x":>12}')
for w in TOP:
    o=stats(L,w); ns=[stats(S,w) for S in NULLS]
    zl,_=z(o[0],[n[0] for n in ns]); zp,_=z(o[1],[n[1] for n in ns]); _,de=z(o[2],[n[2] for n in ns])
    one,two,p1,p2=nb(L,w); zz=[]
    for side in (0,1):
        a=[c[side] for c in one]; b=[c[side] for c in two]
        if len(b)<15: zz.append(float('nan')); continue
        obs=js(a,b); allc=a+b; nullv=[]
        for _ in range(200):
            random.shuffle(allc); nullv.append(js(allc[:len(a)],allc[len(a):]))
        zz.append(z(obs,nullv)[0])
    N=sum(l.count(w) for l in L)
    print(f'{w:8} {N:5} {o[3]:9} {zl:12.1f} {zp:13.1f} {o[2]:7}/{de:<7.1f} {zz[0]:9.1f}/{zz[1]:<9.1f} {sum(p1)/len(p1):.2f}/{(sum(p2)/len(p2) if p2 else float("nan")):.2f}')
