"""Kontrolle: Wie viel der Nahkopien ist lokal (Kopieren) und wie viel Zufall durch kurze Wörter/kleines Alphabet?
Vergleich Originalreihenfolge vs. global gemischte Wortfolge (gleicher Wortschatz)."""
import sys,random; sys.path.insert(0,'.')
from sig import *
from d3 import APIC,CATO,COLU,TAB
random.seed(43)
def near(ws):
    ws=ws[:N]; return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
print(f'{"Text":34} {"Nahkop":>7} {"gemischt":>9} {"lokal x":>8}')
for name,ws in (('Voynich',VOY),('Beda',BEDA),('Cato agri',CATO),('Apicius',APIC),('Cato + Sortier-Anagramm',anag_sort(CATO)),('Cato + Gematrie+Homophon',homophon(gematria(CATO))),('Kunst-Tabelle + sortiert',anag_sort(TAB))):
    o=near(ws); sh=ws[:]; random.shuffle(sh); s=near(sh)
    print(f'{name:34} {100*o:6.1f}% {100*s:8.1f}% {o/s:8.2f}')
