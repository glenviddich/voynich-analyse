"""Teil A, Schritt 2: Quellenkarte Voynich (ZL 3b, Fließtext P0/P1/Pb, Zeilen mit Zeichnungslücke ausgenommen).
A1 Spaltentreue V (Δz=1, im Absatz) gegen N-pos | A2 je Koordinate | A3 Abklingen | A4 Bilanz | A5 je Hand/Currier/Bildtyp
A6 Absatzgrenze und Zeilen mit Lücke | Karte Δz x Δx (K-phys) | N-seite. Ausgabe a2.out, Rohdaten a2.pkl"""
import pickle,numpy as np
import qdata,qcore
from a1_kontrollen import bilanz
from qcore import E_of,binmask,V_boot,NEAR,FAR,NB,OFF
V,O=qdata.voynich()
C=qcore.Corpus(V); R,H=C.real(); N,NH=C.null_pos(200,seed=11); NS,okm=C.null_seite(200,seed=12)
pickle.dump(dict(R=R,H=H,N=N,NH=NH,NS=NS),open('a2.pkl','wb'))
P=np.arange(C.P); f=lambda x:f'{x:.3f}'
print('Zeilen',len(C.lines),'Seiten',C.P,'Zielpaare Δz1-8',int((C.dz>0).sum()))
print('\n## Karte E(Δz,Δx) K-phys gegen N-pos (beide Paarklassen; Δz=0 nur links). Spalten = Mitte der 3er-Klasse')
cols=list(range(-30,31,3)); print('Δz\\Δx '+' '.join(f'{c:>5}' for c in cols))
for dz in range(0,9):
    row=[]
    for c in cols:
        m=np.zeros(NB,bool); m[OFF+c-1:OFF+c+2]=True
        if dz==0 and c>=0: row.append('    .'); continue
        if dz==0: m[OFF:]=False
        e=E_of(R['xphys'],N['xphys'],P,[dz],[0,1],m)[0]; row.append(f'{e:5.2f}')
    print(f'{dz:5} '+' '.join(row))
print('\n## Rohraten Δz=1 (ähnlich ≤1) real vs N-pos, nah/fern, K-phys')
for nm,m in (('nah |Δx|<=3',binmask('xphys',0,3)),('fern 13-30',binmask('xphys',13,30))):
    for sel,lab in (((1,2),'≤1'),((1,),'identisch'),((2,),'genau 1')):
        e,rr,rn,n=E_of(R['xphys'],N['xphys'],P,[1],[0],m,sel); print(f'  {nm:12} {lab:9} R={100*rr:.2f}% R0={100*rn:.2f}% E={e:.3f} Paare={int(n)}')
print('\n## A1/A2 Spaltentreue V (Δz=1, im Absatz) gegen N-pos, Bootstrap 1000x über Seiten')
A1={}
for c in qcore.COORDS:
    for sel,lab in (((1,2),'≤1'),((1,),'ident'),((2,),'genau1')):
        r=V_boot(R[c],N[c],c,sel=sel); A1[(c,lab)]=r
        print(f'  {c:7} {lab:6} V={f(r["V"])} [{f(r["lo"])},{f(r["hi"])}]  E_nah={f(r["En"])} E_fern={f(r["Ef"])}')
print('  (Nah/Fern: K-phys,K-rechts |Δx|<=3 vs 13-30 Glyphen; K-idx Δidx=0 vs 3-6 Wörter)')
print('\n## N-seite (Quelle = Zeile derselben Seite mit Abstand >8), K-phys, Δz=1 im Absatz')
Rs={k:v.copy() for k,v in R.items()}
# reale Zählung auf Paare mit N-seite-Kandidat einschränken
C2=qcore.Corpus(V); 
o=C2.empty(); C2._acc(C2.tg[okm],C2.sr[okm],C2.dz[okm],C2.cl[okm],o,coords=('xphys',))
r=V_boot(o['xphys'],NS['xphys'],'xphys'); print(f'  V gegen N-seite = {f(r["V"])} [{f(r["lo"])},{f(r["hi"])}] E_nah={f(r["En"])} E_fern={f(r["Ef"])}')
rp=V_boot(o['xphys'],N['xphys'],'xphys'); 
en,_,rn_s,_=E_of(o['xphys'],NS['xphys'],P,[1],[0],binmask('xphys',0,30)); ep,_,rn_p,_=E_of(o['xphys'],N['xphys'],P,[1],[0],binmask('xphys',0,30))
print(f'  Gesamtüberschuss Δz=1 |Δx|<=30: gegen N-seite {en:.3f}, gegen N-pos {ep:.3f}  (R0 seite {100*rn_s:.2f}%, pos {100*rn_p:.2f}%)')
print('\n## A3 Abklingen (K-phys, beide Klassen): E nah (|Δx|<=3) und fern (13-30) je Δz; waagerecht E je Wortabstand d')
for dz in range(1,9):
    en=E_of(R['xphys'],N['xphys'],P,[dz],[0,1],binmask('xphys',0,3))[0]; ef=E_of(R['xphys'],N['xphys'],P,[dz],[0,1],binmask('xphys',13,30))[0]
    print(f'  Δz={dz}: E_nah={en:.3f} E_fern={ef:.3f} V={en/ef:.3f}')
for d in range(1,11):
    a=H[:,d].sum(0); b=NH[:,d].sum(0); print(f'  d={d:2}: R={100*(a[1]+a[2])/a[0]:.2f}% R0={100*(b[1]+b[2])/b[0]:.2f}% E={((a[1]+a[2])/a[0])/((b[1]+b[2])/b[0]):.3f}  (ident E={(a[1]/a[0])/(b[1]/b[0]):.2f})')
print('\n## A4 Bilanz Überschuss-Treffer (K-phys)'); b=bilanz(R,N,H,NH); print('  ',{k:round(v,1) for k,v in b.items()})
print('\n## A5 Untergruppen: V K-phys / K-idx (Δz=1, im Absatz), Bootstrap über Seiten der Gruppe')
pg=C.pages; meta={l['page']:l for l in C.lines}
groups=[('Hand '+h,lambda m,h=h:m['H']==h) for h in '12345']+[('Currier '+c,lambda m,c=c:m['L']==c) for c in 'AB']+[('Bild '+i,lambda m,i=i:m['I']==i) for i in 'HBSPTCAZ']
A5={}
for nm,fn in groups:
    sel=[i for i,p in enumerate(pg) if fn(meta[p])]
    if len(sel)<5: continue
    r1=V_boot(R['xphys'],N['xphys'],'xphys',pages=sel); r2=V_boot(R['xidx'],N['xidx'],'xidx',pages=sel); A5[nm]=(len(sel),r1,r2)
    print(f'  {nm:10} Seiten={len(sel):3} phys V={f(r1["V"])} [{f(r1["lo"])},{f(r1["hi"])}]  idx V={f(r2["V"])} [{f(r2["lo"])},{f(r2["hi"])}]')
print('\n## A6 Absatzgrenze: Δz=1, Ziel = erste Zeile eines Absatzes, Quelle = letzte Zeile des vorigen')
for c in qcore.COORDS:
    r=V_boot(R[c],N[c],c,cls=(1,)); print(f'  {c:7} V={f(r["V"])} [{f(r["lo"])},{f(r["hi"])}] E_nah={f(r["En"])} E_fern={f(r["Ef"])}')
print('## A6 Zeilen mit Zeichnungslücke einbezogen (Lücke = 1 Leerzeichen)')
G=qcore.Corpus(V,use_gap=True); RG,HG=G.real(); NG,NHG=G.null_pos(200,seed=13)
for c in qcore.COORDS:
    r=V_boot(RG[c],NG[c],c); print(f'  {c:7} V={f(r["V"])} [{f(r["lo"])},{f(r["hi"])}]')
# nur Paare, bei denen Ziel- oder Quellzeile eine Lücke hat
gl=np.array([l['gap'] for l in G.lines]); m=(gl[G.tg]|gl[G.sr])&(G.dz>0)
o=G.empty(); G._acc(G.tg[m],G.sr[m],G.dz[m],G.cl[m],o)
for c in ('xphys','xright'):
    r=V_boot(o[c],NG[c],c); print(f'  nur Lückenpaare {c:7} V={f(r["V"])} [{f(r["lo"])},{f(r["hi"])}]  (Null aus allen Paaren, nur grob)')
pickle.dump(dict(A1=A1,A5=A5),open('a2_sum.pkl','wb'))
