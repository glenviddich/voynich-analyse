"""Schritt 0: Voynich-Basiswerte nach Ou-Code auf IT2a (und ZL 3b) – Abgleich mit Ous veröffentlichten Werten."""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import korpus_it,ou_metriken as om
OU=dict(N=36375,typen=8474,M1_slope=-0.867,M1_r2=0.902,M2=2.162,M3=4.226,M4=0.5499,M5_mean=5.248,M6=0.152,M7_named_mean=0.5347,M8_acc=0.6205)
out={'Ou_veroeffentlicht':OU}
for nm,p,mo in [('IT2a_ou',korpus_it.IT,'ou'),('IT2a_sauber',korpus_it.IT,'sauber'),('ZL3b_ou',os.environ.get('OU_ZL'),'ou'),('ZL3b_sauber',os.environ.get('OU_ZL'),'sauber')]:
    if not p: continue
    w,r=korpus_it.load(p,modus=mo); B=om.Basis(w,r); out[nm]=B.summary(); print(nm,json.dumps(out[nm],indent=0))
json.dump(out,open(os.path.join(os.path.dirname(__file__),'..','data','b0_basis.json'),'w'),indent=1)
