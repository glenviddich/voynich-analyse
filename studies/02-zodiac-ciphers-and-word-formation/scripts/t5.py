"""Ist die stärkere Starrheit von Currier B / Lage M / T eine Frage des Wortbaus (Typen) oder der Wiederholung (Token)?
Gleiche Typenzahl 1200 bzw. Tokenzahl 2500; Anteil Top-20 an Token."""
import sys,re,random; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from parse import load
from sig import metrics
random.seed(233)
P,E=load()
ents=[e for e in E if e['loc'].startswith('P')]
def W(es): return [w for e in es for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
def r(ws): m=metrics(ws); return m['h2']/m['h1']
g={'Currier A':[e for e in ents if P[e['page']].get('L')=='A'],'Currier B':[e for e in ents if P[e['page']].get('L')=='B'],
   'Lage M (Bio)':[e for e in ents if P[e['page']].get('Q')=='M'],'Lage T (Sterne)':[e for e in ents if P[e['page']].get('Q')=='T'],
   'Hand 1':[e for e in ents if P[e['page']].get('H')=='1'],'Hand 2':[e for e in ents if P[e['page']].get('H')=='2'],'Hand 3':[e for e in ents if P[e['page']].get('H')=='3']}
print(f'{"Gruppe":16} {"r Token(2500)":>13} {"r Typen(1200)":>13} {"Top20-Anteil":>12} {"TTR@2500":>8}')
for k,es in g.items():
    ws=W(es); tk=sum(r(random.sample(ws,2500)) for _ in range(5))/5
    ty=list(set(ws)); tt=sum(r(random.sample(ty,1200)) for _ in range(5))/5
    c=Counter(ws); top=sum(v for _,v in c.most_common(20))/len(ws)
    ttr=sum(len(set(random.sample(ws,2500)))/2500 for _ in range(5))/5
    print(f'{k:16} {tk:13.3f} {tt:13.3f} {100*top:11.0f}% {ttr:8.3f}')
