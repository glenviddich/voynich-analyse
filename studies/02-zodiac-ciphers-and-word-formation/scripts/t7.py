"""Warum ist Currier B / Lage M enger gebaut? Je Gruppe bei 1200 Typen (5x):
Entropie Wortanfang (1. Glyphe), Wortende (letzte 2 EVA-Zeichen), Bausteinvorrat, Bausteine/Wort, häufigste Endungen;
und r-Beitrag nach Übergangsklasse (wie t1) auf Token 2500."""
import sys,re,random,math; sys.path.insert(0,'.')
from collections import Counter
from parse import load
from s2 import runs,TOK
from t1 import decomp
random.seed(241)
P,E=load()
ents=[e for e in E if e['loc'].startswith('P')]
W=lambda f:[w for e in ents if f(P[e['page']]) for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
H=lambda c:-sum(v/sum(c.values())*math.log2(v/sum(c.values())) for v in c.values())
G={'Currier A':W(lambda p:p.get('L')=='A'),'Currier B':W(lambda p:p.get('L')=='B'),'Lage M':W(lambda p:p.get('Q')=='M'),'Lage T':W(lambda p:p.get('Q')=='T')}
print(f'{"Gruppe":10} {"H(Anfang)":>9} {"H(Ende2)":>8} {"Bausteine":>9} {"B/Wort":>6}  Top-Endungen (Token)')
for k,ws in G.items():
    ty=list(set(ws)); a=e=b=bw=0
    for _ in range(5):
        s=random.sample(ty,1200); a+=H(Counter(TOK.findall(w)[0] for w in s)); e+=H(Counter(w[-2:] for w in s))
        rr=[runs(w) for w in s]; rr=[x for x in rr if x]; b+=len(set(u for x in rr for u in x)); bw+=sum(map(len,rr))/len(rr)
    end=Counter(w[-2:] for w in ws); t=sum(end.values())
    print(f'{k:10} {a/5:9.2f} {e/5:8.2f} {b/5:9.0f} {bw/5:6.2f}  '+' '.join(f'{x}:{100*v/t:.0f}%' for x,v in end.most_common(6)))
print('\nBeitrag zu h2 je Übergangsklasse (Token, 2500):')
for k,ws in G.items():
    d=decomp(random.sample(ws,2500)); print(f'{k:10}',' | '.join(f'{c}: {100*a:.0f}% {b:.2f}bit' for c,(a,b,_) in d.items()))
