"""M0: Bestand je Label-Typ und Replikation Zandbergen (voynich.nu/extra/labels.html, Stand 11.09.2026)."""
import json,sys; from collections import Counter
from bl import *
P,E=load()
L=defaultdict(list)
for e in E:
    if is_label(e) and e['words']: L[e['loc']].append(label(e))
text=[w for e in E if is_text(e) for w in e['words'] if good(w)]
tc=Counter(text); top50=set(w for w,_ in tc.most_common(50))
out={}
def row(name,labs):
    ws=[w for l in labs for w in l.split('.')]
    r=dict(n=len(labs),typen=len(set(labs)),hapax=round(hapax_pct(labs),1),top=Counter(labs).most_common(1)[0][1],wtop=round(wtop(labs),2),
           im_text=round(100*sum(tc[w]>0 for w in ws)/len(ws),1),top50=round(100*sum(w in top50 for w in ws)/len(ws),1),
           o_anlaut=round(100*sum(l[0]=='o' for l in labs)/len(labs),1),otok=round(100*sum(l[:2] in('ot','ok') for l in labs)/len(labs),1),
           q=round(100*sum(l[0]=='q' for l in labs)/len(labs),1),laenge=round(sum(len(toks(w)) for w in ws)/len(ws),2))
    out[name]=r; print(name,r)
for k in sorted(L): row(k,L[k])
ph=L['Lf']+L['Lc']; row('Pharma(Lf+Lc)',ph); row('Lz erste 234',L['Lz'][:234])
both=sorted(set(L['Lz'])&set(ph)); print('gemeinsame Typen Lz/Pharma:',len(both),both)
out['gemeinsam_Lz_Pharma']=both
import random; r=random.Random(SEED)
for n in (299,234):
    hs=[];ws_=[]
    for _ in range(1000):
        i=r.randrange(len(text)-n); s=text[i:i+n]; hs.append(hapax_pct(s)); ws_.append(wtop(s))
    print(f'Fliesstext-Fenster n={n}: Hapax {sum(hs)/1000:.1f} (max {max(hs):.1f}), wtop {sum(ws_)/1000:.1f}')
    out[f'fenster{n}']=dict(hapax=sum(hs)/1000,hapax_max=max(hs),wtop=sum(ws_)/1000)
print('Fliesstext Wörter',len(text),'Typen',len(tc))
json.dump(out,open('../data/m0.json','w'),indent=1,ensure_ascii=False)
