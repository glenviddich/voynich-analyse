"""Teil C: v aus A1 (K-phys) interpoliert über Kontrollen (v=0: Mittel 20 D-Texte; 0,1/0,3/0,5: D-2D), dann D-2D mit diesem v
gegen 9 Kennzahlen (k2.allstats/dist). Hinweis: Teil A formal abgebrochen (Kontrollregel) -> v nur diagnostisch."""
import pickle,numpy as np,random,sys
import qdata,qgen
sys.path.insert(0,'../scripts'); import os; c=os.getcwd(); os.chdir('../scripts'); from k2 import allstats,dist,VLINES; os.chdir(c)
a1=pickle.load(open('a1.pkl','rb')); vo=pickle.load(open('a2_sum.pkl','rb'))['A1'][('xphys','≤1')]['V']
d=[a1['D_%02d'%i]['xphys']['V'] for i in range(20)]
xs=[0,0.1,0.3,0.5]; ys=[np.mean(d),a1['D2D_v0.1']['xphys']['V'],a1['D2D_v0.3']['xphys']['V'],a1['D2D_v0.5']['xphys']['V']]
v=float(np.interp(vo,ys,xs)); print(f'D-Kontrollen V_phys: Mittel {np.mean(d):.3f} sd {np.std(d):.3f} min {min(d):.3f} max {max(d):.3f}; Voynich {vo:.3f} -> v ≈ {v:.3f}')
print('z-Wert Voynich gegen D-Verteilung: %.1f'%((vo-np.mean(d))/np.std(d)))
V,O=qdata.voynich(); random.seed(131)
VW=[w for l in VLINES for w in l]; sv=allstats(VW)
for vv,seed in ((v,7),(0.0,7)):
    s=allstats(qgen.genD2D(V,vv,seed=seed)); dd=dist(s,sv)
    print(f'D-2D v={vv:.3f}: Abstand {sum(dd.values()):.2f} | '+' '.join(f'{k}={x:.3f}' for k,x in s.items()))
