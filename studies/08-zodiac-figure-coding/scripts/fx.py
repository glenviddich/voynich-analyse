"""fx.py id=xfrac ... : setzt FIX-Winkel so, dass die Figur bei x-Anteil xfrac (0..1) in die Mitte rückt."""
import json,sys,math
P=json.load(open('crop_pos.json')); F=json.load(open('fix_deg.json'))
for a in sys.argv[1:]:
    k,x=a.split('='); v=P[k]; d=math.degrees((float(x)-0.5)*v['breite']/v['radius'])
    F[k]=round((v['grad']+d)%360,1); print(k,v['grad'],'->',F[k])
json.dump(F,open('fix_deg.json','w'),indent=0)
