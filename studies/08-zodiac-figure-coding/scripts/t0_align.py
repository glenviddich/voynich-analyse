"""T0: Label -> Figur (Stolfi-Figurenplatz) neu ausrichten.
Problem der alten Paarung (bilder/scripts/zod_tab.py): bei ungleicher Zahl gierig, kann die Reihenfolge verletzen (z. B. f72r2 Band 2).
Hier: je Band zyklische, reihenfolgetreue Zuordnung Label (ZL-Uhrzeit) -> Stolfi-Figur, jede Figur höchstens einmal, Figuren dürfen
unbeschriftet bleiben; Ziel = Summe der Uhr-Abstände minimal (DP über alle Startdrehungen). Ausgabe daten/nymphen_v2.csv."""
import csv,re,os,sys
BIL='../../06-labels-versus-images/data'; OUT='../../08-zodiac-figure-coding/data'
def mins(c):
    if not c or not re.match(r'\d\d:\d\d',c): return None
    h,m=map(int,c[:5].split(':')); return (h%12)*60+m
def cd(a,b): d=abs(a-b)%720; return min(d,720-d)
def stolfi(page):
    f=os.path.join(BIL,'stolfi','st_'+page)
    if not os.path.exists(f): return []
    hdr=None; rows=[]
    for l in open(f,encoding='latin-1').read().splitlines():
        m=re.match(r'^#\s+band\s+label\s+place\s+(.*)$',l)
        if m: hdr=m.group(1).split(); continue
        m=re.match(r'^#\s+(top|inner|middle|outer)\s+([A-Z0-9]+\.\d+)\s+(\d\d:\d\d)\s*(.*)$',l)
        if m and hdr:
            toks=m.group(4).split(); d=dict(band=m.group(1),sid=m.group(2),place=m.group(3)); i=0
            for h in hdr:
                if h=='notes': d['notes']=' '.join(toks[i:]); break
                if i>=len(toks): d[h]=''; continue
                v=toks[i]; i+=1
                if h=='rays' and i<len(toks) and toks[i] in ('t','?'): v=v+toks[i]; i+=1
                d[h]=v
            rows.append(d)
    return rows
def align(lab,fig):
    """lab, fig: Listen Minuten (0..719). Rückgabe dict i_lab -> j_fig, reihenfolgetreu zyklisch, min. Kosten."""
    m,n=len(lab),len(fig)
    if m==0 or n==0: return {}
    oL=sorted(range(m),key=lambda i:lab[i]); oF=sorted(range(n),key=lambda j:fig[j])
    best=(1e18,None)
    for sL in range(m):
        L=[oL[(sL+i)%m] for i in range(m)]
        for sF in range(n):
            F=[oF[(sF+j)%n] for j in range(n)]
            INF=1e18; D=[[INF]*(n+1) for _ in range(m+1)]; B=[[None]*(n+1) for _ in range(m+1)]
            for j in range(n+1): D[0][j]=0
            for i in range(1,m+1):
                for j in range(i,n+1):
                    a=D[i][j-1]; b=D[i-1][j-1]+cd(lab[L[i-1]],fig[F[j-1]])
                    if b<=a: D[i][j]=b; B[i][j]='m'
                    else: D[i][j]=a; B[i][j]='s'
            if m>n: continue
            if D[m][n]<best[0]:
                res={}; i,j=m,n
                while i>0:
                    if B[i][j]=='m': res[L[i-1]]=F[j-1]; i-=1; j-=1
                    else: j-=1
                best=(D[m][n],res)
    return best[1] or {}
if __name__=='__main__':
    Z=list(csv.DictReader(open(os.path.join(BIL,'zodiac_nymphen.csv'))))
    Z=[z for z in Z if z['band']!='central']
    BM={'top':'top','outer':'outer','second':'outer','middle':'middle','inner':'inner'}
    out=[]; diff=0; maxd=0
    for pg in dict.fromkeys(z['page'] for z in Z):
        S=stolfi(pg)
        for b in dict.fromkeys(z['band'] for z in Z if z['page']==pg):
            Zb=[z for z in Z if z['page']==pg and z['band']==b]
            sb=BM[b]
            if pg=='f72r3': sb={'outer':'outer','middle':'middle','inner':'inner'}[b]
            Sb=[s for s in S if s['band']==sb]
            pr=align([mins(z['clock']) for z in Zb],[mins(s['place']) for s in Sb])
            for i,z in enumerate(Zb):
                s=Sb[pr[i]] if i in pr else {}
                if s.get('sid','')!=z['st_id']: diff+=1
                if s: maxd=max(maxd,cd(mins(z['clock']),mins(s['place'])))
                out.append(dict(id=f"{z['page']}.{z['n']}",page=z['page'],n=z['n'],band=z['band'],ring_ord=z['ring_ord'],clock=z['clock'],label=z['label'],
                    st_id=s.get('sid',''),st_place=s.get('place',''),st_brst=s.get('brst',''),st_hand=s.get('hand',''),st_rays=s.get('rays',''),
                    st_tail=s.get('tail',''),st_spos=s.get('spos',''),st_dres=s.get('dres',''),st_notes=s.get('notes',''),alt_st_id=z['st_id']))
    with open(os.path.join(OUT,'nymphen_v2.csv'),'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    print(len(out),'Labels;',sum(1 for r in out if r['st_id']),'mit Stolfi-Figur;',diff,'Paarungen geändert gegenüber alt; max Abstand',maxd,'min')
    for r in out:
        if r['st_id']!=r['alt_st_id']: print(' ',r['id'],r['clock'],'alt',r['alt_st_id'],'neu',r['st_id'],r['st_place'])
