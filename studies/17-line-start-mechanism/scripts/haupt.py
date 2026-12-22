"""Echte Erstwoerter. Mengen: mitte (Absatzmitte, 3. Zeile bis vorletzte), rand2 (2. Zeile und letzte Zeile des Absatzes), kopf (1. Zeile, nur Bericht).
Zweites Wort als Gegenprobe. Aufruf: haupt.py AUSGABE ; Umschrift per KS_ZL"""
import sys,json,numpy as np,zmod,mcore as mc
from multiprocessing import Pool
def job(a):
    H,menge=a; T=zmod.text(H); dichte,voc,B=zmod.bau(T); innen=[T[i]['w'][j] for i,j in B]; M=set(mc.main_lines(T))
    if menge=='mitte': F=[(T[i]['w'][0],T[i]['page']) for i in sorted(M)]
    if menge=='wort2': F=[(T[i]['w'][1],T[i]['page']) for i in sorted(M) if len(T[i]['w'])>3]
    if menge=='rand2': F=[(d['w'][0],d['page']) for i,d in enumerate(T) if i not in M and d['pos']>=1 and not d['unclear0']]
    if menge=='kopf': F=[(d['w'][0],d['page']) for d in T if d['pos']==0 and not d['unclear0']]
    return a,zmod.pruefe(F,dichte,voc,innen,np.random.default_rng(20261222),spl=20)
if __name__=='__main__':
    J=[(H,m) for m in('mitte','rand2','wort2','kopf') for H in '123']; R=[]
    with Pool(4) as p:
        for k,o in p.imap(job,J): R.append((k,zmod.urteil(o),o)); zmod.zeige(k,o); print('   ',zmod.urteil(o)); print('    qA',o['q']['SAR']['A'],'aS',o['q']['SAR']['S'],flush=True)
    json.dump(R,open(sys.argv[1],'w'),indent=1)
