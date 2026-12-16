"""Tierkreis-Nymphentabelle: ZL-Labels (Seite, Band, Uhr) + Stolfi-Tabellen (Notes/040/data/<Seite>, Erstquelle Bildmerkmale).
Stolfi-Dateien liegen in BL_STOLFI (Ordner, Dateien st_<Seite>). Band-Zuordnung: Reihenfolge außen->innen (ZL: top/outer/second/middle/inner;
Stolfi: top/outer/middle/inner). Innerhalb des Bands Paarung über zyklische Ausrichtung der Uhrzeiten (min. Summe |Δ|), bei ungleicher Zahl gierig nächster.
Ausgabe daten/zodiac_nymphen.csv (eine Zeile je Lz-Label)."""
import csv
from bcommon import *
SD=os.environ.get('BL_STOLFI','stolfi')
ORDER_ZL={'top':0,'outer':1,'second':2,'middle':2,'inner':3,'central':4}
def mins(c):
    if not c or not re.match(r'\d\d:\d\d',c): return None
    h,m=map(int,c[:5].split(':')); return (h%12)*60+m
def cd(a,b): d=abs(a-b)%720; return min(d,720-d)
def zl_nymphs():
    out=[];band=None
    for e in E:
        if e['loc']!='Lz': continue
        if e['sep']=='@':
            c=' '.join(e['comments'][-2:]).lower()
            band=next((k for k in ('top','second','middle','outer','inner','central') if k in c),'?')
        out.append(dict(page=e['page'],n=e['n'],band=band,clock=e['clock'],label=e['label']))
    return out
def stolfi(page):
    f=os.path.join(SD,'st_'+page)
    if not os.path.exists(f): return [],[]
    L=open(f,encoding='latin-1').read().splitlines(); hdr=None; rows=[]
    for l in L:
        m=re.match(r'^#\s+band\s+label\s+place\s+(.*)$',l)
        if m: hdr=m.group(1).split(); continue
        m=re.match(r'^#\s+(top|inner|middle|outer)\s+([A-Z0-9]+\.\d+)\s+(\d\d:\d\d)\s*(.*)$',l)
        if m and hdr:
            vals=m.group(4).split()
            d=dict(band=m.group(1),sid=m.group(2),place=m.group(3))
            rest=m.group(4)
            # rays-Spalte enthaelt ggf. ' t'
            toks=vals; i=0
            for h in hdr:
                if h=='notes': d['notes']=' '.join(toks[i:]); break
                if i>=len(toks): d[h]=''; continue
                v=toks[i]; i+=1
                if h=='rays' and i<len(toks) and toks[i] in ('t','?') : v=v+toks[i]; i+=1
                d[h]=v
            rows.append(d)
    return hdr,rows
def pair(Z,S):
    if not S: return {}
    zc=[mins(z['clock']) for z in Z]; sc=[mins(s['place']) for s in S]
    res={}
    if len(Z)==len(S) and all(x is not None for x in zc):
        oz=sorted(range(len(Z)),key=lambda i:zc[i]); os_=sorted(range(len(S)),key=lambda i:sc[i]); n=len(Z)
        best=min(range(n),key=lambda k:sum(cd(zc[oz[i]],sc[os_[(i+k)%n]]) for i in range(n)))
        for i in range(n): res[oz[i]]=os_[(i+best)%n]
    else:
        used=set()
        for i in sorted(range(len(Z)),key=lambda i:zc[i] if zc[i] is not None else 0):
            if zc[i] is None: continue
            j=min((j for j in range(len(S)) if j not in used),key=lambda j:cd(zc[i],sc[j]),default=None)
            if j is not None: res[i]=j; used.add(j)
    return res
def build():
    Z=zl_nymphs(); rows=[]
    for pg in sorted({z['page'] for z in Z},key=lambda p:[z['page'] for z in Z].index(p)):
        zz=[z for z in Z if z['page']==pg]; hdr,S=stolfi(pg)
        zb=sorted({z['band'] for z in zz if z['band']!='central'},key=lambda b:ORDER_ZL.get(b,9)); sb=sorted({s['band'] for s in S},key=lambda b:ORDER_ZL[b])
        bmap=dict(zip(zb,sb)) if len(zb)==len(sb) else {}
        for b in zb+(['central'] if any(z['band']=='central' for z in zz) else []):
            Zb=[z for z in zz if z['band']==b]; Sb=[s for s in S if s['band']==bmap.get(b)]
            pr=pair(Zb,Sb)
            for i,z in enumerate(Zb):
                s=Sb[pr[i]] if i in pr else {}
                rows.append(dict(**z,ring_ord=zb.index(b) if b in zb else 9,st_band=s.get('band',''),st_id=s.get('sid',''),st_place=s.get('place',''),
                    st_brst=s.get('brst',''),st_hand=s.get('hand',''),st_rays=s.get('rays',''),st_tail=s.get('tail',''),st_spos=s.get('spos',''),
                    st_dres=s.get('dres',''),st_notes=s.get('notes','')))
    return rows
if __name__=='__main__':
    R=build(); os.makedirs(OUT,exist_ok=True)
    with open(os.path.join(OUT,'zodiac_nymphen.csv'),'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(R[0].keys())); w.writeheader(); w.writerows(R)
    from collections import Counter
    print(len(R),Counter((r['page'],r['band'],r['st_band']) for r in R))
    print(sum(1 for r in R if r['st_id']),'mit Stolfi-Zuordnung')
    print(max((cd(mins(r['clock']),mins(r['st_place'])) for r in R if r['st_id'] and r['clock']),default=0),'max Uhr-Abstand (min)')
