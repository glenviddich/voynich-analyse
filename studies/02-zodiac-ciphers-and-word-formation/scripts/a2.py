"""Label-Statistik Tierkreis: Präfixe, Wiederverwendung, Hapax, Ringverteilung."""
import sys,random,re; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
random.seed(1)
P,E=load()
Z=[p for p,m in P.items() if m.get('I')=='Z']
SIGN={'f70v2':'Fische','f70v1':'Widder-d','f71r':'Widder-h','f71v':'Stier-h','f72r1':'Stier-d','f72r2':'Zwillinge','f72r3':'Krebs','f72v3':'Löwe','f72v2':'Jungfrau','f72v1':'Waage','f73r':'Skorpion','f73v':'Schütze'}
lab=[e for e in E if e['page'] in Z and e['loc'].startswith('L')]
circ=[w for e in E if e['page'] in Z and e['loc'].startswith('C') for w in e['words']]
rest=[w for e in E if e['page'] not in Z for w in e['words']]
restlab=[w for e in E if e['page'] not in Z and e['loc'].startswith('L') for w in e['words']]
labw=[w for e in lab for w in e['words']]
lab1=[e['words'][0] for e in lab if e['words']]
def pref(ws,ps=('ot','ok','op','of','o','ch','sh','y','d','q')):
    c=Counter()
    for w in ws:
        for p in ps:
            if w.startswith(p): c[p]+=1;break
        else: c['sonst']+=1
    n=len(ws); return {k:round(100*v/n,1) for k,v in c.most_common()}
print('N Labels',len(lab),'Label-Wörter',len(labw),'Ringwörter',len(circ),'Rest-MS',len(rest),'Labels sonst',len(restlab))
print('Präfix 1.Labelwort %',pref(lab1))
print('Präfix Ringtext %',pref(circ))
print('Präfix Labels anderswo %',pref(restlab))
print('Präfix Rest-MS %',pref(rest))
print('q-Anteil Labels/Ring/Rest:',*[round(100*sum(w.startswith('q') for w in x)/len(x),2) for x in (labw,circ,rest)])
# Wiederverwendung
allc=Counter(w for e in E for w in e['words'])
restc=Counter(rest)
print('Labels (1.Wort) gesamt-hapax im MS %:',round(100*sum(allc[w]==1 for w in lab1)/len(lab1),1))
print('Labels auch außerhalb Tierkreis belegt %:',round(100*sum(restc[w]>0 for w in lab1)/len(lab1),1))
print('distinct Label-1.Wörter',len(set(lab1)),'von',len(lab1))
rep=Counter(lab1); print('Mehrfach-Labels:',[(w,c) for w,c in rep.most_common() if c>1])
# wo stehen mehrfach-Labels
pos=defaultdict(list)
for e in lab:
    if e['words']: pos[e['words'][0]].append(SIGN[e['page']])
print({w:pos[w] for w,c in rep.items() if c>1})
# Ringtext-Wörter hapax
print('Ringtext: anteil Wörter auch außerhalb Tierkreis %',round(100*sum(restc[w]>0 for w in circ)/len(circ),1))
print('Rest-MS Labels: anteil im Rest-Fließtext belegt %',round(100*sum((restc[w]-Counter(restlab)[w])>0 for w in restlab)/len(restlab),1))
# Längen
import statistics as st
print('mittl. Länge Label1/Ring/Rest:',*[round(st.mean(map(len,x)),2) for x in (lab1,circ,rest)])
# Wörter pro Label
print('Wörter/Label',Counter(len(e['words']) for e in lab))
