"""Formelhafter Klartext: Apicius, Cato agri, Columella 12, künstliche Grad-Tabelle; Chiffren aus sig.py (=d1)."""
import sys,random; sys.path.insert(0,'.')
from sig import *
random.seed(41)
C='../../../data/external/corp/'
APIC=open(C+'apic.words').read().split(); CATO=open(C+'cato.words').read().split(); COLU=open(C+'colu.words').read().split()
# Künstliche Tabelle im Stil Gradastrologie/Lapidario (bewusst extrem formelhaft)
SIGNA=['arietis','tauri','geminorum','cancri','leonis','uirginis','librae','scorpionis','sagittarii','capricorni','aquarii','piscium']
ORD=['primus','secundus','tertius','quartus','quintus','sextus','septimus','octauus','nonus','decimus']
QUAL=['calidus','frigidus','humidus','siccus','temperatus']
STEL=['lucida','obscura','magna','parua','nebulosa','fumosa']
LAP=['lapis','gemma','margarita']
COL=['albus','niger','rubeus','uiridis','croceus']
TAB=[]
for s in SIGNA:
    for g in range(30):
        o=ORD[g%10]; dec=['primae','secundae','tertiae'][g//10]
        TAB+= ['gradus',o,'decadis',dec,s,'est',random.choice(QUAL),'et',random.choice(QUAL),'habet','stellam',random.choice(STEL),'et',random.choice(LAP),random.choice(COL)]
TAB=TAB*2
def need(ws): return ws if len(ws)>=10000 else ws*(10000//len(ws)+1)  # TTR braucht 10k; Hinweis in Ausgabe
rows=[('Voynich (ZL)',VOY),('Beda (Prosa, Referenz)',BEDA)]
for name,src in (('Apicius',APIC),('Cato agri',CATO),('Columella 12',COLU),('Kunst-Tabelle',TAB)):
    rows+=[(name+' Klartext',src),(name+' + Sortier-Anagramm',anag_sort(src)),(name+' + Notae+sortiert',anag_sort(notae(src))),(name+' + Gematrie+Homophon',homophon(gematria(src)))]
if __name__=="__main__":
  print(f'{"Text":42} {"N":>6} {"h2/h1":>6} {"Länge":>6} {"TTR":>5} {"Nahkop":>7} {"Wdh":>5} {"PosB":>5}')
  for name,ws in rows:
      n=len(ws); m=metrics(ws if n>=10000 else ws)  # TTR bei <10k: über vorhandene Länge
      ttr=len(set(ws[:10000]))/min(10000,n)
      print(f'{name:42} {n:6} {m["h2"]/m["h1"]:6.2f} {m["len"]:6.2f} {ttr:5.2f} {100*m["near"]:6.1f}% {100*m["rep"]:4.1f}% {m["posb"]:5.2f}')
