"""Signaturvergleich: Voynich vs. Latein (Caesar, Beda) vs. simulierte historische Chiffren (auf Beda).
Kennzahlen: h1, h2 (bedingte Zeichenentropie im Wort), Wortlänge, TTR@10k, Nah-Kopien (Editdistanz 1 in letzten 10 Wörtern),
Wortwiederholung direkt, Positionsbindung (MI Zeichen~Position / H(Zeichen))."""
import sys,random,math,re; sys.path.insert(0,'.')
from parse import load
from collections import Counter
random.seed(31)
C='../../../data/external/corp/'
def vtok(w):
    for a,b in (('cth','T'),('ckh','K'),('cph','F'),('cfh','G'),('ch','C'),('sh','S')): w=w.replace(a,b)
    return w
P,E=load()
VOY=[vtok(w) for e in E if e['loc'].startswith('P') or e['loc']=='Cc' for w in e['words']]
CAES=open(C+'caes.words').read().split(); BEDA=open(C+'bede.words').read().split()
N=36000
def lev1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    i=0
    while i<len(a) and a[i]==b[i]: i+=1
    return a[i:]==b[i+1:]
def metrics(ws):
    ws=[w for w in ws if w][:N]
    c1=Counter(ch for w in ws for ch in w); n1=sum(c1.values())
    h1=-sum(v/n1*math.log2(v/n1) for v in c1.values())
    big=Counter();ctx=Counter()
    for w in ws:
        s='^'+w+'$'
        for i in range(len(s)-1): big[s[i:i+2]]+=1; ctx[s[i]]+=1
    nb=sum(big.values()); h2=-sum(v/nb*math.log2(v/ctx[k[0]]) for k,v in big.items())
    ttr=len(set(ws[:10000]))/10000
    near=sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
    rep=sum(ws[i]==ws[i-1] for i in range(1,len(ws)))/len(ws)
    pos=Counter();pc=Counter()
    for w in ws:
        for i,ch in enumerate(w):
            p='A' if i==0 else ('E' if i==len(w)-1 else 'M'); pos[(ch,p)]+=1; pc[p]+=1
    mi=sum(v/n1*math.log2((v/n1)/((c1[k[0]]/n1)*(pc[k[1]]/n1))) for k,v in pos.items())
    return dict(h1=h1,h2=h2,len=sum(map(len,ws))/len(ws),ttr=ttr,near=near,rep=rep,posb=mi/h1,alph=len(c1))
# ---- Chiffren ----
LAT=sorted(set(''.join(BEDA)))
SYM=[chr(c) for c in range(0x100,0x100+400)]
def subst(ws):
    k=dict(zip(LAT,random.sample(SYM[:60],len(LAT)))); return [''.join(k[c] for c in w) for w in ws]
def caesar(ws,s=3): return [''.join(LAT[(LAT.index(c)+s)%len(LAT)] for c in w) for w in ws]
def atbash(ws): return [''.join(LAT[len(LAT)-1-LAT.index(c)] for c in w) for w in ws]
def kama(ws):
    l=LAT[:];random.shuffle(l);k={}
    for a,b in zip(l[::2],l[1::2]): k[a]=b;k[b]=a
    return [''.join(k.get(c,c) for c in w) for w in ws]
def homophon(ws):
    f=Counter(''.join(ws)); tot=sum(f.values()); pool=iter(SYM); k={}
    for c,v in f.items(): k[c]=[next(pool) for _ in range(max(1,round(30*v/tot*len(f)/10)))]
    return [''.join(random.choice(k[c]) for c in w) for w in ws]
def polybios(ws,split=False):
    L=[c for c in LAT if c!='k'][:25]; k={c:(i//5,i%5) for i,c in enumerate(L)}; k['k']=k['c']
    R='abcde';Cc='fghij' if split else 'abcde'
    return [''.join(R[k[c][0]]+Cc[k[c][1]] for c in w) for w in ws]
LENS=[len(w) for w in VOY]
def skytale(ws,d=7):
    s=''.join(ws); rows=[s[i:i+d] for i in range(0,len(s),d)]
    t=''.join(''.join(r[j] for r in rows[b:b+40] if j<len(r)) for b in range(0,len(rows),40) for j in range(d))
    out=[];i=0
    while i<len(t): L=random.choice(LENS); out.append(t[i:i+L]); i+=L
    return out
def anag_rand(ws): return [''.join(random.sample(w,len(w))) for w in ws]
def anag_sort(ws): return [''.join(sorted(w)) for w in ws]
def reverse(ws): return [w[::-1] for w in ws[::-1]]
GV={c:i+1 for i,c in enumerate('abcdefghi')}; GV.update({c:(i+1)*10 for i,c in enumerate('klmnopqrs')}); GV.update({c:(i+1)*100 for i,c in enumerate('tuxyz')})
GL=['','ABCDEFGHI','JKLMNOPQR','STUVWXYZ0']
def gematria(ws):
    out=[]
    for w in ws:
        v=sum(GV.get(c,0) for c in w); s=''
        if v>=1000: s+='#'*(v//1000); v%=1000
        for place,div in ((3,100),(2,10),(1,1)):
            dgt=v//div%10
            if dgt: s+=GL[place][dgt-1]
        out.append(s or '0')
    return out
def notae(ws):  # Vokale als Strichzahl (Bonifatius-Prinzip), Konsonanten ersetzt
    V={'a':'i','e':'ii','i':'iii','o':'iiii','u':'iiiii'}; cons=[c for c in LAT if c not in V]
    k=dict(zip(cons,random.sample(SYM[:60],len(cons)))); k.update(V); return [''.join(k[c] for c in w) for w in ws]
TEXTS=[('Voynich (ZL)',VOY),('Latein Caesar',CAES),('Latein Beda',BEDA),
 ('Einfache Ersetzung (Beda)',subst(BEDA)),('Caesar +3',caesar(BEDA)),('Atbasch',atbash(BEDA)),('Kama-Sutra',kama(BEDA)),
 ('Homophon',homophon(BEDA)),('Polybios',polybios(BEDA)),('Polybios getr. Zeichen',polybios(BEDA,True)),
 ('Skytale + Neuworttrennung',skytale(BEDA)),('Anagramm zufällig',anag_rand(BEDA)),('Anagramm sortiert',anag_sort(BEDA)),
 ('Rückwärts',reverse(BEDA)),('Gematrie (Zahlwort)',gematria(BEDA)),('Notae/Vokalstriche',notae(BEDA)),
 ('Kombi: sortiert+Homophon',homophon(anag_sort(BEDA))),('Kombi: Notae+sortiert',anag_sort(notae(BEDA))),
 ('Kombi: Polybios+sortiert',anag_sort(polybios(BEDA,True))),('Kombi: Skytale+sortiert',anag_sort(skytale(BEDA))),
 ('Kombi: Gematrie+Homophon',homophon(gematria(BEDA)))]
print(f'{"Text":30} {"h1":>5} {"h2":>5} {"h2/h1":>6} {"Länge":>6} {"TTR":>5} {"Nahkop":>6} {"Wdh":>5} {"PosB":>5} {"Alph":>5}')
import json;res={}
for name,ws in TEXTS:
    m=metrics(ws); res[name]=m
    print(f'{name:30} {m["h1"]:5.2f} {m["h2"]:5.2f} {m["h2"]/m["h1"]:6.2f} {m["len"]:6.2f} {m["ttr"]:5.2f} {100*m["near"]:5.1f}% {100*m["rep"]:4.1f}% {m["posb"]:5.2f} {m["alph"]:5}')
json.dump(res,open('d1_res.json','w'),indent=1)
# Gematrie: Informationsverlust
g=gematria(BEDA); print('Gematrie: Beda-Wortformen',len(set(BEDA)),'→ Zahlwerte',len(set(g)),'(Voynich-Wortformen gesamt',len(set(VOY)),')')
s=anag_sort(BEDA); print('Sortier-Anagramm: Wortformen',len(set(BEDA)),'→',len(set(s)),'(Kollisionen = Mehrdeutigkeit)')
