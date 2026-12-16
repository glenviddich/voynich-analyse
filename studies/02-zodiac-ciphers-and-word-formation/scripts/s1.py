"""Slot-Grammatik aus Voynich: Glyphen-Token (ch,sh,cth,ckh,cph,cfh, e-/i-Läufe als Einheit), beste lineare Ordnung,
Zusammenlegen benachbarter, sich gegenseitig ausschließender Glyphen zu Slots. Abdeckung = Wörter, die die Slotfolge einhalten (je Slot max. 1 Token)."""
import sys,re,pickle; sys.path.insert(0,'.')
from parse import load
from collections import Counter
P,E=load()
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
def toks(w): return TOK.findall(w)
W=[w for e in E if e['loc'].startswith('P') or e['loc']=='Cc' for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
T=[toks(w) for w in W]
cnt=Counter(t for ts in T for t in ts)
G=[g for g,c in cnt.items() if c>=30]
T=[ts for ts in T if all(t in G for t in ts)]
print('Wörter',len(W),'nutzbar',len(T),'Token-Typen',len(G))
pre=Counter(); co=Counter()
for ts in T:
    for i in range(len(ts)):
        for j in range(i+1,len(ts)):
            if ts[i]!=ts[j]: pre[(ts[i],ts[j])]+=1; co[frozenset((ts[i],ts[j]))]+=1
def score(o): return sum(pre[(o[i],o[j])] for i in range(len(o)) for j in range(i+1,len(o)))
o=sorted(G,key=lambda a:-sum(pre[(a,b)]-pre[(b,a)] for b in G)); s=score(o); imp=True
while imp:
    imp=False
    for i in range(len(o)):
        for j in range(len(o)):
            if i!=j:
                t=o[:];c=t.pop(i);t.insert(j,c);v=score(t)
                if v>s:o,s,imp=t,v,True
print('Ordnung:',' '.join(o))
# Slots: benachbarte Glyphen zusammenlegen, wenn sie (fast) nie im selben Wort vorkommen
slots=[[o[0]]]
for g in o[1:]:
    cur=slots[-1]
    together=sum(co[frozenset((g,h))] for h in cur)
    tot=cnt[g]
    if together/tot<0.02: cur.append(g)
    else: slots.append([g])
rank={g:i for i,sl in enumerate(slots) for g in sl}
def parses(ts):
    r=[rank[t] for t in ts]; return all(a<b for a,b in zip(r,r[1:]))
cov=sum(parses(ts) for ts in T)/len(T)
print(f'{len(slots)} Slots, Abdeckung (strikt, je Slot max 1 Token): {100*cov:.1f}%')
for i,sl in enumerate(slots): print(f'  S{i:02d}: '+' '.join(f'{g}({cnt[g]})' for g in sl))
# Häufigste Verstöße
bad=Counter()
for ts in T:
    r=[rank[t] for t in ts]
    for a,b,x,y in zip(r,r[1:],ts,ts[1:]):
        if a>=b: bad[(x,y)]+=1
print('Häufigste Verstöße (Paar):',bad.most_common(12))
pickle.dump((o,slots,rank,G),open('slots.pkl','wb'))
