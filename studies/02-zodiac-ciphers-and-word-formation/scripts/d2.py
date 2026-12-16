"""Bustrophedon-Test: Bei Zeilenwechsel-Richtung müssten gerade Zeilen 'umgekehrt' aussehen:
Zeilenanfang gerader Zeilen ~ Zeilenende ungerader Zeilen. Plus: innerhalb Absatz Wortformen vorwärts vs rückwärts gelesen."""
import sys,math; sys.path.insert(0,'.')
from parse import load
from collections import Counter,defaultdict
P,E=load()
def js(a,b):
    ks=set(a)|set(b); na=sum(a.values()); nb=sum(b.values()); d=0
    for k in ks:
        p=a[k]/na; q=b[k]/nb; m=(p+q)/2
        if p: d+=p*math.log2(p/m)/2
        if q: d+=q*math.log2(q/m)/2
    return d
# Absätze: Zeilen mit P-Locus, '@' bzw '+'/'=' Markierung über Rohdatei
import re
paras=[];cur=[]
for line in open('../../../data/external/ZL.txt',encoding='utf-8',errors='replace'):
    m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(P\w*)>\s*(?:<![^>]*>)?(.*)$',line.rstrip())
    if not m: continue
    raw=m.group(5)
    if '<%>' in raw:
        if cur: paras.append(cur)
        cur=[]
    t=re.sub(r'<->|<~>','.',raw); t=re.sub(r'<[^>]*>','',t); ws=[w for w in re.split(r'[.,]',t) if w and '?' not in w and '[' not in w and '{' not in w]
    if ws: cur.append(ws)
    if '<$>' in raw: paras.append(cur);cur=[]
if cur: paras.append(cur)
F={'odd':Counter(),'even':Counter()};L={'odd':Counter(),'even':Counter()}
FW={'odd':Counter(),'even':Counter()};LW={'odd':Counter(),'even':Counter()}
for p in paras:
    for i,ws in enumerate(p):
        k='odd' if i%2==0 else 'even'
        F[k][ws[0][0]]+=1; L[k][ws[-1][-1]]+=1
        FW[k][ws[0][-1]]+=1; LW[k][ws[-1][0]]+=1
print('Absätze',len(paras),'Zeilen',sum(map(len,paras)))
print('Erstes Zeichen Zeilenanfang: ungerade vs gerade JS=%.4f'%js(F['odd'],F['even']))
print('Letztes Zeichen Zeilenende:  ungerade vs gerade JS=%.4f'%js(L['odd'],L['even']))
print('Bustrophedon-Erwartung: Anfangswort gerader Zeile rückwärts ~ Endwort ungerader Zeile:')
print('  JS(Endzeichen 1.Wort gerade, Endzeichen letztes Wort ungerade)=%.4f'%js(FW['even'],Counter({k:v for k,v in L['odd'].items()})))
print('  JS(Anfangszeichen 1.Wort gerade, Anfangszeichen 1.Wort ungerade)=%.4f'%js(F['even'],F['odd']))
print('Top Zeilenanfang ungerade',F['odd'].most_common(6),' gerade',F['even'].most_common(6))
print('Top Zeilenende   ungerade',L['odd'].most_common(6),' gerade',L['even'].most_common(6))
print('\n-- Erste Absatzzeile ausgeschlossen; Zeilen 2,4,.. (gerade) vs 3,5,.. (ungerade) --')
S={'g':Counter(),'u':Counter()}
for p in paras:
    for i,ws in enumerate(p[1:],1):
        k='g' if i%2==1 else 'u'
        for w in ws:
            S[k]['W']+=1; S[k]['q_anf']+=w[0]=='q'; S[k]['q_end']+=w[-1]=='q'; S[k]['y_end']+=w[-1]=='y'; S[k]['y_anf']+=w[0]=='y'
            S[k]['n_end']+=w.endswith('n'); S[k]['n_anf']+=w[0]=='n'
for k,lab in (('g','gerade (2,4,..)'),('u','ungerade (3,5,..)')):
    c=S[k]; print(f'{lab:18} Wörter {c["W"]}: q am Anfang {100*c["q_anf"]/c["W"]:.1f}% / am Ende {100*c["q_end"]/c["W"]:.2f}% | y Anf {100*c["y_anf"]/c["W"]:.1f}% / Ende {100*c["y_end"]/c["W"]:.1f}% | n Anf {100*c["n_anf"]/c["W"]:.2f}% / Ende {100*c["n_end"]/c["W"]:.1f}%')
print('\n-- Wort-Bustrophedon: Übergang (Wort endet auf y → nächstes beginnt mit q) vs umgekehrt, je Zeilenparität --')
for k in (1,0):
    a=b=n=0
    for p in paras:
        for i,ws in enumerate(p[1:],1):
            if i%2!=k: continue
            for x,y in zip(ws,ws[1:]):
                n+=1; a+= x[-1]=='y' and y[0]=='q'; b+= x[0]=='q' and y[-1]=='y'
    print(f'{"gerade" if k else "ungerade"}: Paare {n}, y→q {100*a/n:.1f}%, q-Wort vor y-Wort {100*b/n:.1f}%  Verhältnis {a/b:.2f}')
