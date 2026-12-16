"""Sprachtest Wortraum-Dichte: Arabisch (Koran, unvokalisiert; zusätzlich Rasm = ohne diakritische Punkte), Hebräisch (Gen+Ex, unpunktiert)
vs Voynich, Latein. Kennzahlen wie d5: TTR, Dichte (Nahkopien bei gemischter Wortfolge), Nahkopien, lokaler Faktor, h2/h1, Länge."""
import sys,random,json,re,glob,unicodedata; sys.path.insert(0,'.')
from sig import metrics,lev1,VOY,BEDA,N
from d3 import CATO
random.seed(67)
L='../../../data/external/lang/'
ar=[]
for f in sorted(glob.glob(L+'surah_*.json'),key=lambda x:int(re.findall(r'\d+',x)[-1])):
    d=json.load(open(f,encoding='utf-8'))
    for k,v in d['verse'].items():
        v=v.replace('ٱ','ا')
        v=''.join(ch for ch in v if not ('ً'<=ch<='ٟ' or ch=='ٰ' or 'ۖ'<=ch<='ۭ' or ch=='ـ'))
        ar+=[w for w in re.findall(r'[ء-ي]+',v)]
# Rasm: Punkte weglassen -> Grundformen zusammenfassen
RASM={}
for grp,base in (('بتثنيى','ب'),('جحخ','ح'),('دذ','د'),('رز','ر'),('سش','س'),('صض','ص'),('طظ','ط'),('عغ','ع'),('فق','ف'),('ةه','ه'),('أإآءا','ا'),('ؤو','و'),('ئ','ب')):
    for c in grp: RASM[c]=base
rasm=[''.join(RASM.get(c,c) for c in w) for w in ar]
he=[]
for f in (L+'Gen.xml',L+'Exod.xml'):
    for w in re.findall(r'<w[^>]*>([^<]*)</w>',open(f,encoding='utf-8').read()):
        w=w.replace('/','')
        w=''.join(ch for ch in w if 'א'<=ch<='ת')
        if w: he.append(w)
def near(ws):
    ws=ws[:N]; return sum(any(lev1(ws[j],ws[i]) for j in range(max(0,i-10),i)) for i in range(len(ws)))/len(ws)
if __name__=="__main__":
  print(f'{"Text":30} {"N":>6} {"h2/h1":>6} {"Länge":>6} {"TTR":>5} {"Dichte":>7} {"Nahkop":>7} {"lokal x":>7}')
  for name,ws in (('Voynich',VOY),('Latein Beda',BEDA),('Latein Cato',CATO),('Arabisch unvokalisiert',ar),('Arabisch Rasm (ohne Punkte)',rasm),('Hebräisch unpunktiert',he)):
      ws=ws[:N]; m=metrics(ws); ttr=len(set(ws[:10000]))/10000
      o=near(ws); sh=ws[:]; random.shuffle(sh); s=near(sh)
      print(f'{name:30} {len(ws):6} {m["h2"]/m["h1"]:6.2f} {m["len"]:6.2f} {ttr:5.2f} {100*s:6.1f}% {100*o:6.1f}% {o/s:7.2f}')
  print('-- Kombi mit Sortier-Anagramm (senkt h2/h1) --')
  from sig import anag_sort
  for name,ws in (('Arabisch unvok. + sortiert',anag_sort(ar)),('Arabisch Rasm + sortiert',anag_sort(rasm)),('Hebräisch + sortiert',anag_sort(he))):
      ws=ws[:N]; m=metrics(ws); ttr=len(set(ws[:10000]))/10000
      o=near(ws); sh=ws[:]; random.shuffle(sh); s=near(sh)
      print(f'{name:30} {len(ws):6} {m["h2"]/m["h1"]:6.2f} {m["len"]:6.2f} {ttr:5.2f} {100*s:6.1f}% {100*o:6.1f}% {o/s:7.2f}  PosB {m["posb"]:.2f}')
