"""Benchmarks (Rozanova/Temerev, Zhang/Sheng) selbst messen:
 hapax = Anteil Einzelformen an den Wortformen (bei gleicher Tokenzahl 20k) | edgeMI = MI(letztes Zeichen Wort i, erstes Zeichen Wort i+1) minus gemischt
 nextpred = Anteil korrekt vorhergesagter Folgewörter (häufigster Nachfolger aus 1. Hälfte, getestet auf 2. Hälfte)
 linecooc = Kookkurrenz: Anteil Wortpaare (Typen mit >=5 Vork.), die überzufällig oft in derselben Zeile stehen."""
import sys,re,math,random; sys.path.insert(0,'.')
from collections import Counter,defaultdict
from parse import load
from h1 import load as bload
random.seed(113)
P,E=load()
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|[a-z]')
VLINES=[[w for w in e['words'] if re.fullmatch(r'[a-z]+',w)] for e in E if e['loc'].startswith('P')]
VLINES=[l for l in VLINES if l]
def mi(pairs):
    j=Counter(pairs);a=Counter(x for x,_ in pairs);b=Counter(y for _,y in pairs);n=len(pairs)
    return sum(c/n*math.log2(c*n/(a[x]*b[y])) for (x,y),c in j.items())
def first(w,tok): return tok(w)[0]
def last(w,tok): return tok(w)[-1]
def bench(lines,tok,NT=20000):
    ws=[w for l in lines for w in l][:NT]
    c=Counter(ws); hapax=sum(v==1 for v in c.values())/len(c)
    pairs=[(last(ws[i],tok),first(ws[i+1],tok)) for i in range(len(ws)-1)]
    sh=ws[:];random.shuffle(sh); sp=[(last(sh[i],tok),first(sh[i+1],tok)) for i in range(len(sh)-1)]
    edge=mi(pairs)-mi(sp)
    h=len(ws)//2; nxt=defaultdict(Counter)
    for a,b in zip(ws[:h],ws[1:h]): nxt[a][b]+=1
    ok=sum(1 for a,b in zip(ws[h:],ws[h+1:]) if nxt[a] and nxt[a].most_common(1)[0][0]==b)/(len(ws)-h-1)
    # Wortpaar-Assoziation: mittlere PMI-Überschuss für adjazente Paare (Wortebene) – Überschuss-MI
    wp=list(zip(ws,ws[1:])); wsh=list(zip(sh,sh[1:]))
    wmi=mi(wp)-mi(wsh)
    return dict(hapax=hapax,edge=edge,nextp=ok,wordmi=wmi)
def blines(lang,n=12):
    ws=bload(lang); return [ws[i:i+n] for i in range(0,len(ws),n)]
lat=lambda w:list(w)
if __name__=='__main__':
    rows=[('Voynich',VLINES,lambda w:TOK.findall(w))]
    for l in ['Latin','German','Italian','Czech','Hebrew','Arabic','Greek','Finnish','Albanian']: rows.append((l,blines(l),lat))
    print(f'{"Text":10} {"Einzelformen":>12} {"Rand-MI":>8} {"Folgewort%":>10} {"Wort-MI":>8}')
    for n,L,t in rows:
        b=bench(L,t); print(f'{n:10} {100*b["hapax"]:11.0f}% {b["edge"]:8.3f} {100*b["nextp"]:9.1f}% {b["wordmi"]:8.2f}')
