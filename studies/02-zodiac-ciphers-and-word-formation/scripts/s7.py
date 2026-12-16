"""Robustheit: andere Zerlegungen der Voynich-Wörter, dieselben Tests (Inventar/Zipf, Kopplung innen/über, Überschuss-Kopplung).
Z1 Slot-Durchläufe (s2) | Z2 'Silbisch': Vokal-Kandidaten {a,o,y,e-Läufe,i-Läufe} als Kerne, Konsonanten davor = Anlaut
Z3 Stolfi-artig (Annäherung, nicht seine exakte Definition): Schichten Kruste {q,o,a,d,l,r,s,y,i*,n,m,g} / Mantel {ch,sh,e*} / Kern {t,k,p,f,cth,ckh,cph,cfh};
   Einheit = maximaler Abschnitt gleicher Schicht | Z4 Kontrolle: feste 2-Token-Stücke."""
import sys,re,random,pickle; sys.path.insert(0,'.')
from parse import load
from s3 import stats,mi
from s6 import excess
random.seed(107)
P,E=load()
TOK=re.compile(r'cth|ckh|cph|cfh|ch|sh|eee|ee|e|iii|ii|i|[a-z]')
W=[w for e in E if e['loc'].startswith('P') or e['loc']=='Cc' for w in e['words'] if re.fullmatch(r'[a-z]+',w)]
TW=[TOK.findall(w) for w in W]
VOW={'a','o','y','e','ee','eee','i','ii','iii'}
def z2(ts):
    out=[];cur=[];seen=False
    for t in ts:
        if t in VOW: cur.append(t);seen=True
        else:
            if seen: out.append(cur);cur=[t];seen=False
            else: cur.append(t)
    if cur:
        if seen or not out: out.append(cur)
        else: out[-1]+=cur
    return [''.join(u) for u in out]
CORE={'t','k','p','f','cth','ckh','cph','cfh'}; MANT={'ch','sh','e','ee','eee'}
def layer(t): return 2 if t in CORE else (1 if t in MANT else 0)
def z3(ts):
    out=[[ts[0]]]
    for a,b in zip(ts,ts[1:]):
        if layer(a)==layer(b): out[-1].append(b)
        else: out.append([b])
    return [''.join(u) for u in out]
def z4(ts): return [''.join(ts[i:i+2]) for i in range(0,len(ts),2)]
Z1=pickle.load(open('runs.pkl','rb'))
print(f'{"Zerlegung":26} {"Einh/W":>6} {"Invent":>6} {"Top10":>6} {"Top37":>6} {"Top100":>6} {"in/über":>8} {"Überschuss":>10}')
for name,U in (('Z1 Slot-Durchläufe',Z1),('Z2 silbisch (Vokalkerne)',[z2(t) for t in TW]),('Z3 Schichten (Stolfi-artig)',[z3(t) for t in TW]),('Z4 Kontrolle 2er-Stücke',[z4(t) for t in TW])):
    s=stats(U); r,b,e=excess(U)
    print(f'{name:26} {s["upw"]:6.2f} {s["inv"]:6} {100*s["c10"]:5.0f}% {100*s["c37"]:5.0f}% {100*s["c100"]:5.0f}% {s["miw"]/s["mia"]:8.2f} {e:10.2f}')
print('Vergleich Sprachen (Silben): in/über 1,55–2,74; Überschuss 1,28–1,85 (Vokalklasse 0,96–1,46)')
