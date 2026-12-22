"""Erkundung (nicht vorab festgelegt): Wie viel vom Zeilenanfang steckt in EINEM Zusatzglyph? Erstwort w -> w ohne erstes Glyph, wenn der Rest im Zeileninneren
haeufiger ist als w selbst. Kontrolle: dieselbe Regel auf das erste Wort echter Handschriften."""
import sys; sys.argv=['x','/dev/null']
import rand,hss,zz
from collections import Counter
from multiprocessing import Pool
def ab(Z,gl):
    c=Counter(w for z in Z for w in z[1:]); o=[];n=0
    for z in Z:
        g=gl(z[0]); r=''.join(g[1:])
        if len(g)>1 and c[r]>c[z[0]]: z=[r]+list(z[1:]); n+=1
        o.append(z)
    return o,n/len(Z)
if __name__=='__main__':
    J=[];q={}
    T=[t for t in rand.voynich() if 'mitte' in t[0]]+[(k,[x['ws'] for x in v['zeilen']],[x['p'] for x in v['zeilen']],False) for k,v in hss.laden().items() if k in('corema-w1/ab','corema-bs1/ab','corema-wo9/ab','corema-so1/ab','lat-CLM13027/ab','lat-BIS-193/ab')]
    for n,Z,S,v in T:
        Y,a=ab(Z,zz.TOK.findall if v else hss.glyphen); J+=[(n,Z,S,v),(n+' gekuerzt %.2f'%a,Y,S,v)]
    with Pool(4) as p:
        for r in p.imap(rand.job,J): m=r['mittel']; print(r['name'],'L_anf %.0f len_anf %.2f hap_anf %.2f senkr %.2f z %.1f'%(m['L_anf'],m['len_anf'],m['hap_anf'],r['senkr']['oe'],r['senkr']['z']))
