"""Trefferquoten der Regeln an den Kontrollen. Aufruf: eichung.py kontrolle.json"""
import sys,json,zmod
from collections import defaultdict
R=json.load(open(sys.argv[1])); G=defaultdict(list); 
for k,o in R: G[k[1],k[2],k[0]].append((zmod.urteil(o),o))
for k,v in G.items():
    print('%-4s %.1f Hand %s n=%d'%(*k,len(v)),' '.join('%s %.2f'%(u,sum(x[u] for x,_ in v)/len(v)) for u in v[0][0]),'| pi A %.2f'%(sum(o['pi']['SAR']['A'] for _,o in v)/len(v)),'R %.2f'%(sum(o['pi']['SAR']['R'] for _,o in v)/len(v)),'| Passung SAR g12 min %.2f'%min(o['passt']['SAR:g12'] for _,o in v))
