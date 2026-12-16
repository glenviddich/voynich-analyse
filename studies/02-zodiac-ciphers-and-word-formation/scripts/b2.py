import sys,json,random,re; sys.path.insert(0,'.')
from parse import load
from collections import Counter
random.seed(2)
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        prev,d[0]=d[0],i
        for j,cb in enumerate(b,1):
            prev,d[j]=d[j],min(d[j]+1,d[j-1]+1,prev+(ca!=cb))
    return d[-1]
P,E=load()
def opdesc(a,b):
    """Art der Änderung a->b bei Distanz 1: ins/del/sub + Position (Anfang/Mitte/Ende)."""
    if len(b)==len(a)+1: t='ins'
    elif len(b)==len(a)-1: t='del'
    else: t='sub'
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    pos='Anf' if i==0 else ('End' if i>=min(len(a),len(b))-1 else 'Mit')
    return t,pos
def pairs(seqs,K=10):
    st=Counter()
    for ws in seqs:
        for j in range(len(ws)):
            for i in range(max(0,j-K),j):
                a,b=ws[i],ws[j]
                if a!=b and len(a)>=3 and len(b)>=3 and lev(a,b)==1:
                    t,pos=opdesc(a,b); st[t]+=1; st[t+'_'+pos]+=1
                    st['de']+=b.count('e')-a.count('e')
    return st
def summ(st):
    n=st['ins']+st['del']+st['sub']
    return dict(n=n,ins=round(st['ins']/n,3),dele=round(st['del']/n,3),ins_minus_del=round((st['ins']-st['del'])/n,3),de=round(st['de']/n,3))
# Kalibrierung: Absätze (P*) und Ringtexte (Cc) in Leserichtung
para=[e['words'] for e in E if e['loc'].startswith('P')]
ringtxt=[e['words'] for e in E if e['loc']=='Cc']
cal=summ(pairs(para)); print('Fließtext vorwärts',cal)
print('Fließtext rückwärts',summ(pairs([w[::-1] for w in para])))
print('Ringtexte vorwärts',summ(pairs(ringtxt)))
# Bootstrap Sicherheit Kalibrierung (über Absätze)
bs=[]
for _ in range(200):
    s=[random.choice(para) for _ in para]; bs.append(summ(pairs(s))['ins_minus_del'])
bs.sort(); print('Fließtext ins-del 95%-KI',bs[5],bs[-6])
# Labels: im Uhrzeigersinn (clock aufsteigend) je Ring
L=json.load(open('labels.json'))
def clk(c):
    if not c: return 0
    h,m=c.split(':');return (int(h)%12)*60+int(m)
rings={}
for l in L:
    if l['label']: rings.setdefault(l['ring'],[]).append((clk(l['clock']),l['label'].split('.')[0]))
cw=[[w for _,w in sorted(r)] for r in rings.values() if len(r)>=3]
# zirkulär: Sequenz doppeln nicht nötig – Fenster K über Kreis
def circ_pairs(seqs,K):
    out=[]
    for ws in seqs:
        n=len(ws); out.append([ws[(j)%n] for j in range(n)]+ws[:K])  # Umlauf
    return out
for K in (3,10):
    a=summ(pairs(circ_pairs(cw,K),K)); b=summ(pairs(circ_pairs([w[::-1] for w in cw],K),K))
    print(f'Labels K={K} Uhrzeigersinn',a); print(f'Labels K={K} Gegenuhrzeiger',b)
