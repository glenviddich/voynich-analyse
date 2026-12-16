"""Zwei Achsen: Wortraum-Dichte (Nahkopien bei gemischter Reihenfolge) und Wortschatzgröße (TTR) für alle Klartext×Chiffre-Kombis."""
import sys,random; sys.path.insert(0,'.')
from sig import *
from d3 import APIC,CATO,COLU,TAB
random.seed(47)
def near(ws):
    ws=ws[:N]; return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
rows=[('Voynich',VOY)]
for name,src in (('Beda',BEDA),('Apicius',APIC),('Cato',CATO),('Columella12',COLU),('Kunst-Tabelle',TAB)):
    for cn,f in (('Klartext',lambda x:x),('sortiert',anag_sort),('Notae+sort',lambda x:anag_sort(notae(x))),('Polybios+sort',lambda x:anag_sort(polybios(x,True))),('Gematrie',gematria),('Gematrie+Homophon',lambda x:homophon(gematria(x)))):
        rows.append((f'{name} {cn}',f(src)))
print(f'{"Text":32} {"TTR":>5} {"Dichte(gemischt)":>16} {"Nahkop":>7} {"lokal x":>7} {"Länge":>6}')
for name,ws in rows:
    ws=ws[:N]; n=min(10000,len(ws)); ttr=len(set(ws[:n]))/n
    o=near(ws); sh=ws[:]; random.shuffle(sh); s=near(sh)
    print(f'{name:32} {ttr:5.2f} {100*s:15.1f}% {100*o:6.1f}% {o/max(s,1e-9):7.2f} {sum(map(len,ws))/len(ws):6.2f}')
