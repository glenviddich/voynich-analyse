"""S0: Ereignisliste aller chol-Familien-Doppelungen (Hauptmaß-Kandidaten inkl. Lücke/Komma), Gegenlesen mit IT2a (Takahashi)."""
import sys,os,csv,json; sys.path.insert(0,os.path.dirname(__file__))
import cc
from collections import Counter
L=cc.load(); T=cc.load(os.environ.get('CC_IT','../../../data/external/IT2a-n.txt'))
tl={(d['page'],d['n']):d for d in T}
rows=[]
for d in L:
    t=d['toks']
    for i in range(1,len(t)):
        a,b=t[i-1],t[i]
        if a[1] and b[1] and a[0]==b[0] and a[0] in cc.FAM:
            it=tl.get((d['page'],d['n'])); itok=[x[0] for x in it['toks']] if it else []
            it_ok=any(itok[j]==itok[j+1]==a[0] for j in range(len(itok)-1))
            rows.append(dict(seite=d['page'],zeile=d['n'],pos=i,wort=a[0],trenner=b[2],luecke=int(b[2]=='G'),
                unsicher_leer=int(b[2]==','),abschnitt=d['I'],sprache=d['L'],lage=d['Q'],hand=d['H'],
                zeilenlaenge=len(t),it2a_gleich=int(it_ok),
                vor=t[i-2][0] if i>=2 else '^', nach=t[i+1][0] if i+1<len(t) else '$',
                dreifach=int(i+1<len(t) and t[i+1][0]==a[0])))
w=csv.DictWriter(open('../../10-chol-doubling-and-root-feature/data/doppelungen.csv','w'),fieldnames=list(rows[0]))
w.writeheader(); w.writerows(rows)
clean=[r for r in rows if not r['luecke'] and not r['unsicher_leer']]
res=dict(alle_kandidaten=len(rows),hauptmass=len(clean),
  nach_wort=Counter(r['wort'] for r in clean),
  exakt_chol_alle=sum(r['wort']=='chol' for r in rows),
  exakt_chol_sauber=sum(r['wort']=='chol' for r in clean),
  chol_kraeuter_A=sum(r['wort']=='chol' and r['abschnitt']=='H' and r['sprache']=='A' for r in clean),
  hauptmass_kraeuter=sum(r['abschnitt']=='H' for r in clean),
  hauptmass_kraeuter_A=sum(r['abschnitt']=='H' and r['sprache']=='A' for r in clean),
  luecke=sum(r['luecke'] for r in rows),komma=sum(r['unsicher_leer'] for r in rows),
  it2a_bestaetigt=sum(r['it2a_gleich'] for r in clean),
  seiten=len({r['seite'] for r in clean}),
  abschnitt=Counter(r['abschnitt']+r['sprache'] for r in clean))
print(json.dumps(res,indent=1,ensure_ascii=False))
json.dump(res,open('../../10-chol-doubling-and-root-feature/data/s0.json','w'),indent=1,ensure_ascii=False)
for r in rows: print(r['seite'],r['zeile'],r['pos'],r['wort'],r['trenner'],r['abschnitt']+r['sprache'],r['lage'],r['hand'],'IT2a' if r['it2a_gleich'] else '-',r['vor'],'_',r['nach'])
