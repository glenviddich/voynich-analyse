"""Silbenvergleich: Voynich-Läufe (Slot-Durchläufe) vs. Klartext-Silben in 17 Sprachen (Bibelkorpus).
Silbe = Konsonanten vor Vokalgruppe + Vokalgruppe (+ Restkonsonanten am Wortende). Gleiche Tokenzahl-Basis.
Kennzahlen: Einheiten/Wort, Inventar bei gleicher Tokenzahl, Abdeckung Top10/37/100, Entropie, JS(Anfangs- vs Endeinheit),
MI benachbarter Einheiten innerhalb Wort vs über Wortgrenze."""
import sys,re,math,pickle,random; sys.path.insert(0,'.')
from collections import Counter
from h1 import load,vv
random.seed(83)
R=pickle.load(open('runs.pkl','rb'))
def syl(w,V):
    out=[];cur='';seen=False
    for c in w:
        if c in V: cur+=c; seen=True
        else:
            if seen: out.append(cur); cur=c; seen=False
            else: cur+=c
    if cur:
        if seen or not out: out.append(cur)
        else: out[-1]+=cur
    return out
def js(a,b):
    ks=set(a)|set(b);na=sum(a.values());nb=sum(b.values());d=0
    for k in ks:
        p=a[k]/na;q=b[k]/nb;m=(p+q)/2
        if p:d+=p*math.log2(p/m)/2
        if q:d+=q*math.log2(q/m)/2
    return d
def mi(pairs):
    j=Counter(pairs);a=Counter(x for x,_ in pairs);b=Counter(y for _,y in pairs);n=len(pairs)
    return sum(c/n*math.log2(c*n/(a[x]*b[y])) for (x,y),c in j.items())-(len(j)-len(a)-len(b)+1)/(2*n*math.log(2))
def stats(units_per_word,TOKN=40000):
    # auf gleiche Einheiten-Tokenzahl kürzen
    U=[];n=0
    for u in units_per_word:
        U.append(u);n+=len(u)
        if n>=TOKN: break
    flat=[x for u in U for x in u]; inv=Counter(flat); tot=len(flat)
    cov=lambda k:sum(c for _,c in inv.most_common(k))/tot
    H=-sum(c/tot*math.log2(c/tot) for c in inv.values())
    st=Counter(u[0] for u in U if len(u)>1); en=Counter(u[-1] for u in U if len(u)>1)
    within=[(a,b) for u in U for a,b in zip(u,u[1:])]
    across=[(U[i][-1],U[i+1][0]) for i in range(len(U)-1)]
    # MI über gleich viele Paare
    k=min(len(within),len(across),15000)
    return dict(upw=tot/len(U),one=sum(len(u)==1 for u in U)/len(U),inv=len(inv),c10=cov(10),c37=cov(37),c100=cov(100),H=H,js=js(st,en),miw=mi(random.sample(within,k)),mia=mi(random.sample(across,k)))
if __name__=='__main__':
  rows=[('VOYNICH (Läufe)',stats(R))]
  for l in ['Latin','German','Dutch','English','French','Italian','Spanish','Czech','Polish','Greek','Turkish','Finnish','Hungarian','Albanian','Maori','Indonesian']:
      V,_=vv(l); ws=load(l)
      rows.append((l,stats([syl(w,V) for w in ws])))
  print(f'{"Text":16} {"Einh/W":>6} {"1-Einh":>6} {"Invent":>6} {"Top10":>6} {"Top37":>6} {"Top100":>6} {"H bit":>6} {"JS A/E":>6} {"MI in":>6} {"MI über":>7}')
  for n,s in rows:
      print(f'{n:16} {s["upw"]:6.2f} {100*s["one"]:5.0f}% {s["inv"]:6} {100*s["c10"]:5.0f}% {100*s["c37"]:5.0f}% {100*s["c100"]:5.0f}% {s["H"]:6.2f} {s["js"]:6.2f} {s["miw"]:6.2f} {s["mia"]:7.2f}')
  pickle.dump(rows,open("s3.pkl","wb"))
