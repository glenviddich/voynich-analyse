"""Nachlauf: (1) Test L mit k Schreibungen je Wort und 30 % Verschreibern, (2) wer kommt dem Voynich-Zeilenanfang nahe, (3) Rechnungen ohne Summenzeilen, Wauchier."""
import sys,os,glob,json,random,re
import formel,hss
from multiprocessing import Pool
def hom(P,k,q,seed=1):
    r=random.Random(seed); 
    def f(w):
        if q and r.random()<q: return w+str(r.randrange(10**6))
        return w+'~'+str(r.randrange(k))
    return [[[f(w) for w in z] for z in p] for p in P]
def job(a):
    f,k,q=a; P=[p for p in formel.rezepte(f) if len(p)>=4]
    if len(P)<40: return None
    P=random.Random(3).sample(P,min(120,len(P))); H=hom(P,k,q); r=[formel.test(H,s,1000) for s in('anfang','ende')]
    r=[x for x in r if x and x['n']>=30]
    return (os.path.basename(f)[:-4],k,q,min(x['p'] for x in r),max(x['oe'] for x in r)) if r else None
if __name__=='__main__':
    F=[f for f in sorted(glob.glob(os.environ['LI_DL']+'/corema/*.xml')) if os.path.getsize(f)>2000]; J=[(f,k,q) for k,q in((1,0),(1,.3),(2,0),(4,0),(8,0)) for f in F]
    with Pool(4) as p: R=[r for r in p.map(job,J) if r]
    for k,q in((1,0),(1,.3),(2,0),(4,0),(8,0)):
        x=[r for r in R if r[1:3]==(k,q)]; print('k',k,'Verschreiber',q,'erkannt (Anfang oder Schluss p<0.002)',sum(r[3]<.002 for r in x),'/',len(x),'nicht:',[r[0] for r in x if r[3]>=.002])
    json.dump(R,open('../daten/formel_grenze.json','w'))
    R=json.load(open('../daten/frisch.json')); 
    for r in sorted(R,key=lambda r:-r['mittel']['L_anf'])[:6]: print(r['name'],r['zeilen'],round(r['mittel']['L_anf']),r['mittel']['_ga'],'senkr %.2f %.1f'%(r['senkr']['oe'],r['senkr']['z']))
