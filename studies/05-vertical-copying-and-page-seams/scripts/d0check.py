import sys,random; sys.path.insert(0,'.')
import k3
from k2 import allstats,dist,VLINES
random.seed(131)
VW=[w for l in VLINES for w in l]; v=allstats(VW)
s=allstats(k3.genD(0.8,0.8,10,1.0)); d=dist(s,v)
print('V',{k:round(x,3) for k,x in v.items()}); print('D',{k:round(x,3) for k,x in s.items()}); print('Abstand',round(sum(d.values()),2))
