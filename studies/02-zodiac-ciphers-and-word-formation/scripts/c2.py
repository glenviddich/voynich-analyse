"""Größengleiche Abdeckung + Substitutions-Hill-Climb mit Kontrollen (künstlich verschlüsselte Einheit muss sich zurückholen lassen)."""
import sys,random; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(13)
P,E=load()
def units(key):
    u=defaultdict(list)
    for e in E:
        if e['loc'].startswith('P') or e['loc']=='Cc':
            k=P[e['page']].get(key)
            if k: u[k]+=e['words']
    return u
N=800
def cov(dic,y): s=set(dic); return sum(w in s for w in y)/len(y)
def samp(w,n): i=random.randrange(0,len(w)-n+1); return w[i:i+n]  # zusammenhängender Block (Text-Realismus)
def apply(m,ws): return [''.join(m.get(c,c) for c in w) for w in ws]
def climb(dic,y,iters=3000):
    alpha=sorted({c for w in y for c in w}); m={c:c for c in alpha}; s=set(dic)
    best=cov(s,apply(m,y))
    for _ in range(iters):
        a,b=random.sample(alpha,2); m[a],m[b]=m[b],m[a]
        v=cov(s,apply(m,y))
        if v>=best: best=v
        else: m[a],m[b]=m[b],m[a]
    return best,sum(m[c]!=c for c in alpha)
def run(U,label,minsize=1600,n=800):
    global N; N=n
    ks=[k for k in sorted(U) if len(U[k])>=minsize]
    print(f'\n== {label}: Einheiten {ks}')
    within=[];between=[];gain=[];ctrl=[]
    for a in ks:
        for b in ks:
            for _ in range(2):
                if a==b:
                    w=U[a];h=len(w)//2; x=samp(w[:h],N); y=samp(w[h:],N)
                else: x=samp(U[a],N); y=samp(U[b],N)
                c0=cov(x,y)
                (within if a==b else between).append(c0)
                if a!=b and _==0:
                    cb,nch=climb(x,y); gain.append(cb-c0)
    # Kontrolle: Einheit gegen künstlich zeichenvertauschte Kopie einer anderen Hälfte
    for a in ks[:4]:
        w=U[a];h=len(w)//2; x=samp(w[:h],N); y=samp(w[h:],N)
        alpha=sorted({c for t in y for c in t}); perm=alpha[:]; random.shuffle(perm); key=dict(zip(alpha,perm))
        yc=apply(key,y); c0=cov(x,yc); cb,_=climb(x,yc,6000); ctrl.append((round(c0,2),round(cb,2)))
    m=lambda v:sum(v)/len(v)
    print(f'Abdeckung gleiche Einheit (Hälften): {m(within):.3f}   verschiedene Einheiten: {m(between):.3f}')
    print(f'Gewinn durch beste Zeichenvertauschung zwischen echten Einheiten: Mittel {m(gain):+.3f}, max {max(gain):+.3f}')
    print('Kontrolle künstlich verschlüsselt (vorher→nach Hill-Climb):',ctrl)
#run(units('H'),'Schreiber',1600)
run(units('Q'),'Lagen',1300,500)
