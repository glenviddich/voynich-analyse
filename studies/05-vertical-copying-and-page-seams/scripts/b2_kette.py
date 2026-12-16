"""Teil B2 (formal ausgelöst durch h3 innen Lv->Rr, Hand 3 in B1): je Hand Kette maximalen Gesamt-Nahtwerts (gierig + 2-opt, gerichtet),
30x Bootstrap über Zeilen der Nahtzonen (3 von 3 Zeilen mit Zurücklegen). Abgleich: heutige Bindung, gleiches Blatt/gleicher Bogen,
stabile Bogenpaare (tierkreis e1-e3), Layfield/Davis 2026 Reihenfolge Lage 13 und 20."""
import numpy as np,random,re
from collections import Counter
exec(open('b_naht.py').read().split('# ---------- B0 ----------')[0])
rng=np.random.default_rng(5)
def lines_ids(ls): return [np.array([tid[t] for t in ln],int) for ln in ls]
EL={u:lines_ids(d['lines'][-3:]) for u,d in units.items()}; BL={u:lines_ids(d['lines'][:3]) for u,d in units.items()}
def chain(us,Smat):
    n=len(us); best=None
    for st in range(n):                      # gierig von jedem Start
        path=[st]; left=set(range(n))-{st}
        while left:
            j=max(left,key=lambda j:Smat[path[-1],j]); path.append(j); left.remove(j)
        sc=sum(Smat[a,b] for a,b in zip(path,path[1:]))
        if best is None or sc>best[0]: best=(sc,path)
    sc,path=best; imp=True
    while imp:                                # 2-opt für gerichtete Kette (Segment umdrehen)
        imp=False
        for i in range(1,n-1):
            for k in range(i+1,n):
                np_=path[:i]+path[i:k+1][::-1]+path[k+1:]
                s2=sum(Smat[a,b] for a,b in zip(np_,np_[1:]))
                if s2>sc+1e-12: path,sc,imp=np_,s2,True
    return path,sc
def smat(us,E,B):
    M_=np.zeros((len(us),len(us)))
    for i,x in enumerate(us):
        for j,y in enumerate(us):
            if i!=j:
                s=S(E[x],B[y]); M_[i,j]=0 if np.isnan(s) else s
    return M_
fol=lambda u:u[0]
bif={}
for u,d in units.items(): bif[u]=(d['Q'],d['B'])
STAB=[({1,8},{42,47}),({3,6},{17,24}),({18,23},{44,45}),({27,30},{49,56})]
LD20=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]; LD13=[(77,82),(78,81),(75,84),(76,83),(79,80)]
U=list(units)
for h in ('1','2','3'):
    us=[u for u in U if units[u]['H']==h and len(units[u]['lines'])>=3]
    Sm=smat(us,END,BEG); path,sc=chain(us,Sm)
    links=[(us[a],us[b]) for a,b in zip(path,path[1:])]
    nxt={U[i]:U[i+1] for i in range(len(U)-1)}
    f_read=np.mean([nxt.get(x)==y for x,y in links]); f_fol=np.mean([fol(x)==fol(y) for x,y in links]); f_bif=np.mean([bif[x]==bif[y] for x,y in links])
    # Erwartung bei Zufallskette
    rnd=[]
    for _ in range(200):
        p=list(rng.permutation(len(us))); L=[(us[a],us[b]) for a,b in zip(p,p[1:])]
        rnd.append((np.mean([nxt.get(x)==y for x,y in L]),np.mean([fol(x)==fol(y) for x,y in L]),np.mean([bif[x]==bif[y] for x,y in L])))
    rnd=np.mean(rnd,0)
    # Bootstrap
    cnt=Counter()
    for b in range(30):
        Eb={u:np.concatenate([v[i] for i in rng.integers(len(v),size=len(v))]) if v else np.array([],int) for u,v in EL.items()}
        Bb={u:np.concatenate([v[i] for i in rng.integers(len(v),size=len(v))]) if v else np.array([],int) for u,v in BL.items()}
        pb,_=chain(us,smat(us,Eb,Bb)); cnt.update((us[a],us[b2]) for a,b2 in zip(pb,pb[1:]))
    stab=[(l,cnt[l]/30) for l in links]; st_mean=np.mean([s for _,s in stab])
    print(f'\n## Hand {h}: {len(us)} Seiten, Kette Gesamt-S={sc:.3f}')
    print(f'  Kettenglieder = heutige Lesefolge {100*f_read:.1f}% (Zufall {100*rnd[0]:.1f}%), gleiches Blatt {100*f_fol:.1f}% (Zufall {100*rnd[1]:.1f}%), gleicher Bogen {100*f_bif:.1f}% (Zufall {100*rnd[2]:.1f}%)')
    print(f'  Bootstrap-Stabilität der Glieder: Mittel {100*st_mean:.0f}%, Glieder >=50%: {sum(s>=0.5 for _,s in stab)} von {len(stab)}')
    print('  stabile Glieder (>=50%):',', '.join(f"f{x[0]}{x[1]}->f{y[0]}{y[1]} ({100*s:.0f}%)" for (x,y),s in stab if s>=0.5))
    # stabile Bogenpaare: Glieder zwischen den beiden Bögen
    for A_,B_ in STAB:
        k=[(x,y) for x,y in links if (fol(x) in A_ and fol(y) in B_) or (fol(x) in B_ and fol(y) in A_)]
        if any(fol(u) in A_|B_ for u in us): print(f'  Bogenpaar {sorted(A_)}<->{sorted(B_)}: Kettenglieder dazwischen {len(k)}')
    for nm,LD in (('Lage 20',LD20),('Lage 13',LD13)):
        bf={f:i for i,(a,b) in enumerate(LD) for f in (a,b)}
        k=[(x,y) for x,y in links if fol(x) in bf and fol(y) in bf and bf[fol(x)]!=bf[fol(y)]]
        if k:
            adj=np.mean([abs(bf[fol(x)]-bf[fol(y)])==1 for x,y in k]); 
            exp=2*(len(LD)-1)/(len(LD)*(len(LD)-1))
            print(f'  Layfield/Davis {nm}: {len(k)} Glieder zwischen Bögen, davon in LD-Folge benachbart {100*adj:.0f}% (Zufall {100*exp:.0f}%)')
    print('  Kette:',' '.join(f"f{us[a][0]}{us[a][1]}" for a in path))
