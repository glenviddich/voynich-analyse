"""Zattera-12-Slot-Modell (Figure 2, CEUR 3313/10) nachgebaut und auf ZL 3b angewendet; Vergleich mit unserer 19-Slot-Tabelle.
Slots: 0{q,s,d} 1{o,y} 2{l,r} 3{t,k,p,f} 4{ch,sh} 5{cth,ckh,cph,cfh} 6{e,ee,eee} 7{s,d} 8{o,a} 9{i,ii,iii} 10{d,l,r,m,n} 11{y}"""
import sys,re,pickle; sys.path.insert(0,'.')
from collections import Counter
from parse import load
P,E=load()
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
Z=[{'q','s','d'},{'o','y'},{'l','r'},{'t','k','p','f'},{'ch','sh'},{'cth','ckh','cph','cfh'},{'e','ee','eee'},{'s','d'},{'o','a'},{'i','ii','iii'},{'d','l','r','m','n'},{'y'}]
def regular(ts,lo=0):
    # gierig-rekursiv: jedes Token in einen Slot > vorigem
    if not ts: return True
    for s in range(lo,12):
        if ts[0] in Z[s] and regular(ts[1:],s+1): return True
    return False
def separable(ts):
    return any(regular(ts[:k]) and regular(ts[k:]) for k in range(2,len(ts)-1))
W=[w for e in E if e['loc'].startswith('P') or e['loc']=='Cc' or e['loc'].startswith('L') for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
T=[TOK.findall(w) for w in W]
cls=Counter()
types={}
for w,ts in zip(W,T):
    c='regulär' if regular(ts) else ('trennbar' if separable(ts) else 'unstrukturiert'); cls[c]+=1; types[w]=c
n=len(W); print('Tokens',n,{k:f'{100*v/n:.1f}%' for k,v in cls.items()})
tc=Counter(types.values()); print('Wortformen',len(types),{k:f'{100*v/len(types):.1f}%' for k,v in tc.items()})
# unsere 19-Slot-Tabelle auf denselben Tokens
o,slots,rank,G=pickle.load(open('slots.pkl','rb'))
def ours(ts):
    if not all(t in rank for t in ts): return False
    r=[rank[t] for t in ts]; return all(a<b for a,b in zip(r,r[1:]))
print(f'Unsere 19 Slots, 1 Durchlauf: {100*sum(ours(t) for t in T)/n:.1f}% der Tokens')
# Hapax-Anteil je Klasse (Zattera: unstrukturiert 82 % hapax)
cnt=Counter(W)
for c in ('regulär','trennbar','unstrukturiert'):
    ty=[w for w,k in types.items() if k==c]; print(f'  {c}: {len(ty)} Formen, davon Einzelformen {100*sum(cnt[w]==1 for w in ty)/max(1,len(ty)):.0f}%')
pickle.dump(Z,open('zattera.pkl','wb'))
